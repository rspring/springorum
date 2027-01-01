# Inventarisatie en structurele koppeling van lokale primaire bronnen (`resources/primary/`)

- **Laatste bijwerking:** 2027-01-01 (Batch 4: huwelijken/proclamaties, grafschriften Kirchende en Marienborn 1670/1671–1682)
- **Totaal gescande bestanden in `resources/primary/` (strikt read-only):** **502**
- **Primaire bronrecords in `data/sources/` (`source_type: primary`):** **170** *(bovenop 4 secundaire krantenknipsels opgeslagen in `resources/primary/`: `krant_geboorte_dick_springorum_1941`, `knipsel_overlijden_maria_degenkamp_springorum_1894`, `krant_veiling_buit_spion_1782` en `krant_overlijden_joan_didrig_1810`)*
- **Validatie:** `python3 scripts/validate_tree.py --strict` → **0 fouten, 0 waarschuwingen, 6 open bronconflicten**

## 1. Dekking per submap

| Submap (`resources/primary/...`) | Totaal | Geheel gekoppeld | Deels gekoppeld | Nog niet gekoppeld | Uitgesloten / geen Springorum |
|---|---:|---:|---:|---:|---:|
| `archiefkaarten` | 29 | 28 | 0 | 0 | 1 |
| `archiefregister_1766` | 7 | 0 | 0 | 7 | 0 |
| `barend_springorum` | 34 | 9 | 25 | 0 | 0 |
| `bevolkingsregister_en_registraties` | 27 | 1 | 0 | 25 | 1 |
| `didrig_springorum` | 11 | 3 | 8 | 0 | 0 |
| `dopen_en_getuigen` | 67 | 38 | 2 | 21 | 6 |
| `familiefotos` | 1 | 0 | 0 | 1 | 0 |
| `geboorten` | 34 | 23 | 2 | 2 | 7 |
| `grafstenen_herdecke` | 25 | 0 | 0 | 25 | 0 |
| `grafstenen_kirchende_herdecke` | 6 | 5 | 1 | 0 | 0 |
| `huwelijken_en_ondertrouw` | 41 | 26 | 1 | 0 | 14 |
| `johannes_springorum` | 4 | 3 | 1 | 0 | 0 |
| `kerkboeken_henrichenburg` | 4 | 0 | 2 | 2 | 0 |
| `kranten` | 53 | 1 | 0 | 47 | 5 |
| `lav_nrw` | 61 | 0 | 0 | 61 | 0 |
| `overige_akten` | 8 | 0 | 0 | 8 | 0 |
| `overlijden_en_begraven` | 72 | 35 | 2 | 8 | 27 |
| `verjaardagskalender` | 12 | 0 | 0 | 12 | 0 |
| `voc` | 6 | 0 | 0 | 0 | 6 |
| **Totaal** | **502** | **172** | **44** | **219** | **67** |

## 2. Samenvatting van gekoppelde batches

### Batches A–E (42 kernscans, directe lijn 1717–1971)
1. **Batch A — Henrichenburg (St. Lambertus, 8 scans):** gezin van *Johann Joseph Springorum (ca. 1711–1795)* & *Anna Maria Strotmans*.
2. **Batch B — Amsterdam DTB (10 scans):** gezin van *Joan Wilhelm (Willem) Springorum (1744–1809)* & *Petronella Weijers*.
3. **Batch C — Amsterdam DTB/BS (10 scans):** Doortje I/II en gezin van *Gerardus (Gerrit) Springorum (1783–1823)* & *Elisabeth Bugge*.
4. **Batch D — Amsterdam BS (10 scans):** directe lijn 1844–1945 (*Gerrit 1816*, *Adrianus Johannes 1854*, *Arnoldus 1887*, *Petrus Gijsbertus 1915*, *G.C.H. 1884*).
5. **Batch E — Overlijdens-/begraafscans directe echtgenotes (4 scans):** *Pietronella Weijers*, *Elisabeth Bugge*, *Geesje Pronk*, *M.W.A. Kattenbelt*.

