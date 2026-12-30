# Acordul dintre subiect și auxiliar

Ambele modele au preferat „Băiatul a plecat.” și „Băieții au plecat.” inclusiv după eliminarea diacriticelor. Pe fiecare sistem, marjele brute și cele pe byte au scăzut în toate cele patru comparații. Cele două perechi testează o singură familie de exemple.

## Cu diacritice → fără diacritice

Fiecare marjă este scorul formei corecte minus scorul celei greșite. Pentru coloana pe byte împărțim mai întâi fiecare scor la lungimea propriului text în UTF-8. O valoare pozitivă indică preferința pentru forma corectă.

| Mediu | Model | ID | Marjă (nats) | Marjă (nats/byte) |
|---|---|---|---:|---:|
| CPU local | neurograf | acord-01 | 17,6244 → 14,5058 | 0,7275 → 0,6043 |
| CPU local | neurograf | acord-02 | 5,8122 → 1,1421 | 0,5186 → 0,3285 |
| CPU local | qwen | acord-01 | 5,3733 → 4,4241 | 0,1749 → 0,0773 |
| CPU local | qwen | acord-02 | 7,4884 → 2,8239 | 0,4865 → 0,3023 |
| Colab T4 | neurograf | acord-01 | 17,9160 → 14,9157 | 0,7418 → 0,6264 |
| Colab T4 | neurograf | acord-02 | 5,6614 → 1,3888 | 0,5112 → 0,3440 |
| Colab T4 | qwen | acord-01 | 5,0813 → 4,2468 | 0,1593 → 0,0665 |
| Colab T4 | qwen | acord-02 | 8,2692 → 2,8121 | 0,5269 → 0,3007 |

## Reproducere

Cele două [perechi](input.jsonl) provin din [PR #9](https://github.com/Romanian-AI-Initiative/evaluation/pull/9). Am verificat textele și etichetele față de revizia `8bcae59`. Fișierul păstrează proveniența și linkul către a doua citire.

[Raport CPU](cpu/report.md) · [Raport Colab T4](t4/report.md). Fișierele JSON alăturate conțin configurațiile și log-probabilitățile pe token. Intrarea, reviziile modelelor și tokenii coincid între medii. Pe T4, Qwen a ținut stratul de embedding pe CPU. Comparăm marjele în cadrul aceleiași rulări.

Pentru a reface rapoartele din rădăcina proiectului, alege fișiere de ieșire noi.

```sh
python -m diacritics.report diacritics/results/acord/cpu/neurograf.json diacritics/results/acord/cpu/qwen.json -o acord-cpu.md
python -m diacritics.report diacritics/results/acord/t4/neurograf.json diacritics/results/acord/t4/qwen.json -o acord-t4.md
```
