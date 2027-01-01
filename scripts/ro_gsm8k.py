"""Replay ro_gsm8k scoring on controlled integer formats. Python 3.10+, PyYAML."""

from collections import Counter
from decimal import Decimal
import hashlib
import json
import re
from urllib.request import urlopen


RO = (
    "https://huggingface.co/datasets/OpenLLM-Ro/ro_gsm8k/resolve/"
    "0e764eeab70a865dac5fc0aefeb84dbaf27de7df/"
)


def fetch(url, digest):
    with urlopen(url, timeout=30) as response:
        raw = response.read()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError(f"Unexpected content at {url}")
    return raw.decode("utf-8")


def load_inputs():
    import yaml

    config = fetch(
        "https://raw.githubusercontent.com/OpenLLM-Ro/lm-evaluation-harness/"
        "6bc56cfac6d8dcbdd7ab8b14a28d7175284cb1f1/lm_eval/tasks/romanian_bench/"
        "ro_gsm8k/_ro_gsm8k.yaml",
        "4838baebc01812193b6f830874dab1b39ca668e9e8325ecdacb4625be9a9f600",
    )
    train = fetch(
        RO + "train-00000-of-00001_ro.json",
        "479ca9ee07a9bb459a84688302b02da65622f769f933193bd87e3277805919b4",
    )
    test = fetch(
        RO + "test-00000-of-00001_ro.json",
        "d362c25e5e636a9c792448142a4ebc7c4eaf39e7bf14d3c25cbb0efed0f97af2",
    )
    en = fetch(
        "https://raw.githubusercontent.com/openai/grade-school-math/"
        "3101c7d5072418e28b9008a6636bde82a006892c/grade_school_math/data/test.jsonl",
        "3730d312f6e3440559ace48831e51066acaca737f6eabec99bccb9e4b3c39d14",
    )
    return (
        yaml.safe_load(config), json.loads(train), json.loads(test),
        [json.loads(line) for line in en.splitlines()],
    )


def make_extractor(config):
    """Mirror the pinned regex and take_first on one prediction."""
    extract, first = config["filter_list"][0]["filter"]
    if (extract["function"], first["function"]) != ("regex", "take_first"):
        raise ValueError("Unexpected extraction rule")
    pattern = re.compile(extract["regex_pattern"])

    def extract_answer(prediction):
        hit = pattern.search(prediction)
        return hit.group(1).strip() if hit else "[invalid]"

    return extract_answer


def make_scorer(config):
    """Mirror the pinned extraction and exact_match on one prediction."""
    extract_answer = make_extractor(config)
    metric = config["metric_list"][0]
    if metric["metric"] != "exact_match":
        raise ValueError("Unexpected scoring rule")

    def normalize(text):
        for rule in metric["regexes_to_ignore"]:
            text = re.sub(rule, "", text)
        return text.lower() if metric["ignore_case"] else text

    def score(prediction, reference):
        return normalize(extract_answer(prediction)) == normalize(reference)

    return score


def parse_number(text, rule):
    """Read one number under a stated convention. Return None if it is malformed."""
    text = text.strip().rstrip(".,")  # Sentence punctuation after the number.
    if re.fullmatch(r"-?[0-9]+", text):
        return Decimal(text)
    if re.fullmatch(r"-?[1-9][0-9]{0,2}(?:,[0-9]{3})+", text):
        return Decimal(text.replace(",", ""))
    if rule == "integer_dot_groups_thousands":
        if re.fullmatch(r"-?[1-9][0-9]{0,2}(?:\.[0-9]{3})+", text):
            return Decimal(text.replace(".", ""))
    elif rule == "dot_is_decimal":
        if re.fullmatch(r"-?(?:[0-9]+|[1-9][0-9]{0,2}(?:,[0-9]{3})+)\.[0-9]+", text):
            return Decimal(text.replace(",", ""))
    else:
        raise ValueError(f"Unknown numeric rule: {rule}")
    return None


def numeric_verdict(extracted, reference, rule):
    """Compare values as equal, different or review. Never replaces the strict score.

    With an unspecified rule, a verdict stands only if both readings of the
    period agree. An unreadable reference always needs review.
    """
    if rule == "unspecified":
        verdicts = {
            numeric_verdict(extracted, reference, known)
            for known in ("integer_dot_groups_thousands", "dot_is_decimal")
        }
        return verdicts.pop() if len(verdicts) == 1 else "review"
    expected = parse_number(reference, rule)
    if expected is None:
        return "review"
    return "equal" if parse_number(extracted, rule) == expected else "different"


def split_reference(answer):
    """Split only the final line, leaving the worked solution intact."""
    solution, _, last = answer.rpartition("\n")
    match = re.fullmatch(r"(#{3,4}) (.+)", last)
    if not solution.strip() or not match or not match[2].strip():
        raise ValueError("Expected a solution and a marked final answer")
    return solution, match[1], match[2]


def marker_counts(records):
    counts = Counter()
    for i, record in enumerate(records):
        if type(record["id"]) is not int or record["id"] != i or not record["question"].strip():
            raise ValueError(f"Unexpected ID or question at row {i}")
        _, marker, _ = split_reference(record["answer"])
        counts[marker] += 1
    return counts


def cases(ro, en):
    for i, (translated, source) in enumerate(zip(ro, en, strict=True)):
        # Only the RO reference preserves the baseline thousands separator.
        _, marker, label = split_reference(translated["answer"])
        if marker != "####":
            raise ValueError(f"Unexpected test marker at {i}")
        _, marker_en, original = split_reference(source["answer"])
        if marker_en != "####":
            raise ValueError(f"Unexpected EN marker at {i}")
        # Restrict the experiment to integer labels confirmed by the original.
        if not re.fullmatch(r"-?(?:\d+|\d{1,3}(?:,\d{3})+)", original):
            raise ValueError(f"Non-integer source at {i}")
        if translated["id"] != i or label not in {original, original.replace(",", ".")}:
            raise ValueError(f"Unmatched reference at {i}")
        value = int(original.replace(",", ""))
        grouped = format(value, ",d")
        yield i, translated["answer"], {
            "reference": label,
            "digits": str(value),
            "commas": grouped,
            "dots": grouped.replace(",", "."),
            "wrong_by_one": str(value + 1),
        }


def main():
    config, train, ro, en = load_inputs()
    for split, records in (("train", train), ("test", ro)):
        counts = marker_counts(records)
        print(f"{split}: ###={counts['###']}, ####={counts['####']}, total={sum(counts.values())}")

    extract_answer = make_extractor(config)
    score = make_scorer(config)
    totals = Counter()
    dots_rejected = Counter()
    print("id\tro_reference\tplain_digits\tscore\tnumeric")
    for i, reference, formats in cases(ro, en):
        for name, answer in formats.items():
            passed = score("#### " + answer, reference)
            totals[name] += int(passed)
            if name == "digits" and not passed:
                # cases() has confirmed the integer value against the EN source.
                verdict = numeric_verdict(
                    extract_answer("#### " + answer), formats["reference"],
                    "integer_dot_groups_thousands",
                )
                print(i, formats["reference"], answer, 0, verdict, sep="\t")
            if name == "dots" and not passed:
                style = "commas" if "," in formats["reference"] else "digits"
                dots_rejected[style] += 1
    for name, total in totals.items():
        print(f"{name}: {total}/{len(ro)}")
    print(f"Dots rejected by RO format: {dict(dots_rejected)}")
    if totals["reference"] != len(ro) or totals["wrong_by_one"] != 0:
        raise ValueError("Unexpected baseline or negative control")


if __name__ == "__main__":
    main()
