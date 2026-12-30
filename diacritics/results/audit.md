# Unde se schimbă scorul și ce se întâmplă dacă inversăm A/B

## Scoruri pe token pentru tech-01

În [controlul sintetic](tech.jsonl), Qwen preferă „a” în momentul în care prezice auxiliarul, cu sau fără diacritice. După eliminarea diacriticelor, avantajul brut al propoziției corecte scade de la +5,587 la +1,154 nats. Aproximativ 93% din scădere provine din continuarea „venit.”. Punctul final explică singur 2,961 din cei 4,433 nats pierduți.

Fiecare celulă arată contribuția la marja brută, log-probabilitatea tokenului în propoziția corectă minus cea din propoziția greșită. Subiectul comun contribuie cu zero în fiecare pereche. Păstrăm punctul final din text. Valorile sunt rotunjite după însumare.

| Model | Subiect | a / au | venit | Punct | Total (nats) | Total per byte |
|---|---|---:|---:|---:|---:|---:|
| [Qwen](tech-qwen.json) | Fetița | +3,969 | −1,230 | +2,848 | +5,587 | +0,1721 |
| Qwen | Fetita | +3,641 | −2,373 | −0,113 | +1,154 | −0,1024 |
| [Neurograf](tech-neurograf.json) | Fetița | +15,328 | −0,243 | −2,429 | +12,656 | +0,4406 |
| Neurograf | Fetita | +12,797 | +1,999 | −2,857 | +11,939 | +0,4140 |

Qwen desparte „ venit” în doi tokeni, `␠ven` și `it`. Neurograf îl păstrează într-unul. Simbolul ␠ reprezintă un spațiu. În tabelul următor, fiecare diferență folosește log-probabilitățile din propriul context. „it” urmează aceluiași fragment „ ven”, dar modelul a văzut deja auxiliare diferite.

| Token Qwen | Cu diacritice (nats) | Fără diacritice (nats) | Schimbare |
|---|---:|---:|---:|
| ␠a / ␠au | +3,96875 | +3,64062 | −0,32813 |
| ␠ven | −1,23022 | −1,89846 | −0,66823 |
| it | +0,00003 | −0,47477 | −0,47480 |
| . | +2,84812 | −0,11328 | −2,96140 |

### De ce se inversează preferința la normalizare

La Qwen, fără diacritice, „Fetita a venit.” are 15 bytes, iar „Fetita au venit.” are 16. Fiecare are 7 tokeni. Împărțim fiecare log-probabilitate la lungimea întregii propoziții din care provine și apoi scădem valorile corespunzătoare.

| Segment | Contribuție la marjă (nats/byte) |
|---|---:|
| Fetita | −0,09824 |
| a / au | +0,21096 |
| venit | −0,18325 |
| . | −0,03186 |
| **Total** | **−0,10240** |

Prefixul comun „Fetita” are același scor brut în ambele variante, aproximativ −23,5782. După normalizare contribuie cu −23,5782 × (1/15 − 1/16). Această contribuție și continuarea depășesc avantajul auxiliarului. Rezultatul descrie o singură pereche sintetică. Pentru a estima frecvența inversărilor așteptăm perechile validate din #2.

### Ce preferă modelul după subiect și cât contează punctul final

Am comparat direct log-probabilitățile tokenilor `␠a` și `␠au` după același subiect. În fiecare pereche am verificat că prefixul are exact aceiași tokeni și aceleași scoruri. Am recalculat apoi scorul propoziției până la ultimul token din „venit”. Punctul este un token separat în toate cele patru cazuri. Am eliminat atât scorul lui, cât și un byte din lungimea fiecărei variante.

| Model | Subiect | Doar „a” minus „au” (nats) | Propoziția fără punct (nats) | Fără punct (nats/byte) |
|---|---|---:|---:|---:|
| Qwen | Fetița | +3,969 | +2,739 | +0,0236 |
| Qwen | Fetita | +3,641 | +1,267 | −0,0866 |
| Neurograf | Fetița | +15,328 | +15,085 | +0,6610 |
| Neurograf | Fetita | +12,797 | +14,796 | +0,6798 |

Ambele modele preferă „a” imediat după subiect. Pentru Qwen, la „Fetita”, normalizarea pe byte favorizează „au” chiar și când oprim scorarea înainte de punct. Punctul final accentuează inversarea de la −0,0866 la −0,1024 nats/byte. Am folosit aceleași log-probabilități arhivate pentru toate calculele.

## Rerulare în ordine inversă

Am schimbat pozițiile A și B și am mutat eticheta odată cu textul corect. Am rulat din nou inferența pentru fiecare propoziție în parte, cu configurația și fișierul sursă inițiale. Am comparat rezultatele după ID, condiție și text, la precizia salvată.

| Model | [Protocol](protocol.md) | [Control sintetic](tech.md) | Excluderi reproduse | Preferințe schimbate după reordonare |
|---|---:|---:|---:|---:|
| Qwen | [4/4](swapped/qwen.json) | [2/2](swapped/tech-qwen.json) | 2/2 | 0/6 pentru fiecare regulă |
| Neurograf | [4/4](swapped/neurograf.json) | [2/2](swapped/tech-neurograf.json) | 2/2 | 0/6 pentru fiecare regulă |

Am verificat 12 combinații valide (3 perechi × 2 modele × 2 condiții). Toate cele 142 de log-probabilități au coincis exact. Diferența absolută maximă a fost zero. S-au păstrat și ID-urile tokenilor, marjele și preferințele. Fiecare model a exclus aceeași pereche lexicală în ambele condiții. Cele două exemple fără diacritice din protocol apar de două ori fiecare, ca verificare de repetabilitate. La Qwen, varianta „au” din textul simplificat a trecut din B în A și a rămas preferată doar prin normalizare.

Fiecare propoziție primește un scor independent. Testul verifică ordinea apelurilor, etichetele și asocierea rezultatelor cu textul. Preferința de poziție într-un prompt care prezintă simultan două variante ar necesita alt experiment.

## Reproducere

Din rădăcina proiectului, cu [dependențele pilotului](../requirements.txt), comanda următoare verifică rulările arhivate și afișează scorurile individuale, inclusiv tokenii subiectului. Folosește doar tokenizatoarele la reviziile salvate în JSON. Cu ambele în cache, se poate rula și cu `HF_HUB_OFFLINE=1`.

```sh
python -m diacritics.audit diacritics/results
```

Pentru a repeta inferența în ordine inversă și a compara rezultatele cu cele arhivate, folosiți un director nou pentru ieșiri. Rulați comenzile din rădăcina proiectului. Câmpul `input_sha256` identifică fișierul citit înainte de schimbarea ordinii, iar `swap` consemnează transformarea.

```sh
python -m diacritics.pilot diacritics/protocol.jsonl private/swapped/qwen.json --model qwen --swap
python -m diacritics.pilot diacritics/results/tech.jsonl private/swapped/tech-qwen.json --model qwen --swap
python -m diacritics.pilot diacritics/protocol.jsonl private/swapped/neurograf.json --model neurograf --swap
python -m diacritics.pilot diacritics/results/tech.jsonl private/swapped/tech-neurograf.json --model neurograf --swap
python -m diacritics.audit diacritics/results --swapped private/swapped
```

Pentru comparația exactă folosiți același mediu CPU BF16 și aceleași revizii ca în rularea de referință. O configurație diferită necesită o referință nouă în ordinea inițială.
