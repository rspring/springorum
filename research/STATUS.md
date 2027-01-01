# Project Springorum — Actueel Status- en Onderzoeksoverzicht

- **Peildatum snapshot:** gebaseerd op live bestanden in `data/`, `research/`, `resources/` na RB-016 Batch 1 (`archiefkaarten/` + overige 19e/20e-eeuwse Amsterdamse & Baarnse BS-akten)
- **Modelupdate RB-001:** `clm_sibertus_reinhard_relation` en de bijbehorende ouderrelatie zijn omgezet van `conflict` naar `hypothesis`; alle lezingen en externe archiefvragen blijven bewaard.
- **Single Source of Truth:** `data/` (`persons/`, `events/`, `sources/`, `claims/`)
- **Referentie-anker:** `reinhard_springorum_1593` (`generation: 0`)
- **Kernprincipes:** zie `AGENTS.md` en `data/SCHEMA.md`

---

## 1. Huidige stand & kerncijfers (Snapshot)

### Datamodel (`data/`)
| Entiteit | Totaal | Uitsplitsing |
|---|---:|---|
| **Personen** (`data/persons/`) | **539** | 536 historisch/overleden · **3** gemarkeerd met `living: true` |
| — *Generatie-ankering* | **539** | **248** met vaste `generation` t.o.v. Reinhard (0) · **291** met `estimated_generation` (± marge) |
| **Gebeurtenissen** (`data/events/`) | **1.175** | **184** `proven_primary` · **989** `secondary_only` · **2** `conflict` |
| — *Per event-type* | **1.175** | `birth`: 450 · `death`: 313 · `baptism`: 212 · `marriage`: 150 · `burial`: 36 · `mention`: 7 · `property`: 3 · `other`: 2 · `office`: 1 · `will`: 1 |
| **Bronnen** (`data/sources/`) | **148** | **131** `primary` · **14** `secondary` · **1** `manuscript` (NAP 1965) · **1** `online_database` (springorum.nl) · **1** `dna` (MyHeritage DNA 2025) |
| **Claims** (`data/claims/`) | **7** | **1** `proven_primary` · **1** `secondary_only` · **4** `hypothesis` · **1** `conflict` |

### Relaties per bewijsniveau (`data/persons/`)
| Relatietype | `proven_primary` | `secondary_only` | `hypothesis` | `conflict` | Totaal |
|---|---:|---:|---:|---:|---:|
| **Ouder-kindrelaties** (`parents`) | **134** | **548** | **6** | **0** | **688** |
| **Unieke huwelijks-/partnerrelaties** (`spouses`) | **42** | **150** | **0** | **0** | **192** |
| *(Ruwe `spouses`-vermeldingen aan beide zijden)* | *(79)* | *(298)* | *(0)* | *(0)* | *(377)* |

### De drie eilanden in de stamboomviewer (`site/stamboom_viewer.html`)
| Eiland | Branches in `data/` | Aantal personen | Koppeling met Reinhard (0) |
|---|---|---:|---|
| **Vroeg- & 17e-eeuws Bochum** (`bochum`) | `bochum_early` (14), `bochum_17c` (2) | **16** | Hypothese `RB-001` (`Sibertus` vader/broer/onbewezen); allen op `estimated_generation` |
| **Dortmund & Kirchende** (`dortmund_kirchende`) | `dortmund_kirchende` | **369** | Ankerlijn vanaf `reinhard_springorum_1593` (`0`), incl. Pastor Johannes, Caspar Reinhard/Herdecke/Didrig, Johann Georg/Bernhard Friedrich, Johann Friedrich, Bernhard Jacob en Heinrich Johann |
| **Herbern, Henrichenburg & Amsterdam** (`henrichenburg_nl`) | `henrichenburg_nl` | **154** | Hypothese `RB-002` (`clm_two_johann_heinrichs_identity`); allen op `estimated_generation` t.o.v. Reinhard (0) |

