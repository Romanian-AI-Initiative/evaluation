| Run | Rule | Original | Stripped | Correct → incorrect | Incorrect → correct | Tie transitions |
|---|---|---:|---:|---|---|---|
| cpu-bf16-neurograf | Raw | 7/10 | 5/10 | fi-01, adj-02, pers-02 | pers-01 | — |
| cpu-bf16-neurograf | Per byte | 8/10 | 5/10 | fi-01, adj-02, pers-02, dem-02 | pers-01 | — |
| cpu-bf16-qwen | Raw | 9/10 | 6/10 | adj-01, pers-01, dem-02 | — | — |
| cpu-bf16-qwen | Per byte | 7/10 | 7/10 | pers-01 | dem-01 | — |
| t4-bf16-neurograf | Raw | 7/10 | 5/10 | fi-01, adj-02, pers-02 | pers-01 | — |
| t4-bf16-neurograf | Per byte | 8/10 | 5/10 | fi-01, adj-02, pers-02, dem-02 | pers-01 | — |
| t4-bf16-qwen | Raw | 9/10 | 6/10 | adj-01, pers-01, dem-02 | — | — |
| t4-bf16-qwen | Per byte | 7/10 | 7/10 | pers-01 | dem-01 | — |
| fresh-bf16-qwen-small | Raw | 7/10 | 4/10 | fi-01, adj-02, pers-02 | — | — |
| fresh-bf16-qwen-small | Per byte | 6/10 | 5/10 | fi-01, adj-02 | dem-01 | — |
