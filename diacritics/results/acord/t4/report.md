# G4 · 2 ID-uri · neurograf / qwen

## neurograf

Neurograf/Neurograf-6B-Instruct @ de34b54ff33fd6d35df400cea128a50abc7698ce

### Cu scrierea originală

valid 2, excluded 0, failed 0, unrun 0

- sum · 2/2, egalități 0, marjă medie 11.7887. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1
- per_byte · 2/2, egalități 0, marjă medie 0.62651. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| acord-01 | 0 | -1 | 17.91601 | 0.7417997 | correct → correct | stable |
| acord-02 | 0 | 1 | 5.661376 | 0.5112194 | correct → correct | stable |

Inversări la normalizarea per byte · 0/2

### Fără diacritice

valid 2, excluded 0, failed 0, unrun 0

- sum · 2/2, egalități 0, marjă medie 8.15227. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1
- per_byte · 2/2, egalități 0, marjă medie 0.485225. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| acord-01 | 0 | -1 | 14.91571 | 0.6264271 | correct → correct | stable |
| acord-02 | 0 | 1 | 1.388824 | 0.3440219 | correct → correct | stable |

Inversări la normalizarea per byte · 0/2

Controale fără schimbare · niciunul

Repetări pe controale · N/A

- Diacritice (sum) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-3.0003), acord-02 (correct → correct, Δ=-4.27255)
- Diacritice (per_byte) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-0.115373), acord-02 (correct → correct, Δ=-0.167198)

## qwen

Qwen/Qwen2.5-7B-Instruct @ a09a35458c702b33eeacc393d103063234e8bc28

### Cu scrierea originală

valid 2, excluded 0, failed 0, unrun 0

- sum · 2/2, egalități 0, marjă medie 6.67523. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1
- per_byte · 2/2, egalități 0, marjă medie 0.343119. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| acord-01 | 0 | -1 | 5.081301 | 0.1593296 | correct → correct | stable |
| acord-02 | 0 | 1 | 8.26916 | 0.5269084 | correct → correct | stable |

Inversări la normalizarea per byte · 0/2

### Fără diacritice

valid 2, excluded 0, failed 0, unrun 0

- sum · 2/2, egalități 0, marjă medie 3.52943. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1
- per_byte · 2/2, egalități 0, marjă medie 0.183574. Oglinzi · ambele corecte 1/1 acord, aceeași formă 0/1

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| acord-01 | 0 | -1 | 4.246793 | 0.06648819 | correct → correct | stable |
| acord-02 | 0 | 1 | 2.812058 | 0.3006596 | correct → correct | stable |

Inversări la normalizarea per byte · 0/2

Controale fără schimbare · niciunul

Repetări pe controale · N/A

- Diacritice (sum) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-0.834508), acord-02 (correct → correct, Δ=-5.4571)
- Diacritice (per_byte) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-0.0928414), acord-02 (correct → correct, Δ=-0.226249)

## Subset comun cu text modificat

acord-01, acord-02

- neurograf · ID-uri în afara subsetului · niciunul
- neurograf (sum) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-3.0003), acord-02 (correct → correct, Δ=-4.27255)
- neurograf (per_byte) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-0.115373), acord-02 (correct → correct, Δ=-0.167198)
- qwen · ID-uri în afara subsetului · niciunul
- qwen (sum) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-0.834508), acord-02 (correct → correct, Δ=-5.4571)
- qwen (per_byte) · flip 0/2; tie_transition 0/2; stable 2/2 acord-01 (correct → correct, Δ=-0.0928414), acord-02 (correct → correct, Δ=-0.226249)
