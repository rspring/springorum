# Inventarisatie en structurele koppeling van lokale primaire bronnen (`resources/primary/`)

- **Datum audit:** 2026-04-06
- **Totaal gescande bestanden in `resources/primary/` (strikt read-only):** **502**
- **Primaire bronrecords in `data/sources/` (`source_type: primary`):** **68** (waarvan **42** nieuw visueel geverifieerd en gekoppeld in deze slag, bovenop **10** uit RB-016 en **16** eerder gekoppelde kernscans)
- **Validatie:** `python3 scripts/validate_tree.py --strict` → **0 fouten, 0 waarschuwingen, 4 open bronconflicten**

## 1. Dekking per submap

| Submap (`resources/primary/...`) | Totaal | Geheel gekoppeld | Deels gekoppeld | Nog niet gekoppeld | Uitgesloten / geen Springorum |
|---|---:|---:|---:|---:|---:|
| `archiefkaarten` | 29 | 0 | 0 | 29 | 0 |
| `archiefregister_1766` | 7 | 0 | 0 | 7 | 0 |
| `barend_springorum` | 34 | 2 | 5 | 27 | 0 |
| `bevolkingsregister_en_registraties` | 27 | 1 | 0 | 25 | 1 |
| `didrig_springorum` | 11 | 0 | 0 | 11 | 0 |
| `dopen_en_getuigen` | 67 | 25 | 2 | 33 | 7 |
| `familiefotos` | 1 | 0 | 0 | 1 | 0 |
| `geboorten` | 34 | 6 | 0 | 21 | 7 |
| `grafstenen_herdecke` | 25 | 0 | 0 | 25 | 0 |
| `grafstenen_kirchende_herdecke` | 6 | 1 | 0 | 5 | 0 |
| `huwelijken_en_ondertrouw` | 41 | 8 | 0 | 20 | 13 |
| `johannes_springorum` | 4 | 0 | 0 | 4 | 0 |
| `kerkboeken_henrichenburg` | 4 | 0 | 2 | 2 | 0 |
| `kranten` | 53 | 0 | 0 | 48 | 5 |
| `lav_nrw` | 61 | 0 | 0 | 61 | 0 |
| `overige_akten` | 8 | 0 | 0 | 8 | 0 |
| `overlijden_en_begraven` | 72 | 23 | 2 | 19 | 28 |
| `verjaardagskalender` | 12 | 0 | 0 | 12 | 0 |
| `voc` | 6 | 0 | 0 | 6 | 0 |
| **Totaal** | **502** | **66** | **11** | **364** | **61** |

## 2. Samenvatting van de 42 nieuw gekoppelde kernscans (Batches A–E)

In deze slag zijn **42 primaire scans** uit `resources/primary/` op hoge resolutie paleografisch gelezen, vastgelegd in `data/sources/scan_*.yaml`, gekoppeld aan alle daarin genoemde personen (kind, ouders, partners, getuigen/peters en aangevers) en gebruikt om gebeurtenissen en relaties te promoveren van `secondary_only` naar `proven_primary`:

1. **Batch A — Henrichenburg (St. Lambertus, 8 scans):** gezin van *Johann Joseph Springorum (ca. 1711–1795)* & *Anna Maria Strotmans*: begrafenis Anna Maria Strotmans (`1793-06-22`), dopen van *Maria Susanna Josepha* (`1746`), *Joannes Hermanus Josephus* (`1749`), *Henricus Josephus* (`1751`), *Joannes Henricus Josephus* (`1753`) en *Anna Maria Catharina* (`1756`), begrafenis koster *Henrig Springorum* (`1800-07-29`), en overlijden + begrafenis van *Joannes Gregorius* (`1821-08-26` / `28`) & *Anna Maria Catharina Keienhoester-Springorum* (`1822-05-05` / `08`).
2. **Batch B — Amsterdam DTB (10 scans):** gezin van *Joan Wilhelm (Willem) Springorum (1744–1809)* & *Petronella Weijers*: ondertrouw (`1776-04-12`, *van Hendrikenborg*), boeteregister trouwen buiten Amsterdam (`1776-05-01`, Buiksloot ƒ 6), dopen van *Petronella Dorothea* (`1779`), *Helena* (`1781`), *Gerrit* (`1783`), tweeling *Joseph Willem & Cornelius Gemini* (`1785`), *Wilhelmus Bernardus* (`1786`), *Christina Theodora* (`1788`), en begrafenissen van *Cornelis* (`1787-07-14`) en *Christina* (`1788-03-31`).
3. **Batch C — Amsterdam DTB/BS (10 scans):** begrafenissen/overlijdens van *Doortje I* (`1784-03-06`) en *Doortje II* (`1813-04-19`); gezin van *Gerardus (Gerrit) Springorum (1783–1823)* & *Elisabeth Bugge* (doop `1778-08-13`, ondertrouw `1807-07-31`, dopen *Helena Wilhelmina* `1808` en *Gerardus Henricus* `1809`, overlijden `1811`, geboorten *Gerhardus* `1813` en *Gerrit* `1816`, overlijden *Gerardus* `1823-11-14`).
4. **Batch D — Amsterdam BS (10 scans):** directe lijn 1844–1945: huwelijk *Gerrit (1816) × Gezina Pronk* (`1844-05-29`), geboorte *Adrianus Johannes* (`1854-12-05`), overlijden *Gerrit* (`1882-11-04`), huwelijk *Adrianus Johannes × Maria Catharina Eva Collet* (`1882-08-03`), geboorte (`1861-02-16`) & overlijden (`1943-05-23`) *M.C.E. Collet*, geboorte (`1887-12-28`) & overlijden (`1945-09-12`) *Arnoldus Bernardus Antonius*, geboorte *Petrus Gijsbertus* (`1915-02-19`), en huwelijk *Gerardus Cornelis Henricus × J.M.H. Vloothuis* (`1910-05-19`).
5. **Batch E — Overlijdens-/begraafscans directe echtgenotes (4 scans):** begrafenis *Pietronella Weijers* (`1801-11-18`, Leidse Kerkhof), en BS-overlijdensakten van *Elisabeth Bugge* (`1859-01-06`), *Geesje Pronk* (`1865-01-17`) en *Maria Wilhelmina Antoinette Kattenbelt* (`1971-06-04`).