### Privacy-afhandeling (`living: true`)
- `data/SCHEMA.md`, `scripts/validate_tree.py` en `scripts/build_viewer.py` ondersteunen nu het optionele booleaanse veld **`living: true`** (plus optionele lokale privémap `data/private/`, genegeerd in `.gitignore` samen met `site/stamboom_viewer_prive.html`).
- **Standaard publieke build** (`python3 scripts/build_viewer.py`): laat alle `living: true` personen (momenteel 3) en al hun events/verwijzingen volledig weg (**536** personen, 0 bytes privégegevens).
- **Geanonimiseerde build** (`--anonymize-living`): behoudt de boomstructuur als `"Privé (levend)"` zonder namen, data, plaatsen of bronnen.
- **Lokale privé-build** (`--include-living`): toont alle **539** personen inclusief `🔒 Privé-build`-aanduiding (huidige lokale `site/stamboom_viewer.html` is hiermee gebouwd voor direct eigen browsergebruik).

---

## 2. Voltooide mijlpalen & Git-voortgang (26 commits)

| Fase | Commits | Belangrijkste mijlpalen |
|---|---|---|
| **1. Fundament & hygiëne** | `eca870c` – `fe079d3` | Migratie naar schone projectstructuur (`data/`, `research/`, `resources/` buiten Git), YAML-schema (`data/SCHEMA.md`), `scripts/validate_tree.py`, geprioriteerde `research/research_backlog.yaml` (RB-001 t/m RB-015) en projectregels (`AGENTS.md`). |
| **2. Eerste viewer & kernonderzoek (RB-001 / RB-002)** | `6f4696e` – `9b44539` | Zelfstandige HTML-stamboomviewer (`scripts/build_viewer.py`); diepgaand brononderzoek **RB-001** (Sibertus–Reinhard; primaire weerlegging samenvoeging Hermann 1637 vs. Philipp Hermann) en **RB-002** (splitsing twee Johann Heinrichs; opname secundair knipsel Sibylla Vasolt † 11 dec. 1704; claim omgezet naar `hypothesis`). Toevoeging kinderen van Reinhard, Pastor Johannes en beide Johann Heinrichs + echtgenote **Katharina Vasolt** (`Catrinen, Sönlein`). |
| **3. Uitbreiding `henrichenburg_nl` & RB-016** | `eecc1cc` – `5d1c9be` | Toevoeging van de volledige historische tak vanaf koster Johann Heinrich (+86 nakomelingen, +59 partners, +296 events als `secondary_only`, met RB-016 als verificatie-backlog) en primair brononderzoek gezin **Barend Springorum (1742–1787)** (10 scans). |
| **4. Source-first primaire koppeling** | `14a4a46` | Volledige inventarisatie van alle **502 bestanden** in `resources/primary/` (`research/notes/primary_sources_audit.md`) en visuele paleografische verificatie + koppeling van **42 nieuwe kernscans** (Henrichenburg St. Lambertus + Amsterdam DTB/BS, directe lijn 1717–1971): primaire bronrecords 26 → **68**, `proven_primary` events 28 → **78**, `proven_primary` ouder-kindrelaties 22 → **64**. |
| **5. Viewer-UX voor grote takken** | `6d4ed33` – `0545438` | Vaste validatie-/viewer-workflow in `AGENTS.md`; nieuwe **🎯 Focus-weergave** (2 gen. omhoog/omlaag + breadcrumb/terug-knop), **📋 Lijst-tab**, **90° orthogonale gezinsbuslijnen**, eiland-sprongknoppen (`Bochum`, `Kirchende`, `Henrichenburg/NL`), **semantic zoom (< 45%)**, neutrale leigrijze eilandkleur voor `henrichenburg_nl`, doorgetrokken lavendelrand op partnerkaarten, klikbare kind-/ouder-hints (`▾ N kinderen`) en tweeregelige datumweergave zonder afkappen. |
| **6. GEDCOM-audit, privacy & RB-006** | `96b6e13` – `5fd1d4a` | Audit van beide GEDCOM's (`research/notes/gedcom_diff_audit.md`) en schone import van alle **355** historische Categorie-1 personen (+819 events, `secondary_only`) over Bochum/Kirchende/Herdecke/Unna; invoering `living: true` privacymodi; toevoeging directe relaties **Dick Springorum (1941)** (3 `living: true` personen + krantenbericht 1941); afhandeling **RB-006** (*Clara Reinermann* herleid tot MyHeritage Smart Match); aanmaak `research/STATUS.md`. |
| **7. RB-016 Batch 1 — Archiefkaarten & BS-akten** | *(huidige slag)* | Visuele verificatie en structurele koppeling van alle **29 archiefkaarten** (28 gekoppeld, 1 uitgesloten) en alle overige 19e/20e-eeuwse Amsterdamse & Baarnse BS-akten: **+64** bronrecords (63 `primary`, 1 `secondary`), `proven_primary` events 78 → **184**, `proven_primary` ouder-kindrelaties 64 → **134**, `proven_primary` unieke partnerrelaties 10 → **42**. |