### Batch F — RB-016: 29 archiefkaarten + overige 19e/20e-eeuwse Amsterdamse & Baarnse BS-akten (64 nieuwe bronrecords)
- **Archiefkaarten (`archiefkaarten/`, 29 bestanden):** **28** archief- en gezinskaarten visueel gelezen en gekoppeld (van *A.J. Springorum 1854* t/m *J.M.A. Springorum 1945* en aangetrouwde partners); **1** niet-Springorum kaart (*Petrus Hermanus Marie Morssink 1902*) uitgesloten. Levende kinderen op recente archiefkaarten zijn uit privacyoverwegingen niet publiek aangemaakt.
- **Geboorten (`geboorten/`, 19 bestanden):** **16** primaire scans gekoppeld (BS Amsterdam/Zandvoort/Baarn/'s-Gravenhage + Bevolkingsregister Kattenbelt 1888), **1** krantenknipsel (*Wed. G. Degenkamp geb. Springorum*, Baarn 13 jan. 1894) correct als `source_type: secondary` opgenomen, en **2** zwart-wit duplicaatscans (*Gezina Pronk 1820*, *Gerrit 1816*) als `deels gekoppeld` gemarkeerd. Alleen de 2 tienjarentafels (`1811–1812`, `1813–1822`) blijven als overzichtsindex open.
- **Huwelijken & ondertrouw (`huwelijken_en_ondertrouw/`, 13 bestanden):** **12** Amsterdamse/Baarnse akten (1810–1934) volledig gekoppeld + vervolgpagina 2 van Baarn 1893 (`deels gekoppeld`). Overige 7 ongekoppelde bestanden in deze map zijn 17e/18e-eeuwse/Duitse akten (voor vervolgbatches).
- **Overlijden & begraven (`overlijden_en_begraven/`, 8 bestanden):** **7** Amsterdamse/Baarnse overlijdens-/begraafscans (1811–1934) volledig gekoppeld + bevestiging duplicaatscan Arnoldus 1945 (`deels gekoppeld`). Overige 12 ongekoppelde bestanden zijn de 7 tienjarentafels (`1811–1872`), 3 Duitse/18e-eeuwse akten, 1 Amsterdamsche Courant 1810 (Didrig) en Herdecke 1742.
- **Netto resultaat Batch F:** **+64** bronrecords (63 `primary`, 1 `secondary`), **+106** gebeurtenissen gepromoveerd naar `proven_primary`, **+70** ouder-kindrelaties en **+30** huwelijks-/partnerparen gepromoveerd naar `proven_primary` over **84** personen.

### Batch G — RB-016 Batch 2: Henrichenburg-zijtak *Joannes Henricus Josephus (1753)* (1739–1815, 17 nieuwe primaire bronrecords)
- **Dopen & getuigen (`dopen_en_getuigen/`, 13 scans):** alle 11 doopscans uit 1780–1812 (incl. parallel register 1780 B en nieuw gevonden zoon **`henricus_springorum_1800`**, geb. & ged. 16 feb. 1800), plus het eerder als `ONDUIDELIJK` gelabelde `5-2-1739` (blijkt doopgetuige **`johann_joseph_springorum_1711`** op 5 feb. 1739!) en de eerder uitgesloten `Doop - Springmüller, Angel (28-6-1768)` (blijkt **`angela_springmuller_1768`**, 2e echtgenote van Joannes Henricus Josephus 1753, ouders *Gabriel Springmüllen & Catharina Pils*).
- **Huwelijken (`huwelijken_en_ondertrouw/`, 2 scans):** beide huwelijken van `joannes_henricus_josephus_springorum_1753` (23 nov. 1779 × *Maria Gertrud Postkemper* en 4 feb. 1791 × *Angela Springmüller*) primair gekoppeld.
- **Overlijdens/begrafenissen (`overlijden_en_begraven/`, 2 scans gekoppeld + 2 vroeg-Amsterdamse akten gescheiden):** `Overlijden - Springorum, Fransiscus Jospeph (28-2-1814)` bevestigt dubbele begrafenis: (1) pag. 2, 28 feb. 1814 koster **`franciscus_joseph_springorum_1780`** (33 jr., strikt `burial` i.p.v. `death`), en (2) pag. 3, 31 juli 1815 nieuw ontdekte begrafenis van **`franciscus_wilhelmus_springorum_1795`** (20 jr. 7 mnd.)! Tevens schoonmoeder *Anna Catharina Springmülen nata Pils* (begr. 14 dec. 1798, 59 jr.) gekoppeld aan `angela_springmuller_1768`. De scans `Maria (16-3-1755)` en `Elisabeth Catharina (1758)` blijken **vroeg-Amsterdamse begraafakten** (niet Henrichenburg) en blijven bewust gescheiden onder **RB-015**.
- **Netto resultaat Batch G:** **+17** `primary` bronrecords, **+1** nieuw primair bewezen persoon (`henricus_springorum_1800`), **+25** `proven_primary` gebeurtenissen (8 nieuw + 17 gepromoveerd, 1 obsoleet `death`-event vervangen door `burial`), **+20** ouder-kindrelaties en **+2** huwelijken gepromoveerd naar `proven_primary`.

### Batch H — RB-016 Batch 3: Maritieme dossiers Barend, Didrig, VOC en vroeg-Amsterdam 1755/1758 (+13 bronrecords: 11 `primary`, 2 `secondary`)
- **Barend Springorum (`barend_springorum/`, alle 34/34 verwerkt):** 3 primaire Amsterdamse notariële akten uit 1782 (*Procuratie Schermer* 19 jan., *Kwitantie* 11 apr., *Procuratie Likman* 3 okt.) bewijzen primair zijn adres (Binnen Brouwersstraat) en beroep (**slaapbaas** voor o.a. bemanning van *De Triton* en kaperschip *De Spion*); maritieme contextstukken (*NL-HaNA 1.01.46 inv. 1330*, *Notaris Mijlius No. 544/597*, *Scheepsverklaring Olhof*, *Amsterdamsche Courant* 31 aug. 1782) als contextbronnen gekoppeld; `Overlijden - Springorum Barend.jpg` visueel bevestigd als duplicaat van `scan_begraven_barend_1787`. **VOC *Nijenburg* (8 mei 1763 – 26 aug. 1767):** leest letterlijk *"`Barent Springhoorn van Onna`"* (= Unna, Westfalen) en is daarom strikt als **`hypothesis`** (`evt_mention_voc_barent_springhoorn_1763`) gekoppeld aan `barend_springorum_1742`.
- **Johan Diederich "Didrig" Springorum (`didrig_springorum/`, alle 11/11 verwerkt + krant 1810):** 3 primaire Amsterdamse notariële akten (*Scheepsverklaring* 11 juli 1755, *Kwitantie* 16 sept. 1755 met eigenhandige handtekening, *Insinuatie* 15 mei 1761 Nieuwstraat) bewijzen primair koopman *Johan Diderich/Diederik Springorum* te Amsterdam (verfhout/Hamburg/Bremen-handel); *Amsterdamsche Courant* 6 aug. 1810 (`krant_overlijden_joan_didrig_1810`, `secondary`) bevestigt overlijdensbericht van weduwe *Anna Catharina Holtzhey*.
- **VOC-map (`voc/`, alle 6/6 uitgesloten):** alle 6 scheepssoldijboeken blijken de Noord-Duitse familie **Springhorn / Sprinkhoorn / Sprinkhooven / Sprinkhorm** uit **Hamburg** en **Elmshorn (Holstein)** — niet Westfaalse *Springorum*!
- **Vroeg-Amsterdamse begraafakten 1755 & 1758 (RB-015):** `Maria (16-3-1755)` is primair gekoppeld als **`burial`** (`evt_burial_johanna_maria_springorum_1755`, vervangt GEDCOM `death`) van `johanna_maria_springorum_1754` (vader *Johannus Springorum*, Kromme Elleboogsteeg); `Elisabeth Catharina (1758)` is opgenomen als nieuw los record `elisabeth_springori_d1758` (`estimated_generation: 3 ±1`, huisvrouw *Koert Streijk*, Bloemstraat, begr. 12 jan. 1758).
- **Netto resultaat Batch H:** **+13** bronrecords (11 `primary`, 2 `secondary`), **+1** nieuw persoon (`elisabeth_springori_d1758`), **+8** `proven_primary` events (1 obsoleet `death`-event vervangen door `burial`), **+1** `hypothesis` VOC-event, en **6** niet-Springorum VOC-scans uitgesloten.

### Batch I — Huwelijken/proclamaties, grafschriften Kirchende en Marienborn (+10 primaire bronrecords)
- **Huwelijken & ondertrouw (`huwelijken_en_ondertrouw/`, 5 open bestanden verwerkt):** vier relevante primaire records gekoppeld. Strijk 1742 is een `mention` voor ondertrouw met partnerrelatie `hypothesis` en zonder merge met Elisabeth Springori 1758; Holtzheij 1772 is een `mention` voor consent op een verzoek om proclamaties, met huwelijksrelatie `secondary_only` en open ‘Jongman’-conflict; Wüstenfeld 1779 bewijst alleen de derde proclamatie, met partnerrelatie en exacte Bernhard-vader `secondary_only`; Goebel 1828 bewijst het daadwerkelijke huwelijksregister en de ouders van Sophia. Le Feber–Sprinkhoorn 1671 is uitgesloten wegens ontbrekende bewezen Springorum-koppeling (Catlijntje van Antwerpen), zonder te beweren dat niet-verwantschap bewezen is.
- **Grafschriften Kirchende (`grafstenen_kirchende_herdecke/`, 3 open bestanden verwerkt):** drie grafische grafschriftregistraties zijn op expliciete opdracht als `primary` geregistreerd, met hun transcriptiekarakter vermeld in `reliability_notes`. Duidelijke gegevens zijn gestructureerd; Gertruds geboortelezing 23 dec. 1694 is niet gepromoveerd vanwege de secundaire doop van 5 jan. 1696 en Anna Eva’s lezingen 3 okt./16 okt./3 nov. 1739 vormen een open datumconflict. De bestaande Anna Catharina-`text.jpg` was al via `transcript_paths` geregistreerd; er is geen niet-standaard tweede `local_path` toegevoegd.
- **Marienborn (`johannes_springorum/`, 4 bestanden):** drie unieke instrumenten gekoppeld en één alternatieve bewerking als duplicaat gemarkeerd. Een nieuwe losse persoon `johann_springorum_primissarius_bochum` is aangemaakt; geen merge met Pastor Johannes (1625). De lehnbrief/revers uit 1670/1671 hebben onzekere jaartallen en de akte van 1682 bewijst uitsluitend overlijden vóór uitreiking van die akte, niet vóór het hele jaar 1682. De chronologie met Höfken I/Darpe II-B blijft een open conflict (RB-007).
- **Netto resultaat Batch I:** **+10** `primary` bronrecords, **+4** personen, **+9** nieuwe events (8 `proven_primary`, 1 `secondary_only`), **+6** bestaande events gepromoveerd naar `proven_primary`, **+4** bestaande unieke relaties gepromoveerd, **+1** nieuwe primair bewezen relatie en **+1** nieuwe relatie op `hypothesis`. Daarnaast **+4 claims** (1 `hypothesis`, 3 `conflict`), **1 duplicaat** en **1 uitsluiting**.

## 3. Paleografische en chronologische correcties t.o.v. GEDCOM / bestandsnamen

| Persoon | Oude waarde (GEDCOM / bestandsnaam) | Gecorrigeerde primaire waarde | Reden / scan |
|---|---|---|---|
| `henricus_josephus_springorum_1751` | Geb. `15-08-1751` / overl. `29-07-1800` | Geb. **`1751-10-15`**, ged. **`1751-10-18`**; begr. **`1800-07-29`** (`burial`) | `15 8br` = oktober (niet augustus); `Sepultus` is een begraafdatum |
| `anna_maria_catharina_springorum_1756` | Geb. `08-04` / ged. `09-04-1756` | Geb. **`1756-04-09`**, ged. **`1756-04-13`**; overl. `1822-05-05`, begr. `1822-05-08` | Scan p. 53: `nata 9na April, baptizat 13` |
| `anna_maria_strotmans_1717`, `cornelius_gemini_springorum_1785`, `christina_theodora_springorum_1788` | `death` | **`burial`** | Begraafregisters (`Sepulta` / Leidse Kerkhof) |
| `petronella_dorothea_springorum_1779` | Bestandsnaam `6-3-1789` | **`burial` `1784-03-06`** | Scan fol. 49 vermeldt letterlijk `6 Maart 1784` |
| `gerhardus_hendricus_springorum_1809` | Begr. `1811-07-27` (GEDCOM) | **`burial` `1811-07-28`** | DTB Begraafregister fol. 242: zondag 28 juli 1811 (overl. 24 juli) |
| `abram_kappelhoff_1808` | `birth` `1808-10-30` (GEDCOM) | **`baptism` `1808-10-30`** (Westerkerk) | BS Huwelijksakte 7 mei 1834 vermeldt expliciet `ged. Westerkerk 30 October 1808` |
| `gezina_pronk_1820` | Geb. `1820-01-08` (GEDCOM / bestandsnaam) | Geb. **`1820-01-10`** | BS Geboorten Amsterdam 1820 fol. 29: `Geesje Pronk, geboren den tienden dezer` (aangifte 11 jan.) |
| `gerardus_hendricus_springorum_1816` × `gezina_pronk_1820` | Huwelijk `1844-11-04` (GEDCOM) | Huwelijk **`1844-05-29`** | BS Huwelijksakte Amsterdam 1844 No. 130 |
| `arnoldus_bernardus_antonius_springorum_1887` | Bestandsnaam `28-2-1887` | Geb. **`1887-12-28`** | BS Geboorteakte Amsterdam 1887 No. 13024 |
| `petrus_gijsbertus_springorum_1915` | Bestandsnaam `20-2-1915` | Geb. **`1915-02-19`** (aangifte `20-02-1915`) | BS Geboorteakte Amsterdam 1915 No. 1974 |
| `johannes_springorum_1850` | Bestandsnaam `Overlijden ... 07-01-1850` | Overl. **`1913-12-07`** (Baarn, No. 103) | Bestandsnaam bevatte geboortedatum; scan is BS Overlijden Baarn 1913 No. 103 |
| `johannes_cornelis_petrus_springorum_1892` × `johanna_annetta_roos_1896` | Huwelijk `EST 1926-08-07` (GEDCOM) | Huwelijk **`1922-06-22`** | BS Huwelijksakte Amsterdam 1922 No. 444 |
| `arnolda_springorum_1923` × `godefridus_johannes_gerardus_arts_1932` | Huwelijk `1960` (alleen jaar) | Huwelijk **`1960-09-08`** | Archiefkaart moeder M.W.A. Kattenbelt (`7-7v`) |
| `johannes_henricus_joseph_maria_springorum_1915` × `elisabeth_anna_paulina_fritz_1915` | Huwelijk `1940-11-20` (2e ex. archiefkaart & GEDCOM) | Open aantekening (`20 nov.` vs. `20 mrt. 1940`) | Vaders archiefkaart (`BS 3-156v`) noteert `20 Mrt 40`; eigen 2e ex. (`6-71`) noteert `20 Nov 40` (BS-akte 1940 te checken) |
| `1894 Maria Johanna Hendrika Springorum 13 jan 1894.jpg` | Opgeslagen onder `geboorten/` | **Secundair overlijdensbericht** (`1894-01-13`, Baarn) | Familiebericht Wed. G. Degenkamp geb. Springorum; vastgelegd als `source_type: secondary` |
| `Taufregister - ONDUIDELIJK Johgan Joseph Springorum (5-2-1739).jpeg` | Gelabeld als onduidelijke doop `Johgan Joseph` | **Doopgetuige (`mention`)** `1739-02-05` van `johann_joseph_springorum_1711` | Scan p. 16–17: *Johan Joseph Springorum* was *Gevatter* bij tweelingzoon *Johan Joseph Baumeister* |
| `Doop - Springmüller, Angel (28-6-1768).jpeg` | Eerder uitgesloten als andere familie | **`angela_springmuller_1768`** (`1768-06-28`, `proven_primary`) | Ouders *Gabriel Springmüllen & Catharina Pils* matchen letterlijk huwelijksakte 4 feb. 1791 |
| `Doop - Springorum, Henricus (16-2-1800).jpeg` | Ontbrak volledig in GEDCOM | **Nieuw persoon `henricus_springorum_1800`** (geb. & ged. `1800-02-16`) | St. Lambertus pag. 64: zoon van *Henr. Springorum & Angela Springmülen* |
| `franciscus_joseph_springorum_1780` & `franciscus_wilhelmus_springorum_1795` | `death` `1814-02-28` (GEDCOM) / overlijden onbekend | **`burial` `1814-02-28`** (koster, 33 jr.) & **nieuw `burial` `1815-07-31`** (20 jr. 7 mnd.) | Dubbele begraafscan St. Lambertus pag. 2 (`Sepultus ... Custos`) & pag. 3 (`Sepultus Francisc. Springorum`) |
| `theodor_henrig_springorum_1782` & `maria_susanna_springorum_1788` | Alleen `baptism` in GEDCOM | **Aparte `birth` + `baptism`** (`1782-10-25`/`25`; `1788-07-15`/`16`) | St. Lambertus pag. 8 & pag. 28 vermelden expliciet *Natus/Nata* én *Baptizatus/Baptizata* |
| `Overlijden - Springorum, Maria (16-3-1755).jpg` & `Elisabeth Catharina (1758).jpg` | Ongelabeld tussen Henrichenburg-scans / GEDCOM `death` | **`burial` `1755-03-16`** (`johanna_maria_springorum_1754`) & **nieuw `elisabeth_springori_d1758`** (`burial` `1758-01-12`) | Amsterdam DTB fol. 72 (*Johannus Springorum / Johanna Maria*, Kromme Elleboogsteeg) & fol. 23 (*Elisabeth Springori*, vrouw Koert Streijk, Bloemstraat) |
| `VOC - Barent Springhoorn (8-5-1763)` | Ongenuanceerd toegeschreven aan Barend (Henrichenburg) | **Herkomst letterlijk `"van Onna"` (= Unna, Westfalen) → strikt `hypothesis`** | VOC *Nijenburg* fol. 300 (1763–1767, *botteliersmaat*); mogelijke naamgenoot uit Unna-tak |
| `resources/primary/voc/` (alle 6 bestanden) | Ongecontroleerde VOC-kandidaten | **Alle 6 uitgesloten (`uitgesloten/geen Springorum`)** | Noord-Duitse *Springhorn / Sprinkhoorn / Sprinkhooven / Sprinkhorm* uit **Hamburg** en **Elmshorn (Holstein)** |
| `barend_springorum/` notariële akten (1782) & `didrig_springorum/` (1755–1761) | Nog niet gekoppeld | **6 primaire notariële akten gekoppeld (`proven_primary`)** | Barend = **slaapbaas** (Binnen Brouwersstraat 1782); Didrig = **koopman** (Hamburg/Bremen-handel 1755–1761, Nieuwstraat) |
| `anna_eva_catharina_gertrud_steinhaus_1739` | GEDCOM geb. `3 okt. 1739`; Höfken II `16 okt. 1739`; grafische tekst `3 nov. 1739` | **Open `conflict`**, geen geboortepromotie | Drie lezingen in `clm_anna_eva_steinhaus_geboortedatum`; grafische tekst mist expliciet geboortewoord en eenduidige toewijzing |
| `johann_bernhard_springorum_1696` | GEDCOM/Höfken geb. `19 mei 1696` | Geb. **`1695-02-04`** (`proven_primary`); id-suffix behouden | Gezamenlijk grafschrift Springorum–Brenschede: `GEBOHRN 1695 DEN 4 FEBE` |
| `joan_diederich_springorum_1732` | GEDCOM huwelijk 30 mei 1772 en eerdere echtgenote Eva Kaa | **Consent op verzoek om proclamaties `1772-05-30`** als `mention` (`proven_primary`); huwelijk/partner `secondary_only`; ‘Jongman’ = `conflict` | Weesp: van Herdecke, Amsterdam, 40 jaar, vader J.B. Springorum; geen bewezen proclamaties of voltrekking |
| `johann_david_springorum_1760` | GEDCOM huwelijk 29 mei/Wipperfeld; Höfken-notitie 29 mrt. 1779 | Alleen **derde proclamatie `1779-05-29`** primair; echte voltrekking blijft `secondary_only` | Proclamatieregister nr. 29; ‘Bernh: Springorum in Unna’ identificeert de vader-ID niet eenduidig |
| Marienborn-akten 1670/1682 | Bestandsnaam `1670`; secundaire chronologie Johann †1668/Jodocus 1671–1678 | Lehnbrief/revers **1670/1671 onzekere datum**; overlijden uitsluitend **vóór uitreiking van de akte uit `1682`** | Slot lijkt november 1671; datum `unknown`; overlijden eerder in 1682 is niet uitgesloten; open conflict RB-007 |
| `Ondertrouw - Le Feber - Sprinkhoorn, Catlijntje (18-4-1671).jpg` | Kandidaat-Springorum op bestandsnaam | **Uitgesloten uit de Springorum-stamboom** | Catlijntje Sprinkhoorn van Antwerpen, 18 jaar; geen bewezen koppeling, maar ook geen bewezen niet-verwantschap |
| Spook- / niet-Springorum-scans | `Benedictus (1742)`, `Hasemkamp (1738)`, `Springmüller`, `Sprinkhoven`, `Springerom`, `Morssink 1902` | **Uitgesloten** (`uitgesloten/geen Springorum`) | Voorkomt vervuiling van `data/persons/` |

## 4. Resterende prioriteiten voor vervolgbatches

1. **Resterende Henrichenburg doopgetuigen (1770–1778) & Herdecke/Unna-doopscans (1726–1809)** (`dopen_en_getuigen/` 21 overig, `overlijden_en_begraven/` 8 overig incl. 7 tienjarentafels).
2. **Duitse archief- en grafsteendossiers** (`lav_nrw/` 61 scans, `grafstenen_herdecke/` 25 foto's, `archiefregister_1766/` 7 PDF's, `kerkboeken_henrichenburg/` KB001b_1 & KB001b_3) + externe inventaris/transcripties van Marienborn D 114u nrs. 73–75 (RB-007).
3. **Krantenknipsels, bevolkingsregisters, overige akten en verjaardagskalender** (`kranten/` 47 overig, `bevolkingsregister_en_registraties/` 25 overig, `overige_akten/` 8, `verjaardagskalender/` 12) + tienjarentafels (`geboorten/` 2, `overlijden_en_begraven/` 7).
4. **Open bronkritische vragen uit Batch I:** Strijk 1742 vs. Elisabeth Springori 1758 (`hypothesis`), ‘Jongman’ vs. Eva Kaa, Anna Eva geb. 3 okt./16 okt./3 nov. 1739 (`conflict`), Gertrud geb. 1694 vs. doop 1696, Wüstenfeld-voltrekking en exacte Bernhard-vader, en de Marienborn-chronologie/inventaris (RB-007/RB-015).

## 5. Volledige inventarisatie van alle 502 bestanden in `resources/primary/`

### `archiefkaarten/` (29 bestanden — 28 geheel, 0 deels, 0 niet gekoppeld, 1 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/archiefkaarten/Archiefkaart - Collet, Maria Catharina Eva 16-2-1861.jpg` | `scan_archiefkaart_collet_1861` | **Personen (7):** `adrianus_johannes_springorum_1854`, `arnoldus_bernardus_antonius_springorum_1887`, `elisabeth_gesina_hendrika_springorum_1892`, `gerardus_johannes_adrianus_springorum_1894`, `johannes_gerardus_maria_springorum_1904`, `maria_catharina_eva_collet_1861` *(+1 meer)*; **Events (11):** `evt_birth_elisabeth_gesina_hendrika_springorum_1892`, `evt_birth_gerardus_johannes_adrianus_springorum_1894`, `evt_birth_johannes_gerardus_maria_springorum_1904`, `evt_birth_maria_catharina_eva_collet_1861`, `evt_birth_petrus_gijsbertus_springorum_1885`, `evt_death_adrianus_johannes_springorum_1854` *(+5 meer)* | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Kattenbelt, Maria Wilhelmina Antoinette (Rietje) 1888.jpg` | `scan_archiefkaart_kattenbelt_1888` | **Personen (11):** `adrianus_joannes_springorum_1928`, `agatha_inviolata_maria_verdaasdonk_1929`, `agnes_maria_van_den_broek_1919`, `arnolda_springorum_1923`, `arnoldus_bernardus_antonius_springorum_1887`, `catharina_adriana_johanna_springorum_1911` *(+5 meer)*; **Events (8):** `evt_birth_adrianus_joannes_springorum_1928`, `evt_birth_maria_wilhelmina_antoinette_kattenbelt_1888`, `evt_death_maria_wilhelmina_antoinette_kattenbelt_1888`, `evt_marriage_adrianus_joannes_springo_1953`, `evt_marriage_arnoldus_bernardus_anton_1911`, `evt_marriage_godefridus_johannes_gera_1960` *(+2 meer)* | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Meijer, de, Margaretha Alida - 28-7-1920.jpg` | `scan_archiefkaart_de_meijer_1920` | **Personen (3):** `adrianus_johannes_springorum_1917`, `eleonora_maria_springorum_1947`, `margaretha_alida_de_meijer_1920`; **Events (3):** `evt_birth_eleonora_maria_springorum_1947`, `evt_birth_margaretha_alida_de_meijer_1920`, `evt_marriage_adrianus_johannes_spring_1942` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Morssink, Hermanus Petrus Maria 1914.jpg` | `scan_archiefkaart_morssink_1914` | **Personen (2):** `elisabeth_johanna_maria_springorum_1916`, `hermanus_petrus_maria_morssink_1914`; **Events (2):** `evt_birth_hermanus_petrus_maria_morssink_1914`, `evt_marriage_hermanus_petrus_maria_mo_1942` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Morssink, Petrus Hermanus Marie 1902.jpg` | *uitgesloten* | Aangetrouwde zijlijn Morssink (geen Springorum-koppeling in model) | `uitgesloten/geen Springorum` |
| `resources/primary/archiefkaarten/Archiefkaart - Munnen, Eleonora Maria, van 1887.jpg` | `scan_archiefkaart_van_munnen_1887` | **Personen (2):** `eleonora_maria_van_munnen_1887`, `petrus_gijsbertus_springorum_1885`; **Events (2):** `evt_birth_eleonora_maria_van_munnen_1887`, `evt_marriage_petrus_gijsbertus_spring_1913` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Reekers, Petrus Benedictus Maria 11-9-1910.jpg` | `scan_archiefkaart_reekers_1910` | **Personen (2):** `catharina_adriana_johanna_springorum_1911`, `petrus_benedictus_maria_reekers_1910`; **Events (3):** `evt_birth_petrus_benedictus_maria_reekers_1910`, `evt_death_petrus_benedictus_maria_reekers_1910`, `evt_marriage_petrus_benedictus_maria__1947` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Adrianus Johannes 05-12-1854.jpg` | `scan_gezinskaart_adrianus_johannes_1854` | **Personen (7):** `adrianus_johannes_springorum_1854`, `arnoldus_bernardus_antonius_springorum_1887`, `elisabeth_gesina_hendrika_springorum_1892`, `gerardus_johannes_adrianus_springorum_1894`, `johannes_gerardus_maria_springorum_1904`, `maria_catharina_eva_collet_1861` *(+1 meer)*; **Events (1):** `evt_death_adrianus_johannes_springorum_1854` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Adrianus Johannes 1917.jpg` | `scan_archiefkaart_adrianus_johannes_1917` | **Personen (5):** `adrianus_johannes_springorum_1917`, `eleonora_maria_springorum_1947`, `eleonora_maria_van_munnen_1887`, `margaretha_alida_de_meijer_1920`, `petrus_gijsbertus_springorum_1885`; **Events (2):** `evt_birth_adrianus_johannes_springorum_1917`, `evt_marriage_adrianus_johannes_spring_1942` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Adrianus Johannus 09-03-1917 (verwijzing).jpg` | `scan_archiefkaart_adrianus_johannes_1917_verwijzing` | **Personen (2):** `adrianus_johannes_springorum_1917`, `elisabeth_bijl_1927`; **Events (1):** `evt_birth_elisabeth_bijl_1927` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Arnoldus Bernardus Antonius 1887.jpg` | `scan_archiefkaart_arnoldus_1887` | **Personen (13):** `adrianus_joannes_springorum_1928`, `adrianus_johannes_springorum_1854`, `anna_springorum_1925`, `arnolda_springorum_1923`, `arnoldus_bernardus_antonius_springorum_1887`, `catharina_adriana_johanna_springorum_1911` *(+7 meer)*; **Events (4):** `evt_birth_anna_springorum_1925`, `evt_death_anna_springorum_1925`, `evt_marriage_arnoldus_bernardus_anton_1911`, `evt_marriage_hermanus_petrus_maria_mo_1942` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Catharina Adriana Johanna 1911.jpg` | `scan_archiefkaart_catharina_1911` | **Personen (4):** `arnoldus_bernardus_antonius_springorum_1887`, `catharina_adriana_johanna_springorum_1911`, `maria_wilhelmina_antoinette_kattenbelt_1888`, `petrus_benedictus_maria_reekers_1910`; **Events (2):** `evt_birth_catharina_adriana_johanna_springorum_1911`, `evt_marriage_petrus_benedictus_maria__1947` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Elisabeth Gesina Hendrika 1892.jpg` | `scan_archiefkaart_elisabeth_1892` | **Personen (4):** `adrianus_johannes_springorum_1854`, `elisabeth_gesina_hendrika_springorum_1892`, `jan_wallis_1889`, `maria_catharina_eva_collet_1861`; **Events (5):** `evt_birth_elisabeth_gesina_hendrika_springorum_1892`, `evt_birth_jan_wallis_1889`, `evt_death_elisabeth_gesina_hendrika_springorum_1892`, `evt_death_jan_wallis_1889`, `evt_marriage_jan_wallis_1889_1920` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Elisabeth Henrica Maria 1920.jpg` | `scan_archiefkaart_elisabeth_henrica_1920` | **Personen (4):** `elisabeth_henrica_maria_springorum_1920`, `gerardus_cornelis_henricus_springorum_1884`, `johanna_maria_helena_vloothuis_1888`, `johannes_abraham_franssen_1919`; **Events (3):** `evt_birth_elisabeth_henrica_maria_springorum_1920`, `evt_birth_johannes_abraham_franssen_1919`, `evt_marriage_johannes_abraham_fransse_1945` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Elisabeth Johanna Maria 1916.jpg` | `scan_archiefkaart_elisabeth_johanna_1916` | **Personen (4):** `arnoldus_bernardus_antonius_springorum_1887`, `elisabeth_johanna_maria_springorum_1916`, `hermanus_petrus_maria_morssink_1914`, `maria_wilhelmina_antoinette_kattenbelt_1888`; **Events (2):** `evt_birth_elisabeth_johanna_maria_springorum_1916`, `evt_marriage_hermanus_petrus_maria_mo_1942` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Gerardus Cornelis Hendricus 12-04-1884.jpg` | `scan_archiefkaart_gerardus_cornelis_1884` | **Personen (18):** `arnoldus_christianus_hermanus_reiring_1877`, `elisabeth_anna_paulina_fritz_1915`, `elisabeth_henrica_maria_springorum_1920`, `gerardus_cornelis_henricus_springorum_1884`, `gerardus_johannes_springorum_1845`, `gesina_maria_antonia_springorum_1917` *(+12 meer)*; **Events (15):** `evt_birth_elisabeth_henrica_maria_springorum_1920`, `evt_birth_gerardus_cornelis_henricus_springorum_1884`, `evt_birth_gesina_maria_antonia_springorum_1917`, `evt_birth_henrica_gerarda_maria_springorum_1918`, `evt_birth_henricus_gerardus_maria_springorum_1912`, `evt_birth_johannes_henricus_joseph_maria_springorum_1915` *(+9 meer)* | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Gerardus Johannes 1937.jpg` | `scan_archiefkaart_gerardus_johannes_1937` | **Personen (4):** `gerardus_johannes_springorum_1937`, `joanna_alide_maria_woorts_1939`, `johannes_gerardus_maria_springorum_1904`, `josina_wilhelmina_van_der_torren_1905`; **Events (4):** `evt_birth_gerardus_johannes_springorum_1937`, `evt_birth_joanna_alide_maria_woorts_1939`, `evt_death_gerardus_johannes_springorum_1937`, `evt_marriage_gerardus_johannes_spring_1962` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Gerardus Johannes Adrianus 1894.jpg` | `scan_archiefkaart_gerardus_johannes_adrianus_1894` | **Personen (4):** `adrianus_johannes_springorum_1854`, `gerardus_johannes_adrianus_springorum_1894`, `maria_catharina_eva_collet_1861`, `martha_de_vries_1888`; **Events (5):** `evt_birth_gerardus_johannes_adrianus_springorum_1894`, `evt_birth_martha_de_vries_1888`, `evt_death_gerardus_johannes_adrianus_springorum_1894`, `evt_death_martha_de_vries_1888`, `evt_marriage_gerardus_johannes_adrian_1923` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Henrica Gerarda Maria 1918.jpg` | `scan_archiefkaart_henrica_1918` | **Personen (4):** `gerardus_cornelis_henricus_springorum_1884`, `henrica_gerarda_maria_springorum_1918`, `johanna_maria_helena_vloothuis_1888`, `karel_maria_du_pont_1919`; **Events (3):** `evt_birth_henrica_gerarda_maria_springorum_1918`, `evt_birth_karel_maria_du_pont_1919`, `evt_marriage_karel_maria_du_pont_1919_1949` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Henricus Gerardus Maria 1912.jpg` | `scan_archiefkaart_henricus_1912` | **Personen (4):** `gerardus_cornelis_henricus_springorum_1884`, `henricus_gerardus_maria_springorum_1912`, `johanna_maria_helena_vloothuis_1888`, `maria_boudina_cecilia_leers_1917`; **Events (4):** `evt_birth_henricus_gerardus_maria_springorum_1912`, `evt_birth_maria_boudina_cecilia_leers_1917`, `evt_death_henricus_gerardus_maria_springorum_1912`, `evt_marriage_henricus_gerardus_maria__1940` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Johan Fransiscus Nicolaas 1919.jpg` | `scan_archiefkaart_johan_franciscus_1919` | **Personen (4):** `agnes_maria_van_den_broek_1919`, `arnoldus_bernardus_antonius_springorum_1887`, `johan_franciscus_nicolaas_springorum_1919`, `maria_wilhelmina_antoinette_kattenbelt_1888`; **Events (3):** `evt_birth_agnes_maria_van_den_broek_1919`, `evt_birth_johan_franciscus_nicolaas_springorum_1919`, `evt_marriage_johan_franciscus_nicolaa_1947` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Johanna Maria Aletta 1945.jpg` | `scan_archiefkaart_johanna_maria_aletta_1945` | **Personen (4):** `elisabeth_anna_paulina_fritz_1915`, `hermanus_johannes_peelen_1938`, `johanna_maria_aletta_springorum_1945`, `johannes_henricus_joseph_maria_springorum_1915`; **Events (3):** `evt_birth_hermanus_johannes_peelen_1938`, `evt_birth_johanna_maria_aletta_springorum_1945`, `evt_marriage_hermanus_johannes_peelen_1966` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Johannes Gerardus Maria 1904.jpg` | `scan_archiefkaart_johannes_gerardus_1904` | **Personen (9):** `adrianus_johannes_springorum_1854`, `adrianus_petrus_springorum_1932`, `george_frederich_holzel_1930`, `gerardus_johannes_springorum_1937`, `johannes_gerardus_maria_springorum_1904`, `josina_wilhelmina_van_der_torren_1905` *(+3 meer)*; **Events (9):** `evt_birth_adrianus_petrus_springorum_1932`, `evt_birth_gerardus_johannes_springorum_1937`, `evt_birth_johannes_gerardus_maria_springorum_1904`, `evt_birth_josina_wilhelmina_van_der_torren_1905`, `evt_birth_juriana_catharina_maria_springorum_1930`, `evt_birth_nicolaas_gerardus_springorum_1935` *(+3 meer)* | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Johannes Henricus Joseph Maria 1915.jpg` | `scan_archiefkaart_johannes_henricus_1915` | **Personen (6):** `elisabeth_anna_paulina_fritz_1915`, `gerardus_cornelis_henricus_springorum_1884`, `johanna_maria_aletta_springorum_1945`, `johanna_maria_helena_vloothuis_1888`, `johannes_henricus_joseph_maria_springorum_1915`, `yvonne_simone_springorum_d1974`; **Events (4):** `evt_birth_elisabeth_anna_paulina_fritz_1915`, `evt_birth_johannes_henricus_joseph_maria_springorum_1915`, `evt_death_yvonne_simone_springorum_d1974`, `evt_marriage_johannes_henricus_joseph_1940` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Martha Gerarda 1921.jpg` | `scan_archiefkaart_martha_1921` | **Personen (4):** `arnoldus_bernardus_antonius_springorum_1887`, `jacob_portegijs_1906`, `maria_wilhelmina_antoinette_kattenbelt_1888`, `martha_gerarda_springorum_1921`; **Events (3):** `evt_birth_jacob_portegijs_1906`, `evt_birth_martha_gerarda_springorum_1921`, `evt_marriage_jacob_portegijs_1906_1961` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Petrus Gijsbertus (13-5-1885).jpg` | `scan_archiefkaart_petrus_gijsbertus_1885` | **Personen (5):** `adrianus_johannes_springorum_1854`, `adrianus_johannes_springorum_1917`, `eleonora_maria_van_munnen_1887`, `maria_catharina_eva_collet_1861`, `petrus_gijsbertus_springorum_1885`; **Events (3):** `evt_birth_petrus_gijsbertus_springorum_1885`, `evt_marriage_adrianus_johannes_spring_1942`, `evt_marriage_petrus_gijsbertus_spring_1913` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Simon Willem Joseph Maria (1-3-1926).jpg` | `scan_archiefkaart_simon_willem_1926` | **Personen (4):** `gerardus_cornelis_henricus_springorum_1884`, `herta_schartmuller_1923`, `johanna_maria_helena_vloothuis_1888`, `simon_willem_joseph_maria_springorum_1926`; **Events (3):** `evt_birth_herta_schartmuller_1923`, `evt_birth_simon_willem_joseph_maria_springorum_1926`, `evt_marriage_simon_willem_joseph_mari_1951` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Torren, van der, Josina Wilhelmina (24-4-1905).jpg` | `scan_archiefkaart_van_der_torren_1905` | **Personen (2):** `johannes_gerardus_maria_springorum_1904`, `josina_wilhelmina_van_der_torren_1905`; **Events (4):** `evt_birth_josina_wilhelmina_van_der_torren_1905`, `evt_death_johannes_gerardus_maria_springorum_1904`, `evt_death_josina_wilhelmina_van_der_torren_1905`, `evt_marriage_johannes_gerardus_maria__1929` | `geheel gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Vloothuis, Johanna Maria Helena (23-8-1888).jpg` | `scan_archiefkaart_vloothuis_1888` | **Personen (2):** `gerardus_cornelis_henricus_springorum_1884`, `johanna_maria_helena_vloothuis_1888`; **Events (2):** `evt_birth_johanna_maria_helena_vloothuis_1888`, `evt_marriage_gerardus_cornelis_henric_1910` | `geheel gekoppeld` |

### `archiefregister_1766/` (7 bestanden — 0 geheel, 0 deels, 7 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/archiefregister_1766/0-66-part0001.pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefregister_1766/0-66-part0002.pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefregister_1766/0-66-part0003.pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefregister_1766/0-66-part0004.pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefregister_1766/0-66-part0005.pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefregister_1766/0-66-part0006.pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefregister_1766/0-66-part0007.pdf` | *ontbreekt* | — | `nog niet gekoppeld` |

### `barend_springorum/` (34 bestanden — 9 geheel, 25 deels, 0 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/barend_springorum/Kwitantie - Springorum (11-4-1782) a.jpg` | `scan_kwitantie_barend_schermer_1782` | **Personen (1):** `barend_springorum_1742`; **Events (1):** `evt_mention_barend_kwitantie_schermer_1782` (eigenhandige handtekening, ƒ 300) | `geheel gekoppeld` |
| `resources/primary/barend_springorum/Kwitantie - Springorum (11-4-1782) b.jpg` | *(bij `scan_kwitantie_barend_schermer_1782`)* | Vervolgpagina b van gekoppelde kwitantie 11 apr. 1782 | `deels gekoppeld` |
| `resources/primary/barend_springorum/Kwitantie - Springorum (11-4-1782) c - HC.jpg` | *(bij `scan_kwitantie_barend_schermer_1782`)* | Hoog-contrast detailscan pagina c van gekoppelde kwitantie 11 apr. 1782 | `deels gekoppeld` |
| `resources/primary/barend_springorum/Kwitantie - Springorum (11-4-1782) c.jpg` | *(bij `scan_kwitantie_barend_schermer_1782`)* | Vervolgpagina c (handtekening) van gekoppelde kwitantie 11 apr. 1782 | `deels gekoppeld` |
| `resources/primary/barend_springorum/Kwitantie - Springorum (11-4-1782).pdf` | *(bij `scan_kwitantie_barend_schermer_1782`)* | PDF-bundel van gekoppelde kwitantie 11 apr. 1782 | `deels gekoppeld` |
| `resources/primary/barend_springorum/NL-HaNA_1.01.46_1330_0079-groot.jpg` | `scan_kapercommissies_triton_spion_1781_1782` | Maritieme contextbron bij `evt_mention_barend_procuratie_schermer_1782` & `evt_office_barend_slaapbaas_likman_1782` (kapercommissies *De Triton* & *De Spion*) | `geheel gekoppeld` |
| `resources/primary/barend_springorum/NL-HaNA_1.01.46_1330_0080-groot.jpg` | *(bij `scan_kapercommissies_triton_spion_1781_1782`)* | Vervolgblad fol. 156–157 (*De Triton* 29 nov. 1781 & *De Spion* 7 mei 1782) | `deels gekoppeld` |
| `resources/primary/barend_springorum/Overeenkomst verdeling buit II.pdf` | *(bij `scan_context_spion_prijzen_1781_1782`)* | Contextstuk Notaris Mijlius No. 597 (20 sept. 1782, verklaring *De Spion* met schrijver Hendrik Schermer) | `deels gekoppeld` |
| `resources/primary/barend_springorum/Overeenkomst verdeling buit.pdf` | `scan_context_spion_prijzen_1781_1782` | Maritieme contextbron bij `evt_office_barend_slaapbaas_likman_1782` (Notaris Mijlius No. 544, 2 aug. 1781: conventie prijzengeld *De Dolphijn/Triton/Spion*) | `geheel gekoppeld` |
| `resources/primary/barend_springorum/Overlijden - Springorum Barend.jpg` | *(bij `scan_begraven_barend_1787`)* | Visueel bevestigd als exacte duplicaatscan van Karthuizer Kerkhof fol. 102 (5 jan. 1787, *Barend Springorum — brouwerstraat*) | `deels gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Likman (3-10-1782) a.jpg` | `scan_procuratie_barend_likman_1782` | **Personen (1):** `barend_springorum_1742`; **Events (1):** `evt_office_barend_slaapbaas_likman_1782` (beroep slaapbaas, matroos *De Spion*) | `geheel gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Likman (3-10-1782) b.jpg` | *(bij `scan_procuratie_barend_likman_1782`)* | Vervolgpagina b van gekoppelde procuratie 3 okt. 1782 | `deels gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Likman (3-10-1782) c.jpg` | *(bij `scan_procuratie_barend_likman_1782`)* | Vervolgpagina c van gekoppelde procuratie 3 okt. 1782 | `deels gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Likman (3-10-1782) detail.png` | *(bij `scan_procuratie_barend_likman_1782`)* | Detailuitsnede van gekoppelde procuratie 3 okt. 1782 | `deels gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Schermer (19-1-1782) a.jpg` | `scan_procuratie_barend_schermer_1782` | **Personen (1):** `barend_springorum_1742`; **Events (1):** `evt_mention_barend_procuratie_schermer_1782` (Binnen Brouwersstraat, schip *Triton*) | `geheel gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Schermer (19-1-1782) b.jpg` | *(bij `scan_procuratie_barend_schermer_1782`)* | Vervolgpagina b van gekoppelde procuratie 19 jan. 1782 | `deels gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Schermer (19-1-1782) c.jpg` | *(bij `scan_procuratie_barend_schermer_1782`)* | Vervolgpagina c van gekoppelde procuratie 19 jan. 1782 | `deels gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Schermer (19-1-1782).pdf` | *(bij `scan_procuratie_barend_schermer_1782`)* | PDF-bundel van gekoppelde procuratie 19 jan. 1782 | `deels gekoppeld` |
| `resources/primary/barend_springorum/Scheepsverklaring - Olhof, Jan (26-9-1782) a.jpg` | *(bij `scan_context_spion_prijzen_1781_1782`)* | Contextstuk Notaris Mijlius (1 okt. 1782, vervolg-scheepsverklaring kapt. Jan Olhoff *De Spion* over sloep *The Janny*) | `deels gekoppeld` |
| `resources/primary/barend_springorum/Scheepsverklaring - Olhof, Jan (26-9-1782) b.jpg` | *(bij `scan_context_spion_prijzen_1781_1782`)* | Vervolgpagina b van scheepsverklaring *De Spion* | `deels gekoppeld` |
| `resources/primary/barend_springorum/Scheepsverklaring - Olhof, Jan (26-9-1782) c.jpg` | *(bij `scan_context_spion_prijzen_1781_1782`)* | Vervolgpagina c van scheepsverklaring *De Spion* | `deels gekoppeld` |
| `resources/primary/barend_springorum/Scheepsverklaring - Olhof, Jan (26-9-1782) d.jpg` | *(bij `scan_context_spion_prijzen_1781_1782`)* | Vervolgpagina d van scheepsverklaring *De Spion* | `deels gekoppeld` |
| `resources/primary/barend_springorum/Scheepsverklaring - Olhof, Jan (26-9-1782) e.jpg` | *(bij `scan_context_spion_prijzen_1781_1782`)* | Vervolgpagina e van scheepsverklaring *De Spion* | `deels gekoppeld` |
| `resources/primary/barend_springorum/Testament - Springorum - Altmans (27-12-1786) a.jpg` | `scan_testament_barend_1786` | **Personen (2):** `barend_springorum_1742`, `wilhelmina_altmans`; **Events (1):** `evt_will_barend_altmans_1786` | `geheel gekoppeld` |
| `resources/primary/barend_springorum/Testament - Springorum - Altmans (27-12-1786) b detail.png` | *(bij `scan_testament_barend_1786`)* | Detailuitsnede van pagina b van gekoppeld testament | `deels gekoppeld` |
| `resources/primary/barend_springorum/Testament - Springorum - Altmans (27-12-1786) b.jpg` | *(bij `scan_testament_barend_1786`)* | Vervolgpagina b van gekoppeld testament (a–d gelezen in RB-016) | `deels gekoppeld` |
| `resources/primary/barend_springorum/Testament - Springorum - Altmans (27-12-1786) c.jpg` | *(bij `scan_testament_barend_1786`)* | Vervolgpagina c van gekoppeld testament (a–d gelezen in RB-016) | `deels gekoppeld` |
| `resources/primary/barend_springorum/Testament - Springorum - Altmans (27-12-1786) d.jpg` | *(bij `scan_testament_barend_1786`)* | Vervolgpagina d van gekoppeld testament (a–d gelezen in RB-016) | `deels gekoppeld` |
| `resources/primary/barend_springorum/VOC - Barent Springhoorn (8-5-1763) L.png` | *(bij `scan_voc_barent_springhoorn_1763`)* | Linkerhelft fol. 300 VOC *Nijenburg* (*Barent Springhoorn van Onna*) | `deels gekoppeld` |
| `resources/primary/barend_springorum/VOC - Barent Springhoorn (8-5-1763) R.png` | *(bij `scan_voc_barent_springhoorn_1763`)* | Rechterhelft fol. 300 VOC *Nijenburg* (*botteliersmaat*, 1763–1767) | `deels gekoppeld` |
| `resources/primary/barend_springorum/VOC - Barent Springhoorn (8-5-1763).jpg` | `scan_voc_barent_springhoorn_1763` | **Events (1):** `evt_mention_voc_barent_springhoorn_1763` (strikt `hypothesis`: *Barent Springhoorn van Onna* = Unna vs. Henrichenburg) | `geheel gekoppeld` |
| `resources/primary/barend_springorum/VOC - Barent Springhoorn (8-5-1763).png` | *(bij `scan_voc_barent_springhoorn_1763`)* | PNG-versie van gekoppelde VOC-scan fol. 300 | `deels gekoppeld` |
| `resources/primary/barend_springorum/Veiling buit - Amsterdamse courant (31-08-1782).jpg` | `krant_veiling_buit_spion_1782` | Secundair krantenbericht (context bij `evt_office_barend_slaapbaas_likman_1782`: veiling prijzen *De Spion*, 2 sept. 1782) | `geheel gekoppeld` |
| `resources/primary/barend_springorum/boetes op trouwen - Springorum Barend.jpg` | `scan_boetes_trouwen_barend_1779` | **Personen (2):** `barend_springorum_1742`, `wilhelmina_altmans`; **Events (1):** `evt_marriage_barend_springorum_1742_1779` | `geheel gekoppeld` |

### `bevolkingsregister_en_registraties/` (27 bestanden — 1 geheel, 0 deels, 25 niet gekoppeld, 1 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/bevolkingsregister_en_registraties/1887 Van Lennepstraat 37 - Kattenbelt - Drieman - Registratie.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/bevolkingsregister_en_registraties/1925 Springorum, Registratie, De Voorzienigheid 28-8-1925.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/1926 Springorum, Registratie, De Voorzienigheid 21-5-1926.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/1928 Springorum, Registratie, RK Jongens Weeshuis.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/1935 Springorum, Petrus Gijsbertus, Registratie, 19-2-1915.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Anjeliersgracht 352 b.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Anjeliersgracht 352.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Egelantiersgracht 164 (83-139).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Haringpakkerij 252-253.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Heerengracht 442 (142-60).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Kerkstraat 363 (212-260).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Lijnbaansgracht 64 (295-60).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Olofspoort 9 (340-23).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Violettenstraat 4 (515-233).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Westerkade 8 (588-65).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Westerstraat 144 (558-176).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Westerstraat 174 (558-260).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Westerstraat 178 (558-267).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Amsterdam - Westerstraat 245 (556-114).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Collet - Moolhuijzen - registratie.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Registratie - Oldenboom - Siebelhof.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Registratie - Springhooren, Wim - Petronella Wijers (1-5-1776) boetes op trouwen.jpg` | `scan_boetes_trouwen_willem_1776` | **Personen (2):** `joan_wilhelm_springorum_1744`, `petronella_weijers_1748`; **Events (1):** `evt_marriage_joan_wilhelm_springorum__1776` | `geheel gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Registratie - Springhoorn, Jacob Jansz (8-5-1655).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Registratie - Springorum-Collet - Violettenstraat 5 (Deel 515 Blad 187).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Registratie - Springorum-Collet - Westerstraat 231 (Deel 556 Blad 33).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Registratie - Sprinkhorn, Nicolaus (21-9-1853).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/bevolkingsregister_en_registraties/Registratie - Sprinkhorn, Nicolaus (9-9-1850).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |

### `didrig_springorum/` (11 bestanden — 3 geheel, 8 deels, 0 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/didrig_springorum/Insinuatie - Springorum, J.D. (15-5-1761) a.jpg` | `scan_insinuatie_didrig_1761` | **Personen (1):** `joan_diederich_springorum_1732`; **Events (1):** `evt_mention_didrig_insinuatie_1761` (Notaris De Bruijn No. 1391, Nieuwstraat) | `geheel gekoppeld` |
| `resources/primary/didrig_springorum/Insinuatie - Springorum, J.D. (15-5-1761) b.jpg` | *(bij `scan_insinuatie_didrig_1761`)* | Vervolgpagina b van insinuatie 15 mei 1761 | `deels gekoppeld` |
| `resources/primary/didrig_springorum/Insinuatie - Springorum, J.D. (15-5-1761) c.jpg` | *(bij `scan_insinuatie_didrig_1761`)* | Vervolgpagina c (antwoord & slot) van insinuatie 15 mei 1761 | `deels gekoppeld` |
| `resources/primary/didrig_springorum/Kwitantie - Springorum, J.D. (16-9-1755) a.jpg` | `scan_kwitantie_didrig_1755` | **Personen (1):** `joan_diederich_springorum_1732`; **Events (1):** `evt_mention_didrig_kwitantie_1755` (Notaris Coymans No. 415, koopman Amsterdam) | `geheel gekoppeld` |
| `resources/primary/didrig_springorum/Kwitantie - Springorum, J.D. (16-9-1755) b.jpg` | *(bij `scan_kwitantie_didrig_1755`)* | Vervolgpagina b van kwitantie 16 sept. 1755 | `deels gekoppeld` |
| `resources/primary/didrig_springorum/Kwitantie - Springorum, J.D. (16-9-1755) c.jpg` | *(bij `scan_kwitantie_didrig_1755`)* | Vervolgpagina c (eigenhandige handtekening) van kwitantie 16 sept. 1755 | `deels gekoppeld` |
| `resources/primary/didrig_springorum/Scheepsverklaring - Springorum, J.D. (11-7-1755) a.jpg` | `scan_scheepsverklaring_didrig_1755` | **Personen (1):** `joan_diederich_springorum_1732`; **Events (1):** `evt_mention_didrig_scheepsverklaring_1755` (Notaris Verleij No. 225, verfhout Hamburg) | `geheel gekoppeld` |
| `resources/primary/didrig_springorum/Scheepsverklaring - Springorum, J.D. (11-7-1755) b.jpg` | *(bij `scan_scheepsverklaring_didrig_1755`)* | Vervolgpagina b van scheepsverklaring 11 juli 1755 | `deels gekoppeld` |
| `resources/primary/didrig_springorum/Scheepsverklaring - Springorum, J.D. (11-7-1755) c detail.jpg` | *(bij `scan_scheepsverklaring_didrig_1755`)* | Detailscan pagina c van scheepsverklaring 11 juli 1755 | `deels gekoppeld` |
| `resources/primary/didrig_springorum/Scheepsverklaring - Springorum, J.D. (11-7-1755) c.jpg` | *(bij `scan_scheepsverklaring_didrig_1755`)* | Vervolgpagina c van scheepsverklaring 11 juli 1755 | `deels gekoppeld` |
| `resources/primary/didrig_springorum/Scheepsverklaring - Springorum, J.D. (11-7-1755) d.jpg` | *(bij `scan_scheepsverklaring_didrig_1755`)* | Vervolgpagina d van scheepsverklaring 11 juli 1755 | `deels gekoppeld` |

### `dopen_en_getuigen/` (67 bestanden — 38 geheel, 2 deels, 21 niet gekoppeld, 6 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/dopen_en_getuigen/Doop - Bugge, Elisabeth (13-08-1778).jpg` | `scan_doop_elisabeth_bugge_1778` | **Personen (1):** `elisabeth_bugge_1778`; **Events (1):** `evt_baptism_elisabeth_bugge_1778` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Hamkolk, Joannes Bernardus Josephus (19-3-1791).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/dopen_en_getuigen/Doop - Kaa, Eva (11-3-1725).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/dopen_en_getuigen/Doop - Kaa, Johanna (1-6-1721).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/dopen_en_getuigen/Doop - Springerom, Diderick (15-9-1672), Steenbergen.jpg` | *uitgesloten* | Andere familie (Springerom te Steenbergen, Brabant) | `uitgesloten/geen Springorum` |
| `resources/primary/dopen_en_getuigen/Doop - Springmüller, Angel (28-6-1768).jpeg` | `scan_doop_angela_springmuller_1768` | **Personen (1):** `angela_springmuller_1768`; **Events (1):** `evt_baptism_angela_springmuller_1768` (28 juni 1768, ouders Gabriel Springmüllen & Cath. Pils) | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springmüller, Anna Maria (24-6-1761).jpeg` | *uitgesloten* | Andere familienaam (Springmüller) | `uitgesloten/geen Springorum` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Anna Catharina Elisabeth (5-10-1736).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Anna Cunigunda (10-4-1734).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Anna Elisabeth (13-6-1741).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Anna Maria Catharina (9-4-1756).jpg` | `scan_doop_anna_maria_catharina_1756` | **Personen (1):** `anna_maria_catharina_springorum_1756`; **Events (2):** `evt_baptism_anna_maria_catharina_springorum_1756`, `evt_birth_anna_maria_catharina_springorum_1756` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Christina Theodora (14-1-1788).jpg` | `scan_doop_christina_theodora_1788` | **Personen (1):** `christina_theodora_springorum_1788`; **Events (1):** `evt_baptism_christina_theodora_springorum_1788` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Christopher (22-1-1628).jpg` | `scan_doop_christoph_1628` | **Personen (1):** `christoph_springorum_1628`; **Events (1):** `evt_baptism_christoph_1628` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Clara Christina Johanna (Joanna) (2-2-1783).jpg` | `scan_doop_joanna_1783` | **Personen (2):** `clara_christina_johanna_springorum_1783`, `wilhelmina_altmans`; **Events (1):** `evt_baptism_clara_christina_johanna_springorum_1783` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Cornelius Gemini & Joseph Willem (7-5-1785).jpg` | `scan_doop_tweeling_willem_1785` | **Personen (2):** `cornelius_gemini_springorum_1785`, `joseph_willem_springorum_1785`; **Events (2):** `evt_baptism_cornelius_gemini_springorum_1785`, `evt_baptism_joseph_willem_springorum_1785` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Else (6-1-1639).jpg` | `scan_doop_else_1639` | **Personen (1):** `else_springorum_1639`; **Events (1):** `evt_baptism_else_1639` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Francis Joseph (15-11-1791).jpeg` | `scan_doop_franciscus_josephus_1791` | **Personen (1):** `franciscus_josephus_springorum_1791`; **Events (2):** `evt_birth_franciscus_josephus_springorum_1791`, `evt_baptism_franciscus_josephus_springorum_1791` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Francis Joseph (17-8-1780).jpeg` | `scan_doop_franciscus_joseph_1780` | **Personen (2):** `franciscus_joseph_springorum_1780`, `johann_joseph_springorum_1711`; **Events (2):** `evt_birth_franciscus_joseph_springorum_1780`, `evt_baptism_franciscus_joseph_springorum_1780` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Francis Joseph (19-8-1780) B.jpeg` | `scan_doop_franciscus_joseph_1780_b` | **Personen (1):** `franciscus_joseph_springorum_1780`; **Events (2):** `evt_birth_franciscus_joseph_springorum_1780`, `evt_baptism_franciscus_joseph_springorum_1780` (parallelregister p. 87/88) | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Francis Wilhel (18-1-1795).jpeg` | `scan_doop_franciscus_wilhelmus_1795` | **Personen (1):** `franciscus_wilhelmus_springorum_1795`; **Events (2):** `evt_birth_franciscus_wilhelmus_springorum_1795`, `evt_baptism_franciscus_wilhelmus_springorum_1795` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Fransiscus Antonius (25-2-1726).jpg` | `scan_doop_franciscus_antonius_1726` | **Personen (2):** `franciscus_antonius_springorum_1726`, `johann_heinrich_springorum_henrichenburg`; **Events (1):** `evt_baptism_franciscus_antonius_1726` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Fransiscus Josephus (19-2-1812).jpeg` | `scan_doop_fransiscus_josephus_1812` | **Personen (4):** `fransiscus_josephus_springorum_1812`, `franciscus_joseph_springorum_1780`, `anna_maria_leuck_1785`, `angela_springmuller_1768`; **Events (2):** `evt_birth_fransiscus_josephus_springorum_1812`, `evt_baptism_fransiscus_josephus_1812` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Gerardus (Gerrit) (13-6-1783).jpg` | `scan_doop_gerrit_1783` | **Personen (1):** `gerardus_springorum_1783`; **Events (1):** `evt_baptism_gerardus_springorum_1783` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Gerardus Henricus (24-12-1809).png` | `scan_doop_gerardus_henricus_1809` | **Personen (1):** `gerhardus_hendricus_springorum_1809`; **Events (1):** `evt_baptism_gerhardus_hendricus_springorum_1809` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Göde (24-6-1633).jpg` | `scan_doop_goede_1633` | **Personen (1):** `goede_springorum_1633`; **Events (1):** `evt_baptism_goede_1633` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Helena (29-3-1781).jpg` | `scan_doop_helena_1781` | **Personen (1):** `helena_springorum_1781`; **Events (1):** `evt_baptism_helena_springorum_1781` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Helena Gerdrauth (30-9-1731).jpg` | `abschrift_doop_helena_gerdrauth_1731` | **Personen (2):** `heinrich_johann_springorum_1698`, `helene_elisabeth_springorum_kirchende`; **Events (1):** `evt_mention_helene_elisabeth_1731` *(nb: Volledige register-PDF of los afschrift; geselecteerde inschrijvingen gekoppeld)* *(secundair krantenbericht)* | `deels gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Helena Wilhelmina (10-1-1808).jpg` | `scan_doop_helena_wilhelmina_1808` | **Personen (1):** `helena_wilhelmina_springorum_1808`; **Events (1):** `evt_baptism_helena_wilhelmina_springorum_1808` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Henricus (16-2-1800).jpeg` | `scan_doop_henricus_1800` | **Personen (1):** `henricus_springorum_1800` *(nieuw!)*; **Events (2):** `evt_birth_henricus_springorum_1800`, `evt_baptism_henricus_springorum_1800` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Henricus Bernardus (10-11-1784).jpg` | `scan_doop_hendricus_bernardus_1784` | **Personen (2):** `hendricus_bernardus_springorum_1784`, `wilhelmina_altmans`; **Events (1):** `evt_baptism_hendricus_bernardus_springorum_1784` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Henricus Josephus (15-8-1751).jpg` | `scan_doop_henricus_josephus_1751` | **Personen (1):** `henricus_josephus_springorum_1751`; **Events (2):** `evt_baptism_henricus_josephus_springorum_1751`, `evt_birth_henricus_josephus_springorum_1751` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Hermann (6-4-1637).jpg` | `scan_doop_hermann_1637` | **Personen (2):** `hermann_springorum_1637`, `reinhard_springorum_1593`; **Events (1):** `evt_baptism_hermann_1637` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Joan Wilm (23-11-1744).jpg` | `scan_doop_willem_1744` | **Personen (1):** `joan_wilhelm_springorum_1744`; **Events (2):** `evt_baptism_willem_1744`, `evt_birth_willem_1744` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Joannes Henricus Josephus (12-11-1753).jpg` | `scan_doop_joannes_henricus_josephus_1753` | **Personen (1):** `joannes_henricus_josephus_springorum_1753`; **Events (2):** `evt_baptism_joannes_henricus_josephus_springorum_1753`, `evt_birth_joannes_henricus_josephus_springorum_1753` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Joannes Hermanus Josephus (7-8-1749).jpg` | `scan_doop_joannes_hermanus_josephus_1749` | **Personen (1):** `joannes_hermanus_josephus_springorum_1749`; **Events (2):** `evt_baptism_joannes_hermanus_josephus_springorum_1749`, `evt_birth_joannes_hermanus_josephus_springorum_1749` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Joannes Hermanus Josephus (8-1749).jpg` | *(bij `scan_doop_joannes_hermanus_josephus_1749`)* | Alternatieve/kortere uitsnede van gekoppelde doopscan 1749 | `deels gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Joes Gregor (7-4-1797).jpeg` | `scan_doop_joannes_gregorius_1797` | **Personen (1):** `joannes_gregorius_springorum_1797`; **Events (2):** `evt_birth_joannes_gregorius_springorum_1797`, `evt_baptism_joannes_gregorius_springorum_1797` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Joes Stephanus Henricus (11-4-1785).jpeg` | `scan_doop_joannes_stephanus_henricus_1785` | **Personen (1):** `joannes_stephanus_henricus_springorum_1785`; **Events (1):** `evt_baptism_joannes_stephanus_henricus_springorum_1785` (geboortedag in marge afgesneden; peter Stephanus Bisplinghoff) | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johan Fridrich Carl (23-11-1806).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johan Heinrich (20-10-1728).jpg` | `scan_doop_johan_hinrich_1728` | **Personen (2):** `johan_hinrich_springorum_1728`, `johann_heinrich_springorum_henrichenburg`; **Events (1):** `evt_baptism_johan_hinrich_1728` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johann Bernhardt (19-10-1726).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johann Dietherich (7-5-1732).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johann Dietherich (7-9-1728).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johann Peter (20-7-1730).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johanna Maria (20-10-1754) - detail.jpg` | *ontbreekt* | Detailuitsnede bij Doop Johanna Maria (20-10-1754) | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johanna Maria (20-10-1754).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johannes (15-7-1625).png` | `scan_doop_johannes_1625` | **Personen (3):** `johannes_springorum_1625`, `katharina_vasolt`, `reinhard_springorum_1593`; **Events (2):** `evt_baptism_johannes_1625`, `evt_mention_katharina_vasolt_1625` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Josephus Bernhardus Henricus (Barend) (8-8-1742).png` | `scan_doop_barend_1742` | **Personen (3):** `barend_springorum_1742`, `johann_heinrich_springorum_henrichenburg`, `johann_joseph_springorum_1711`; **Events (2):** `evt_baptism_barend_1742`, `evt_mention_johann_heinrich_henrichenburg_1742` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Maria Catharina Carolina (4-9-1809).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Maria Susanna (16-7-1788).jpeg` | `scan_doop_maria_susanna_1788` | **Personen (1):** `maria_susanna_springorum_1788`; **Events (2):** `evt_birth_maria_susanna_1788`, `evt_baptism_maria_susanna_springorum_1788` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Maria Susanna Josepha (14-11-1746).jpg` | `scan_doop_maria_susanna_josepha_1746` | **Personen (1):** `maria_susanna_josepha_springorum_1746`; **Events (2):** `evt_baptism_maria_susanna_josepha_springorum_1746`, `evt_birth_maria_susanna_josepha_springorum_1746` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Petronella Dorothea (16-6-1779).jpg` | `scan_doop_petronella_dorothea_1779` | **Personen (1):** `petronella_dorothea_springorum_1779`; **Events (1):** `evt_baptism_petronella_dorothea_springorum_1779` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Theodorus Henri (25-10-1782).jpeg` | `scan_doop_theodor_henrig_1782` | **Personen (2):** `theodor_henrig_springorum_1782`, `anna_maria_strotmans_1717`; **Events (2):** `evt_birth_theodor_henrig_1782`, `evt_baptism_theodor_henrig_springorum_1782` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Theodorus Henricus (29-1-1793).jpeg` | `scan_doop_theodorus_henricus_1793` | **Personen (1):** `theodorus_henricus_springorum_1793`; **Events (2):** `evt_birth_theodorus_henricus_springorum_1793`, `evt_baptism_theodorus_henricus_springorum_1793` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Wilhelmus Bernardus (14-10-1786).jpg` | `scan_doop_wilhelmus_bernardus_1786` | **Personen (1):** `wilhelmus_bernardus_springorum_1786`; **Events (1):** `evt_baptism_wilhelmus_bernardus_springorum_1786` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop-Getuige - Springmüller, Elizabeth (29-7-1773) & Springorum, Lutiana (24-2-1773).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop-Getuige - Springmüller, Issabel (25-12-1770) & Springorum, An Cath (14-5-1770).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Getuige - Springorum, Anna Maria & Johannes Josephus (4-5-1778).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Getuige - Springorum, Bernd (26-3-1770 & 20-7-1770).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Getuige - Springorum, Elbermina (12-8-1774).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Getuige - Springorum, Joan Henr_ (1776).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Getuige - Springorum, Joan Joseph (19-1-1776).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Getuige - Springorum, Maria Catharina & Johannes Henricus (13-6-1777).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Getuige - Springorum, Maria Catharina (22-12-1778).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Getuige Huwelijk - Springorum, Benedictus (1742 Henrichenburg).jpeg` | *uitgesloten* | Spookpersoon: Latijnse zegenwens J. Springorum; Benedicat Deus mislezen als Benedictus | `uitgesloten/geen Springorum` |
| `resources/primary/dopen_en_getuigen/Taufe - Springorum, Johann Petrus David 15-10-1779.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Taufregister - ONDUIDELIJK Johgan Joseph Springorum (5-2-1739).jpeg` | `scan_getuige_johann_joseph_1739` | **Personen (1):** `johann_joseph_springorum_1711`; **Events (1):** `evt_mention_johann_joseph_godfather_1739` (doopgetuige 5 feb. 1739 bij tweelingzoon Baumeister — lost "ONDUIDELIJK" op) | `geheel gekoppeld` |

### `familiefotos/` (1 bestanden — 0 geheel, 0 deels, 1 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/familiefotos/Springorum - Familiefoto.png` | *ontbreekt* | — | `nog niet gekoppeld` |

### `geboorten/` (34 bestanden — 23 geheel, 2 deels, 2 niet gekoppeld, 7 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/geboorten/1888 Maria Wilhelmina Antoinette (Rietje) Kattenbelt - Geboorte.jpg` | `scan_bevolkingsregister_kattenbelt_1888` | **Personen (1):** `maria_wilhelmina_antoinette_kattenbelt_1888`; **Events (1):** `evt_birth_maria_wilhelmina_antoinette_kattenbelt_1888` | `geheel gekoppeld` |
| `resources/primary/geboorten/1894 Maria Johanna Hendrika Springorum 13 jan 1894.jpg` | `knipsel_overlijden_maria_degenkamp_springorum_1894` | **Personen (3):** `gerardus_degenkamp_1839`, `maria_johanna_hendrika_springorum_1814`, `petronella_hendrica_springorum_1819`; **Events (1):** `evt_death_maria_johanna_hendrika_springorum_1814` *(secundair krantenbericht)* | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Arnolda Springorum (13-2-1923).jpeg` | `scan_geboorte_arnolda_1923` | **Personen (3):** `arnolda_springorum_1923`, `arnoldus_bernardus_antonius_springorum_1887`, `maria_wilhelmina_antoinette_kattenbelt_1888`; **Events (1):** `evt_birth_arnolda_springorum_1923` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Böhm, Maria Brigitta 15-11-1828.jpg` | `scan_geboorte_maria_brigitta_bohm_1828` | **Personen (1):** `maria_brigitta_bohm_1828`; **Events (1):** `evt_birth_maria_brigitta_bohm_1828` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Böhm, Maria Theresia Lucia 19-08-1857.jpg` | `scan_geboorte_maria_theresia_lucia_bohm_1857` | **Personen (1):** `maria_theresia_lucia_bohm_1857`; **Events (1):** `evt_birth_maria_theresia_lucia_bohm_1857` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Collet, Maria Catharina Eva (16-2-1861).jpeg` | `scan_geboorte_maria_collet_1861` | **Personen (1):** `maria_catharina_eva_collet_1861`; **Events (1):** `evt_birth_maria_catharina_eva_collet_1861` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Harman, Carolina 15-9-1835.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Heuvel, van den, Joanna Maria 05-01-1866.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Ibink Melenbrink  25-8-1884.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Martha Gerarda Springorum (30-4-1921).jpg` | `scan_geboorte_martha_gerarda_1921` | **Personen (3):** `arnoldus_bernardus_antonius_springorum_1887`, `maria_wilhelmina_antoinette_kattenbelt_1888`, `martha_gerarda_springorum_1921`; **Events (1):** `evt_birth_martha_gerarda_springorum_1921` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Midde, van, Emma Johanna.jpg` | `scan_geboorte_emma_johanna_van_midde_1912` | **Personen (1):** `emma_johanna_van_midde_1912`; **Events (1):** `evt_birth_emma_johanna_van_midde_1912` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Oldenboom, Johan Nicolaas 11-12-1826.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Oldenboom, Johanna Susanna (10-9-1910).jpg` | `scan_geboorte_johanna_susanna_oldenboom_1910` | **Personen (1):** `johanna_susanna_oldenboom_1910`; **Events (1):** `evt_birth_johanna_susanna_oldenboom_1910` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Pronk, Gezina (8-1-1820).jpeg` | `scan_geboorte_geesje_pronk_1820` | **Personen (1):** `gezina_pronk_1820`; **Events (1):** `evt_birth_gezina_pronk_1820` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Pronk, Gezina 08-01-1820.jpg` | *(bij `scan_geboorte_geesje_pronk_1820`)* | Zwart-wit duplicaatscan van fol. 29 (geboorte Geesje Pronk 10 jan. 1820) | `deels gekoppeld` |
| `resources/primary/geboorten/Geboorte - Schlepers, Anna Maria Gerada - 7-3-1902.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Siebelhoff, Susanna 23-4-1837.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Soppe, Johannes Wilhelmus 25-9-1902.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Springorum, Adrianus Johannes (5-12-1854).jpeg` | `scan_geboorte_adrianus_johannes_1854` | **Personen (1):** `adrianus_johannes_springorum_1854`; **Events (1):** `evt_birth_adrianus_johannes_springorum_1854` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Arnoldus Bernardus Antonius (28-2-1887).jpeg` | `scan_geboorte_arnoldus_1887` | **Personen (1):** `arnoldus_bernardus_antonius_springorum_1887`; **Events (1):** `evt_birth_arnoldus_bernardus_antonius_springorum_1887` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Catharina Adriana Johanna (22-8-1911).jpeg` | `scan_geboorte_catharina_1911` | **Personen (3):** `arnoldus_bernardus_antonius_springorum_1887`, `catharina_adriana_johanna_springorum_1911`, `maria_wilhelmina_antoinette_kattenbelt_1888`; **Events (1):** `evt_birth_catharina_adriana_johanna_springorum_1911` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Elisabeth Johanna Maria (23-9-1916).jpeg` | `scan_geboorte_elisabeth_johanna_1916` | **Personen (3):** `arnoldus_bernardus_antonius_springorum_1887`, `elisabeth_johanna_maria_springorum_1916`, `maria_wilhelmina_antoinette_kattenbelt_1888`; **Events (1):** `evt_birth_elisabeth_johanna_maria_springorum_1916` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Gerardus Hendricus (29-10-1816).jpeg` | `scan_geboorte_gerrit_1816` | **Personen (1):** `gerardus_hendricus_springorum_1816`; **Events (1):** `evt_birth_gerardus_hendricus_springorum_1816` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Gerardus Johannes (8-10-1845).jpeg` | `scan_geboorte_gerardus_johannes_1845` | **Personen (3):** `gerardus_hendricus_springorum_1816`, `gerardus_johannes_springorum_1845`, `gezina_pronk_1820`; **Events (1):** `evt_birth_gerardus_johannes_springorum_1845` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Gerhardus (30-1-1813).jpeg` | `scan_geboorte_gerhardus_1813` | **Personen (1):** `gerhardus_springorum_1813`; **Events (1):** `evt_birth_gerhardus_springorum_1813` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Gerrit.jpg` | *(bij `scan_geboorte_gerrit_1816`)* | Zwart-wit duplicaatscan van fol. 89 (geboorte Gerrit Springorum 29 okt. 1816) | `deels gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Johan Franciscus Nicolaas (14-12-1919).jpeg` | `scan_geboorte_johan_franciscus_1919` | **Personen (3):** `arnoldus_bernardus_antonius_springorum_1887`, `johan_franciscus_nicolaas_springorum_1919`, `maria_wilhelmina_antoinette_kattenbelt_1888`; **Events (1):** `evt_birth_johan_franciscus_nicolaas_springorum_1919` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Johannes Fransiscus (27-1-1895).jpg` | `scan_geboorte_johannes_franciscus_1895` | **Personen (3):** `johannes_franciscus_springorum_1895`, `johannes_springorum_1850`, `maria_theresia_lucia_bohm_1857`; **Events (1):** `evt_birth_johannes_franciscus_springorum_1895` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Maria Johanna Hendrika 13-07-1814.jpg` | `scan_geboorte_maria_johanna_hendrika_1814` | **Personen (3):** `elisabeth_bugge_1778`, `gerardus_springorum_1783`, `maria_johanna_hendrika_springorum_1814`; **Events (1):** `evt_birth_maria_johanna_hendrika_springorum_1814` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Paulina Henriëtte Anna (Pien) (3-1-1913).jpeg` | `scan_geboorte_paulina_1913` | **Personen (3):** `arnoldus_bernardus_antonius_springorum_1887`, `maria_wilhelmina_antoinette_kattenbelt_1888`, `paulina_henriette_anna_springorum_1913`; **Events (1):** `evt_birth_paulina_henriette_anna_springorum_1913` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Petronella Hendrica 17-04-1819.jpg` | `scan_geboorte_petronella_hendrica_1819` | **Personen (3):** `elisabeth_bugge_1778`, `gerardus_springorum_1783`, `petronella_hendrica_springorum_1819`; **Events (1):** `evt_birth_petronella_hendrica_springorum_1819` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Petrus Gijsbertus (20-2-1915).jpeg` | `scan_geboorte_petrus_gijsbertus_1915` | **Personen (1):** `petrus_gijsbertus_springorum_1915`; **Events (1):** `evt_birth_petrus_gijsbertus_springorum_1915` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte register - Springorum (1811-1812).jpeg` | *ontbreekt* | Tienjarentafel / indexregister BS Geboorten Amsterdam 1811–1812 (overzichtsindex) | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte register - Springorum (1813-1822).jpeg` | *ontbreekt* | Tienjarentafel / indexregister BS Geboorten Amsterdam 1813–1822 (overzichtsindex) | `nog niet gekoppeld` |

### `grafstenen_herdecke/` (25 bestanden — 0 geheel, 0 deels, 25 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/grafstenen_herdecke/PXL_20241227_101406102.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_101417274.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_101728668.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_102031382.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_103653700.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_103659466.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_103703940.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_103729658.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_103952091.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_103956148.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104000574.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104008397.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104117120.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104122236.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104125542.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104128364.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104209695.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104416998.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104422123.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104428586.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104432881.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104437840.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104445707.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104449277.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_herdecke/PXL_20241227_104512960.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |

### `grafstenen_kirchende_herdecke/` (6 bestanden — 5 geheel, 1 deels, 0 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/grafstenen_kirchende_herdecke/Grabplatte - Springorum - Steinhaus 1726-1790.jpg` | `scan_grabplatte_steinhaus_springorum_1790` | **Personen (2):** `johann_bernhard_springorum_1726`, `anna_eva_catharina_gertrud_steinhaus_1739`; **Events (2):** geboorte Johann 1726 en overlijden Johann 1790 (`proven_primary`); Anna Eva’s geboortedatum blijft open `conflict` (3 okt./16 okt./3 nov. 1739) | `deels gekoppeld` |
| `resources/primary/grafstenen_kirchende_herdecke/Grabplatte - Springorum Brenscheidt 1694-1778.jpg` | `scan_grabplatte_brenschede_springorum_1778` | **Personen (2):** `johann_bernhard_springorum_1696`, `gertrud_elisabeth_brenschede_1694`; **Events (3):** geboorte Johann 1695-02-04 en overlijdens 1775/1778 (`proven_primary`); Gertruds geboortelezing 1694-12-23 genoteerd maar niet gepromoveerd i.v.m. doop 1696 | `geheel gekoppeld` |
| `resources/primary/grafstenen_kirchende_herdecke/Grabplatte - Springorum, Anna Catharina (Kirchende, 14-7-1684) text.jpg` | `scan_grabplatte_anna_catharina_1684` | Grafische transcriptie bij grafplaat (`transcript_paths`); **Personen (1):** `anna_catharina_springorum_1667`; **Events (2):** `evt_death_anna_catharina_1684`, `evt_birth_anna_catharina_1667` | `geheel gekoppeld` |
| `resources/primary/grafstenen_kirchende_herdecke/Grabplatte - Springorum, Anna Catharina (Kirchende, 14-7-1684).jpg` | `scan_grabplatte_anna_catharina_1684` | **Personen (1):** `anna_catharina_springorum_1667`; **Events (2):** `evt_death_anna_catharina_1684` (`proven_primary`), `evt_birth_anna_catharina_1667` (leeftijdsindicatie) | `geheel gekoppeld` |
| `resources/primary/grafstenen_kirchende_herdecke/Grabplatte - Springorum, Johann Bernhard 1805.jpg` | `scan_grabplatte_johann_bernhard_1805` | **Personen (1):** `johann_bernhard_springorum_1763`; **Events (2):** `evt_death_johann_bernhard_springorum_1763_1805`, `evt_office_johann_bernhard_1763_ratsherr` (`proven_primary`); geboorte/huwelijk blijven `secondary_only` | `geheel gekoppeld` |
| `resources/primary/grafstenen_kirchende_herdecke/Grabplatte - Springorum, Johannes (Kirchende, 11-2-1694).jpg` | `scan_grabplatte_johannes_1694` | **Personen (1):** `johannes_springorum_1625`; **Events (1):** `evt_death_johannes_1694` | `geheel gekoppeld` |

### `huwelijken_en_ondertrouw/` (41 bestanden — 26 geheel, 1 deels, 0 niet gekoppeld, 14 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/huwelijken_en_ondertrouw/1913 Springorum - Munnen, Huwelijk.jpg` | `scan_huwelijk_petrus_munnen_1913` | **Personen (5):** `adrianus_johannes_springorum_1854`, `arnoldus_bernardus_antonius_springorum_1887`, `eleonora_maria_van_munnen_1887`, `maria_catharina_eva_collet_1861`, `petrus_gijsbertus_springorum_1885`; **Events (1):** `evt_marriage_petrus_gijsbertus_spring_1913` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/1920 Wallis - Springorum, Huwelijk.jpg` | `scan_huwelijk_wallis_springorum_1920` | **Personen (5):** `adrianus_johannes_springorum_1854`, `elisabeth_gesina_hendrika_springorum_1892`, `jan_wallis_1889`, `maria_catharina_eva_collet_1861`, `petrus_gijsbertus_springorum_1885`; **Events (1):** `evt_marriage_jan_wallis_1889_1920` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/1922 Springorum - Roos, Huwelijk.jpg` | `scan_huwelijk_johannes_roos_1922` | **Personen (5):** `gerardus_cornelis_henricus_springorum_1884`, `gerardus_johannes_springorum_1845`, `johanna_annetta_roos_1896`, `johannes_cornelis_petrus_springorum_1892`, `maria_elisabeth_borghols_1857`; **Events (1):** `evt_marriage_johannes_cornelis_petrus_1926` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/1923 Springorum - de Vries, Huwelijk.jpg` | `scan_huwelijk_gerardus_de_vries_1923` | **Personen (5):** `adrianus_johannes_springorum_1854`, `gerardus_johannes_adrianus_springorum_1894`, `maria_catharina_eva_collet_1861`, `martha_de_vries_1888`, `petrus_gijsbertus_springorum_1885`; **Events (1):** `evt_marriage_gerardus_johannes_adrian_1923` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/1929 Springorum - Van der torren, Huwelijk.jpg` | `scan_huwelijk_johannes_van_der_torren_1929` | **Personen (6):** `adrianus_johannes_springorum_1854`, `eleonora_maria_van_munnen_1887`, `johannes_gerardus_maria_springorum_1904`, `josina_wilhelmina_van_der_torren_1905`, `maria_catharina_eva_collet_1861`, `petrus_gijsbertus_springorum_1885`; **Events (1):** `evt_marriage_johannes_gerardus_maria__1929` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/1934 Springorum - Oldenboom, Huwelijk.jpg` | `scan_huwelijk_petrus_oldenboom_1934` | **Personen (4):** `arnoldus_bernardus_antonius_springorum_1887`, `johanna_susanna_oldenboom_1910`, `maria_wilhelmina_antoinette_kattenbelt_1888`, `petrus_gijsbertus_springorum_1915`; **Events (1):** `evt_marriage_petrus_gijsbertus_spring_1934` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Albrecht, Nicolaas & Holtzij, Anna Catharina (6-11-1761).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Ambergen - Stroeven (12-5-1829).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Broek - Heuvel (11-02-1896).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Collet - Moolhuizen (21-6-1849).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Heuvel - Voeten (25-11-1854).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Hinderman - Kaa (20-4-1764).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Kappelhoff-Springorum (7-5-1834).jpg` | `scan_huwelijk_kappelhoff_springorum_1834` | **Personen (4):** `abram_kappelhoff_1808`, `elisabeth_bugge_1778`, `gerardus_springorum_1783`, `helena_wilhelmina_springorum_1808`; **Events (2):** `evt_baptism_abram_kappelhoff_1808`, `evt_marriage_abram_kappelhoff_1808_1834` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Oldenboom - Herman (2-5-1861).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Oldenboom - Ibink Melenbrink  (21-11-1907).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Oldenboom - Ravekes (8-1-1817).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Oldenboom - Siebelhoff (20-10-1864).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Soppe - Schlepers (17-2-1928).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Borghols (18-11-1880).jpg` | `scan_huwelijk_gerardus_borghols_1880` | **Personen (6):** `adrianus_johannes_springorum_1854`, `gerardus_hendricus_springorum_1816`, `gerardus_johannes_springorum_1845`, `gezina_pronk_1820`, `johannes_springorum_1850`, `maria_elisabeth_borghols_1857`; **Events (1):** `evt_marriage_gerardus_johannes_spring_1880` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Böhm (15-5-1873).jpg` | `scan_huwelijk_johannes_bohm_1873` | **Personen (5):** `gerardus_hendricus_springorum_1816`, `gerardus_johannes_springorum_1845`, `gezina_pronk_1820`, `johannes_springorum_1850`, `maria_brigitta_bohm_1828`; **Events (1):** `evt_marriage_johannes_springorum_1850_1873` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Böhm (16-6-1893) b.jpg` | `scan_huwelijk_johannes_bohm_1893` | **Personen (5):** `gerardus_hendricus_springorum_1816`, `gezina_pronk_1820`, `johannes_springorum_1850`, `maria_brigitta_bohm_1828`, `maria_theresia_lucia_bohm_1857`; **Events (1):** `evt_marriage_johannes_springorum_1850_1893` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Böhm (16-6-1893).jpg` | *(bij `scan_huwelijk_johannes_bohm_1893`)* | Vervolgpagina 2 (getuigen & handtekeningen) van huwelijksakte Baarn 1893 No. 27 | `deels gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Collet (3-8-1882).jpg` | `scan_huwelijk_adrianus_collet_1882` | **Personen (4):** `adrianus_johannes_springorum_1854`, `gerardus_johannes_springorum_1845`, `johannes_springorum_1850`, `maria_catharina_eva_collet_1861`; **Events (1):** `evt_marriage_adrianus_johannes_spring_1882` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Goebel (28-10-1828).jpg` | `scan_huwelijk_caspar_goebel_sophia_springorum_1828` | **Personen (4):** `caspar_daniel_theodor_goebel_1803`, `sophia_wilhelmina_springorum_1805`, `johann_bernhard_springorum_1763`, `clara_christine_johanna_catharina_natrop_1782`; **Event (1):** huwelijk 1828-10-28 (`proven_primary`, place null); twee ouderrelaties gepromoveerd | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Hasemkamp (28-9-1738).jpeg` | *uitgesloten* | Geen Springorum: akte betreft Jan Dierich Singer (zie RB-002) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Holtzheij (30-5-1772).jpg` | `scan_proclamatie_joan_diederich_holtzheij_1772` | **Personen (3):** `joan_diederich_springorum_1732`, `anna_catharina_holtzhey_1738`, `johann_bernhard_springorum_1696`; **Event (1 nieuw):** `evt_mention_joan_diederich_holtzheij_consent_1772` (`proven_primary`) voor consent op verzoek; huwelijk/partner `secondary_only`; vaderrelatie `proven_primary`; ‘Jongman’ = open conflict | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Postkemper (23-11-1779).jpeg` | `scan_huwelijk_joannes_henricus_postkemper_1779` | **Personen (4):** `joannes_henricus_josephus_springorum_1753`, `maria_gertrud_postkemper_1754`, `johann_joseph_springorum_1711`, `anna_maria_strotmans_1717`; **Events (1):** `evt_marriage_joannes_henricus_josephu_1779` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Pronk (29-5-1844).jpg` | `scan_huwelijk_gerrit_pronk_1844` | **Personen (2):** `gerardus_hendricus_springorum_1816`, `gezina_pronk_1820`; **Events (1):** `evt_marriage_gerardus_hendricus_sprin_1844` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Springmüller (4-2-1791).jpeg` | `scan_huwelijk_joannes_henricus_springmuller_1791` | **Personen (4):** `joannes_henricus_josephus_springorum_1753`, `angela_springmuller_1768`, `johann_joseph_springorum_1711`, `anna_maria_strotmans_1717`; **Events (1):** `evt_marriage_joannes_henricus_josephu_1791` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Strijk (1742).jpg` | `scan_ondertrouw_strijk_springorum_1742` | **Personen (2 nieuw):** `koert_strijk_1742`, `elisabet_catharina_springorum_1742`; **Event (1):** `evt_mention_koert_strijk_elisabet_springorum_1742` voor ondertrouw (`proven_primary`); partnerrelatie en mogelijke identiteit met `elisabeth_springori_d1758` uitsluitend `hypothesis`, geen merge | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Vloothuis (19-5-1910).jpg` | `scan_huwelijk_gerardus_vloothuis_1910` | **Personen (2):** `gerardus_cornelis_henricus_springorum_1884`, `johanna_maria_helena_vloothuis_1888`; **Events (1):** `evt_marriage_gerardus_cornelis_henric_1910` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Wüstenfeld (29-5-1779).jpg` | `scan_proclamatie_johann_david_wuesterfeld_1779` | **Personen (3):** `johann_david_springorum_1760`, `maria_catharina_wuesterfeld`, `pet_joh_wuesterfeld`; **Event (1 nieuw):** derde proclamatie 1779-05-29 (`proven_primary`); partnerrelatie, echte voltrekking en exacte Bernhard-vader `secondary_only`; vader Pet. Joh. Wüstenfeld `proven_primary` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum, Henrich Johann - Buiren, Anna Catharina (30-11-1730).jpg` | `scan_huwelijk_heinrich_johann_1730` | **Personen (1):** `heinrich_johann_springorum_1698`; **Events (1):** `evt_marriage_heinrich_johann_1730` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - van Veen - Springorum (12-11-1874).jpg` | `scan_huwelijk_van_veen_springorum_1874` | **Personen (6):** `antonius_van_veen_1847`, `gerardus_hendricus_springorum_1816`, `gerardus_johannes_springorum_1845`, `gezina_pronk_1820`, `hendrica_gesina_springorum_1848`, `johannes_springorum_1850`; **Events (1):** `evt_marriage_antonius_van_veen_1847_1874` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk Consent - Albrecht, Nicolaas & Holtzij, Anna Catharina (28-10-1761).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Ondertrouw - Halenkamp - Springorum (20-7-1810).jpg` | `scan_ondertrouw_halenkamp_springorum_1810` | **Personen (4):** `dirk_halenkamp`, `helena_springorum_1781`, `joan_wilhelm_springorum_1744`, `petronella_weijers_1748`; **Events (1):** `evt_marriage_dirk_halenkamp_1810` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Ondertrouw - Hamkolk - Altmans (23-11-1787).jpg` | `scan_ondertrouw_hamkolk_altmans_1787` | **Personen (1):** `wilhelmina_altmans`; **Events (1):** `evt_marriage_hamkolk_altmans_1787` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Ondertrouw - Le Feber - Sprinkhoorn, Catlijntje (18-4-1671).jpg` | *uitgesloten* | Catlijntje Sprinkhoorn van Antwerpen (18) en Barnaerd Le Feber (25); geen bewezen Springorum-koppeling en daarom uit de stamboom gehouden; niet-verwantschap is evenmin bewezen | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Ondertrouw - Springorum - Altmans (19-8-1779).jpg` | `scan_ondertrouw_barend_1779` | **Personen (2):** `barend_springorum_1742`, `wilhelmina_altmans`; **Events (1):** `evt_marriage_barend_springorum_1742_1779` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Ondertrouw - Springorum - Bugge (31-7-1807).jpg` | `scan_ondertrouw_gerrit_bugge_1807` | **Personen (2):** `elisabeth_bugge_1778`, `gerardus_springorum_1783`; **Events (1):** `evt_marriage_gerardus_springorum_1783_1807` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Ondertrouw - Springorum - Weijers (12-4-1776).jpg` | `scan_ondertrouw_willem_1776` | **Personen (2):** `joan_wilhelm_springorum_1744`, `petronella_weijers_1748`; **Events (1):** `evt_marriage_joan_wilhelm_springorum__1776` | `geheel gekoppeld` |

### `johannes_springorum/` (4 bestanden — 3 geheel, 1 deels, 0 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/johannes_springorum/1670 Akte belenen landgoed aan J Springorum tbv klooster Marienborn.jpg` | `scan_lehnbrief_johann_primissarius_mersche_1670_1671` | **Personen (1 nieuw):** `johann_springorum_primissarius_bochum`; **Event (1):** property/leenbrief (`proven_primary`, datum unknown); bestandsnaam 1670 vs. slotlezing november 1671; D 114u nr. 74 niet geverifieerd | `geheel gekoppeld` |
| `resources/primary/johannes_springorum/R_AA_0544_02846_0001_r_4914x3644-detail.png` | `scan_revers_johann_primissarius_mersche_1670_1671` | **Personen (1):** `johann_springorum_primissarius_bochum`; **Event (1):** eigen revers (`proven_primary`, 19 november, jaar unknown); afzonderlijk instrument, waarschijnlijk hetzelfde transactiecomplex als de lehnbrief | `geheel gekoppeld` |
| `resources/primary/johannes_springorum/W_Kloster_Marienborn_Urk_075_3599x2291.jpg` | `scan_lehnbrief_mersche_melchior_1682` | **Personen (1):** `johann_springorum_primissarius_bochum`; **Event (1):** `evt_death_johann_primissarius_before_deed_1682` (`proven_primary`, datum unknown; alleen overlijden vóór uitreiking van de akte uit 1682); Melchior niet geïdentificeerd en niet met Jodocus gelijkgesteld | `geheel gekoppeld` |
| `resources/primary/johannes_springorum/w-kloster-marienborn-urk-075-3599x2291_orig.png` | *(bij `scan_lehnbrief_mersche_melchior_1682`)* | Alternatieve bewerking van dezelfde lehnbrief van 1682 (zelfde tekst, vouwen, ondertekening en zegelstrip); geen onafhankelijke bron | `deels gekoppeld` |

### `kerkboeken_henrichenburg/` (4 bestanden — 0 geheel, 2 deels, 2 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/kerkboeken_henrichenburg/Henrichenburg, St. Lambertus KB001a (Taufen 1725-1737).pdf` | `matricula_henrichenburg_kb001a` | **Personen (3):** `franciscus_antonius_springorum_1726`, `johan_hinrich_springorum_1728`, `johann_heinrich_springorum_henrichenburg`; **Events (2):** `evt_baptism_franciscus_antonius_1726`, `evt_baptism_johan_hinrich_1728` *(nb: Volledige register-PDF of los afschrift; geselecteerde inschrijvingen gekoppeld)* | `deels gekoppeld` |
| `resources/primary/kerkboeken_henrichenburg/Henrichenburg, St. Lambertus KB001b_1 (Sterbefälle 1730-1743).pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kerkboeken_henrichenburg/Henrichenburg, St. Lambertus KB001b_2 (Taufen 1737-1781).pdf` | `matricula_henrichenburg_kb001b2` | **Events (4):** `evt_baptism_barend_1742`, `evt_baptism_willem_1744`, `evt_birth_willem_1744`, `evt_mention_johann_heinrich_henrichenburg_1742` *(nb: Volledige register-PDF of los afschrift; geselecteerde inschrijvingen gekoppeld)* | `deels gekoppeld` |
| `resources/primary/kerkboeken_henrichenburg/Henrichenburg, St. Lambertus KB001b_3 (Heiraten 1733-1743).pdf` | *ontbreekt* | — | `nog niet gekoppeld` |

### `kranten/` (53 bestanden — 1 geheel, 0 deels, 47 niet gekoppeld, 5 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/kranten/19140407_003 De Gelderlander - Lintje Gerrit Springorum.PNG` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/19140407_003 De Gelderlander.png` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Bekendmaking - Springorum J. C. P. keel-, neus-, oorarts - Gooi en Eemlander 2-11-1964.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Examen - Springorum, P. G. - Utrechts Volksblad 1-4-1940.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Geboorte - Milder, Anna Theodora Maria - Twentsch dagblad Tubantia 24-1-1966.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/kranten/Geboorte - Milder, Maarten Maria Anthonius - Twentsch dagblad Tubantia 18-7-1962.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/kranten/Geboorte - Milder, Maria Johanna Catharina - Twentsche Courant 1961.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/kranten/Geboorte - Springorum - Algemeen Handelsblad 23-9-1894.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Geboorte - Springorum, Ad - De Amstelbode 5-12-1928.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Geboorte - Springorum, Anne - De Amstelbode 4-11-1925.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Geboorte - Springorum, Joannus Gerardus Marie 1904 - De Morgenpost 27-9-1904.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Geboorte - Springorum, Maria Sophia - De Gooi en Eemlander 6-8-1926.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Geboorte - Springorum, Marthe Gerarda - Nieuwe Haarlemsche courant 11-05-1921.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Geboorte - Springorum, Nicolaas Gerardus - Gooi en eemlander 1932.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Geboorte - Springorum, Paulus Gerardus Adrianus (Paultje) - De Volkskrant 1955.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Geboorte - Springorum, Pieter 19-02-1915.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Geboorte - Springorum, Th. P.A.F. - Nieuwe Haarlemsche Courant 9-5-1941.jpg` | `krant_geboorte_dick_springorum_1941` | **Personen (1):** `theodorus_petrus_alphonsus_franciscus_spring_1941`; **Events (1):** `evt_birth_theodorus_petrus_alphonsus_franciscus_spring_1941` *(secundair krantenbericht)* | `geheel gekoppeld` |
| `resources/primary/kranten/Gehuwd - Springorum - Roos - Het Vaderland 7-8-1926.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Getrouwd - Springorum - Kattenbelt - De Amstelbode 30-5-1911.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Huwelijk - Giesbers - Springorum 29-04-1953.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Huwelijk - Springorum - Pronk 1844.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Huwelijk - Springorum - Van den Broek - De Volkskrant 2-9-1947.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Huwelijk - Van Veen - Springorum - De Tijd 13-11-1874.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Huwelijk 12,5 - Springorum - Collet - De Morgenpost 1985.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Huwelijk 12.5 jaar - Springorum - Munnen - De Amstelbode 8-10-1925.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Huwelijk 25 jaar - Springorum - Collet - De Morgenpost 26-7-1907.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Huwelijk 25jr - Springorum - Borghols - De Morgenpost 7-11-1905.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Huwelijk 60 jaar - Springorum - Munnen - Limbursch Dagblad 1973.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Jubeleum - Springorum, G.J. Algemeen Handelsblad 4-3-1924.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Jubeleum - Springorum, G.J. De Courant 4-4-1924.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Jubeleum - Springorum, G.J. De Tijd 4-4-1904.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Krant - De Springorums - De Morgenpost 1-4-1904.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Krant - Springorum, Willem - Uit de hand te koop Kruidenierswinkel - Amsterdamse Courant 27-3-1777.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Krant, verloving Bep Springorum - John Franssen 1944.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Ondertrouw - Bugge - Krops 11-11-1774.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/kranten/Ondertrouw - Koehorst - Springorum - Utrechtse Courant 3-7-1899.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Ondertrouw - Springorum - Munnen - Amstelbode 1-4-1913.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Ondertrouw - Van Veen - Springorum - De Tijd 29-10-1874.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Oproep - Springorum, Nolly - De Tijd 30-6-1945.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Overlijden - Oldenboom, Theodoor Hendrik 12-9-1936.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/kranten/Overlijden - Springorum P. J. - De Locomotief 1885.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Overlijden - Springorum, Adrianus Johannes - De Amstelbode 27-09-1916.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Overlijden - Springorum, Anna (Annie) De Amstelbode 3-12-1927.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Overlijden - Springorum, Friedrich 1938.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Overlijden - Springorum, Gerardus - Algemeen Handelsblad 07-11-1882.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Overlijden - Springorum, Gerardus Cornelis Hendricus - De Maasbode 25-06-1962.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Overlijden - Springorum, Gerardus Johannes 1928.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Overlijden - Springorum, Gerardus Johannes Gé - De Telegraaf 16-7-1994.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Overlijden - Springorum, Joan Didrig - Amsterdamse courant 9-8-1810.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Overlijden - Springorum, Nico 1947.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Overlijden - Springorum, Petronella Hendrika - De Morgenpost 1-5-1895.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Overlijden - Torren - De Telegraaf 1985.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kranten/Verloofd - Springorum - Roos.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |

### `lav_nrw/` (61 bestanden — 0 geheel, 0 deels, 61 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181.pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0001.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0002.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0003.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0004.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0005.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0006.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0007.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0008.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0009.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0010.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0011.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0012.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0013.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0014.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0015.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0016.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0017.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0018.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0019.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0020.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0021.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0022.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0023.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0024.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0025.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0026.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0027.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0028.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0029.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0030.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0031.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0032.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0033.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0034.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0035.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0036.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0037.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0038.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0039.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0040.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0041.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0042.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0043.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0044.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0045.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0046.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0047.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0048.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0049.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0050.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0051.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0052.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0053.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0054.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0055.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0056.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0057.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0058.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0059.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/lav_nrw/LAV_NRW--Abt_Westfalen--D002--00181/LAV_W_D002_00181_0060.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |

### `overige_akten/` (8 bestanden — 0 geheel, 0 deels, 8 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/overige_akten/1943 Springorum Adrianus 9-3-1917, Krijgsgevangen.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overige_akten/Militie - Springorum, Gerrit (29-10-1816).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overige_akten/Patientenregister - Springorum, Pieter Johannus 21-01-1861.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overige_akten/Patientenregister - Sprinkhoorn, Hendrik (1818).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overige_akten/Patientenregisters - Springorum, Petrus Jacobus 21-01-1861 - C.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overige_akten/Patientenregisters - Springorum, Petrus Jacobus 21-01-1861.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overige_akten/Tewerkgesteld - Morssink, Herman 1914 B.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overige_akten/Tewerkgesteld - Morssink, Herman 1914.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |

### `overlijden_en_begraven/` (72 bestanden — 35 geheel, 2 deels, 8 niet gekoppeld, 27 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/overlijden_en_begraven/1945 Springorum, Arnoldus Bernardus Antonius, Akte overlijden.jpg` | *(bij `scan_overlijden_arnoldus_1945`)* | Volledige zwart-wit duplicaatscan van BS Overlijden Amsterdam 1945 No. 168 (fol. 29v) | `deels gekoppeld` |
| `resources/primary/overlijden_en_begraven/Begraven - Springhoorn, Gerhardus Hendricus (28-7-1811).jpg` | `scan_begraven_gerhardus_hendricus_1811` | **Personen (1):** `gerhardus_hendricus_springorum_1809`; **Events (2):** `evt_burial_gerhardus_hendricus_springorum_1809`, `evt_death_gerhardus_hendricus_springorum_1809` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Begraven - Weijers, Pietronella (18-11-1801).jpg` | `scan_begraven_pietronella_weijers_1801` | **Personen (2):** `joan_wilhelm_springorum_1744`, `petronella_weijers_1748`; **Events (1):** `evt_burial_petronella_weijers_1748` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Albrecht, Nicolaas (31-8-1771).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Bugge, Casper 5-3-1783.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Bugge, Elisabeth (6-1-1859).jpg` | `scan_overlijden_elisabeth_bugge_1859` | **Personen (3):** `elisabeth_bugge_1778`, `gerardus_hendricus_springorum_1816`, `gerardus_springorum_1783`; **Events (1):** `evt_death_elisabeth_bugge_1778` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Böhm, Maria Brigitta (16-2-1893).jpg` | `scan_overlijden_maria_brigitta_bohm_1893` | **Personen (2):** `johannes_springorum_1850`, `maria_brigitta_bohm_1828`; **Events (1):** `evt_death_maria_brigitta_bohm_1828` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Collet, Maria Catharina Eva (23-5-1943).jpeg` | `scan_overlijden_maria_collet_1943` | **Personen (1):** `maria_catharina_eva_collet_1861`; **Events (1):** `evt_death_maria_catharina_eva_collet_1861` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Hamkolk, Joannes Bernardus Josephus (15-6-1791).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Herman, Caroline 9-7-1863.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Holtzhey, Anna Catharina (2-12-1815).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Johanna Gertruda Engelina Wilhelmina Ibink Melenbrink 24-8-1964.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Kaa, Eva (4-4-1797).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Kattenbelt, Maria Wilhelmina Antoinette (4-6-1971).jpeg` | `scan_overlijden_maria_kattenbelt_1971` | **Personen (2):** `arnoldus_bernardus_antonius_springorum_1887`, `maria_wilhelmina_antoinette_kattenbelt_1888`; **Events (1):** `evt_death_maria_wilhelmina_antoinette_kattenbelt_1888` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Oldenboom, Nicolaas 17-8-1885.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Oldenboom, Theodoor Hendrik 12-9-1936.JPG` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Pronk, Geesje (17-1-1865).jpeg` | `scan_overlijden_geesje_pronk_1865` | **Personen (2):** `gerardus_hendricus_springorum_1816`, `gezina_pronk_1820`; **Events (1):** `evt_death_gezina_pronk_1820` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Siebelhoff, Susanna (30-10-1930).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springhoorn, Gerhardus Hendricus (24-7-1811).jpeg` | `scan_overlijden_gerhardus_hendricus_1811` | **Personen (1):** `gerhardus_hendricus_springorum_1809`; **Events (1):** `evt_death_gerhardus_hendricus_springorum_1809` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springhoren, Willem (zv Christiaan) (31-3-1788).jpg` | `scan_begraven_christina_1788` | **Personen (1):** `christina_theodora_springorum_1788`; **Events (1):** `evt_burial_christina_theodora_1788` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springhorum, Willem (zv Cornelis) (14-7-1787).jpg` | `scan_begraven_cornelis_1787` | **Personen (1):** `cornelius_gemini_springorum_1785`; **Events (1):** `evt_burial_cornelius_gemini_1787` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springmüller, Anna Cath (1798) [moeder Angela Springmüller].jpeg` | `scan_begraven_anna_catharina_pils_1798` | **Personen (1):** `angela_springmuller_1768` (begrafenis moeder Anna Cath. Springmülen nata Pils, 14 dec. 1798, oud 59 jr., St. Lambertus pag. 26) | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Arnoldus Bernardus Antonius (12-9-1945).jpeg` | `scan_overlijden_arnoldus_1945` | **Personen (2):** `arnoldus_bernardus_antonius_springorum_1887`, `maria_wilhelmina_antoinette_kattenbelt_1888`; **Events (1):** `evt_death_arnoldus_bernardus_antonius_springorum_1887` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Barend (05-01-1787).jpg` | `scan_begraven_barend_1787` | **Personen (1):** `barend_springorum_1742`; **Events (1):** `evt_burial_barend_1787` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Christopffer (18-8-1637) & Elisabeth (26-8-1637).jpg` | `scan_begraven_kinderen_reinhard_1637` | **Personen (4):** `christoph_springorum_1628`, `elisabeth_springorum_d1637`, `hermann_springorum_1637`, `reinhard_springorum_1593`; **Events (3):** `evt_burial_christoph_1637`, `evt_burial_elisabeth_1637`, `evt_burial_hermann_1637` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Doortje (19-4-1813).jpg` | `scan_overlijden_doortje_1813` | **Personen (1):** `theodora_springorum_1790`; **Events (1):** `evt_death_theodora_springorum_1790` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Doortje (6-3-1789).jpg` | `scan_begraven_doortje_1784` | **Personen (1):** `petronella_dorothea_springorum_1779`; **Events (1):** `evt_burial_petronella_dorothea_springorum_1779` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Elisabeth Catharina (1758).jpg` | `scan_begraven_elisabeth_springori_1758` | **Personen (1):** `elisabeth_springori_d1758` *(nieuw, RB-015)*; **Events (1):** `evt_burial_elisabeth_springori_1758` (DTB fol. 23, 12 jan. 1758, huisvrouw Koert Streijk, Bloemstraat) | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Else (27-11-1644).jpg` | `scan_begraven_else_1644` | **Personen (1):** `else_springorum_1639`; **Events (1):** `evt_burial_else_1644` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Fransiscus Jospeph (28-2-1814).jpeg` | `scan_begraven_franciscus_joseph_1814_franciscus_1815` | **Personen (2):** `franciscus_joseph_springorum_1780`, `franciscus_wilhelmus_springorum_1795`; **Events (2):** `evt_burial_franciscus_joseph_1814` (pag. 2, 28 feb. 1814, Custos, 33 jr.), `evt_burial_franciscus_wilhelmus_1815` (pag. 3, 31 juli 1815, 20 jr. 7 mnd.) | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Gerardus (14-11-1823).jpg` | `scan_overlijden_gerardus_1823` | **Personen (1):** `gerardus_springorum_1783`; **Events (1):** `evt_death_gerardus_springorum_1783` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Gerardus Fransiscus (15-2-1859).jpg` | `scan_overlijden_gerardus_fransiscus_1859` | **Personen (3):** `gerardus_fransiscus_springorum_1857`, `gerardus_hendricus_springorum_1816`, `gezina_pronk_1820`; **Events (1):** `evt_death_gerardus_fransiscus_springorum_1857` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Gerrit (14-7-1813).jpeg` | `scan_overlijden_gerrit_1813` | **Personen (3):** `elisabeth_bugge_1778`, `gerardus_springorum_1783`, `gerhardus_springorum_1813`; **Events (1):** `evt_death_gerhardus_springorum_1813` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Gerrit (4-11-1882).jpg` | `scan_overlijden_gerrit_1882` | **Personen (1):** `gerardus_hendricus_springorum_1816`; **Events (1):** `evt_death_gerardus_hendricus_springorum_1816` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Gregorius (26-8-1821) & Keienhoester-Springorum, Anna Maria Catharina (5-5-1822).jpeg` | `scan_overlijden_gregorius_1821_anna_maria_catharina_1822` | **Personen (2):** `anna_maria_catharina_springorum_1756`, `joannes_gregorius_springorum_1797`; **Events (4):** `evt_burial_anna_maria_catharina_springorum_1756`, `evt_burial_joannes_gregorius_1821`, `evt_death_anna_maria_catharina_springorum_1756`, `evt_death_joannes_gregorius_springorum_1797` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Helena Wilhelmina (29-9-1854).jpg` | `scan_overlijden_helena_wilhelmina_1854` | **Personen (2):** `abram_kappelhoff_1808`, `helena_wilhelmina_springorum_1808`; **Events (1):** `evt_death_helena_wilhelmina_springorum_1808` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Hendricus Bern. 1785.jpg` | `scan_begraven_hendricus_bernardus_1785` | **Personen (1):** `hendricus_bernardus_springorum_1784`; **Events (1):** `evt_burial_hendricus_bernardus_1785` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Henrig (29-7-1800).jpeg` | `scan_begraven_henrig_custos_1800` | **Personen (1):** `henricus_josephus_springorum_1751`; **Events (1):** `evt_burial_henricus_josephus_1800` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Joan Didrig 6-8-1810 - Amsterdamsche Courant.jpg` | `krant_overlijden_joan_didrig_1810` | **Personen (1):** `joan_diederich_springorum_1732`; **Events (1):** `evt_death_joan_diederich_springorum_1732_1810` *(secundair krantenbericht weduwe A.C. Holtzhey)* | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Johann Heinrich (20-2-1742).jpg` | *ontbreekt* | Herdecke-zijtak (1-jarig kind van raadslid J.B. Springorum sr.; uitgesloten als koster Henrichenburg, zie RB-002) | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Johannes 07-01-1850.jpg` | `scan_overlijden_johannes_1913` | **Personen (5):** `gerardus_hendricus_springorum_1816`, `gezina_pronk_1820`, `johannes_springorum_1850`, `maria_brigitta_bohm_1828`, `maria_theresia_lucia_bohm_1857`; **Events (1):** `evt_death_johannes_springorum_1850` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Joseph (23-9-1795).jpeg` | `scan_begraven_joseph_1795` | **Personen (1):** `johann_joseph_springorum_1711`; **Events (2):** `evt_birth_joseph_1711`, `evt_burial_joseph_1795` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Maria (16-3-1755).jpg` | `scan_begraven_johanna_maria_springorum_1755` | **Personen (1):** `johanna_maria_springorum_1754`; **Events (1):** `evt_burial_johanna_maria_springorum_1755` (DTB fol. 72, 16 mrt. 1755, *Johannus Springorum / Johanna Maria*, Kromme Elleboogsteeg) | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Maria (28-11-1785) detail.jpg` | *(bij `scan_begraven_maria_1785`)* | Detailuitsnede van gekoppelde begraafscan Maria (1785) | `deels gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Maria (28-11-1785).jpg` | `scan_begraven_maria_1785` | **Personen (1):** `maria_springorum_d1785`; **Events (1):** `evt_burial_maria_springorum_d1785` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Paulina Henriette Anna (30-8-1934).jpeg` | `scan_overlijden_paulina_1934` | **Personen (3):** `arnoldus_bernardus_antonius_springorum_1887`, `maria_wilhelmina_antoinette_kattenbelt_1888`, `paulina_henriette_anna_springorum_1913`; **Events (1):** `evt_death_paulina_henriette_anna_springorum_1913` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Reinhard (27-9-1666).jpg` | `scan_begraven_reinhard_1666` | **Personen (1):** `reinhard_springorum_1593`; **Events (1):** `evt_burial_reinhard_1666` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Sprinkhoven, Joseph (19-8-1785).jpg` | *uitgesloten* | Andere familienaam (Sprinkhoven) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Stroeven, Margarita 21-4-1887.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Strotmans, Anna Maria (22-6-1793).jpeg` | `scan_begraven_anna_maria_strotmans_1793` | **Personen (1):** `anna_maria_strotmans_1717`; **Events (1):** `evt_burial_anna_maria_strotmans_1793` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Swaan, Hijntje (5-8-1878).jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Pronk (1873-1882) a.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Pronk (1873-1882) b.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Pronk (1883-1892) a.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Pronk (1883-1892) b.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1811-1812).jpeg` | *ontbreekt* | Tienjarentafel / indexregister BS Overlijden Amsterdam (overzichtsindex) | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1813-1822).jpeg` | *ontbreekt* | Tienjarentafel / indexregister BS Overlijden Amsterdam (overzichtsindex) | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1823-1832).jpeg` | *ontbreekt* | Tienjarentafel / indexregister BS Overlijden Amsterdam (overzichtsindex) | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1833-1842).jpg` | *ontbreekt* | Tienjarentafel / indexregister BS Overlijden Amsterdam (overzichtsindex) | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1843-1852).jpg` | *ontbreekt* | Tienjarentafel / indexregister BS Overlijden Amsterdam (overzichtsindex) | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1853-1862).jpg` | *ontbreekt* | Tienjarentafel / indexregister BS Overlijden Amsterdam (overzichtsindex) | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1863-1872).jpg` | *ontbreekt* | Tienjarentafel / indexregister BS Overlijden Amsterdam (overzichtsindex) | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1823-1832) a.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1823-1832) b.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1833-1842) a.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1833-1842) b.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1843-1852) a.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1843-1852) b.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1853-1862) a.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1853-1862) b.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1863-1872) a.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1863-1872) b.jpeg` | *ontbreekt* | Indexregister aangetrouwde familie (Pronk/Swaan) | `uitgesloten/geen Springorum` |

### `verjaardagskalender/` (12 bestanden — 0 geheel, 0 deels, 12 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/verjaardagskalender/01.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/verjaardagskalender/02.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/verjaardagskalender/03.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/verjaardagskalender/04.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/verjaardagskalender/05.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/verjaardagskalender/06.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/verjaardagskalender/07.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/verjaardagskalender/08.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/verjaardagskalender/09.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/verjaardagskalender/10.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/verjaardagskalender/11.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/verjaardagskalender/12.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |

### `voc/` (6 bestanden — 0 geheel, 0 deels, 0 niet gekoppeld, 6 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/voc/VoC - Springhorn, Coenraad Johan Peter (20-5-1756) b.jpg` | *uitgesloten* | Schip *d'Oranje Zaal* fol. 170 (20 mei 1756): *Coenraad Johan Peter Springhorn van Hamburg* (Noord-Duitse familie *Springhorn*, geen *Springorum*) | `uitgesloten/geen Springorum` |
| `resources/primary/voc/VoC - Springhorn, Coenraad Johan Peter (20-5-1756).jpg` | *uitgesloten* | Schip *Zuijderburgh* fol. 313 (6 sept. 1756): *Coenraad Johan Peter Springhorn van Hamburg* (Noord-Duitse familie *Springhorn*, geen *Springorum*) | `uitgesloten/geen Springorum` |
| `resources/primary/voc/VoC - Sprinkhoorn, Claas (18-11-1750).jpg` | *uitgesloten* | Schip *Griessenburgh* fol. 52 (18 nov. 1750): *Claas Sprinkhoorn van Elmshooren* [Elmshorn, Holstein] (geen Westfaalse *Springorum*) | `uitgesloten/geen Springorum` |
| `resources/primary/voc/VoC - Sprinkhoorn, Claas (3-10-1752).jpg` | *uitgesloten* | Schip *De Drie Heuvelen* fol. 47 (17 aug. 1752): *Claas Sprinkhoorn van Elmshooren* [Elmshorn, Holstein] (geen Westfaalse *Springorum*) | `uitgesloten/geen Springorum` |
| `resources/primary/voc/VoC - Sprinkhooven, Nicolaas (10-3-1737).jpg` | *uitgesloten* | Schip *De Diemermeer* fol. 139 (10 mrt. 1737): *Nicolaas Sprinkhooven van Almskooren* [Elmshorn, Holstein] (geen Westfaalse *Springorum*) | `uitgesloten/geen Springorum` |
| `resources/primary/voc/VoC - Sprinkhorm, Johan (8-6-1771 o 20-10-1771).jpg` | *uitgesloten* | Schip *Biekvliet* fol. 65 (5 apr. – 20 okt. 1771): *Johan Sprinkhorm van Elmsholm* [Elmshorn, Holstein] (geen Westfaalse *Springorum*) | `uitgesloten/geen Springorum` |