## 3. Paleografische en chronologische correcties t.o.v. GEDCOM / bestandsnamen

| Persoon | Oude waarde (GEDCOM / bestandsnaam) | Gecorrigeerde primaire waarde | Reden / scan |
|---|---|---|---|
| `henricus_josephus_springorum_1751` | Geb. `15-08-1751` / overl. `29-07-1800` | Geb. **`1751-10-15`**, ged. **`1751-10-18`**; begr. **`1800-07-29`** (`burial`) | `15 8br` = oktober (niet augustus); `Sepultus Henrig Springorum custos, ætatis 48` is een begraafdatum |
| `anna_maria_catharina_springorum_1756` | Geb. `08-04` / ged. `09-04-1756` | Geb. **`1756-04-09`**, ged. **`1756-04-13`**; overl. `1822-05-05`, begr. `1822-05-08` | Scan p. 53: `nata 9na April, baptizat 13`; overlijdensregister 1822 geeft zowel sterf- als begraafdatum |
| `anna_maria_strotmans_1717` | `death` `1793-06-22` | **`burial` `1793-06-22`** | Scan p. 18: `22da Jun: Sepulta` (strikte scheiding `death` vs. `burial`) |
| `cornelius_gemini_springorum_1785` | `death` `1787-07-14` | **`burial` `1787-07-14`** | Begraafregister Leidse Kerkhof (kinderlijk) |
| `christina_theodora_springorum_1788` | `death` `1788-03-31` | **`burial` `1788-03-31`** | Begraafregister Leidse Kerkhof (`Christiaan` [Christina], kinderlijk) |
| `petronella_dorothea_springorum_1779` | Bestandsnaam `6-3-1789` | **`burial` `1784-03-06`** | Scan fol. 49 vermeldt letterlijk `6 Maart 1784` (typefout in bestandsnaam) |
| `gerardus_hendricus_springorum_1816` × `gezina_pronk_1820` | Huwelijk `1844-11-04` (GEDCOM) | Huwelijk **`1844-05-29`** | BS Huwelijksakte Amsterdam 1844 No. 130 |
| `arnoldus_bernardus_antonius_springorum_1887` | Bestandsnaam `28-2-1887` | Geb. **`1887-12-28`** | BS Geboorteakte Amsterdam 1887 No. 13024 (`achtentwintig December`) |
| `petrus_gijsbertus_springorum_1915` | Bestandsnaam `20-2-1915` | Geb. **`1915-02-19`** (aangifte `20-02-1915`) | BS Geboorteakte Amsterdam 1915 No. 1974 |
| Spook- / niet-Springorum-scans | `Benedictus (1742)`, `Hasemkamp (1738)`, `Springmüller`, `Sprinkhoven`, `Springerom` | **Uitgesloten** (`uitgesloten/geen Springorum`) | Voorkomt vervuiling van `data/persons/` door mislezingen (`Benedicat Deus`, `Jan Dierich Singer`) of andere familienamen |

## 4. Prioriteiten voor handmatige vervolgcontrole

1. **19e-/20e-eeuwse Amsterdamse BS-akten & archiefkaarten** (`geboorten/` 28 overig, `huwelijken_en_ondertrouw/` 21 Springorum-akten, `overlijden_en_begraven/` 21 Springorum-scans, `archiefkaarten/` 29 kaarten): snelle winst voor alle zijtakken van *Gerrit (1816)*, *Adrianus Johannes (1854)* en *Arnoldus (1887)*.
2. **Henrichenburg zijtak *Joannes Henricus Josephus (1753)* & peters/getuigen** (`dopen_en_getuigen/` 1780–1812, `huwelijken_en_ondertrouw/` 1779–1834): o.a. *Francis Joseph (1780/1791)*, *Theodorus Henri (1782/1793)*, *Joes Stephanus Henricus (1785)*, *Maria Susanna (1788)*, *Francis Wilhel (1795)*, *Joes Gregor (1797)*, *Henricus (1800)* en *Taufregister ONDUIDELIJK Johgan Joseph (1739)*.
3. **Maritieme dossiers *Barend Springorum (1742–1787)*** (`barend_springorum/` 27 overige bestanden: kwitanties, procuraties, scheepsverklaring Olhof, kaperbuit, VOC-monsterrol 1763) + `didrig_springorum/` (11 bestanden) + `voc/` (6 bestanden).
4. **Duitse archief- en grafsteendossiers** (`lav_nrw/` 61 scans, `grafstenen_herdecke/` 25 fotos, `grafstenen_kirchende_herdecke/` 5 overige fotos, `johannes_springorum/` 4 bestanden, `archiefregister_1766/` 7 PDFs, `kerkboeken_henrichenburg/` KB001b_1 & KB001b_3): relevant voor Herdecke/Kirchende/Bochum en vroegmoderne vermeldingen.
5. **Krantenknipsels, bevolkingsregisters en verjaardagskalender** (`kranten/` 53, `bevolkingsregister_en_registraties/` 26 overig, `verjaardagskalender/` 12): aanvullend context- en adresbewijs.

## 5. Volledige inventarisatie van alle 502 bestanden in `resources/primary/`

