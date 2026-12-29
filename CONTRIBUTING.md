# Cum lucrăm în G4

## De la idee la rezultat

1. Caută un issue existent. Dacă lipsește, notează întrebarea, responsabilul, ce livrezi și cum verificăm. Pentru o corectură minoră ajunge un PR.
2. Folosește un branch scurt, de exemplu `eval/minimal-pairs` sau `test/ro-gsm8k`. Folosește un fork dacă nu ai acces de scriere.
3. Deschide un PR cu o singură schimbare logică. Leagă issue-ul și cere review unui coleg care poate verifica rezultatul. Deschide un draft devreme dacă alt coleg depinde de formatul tău.
4. Pentru merge, propunem o aprobare independentă și trecerea testelor relevante. Dacă nu avem încă CI, atașăm comanda și rezultatul local. Autorul rezolvă observațiile. Reviewerul repetă un exemplu și notează ce a putut verifica.
5. Închide issue-ul cu linkul rezultatului, limitele și decizia. Documentează deciziile tehnice în GitHub și rezumă progresul pe Discord.

## Experimente

- Fixăm înainte de rulare datele, metricile, excluderile și comparațiile. O schimbare ulterioară se documentează cu versiune nouă și, dacă afectează comparația, repetăm rulările relevante. Explorările se etichetează separat.
- Păstrăm comanda, commit-ul, versiunea datelor, ID-urile și reviziile modelelor și tokenizerelor, mediul, hardware-ul, precizia, cuantizarea, seed-ul dacă este relevant și setările de context.
- Separăm datele brute de rezultate derivate. Păstrăm rezultatele per exemplu, inclusiv egalitățile, excluderile și erorile. Un caz nerulat nu este o predicție greșită.
- O eroare de scorare confirmată primește un test de regresie. Schimbările metodologice includ un exemplu înainte/după și justificarea alegerii.
- Nu publicăm chei, date personale neautorizate, seturi de test private, greutăți sau corpusuri fără drept de redistribuire. Folosim ID-uri, versiuni, exemple sintetice și instrucțiuni de acces. Verificăm și output-ul notebook-urilor.
- Pentru blocaje, lasă în issue ce ai încercat și de ce ai nevoie. Anunță pe Discord dacă întârzierea afectează un coleg. Nu e nevoie de raport zilnic.

Aceste reguli sunt propuse echipei. Șabloanele nu configurează automat protecția branch-urilor, CI sau aprobările.
