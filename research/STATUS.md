# Project Springorum — Actueel Status- en Onderzoeksoverzicht

- **Snapshot:** actuele **niet-gecommitte werkboom** bovenop `0ee304a`, na de GEDCOM-herclassificatie naar `legacy_import`/`unverified`, de schema- en validatorupdate en de viewerbuild met zichtbare relatie-bewijskracht. De strikte validatie van deze werkboom is opnieuw gedraaid; er is voor deze update geen commit gemaakt.
- **Single Source of Truth:** `data/` (`persons/`, `events/`, `sources/`, `claims/`).
- **Referentie-anker:** `reinhard_springorum_1593` (`generation: 0`).
- **Onderzoeksbasis:** `research/research_backlog.yaml` (16 items) en `research/notes/primary_sources_audit.md` (502 bestanden, t/m Batch N en RB-001).
- **Kernprincipes:** zie `AGENTS.md` en `data/SCHEMA.md`; `resources/` blijft strikt read-only.

---

## 1. Huidige stand & kerncijfers

### Datamodel (`data/`)

| Entiteit | Totaal | Uitsplitsing |
|---|---:|---|
| **Personen** (`data/persons/`) | **554** | **551** niet als `living: true` gemarkeerd · **3** met `living: true` |
| — *Generatie-ankering* | **554** | **44** met vaste `generation` t.o.v. Reinhard (0) · **510** met `estimated_generation` (± marge) |
| **Gebeurtenissen** (`data/events/`) | **1.268** | **258** `proven_primary` · **245** `secondary_only` · **758** `unverified` · **6** `hypothesis` · **1** `conflict` |
| — *Per event-type* | **1.268** | `birth`: 438 · `death`: 323 · `baptism`: 227 · `marriage`: 152 · `mention`: 47 · `burial`: 46 · `office`: 16 · `property`: 14 · `will`: 3 · `other`: 1 · `residence`: 1 |
| **Bronnen** (`data/sources/`) | **225** | **205** `primary` · **16** `secondary` · **1** `manuscript` (NAP 1965) · **1** `online_database` (springorum.nl) · **1** `dna` (MyHeritage DNA 2025) · **1** `legacy_import` (GEDCOM) |
| **Claims** (`data/claims/`) | **13** | **1** `proven_primary` · **0** `secondary_only` · **6** `hypothesis` · **6** `conflict` |

`gedcom_springorum_2026` is nu `legacy_import`: een ruwe schets van eigen eerder onderzoek en géén onafhankelijke bewijsbron. Alle **2.516** GEDCOM-verwijzingen zijn als herkomst- en zoekhint behouden. De 758 uitsluitend GEDCOM-ondersteunde events, 408 ouderrelaties en 199 partnerrelaties zijn van `secondary_only` naar `unverified` omgezet; bestaande `hypothesis`- en `conflict`-statussen zijn intact. Omdat 206 vaste generations uitsluitend op die ouderlinks steunden, zijn zij volgens de generationsregel omgezet naar `estimated_generation` met behoud van de waarde, marge 1 en een expliciete legacy-basis.

De validatie van de actuele werkboom meldt **7 open bronconflicten**: **6 claims** met status `conflict` plus **1 event** (`evt_mention_schriver_springorum_1518`). Dit is een andere telling dan de 16 onderzoeksitems in de backlog.

### Relaties en viewer-tellingen

Onderstaande statussen voor YAML betreffen **vermeldingen**, niet noodzakelijk unieke relaties. Partnervermeldingen kunnen reciproque zijn of alleen een naam zonder bestaande `person_id` bevatten.

| Relatie / telling | `proven_primary` | `secondary_only` | `unverified` | `hypothesis` | `conflict` | Totaal |
|---|---:|---:|---:|---:|---:|---:|
| **Ouder-kind** (`parents`, YAML-vermeldingen) | **176** | **109** | **408** | **11** | **0** | **704** |
| **Partner** (`spouses`, YAML-vermeldingen) | **86** | **94** | **199** | **4** | **2** | **385** |
| **Publieke viewer: `parent_child`-edges** | **176** | **105** | **408** | **11** | **0** | **700** |
| **Publieke viewer: `spouse`-edges** | **42** | **50** | **92** | **2** | **1** | **187** |
| **Publieke viewer: `identity`-edges** | **0** | **0** | **0** | **2** | **0** | **2** |