### `archiefkaarten/` (29 bestanden — 0 geheel, 0 deels, 29 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/archiefkaarten/Archiefkaart - Collet, Maria Catharina Eva 16-2-1861.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Kattenbelt, Maria Wilhelmina Antoinette (Rietje) 1888.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Meijer, de, Margaretha Alida - 28-7-1920.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Morssink, Hermanus Petrus Maria 1914.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Morssink, Petrus Hermanus Marie 1902.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Munnen, Eleonora Maria, van 1887.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Reekers, Petrus Benedictus Maria 11-9-1910.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Adrianus Johannes 05-12-1854.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Adrianus Johannes 1917.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Adrianus Johannus 09-03-1917 (verwijzing).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Arnoldus Bernardus Antonius 1887.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Catharina Adriana Johanna 1911.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Elisabeth Gesina Hendrika 1892.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Elisabeth Henrica Maria 1920.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Elisabeth Johanna Maria 1916.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Gerardus Cornelis Hendricus 12-04-1884.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Gerardus Johannes 1937.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Gerardus Johannes Adrianus 1894.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Henrica Gerarda Maria 1918.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Henricus Gerardus Maria 1912.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Johan Fransiscus Nicolaas 1919.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Johanna Maria Aletta 1945.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Johannes Gerardus Maria 1904.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Johannes Henricus Joseph Maria 1915.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Martha Gerarda 1921.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Petrus Gijsbertus (13-5-1885).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Springorum, Simon Willem Joseph Maria (1-3-1926).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Torren, van der, Josina Wilhelmina (24-4-1905).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/archiefkaarten/Archiefkaart - Vloothuis, Johanna Maria Helena (23-8-1888).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |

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

### `barend_springorum/` (34 bestanden — 2 geheel, 5 deels, 27 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/barend_springorum/Kwitantie - Springorum (11-4-1782) a.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Kwitantie - Springorum (11-4-1782) b.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Kwitantie - Springorum (11-4-1782) c - HC.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Kwitantie - Springorum (11-4-1782) c.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Kwitantie - Springorum (11-4-1782).pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/NL-HaNA_1.01.46_1330_0079-groot.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/NL-HaNA_1.01.46_1330_0080-groot.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Overeenkomst verdeling buit II.pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Overeenkomst verdeling buit.pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Overlijden - Springorum Barend.jpg` | *(bij `scan_overlijden_barend_1787`)* | Mogelijke duplicaat-/alternatieve scan van overlijden Barend (1787); handmatig te checken (via `scan_overlijden_barend_1787`: 0 pers., 0 evt.) | `deels gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Likman (3-10-1782) a.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Likman (3-10-1782) b.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Likman (3-10-1782) c.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Likman (3-10-1782) detail.png` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Schermer (19-1-1782) a.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Schermer (19-1-1782) b.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Schermer (19-1-1782) c.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Procuratie - Springorum, Schermer (19-1-1782).pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Scheepsverklaring - Olhof, Jan (26-9-1782) a.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Scheepsverklaring - Olhof, Jan (26-9-1782) b.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Scheepsverklaring - Olhof, Jan (26-9-1782) c.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Scheepsverklaring - Olhof, Jan (26-9-1782) d.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Scheepsverklaring - Olhof, Jan (26-9-1782) e.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Testament - Springorum - Altmans (27-12-1786) a.jpg` | `scan_testament_barend_1786` | **Personen (2):** `barend_springorum_1742`, `wilhelmina_altmans`; **Events (1):** `evt_will_barend_altmans_1786` | `geheel gekoppeld` |
| `resources/primary/barend_springorum/Testament - Springorum - Altmans (27-12-1786) b detail.png` | *(bij `scan_testament_barend_1786`)* | Detailuitsnede van pagina b van gekoppeld testament (via `scan_testament_barend_1786`: 2 pers., 1 evt.) | `deels gekoppeld` |
| `resources/primary/barend_springorum/Testament - Springorum - Altmans (27-12-1786) b.jpg` | *(bij `scan_testament_barend_1786`)* | Vervolgpagina b van gekoppeld testament (a-d gelezen in RB-016) (via `scan_testament_barend_1786`: 2 pers., 1 evt.) | `deels gekoppeld` |
| `resources/primary/barend_springorum/Testament - Springorum - Altmans (27-12-1786) c.jpg` | *(bij `scan_testament_barend_1786`)* | Vervolgpagina c van gekoppeld testament (a-d gelezen in RB-016) (via `scan_testament_barend_1786`: 2 pers., 1 evt.) | `deels gekoppeld` |
| `resources/primary/barend_springorum/Testament - Springorum - Altmans (27-12-1786) d.jpg` | *(bij `scan_testament_barend_1786`)* | Vervolgpagina d van gekoppeld testament (a-d gelezen in RB-016) (via `scan_testament_barend_1786`: 2 pers., 1 evt.) | `deels gekoppeld` |
| `resources/primary/barend_springorum/VOC - Barent Springhoorn (8-5-1763) L.png` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/VOC - Barent Springhoorn (8-5-1763) R.png` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/VOC - Barent Springhoorn (8-5-1763).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/VOC - Barent Springhoorn (8-5-1763).png` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/barend_springorum/Veiling buit - Amsterdamse courant (31-08-1782).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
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

