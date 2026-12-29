# Sprint 01 · Cinci issue-uri propuse

Termen comun 4 ianuarie 2027. Pe 30 decembrie propunem să schimbăm un exemplu complet de intrare și ieșire. Pe 3 ianuarie verificăm ce putem reproduce. Responsabilii pot delega verificările.

## 1. Definirea protocolului și selecția benchmark-urilor

**Lucian Blidar** · Review propus de Alexandra și Mihai

- [ ] Documentează întrebarea, selecția testelor, metricile, condițiile de includere și separarea între evaluarea base și instruct.
- [ ] Stabilește cu Alexandra și Robert formatul de ieșire înainte de rularea completă. Verifică dacă primul token al textului este inclus în scor.
- [ ] Centralizează rezultatele, limitele și recomandarea pentru următorul sprint în RAI Evaluation Framework v0.1.

## 2. Construirea celor 10 perechi și a scriptului de scorare

**Alexandra Moldovan** · Review propus de Lucian, cu sprijin lingvistic G6 dacă este disponibil

- [ ] Pregătește un exemplu complet pentru Robert, apoi 10 perechi originale cu ID, fenomen, etichetă și justificare. Un al doilea cititor verifică ambele forme.
- [ ] Calculează log-probabilitatea însumată, marja brută și cea per byte, lungimile și preferința. Verifică inversarea semnului la schimbarea ordinii și egalitatea pentru texte identice.
- [ ] Predă scriptul, comanda și exemplele cu licența sau proveniența consemnată.

## 3. Rularea pilotului pe cele două modele

**Robert Vind-Gardoș** · Review propus de Alexandra

- [ ] Confirmă identificatorii exacți și accesul la log-probabilități. Folosește același flux de evaluare cu și fără diacritice pentru fiecare model.
- [ ] Rulează întâi o pereche. Extinde apoi la cele 10 ID-uri, două modele și două condiții. Marchează explicit combinațiile invalide, eșuate și nerulate.
- [ ] Atașează raportul per ID, comparația pe subsetul comun și o comandă de reproducere. Dacă resursele sunt limitate, publică acoperirea reală.

## 4. Reproducerea celor 9 cazuri semnalate în ro_gsm8k

**Vlad Udrescu** · Robert furnizează o singură fișă de cazuri, utilizabilă și de Mihai

- [ ] Leagă fiecare caz de ID-ul sursă, versiunea evaluatorului, ieșirea brută, extracția, referința, rezultatul observat și cel așteptat.
- [ ] Verifică întâi dacă diferența apare la extragere, interpretare numerică sau comparație. Marchează ce ai reprodus, ce rămâne ambiguu și ce nu ai putut reproduce.
- [ ] Scrie teste automate pentru cazurile verificate, inclusiv un control care trebuie respins. Documentează comanda și păstrează separat scorul original și cel revizuit.

## 5. Primul protocol de integritate G2–G4

**Mihai.Adrian** · Robert documentează câmpurile, Lucian verifică interpretarea

- [ ] Documentează versiunile train/eval și maparea câmpurilor din ro_gsm8k. Verifică ce acoperă deja toolkit-ul G2 la o revizie fixată.
- [ ] Definește separat verificările exacte, normalizate și aproximative, pragurile propuse, acoperirea și cazurile de review manual. Marchează funcțiile planificate care nu au fost rulate.
- [ ] Demonstrează pe date sintetice o suprapunere cunoscută și un control negativ cu același rezultat. Include în raport acoperirea, suspiciunile și limitele. Nu copia implementarea G2.
