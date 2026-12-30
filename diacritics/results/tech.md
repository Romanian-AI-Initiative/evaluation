# G4 · 1 ID-uri · neurograf / qwen

## neurograf

Neurograf/Neurograf-6B-Instruct @ de34b54ff33fd6d35df400cea128a50abc7698ce

### Cu scrierea originală

valid 1, excluded 0, failed 0, unrun 0

- sum · 1/1, egalități 0, marjă medie 12.6562. Oglinzi · N/A
- per_byte · 1/1, egalități 0, marjă medie 0.440591. Oglinzi · N/A

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| tech-01 | 0 | -1 | 12.65619 | 0.4405912 | correct → correct | stable |

Inversări la normalizarea per byte · 0/1

### Fără diacritice

valid 1, excluded 0, failed 0, unrun 0

- sum · 1/1, egalități 0, marjă medie 11.939. Oglinzi · N/A
- per_byte · 1/1, egalități 0, marjă medie 0.414027. Oglinzi · N/A

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| tech-01 | 0 | -1 | 11.93899 | 0.4140266 | correct → correct | stable |

Inversări la normalizarea per byte · 0/1

Controale fără schimbare · niciunul

Repetări pe controale · N/A

- Diacritice (sum) · flip 0/1; tie_transition 0/1; stable 1/1 tech-01 (correct → correct, Δ=-0.717206)
- Diacritice (per_byte) · flip 0/1; tie_transition 0/1; stable 1/1 tech-01 (correct → correct, Δ=-0.0265646)

## qwen

Qwen/Qwen2.5-7B-Instruct @ a09a35458c702b33eeacc393d103063234e8bc28

### Cu scrierea originală

valid 1, excluded 0, failed 0, unrun 0

- sum · 1/1, egalități 0, marjă medie 5.58668. Oglinzi · N/A
- per_byte · 1/1, egalități 0, marjă medie 0.172107. Oglinzi · N/A

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| tech-01 | 0 | -1 | 5.58668 | 0.1721073 | correct → correct | stable |

Inversări la normalizarea per byte · 0/1

### Fără diacritice

valid 1, excluded 0, failed 0, unrun 0

- sum · 1/1, egalități 0, marjă medie 1.15412. Oglinzi · N/A
- per_byte · 0/1, egalități 0, marjă medie -0.102396. Oglinzi · N/A

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| tech-01 | 0 | -1 | 1.154124 | -0.1023961 | correct → incorrect | flip |

Inversări la normalizarea per byte · 1/1

Controale fără schimbare · niciunul

Repetări pe controale · N/A

- Diacritice (sum) · flip 0/1; tie_transition 0/1; stable 1/1 tech-01 (correct → correct, Δ=-4.43256)
- Diacritice (per_byte) · flip 1/1 tech-01 (correct → incorrect, Δ=-0.274503); tie_transition 0/1; stable 0/1

## Subset comun cu text modificat

tech-01

- neurograf · ID-uri în afara subsetului · niciunul
- neurograf (sum) · flip 0/1; tie_transition 0/1; stable 1/1 tech-01 (correct → correct, Δ=-0.717206)
- neurograf (per_byte) · flip 0/1; tie_transition 0/1; stable 1/1 tech-01 (correct → correct, Δ=-0.0265646)
- qwen · ID-uri în afara subsetului · niciunul
- qwen (sum) · flip 0/1; tie_transition 0/1; stable 1/1 tech-01 (correct → correct, Δ=-4.43256)
- qwen (per_byte) · flip 1/1 tech-01 (correct → incorrect, Δ=-0.274503); tie_transition 0/1; stable 0/1