### `didrig_springorum/` (11 bestanden — 0 geheel, 0 deels, 11 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/didrig_springorum/Insinuatie - Springorum, J.D. (15-5-1761) a.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/didrig_springorum/Insinuatie - Springorum, J.D. (15-5-1761) b.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/didrig_springorum/Insinuatie - Springorum, J.D. (15-5-1761) c.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/didrig_springorum/Kwitantie - Springorum, J.D. (16-9-1755) a.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/didrig_springorum/Kwitantie - Springorum, J.D. (16-9-1755) b.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/didrig_springorum/Kwitantie - Springorum, J.D. (16-9-1755) c.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/didrig_springorum/Scheepsverklaring - Springorum, J.D. (11-7-1755) a.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/didrig_springorum/Scheepsverklaring - Springorum, J.D. (11-7-1755) b.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/didrig_springorum/Scheepsverklaring - Springorum, J.D. (11-7-1755) c detail.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/didrig_springorum/Scheepsverklaring - Springorum, J.D. (11-7-1755) c.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/didrig_springorum/Scheepsverklaring - Springorum, J.D. (11-7-1755) d.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |

### `dopen_en_getuigen/` (67 bestanden — 25 geheel, 2 deels, 33 niet gekoppeld, 7 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/dopen_en_getuigen/Doop - Bugge, Elisabeth (13-08-1778).jpg` | `scan_doop_elisabeth_bugge_1778` | **Personen (1):** `elisabeth_bugge_1778`; **Events (1):** `evt_baptism_elisabeth_bugge_1778` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Hamkolk, Joannes Bernardus Josephus (19-3-1791).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/dopen_en_getuigen/Doop - Kaa, Eva (11-3-1725).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/dopen_en_getuigen/Doop - Kaa, Johanna (1-6-1721).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/dopen_en_getuigen/Doop - Springerom, Diderick (15-9-1672), Steenbergen.jpg` | *uitgesloten* | Andere familie (Springerom te Steenbergen, Brabant) | `uitgesloten/geen Springorum` |
| `resources/primary/dopen_en_getuigen/Doop - Springmüller, Angel (28-6-1768).jpeg` | *uitgesloten* | Andere familienaam (Springmüller) | `uitgesloten/geen Springorum` |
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
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Francis Joseph (15-11-1791).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Francis Joseph (17-8-1780).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Francis Joseph (19-8-1780) B.jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Francis Wilhel (18-1-1795).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Fransiscus Antonius (25-2-1726).jpg` | `scan_doop_franciscus_antonius_1726` | **Personen (2):** `franciscus_antonius_springorum_1726`, `johann_heinrich_springorum_henrichenburg`; **Events (1):** `evt_baptism_franciscus_antonius_1726`; **Claims (1):** `clm_two_johann_heinrichs_identity` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Fransiscus Josephus (19-2-1812).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Gerardus (Gerrit) (13-6-1783).jpg` | `scan_doop_gerrit_1783` | **Personen (1):** `gerardus_springorum_1783`; **Events (1):** `evt_baptism_gerardus_springorum_1783` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Gerardus Henricus (24-12-1809).png` | `scan_doop_gerardus_henricus_1809` | **Personen (1):** `gerhardus_hendricus_springorum_1809`; **Events (1):** `evt_baptism_gerhardus_hendricus_springorum_1809` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Göde (24-6-1633).jpg` | `scan_doop_goede_1633` | **Personen (1):** `goede_springorum_1633`; **Events (1):** `evt_baptism_goede_1633` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Helena (29-3-1781).jpg` | `scan_doop_helena_1781` | **Personen (1):** `helena_springorum_1781`; **Events (1):** `evt_baptism_helena_springorum_1781` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Helena Gerdrauth (30-9-1731).jpg` | `abschrift_doop_helena_gerdrauth_1731` | **Personen (2):** `heinrich_johann_springorum_1698`, `helene_elisabeth_springorum_kirchende`; **Events (1):** `evt_mention_helene_elisabeth_1731` *(nb: Volledige register-PDF of los afschrift; geselecteerde inschrijvingen gekoppeld)* | `deels gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Helena Wilhelmina (10-1-1808).jpg` | `scan_doop_helena_wilhelmina_1808` | **Personen (1):** `helena_wilhelmina_springorum_1808`; **Events (1):** `evt_baptism_helena_wilhelmina_springorum_1808` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Henricus (16-2-1800).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Henricus Bernardus (10-11-1784).jpg` | `scan_doop_hendricus_bernardus_1784` | **Personen (2):** `hendricus_bernardus_springorum_1784`, `wilhelmina_altmans`; **Events (1):** `evt_baptism_hendricus_bernardus_springorum_1784` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Henricus Josephus (15-8-1751).jpg` | `scan_doop_henricus_josephus_1751` | **Personen (1):** `henricus_josephus_springorum_1751`; **Events (2):** `evt_baptism_henricus_josephus_springorum_1751`, `evt_birth_henricus_josephus_springorum_1751` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Hermann (6-4-1637).jpg` | `scan_doop_hermann_1637` | **Personen (2):** `hermann_springorum_1637`, `reinhard_springorum_1593`; **Events (1):** `evt_baptism_hermann_1637`; **Claims (1):** `clm_hermann_vs_philipp_hermann` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Joan Wilm (23-11-1744).jpg` | `scan_doop_willem_1744` | **Personen (1):** `joan_wilhelm_springorum_1744`; **Events (2):** `evt_baptism_willem_1744`, `evt_birth_willem_1744` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Joannes Henricus Josephus (12-11-1753).jpg` | `scan_doop_joannes_henricus_josephus_1753` | **Personen (1):** `joannes_henricus_josephus_springorum_1753`; **Events (2):** `evt_baptism_joannes_henricus_josephus_springorum_1753`, `evt_birth_joannes_henricus_josephus_springorum_1753` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Joannes Hermanus Josephus (7-8-1749).jpg` | `scan_doop_joannes_hermanus_josephus_1749` | **Personen (1):** `joannes_hermanus_josephus_springorum_1749`; **Events (2):** `evt_baptism_joannes_hermanus_josephus_springorum_1749`, `evt_birth_joannes_hermanus_josephus_springorum_1749` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Joannes Hermanus Josephus (8-1749).jpg` | *(bij `scan_doop_joannes_hermanus_josephus_1749`)* | Alternatieve/kortere uitsnede van gekoppelde doopscan 1749 (via `scan_doop_joannes_hermanus_josephus_1749`: 1 pers., 2 evt.) | `deels gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Joes Gregor (7-4-1797).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Joes Stephanus Henricus (11-4-1785).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johan Fridrich Carl (23-11-1806).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johan Heinrich (20-10-1728).jpg` | `scan_doop_johan_hinrich_1728` | **Personen (2):** `johan_hinrich_springorum_1728`, `johann_heinrich_springorum_henrichenburg`; **Events (1):** `evt_baptism_johan_hinrich_1728`; **Claims (1):** `clm_two_johann_heinrichs_identity` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johann Bernhardt (19-10-1726).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johann Dietherich (7-5-1732).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johann Dietherich (7-9-1728).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johann Peter (20-7-1730).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johanna Maria (20-10-1754) - detail.jpg` | *ontbreekt* | Detailuitsnede bij Doop Johanna Maria (20-10-1754) | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johanna Maria (20-10-1754).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Johannes (15-7-1625).png` | `scan_doop_johannes_1625` | **Personen (3):** `johannes_springorum_1625`, `katharina_vasolt`, `reinhard_springorum_1593`; **Events (2):** `evt_baptism_johannes_1625`, `evt_mention_katharina_vasolt_1625` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Josephus Bernhardus Henricus (Barend) (8-8-1742).png` | `scan_doop_barend_1742` | **Personen (3):** `barend_springorum_1742`, `johann_heinrich_springorum_henrichenburg`, `johann_joseph_springorum_1711`; **Events (2):** `evt_baptism_barend_1742`, `evt_mention_johann_heinrich_henrichenburg_1742`; **Claims (1):** `clm_two_johann_heinrichs_identity` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Maria Catharina Carolina (4-9-1809).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Maria Susanna (16-7-1788).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Maria Susanna Josepha (14-11-1746).jpg` | `scan_doop_maria_susanna_josepha_1746` | **Personen (1):** `maria_susanna_josepha_springorum_1746`; **Events (2):** `evt_baptism_maria_susanna_josepha_springorum_1746`, `evt_birth_maria_susanna_josepha_springorum_1746` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Petronella Dorothea (16-6-1779).jpg` | `scan_doop_petronella_dorothea_1779` | **Personen (1):** `petronella_dorothea_springorum_1779`; **Events (1):** `evt_baptism_petronella_dorothea_springorum_1779` | `geheel gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Theodorus Henri (25-10-1782).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/dopen_en_getuigen/Doop - Springorum, Theodorus Henricus (29-1-1793).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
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
| `resources/primary/dopen_en_getuigen/Taufregister - ONDUIDELIJK Johgan Joseph Springorum (5-2-1739).jpeg` | *ontbreekt* | Handmatige paleografische controle nodig (onduidelijke lezing) | `nog niet gekoppeld` |

### `familiefotos/` (1 bestanden — 0 geheel, 0 deels, 1 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/familiefotos/Springorum - Familiefoto.png` | *ontbreekt* | — | `nog niet gekoppeld` |