- Partneredges dedupliceren reciproque YAML-vermeldingen. Bij afwijkende statussen aan beide kanten bepaalt de sterkste onafhankelijke status de lijn; een open conflict blijft zichtbaar. Daarom zijn de 199 `unverified`-partnervermeldingen in YAML niet één-op-één gelijk aan de 92 publieke `unverified`-partneredges.
- In YAML zijn **188 unieke partnerparen** met een bestaande `person_id` te dedupliceren. De huidige publieke viewer heeft **187 `spouse`-edges** na het privacyfilter.
- Het huidige HTML-bestand is **`public_omit`**: **551 personen**, **3** levende personen gefilterd en **889 edges** in totaal (700 parent, 187 spouse, 2 identity). Vier ouderlinks en één partnerpaar vallen door dat filter weg; dit is geen wijziging in `data/`.
- Het HTML-bestand bevat **225 bronnen** en **13 claims**. Relatielijnen tonen bewijskracht via kleur, dikte en lijnstijl; de 500 publieke `unverified`-edges zijn lichtgrijs gestippeld (`4 4`, 1 px). De legenda filtert alle statussen inclusief partnerlijnen.

### De drie eilanden in de huidige publieke viewer

| Eiland | Branches in `data/` | Personen in data | Personen in publieke viewer | Koppeling met Reinhard (0) |
|---|---|---:|---:|---|
| **Vroeg- & 17e-eeuws Bochum** (`bochum`) | `bochum_early` (20), `bochum_17c` (3) | **23** | **23** | RB-001-relaties zijn hypothesen; geen vaste ouderlijn naar Reinhard |
| **Dortmund & Kirchende** (`dortmund_kirchende`) | `dortmund_kirchende` | **374** | **374** | Ankerlijn vanaf `reinhard_springorum_1593` (`0`) |
| **Herbern, Henrichenburg & Amsterdam** (`henrichenburg_nl`) | `henrichenburg_nl` | **157** | **154** | RB-002-identiteit is een hypothese; drie levende personen worden publiek weggefilterd |
| **Totaal** | — | **554** | **551** | — |

### Privacy-afhandeling (`living: true`)

- `data/SCHEMA.md`, `scripts/validate_tree.py` en `scripts/build_viewer.py` ondersteunen `living: true`, een publieke weglaatmodus, een geanonimiseerde modus en een lokale privé-build.
- Het **aanwezige** `site/stamboom_viewer.html` is **`public_omit`** en bevat geen levende personen. Een lokale build met `--include-living` kan alle **554** datapersonen tonen; `--anonymize-living` behoudt de structuur zonder privé-gegevens.
- Voor deze GEDCOM-update is de publieke viewer opnieuw gegenereerd; de privacymodus en het aantal gefilterde levende personen zijn ongewijzigd.

---

## 2. Voltooide mijlpalen en batches A–N

De batchresultaten hieronder komen uit `research/notes/primary_sources_audit.md`; het betreft historische batchmutaties die niet opnieuw bij de huidige totalen mogen worden opgeteld.