---

## 3. Belangrijkste genealogische & paleografische bevindingen

### Vastgestelde identiteiten & paleografische correcties
1. **St. Nicolai Dortmund (Reinhards gezin, `proven_primary`):**
   - Doopscan Pastor Johannes (`15 juli 1625`): **`"und Catrinen, Sönlein"`** paleografisch bevestigd als *zoontje* (geen achternaam `"Sonlein"`), moeder geïdentificeerd als **Katharina Vasolt** (voornaam primair, meisjesnaam uit Höfken I/II).
   - Exacte doopdata gecorrigeerd t.o.v. Höfken/GEDCOM: **Christoph** `1628-02-20` (niet 22 jan.), **Göde** `1633-11-06` (niet 24 jun.), **Else** `1639-01-06`.
   - **Hermann (ged. 6 apr. 1637, begr. 2 sept. 1637)** is primair bewezen als jong gestorven zuigeling van Reinhard en **definitief gescheiden** van de Bochumse notaris **Philipp Hermann Springorum** (`clm_hermann_vs_philipp_hermann`: `proven_primary`).
2. **Henrichenburg St. Lambertus & Amsterdam DTB/BS (`proven_primary`):**
   - Latijnse maandcorrectie: **Henricus Josephus** `15 8br` = **`15 okt. 1751`** / ged. **`18 okt. 1751`** (niet augustus); begraven `29 juli 1800` als *custos* (48 jr.).
   - Exacte data gecorrigeerd: **Anna Maria Catharina** geb. `9 apr.`, ged. `13 apr. 1756` (niet 8/9 apr.); huwelijk **Gerrit (1816) × Gezina Pronk** op **`29 mei 1844`** (BS No. 130, corrigeert GEDCOM `4 nov. 1844`).
   - Bestandsnaamfouten hersteld: begrafenis **Doortje I** is **`6 mrt. 1784`** (niet `1789`); geboorte **Arnoldus** is **`28 dec. 1887`** (niet `28-2-1887`); geboorte **Petrus Gijsbertus** is **`19 feb. 1915`** (`20-2-1915` is aangiftedatum).
   - **Strikte scheiding `death` vs. `burial` en `birth` vs. `baptism`:** o.a. *Anna Maria Strotmans* (`1793-06-22`), *Henrig Springorum* (`1800-07-29`), *Cornelis* (`1787-07-14`), *Christina* (`1788-03-31`) en *Pietronella Weijers* (`1801-11-18`) zijn omgezet naar `burial`; **Abram Kappelhoff** (`1808-10-30`, Westerkerk) is op basis van BS Huwelijk 1834 omgezet van `birth` naar **`baptism`**.
   - **RB-016 Batch 1 BS- & archiefkaartcorrecties:** **Gezina (Geesje) Pronk** geb. **`1820-01-10`** (fol. 29: *tienden dezer*, corrigeert `1820-01-08`); **Gerhardus Hendricus** begr. **`1811-07-28`** (zondag fol. 242, corrigeert `1811-07-27`); huwelijk **Johannes Cornelis Petrus × Johanna Annetta Roos** op **`1922-06-22`** (BS No. 444, corrigeert GEDCOM `EST 1926-08-07`); overlijden **Johannes Springorum** **`1913-12-07`** (Baarn No. 103; bestandsnaam bevatte geboortedatum `07-01-1850`); huwelijk **Arnolda × G.J.G. Arts** exact **`1960-09-08`**; krantenbericht Baarn `13 jan. 1894` (onder `geboorten/`) correct vastgelegd als secundair overlijdensbericht. Open aandachtspunt: huwelijk *J.H.J.M. Springorum × E.A.P. Fritz* (`20 nov. 1940` op eigen 2e ex. kaart vs. `20 mrt. 1940` op vaders kaart).