### `geboorten/` (34 bestanden — 6 geheel, 0 deels, 21 niet gekoppeld, 7 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/geboorten/1888 Maria Wilhelmina Antoinette (Rietje) Kattenbelt - Geboorte.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/1894 Maria Johanna Hendrika Springorum 13 jan 1894.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Arnolda Springorum (13-2-1923).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Böhm, Maria Brigitta 15-11-1828.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Böhm, Maria Theresia Lucia 19-08-1857.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Collet, Maria Catharina Eva (16-2-1861).jpeg` | `scan_geboorte_maria_collet_1861` | **Personen (1):** `maria_catharina_eva_collet_1861`; **Events (1):** `evt_birth_maria_catharina_eva_collet_1861` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Harman, Carolina 15-9-1835.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Heuvel, van den, Joanna Maria 05-01-1866.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Ibink Melenbrink  25-8-1884.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Martha Gerarda Springorum (30-4-1921).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Midde, van, Emma Johanna.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Oldenboom, Johan Nicolaas 11-12-1826.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Oldenboom, Johanna Susanna (10-9-1910).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Pronk, Gezina (8-1-1820).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Pronk, Gezina 08-01-1820.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Schlepers, Anna Maria Gerada - 7-3-1902.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Siebelhoff, Susanna 23-4-1837.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Soppe, Johannes Wilhelmus 25-9-1902.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/geboorten/Geboorte - Springorum, Adrianus Johannes (5-12-1854).jpeg` | `scan_geboorte_adrianus_johannes_1854` | **Personen (1):** `adrianus_johannes_springorum_1854`; **Events (1):** `evt_birth_adrianus_johannes_springorum_1854` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Arnoldus Bernardus Antonius (28-2-1887).jpeg` | `scan_geboorte_arnoldus_1887` | **Personen (1):** `arnoldus_bernardus_antonius_springorum_1887`; **Events (1):** `evt_birth_arnoldus_bernardus_antonius_springorum_1887` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Catharina Adriana Johanna (22-8-1911).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Elisabeth Johanna Maria (23-9-1916).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Gerardus Hendricus (29-10-1816).jpeg` | `scan_geboorte_gerrit_1816` | **Personen (1):** `gerardus_hendricus_springorum_1816`; **Events (1):** `evt_birth_gerardus_hendricus_springorum_1816` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Gerardus Johannes (8-10-1845).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Gerhardus (30-1-1813).jpeg` | `scan_geboorte_gerhardus_1813` | **Personen (1):** `gerhardus_springorum_1813`; **Events (1):** `evt_birth_gerhardus_springorum_1813` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Gerrit.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Johan Franciscus Nicolaas (14-12-1919).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Johannes Fransiscus (27-1-1895).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Maria Johanna Hendrika 13-07-1814.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Paulina Henriëtte Anna (Pien) (3-1-1913).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Petronella Hendrica 17-04-1819.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte - Springorum, Petrus Gijsbertus (20-2-1915).jpeg` | `scan_geboorte_petrus_gijsbertus_1915` | **Personen (1):** `petrus_gijsbertus_springorum_1915`; **Events (1):** `evt_birth_petrus_gijsbertus_springorum_1915` | `geheel gekoppeld` |
| `resources/primary/geboorten/Geboorte register - Springorum (1811-1812).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/geboorten/Geboorte register - Springorum (1813-1822).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |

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

### `grafstenen_kirchende_herdecke/` (6 bestanden — 1 geheel, 0 deels, 5 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/grafstenen_kirchende_herdecke/Grabplatte - Springorum - Steinhaus 1726-1790.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_kirchende_herdecke/Grabplatte - Springorum Brenscheidt 1694-1778.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_kirchende_herdecke/Grabplatte - Springorum, Anna Catharina (Kirchende, 14-7-1684) text.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_kirchende_herdecke/Grabplatte - Springorum, Anna Catharina (Kirchende, 14-7-1684).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_kirchende_herdecke/Grabplatte - Springorum, Johann Bernhard 1805.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/grafstenen_kirchende_herdecke/Grabplatte - Springorum, Johannes (Kirchende, 11-2-1694).jpg` | `scan_grabplatte_johannes_1694` | **Personen (1):** `johannes_springorum_1625`; **Events (1):** `evt_death_johannes_1694` | `geheel gekoppeld` |

