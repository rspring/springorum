# AGENTS.md — Project Springorum

## Projectdoel

Datagedreven, bronkritisch genealogisch project voor de familienaam **Springorum**.
- `data/` is de **Single Source of Truth** in gestructureerde YAML (`persons/`, `events/`, `sources/`, `claims/`).
- `resources/` bevat zware primaire scans, secundaire publicaties en transcripties **buiten Git** (zie `.gitignore`).
- `research/` bevat onderzoeksrapporten, notities en de geprioriteerde onderzoeksbacklog (`research/research_backlog.yaml`).

---

## Harde regels

1. **Bronnen zijn read-only:** `resources/` en `/home/rudolf/Syncbox/Springorum_old/` zijn strikt read-only. Wijzig, hernoem of verwijder daar nooit bestaande bestanden. Alleen nieuwe transcripties mogen als `.md` worden toegevoegd onder `resources/transcripts/`.
2. **Strikte scheiding van levensgebeurtenissen:** Scheid `birth`, `baptism`, `death` en `burial` altijd strikt in zowel `persons/*.yaml` (`vital_events`) als `events/*.yaml` (`event_type`). Gebruik nooit een doopdatum als `birth` of een begrafenisdatum als `death`.
3. **Verplicht bewijsniveau per claim/relatie/gebeurtenis:** Gebruik uitsluitend één van deze vijf statuswaarden:
   - `proven_primary` — bewezen door minstens één primaire bron (`source_type: primary`);
   - `secondary_only` — ondersteund door minstens één onafhankelijke, niet-legacy bron (nog niet primair geverifieerd);
   - `unverified` — ruwe schets/losse aanwijzing, nog te verifiëren; vereist bij uitsluitende legacy-onderbouwing;
   - `hypothesis` — onbewezen werkhypothese of afleiding;
   - `conflict` — tegenstrijdige bronnen; bewaar in `data/claims/` altijd **alle** concurrerende posities (`positions`) met hun bewijsvoering.
   Eigen GEDCOM-exporten krijgen `source_type: legacy_import` en zijn **géén bewijs**. Bewaar `INDI`/`FAM`-ID's en oude data/plaatsen alleen als herkomst- en zoekhint; ze tellen nergens mee voor bewijskracht.
4. **Geen onbewezen samenvoegingen van naamgenoten:** Voeg nooit twee naamgenoten samen zonder sluitend primair bewijs (bijv. **Johann Heinrich** in Kirchende vs. de katholieke koster in Henrichenburg; **Hermann (1637)** vs. Bochumse notaris **Philipp Hermann**; Sibertus I/II/Iserlohn).
5. **Exacte bronverwijzingen:** Citeer altijd `source_id`, bestand/archiefnummer, PDF-pagina én gedrukte pagina (waar van toepassing). Maak strikt onderscheid tussen **Höfken I (1932)**, **Höfken II (1700–1800)**, **NAP 1965** (later getypt manuscript met handcorrecties) en **primaire aktes**. Gebruikersstambomen op Geneanet/MyHeritage/FamilySearch zijn géén bewijs.
6. **Generatie-anker (`reinhard_springorum_1593` = `0`):** Reinhard Springorum (begr. 1666; "1593–1666") is het vaste referentiepunt (`generation: 0`). Gebruik een vaste `generation` uitsluitend bij een gedocumenteerde ouderlijn naar Reinhard; `unverified`- en andere legacy-only links tellen niet als zo'n lijn. Losse naamdragers zonder bewezen ouderlijn krijgen verplicht `estimated_generation` met `value`, `margin`, `reference: reinhard_springorum_1593` en `basis`.
7. **Eenmalig transcriberen, daarna hergebruiken:** Voer OCR of visuele transcriptie van een scan/PDF slechts één keer grondig uit. Sla de transcriptie direct op bij de bron:
   - Korte akten/scans: in het `transcription:`-veld (of `notes:` als het schema dat vereist) in `data/sources/<id>.yaml`.
   - Grote PDF's/boeken (zoals Höfken I/II, NAP 1965, Stammtafel 1901): in `research/transcriptions/<source_id>.md` met paginanummers.
   **Standaard werkwijze:** Lees bij elk vervolgonderzoek eerst de opgeslagen transcriptie/notities. Open de originele scan of PDF-pagina in `resources/` niet opnieuw voor OCR, behalve bij gerichte verificatie van een concreet twijfelgeval (zoals een onleesbaar cijfer, naamvariant of tegenspraak).

---

## Verplichte workflow

1. **Oriëntatie:** Lees bij aanvang van werk aan het datamodel altijd `data/SCHEMA.md` en (indien relevant) `research/research_backlog.yaml`.
2. **Validatie & viewer bijwerken (na iedere nieuwe of bijgewerkte familie):** Draai na elke wijziging in `data/` — en in het bijzonder direct **na het toevoegen of bijwerken van iedere nieuwe familie** — verplicht de volgende drie stappen:
   1. `python3 scripts/validate_tree.py --strict` — los alle `ERROR`- en `WARNING`-meldingen op vóórdat je werk als klaar meldt (open `CONFLICT`-meldingen blijven bewust zichtbaar totdat primaire bronnen het conflict beslechten).
   2. `python3 scripts/build_viewer.py` — genereer `site/stamboom_viewer.html` opnieuw vanuit `data/`.
   3. `node --check` op het gegenereerde script uit `site/stamboom_viewer.html` — controleer de JavaScript-syntaxis van het gegenereerde `<script>`-blok.
   Geef na elke familie direct een korte melding dat `site/stamboom_viewer.html` klaar is om te refreshen in de browser.
3. **Git-hygiëne:** Commit uitsluitend lichte tekst-, YAML-, Markdown- en codebestanden. Voeg nooit PDF's, grote afbeeldingen, archiefscans, audio of andere binaire media toe aan Git.
