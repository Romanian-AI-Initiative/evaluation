# ro_gsm8k · Cele 9 cazuri de scorare numerică

La ID-ul 249, evaluatorul extrage corect `5600` din `#### 5600`. Referința românească este `5.600`. Comparația exactă păstrează punctul dintre cifre și respinge răspunsul. Originalul englezesc confirmă întregul `5,600`. Aceeași diferență apare la toate cele 9 ID-uri de mai jos.

## De unde vin cele 9 și cele 122 de respingeri

Am scris aceeași valoare în patru moduri și am adăugat un control greșit pentru fiecare problemă. Fiecare variantă începe cu `#### `. Am testat evaluatorul cu răspunsuri construite din referințe. Impactul asupra scorului unui model depinde de răspunsurile pe care le generează.

| Format | ID 249 | Acceptate | Respinse |
|---|---|---:|---:|
| Ca în referința RO | `5.600` | 1.319 | 0 |
| Cifre fără separatori | `5600` | 1.310 | **9** |
| Virgulă la mii | `5,600` | 1.310 | 9 |
| Punct la mii | `5.600` | 1.197 | **122** |
| Valoarea plus unu | `5601` | 0 | 1.319 |

Dintre cele 122 de referințe pentru care scrierea cu punct a fost respinsă, 117 au cifre fără separatori și 5 au virgulă la mii. De exemplu, la ID-ul 2 referința este `70000`, iar evaluatorul respinge `#### 70.000`. La cele 9 ID-uri din tabel acceptă forma cu punct.

## Pentru Vlad · Scorare și controale

Fiecare ID identifică înregistrarea din `test`. Coloana RO conține finalul din `answer`, iar EN conține finalul de la aceeași poziție în fișierul original, cu indexare de la zero. Scorul observat folosește `strict-match`. Scorul așteptat numeric folosește convenția de întreg confirmată pentru fiecare caz. Ultima coloană trebuie să primească 0 prin ambele metode.

| ID test | RO | Ieșire construită | Extras | EN | Observat | Așteptat numeric | Control greșit |
|---:|---|---|---|---|---:|---:|---|
| 230 | `276.000` | `#### 276000` | `276000` | `276,000` | 0 | 1 | `#### 276001` |
| 249 | `5.600` | `#### 5600` | `5600` | `5,600` | 0 | 1 | `#### 5601` |
| 505 | `1.600` | `#### 1600` | `1600` | `1,600` | 0 | 1 | `#### 1601` |
| 610 | `65.960` | `#### 65960` | `65960` | `65,960` | 0 | 1 | `#### 65961` |
| 611 | `1.450.000` | `#### 1450000` | `1450000` | `1,450,000` | 0 | 1 | `#### 1450001` |
| 640 | `43.500` | `#### 43500` | `43500` | `43,500` | 0 | 1 | `#### 43501` |
| 829 | `14.000` | `#### 14000` | `14000` | `14,000` | 0 | 1 | `#### 14001` |
| 997 | `6.600` | `#### 6600` | `6600` | `6,600` | 0 | 1 | `#### 6601` |
| 1206 | `40.000` | `#### 40000` | `40000` | `40,000` | 0 | 1 | `#### 40001` |