### `huwelijken_en_ondertrouw/` (41 bestanden — 8 geheel, 0 deels, 20 niet gekoppeld, 13 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/huwelijken_en_ondertrouw/1913 Springorum - Munnen, Huwelijk.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/1920 Wallis - Springorum, Huwelijk.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/1922 Springorum - Roos, Huwelijk.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/1923 Springorum - de Vries, Huwelijk.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/1929 Springorum - Van der torren, Huwelijk.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/1934 Springorum - Oldenboom, Huwelijk.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Albrecht, Nicolaas & Holtzij, Anna Catharina (6-11-1761).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Ambergen - Stroeven (12-5-1829).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Broek - Heuvel (11-02-1896).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Collet - Moolhuizen (21-6-1849).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Heuvel - Voeten (25-11-1854).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Hinderman - Kaa (20-4-1764).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Kappelhoff-Springorum (7-5-1834).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Oldenboom - Herman (2-5-1861).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Oldenboom - Ibink Melenbrink  (21-11-1907).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Oldenboom - Ravekes (8-1-1817).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Oldenboom - Siebelhoff (20-10-1864).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Soppe - Schlepers (17-2-1928).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Borghols (18-11-1880).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Böhm (15-5-1873).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Böhm (16-6-1893) b.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Böhm (16-6-1893).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Collet (3-8-1882).jpg` | `scan_huwelijk_adrianus_collet_1882` | **Personen (4):** `adrianus_johannes_springorum_1854`, `gerardus_johannes_springorum_1845`, `johannes_springorum_1850`, `maria_catharina_eva_collet_1861`; **Events (1):** `evt_marriage_adrianus_johannes_spring_1882` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Goebel (28-10-1828).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Hasemkamp (28-9-1738).jpeg` | *uitgesloten* | Geen Springorum: akte betreft Jan Dierich Singer (zie RB-002) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Holtzheij (30-5-1772).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Postkemper (23-11-1779).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Pronk (29-5-1844).jpg` | `scan_huwelijk_gerrit_pronk_1844` | **Personen (2):** `gerardus_hendricus_springorum_1816`, `gezina_pronk_1820`; **Events (1):** `evt_marriage_gerardus_hendricus_sprin_1844` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Springmüller (4-2-1791).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Strijk (1742).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Vloothuis (19-5-1910).jpg` | `scan_huwelijk_gerardus_vloothuis_1910` | **Personen (2):** `gerardus_cornelis_henricus_springorum_1884`, `johanna_maria_helena_vloothuis_1888`; **Events (1):** `evt_marriage_gerardus_cornelis_henric_1910` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum - Wüstenfeld (29-5-1779).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - Springorum, Henrich Johann - Buiren, Anna Catharina (30-11-1730).jpg` | `scan_huwelijk_heinrich_johann_1730` | **Personen (1):** `heinrich_johann_springorum_1698`; **Events (1):** `evt_marriage_heinrich_johann_1730`; **Claims (1):** `clm_two_johann_heinrichs_identity` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk - van Veen - Springorum (12-11-1874).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Huwelijk Consent - Albrecht, Nicolaas & Holtzij, Anna Catharina (28-10-1761).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/huwelijken_en_ondertrouw/Ondertrouw - Halenkamp - Springorum (20-7-1810).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Ondertrouw - Hamkolk - Altmans (23-11-1787).jpg` | `scan_ondertrouw_hamkolk_altmans_1787` | **Personen (1):** `wilhelmina_altmans`; **Events (1):** `evt_marriage_hamkolk_altmans_1787` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Ondertrouw - Le Feber - Sprinkhoorn, Catlijntje (18-4-1671).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Ondertrouw - Springorum - Altmans (19-8-1779).jpg` | `scan_ondertrouw_barend_1779` | **Personen (2):** `barend_springorum_1742`, `wilhelmina_altmans`; **Events (1):** `evt_marriage_barend_springorum_1742_1779` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Ondertrouw - Springorum - Bugge (31-7-1807).jpg` | `scan_ondertrouw_gerrit_bugge_1807` | **Personen (2):** `elisabeth_bugge_1778`, `gerardus_springorum_1783`; **Events (1):** `evt_marriage_gerardus_springorum_1783_1807` | `geheel gekoppeld` |
| `resources/primary/huwelijken_en_ondertrouw/Ondertrouw - Springorum - Weijers (12-4-1776).jpg` | `scan_ondertrouw_willem_1776` | **Personen (2):** `joan_wilhelm_springorum_1744`, `petronella_weijers_1748`; **Events (1):** `evt_marriage_joan_wilhelm_springorum__1776` | `geheel gekoppeld` |

