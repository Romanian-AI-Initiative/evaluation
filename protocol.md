# G4 · Protocol de pilot v0.2 pentru review

Ipoteza exploratorie este că unele preferințe se schimbă în funcție de scriere sau de regula de scorare. Înregistrăm criteriile înainte de rularea completă. Rezultatele verifică instrumentul și exemplele, fără a stabili o ierarhie generală între modele.

## 1. Control pentru preferința unei forme

În cele 10 perechi, includeți dacă este posibil două contexte în oglindă. Exemplu pentru acordul auxiliarului, cu poziția variantei corecte alternată în fișier.

| ID | A | B | Corectă |
|---|---|---|---|
| aux-01 | Elevul a venit. | Elevul au venit. | A |
| aux-02 | Elevii a venit. | Elevii au venit. | B |

Dacă modelul preferă mereu „a”, obține 1/2, dar preferința nu urmărește schimbarea numărului. Notați câte grupuri au ambele contexte corecte și câte aleg aceeași formă. Păstrați un ID de familie. Acest exemplu nu conține diacritice și poate servi drept control al stabilității, fără a intra în estimarea efectului diacriticelor.

## 2. Pregătirea perechilor

- Salvați originalul, apoi normalizați uniform la NFC și standardizați explicit ş/ţ în ș/ț, inclusiv majusculele. Pentru condiția fără diacritice aplicați doar transformările documentate pentru ă, â, î, ș și ț și majuscule.
- A doua persoană verifică dacă enunțurile rămân distincte și există exact o variantă acceptabilă în fiecare condiție. Exemplu de coliziune intenționată pentru testarea filtrului — „fată” și „față” devin „fata”.
- Etichetați cazurile identice între variante, ambigue, fără schimbare între condiții și invalide înainte de scorare. Păstrați motivul. O pereche neschimbată între condiții poate verifica stabilitatea, dar nu furnizează o intervenție asupra diacriticelor.
- Alternați poziția variantei corecte. Evaluați fiecare propoziție independent, în aceeași configurație. Păstrați ID-ul perechii la fiecare transformare.

## 3. Scorare

Modelele pilot sunt Neurograf-6B-Instruct și Qwen2.5-7B-Instruct. Fixați înainte de rulare modelul, revizia, tokenizerul, framework-ul și precizia. Aceasta este o probă de probabilitate a textului la două modele instruct. Nu măsoară respectarea instrucțiunilor și nu validează încă un checkpoint base RAI.

Folosiți teacher forcing pentru fiecare text. Definiți un context inițial fix și valid pentru fiecare model, de exemplu un BOS acceptat sau un prefix fix documentat. Verificați limita prefix–text la tokenizare. Mascați contextul, paddingul și tokenii speciali. Primul token al textului trebuie prezis din context. Nu includeți EOS sau conversația în scor. Mențineți modul eval, fără sampling. Documentați orice trunchiere sau eșec.

Pentru textul evaluat x, calculați L(x) ca suma log-probabilităților naturale ale tokenilor evaluați. B(x) este numărul de bytes UTF-8 ai exact aceluiași text, fără prefix. Nu folosiți loss-ul mediu drept sumă.

- Marja principală m = L(corect) − L(greșit).
- Marja secundară m_byte = L(corect)/B(corect) − L(greșit)/B(greșit). Nu împărțiți m la diferența de bytes.
- Salvați lungimile individuale și diferențele cu convenția corect minus greșit. Marja per byte folosește logaritm natural și este în nats/byte.
- Pentru fiecare regulă, un semn pozitiv înseamnă preferință corectă, zero egalitate, semn negativ preferință greșită. Folosiți valorile nerotunjite. Revedeți cazurile foarte apropiate de zero și consemnați precizia.
- Pentru fiecare model și condiție, raportați câștiguri / perechi valide, egalități, marja medie, valori individuale și număr de excluse, eșuate și nerulate. Egalitățile rămân la numitor și nu sunt câștiguri. Dacă nu există cazuri valide, raportați N/A.

## 4. Ce se schimbă și ce rămâne fix

| Întrebare | Păstrăm fix | Modificăm | Raportăm |
|---|---|---|---|
| Depinde de scorare? | Model, pereche, text și log-probabilități | Sumă sau per byte | ID-uri cu inversări și tranziții la egalitate |
| Depinde de diacritice? | Model, ID și regulă de scorare | Forma textului | Corect → greșit, greșit → corect, egalități și diferențe de marjă |
| Este stabilă implementarea? | Text, model, configurație | Ordinea A/B | Identitatea variantei preferate după reordonare |

Planificați 10 × 2 × 2 = 40 de înregistrări pereche–model–condiție. Cele două reguli utilizează aceleași log-probabilități. Nu sunt 40 de exemple independente. Comparați efectul diacriticelor pe ID-urile valide în ambele condiții, cu text schimbat. Pentru comparația directă între modele folosiți aceeași selecție. Raportați separat numitorii și ID-urile excluse. O inversare după normalizare nu izolează cauzal efectul tokenizerului.

## 5. ro_gsm8k și G2

Păstrați o fișă comună per ID cu versiunea, enunțul, rezolvarea, referința, ieșirea brută, extracția, convenția numerică și verdictul. Pentru date restricționate folosiți referințe de acces în loc de conținut. Nu presupuneți că punctul este mereu separator de mii.

Pentru integritate, comparați separat enunțurile și rezolvările. Același răspuns numeric, luat izolat, nu justifică un verdict de contaminare. Pentru fiecare verificare marcați exactă, normalizată sau aproximativă, transformările și pragurile, câmpurile, numărul verificat din total și statutul. Nu raportați „zero suprapuneri” pentru o verificare nerulată. Folosiți exemplele sintetice pentru a valida verificările implementate. Un rezultat pe exemple sintetice nu demonstrează că datele reale sunt curate.
