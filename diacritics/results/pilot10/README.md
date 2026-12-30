# Acord gramatical pe 10 perechi românești

Ambele modele au preferat aceleași variante pe CPU și pe Tesla T4 în toate cele 40 de comparații BF16, după ambele reguli de scorare. Eliminarea diacriticelor a schimbat alegerea mai des la Neurograf pe acest set. Zece perechi din cinci familii sunt prea puține pentru un clasament general.

## Când preferă modelul forma corectă?

Fiecare rând compară aceleași 10 ID-uri. Cele două reguli folosesc aceleași log-probabilități. Ultimele două coloane arată cum se schimbă alegerea când scoatem diacriticele.

| Model | Scor | Cu diacritice | Fără diacritice | Corect → greșit | Greșit → corect |
|---|---|---:|---:|---|---|
| Neurograf | Sumă brută | 7/10 | 5/10 | fi-01, adj-02, pers-02 | pers-01 |
| Neurograf | Pe byte | 8/10 | 5/10 | fi-01, adj-02, pers-02, dem-02 | pers-01 |
| Qwen | Sumă brută | 9/10 | 6/10 | adj-01, pers-01, dem-02 | niciunul |
| Qwen | Pe byte | 7/10 | 7/10 | pers-01 | dem-01 |

La Qwen, scorul pe byte rămâne 7/10, dar două alegeri se schimbă în sensuri opuse. Toate perechile au text modificat în ambele variante după eliminarea diacriticelor. Fiecare mediu are 40 de rezultate valide din 40, fără egalități, excluderi, erori sau cazuri nerulate.

## Cât diferă marjele între CPU și Colab?

La rulările pe [CPU local cu Windows](cpu.md) și în [Colab pe Tesla T4](colab.md) am folosit aceleași revizii ale modelelor și tokenizatoarelor. Am verificat că tokenii coincid pentru toate variantele. Pe T4, Qwen a păstrat stratul de embedding pe CPU. Versiunile PyTorch diferă între medii.

| Model | Cea mai mare diferență absolută a marjei brute | Cea mai mare diferență absolută a marjei pe byte |
|---|---|---|
| Neurograf | 0,740063 (fi-02, cu diacritice) | 0,022633 (pos-02, fără diacritice) |
| Qwen | 1,093913 (fi-01, fără diacritice) | 0,037721 (fi-01, fără diacritice) |

Am comparat forma corectă cu cea greșită. Marja brută este diferența dintre sumele log-probabilităților, în nats. Pentru marja pe byte împărțim fiecare sumă la propria lungime UTF-8 înainte de scădere. Semnul pozitiv indică forma corectă. Folosim marjele nerotunjite pentru decizie.

## Qwen în FP32 pe CPU

Am selectat două perechi cu diacritice pentru care scorul pe byte a dus la alegeri diferite pe CPU local și pe Mac M3 în BF16. Pe Mac, Qwen a preferat forma corectă la `pos-01` și forma greșită la `pers-01`. Pe CPU local și pe T4 în BF16 a ales invers. Coloanele BF16 de mai jos provin din rulările noastre. În FP32 am verificat doar aceste două perechi pe CPU local. Am folosit aceiași tokeni și aceeași revizie Qwen. Am convertit în FP32 ponderile BF16 din checkpoint la intrarea în fiecare modul și le-am trecut înapoi în BF16 după calcul, pentru a limita memoria ocupată. Activările și calculele au fost în FP32.

| ID | CPU BF16 pe byte | T4 BF16 pe byte | CPU FP32 pe byte | CPU FP32 brut |
|---|---:|---:|---:|---:|
| pos-01 | -0,019393 | -0,021818 | -0,020854 | -2,616101 |
| pers-01 | +0,012271 | +0,003014 | -0,043166 | +2,996223 |

La `pers-01`, doar preferința pe byte se inversează între BF16 și FP32 pe CPU. Suma brută favorizează forma corectă în toate cele trei rulări. La `pos-01`, ambele reguli favorizează forma greșită în toate cele trei rulări. Cele două exemple au fost selectate după observarea diferențelor.

## Verificarea scorurilor

Setul pentru [#2](https://github.com/Romanian-AI-Initiative/evaluation/issues/2) are 10 perechi din cinci familii, verificate de doi cititori în ambele condiții. Cele două controale de acord din [rularea anterioară](../acord/README.md) sunt separate. SHA-256 al fișierului validat este `1ac9f579274f56227d91d1febb1d49fbae8ff9af7b638e742b00707302ea6a4a`. Versiunea, mediul și reviziile sunt în [config.json](config.json). Publicăm [scorurile pe token](scores.jsonl) fără enunțuri și fără ID-urile tokenilor, până la publicarea setului în [PR #9](https://github.com/Romanian-AI-Initiative/evaluation/pull/9).

Fiecare linie din fișier corespunde unei combinații de rulare, ID și condiție. Pentru a verifica cele 80 de înregistrări BF16 și cele două verificări FP32, rulați din acest director cu Python 3.10+.

```python
from pathlib import Path
import json, math

rows = {}
for line in Path("scores.jsonl").read_text(encoding="utf-8").splitlines():
    row = json.loads(line)
    key = (row["run"], row["pair_id"], row["condition"])
    assert key not in rows
    a, b = row["correct"], row["incorrect"]
    for side in (a, b):
        assert len(side["logp"]) == side["tokens"]
        assert math.fsum(side["logp"]) == side["logp_sum"]
    x, y = a["logp_sum"], b["logp_sum"]
    assert x - y == row["margin"]
    assert x / a["bytes_utf8"] - y / b["bytes_utf8"] == row["margin_per_byte"]
    assert row["margin"] != 0 and row["margin_per_byte"] != 0
    rows[key] = (row["margin"] > 0, row["margin_per_byte"] > 0)

cpu = {(name.removeprefix("cpu-"), uid, cond): v for (name, uid, cond), v in rows.items() if name.startswith("cpu-bf16-")}
t4 = {(name.removeprefix("t4-"), uid, cond): v for (name, uid, cond), v in rows.items() if name.startswith("t4-bf16-")}
assert len(rows) == 82 and len(cpu) == 40 and cpu == t4
assert rows["cpu-fp32-qwen", "pos-01", "original"] == (False, False)
assert rows["cpu-fp32-qwen", "pers-01", "original"] == (True, False)
```