### `johannes_springorum/` (4 bestanden — 0 geheel, 0 deels, 4 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/johannes_springorum/1670 Akte belenen landgoed aan J Springorum tbv klooster Marienborn.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/johannes_springorum/R_AA_0544_02846_0001_r_4914x3644-detail.png` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/johannes_springorum/W_Kloster_Marienborn_Urk_075_3599x2291.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/johannes_springorum/w-kloster-marienborn-urk-075-3599x2291_orig.png` | *ontbreekt* | — | `nog niet gekoppeld` |

### `kerkboeken_henrichenburg/` (4 bestanden — 0 geheel, 2 deels, 2 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/kerkboeken_henrichenburg/Henrichenburg, St. Lambertus KB001a (Taufen 1725-1737).pdf` | `matricula_henrichenburg_kb001a` | **Personen (3):** `franciscus_antonius_springorum_1726`, `johan_hinrich_springorum_1728`, `johann_heinrich_springorum_henrichenburg`; **Events (2):** `evt_baptism_franciscus_antonius_1726`, `evt_baptism_johan_hinrich_1728` *(nb: Volledige register-PDF of los afschrift; geselecteerde inschrijvingen gekoppeld)* | `deels gekoppeld` |
| `resources/primary/kerkboeken_henrichenburg/Henrichenburg, St. Lambertus KB001b_1 (Sterbefälle 1730-1743).pdf` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/kerkboeken_henrichenburg/Henrichenburg, St. Lambertus KB001b_2 (Taufen 1737-1781).pdf` | `matricula_henrichenburg_kb001b2` | **Events (4):** `evt_baptism_barend_1742`, `evt_baptism_willem_1744`, `evt_birth_willem_1744`, `evt_mention_johann_heinrich_henrichenburg_1742` *(nb: Volledige register-PDF of los afschrift; geselecteerde inschrijvingen gekoppeld)* | `deels gekoppeld` |
| `resources/primary/kerkboeken_henrichenburg/Henrichenburg, St. Lambertus KB001b_3 (Heiraten 1733-1743).pdf` | *ontbreekt* | — | `nog niet gekoppeld` |

### `kranten/` (53 bestanden — 0 geheel, 0 deels, 48 niet gekoppeld, 5 uitgesloten)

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
| `resources/primary/kranten/Geboorte - Springorum, Th. P.A.F. - Nieuwe Haarlemsche Courant 9-5-1941.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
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