3. **Ontmaskerde spookpersonen & naamgenoten (buiten `data/persons/` gehouden):**
   - ***"Benedictus Springorum" (1742):*** spookpersoon door mislezing van de Latijnse zegenwens *"J. Springorum; Benedicat Deus"*.
   - ***Huwelijk Hasemkamp (1738):*** betreft *Jan Dierich Singer*, geen Springorum.
   - ***Johann Heinrich (overl. 20 feb. 1742):*** 1-jarig zoontje van Herdecke-raadslid Johann Bernhard sr. (nu correct opgenomen in tak Caspar Reinhard), niet de koster in Henrichenburg.
   - ***Oorkonde 17 nov. 1671 (Kloster Marienborn):*** betreft naamgenoot *Primissarius Joannes Springorum te Bochum*, niet Pastor Johannes te Kirchende.
   - ***Springmüller / Sprinkhoven / Springerom (Steenbergen):*** andere families, bewust uitgesloten.
   - ***GEDCOM-anomalieën (2026-import):*** `wilhelmine_caroline_springorum_1846` (`CHR 1 JUN 1862` op 16-jarige leeftijd = vermoedelijke *Konfirmation*, vastgelegd als `other`); `johannes_peter_caspar_springorum_1784` (sterfdatum `1820-03-23` strijdig met kinderen `1822` & `1827`, gemarkeerd als `conflict`).

### Actieve claims: conflicten & hypothesen (`data/claims/`)
| Claim ID | Status | Backlog | Kern van de kwestie |
|---|---|---|---|
| `clm_sibertus_reinhard_relation` | **`hypothesis`** | `RB-001` | Sibertus (Bochum, †1636) vs. Reinhard (Dortmund, begr. 1666): vader-zoon (website; circa 25–30 jaar verschil, maar onbewezen), broer/halfbroer (NAP 1965 zonder directe filiatie-akte) of onbewezen (Höfken I/II). Extern archief blijven nodig (Mallinkrodt Urkundenbuch / Archiv Brünninghausen / Stadtrechnung 1620). |
| `clm_margarete_maiden_name` | **`conflict`** | `RB-004` | Achternaam van Margarete (vrouw Johann I): `'Margrete, Eluden'` (Eheleute) / `'Margaretha Bluden'` vs. `'Margarete von der Hembecke'`. |
| `clm_two_johann_heinrichs_identity` | **`hypothesis`** | `RB-002` | Lutherse zoon van Pastor Johannes (∞ Sibylla Vasolt, † `11 dec. 1704`) vs. katholieke koster in Henrichenburg (∞ Helena Herdinck, zoon Joseph ca. `1711`). Overlijden 1704 biedt chronologische ruimte, maar religiewissel/peters/Herbern-kandidaat (1680) vragen externe kerkregisters. |
| `clm_johannes_spouse_clara_reinermann` | **`hypothesis`** | `RB-006` | Lokaal opgehelderd (`research/notes/RB-006_echtgenote_pastor_johannes.md`): *"Clara Reinermann"* stamt uitsluitend uit MyHeritage Smart Match *Kukuk-Stamer* (`@S500049@`). Höfken I (pp. 35 & 37) en Bauks (nr. 5988) bevestigen dat haar naam niet is overgeleverd († na 8 dec. 1706). |
| `clm_nese_schriver_descent` | **`hypothesis`** | `RB-003` | Koppeling vroege Bochumse lijn (1476) naar Johann I (1534) via Nese Springorum × Johann Schriver II → Johann Schriver genannt Springorum × Anna von Eickel (`evt_mention_schriver_springorum_1518` staat op `conflict` wegens datering 1513 vs. 1518). |
| `clm_sibertus_parent_johann_ii` | `secondary_only` | `RB-001` | Sibertus als zoon van Johann II (Brinkmann 1936 op basis van Stadtrechnung 1620; NAP 1965). |
| `clm_hermann_vs_philipp_hermann` | `proven_primary` | `RB-001` | **Opgelost:** Hermann (1637–1637) en notaris Philipp Hermann zijn primair bewezen twee verschillende personen. |

