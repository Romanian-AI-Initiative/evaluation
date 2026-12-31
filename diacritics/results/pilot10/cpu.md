# G4 · 10 pairs · neurograf / qwen

## neurograf

Neurograf/Neurograf-6B-Instruct @ de34b54ff33fd6d35df400cea128a50abc7698ce

### Original spelling

valid 10, excluded 0, failed 0, unrun 0

- sum · 7/10, ties 0, mean margin 4.67905. Mirror pairs · both correct 2/5 fi, pos, same form 3/5 adj, pers, dem
- per_byte · 8/10, ties 0, mean margin 0.116391. Mirror pairs · both correct 3/5 fi, pos, dem, same form 2/5 adj, pers

| ID | Δ tokens | Δ bytes | Margin | Margin/byte | Sum → per byte | Change |
|---|---:|---:|---:|---:|---|---|
| fi-01 | 0 | 0 | 3.111399 | 0.09428481 | correct → correct | stable |
| fi-02 | 0 | 0 | 21.45966 | 0.5647278 | correct → correct | stable |
| adj-01 | 0 | -2 | -1.569911 | -0.298171 | incorrect → incorrect | stable |
| adj-02 | 0 | 2 | 2.813019 | 0.2232825 | correct → correct | stable |
| pos-01 | 0 | 1 | 4.864258 | 0.231304 | correct → correct | stable |
| pos-02 | 0 | -1 | 8.465379 | 0.1479056 | correct → correct | stable |
| pers-01 | 0 | -2 | -1.346995 | -0.2267475 | incorrect → incorrect | stable |
| pers-02 | 0 | 2 | 3.776976 | 0.2384913 | correct → correct | stable |
| dem-01 | 0 | -3 | 15.95528 | 0.1472032 | correct → correct | stable |
| dem-02 | 0 | 3 | -10.73857 | 0.04163116 | incorrect → correct | flip |

Flips after byte normalization · 1/10

### Without diacritics

valid 10, excluded 0, failed 0, unrun 0

- sum · 5/10, ties 0, mean margin 1.23112. Mirror pairs · both correct 1/5 pos, same form 3/5 fi, pers, dem
- per_byte · 5/10, ties 0, mean margin 0.0074444. Mirror pairs · both correct 1/5 pos, same form 3/5 fi, pers, dem

| ID | Δ tokens | Δ bytes | Margin | Margin/byte | Sum → per byte | Change |
|---|---:|---:|---:|---:|---|---|
| fi-01 | 0 | 0 | -4.197678 | -0.1447475 | incorrect → incorrect | stable |
| fi-02 | 0 | 0 | 17.81822 | 0.5090921 | correct → correct | stable |
| adj-01 | 0 | -1 | -6.160571 | -0.3897239 | incorrect → incorrect | stable |
| adj-02 | 0 | 1 | -3.087721 | -0.002124021 | incorrect → incorrect | stable |
| pos-01 | 0 | 1 | 4.095616 | 0.2337777 | correct → correct | stable |
| pos-02 | 0 | -1 | 6.926564 | 0.09283217 | correct → correct | stable |
| pers-01 | 0 | -1 | 8.923401 | 0.1538844 | correct → correct | stable |
| pers-02 | 0 | 1 | -6.588684 | -0.08548515 | incorrect → incorrect | stable |
| dem-01 | 0 | -2 | 17.89364 | 0.3945419 | correct → correct | stable |
| dem-02 | 0 | 2 | -23.31158 | -0.6876038 | incorrect → incorrect | stable |

Flips after byte normalization · 0/10

Unchanged controls · none

Repeated controls · N/A

