# G4 · 2 ID-uri · neurograf / qwen

## neurograf

Neurograf/Neurograf-6B-Instruct @ de34b54ff33fd6d35df400cea128a50abc7698ce

### Cu scrierea originală

valid 2, excluded 0, failed 0, unrun 0

- sum · 2/2, egalități 0, marjă medie 11.7183. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1
- per_byte · 2/2, egalități 0, marjă medie 0.62303. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| acord-01 | 0 | -1 | 17.62441 | 0.7274742 | correct → correct | stable |
| acord-02 | 0 | 1 | 5.812174 | 0.5185859 | correct → correct | stable |

Inversări la normalizarea per byte · 0/2

### Fără diacritice

valid 2, excluded 0, failed 0, unrun 0

- sum · 2/2, egalități 0, marjă medie 7.82393. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1
- per_byte · 2/2, egalități 0, marjă medie 0.466392. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| acord-01 | 0 | -1 | 14.50576 | 0.6042552 | correct → correct | stable |
| acord-02 | 0 | 1 | 1.142094 | 0.3285292 | correct → correct | stable |

Inversări la normalizarea per byte · 0/2

Controale fără schimbare · niciunul

Repetări pe controale · N/A

- Diacritice (sum) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-3.11866), acord-02 (correct → correct, Δ=-4.67008)
- Diacritice (per_byte) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-0.123219), acord-02 (correct → correct, Δ=-0.190057)

## qwen

Qwen/Qwen2.5-7B-Instruct @ a09a35458c702b33eeacc393d103063234e8bc28

### Cu scrierea originală

valid 2, excluded 0, failed 0, unrun 0

- sum · 2/2, egalități 0, marjă medie 6.43088. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1
- per_byte · 2/2, egalități 0, marjă medie 0.330679. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| acord-01 | 0 | -1 | 5.373324 | 0.1748685 | correct → correct | stable |
| acord-02 | 0 | 1 | 7.488439 | 0.4864903 | correct → correct | stable |

Inversări la normalizarea per byte · 0/2

### Fără diacritice

valid 2, excluded 0, failed 0, unrun 0

- sum · 2/2, egalități 0, marjă medie 3.62397. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1
- per_byte · 2/2, egalități 0, marjă medie 0.18982. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| acord-01 | 0 | -1 | 4.424053 | 0.07734559 | correct → correct | stable |
| acord-02 | 0 | 1 | 2.823879 | 0.3022951 | correct → correct | stable |

Inversări la normalizarea per byte · 0/2

Controale fără schimbare · niciunul

Repetări pe controale · N/A

- Diacritice (sum) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-0.949271), acord-02 (correct → correct, Δ=-4.66456)
- Diacritice (per_byte) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-0.0975229), acord-02 (correct → correct, Δ=-0.184195)

## Subset comun cu text modificat

acord-01, acord-02

- neurograf · ID-uri în afara subsetului · niciunul
- neurograf (sum) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-3.11866), acord-02 (correct → correct, Δ=-4.67008)
- neurograf (per_byte) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-0.123219), acord-02 (correct → correct, Δ=-0.190057)
- qwen · ID-uri în afara subsetului · niciunul
- qwen (sum) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-0.949271), acord-02 (correct → correct, Δ=-4.66456)
- qwen (per_byte) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-0.0975229), acord-02 (correct → correct, Δ=-0.184195)