---

## 4. Primaire bronnen & audit-status (`resources/primary/`)

Volledige inventarisatie staat in `research/notes/primary_sources_audit.md` (**502** read-only bestanden):

| Auditstatus | Aantal bestanden | Aandeel | Toelichting |
|---|---:|---:|---|
| **`geheel gekoppeld`** | **131** | 26,1% | 131 `source_type: primary` records + 2 krantenknipsels (`1941`, `1894`), volledig gekoppeld aan personen en events (w.o. 28 archiefkaarten + alle 19e/20e-eeuwse Amsterdamse/Baarnse BS-akten) |
| **`deels gekoppeld`** | **14** | 2,8% | Volledige register-PDF's (`KB001a`, `KB001b_2`), afschrift 1731 en vervolgpagina's/zwart-wit duplicaatscans (o.a. testament Barend b–d, Baarn 1893 p. 2, Pronk 1820, Gerrit 1816, Arnoldus 1945) |
| **`nog niet gekoppeld`** | **295** | 58,8% | Nog te verwerken lokale bronnen (zie vervolgbatches in sectie 5) |
| **`uitgesloten/geen Springorum`** | **62** | 12,4% | Spookpersonen (*Benedictus*, *Hasemkamp*), andere familienamen (*Springmüller*, *Sprinkhoven*, *Springerom*) en aangetrouwde zijlijnen (incl. *P.H.M. Morssink 1902*) |
| **Totaal** | **502** | **100%** | — |

---

## 5. Openstaande onderzoekspunten & vervolgacties (geprioriteerd)

### A. Onderzoeksbacklog (`research/research_backlog.yaml` — 16 items)
| ID | Prio | Status | Onderwerp & eerstvolgende stap |
|---|---|---|---|
| **RB-001** | P1 | `in_progress` | Sibertus–Reinhard (hypothese: vader/broer/onbewezen): extern archief opvragen (*Mallinkrodt Urkundenbuch Bd. 2*, *Archiv Brünninghausen*, *Stadtrechnung 1620*). |
| **RB-002** | P1 | `in_progress` | Twee Johann Heinrichs (Kirchende vs. Henrichenburg): externe kerkregisters Henrichenburg (huwelijk ca. 1705–1711), Wickede, Herbern en Kirchende opzoeken. |
| **RB-003** | P1 | `open` | Nese Springorum & vroege Schriver-lijn (1476–1534; Kaland & Werdener Lehnsregister 1513 vs. 1518). |
| **RB-004** | P1 | `open` | Margarete (vrouw Johann I): naamconflict `'Eluden'` / `'Bluden'` vs. `'von der Hembecke'` bronkritisch uitzoeken in Darpe/Höfken/NAP. |
| **RB-016** | P2 | `in_progress` | Verdere primaire koppeling `henrichenburg_nl` (en lokale primaire vervolgbatches hieronder). |
| **RB-006** | P2 | `waiting_external_archives` | Echtgenote Pastor Johannes: lokaal afgerond (`RB-006_echtgenote_pastor_johannes.md`); wachten op Archion-kerkboeken Wetter/Dortmund (1654–1660). |
| **RB-005** | P2 | `open` | Zuid-Afrika-tak: Carl/Karl (1854/1857–1911) ouders, interne GEDCOM-duplicatie (`@I0477@` vs `@I0245@`) en Unna/Schwelm-keten controleren. |
| **RB-007** | P2 | `open` | Primissarius Johann (1635–1668) vs. Mersche-akten & Kloster Marienborn (17 nov. 1671, LAV NRW). |
| **RB-008** | P2 | `open` | Resterende scheiding geboorte/doop & overlijden/begrafenis bij secundaire records + vertaalfout Willem (1744) op website. |
| **RB-009 – RB-012** | P3 | `open` | Henrichenburg/Barmen (`Herborn` → `Herbern`), vroege Bochumse oorkonden (Darpe 1441/Telse 1423), Symann-oorkonden, interne Höfken-drukfouten. |
| **RB-013 – RB-015** | P4 | `open` | Redactionele website-omissies, aanvullen losse 15e–17e-eeuwse naamdragers (o.a. GEDCOM Cat. 3 `@I0938@`–`@I0941@`), Hollandse adresboekinitialen. |