- Diacritics (sum) · flip 4/10 fi-01 (correct → incorrect, Δ=-7.30908), adj-02 (correct → incorrect, Δ=-5.90074), pers-01 (incorrect → correct, Δ=10.2704), pers-02 (correct → incorrect, Δ=-10.3657); tie_transition 0/10; stable 6/10 fi-02 (correct → correct, Δ=-3.64143), adj-01 (incorrect → incorrect, Δ=-4.59066), pos-01 (correct → correct, Δ=-0.768642), pos-02 (correct → correct, Δ=-1.53881), dem-01 (correct → correct, Δ=1.93836), dem-02 (incorrect → incorrect, Δ=-12.573)
- Diacritics (per_byte) · flip 5/10 fi-01 (correct → incorrect, Δ=-0.239032), adj-02 (correct → incorrect, Δ=-0.225407), pers-01 (incorrect → correct, Δ=0.380632), pers-02 (correct → incorrect, Δ=-0.323976), dem-02 (correct → incorrect, Δ=-0.729235); tie_transition 0/10; stable 5/10 fi-02 (correct → correct, Δ=-0.0556357), adj-01 (incorrect → incorrect, Δ=-0.0915529), pos-01 (correct → correct, Δ=0.00247375), pos-02 (correct → correct, Δ=-0.0550734), dem-01 (correct → correct, Δ=0.247339)

## qwen

Qwen/Qwen2.5-7B-Instruct @ a09a35458c702b33eeacc393d103063234e8bc28

### Original spelling

valid 10, excluded 0, failed 0, unrun 0

- sum · 9/10, ties 0, mean margin 4.84174. Mirror pairs · both correct 4/5 fi, adj, pers, dem, same form 1/5 pos
- per_byte · 7/10, ties 0, mean margin 0.132562. Mirror pairs · both correct 2/5 fi, pers, same form 3/5 adj, pos, dem

| ID | Δ tokens | Δ bytes | Margin | Margin/byte | Sum → per byte | Change |
|---|---:|---:|---:|---:|---|---|
| fi-01 | 0 | 0 | 6.729558 | 0.203926 | correct → correct | stable |
| fi-02 | 0 | 0 | 8.483526 | 0.2232507 | correct → correct | stable |
| adj-01 | -1 | -2 | 2.956933 | -0.08318918 | correct → incorrect | flip |
| adj-02 | 1 | 2 | 3.106578 | 0.1713959 | correct → correct | stable |
| pos-01 | 0 | 1 | -2.859338 | -0.01939318 | incorrect → incorrect | stable |
| pos-02 | 0 | -1 | 9.517566 | 0.2482154 | correct → correct | stable |
| pers-01 | -1 | -2 | 4.829766 | 0.01227061 | correct → correct | stable |
| pers-02 | 1 | 2 | 2.015016 | 0.1241899 | correct → correct | stable |
| dem-01 | -1 | -3 | 7.762332 | -0.0696522 | correct → incorrect | flip |
| dem-02 | 1 | 3 | 5.875469 | 0.5146078 | correct → correct | stable |

Flips after byte normalization · 2/10

### Without diacritics

valid 10, excluded 0, failed 0, unrun 0

- sum · 6/10, ties 0, mean margin 2.85744. Mirror pairs · both correct 1/5 fi, same form 4/5 adj, pos, pers, dem
- per_byte · 7/10, ties 0, mean margin 0.0893625. Mirror pairs · both correct 2/5 fi, dem, same form 3/5 adj, pos, pers

| ID | Δ tokens | Δ bytes | Margin | Margin/byte | Sum → per byte | Change |
|---|---:|---:|---:|---:|---|---|
| fi-01 | 0 | 0 | 11.87195 | 0.4093778 | correct → correct | stable |
| fi-02 | 0 | 0 | 5.535656 | 0.1581616 | correct → correct | stable |
| adj-01 | 0 | -1 | -0.5439234 | -0.1292861 | incorrect → incorrect | stable |
| adj-02 | 0 | 1 | 3.916349 | 0.1824722 | correct → correct | stable |
| pos-01 | 0 | 1 | -8.248708 | -0.1619314 | incorrect → incorrect | stable |
| pos-02 | 0 | -1 | 9.092882 | 0.2372031 | correct → correct | stable |
| pers-01 | 0 | -1 | -7.192269 | -0.3655508 | incorrect → incorrect | stable |
| pers-02 | 0 | 1 | 8.417341 | 0.2897524 | correct → correct | stable |
| dem-01 | 0 | -2 | 8.27608 | 0.1529937 | correct → correct | stable |
| dem-02 | 0 | 2 | -2.550971 | 0.1204326 | incorrect → correct | flip |

Flips after byte normalization · 1/10

Unchanged controls · none

Repeated controls · N/A

