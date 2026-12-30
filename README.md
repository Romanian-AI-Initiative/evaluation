# RAI · G4 · Evaluation & Benchmarking

**Sprint 01 · 4 ianuarie 2027 · Lead G4 — Lucian Blidar**

Ce se schimbă când modificăm scrierea textului sau regula de scorare, păstrând același model? Pentru primul sprint verificăm metoda pe 10 perechi minimale. Separat, investigăm scorarea numerică în `ro_gsm8k` și verificările de integritate împreună cu G2.

## De unde începem

1. [Cele cinci sarcini pentru Sprint 01](docs/sprint-01.md) pot fi copiate în GitHub Issues. Responsabilitățile sunt confirmate. Termenele intermediare și criteriile tehnice sunt propuneri.
2. [Protocolul pilotului](docs/protocol.md) fixează comparațiile și rezultatele pe care le păstrăm. Lucian centralizează deciziile pentru RAI Evaluation Framework v0.1.
3. [Cum contribuim](CONTRIBUTING.md) descrie fluxul de lucru. Directorul examples conține exclusiv date sintetice. Niciun scor nu provine de la modelele vizate.
4. Pentru contractul de date, consultați [exemplul de rezultat](examples/pair-result.json) și [cazurile de control](examples/controls.jsonl).
5. [Fișa comună ro_gsm8k](docs/ro-gsm8k.md) reunește cele 9 cazuri de scorare și maparea câmpurilor pentru G2.

## Ce prezentăm pe 4 ianuarie

Un exemplu reprodus de un coleg, rezultatele pe perechi, o verificare numerică, o demonstrație a protocolului cu G2 și limitele constatate. Raportăm separat ce este încă în lucru.

## Repere

- [BLiMP](https://aclanthology.org/2020.tacl-1.25/) — evaluarea prin perechi minimale.
- [Ueda et al. (2024)](https://aclanthology.org/2024.lrec-main.1410/) — efectul lungimii în tokeni.
- [SFT Dataset Quality Toolkit](https://github.com/Romanian-AI-Initiative/sft-quality-toolkit) — colaborare G2. Verificăm versiunea și funcțiile disponibile înainte de integrare.
