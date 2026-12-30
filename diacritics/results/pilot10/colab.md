# G4 · 10 ID-uri · neurograf / qwen

## neurograf

Neurograf/Neurograf-6B-Instruct @ de34b54ff33fd6d35df400cea128a50abc7698ce

### Cu scrierea originală

valid 10, excluded 0, failed 0, unrun 0

- sum · 7/10, egalități 0, marjă medie 4.7171. Oglinzi · ambele corecte 2/5 fi, pos, aceeași formă 3/5 adj, pers, dem
- per_byte · 8/10, egalități 0, marjă medie 0.117816. Oglinzi · ambele corecte 3/5 fi, pos, dem, aceeași formă 2/5 adj, pers

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| fi-01 | 0 | 0 | 3.100554 | 0.09395617 | correct → correct | stable |
| fi-02 | 0 | 0 | 22.19972 | 0.5842031 | correct → correct | stable |
| adj-01 | 0 | -2 | -1.349734 | -0.2917379 | incorrect → incorrect | stable |
| adj-02 | 0 | 2 | 2.482424 | 0.2135093 | correct → correct | stable |
| pos-01 | 0 | 1 | 4.443691 | 0.2198682 | correct → correct | stable |
| pos-02 | 0 | -1 | 8.586176 | 0.1512287 | correct → correct | stable |
| pers-01 | 0 | -2 | -1.558724 | -0.2337648 | incorrect → incorrect | stable |
| pers-02 | 0 | 2 | 3.698439 | 0.237012 | correct → correct | stable |
| dem-01 | 0 | -3 | 16.13097 | 0.153196 | correct → correct | stable |
| dem-02 | 0 | 3 | -10.5625 | 0.05068501 | incorrect → correct | flip |

Inversări la normalizarea per byte · 1/10

### Fără diacritice

valid 10, excluded 0, failed 0, unrun 0

- sum · 5/10, egalități 0, marjă medie 1.2559. Oglinzi · ambele corecte 1/5 pos, aceeași formă 3/5 fi, pers, dem
- per_byte · 5/10, egalități 0, marjă medie 0.00853747. Oglinzi · ambele corecte 1/5 pos, aceeași formă 3/5 fi, pers, dem

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| fi-01 | 0 | 0 | -4.248128 | -0.1464872 | incorrect → incorrect | stable |
| fi-02 | 0 | 0 | 17.66487 | 0.5047107 | correct → correct | stable |
| adj-01 | 0 | -1 | -5.682048 | -0.3716537 | incorrect → incorrect | stable |
| adj-02 | 0 | 1 | -3.421019 | -0.01214306 | incorrect → incorrect | stable |
| pos-01 | 0 | 1 | 4.390592 | 0.2424731 | correct → correct | stable |
| pos-02 | 0 | -1 | 6.26695 | 0.07019949 | correct → correct | stable |
| pers-01 | 0 | -1 | 9.414703 | 0.1710141 | correct → correct | stable |
| pers-02 | 0 | 1 | -6.418228 | -0.08022035 | incorrect → incorrect | stable |
| dem-01 | 0 | -2 | 18.17773 | 0.4070415 | correct → correct | stable |
| dem-02 | 0 | 2 | -23.5864 | -0.69956 | incorrect → incorrect | stable |

Inversări la normalizarea per byte · 0/10

Controale fără schimbare · niciunul

Repetări pe controale · N/A

- Diacritice (sum) · flip 4/10 fi-01 (correct → incorrect, Δ=-7.34868), adj-02 (correct → incorrect, Δ=-5.90344), pers-01 (incorrect → correct, Δ=10.9734), pers-02 (correct → incorrect, Δ=-10.1167); tie_transition 0/10; stable 6/10 fi-02 (correct → correct, Δ=-4.53485), adj-01 (incorrect → incorrect, Δ=-4.33231), pos-01 (correct → correct, Δ=-0.0530992), pos-02 (correct → correct, Δ=-2.31923), dem-01 (correct → correct, Δ=2.04676), dem-02 (incorrect → incorrect, Δ=-13.0239)
- Diacritice (per_byte) · flip 5/10 fi-01 (correct → incorrect, Δ=-0.240443), adj-02 (correct → incorrect, Δ=-0.225652), pers-01 (incorrect → correct, Δ=0.404779), pers-02 (correct → incorrect, Δ=-0.317232), dem-02 (correct → incorrect, Δ=-0.750245); tie_transition 0/10; stable 5/10 fi-02 (correct → correct, Δ=-0.0794925), adj-01 (incorrect → incorrect, Δ=-0.0799158), pos-01 (correct → correct, Δ=0.0226049), pos-02 (correct → correct, Δ=-0.0810292), dem-01 (correct → correct, Δ=0.253846)