### B. Hoogste rendement uit nog ongelezen lokale bestanden (`resources/primary/`)
1. **Henrichenburg-zijtak *Joannes Henricus Josephus (1753)* & peters/getuigen** (`dopen_en_getuigen/` 1780–1812, `huwelijken_en_ondertrouw/` 1779–1791, `overlijden_en_begraven/` 1755–1814, plus het onduidelijke doopregister `5-2-1739` en `Doop - Springorum, Henricus (16-2-1800).jpeg`).
2. **Maritieme & VOC-dossiers** (`barend_springorum/` 27 overige stukken, `didrig_springorum/` 11 stukken voor *Joan Diederich "Didrig" 1732–1810* in Amsterdam, `voc/` 6 bestanden).
3. **Duitse archief- en grafsteendossiers** (`lav_nrw/` 61 scans, `grafstenen_herdecke/` 25, `grafstenen_kirchende_herdecke/` 5 overig, `kerkboeken_henrichenburg/` KB001b_1 & KB001b_3, `archiefregister_1766/` 7 PDF's, plus de lokale doopscan `Anna Elisabeth 13-6-1741` voor tak *Heinrich Johann 1698*).
4. **Krantenknipsels, bevolkingsregisters, overige akten en tienjarentafels** (`kranten/` 47 overig, `bevolkingsregister_en_registraties/` 25 overig, `overige_akten/` 8, `verjaardagskalender/` 12, plus 9 Amsterdamse tienjarentafels in `geboorten/` & `overlijden_en_begraven/`).

### C. Openstaande UI-, privacy- & workflow-aandachtspunten
- **Publieke vs. lokale viewer-build (`scripts/build_viewer.py`):** De huidige `site/stamboom_viewer.html` is lokaal gebouwd met `--include-living` (bevat 3 `living: true` personen). Zodra de repository of `site/` ooit publiek gedeeld wordt, moet (1) `site/stamboom_viewer.html` standaard zonder `--include-living` worden gegenereerd en (2) overwogen worden om `living: true` YAML-bestanden te verplaatsen naar het door `.gitignore` uitgesloten `data/private/`.
- **Viewer-opties voor 539 personen (`scripts/build_viewer.py`):** Verdere verfijning mogelijk met o.a. filter op eiland/tak in de Lijst-tab, visueel onderscheid voor `living: true` kaarten in de privé-build, of een exportknop voor bronlijsten per persoon.
- **`AGENTS.md`:** Kan worden aangevuld met een korte richtlijn over `living: true` en het verschil tussen `build_viewer.py` (publiek) en `build_viewer.py --include-living` (lokaal privé), plus een verwijzing naar dit overzicht (`research/STATUS.md`).

---

## 6. Validatie-uitkomst (`python3 scripts/validate_tree.py --strict`)

```text
=== SPRINGORUM DATAVALIDATIE ===
Projectroot: /home/rudolf/Syncbox/Springorum
Geladen:     539 personen, 1175 gebeurtenissen, 148 bronnen, 7 claims
Resultaat:   0 fouten | 0 waarschuwingen | 3 open bronconflicten

--- CONFLICT (3) ---
  [status_conflict] event:evt_death_johannes_peter_caspar_springorum_1_1820
  [status_conflict] event:evt_mention_schriver_springorum_1518
  [status_conflict] claim:clm_margarete_maiden_name
```
