# G4 · 1 pairs · neurograf / qwen

## neurograf

Neurograf/Neurograf-6B-Instruct @ de34b54ff33fd6d35df400cea128a50abc7698ce

### Original spelling

valid 1, excluded 0, failed 0, unrun 0

- sum · 1/1, ties 0, mean margin 12.6562. Mirror pairs · N/A
- per_byte · 1/1, ties 0, mean margin 0.440591. Mirror pairs · N/A

| ID | Δ tokens | Δ bytes | Margin | Margin/byte | Sum → per byte | Change |
|---|---:|---:|---:|---:|---|---|
| tech-01 | 0 | -1 | 12.65619 | 0.4405912 | correct → correct | stable |

Flips after byte normalization · 0/1

### Without diacritics

valid 1, excluded 0, failed 0, unrun 0

- sum · 1/1, ties 0, mean margin 11.939. Mirror pairs · N/A
- per_byte · 1/1, ties 0, mean margin 0.414027. Mirror pairs · N/A

| ID | Δ tokens | Δ bytes | Margin | Margin/byte | Sum → per byte | Change |
|---|---:|---:|---:|---:|---|---|
| tech-01 | 0 | -1 | 11.93899 | 0.4140266 | correct → correct | stable |

Flips after byte normalization · 0/1

Unchanged controls · none

Repeated controls · N/A

- Diacritics (sum) · flip 0/1; tie_transition 0/1; stable 1/1 tech-01 (correct → correct, Δ=-0.717206)
- Diacritics (per_byte) · flip 0/1; tie_transition 0/1; stable 1/1 tech-01 (correct → correct, Δ=-0.0265646)

## qwen

Qwen/Qwen2.5-7B-Instruct @ a09a35458c702b33eeacc393d103063234e8bc28

### Original spelling

valid 1, excluded 0, failed 0, unrun 0

- sum · 1/1, ties 0, mean margin 5.58668. Mirror pairs · N/A
- per_byte · 1/1, ties 0, mean margin 0.172107. Mirror pairs · N/A

| ID | Δ tokens | Δ bytes | Margin | Margin/byte | Sum → per byte | Change |
|---|---:|---:|---:|---:|---|---|
| tech-01 | 0 | -1 | 5.58668 | 0.1721073 | correct → correct | stable |

Flips after byte normalization · 0/1

### Without diacritics

valid 1, excluded 0, failed 0, unrun 0

- sum · 1/1, ties 0, mean margin 1.15412. Mirror pairs · N/A
- per_byte · 0/1, ties 0, mean margin -0.102396. Mirror pairs · N/A

| ID | Δ tokens | Δ bytes | Margin | Margin/byte | Sum → per byte | Change |
|---|---:|---:|---:|---:|---|---|
| tech-01 | 0 | -1 | 1.154124 | -0.1023961 | correct → incorrect | flip |

Flips after byte normalization · 1/1

Unchanged controls · none

Repeated controls · N/A

- Diacritics (sum) · flip 0/1; tie_transition 0/1; stable 1/1 tech-01 (correct → correct, Δ=-4.43256)
- Diacritics (per_byte) · flip 1/1 tech-01 (correct → incorrect, Δ=-0.274503); tie_transition 0/1; stable 0/1

## Common subset with changed text

tech-01

- neurograf · IDs outside the subset · none
- neurograf (sum) · flip 0/1; tie_transition 0/1; stable 1/1 tech-01 (correct → correct, Δ=-0.717206)
- neurograf (per_byte) · flip 0/1; tie_transition 0/1; stable 1/1 tech-01 (correct → correct, Δ=-0.0265646)
- qwen · IDs outside the subset · none
- qwen (sum) · flip 0/1; tie_transition 0/1; stable 1/1 tech-01 (correct → correct, Δ=-4.43256)
- qwen (per_byte) · flip 1/1 tech-01 (correct → incorrect, Δ=-0.274503); tie_transition 0/1; stable 0/1