- Diacritics (sum) · flip 3/10 adj-01 (correct → incorrect, Δ=-3.50086), pers-01 (correct → incorrect, Δ=-12.022), dem-02 (correct → incorrect, Δ=-8.42644); tie_transition 0/10; stable 7/10 fi-01 (correct → correct, Δ=5.1424), fi-02 (correct → correct, Δ=-2.94787), adj-02 (correct → correct, Δ=0.809771), pos-01 (incorrect → incorrect, Δ=-5.38937), pos-02 (correct → correct, Δ=-0.424684), pers-02 (correct → correct, Δ=6.40233), dem-01 (correct → correct, Δ=0.513748)
- Diacritics (per_byte) · flip 2/10 pers-01 (correct → incorrect, Δ=-0.377821), dem-01 (incorrect → correct, Δ=0.222646); tie_transition 0/10; stable 8/10 fi-01 (correct → correct, Δ=0.205452), fi-02 (correct → correct, Δ=-0.0650891), adj-01 (incorrect → incorrect, Δ=-0.0460969), adj-02 (correct → correct, Δ=0.0110762), pos-01 (incorrect → incorrect, Δ=-0.142538), pos-02 (correct → correct, Δ=-0.0110123), pers-02 (correct → correct, Δ=0.165563), dem-02 (correct → correct, Δ=-0.394175)

## Common subset with changed text

adj-01, adj-02, dem-01, dem-02, fi-01, fi-02, pers-01, pers-02, pos-01, pos-02

- neurograf · IDs outside the subset · none
- neurograf (sum) · flip 4/10 adj-02 (correct → incorrect, Δ=-5.90074), fi-01 (correct → incorrect, Δ=-7.30908), pers-01 (incorrect → correct, Δ=10.2704), pers-02 (correct → incorrect, Δ=-10.3657); tie_transition 0/10; stable 6/10 adj-01 (incorrect → incorrect, Δ=-4.59066), dem-01 (correct → correct, Δ=1.93836), dem-02 (incorrect → incorrect, Δ=-12.573), fi-02 (correct → correct, Δ=-3.64143), pos-01 (correct → correct, Δ=-0.768642), pos-02 (correct → correct, Δ=-1.53881)
- neurograf (per_byte) · flip 5/10 adj-02 (correct → incorrect, Δ=-0.225407), dem-02 (correct → incorrect, Δ=-0.729235), fi-01 (correct → incorrect, Δ=-0.239032), pers-01 (incorrect → correct, Δ=0.380632), pers-02 (correct → incorrect, Δ=-0.323976); tie_transition 0/10; stable 5/10 adj-01 (incorrect → incorrect, Δ=-0.0915529), dem-01 (correct → correct, Δ=0.247339), fi-02 (correct → correct, Δ=-0.0556357), pos-01 (correct → correct, Δ=0.00247375), pos-02 (correct → correct, Δ=-0.0550734)
- qwen · IDs outside the subset · none
- qwen (sum) · flip 3/10 adj-01 (correct → incorrect, Δ=-3.50086), dem-02 (correct → incorrect, Δ=-8.42644), pers-01 (correct → incorrect, Δ=-12.022); tie_transition 0/10; stable 7/10 adj-02 (correct → correct, Δ=0.809771), dem-01 (correct → correct, Δ=0.513748), fi-01 (correct → correct, Δ=5.1424), fi-02 (correct → correct, Δ=-2.94787), pers-02 (correct → correct, Δ=6.40233), pos-01 (incorrect → incorrect, Δ=-5.38937), pos-02 (correct → correct, Δ=-0.424684)
- qwen (per_byte) · flip 2/10 dem-01 (incorrect → correct, Δ=0.222646), pers-01 (correct → incorrect, Δ=-0.377821); tie_transition 0/10; stable 8/10 adj-01 (incorrect → incorrect, Δ=-0.0460969), adj-02 (correct → correct, Δ=0.0110762), dem-02 (correct → correct, Δ=-0.394175), fi-01 (correct → correct, Δ=0.205452), fi-02 (correct → correct, Δ=-0.0650891), pers-02 (correct → correct, Δ=0.165563), pos-01 (incorrect → incorrect, Δ=-0.142538), pos-02 (correct → correct, Δ=-0.0110123)