| Batch / mijlpaal | Omvang en resultaat |
|---|---|
| **Fundament t/m viewer en GEDCOM/privacy** | YAML-schema en validator, zelfstandige stamboomviewer, RB-001/RB-002-kernonderzoek, uitbreiding `henrichenburg_nl`/RB-016, GEDCOM-audit en privacymodi vormen de eerdere basis. De actuele aantallen staan uitsluitend in sectie 1. |
| **Batches A–E** | **42 kernscans** voor de directe lijn 1717–1971: Henrichenburg St. Lambertus en Amsterdamse DTB/BS (gezin Johann Joseph, Joan Willem, Doortje/Gerrit, directe lijn 1844–1945 en directe echtgenotes). |
| **Batch F — RB-016 Batch 1** (`5b418cb`) | Alle **29 archiefkaarten** en overige Amsterdamse/Baarnse BS-akten: **+64 bronrecords** (63 primary, 1 secondary), **+106** bestaande events gepromoveerd, **+70** ouder-kindrelaties en **+30** partnerparen gepromoveerd; 28 kaarten gekoppeld, 1 uitgesloten. |
| **Batch G — RB-016 Batch 2** (`8a62ea8`) | Henrichenburg-zijtak Joannes Henricus Josephus (1753): **+17 primary**, **+1** persoon (`henricus_springorum_1800`), **+25** `proven_primary` events, **+20** ouder-kindrelaties en **+2** huwelijken gepromoveerd. |
| **Batch H — RB-016 Batch 3** (`a3a7e2c`) | Maritieme dossiers Barend/Didrig/VOC en vroeg-Amsterdam 1755/1758: **+13 bronrecords** (11 primary, 2 secondary), **+1** persoon, **+8** primary events en **+1** VOC-hypothese; alle 6 VOC-bestanden uit Hamburg/Elmshorn uitgesloten. |
| **Batch I** (`30f0bac`) | Huwelijken/proclamaties, grafschriften Kirchende en Marienborn: **+10 primary**, **+4 personen**, **+9 nieuwe events** (8 primary, 1 secondary), **+4 claims** (1 hypothese, 3 conflicten), plus promoties van bestaande events/relaties. Marienborn kreeg een eigen persoonsrecord voor de primissarius; geen merge met Pastor Johannes. |
| **Batch J** (`d9db51c`) | Geboorte-/overlijdensregisters, kerkboeken Henrichenburg en Herdecke 1742: **+7 primary**, **0 nieuwe personen/events**, 9 bestaande events met indexbron aangevuld en 5 uitsluitingen. KB001b_3 blijft deels gekoppeld wegens de niet-toegewezen getuige `J. Springorum`. |
| **Batch K — `dopen_en_getuigen` Batch 1** (`2eae903`) | 12 bestanden/11 unieke doopbronnen (1726–1809): **+11 primary**, 13 bestaande events en 14 ouder-kindrelaties gepromoveerd, 1 duplicaatauitsnede deels gekoppeld. De 9 getuigenscans zijn daarna in Batch L verwerkt. |
| **Batch L — `dopen_en_getuigen` Batch 2** (`d45b80f`) | Alle **9 getuigenscans** (1770–1778): **+9 primary**, **+8 mention-events** (4 primary, 4 hypothese), **+1** losse persoon (`elis_lutiana_springorum`). 4 scans zijn geheel en 5 deels gekoppeld; de map heeft **0 open bestanden**. Open identificaties en Issabel/Elis blijven bewust open. |
| **Batch M — `overige_akten`** (`5adefa7`) | Alle **8 bestanden**: **+7 primary**, **+7 primary mention-events**, **+1 conflictclaim** voor Petrus/Pieter, 1 bestaand geboorteevent en 2 ouderrelaties gepromoveerd, 2 bestaande geboorteevents aangevuld, 0 nieuwe personen en 1 uitsluiting (Hendrik Sprinkhoorn uit Hannover). Map heeft **0 open bestanden**; het voornaamconflict blijft open. |
| **Batch N — `archiefregister_1766`** (`109a528`) | **+1 primary** (`archiefregister_1766_part0002_proclamatie_1772`), **0 nieuwe events**; bestaand 1772-event aangevuld. Part0002 PDF p. 43/folio 69 is volledig gekoppeld; part0001 PDF p. 9 heeft een positieve indexverwijzing en is deels gekoppeld; part0003–part0007 zijn negatief via de index. Alle **7 delen zijn administratief afgerond**. Een negatief indexresultaat sluit getuige-/oudervermeldingen in niet-doorzoekbare scans **niet** uit. |
| **Secundaire audit Stammtafel ca. 1901** (`cc5e75b`) | `stammtafel_springorum_1901` geregistreerd als `secondary`. De audit bevestigt de Unna-correcties: Bernhard Diedrich 1731 versus 1747, tussengeneratie Bernhard Thomas 1767–1838 en David Heinrich (1757) onder Bernhard Diedrich/Friedrich (1693). Maria Küppers aus Krefeld is uitsluitend een ondersteunende `secondary_only`-bronverwijzing. David Heinrichs doopdatum 10 versus 16 juni 1757 blijft een secundair conflict; ook Johann Bernhard sr. (1696 versus grafplaat 4 feb. 1695) en de secundaire koptekst over Johann (1635–1668) en Jodocus (1671–1678) blijven aandachtspunten. |
| **RB-001-modelupdates** (`ca5b30f`, `c7851e6`) | `clm_sibertus_reinhard_relation` ging van `conflict` naar `hypothesis`; `clm_sibertus_parent_johann_ii` en de ouderlink naar Johann II gingen van `secondary_only` naar `hypothesis`. Geen nieuwe Sibertus-persoon aangemaakt. Hermann (1637) versus Philipp Hermann blijft primair beslecht; externe archiefvragen blijven open. |
| **Viewerfix hypothese-links** (`fcf3963`) | Hypothese-ouderlinks worden algemeen als generatiesprong behandeld in de viewerlayout; geen wijziging in `data/`. De publieke data-tellingen blijven 551 personen en 889 edges. |
| **GEDCOM legacy-herclassificatie** (werkboom, nog geen commit) | `gedcom_springorum_2026` → `legacy_import`; **758 events**, **408 ouderrelaties** en **199 partnerrelaties** → `unverified`. Alle 2.516 GEDCOM-hints behouden. **206** afhankelijke vaste generations → `estimated_generation`. Validator dwingt onafhankelijke bronnen af; viewer toont nieuwe badges, filters en relatie-lijnstijlen. Website en tweede GEDCOM blijven bewust voor een vervolgstap. |

