# Datamodel — Project Springorum (Fase 1)

Dit document beschrijft de YAML-structuur in `data/` voor een bronkritische, datagedreven genealogie.

## Mappenstructuur

```text
data/
├── SCHEMA.md          # Deze specificatie
├── persons/           # Eén YAML-bestand per unieke historische persoon (<person_id>.yaml)
├── events/            # Eén YAML-bestand per gedateerde gebeurtenis (<event_id>.yaml)
├── sources/           # Eén YAML-bestand per primaire/secundaire bron (<source_id>.yaml)
├── claims/            # Eén YAML-bestand per expliciete hypothese, afstamming of bronconflict (<claim_id>.yaml)
├── gedcom/            # Gemigreerde historische GEDCOM-bestanden (referentie)
├── spreadsheets/      # Gemigreerde CSV/ODS/XLSX-werkbladen (referentie)
└── yaml_prototypes/   # Vroege prototypes (gerard.md, jan.md)
```

## Kernregels (afgedwongen door `scripts/validate_tree.py`)

### 1. Strikte scheiding van levensgebeurtenissen
Geboorte (`birth`), doop (`baptism`), overlijden (`death`) en begrafenis (`burial`) worden **nooit** gelijkgesteld of door elkaar gebruikt:
- In `persons/<id>.yaml` verwijst `vital_events` uitsluitend naar losse `event_id`'s onder de vier vaste sleutels `birth`, `baptism`, `death` en `burial`.
- Elk gekoppeld bestand in `events/<event_id>.yaml` moet exact hetzelfde `event_type` hebben (`vital_events.birth` mag uitsluitend naar `event_type: birth` verwijzen, `vital_events.baptism` uitsluitend naar `baptism`, enz.).
- Een doopdatum wordt dus **nooit** als `birth` ingevoerd en een begrafenisdatum **nooit** als `death`.

### 2. Geschatte geboortedatum (`estimated_birth`, werkhypothese)
Een persoonsrecord mag een optioneel object `estimated_birth` bevatten voor een expliciet als werkhypothese gemarkeerde geboorteschatting. Dit is **geen levensgebeurtenis**: maak geen event in `data/events/` en neem het object niet op in `vital_events`.

```yaml
estimated_birth:
  earliest: 1576       # verplicht: geheel jaartal (int)
  latest: 1601         # verplicht: geheel jaartal (int)
  midpoint: 1589       # verplicht: geheel jaartal; earliest <= midpoint <= latest
  basis: "Korte toelichting met verwijzing naar de onderbouwing."
```

- `earliest`, `latest` en `midpoint` zijn verplichte integers; `basis` is een verplichte, niet-lege toelichting.
- De validator controleert de datatypes en `earliest <= midpoint <= latest`.
- De schatting vervangt nooit een echte `birth`- of `baptism`-gebeurtenis en wordt niet als bewezen geboortedatum gebruikt in chronologische validaties.
- Als geen `birth`- of `baptism`-event bestaat, toont de viewer de band als `* schatting earliest–latest` in cursief en rood (`font-style: italic; color: #b91c1c;`). Het detailpaneel toont ook de `midpoint` en de `basis`. Bij een bestaand `birth`- of `baptism`-event krijgt dat event voorrang en wordt de schatting niet als datumregel getoond.

### 3. Expliciete zekerheidsstatus per claim, gebeurtenis en relatie
Elke claim, gebeurtenis en ouder-/partnerrelatie heeft een verplichte `status` uit exact vier waarden:

| Status | Betekenis | Vereiste onderbouwing |
|---|---|---|
| `proven_primary` | Rechtstreeks bewezen door minstens één primaire bron (originele akte, kerkboek, oorkonde) | Minstens één bron met `source_type: primary` verplicht |
| `secondary_only` | Ondersteund door secundaire literatuur of manuscripten (bijv. Höfken I/II, NAP 1965, Darpe, Symann, Bauks), nog niet primair geverifieerd | Minstens één bron verplicht |
| `hypothesis` | Werkhypothese of onbewezen schatting (bijv. op basis van DNA, naamsovereenkomst of indirecte aanwijzingen) | Toelichting/bronvermelding gewenst; mag nooit als bewezen worden gepresenteerd |
| `conflict` | Bronnen spreken elkaar rechtstreeks tegen (bijv. Sibertus vader vs. broer van Reinhard) | Verwijzing naar een claim in `data/claims/` met minstens 2 concurrerende posities (`positions`) |

### 4. Generatie-ankering t.o.v. Reinhard Springorum (`0`)
- **Reinhard Springorum** (`reinhard_springorum_1593`) is het vaste referentiepunt met `generation: 0`.
- Personen met een ononderbroken bewezen/gedocumenteerde ouder-kindketen naar Reinhard krijgen een exact geheel getal `generation` (bijv. Johannes `1`, Johann Heinrich [Kirchende] `2`).
- **Losse naamdragers zonder bewezen ouders** (of zonder bewezen keten naar Reinhard, zoals Telse, Dietrich, Johann I, Sibertus, de Henrichenburgse koster Johann Heinrich) krijgen géén ongefundeerde vaste `generation`, maar een expliciet blok `estimated_generation`:

```yaml
estimated_generation:
  value: -1                         # geschatte generatie t.o.v. Reinhard (0)
  margin: 1                         # ± marge (hier dus -2 t/m 0)
  reference: reinhard_springorum_1593
  basis: "Korte chronologische onderbouwing van de schatting."
```

### 5. Privacy & levende personen (`living: true`)
Levende personen kunnen veilig in het datamodel worden vastgelegd met het optionele booleaanse veld `living: true` in het persoonsrecord (standaard `false` wanneer weggelaten):

- **Validatie (`scripts/validate_tree.py`):**
  - `living` moet een boolean (`true`/`false`) zijn.
  - Een persoon met `living: true` mag geen ingevulde `vital_events.death` of `vital_events.burial` hebben.
- **Publieke vs. lokale privé-viewer (`scripts/build_viewer.py`):**
  - **Standaard (publiek-veilig):** `python3 scripts/build_viewer.py` laat alle personen met `living: true` én hun gekoppelde gebeurtenissen/verwijzingen volledig weg uit `site/stamboom_viewer.html`.
  - **Geanonimiseerde structuur:** `python3 scripts/build_viewer.py --anonymize-living` toont levende personen als `"Privé (levend)"` zonder naam, geboortedatum, plaats, notities of bronnen.
  - **Lokale privé-build:** `python3 scripts/build_viewer.py --include-living --output site/stamboom_viewer_prive.html` toont levende personen volledig voor eigen lokaal gebruik (en leest desgewenst ook extra privé-YAML's uit `data/private/persons/` en `data/private/events/`).
- **Git-hygiëne:** `data/private/` en `site/stamboom_viewer_prive.html` staan in `.gitignore`, zodat persoonsgegevens van levende familieleden niet per ongeluk in Git terechtkomen wanneer je die buiten Git wilt houden.

## Datumformaat (`events/*.yaml`)

```yaml
date:
  value: "1625-07-15"   # ISO: YYYY, YYYY-MM of YYYY-MM-DD (of null bij onbekend)
  precision: exact      # exact | month | year | circa | before | after | between | unknown
  date_end: null        # optioneel eindpunt bij precision: between
  raw_text: "Den 15. Julii 1625..."
```

## Validatie uitvoeren

```bash
python3 scripts/validate_tree.py
python3 scripts/validate_tree.py --strict
python3 scripts/validate_tree.py --fail-on-conflicts
```