## qwen

Qwen/Qwen2.5-7B-Instruct @ a09a35458c702b33eeacc393d103063234e8bc28

### Cu scrierea originală

valid 10, excluded 0, failed 0, unrun 0

- sum · 9/10, egalități 0, marjă medie 4.67515. Oglinzi · ambele corecte 4/5 fi, adj, pers, dem, aceeași formă 1/5 pos
- per_byte · 7/10, egalități 0, marjă medie 0.129353. Oglinzi · ambele corecte 2/5 fi, pers, aceeași formă 3/5 adj, pos, dem

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| fi-01 | 0 | 0 | 5.759023 | 0.1745158 | correct → correct | stable |
| fi-02 | 0 | 0 | 7.496212 | 0.1972687 | correct → correct | stable |
| adj-01 | -1 | -2 | 3.248014 | -0.07261086 | correct → incorrect | flip |
| adj-02 | 1 | 2 | 3.056037 | 0.1686175 | correct → correct | stable |
| pos-01 | 0 | 1 | -2.931424 | -0.02181839 | incorrect → incorrect | stable |
| pos-02 | 0 | -1 | 9.892234 | 0.2608406 | correct → correct | stable |
| pers-01 | -1 | -2 | 4.451073 | 0.003013508 | correct → correct | stable |
| pers-02 | 1 | 2 | 1.675932 | 0.1150839 | correct → correct | stable |
| dem-01 | -1 | -3 | 8.418007 | -0.03772054 | correct → incorrect | flip |
| dem-02 | 1 | 3 | 5.686371 | 0.5063444 | correct → correct | stable |

Inversări la normalizarea per byte · 2/10

### Fără diacritice

valid 10, excluded 0, failed 0, unrun 0

- sum · 6/10, egalități 0, marjă medie 2.96638. Oglinzi · ambele corecte 1/5 fi, aceeași formă 4/5 adj, pos, pers, dem
- per_byte · 7/10, egalități 0, marjă medie 0.0936975. Oglinzi · ambele corecte 2/5 fi, dem, aceeași formă 3/5 adj, pos, pers

| ID | Δ tokeni | Δ bytes | Marjă | Marjă/byte | Sumă → per byte | Schimbare |
|---|---:|---:|---:|---:|---|---|
| fi-01 | 0 | 0 | 12.96587 | 0.4470989 | correct → correct | stable |
| fi-02 | 0 | 0 | 5.452271 | 0.1557792 | correct → correct | stable |
| adj-01 | 0 | -1 | -0.7059937 | -0.1358782 | incorrect → incorrect | stable |
| adj-02 | 0 | 1 | 3.62306 | 0.1721081 | correct → correct | stable |
| pos-01 | 0 | 1 | -8.240908 | -0.1618543 | incorrect → incorrect | stable |
| pos-02 | 0 | -1 | 9.392266 | 0.2468101 | correct → correct | stable |
| pers-01 | 0 | -1 | -7.879717 | -0.3908382 | incorrect → incorrect | stable |
| pers-02 | 0 | 1 | 8.566935 | 0.2944065 | correct → correct | stable |
| dem-01 | 0 | -2 | 8.462731 | 0.1617571 | correct → correct | stable |
| dem-02 | 0 | 2 | -1.972719 | 0.1475862 | incorrect → correct | flip |

Inversări la normalizarea per byte · 1/10

Controale fără schimbare · niciunul

Repetări pe controale · N/A