---

## 3. Belangrijkste genealogische en bronkritische bevindingen

1. **Primair vastgesteld:** Hermann (ged. 6 apr. 1637, begr. 2 sept. 1637) is een jong gestorven zuigeling van Reinhard en is primair gescheiden van de Bochumse notaris Philipp Hermann (`clm_hermann_vs_philipp_hermann`: `proven_primary`). Reinhards begrafenis op 27 sept. 1666 noemt geen ouders of leeftijd.
2. **RB-001 is geen bewezen filiatie:** Sibertus–Reinhard (vader-zoon, broer/halfbroer of onbewezen) en Johann II → Sibertus (zoonlezing versus Höfken I's open “broer oder Sohn”) zijn hypothesen. Definitief bewijs wacht onder meer op de Bochumse Stadtrechnung 1620, Bürgerbuch 1650, Mallinckrodt Bd. 2 nrs. 658/685/976/1124 en Archiv Brünninghausen.
3. **Marienborn/RB-007 — datering expliciet onzeker:** de lehnbrief heeft **bestandsnaam 1670** maar een **slotlezing november 1671**; het revers vermeldt **19 november zonder betrouwbaar jaartal** (“19 nov. zonder jaar”). De akte uit **1682** noemt Johann alleen posthuum en bewijst geen exacte sterf- of begraafdatum. Er is geen bewezen merge met Pastor Johannes (1625).
4. **Primaire scans krijgen voorrang; GEDCOM is geen bewijs:** eigen GEDCOM-exporten zijn `legacy_import`. Uitsluitend hieruit overgenomen gegevens zijn `unverified`; `INDI`/`FAM`-ID's en afwijkende oude data/plaatsen blijven alleen als herkomst- en zoekhint bewaard. Pas na bevestiging door een echte primaire of secundaire bron mag de status verhogen. Geboorte/doop en overlijden/begrafenis zijn strikt gescheiden in het YAML-model.
5. **Uitgesloten of niet samengevoegd:** onder meer zes VOC-Springhorn/Sprinkhoorn-bestanden uit Hamburg/Elmshorn en Hendrik Sprinkhoorn uit Hannover. Naamovereenkomst alleen leidt niet tot een merge.
6. **Open bronkritische vragen uit Batches I–N:** Strijk 1742 versus Elisabeth Springori 1758 (hypothese), ‘Jongman’ versus Eva Kaa (conflict), Anna Eva 3 okt./16 okt./3 nov. 1739 (conflict), Marienborn-chronologie/inventaris, de getuige `J. Springorum` van 27 juli 1741, Petrus Jacobus versus Pieter Johannes en David Heinrich 10 versus 16 juni 1757.

### Actieve claims en primair beslechte claim (`data/claims/`, alle 13)

| Claim ID | Status | Backlog | Kern van de kwestie |
|---|---|---|---|
| `clm_anna_eva_steinhaus_geboortedatum` | **`conflict`** | — | Anna Eva Catharina Gertrud Steinhaus: 3 okt. 1739 (GEDCOM-legacyhint), 16 okt. 1739 (Höfken II) of 3 nov. 1739 (onzekere grafische transcriptie). |
| `clm_david_heinrich_doopdatum_1757` | **`conflict`** | `RB-005` | Doop David Heinrich: 10 juni 1757 (Stammtafel) versus 16 juni 1757 (Höfken II); beide secundair, geen primaire doopscan. |
| `clm_hermann_vs_philipp_hermann` | **`proven_primary`** | `RB-001` | **Primair beslecht:** Hermann (1637) en notaris Philipp Hermann zijn twee verschillende personen. |
| `clm_joan_diederich_jongman_vs_eva_kaa` | **`conflict`** | `RB-015` | Consentakte 30 mei 1772 noemt Joan Diederik ‘Jongman’; doop Johanna Maria 1754 noemt Johan Diderik en Eva Kaa als ouders. Doop bewijst geen huwelijksvoltrekking. |
| `clm_johann_primissarius_bochum_chronology` | **`conflict`** | `RB-007` | Secundair Johann 1635–1668/Jodocus 1671–1678 versus primaire vermeldingen in november 1670/1671 en een posthume akte uit 1682; exacte datering blijft onzeker. |
| `clm_johannes_spouse_clara_reinermann` | **`hypothesis`** | `RB-006` | Naam echtgenote Pastor Johannes niet overgeleverd; ‘Clara Reinermann’ komt uitsluitend uit een onbevestigde MyHeritage Smart Match. |
| `clm_margarete_maiden_name` | **`conflict`** | `RB-004` | Margarete, vrouw van Johann I: ‘Margrete, Eluden’/‘Margaretha Bluden’ versus ‘Margarete von der Hembecke’. |
| `clm_nese_schriver_descent` | **`hypothesis`** | `RB-003` | Vroege Bochumse lijn via Nese Springorum × Johann Schriver II → Johann Schriver genannt Springorum × Anna von Eickel; de Schriver-vermelding heeft bovendien een datumconflict 1513/1518. |
| `clm_petrus_springorum_1861_voornaam` | **`conflict`** | `RB-016` | Twee patientenregisters lezen Petrus Jacobus, één Pieter Johannes; GEDCOM’s Petrus Johannus is alleen een legacy-hint en krijgt geen voorrang. |
| `clm_sibertus_parent_johann_ii` | **`hypothesis`** | `RB-001` | Sibertus als zoon van Johann II volgens Brinkmann fn. 174/NAP 1965; Höfken I p. 19 houdt zowel ‘broer’ als ‘zoon’ open. Definitief bewijs wacht op de Stadtrechnung 1620. |
| `clm_sibertus_reinhard_relation` | **`hypothesis`** | `RB-001` | Vader-zoon (website), broer/halfbroer (NAP 1965 zonder directe filiatie-akte) of onbewezen (Höfken I/II); externe archieven blijven nodig. |
| `clm_strijk_springorum_1742_springori_1758_identity` | **`hypothesis`** | `RB-015` | Mogelijke identiteit van Elisabet Catharina Springorum (ondertrouw 1742) en Elisabeth Springori (begraven 1758); geen merge zonder identiteitscontinuïteit. |
| `clm_two_johann_heinrichs_identity` | **`hypothesis`** | `RB-002` | Lutherse zoon van Pastor Johannes (Kirchende) versus katholieke koster in Henrichenburg; personen blijven strikt gescheiden in afwachting van externe kerkregisters en andere primaire akten. |

---

## 4. Primaire bronnen & auditstatus (`resources/primary/`)

De volledige inventarisatie staat in `research/notes/primary_sources_audit.md`. De audit telt **502 read-only bestanden** op bestandsniveau; dit is niet hetzelfde als het aantal bronrecords in `data/sources/`.

| Auditstatus (bestandsniveau) | Aantal bestanden | Aandeel | Toelichting |
|---|---:|---:|---|
| **`geheel gekoppeld`** | **201** | **40,0%** | Bestanden volledig aan personen/events gekoppeld, inclusief index- en contextbronnen volgens de audit. |
| **`deels gekoppeld`** | **52** | **10,4%** | Vervolgpagina’s, duplicaatscans, registers met slechts geselecteerde inschrijvingen en part0001 van `archiefregister_1766` (positieve index). |
| **`nog niet gekoppeld`** | **171** | **34,1%** | Nog te verwerken lokale bestanden; zie de uitsplitsing hieronder. |
| **`uitgesloten/geen Springorum`** | **78** | **15,5%** | Auditcategorie voor uitsluitingen, inclusief vijf `archiefregister_1766`-delen die alleen **via de index** negatief zijn bevonden. |
| **Totaal** | **502** | **100%** | — |

- `data/sources/` bevat **205** records met `source_type: primary`, **16** `secondary`-records en **1** `legacy_import`-record (GEDCOM) in het totale aantal van 225 bronnen. Van de 16 secundaire records staan vier krantenknipsels fysiek onder `resources/primary/` (`krant_geboorte_dick_springorum_1941`, `knipsel_overlijden_maria_degenkamp_springorum_1894`, `krant_veiling_buit_spion_1782` en `krant_overlijden_joan_didrig_1810`).
- **Indexvoorbehoud Batch N:** part0001 heeft een positieve verwijzing ‘Joan Diderik Springorum — 69’ en is deels gekoppeld; part0002 is de gekoppelde akte; part0003–part0007 zijn negatief via de index. Dat is een zoekstatus, **geen bewezen afwezigheid** van getuige- of oudervermeldingen.

### Open lokale bestanden volgens de audit (171 totaal)

| Submap | Open bestanden |
|---|---:|
| `familiefotos` | 1 |
| `bevolkingsregister_en_registraties` | 25 |
| `grafstenen_herdecke` | 25 |
| `kranten` | 47 |
| `lav_nrw` | 61 |
| `verjaardagskalender` | 12 |
| **Totaal** | **171** |

`dopen_en_getuigen`, `overige_akten` en `archiefregister_1766` hebben na Batches L–N **0 open bestanden**. Open identificaties binnen reeds verwerkte scans blijven wel open staan in de backlog.

---

## 5. Openstaande onderzoekspunten & vervolgacties

### A. Onderzoeksbacklog (`research/research_backlog.yaml` — alle 16 items)

| ID | Prio | Status | Onderwerp & eerstvolgende stap |
|---|---|---|---|
| **RB-001** | P1 | `in_progress` | Sibertus–Reinhard en Johann II → Sibertus zijn hypothesen; het onderscheid Hermann/Philipp Hermann is primair beslecht. Vraag Mallinckrodt Bd. 2 nrs. 658/685/976/1124, Bochumse Stadtrechnung 1620/Bürgerbuch 1650 en Archiv Brünninghausen op. |
| **RB-002** | P1 | `in_progress` | Twee Johann Heinrichs (Kirchende vs. Henrichenburg): doorzoek Matricula/LAV NRW/Archion, vraag Barichs Herbern-bron op en overweeg gerichte Y-DNA; geen merge zonder primair bewijs. |
| **RB-003** | P1 | `open` | Nese Springorum & vroege Schriver-lijn: verifieer Wattenscheider Kaland en origineel Werdener leenregister (1513 vs. 1518 en filiatie naar Johann I). |
| **RB-004** | P1 | `open` | Margarete (vrouw Johann I): vraag Bochumer Bürgerbuch 1568 pp. 277–278 en de Brackelse akte van 9 juni 1542 op; corrigeer later de foutieve moedervermelding op de website. |
| **RB-005** | P2 | `open` | Zuid-Afrika/Unna-Schwelm: beslecht David Heinrichs doop via primair Unna-register, verifieer Maria Küppers via Krefeldse akten en de geboorteakte van Karl Christian Wilhelm (Düsseldorf, 16 mrt. 1857); importeer geen secundaire zijtakken in bulk. |
| **RB-006** | P2 | `waiting_external_archives` | Echtgenote Pastor Johannes: lokaal is ‘Clara Reinermann’ herleid tot een Smart Match; wacht op Archion-trouwregisters Wetter/Dortmund (1654–1660). |
| **RB-007** | P2 | `in_progress` | Primissarius Johann vs. LAV NRW D 114u nrs. 73–75: vergelijk inventaris/transcripties en verifieer identiteit van ‘Melchior …’/Jodocus. Datering: **1670 bestandsnaam / 1671 slotlezing; revers 19 nov. zonder jaar**; de akte uit 1682 is alleen posthuum bewijs. |
| **RB-008** | P2 | `open` | Strikte scheiding geboorte/doop en overlijden/begrafenis plus vertaalfout Willem (1744): genereer toekomstige websitepagina’s uit YAML en herstel de Engelse vertaling. |
| **RB-009** | P3 | `open` | Henrichenburg/Barmen: verbeter ‘Herborn’ → ‘Herbern’ en neem de gecorrigeerde lijn uit Höfken II p. 61 over; primaire kerkregisters blijven nodig. |
| **RB-010** | P3 | `open` | Vroege Bochumse oorkonden: controleer StA Düsseldorf nr. 1288 vs. 1268, houd Urk. 13 (1441) op `precision: circa` en corrigeer ‘heel goed’ → ‘helft van het Brüggengut’. |
| **RB-011** | P3 | `open` | Ontbrekende Symann-oorkonden nrs. 156/158/289/359 verzamelen en gerichte Fraktur-OCR (`deu_frak`) op Darpe II-A uitvoeren. |
| **RB-012** | P3 | `open` | Interne Höfken-drukfouten/chronologie: verifieer Christophs doopjaar op de lokale scan en leg overige errata als expliciete claims vast vóór opname in `data/`. |
| **RB-013** | P4 | `open` | Verwerk de vijf redactionele websitecorrecties bij de volgende website-update of rechtstreeks in datagedreven templates. |
| **RB-014** | P4 | `open` | Voeg ontbrekende 15e–17e-eeuwse naamdragers/zijtakken stapsgewijs toe met `secondary_only` en `estimated_generation`; geen onbewezen merges. |
| **RB-015** | P4 | `open` | Hollandse adresboekinitialen (Höfken II p. 62), Joan Diederich × Eva Kaa/‘Jongman’ en Strijk/Springori onderzoeken; voeg geen merge toe op naamovereenkomst alleen. Batch N-indexvoorbehoud blijft van kracht. |
| **RB-016** | P2 | `in_progress` | Primaire verificatie `henrichenburg_nl`: volgende lokale batch zijn Amsterdamse bevolkingsregisters of Duitse grafstenen/LAV NRW. Batches L–N zijn administratief afgerond; externe BS-/Barend-akten en open getuige-identiteiten blijven openstaan. |

**Backlogtotaal:** 4 × `in_progress`, 1 × `waiting_external_archives` en 11 × `open`; geen `done`/`closed`. Prioriteiten: P1 = 4, P2 = 5, P3 = 4 en P4 = 3.

### B. Hoogste rendement uit resterende lokale en externe bronnen

1. **Open identificaties uit Batch L:** Bernd, An Cath, Elberina/Elbermina en Joan Henr. zijn niet toegewezen; Johann Joseph (1776/1778), Joannes Henricus (1777) en Anna Maria (1778) blijven `hypothesis`. Issabel/Elis (1772/1773) kan een dubbele registratie of twee kinderen zijn. De map `dopen_en_getuigen` heeft zelf **0 open bestanden**.
2. **Duitse archieven en grafstenen:** `lav_nrw/` (**61** open), `grafstenen_herdecke/` (**25** open) en externe inventaris/transcripties van Marienborn D 114u nrs. 73–75 (RB-007). `archiefregister_1766/` is met Batch N administratief afgerond; alleen part0002 is als akte gekoppeld en het indexvoorbehoud blijft gelden.
3. **Overige open lokale bestanden:** `kranten/` (**47**), `bevolkingsregister_en_registraties/` (**25**), `verjaardagskalender/` (**12**) en `familiefotos/` (**1**). `overige_akten/` heeft na Batch M **0 open bestanden**.
4. **Externe RB-016-acties:** ontbrekende Amsterdamse DTB/BS-akten voor gezin Barend, Bevergern-doop Willemina Altmans, BS-huwelijksakte 1940 (20 mrt. vs. 20 nov.), BS Overlijden Baarn 13 jan. 1894 en geboorte/overlijden van Petrus/Pieter. Open getuige `J. Springorum` (27 juli 1741) alleen via aanvullende primaire akten identificeren.

### C. UI-, privacy- & workflow-aandachtspunten

- **Actuele viewer:** het huidige publieke HTML-bestand is `public_omit` met **551 personen** en **889 edges**; drie `living: true`-personen zijn gefilterd. Een privé-build met `--include-living` kan alle **554** datapersonen tonen. Publiek delen vereist een publieke privacymodus, niet `--include-living`.
- **Viewer-opties:** verder verfijnen voor **554 datapersonen** (551 in de huidige publieke build), bijvoorbeeld filters per eiland/tak, visuele markering van levende kaarten in een privé-build en export van bronlijsten.
- **Workflow:** `AGENTS.md` bevat ook de regel voor eenmalig transcriberen en hergebruik van OCR/transcripties (`3b8b9d4`). De strikte validatie blijft verplicht na iedere datawijziging; voor de huidige GEDCOM-update zijn validatie, viewerbuild en JavaScript-controle opnieuw uitgevoerd.

### D. GEDCOM-vervolgpunten — bewust niet in deze stap gewijzigd

1. **`springorum_nl_website`:** de **112 gemengde events** met GEDCOM plus uitsluitend `springorum_nl_website` zijn ongemoeid gelaten. Beoordeel in een aparte stap of de website een onafhankelijke secundaire bron is; zo niet, krijgen ook deze records `unverified` en blijft de websiteverwijzing alleen een hint.
2. **Tweede GEDCOM-bestand:** `data/gedcom/springorum_original_with_sources.ged` heeft nog geen eigen bronrecord. De directe verwijzing in `clm_johannes_spouse_clara_reinermann` (waaronder de MyHeritage Smart Match `Kukuk-Stamer`) is in deze stap niet gewijzigd. Registreer en classificeer dit bestand in een vervolgstap eveneens als `legacy_import`, zonder de bestaande `hypothesis` stilletjes op te hogen.

---

## 6. Validatie (`python3 scripts/validate_tree.py --strict`)

Onderstaand blok is de uitkomst van de **actuele werkboomvalidator** na de GEDCOM-herclassificatie, uitgevoerd tegen deze projectroot. De open conflicten zijn ongewijzigd.

```text
=== SPRINGORUM DATAVALIDATIE ===
Projectroot: /home/rudolf/Syncbox/Springorum
Geladen:     554 personen, 1268 gebeurtenissen, 225 bronnen, 13 claims
Resultaat:   0 fouten | 0 waarschuwingen | 7 open bronconflicten

--- CONFLICT (7) ---
  [status_conflict] event:evt_mention_schriver_springorum_1518: Gebeurtenis staat op status 'conflict': Werdener leenregister noemt 'Johannes Schryver dictus Springhorum' en 'Anna von Eickel, syn husfrawe'. Datering 1513 vs. 1518 onzeker door handcorrectie in NAP.
  [status_conflict] claim:clm_anna_eva_steinhaus_geboortedatum: Open bronconflict (geen backlog_ref): Geboortedatum van Anna Eva Catharina Gertrud Steinhaus: 3 oktober 1739 (GEDCOM), 16 oktober 1739 (Höfken II) of 3 november 1739 (grafische transcriptie met onduidelijke toewijzing).
  [status_conflict] claim:clm_david_heinrich_doopdatum_1757: Open bronconflict (RB-005): Doopdatum van David Heinrich Springorum: 10 juni 1757 volgens de Stammtafel ca. 1901 versus 16 juni 1757 volgens Höfken II. Beide lezingen zijn secundair; er is geen primaire doopscan aanwezig.
  [status_conflict] claim:clm_joan_diederich_jongman_vs_eva_kaa: Open bronconflict (RB-015): De primaire consentakte van 30 mei 1772 noemt Joan Diederik Springorum 'Jongman', terwijl de primaire doopinschrijving van Johanna Maria uit 1754 Johan Diderik Springorum en Eva Kaa als ouders noemt.
  [status_conflict] claim:clm_johann_primissarius_bochum_chronology: Open bronconflict (RB-007): Chronologie van de Bochumer primissarius Johann: secundair 1635–1668 gevolgd door Jodocus (1671–1678), tegenover primaire vermeldingen in november 1670/1671 en een posthume vermelding in een akte uit 1682.
  [status_conflict] claim:clm_margarete_maiden_name: Open bronconflict (RB-004): Achternaam van Margarete, echtgenote van Johann Springorum I: 'Margrete, Eluden' (Eheleute) / 'Margaretha Bluden' vs. 'Margarete von der Hembecke'.
  [status_conflict] claim:clm_petrus_springorum_1861_voornaam: Open bronconflict (RB-016): Voornaam van de in drie patientenregisters met dezelfde geboortedatum, ouders, adres en beroep genoemde Springorum: Petrus Jacobus (twee registers) versus Pieter Johannes (een register). GEDCOM heeft bovendien de secundaire vorm Petrus Johannus; die krijgt geen voorrang boven de primaire scans.
```

**Actuele werkboomcontrole:** `python3 scripts/validate_tree.py --strict` geeft **0 fouten | 0 waarschuwingen | 7 open bronconflicten**. `python3 scripts/build_viewer.py` genereert opnieuw 551 publieke personen en 889 edges; `node --check` op het gegenereerde `<script>`-blok slaagt. De vooraf bestaande, afzonderlijke `evidence_status`-validatie is behouden en niet vermengd met het core-statusdomein. `unverified`-links worden uitgesloten van vaste generatie-ankering en van de generatieconsistentiecontrole. Er is geen git commit gemaakt.
