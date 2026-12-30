# Sensibilitatea la diacritice · G4 #4

Pornim de la [protocolul v0.2](../docs/protocol.md) și de la cele două contexte în oglindă din secțiunea 1. Controlul lexical provine din [controls.jsonl](../examples/controls.jsonl). Toate trei verifică implementarea. Am evaluat separat cele 10 perechi validate pentru [#2](https://github.com/Romanian-AI-Initiative/evaluation/issues/2).

## Cele 10 perechi cu și fără diacritice

[Comparația CPU și Colab T4](results/pilot10/README.md) include rezultatele pe fiecare ID, scorurile pe token și cele două verificări Qwen în FP32. În BF16 ambele sisteme au preferat aceleași variante la toate cele 40 de comparații. Cu scorul brut, eliminarea diacriticelor a redus numărul alegerilor corecte de la 7 la 5 pentru Neurograf și de la 9 la 6 pentru Qwen.

## Pilotul anterior pe două perechi din #2

[Rezultatele pe CPU și Colab T4](results/acord/README.md) acoperă acordul la singular și plural. Ambele modele au preferat forma corectă cu și fără diacritice. Eliminarea diacriticelor a redus marja în toate cele patru comparații pe fiecare sistem, după ambele reguli de scorare.

## Rezultatele pilotului local

Am rulat ambele modele pe CPU, cu ponderi BF16. Fiecare a preferat „Elevul a venit.” și „Elevii au venit.” prin ambele metode. Am repetat independent aceleași texte în condiția fără diacritice. Pentru fiecare model, toate log-probabilitățile s-au reprodus exact. Qwen a dat aceleași scoruri și în proba inițială pe primul ID. „fată” și „față” nu au o etichetă unică în izolare și ambele devin „fata”. Le-am exclus înainte de inferență.

În [raportul protocolului](results/protocol.md), numitorul pentru efectul diacriticelor este zero. Am rulat separat un [control tehnic sintetic](results/tech.jsonl) cu text modificat pentru a verifica întregul flux. [Raportul acestui control](results/tech.md) urmărește o singură pereche. Datele brute și log-probabilitățile pe token se află în fișierele JSON alăturate.

În [verificarea pe tokeni și în ordine inversă](results/audit.md) urmărim separat auxiliarul, verbul și punctul final. Datele rerulării B/A sunt în [swapped](results/swapped/).

### Caz pentru verificarea independentă a scorării

În [datele Qwen](results/tech-qwen.json), pentru „Fetita a venit.” și „Fetita au venit.”, ambele texte au câte 7 tokeni. Varianta corectă are 15 bytes, iar cealaltă 16. Din aceleași log-probabilități obținem:

| Scriere | Marjă brută | Marjă per byte | Preferință |
|---|---:|---:|---|
| Fetița | +5,587 | +0,1721 | a prin ambele reguli |
| Fetita | +1,154 | −0,1024 | a după sumă, au după normalizare |

Pentru textul simplificat, −41,887 / 15 ≈ −2,7925, iar −43,041 / 16 ≈ −2,6901. Scorul mai mare după împărțire revine variantei „au”. La Neurograf ambele marje rămân pozitive. Acest exemplu verifică diferența dintre cele două comparații. Cu o singură pereche sintetică putem descrie cazul individual. Estimarea pentru setul G4 așteaptă validarea celor 10 ID-uri.

## Intrare pentru Alexandra și Robert

[protocol.jsonl](protocol.jsonl) propune câte un obiect JSON pe linie, în UTF-8. La integrarea cu #2 păstrăm ID-urile, eticheta, justificarea și proveniența din fișierul sursă. Un adaptor poate furniza aceleași observații ca funcția `observe(text)` din [inference.py](inference.py) pentru a compara scorurile Alexandrei pe un ID înainte de rularea completă.

- `id` unic, `family` comun pentru două contexte în oglindă, `a`, `b`, `correct` cu valoarea `a` sau `b`. Într-o familie, păstrați forma în aceeași coloană și alternați varianta corectă între contexte. Folosiți o familie distinctă pentru fiecare pereche independentă.
- `review.original` și `review.stripped` sunt verificate separat de al doilea cititor. Marcați `valid` doar dacă aceeași etichetă rămâne unică în condiția respectivă. Pentru `ambiguous`, `invalid` sau `pending` completați `reason`. Eticheta poate fi nulă dacă ambele condiții sunt excluse. Cazurile în așteptare rămân nerulate.
- Păstrăm sursa brută și hashul ei. Aplicăm NFC, ş/ţ → ș/ț inclusiv la majuscule, apoi în a doua condiție înlocuim exclusiv ăâîșț cu aaist și majusculele corespunzătoare. Păstrăm spațiile și punctuația. Variantele devenite identice se exclud automat înainte de inferență.

## Reproducere

Din rădăcina repository-ului, într-un mediu Python cu PyTorch instalat, folosiți versiunile din JSON-ul rulării. Pentru verificările fără modele ajunge biblioteca standard Python 3.10+.

```sh
python -m unittest discover -s tests -v
python -m diacritics.pilot diacritics/protocol.jsonl private/plan.json --model qwen --prepare
```

Instalați pachetele de inferență din [requirements.txt](requirements.txt) și versiunea PyTorch potrivită echipamentului. Prima utilizare necesită acces la Hugging Face și aproximativ 40 GB de cache pentru ambele modele. Rulați pe rând, în procese separate. Folosiți căi noi pentru fiecare rulare. Adăugați `--device cuda` la comenzile de inferență pe GPU.

```sh
python -m diacritics.pilot diacritics/protocol.jsonl private/first-qwen.json --model qwen --only aux-01
python -m diacritics.pilot diacritics/protocol.jsonl private/first-neurograf.json --model neurograf --only aux-01
python -m diacritics.pilot diacritics/protocol.jsonl private/qwen.json --model qwen
python -m diacritics.pilot diacritics/protocol.jsonl private/neurograf.json --model neurograf
python -m diacritics.report private/qwen.json private/neurograf.json -o private/report.md
```

Verificați mai întâi o pereche pe fiecare model. Inspectați tokenii și scorurile individuale, apoi rulați întregul fișier. La primirea celor 10 perechi, înlocuiți fișierul de intrare și ID-ul de probă. Verificați că există 10 ID-uri distincte și că ambele modele folosesc aceeași versiune. Așteptăm 40 de înregistrări, inclusiv excluderile și erorile. Repetați pe un fișier nou pentru configurații diferite. JSON-urile includ textele, reviziile, mediul și scorurile individuale. Păstrați datele cu acces limitat în directorul ignorat `private/`.

Pentru controlul tehnic folosiți `diacritics/results/tech.jsonl` drept intrare, cu fișiere de ieșire distincte. Pentru a reface doar tabelele porniți de la cele două JSON-uri ale aceleiași rulări și folosiți ultima comandă. În Windows, încărcarea ponderilor a consumat temporar peste 23 GB de RAM. Pentru calcul pe GPU rulați modelele succesiv.

## Cum citim rezultatul

Modelul primește un singur prefix fix, apoi textul, fără conversație. Folosim `<|bos|>` pentru Neurograf și `<|endoftext|>` drept context inițial Qwen. Verificăm limita prefixului și decodarea exactă. În modul eval, predicția de pe poziția prefixului punctează primul token din text. Ultimul logit se omite. Respingem tokenii speciali în text și depășirea contextului. Calculăm log-softmax în float32 și însumăm cu math.fsum. Ambele reguli folosesc aceleași valori. Comparăm semnele înainte de rotunjire.

Marjele sunt corect minus greșit, în nats și nats pe byte UTF-8. O schimbare între semne opuse este o inversare. Tranzițiile prin zero sunt separate. Egalitățile rămân la numitor. Analiza diacriticelor păstrează doar ID-uri modificate, valide în ambele condiții. Comparația între modele folosește intersecția acestor ID-uri. În absența lor afișăm N/A. Rezultatele pe controalele neschimbate verifică repetabilitatea. O inversare între reguli poate apărea și din diferența de lungime în bytes.

Controlul sintetic [pair-result.json](../examples/pair-result.json) trebuie să dea +0,2 și −0,025. Testele verifică și reordonarea variantelor, prima și ultima poziție scorată, tranzițiile la egalitate și o inversare simulată după eliminarea diacriticelor.