### `overlijden_en_begraven/` (72 bestanden — 23 geheel, 2 deels, 19 niet gekoppeld, 28 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/overlijden_en_begraven/1945 Springorum, Arnoldus Bernardus Antonius, Akte overlijden.jpg` | *(bij `scan_overlijden_arnoldus_1945`)* | Alternatieve scan van gekoppelde overlijdensakte Arnoldus (1945) (via `scan_overlijden_arnoldus_1945`: 2 pers., 1 evt.) | `deels gekoppeld` |
| `resources/primary/overlijden_en_begraven/Begraven - Springhoorn, Gerhardus Hendricus (28-7-1811).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Begraven - Weijers, Pietronella (18-11-1801).jpg` | `scan_begraven_pietronella_weijers_1801` | **Personen (2):** `joan_wilhelm_springorum_1744`, `petronella_weijers_1748`; **Events (1):** `evt_burial_petronella_weijers_1748` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Albrecht, Nicolaas (31-8-1771).jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Bugge, Casper 5-3-1783.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Bugge, Elisabeth (6-1-1859).jpg` | `scan_overlijden_elisabeth_bugge_1859` | **Personen (3):** `elisabeth_bugge_1778`, `gerardus_hendricus_springorum_1816`, `gerardus_springorum_1783`; **Events (1):** `evt_death_elisabeth_bugge_1778` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Böhm, Maria Brigitta (16-2-1893).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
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
| `resources/primary/overlijden_en_begraven/Overlijden - Springmüller, Anna Cath (1798) [moeder Angela Springmüller].jpeg` | *uitgesloten* | Andere familienaam (Springmüller) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Arnoldus Bernardus Antonius (12-9-1945).jpeg` | `scan_overlijden_arnoldus_1945` | **Personen (2):** `arnoldus_bernardus_antonius_springorum_1887`, `maria_wilhelmina_antoinette_kattenbelt_1888`; **Events (1):** `evt_death_arnoldus_bernardus_antonius_springorum_1887` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Barend (05-01-1787).jpg` | `scan_begraven_barend_1787` | **Personen (1):** `barend_springorum_1742`; **Events (1):** `evt_burial_barend_1787` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Christopffer (18-8-1637) & Elisabeth (26-8-1637).jpg` | `scan_begraven_kinderen_reinhard_1637` | **Personen (4):** `christoph_springorum_1628`, `elisabeth_springorum_d1637`, `hermann_springorum_1637`, `reinhard_springorum_1593`; **Events (3):** `evt_burial_christoph_1637`, `evt_burial_elisabeth_1637`, `evt_burial_hermann_1637`; **Claims (1):** `clm_hermann_vs_philipp_hermann` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Doortje (19-4-1813).jpg` | `scan_overlijden_doortje_1813` | **Personen (1):** `theodora_springorum_1790`; **Events (1):** `evt_death_theodora_springorum_1790` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Doortje (6-3-1789).jpg` | `scan_begraven_doortje_1784` | **Personen (1):** `petronella_dorothea_springorum_1779`; **Events (1):** `evt_burial_petronella_dorothea_springorum_1779` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Elisabeth Catharina (1758).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Else (27-11-1644).jpg` | `scan_begraven_else_1644` | **Personen (1):** `else_springorum_1639`; **Events (1):** `evt_burial_else_1644` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Fransiscus Jospeph (28-2-1814).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Gerardus (14-11-1823).jpg` | `scan_overlijden_gerardus_1823` | **Personen (1):** `gerardus_springorum_1783`; **Events (1):** `evt_death_gerardus_springorum_1783` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Gerardus Fransiscus (15-2-1859).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Gerrit (14-7-1813).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Gerrit (4-11-1882).jpg` | `scan_overlijden_gerrit_1882` | **Personen (1):** `gerardus_hendricus_springorum_1816`; **Events (1):** `evt_death_gerardus_hendricus_springorum_1816` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Gregorius (26-8-1821) & Keienhoester-Springorum, Anna Maria Catharina (5-5-1822).jpeg` | `scan_overlijden_gregorius_1821_anna_maria_catharina_1822` | **Personen (2):** `anna_maria_catharina_springorum_1756`, `joannes_gregorius_springorum_1797`; **Events (4):** `evt_burial_anna_maria_catharina_springorum_1756`, `evt_burial_joannes_gregorius_1821`, `evt_death_anna_maria_catharina_springorum_1756`, `evt_death_joannes_gregorius_springorum_1797` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Helena Wilhelmina (29-9-1854).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Hendricus Bern. 1785.jpg` | `scan_begraven_hendricus_bernardus_1785` | **Personen (1):** `hendricus_bernardus_springorum_1784`; **Events (1):** `evt_burial_hendricus_bernardus_1785` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Henrig (29-7-1800).jpeg` | `scan_begraven_henrig_custos_1800` | **Personen (1):** `henricus_josephus_springorum_1751`; **Events (1):** `evt_burial_henricus_josephus_1800` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Joan Didrig 6-8-1810 - Amsterdamsche Courant.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Johann Heinrich (20-2-1742).jpg` | *ontbreekt* | Herdecke-zijtak (1-jarig kind van raadslid J.B. Springorum sr.; uitgesloten als koster in RB-002, nog niet als eigen persoon in data/) | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Johannes 07-01-1850.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Joseph (23-9-1795).jpeg` | `scan_begraven_joseph_1795` | **Personen (1):** `johann_joseph_springorum_1711`; **Events (2):** `evt_birth_joseph_1711`, `evt_burial_joseph_1795`; **Claims (1):** `clm_two_johann_heinrichs_identity` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Maria (16-3-1755).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Maria (28-11-1785) detail.jpg` | *(bij `scan_begraven_maria_1785`)* | Detailuitsnede van gekoppelde begraafscan Maria (28-11-1785) (via `scan_begraven_maria_1785`: 1 pers., 1 evt.) | `deels gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Maria (28-11-1785).jpg` | `scan_begraven_maria_1785` | **Personen (1):** `maria_springorum_d1785`; **Events (1):** `evt_burial_maria_springorum_d1785` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Paulina Henriette Anna (30-8-1934).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Springorum, Reinhard (27-9-1666).jpg` | `scan_begraven_reinhard_1666` | **Personen (1):** `reinhard_springorum_1593`; **Events (1):** `evt_burial_reinhard_1666` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Sprinkhoven, Joseph (19-8-1785).jpg` | *uitgesloten* | Andere familienaam (Sprinkhoven) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Stroeven, Margarita 21-4-1887.jpg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden - Strotmans, Anna Maria (22-6-1793).jpeg` | `scan_begraven_anna_maria_strotmans_1793` | **Personen (1):** `anna_maria_strotmans_1717`; **Events (1):** `evt_burial_anna_maria_strotmans_1793` | `geheel gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden - Swaan, Hijntje (5-8-1878).jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Pronk (1873-1882) a.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Pronk (1873-1882) b.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Pronk (1883-1892) a.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Pronk (1883-1892) b.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1811-1812).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1813-1822).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1823-1832).jpeg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1833-1842).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1843-1852).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1853-1862).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Springorum (1863-1872).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1823-1832) a.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1823-1832) b.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1833-1842) a.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1833-1842) b.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1843-1852) a.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1843-1852) b.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1853-1862) a.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1853-1862) b.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1863-1872) a.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |
| `resources/primary/overlijden_en_begraven/Overlijden register - Swaan (1863-1872) b.jpeg` | *ontbreekt* | Aangetrouwde zijlijn / voorouders van aangetrouwde partner (geen Springorum in kernmodel) | `uitgesloten/geen Springorum` |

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

### `voc/` (6 bestanden — 0 geheel, 0 deels, 6 niet gekoppeld, 0 uitgesloten)

| Bestand / lokaal pad | Bronrecord (`source_id`) | Gekoppelde personen & gebeurtenissen / toelichting | Status |
|---|---|---|---|
| `resources/primary/voc/VoC - Springhorn, Coenraad Johan Peter (20-5-1756) b.jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/voc/VoC - Springhorn, Coenraad Johan Peter (20-5-1756).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/voc/VoC - Sprinkhoorn, Claas (18-11-1750).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/voc/VoC - Sprinkhoorn, Claas (3-10-1752).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/voc/VoC - Sprinkhooven, Nicolaas (10-3-1737).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
| `resources/primary/voc/VoC - Sprinkhorm, Johan (8-6-1771 o 20-10-1771).jpg` | *ontbreekt* | — | `nog niet gekoppeld` |
