# Onderzoeksrichtlijnen — Springorum One-Name Study

## 1. Projectdoel & scope

- Dit is een **One-Name Study**: breng alle Springorum-takken in kaart, zodat levende naamgenoten hun eigen tak kunnen vinden.
- **Eerste prioriteit:** verwerk alle informatie uit reeds verzamelde bronnen volledig en verhard bestaand bewijs. Begin nog geen nieuwe grootschalige archiefuitbreiding.

## 2. Bewijsstatussen (`evidence_status`)

Toegestane waarden: `primair`, `secundair`, `berekend`, `hypothese`, `conflict`, `ontkracht`.

| Status | Verplichte onderbouwing |
|---|---|
| `primair` | Minstens één bronverwijzing met een geldige `source_id`. |
| `secundair` | Minstens één bronverwijzing met een geldige `source_id`. |
| `berekend` | Een expliciete `derivation_rule`; bij voorkeur `min_year` en `max_year`. Voor datumschattingen gelden de verplichte grenzen uit sectie 3. |
| `hypothese` | Een korte toelichting in `notes`. |
| `conflict` | Een korte toelichting in `notes`. |
| `ontkracht` | Leg de weerlegging vast bij de betreffende aanname of bronnotitie. |

- Maak **geen apart datamodel voor concurrerende hypotheses**. Leg de meest waarschijnlijke optie vast als `hypothese`; gebruik `conflict` bij tegenstrijdige bronnen.
- Naamvarianten zijn niet leidend voor identificatie. Leg namen vast **zoals in de bron vermeld** en bewaar afwijkende vormen uitsluitend als varianten.

## 3. Schattingsregels voor geboortedata

Gebruik voor deze schattingen altijd `evidence_status: berekend`.

| Aanleiding | Regel | Marge |
|---|---|---:|
| Geboorte uit 1e huwelijk, man | `huwelijksjaar - 26` | ± 4 jaar |
| Geboorte uit 1e huwelijk, vrouw | `huwelijksjaar - 23` | ± 4 jaar |
| Geboorte uit 1e kind, huwelijk onbekend, man | `geboortejaar 1e kind - 27` | ± 4 jaar |
| Geboorte uit 1e kind, huwelijk onbekend, vrouw | `geboortejaar 1e kind - 24` | ± 4 jaar |
| Geboorte uit willekeurig kind | `geboortejaar kind - 30` | ± 10 jaar |
| Geboorte uit leeftijdsvermelding | `bronjaar - opgegeven leeftijd` | ± 1 jaar |

- Schat een overlijdensdatum **niet exact**: gebruik uitsluitend `voor`-/`na`-grenzen.
- Sla bij elke schatting zowel de weergave als harde grenzen op:
  - `display`: leesbare centrale schatting en marge;
  - `min_year`: centrale schatting minus marge;
  - `max_year`: centrale schatting plus marge.
- Leg de gebruikte regel vast in `derivation_rule`.

```yaml
evidence_status: berekend
display: "ca. 1590 (± 4 jaar)"
derivation_rule: "huwelijksjaar 1616 - 26"
min_year: 1586
max_year: 1594
```

## 4. Negatief bewijs

- Log uitsluitend **substantieel, goed afgebakend onderzoek zonder resultaat**.
- Leg per zoekactie alleen vast: `archief`, `periode`, `datum`, `resultaat` en `opmerkingen`.
- Gebruik een lichtgewicht YAML-overzicht, bijvoorbeeld `data/negative_evidence.yaml`; voeg geen administratieve ballast toe voor snelle zoekacties.

```yaml
- archief: "Naam archief of collectie"
  periode: "Onderzochte jaren"
  datum: "YYYY-MM-DD"
  resultaat: "Geen relevante vermelding gevonden"
  opmerkingen: "Reikwijdte en bijzonderheden van de zoekactie"
```

## 5. Actuele focusdossiers

- **Dossier A — Reinhard en het oude Bochum-blok:** onderzoek de broers en de vader van Reinhard Springorum en diens connectie met het oudere Bochum-blok.
- **Dossier B — Heinrich Springorum:** los het identiteitsvraagstuk op: gaat het om twee verschillende personen of om één en dezelfde persoon?