În [configurația 1.0](https://github.com/OpenLLM-Ro/lm-evaluation-harness/blob/6bc56cfac6d8dcbdd7ab8b14a28d7175284cb1f1/lm_eval/tasks/romanian_bench/ro_gsm8k/_ro_gsm8k.yaml), [filtrul regex](https://github.com/OpenLLM-Ro/lm-evaluation-harness/blob/6bc56cfac6d8dcbdd7ab8b14a28d7175284cb1f1/lm_eval/filters/extraction.py) extrage numărul, iar [take_first](https://github.com/OpenLLM-Ro/lm-evaluation-harness/blob/6bc56cfac6d8dcbdd7ab8b14a28d7175284cb1f1/lm_eval/filters/selection.py) selectează primul răspuns. [Metrica exact_match](https://github.com/OpenLLM-Ro/lm-evaluation-harness/blob/6bc56cfac6d8dcbdd7ab8b14a28d7175284cb1f1/lm_eval/api/metrics.py) elimină virgulele și punctul final, dar păstrează punctele interne. Toate cele 9 diferențe apar la comparație.

Păstrăm scorul original. În aceste nouă cazuri, comparăm separat valorile întregi. Verificăm mai întâi gruparea în mii și valoarea din sursa engleză. Acceptăm și scrierea fără separatori. Dacă sensul punctului este necunoscut, cazul merge la verificare manuală. Vezi [controalele pentru întreg, zecimal și convenție necunoscută](../examples/controls.jsonl).

## Pentru Mihai · Câmpurile din train și test

Am verificat structura tuturor celor 7.473 de înregistrări din [train](https://huggingface.co/datasets/OpenLLM-Ro/ro_gsm8k/blob/0e764eeab70a865dac5fc0aefeb84dbaf27de7df/train-00000-of-00001_ro.json) și 1.319 din [test](https://huggingface.co/datasets/OpenLLM-Ro/ro_gsm8k/blob/0e764eeab70a865dac5fc0aefeb84dbaf27de7df/test-00000-of-00001_ro.json), la aceeași revizie. Evaluatorul folosește `train` și pentru exemplele few-shot. Pentru fiecare ID de mai sus, enunțul și rezolvarea se regăsesc în obiectul cu acel `id` din fișierul de test.

| Câmp | Utilizare |
|---|---|
| `id` (întreg) | Cheie împreună cu revizia și splitul. Numerotarea reîncepe de la 0 în fiecare split. |
| `question` (text) | Enunțul integral, înainte de formatarea promptului. Comparăm separat enunțurile. |
| `answer` (text) | Păstrăm originalul. Comparăm separat rezolvarea de până la ultimul marcaj și păstrăm valoarea finală pentru diagnostic. |

În `train`, **2.627** de rezolvări au pe ultima linie `### ` și **4.846** au `#### `. În `test`, toate cele **1.319** au `#### `. Pentru separarea câmpurilor, folosiți ultima linie care începe cu exact trei sau patru caractere `#` urmate de spațiu. Păstrați marcajul găsit. Filtrul evaluatorului pentru predicții rămâne cel din configurația citată.

Am verificat doar structura câmpurilor. Comparațiile între train și test pentru suprapuneri exacte, normalizate și aproximative rămân de făcut. Un rezultat numeric comun poate apărea în probleme diferite. La verificarea manuală păstrăm ambele ID-uri și câmpurile care au produs potrivirea.

## Cum se verifică

Din rădăcina proiectului, cu Python 3.10+ și acces la internet, rulați [scriptul de verificare](../scripts/ro_gsm8k.py). Scriptul descarcă configurația evaluatorului, fișierele RO de antrenare și test și testul EN la reviziile din linkuri. Verifică fiecare SHA-256 înainte de calcul.

```sh
python -m pip install PyYAML==6.0.3
python scripts/ro_gsm8k.py
```

**Prima variantă (`reference`) păstrează exact textul de după marcajul final din referința RO.** Întregul EN nu spune dacă traducerea a folosit punct, virgulă sau cifre fără separator. Aliniem testul RO după `id` cu poziția din [originalul EN](https://github.com/openai/grade-school-math/blob/3101c7d5072418e28b9008a6636bde82a006892c/grade_school_math/data/test.jsonl), de la zero. Verificăm valoarea întreagă și construim din ea doar celelalte patru variante.

Scriptul aplică regulile din configurația fixată pentru o singură predicție construită per caz. Pentru numărătoarea marcajelor, citește ultima linie din `answer` în ambele fișiere RO, înainte de scorare. Afișează și cele nouă ID-uri respinse fără separatori.

```text
train: ###=2627, ####=4846, total=7473
test: ###=0, ####=1319, total=1319
```

După tabelul cu ID-uri, totalurile așteptate sunt:

```text
reference: 1319/1319
digits: 1310/1319
commas: 1310/1319
dots: 1197/1319
wrong_by_one: 0/1319
```

Pentru ID-ul 249, comparați `#### 5600`, `#### 5,600`, `#### 5.600` și `#### 5601` cu răspunsul RO complet. Scorurile stricte așteptate sunt `0, 0, 1, 0`. Diagnosticul numeric separat dă `1, 1, 1, 0` pentru convenția de întreg confirmată aici.
