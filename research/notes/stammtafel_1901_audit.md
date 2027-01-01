# Audit — Stammtafel der Familie Springorum (stand ca. 1901)

## Bron en methode

- **Bestand:** `resources/secondary/stammtafel/stammtafel_der_familie_sprinsorum.pdf` (15 PDF-pagina’s).
- **Bronrecord:** `stammtafel_springorum_1901`, `source_type: secondary`; er bestond geen eerder record.
- De bestandsnaamvariant **sprinsorum** is geen aanleiding voor een aparte familienaam. Auteur en exact drukjaar zijn niet vastgesteld; “ca. 1901” is daarom een benaderende stand, geen exacte publicatiedatum.
- De OCR is deels onbetrouwbaar. De relevante pagina’s **6, 7, 8, 10, 11, 13 en 14** zijn visueel gelezen. Deze audit is geen volledige transcriptie en importeert geen nieuwe zijtakken.

## Bevestiging van de drie Unna-correcties uit Höfken II

| Correctie | Wat de Stammtafel toont | Beoordeling |
|---|---|---|
| **Bernhard Diedrich 1731 versus 1747 splitsen** | PDF 10 heeft nr. 1 **Bernhard Diedrich Springorum, \*1731, †29.7.1797**. PDF 11 heeft afzonderlijk nr. 7 **Bernhard Diedrich, gt. 22.12.1747**, met peter Mailand aus Wickede. | **Ondersteund.** Twee afzonderlijke entries bevestigen de splitsing; huwelijk, overlijden en nakomelingen van 1731 horen niet zonder meer bij 1747. |
| **Bernhard Thomas 1767–1838 als tussengeneratie** | PDF 14 heeft nr. 2 **Bernhard Thomas Springorum, \*3.10.1767 in Unna, †?5.1838 in Krefeld**, schuhmachermeister, met een eigen nakomelingenreeks. PDF 13–14 bevat Friedrich, Wilhelm en Johann Heinrich in die vervolgreeks; PDF 11 plaatst Thomas Melchior in de Unna-kinderenreeks. | **Ondersteund als secundaire reconstructie.** De tabel bevat de ontbrekende generatie tussen Thomas Melchior en de drie zonen. Afwijkende GEDCOM-levensdata zijn niet overgenomen. |
| **David Heinrich 1757 onder Bernhard Diedrich/Friedrich 1693** | PDF 7 noemt **Bernhard Diedrich (Friedrich) Springorum, 1693–1788 in Unna**. PDF 10–11 volgt de kinderenreeks nrs. 1–10; nr. 10 is **David Heinrich Springorum**. Deze reeks stemt qua samenstelling overeen met de familie die Höfken II aan Bernhard Friedrich toekent. | **Ondersteund.** David Heinrich wordt zo niet als zoon van Bernhard Gottfried 1740 gepresenteerd. “Bernhard Diedrich (Friedrich)” is een naamvariant en geen extra persoon om samen te voegen. |

Deze bevestigingen blijven **secundair**; ze zijn geen primaire verificatie van de ouder-kindrelaties.

## Maria Küppers aus Krefeld

PDF 14 vermeldt bij Bernhard Thomas letterlijk:

> **h.: Maria Küppers aus Krefeld**

Dat is een directe secundaire vermelding van haar als **echtgenote van Bernhard Thomas**. De partnerrelatie is daarom in beide persoonsrecords opgenomen als **`secondary_only`** met verwijzing naar `stammtafel_springorum_1901`.

De oudere GEDCOM-koppeling aan **Thomas Melchior** is teruggebracht tot **`hypothesis`**: een gebruikersstamboom is geen bewijs en de Stammtafel noemt een andere partner. De bestaande moederrelaties van Marie Küppers met **Friedrich, Wilhelm en Johann Heinrich** blijven eveneens **`hypothesis`**. De Stammtafel is daaraan als ondersteunende bron toegevoegd, maar een vermelde echtgenote is op zichzelf geen primair moederschapsbewijs. Er is niets naar `proven_primary` gepromoveerd.

## Spanningen en afwijkende lezingen

| Onderwerp | Stammtafel | Andere lezing / primair bewijs | Gevolg in het datamodel |
|---|---|---|---|
| **Doop David Heinrich** | PDF 11: **“gt. 10. 6. 1757”** | Höfken II, PDF 60 en 64 / gedrukt pp. 54 en 58: **16.6.1757**. Er is geen primaire doopscan van David in `resources/primary/`. | Nieuwe claim `clm_david_heinrich_doopdatum_1757` (**conflict**). Het doopevent blijft **`secondary_only`** met beide lezingen; geen datum gepromoveerd. |
| **Johann Bernhard sr.** | PDF 6: **\*1696 in Wickede**, zonder exacte dag | Primaire grafplaat Springorum–Brenschede: **“GEBOHRN 1695 DEN 4 FEBE”**. | De primaire lezing **4 februari 1695** blijft leidend (`proven_primary`). De Stammtafel-jaarlezing 1696 is als afwijkende secundaire lezing aan het geboorteevent toegevoegd. |
| **Bochumer primissarii** | PDF 8, koptekst: **“Johann Spr. 1635–1668 kath. Geistlicher (Primissar) zu Bochum; Jodokus Spr. ebenso 1671–1678”** | Primaire Marienborn-instrumenten noemen Johann nog in **1670/1671** en posthuum in een akte uit **1682**. | De Stammtafel versterkt alleen de secundaire positie in `clm_johann_primissarius_bochum_chronology`. Het bestaande conflict onder **RB-007** blijft open. |

## Resultaat en vervolg

- **+1 secundair bronrecord**, **+1 datumconflictclaim**, **0 nieuwe personen** en **0 nieuwe events**.
- Bestaande personen, relaties en events zijn alleen met deze bron en toelichting aangevuld; de drie moederschapshypothesen zijn niet gepromoveerd.
- **RB-005:** primaire doopregistratie Unna (juni 1757) blijft nodig voor 10 versus 16 juni; Krefeldse huwelijks- en gezinsakten blijven nodig voor Maria Küppers en het moederschap.
- **RB-007:** de koptekst is een late secundaire herhaling en geen oplossing voor de primaire Marienborn-chronologie.
