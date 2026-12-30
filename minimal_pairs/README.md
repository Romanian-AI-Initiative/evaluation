# Perechi minimale pentru limba română · G4 #2

O pereche conține două propoziții care diferă printr-un singur element gramatical. Verificăm dacă modelul dă o probabilitate mai mare formei corecte. Urmăm [protocolul v0.2](../docs/protocol.md).

Scorarea este scrisă independent de cea din #4, ca să putem compara rezultatele celor două implementări pe același ID.

## Fișiere

- [pairs.jsonl](pairs.jsonl) — perechile, în formatul propus în #4, cu fenomen, justificare și proveniență.
- [calibration.jsonl](calibration.jsonl) — `aux-01` din protocol, folosit doar pentru comparația cu #4.
- [score.py](score.py) — scorarea.

Perechile dintr-o familie sunt în oglindă: forma rămâne în aceeași coloană, iar varianta corectă alternează. O pereche rămâne `pending` până când un al doilea cititor confirmă ambele condiții, cu și fără diacritice. Scorurile obținute înainte de confirmare sunt provizorii.

## Rulare

Din rădăcina repository-ului. Testele folosesc doar biblioteca standard Python:

```sh
python3 -m unittest discover -s tests -p "test_*.py" -v
```

Pentru model, prima rulare descarcă aproximativ 15 GB:

```sh
uv venv --python 3.12 .venv && source .venv/bin/activate
uv pip install -r minimal_pairs/requirements.txt

python -m minimal_pairs.score minimal_pairs/calibration.jsonl private/calibration.json
python -m minimal_pairs.score minimal_pairs/pairs.jsonl private/pairs.json --allow-pending
python -m minimal_pairs.score minimal_pairs/pairs.jsonl private/pairs-swap.json --allow-pending --swap
```

`--only ID` rulează o singură pereche. Fără `--allow-pending`, perechile neconfirmate rămân nerulate. Fișierele de ieșire existente nu se suprascriu.

## Scorare

Modelul este Qwen2.5-7B-Instruct la revizia fixată în `score.py`, în BF16 pe CPU. Punem prefixul `<|endoftext|>` înaintea textului și citim probabilitatea fiecărui token. Prefixul prezice primul token al textului, iar ultimul logit nu se folosește.

- L(x) este suma log-probabilităților naturale ale tokenilor, iar B(x) numărul de bytes UTF-8 ai textului.
- Marja brută este L(corect) − L(greșit), în nats.
- Marja per byte este L(corect)/B(corect) − L(greșit)/B(greșit), în nats/byte.
- O marjă pozitivă înseamnă că modelul preferă forma corectă. Acuratețea este numărul de preferințe corecte împărțit la perechile scorate. Egalitățile rămân la numitor.

Fișierul JSON păstrează scorul fiecărui token, lungimile în tokeni și bytes, diferențele, configurația și cazurile excluse, eșuate sau nerulate.

## Limite

- Scriptul scorează doar condiția originală. Comparația fără diacritice este în #4.
- Perechile verifică metoda. Sunt prea puține pentru concluzii generale despre model.
- Scorurile în BF16 depind de mașină. Pentru `aux-01`, pe un Mac cu M3, am obținut marja +3,293093, față de +3,393143 în #4, pe Windows. Codul din #4 rulat pe același Mac dă exact scorurile noastre pentru fiecare token, deci diferența vine din mediul de rulare. Comparați marje absolute doar între rulări din același mediu și tratați cu prudență marjele apropiate de zero.