- Diacritice (sum) · flip 3/10 adj-01 (correct → incorrect, Δ=-3.95401), pers-01 (correct → incorrect, Δ=-12.3308), dem-02 (correct → incorrect, Δ=-7.65909); tie_transition 0/10; stable 7/10 fi-01 (correct → correct, Δ=7.20685), fi-02 (correct → correct, Δ=-2.04394), adj-02 (correct → correct, Δ=0.567023), pos-01 (incorrect → incorrect, Δ=-5.30948), pos-02 (correct → correct, Δ=-0.499968), pers-02 (correct → correct, Δ=6.891), dem-01 (correct → correct, Δ=0.0447239)
- Diacritice (per_byte) · flip 2/10 pers-01 (correct → incorrect, Δ=-0.393852), dem-01 (incorrect → correct, Δ=0.199478); tie_transition 0/10; stable 8/10 fi-01 (correct → correct, Δ=0.272583), fi-02 (correct → correct, Δ=-0.0414895), adj-01 (incorrect → incorrect, Δ=-0.0632674), adj-02 (correct → correct, Δ=0.00349058), pos-01 (incorrect → incorrect, Δ=-0.140036), pos-02 (correct → correct, Δ=-0.0140305), pers-02 (correct → correct, Δ=0.179323), dem-02 (correct → correct, Δ=-0.358758)

## Subset comun cu text modificat

adj-01, adj-02, dem-01, dem-02, fi-01, fi-02, pers-01, pers-02, pos-01, pos-02

- neurograf · ID-uri în afara subsetului · niciunul
- neurograf (sum) · flip 4/10 adj-02 (correct → incorrect, Δ=-5.90344), fi-01 (correct → incorrect, Δ=-7.34868), pers-01 (incorrect → correct, Δ=10.9734), pers-02 (correct → incorrect, Δ=-10.1167); tie_transition 0/10; stable 6/10 adj-01 (incorrect → incorrect, Δ=-4.33231), dem-01 (correct → correct, Δ=2.04676), dem-02 (incorrect → incorrect, Δ=-13.0239), fi-02 (correct → correct, Δ=-4.53485), pos-01 (correct → correct, Δ=-0.0530992), pos-02 (correct → correct, Δ=-2.31923)
- neurograf (per_byte) · flip 5/10 adj-02 (correct → incorrect, Δ=-0.225652), dem-02 (correct → incorrect, Δ=-0.750245), fi-01 (correct → incorrect, Δ=-0.240443), pers-01 (incorrect → correct, Δ=0.404779), pers-02 (correct → incorrect, Δ=-0.317232); tie_transition 0/10; stable 5/10 adj-01 (incorrect → incorrect, Δ=-0.0799158), dem-01 (correct → correct, Δ=0.253846), fi-02 (correct → correct, Δ=-0.0794925), pos-01 (correct → correct, Δ=0.0226049), pos-02 (correct → correct, Δ=-0.0810292)
- qwen · ID-uri în afara subsetului · niciunul
- qwen (sum) · flip 3/10 adj-01 (correct → incorrect, Δ=-3.95401), dem-02 (correct → incorrect, Δ=-7.65909), pers-01 (correct → incorrect, Δ=-12.3308); tie_transition 0/10; stable 7/10 adj-02 (correct → correct, Δ=0.567023), dem-01 (correct → correct, Δ=0.0447239), fi-01 (correct → correct, Δ=7.20685), fi-02 (correct → correct, Δ=-2.04394), pers-02 (correct → correct, Δ=6.891), pos-01 (incorrect → incorrect, Δ=-5.30948), pos-02 (correct → correct, Δ=-0.499968)
- qwen (per_byte) · flip 2/10 dem-01 (incorrect → correct, Δ=0.199478), pers-01 (correct → incorrect, Δ=-0.393852); tie_transition 0/10; stable 8/10 adj-01 (incorrect → incorrect, Δ=-0.0632674), adj-02 (correct → correct, Δ=0.00349058), dem-02 (correct → correct, Δ=-0.358758), fi-01 (correct → correct, Δ=0.272583), fi-02 (correct → correct, Δ=-0.0414895), pers-02 (correct → correct, Δ=0.179323), pos-01 (incorrect → incorrect, Δ=-0.140036), pos-02 (correct → correct, Δ=-0.0140305)
