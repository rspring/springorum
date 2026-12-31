# GEDCOM-inventarisatie & vergelijking met `data/persons/`

- **Datum audit:** 2026-04-06
- **Status:** Inventarisatie & bronkritische schifting (nog géén nieuwe records aangemaakt; bestaande `data/` ongewijzigd en gevalideerd)
- **Huidige omvang `data/persons/`:** **181 personen**

## 1. Aanwezige GEDCOM-bestanden

Er zijn uitsluitend twee `.ged`-bestanden gevonden in `data/gedcom/` (geen `.ged`-bestanden in `resources/` of `research/`):

| Bestand | Grootte | Individuen (`INDI`) | Waarvan *Spring\** | Gezinnen (`FAM`) | Verhouding tussen beide bestanden |
|---|---:|---:|---:|---:|---|
| `data/gedcom/springorum_latest_2026-03-25.ged` | 424 KB | **1000** | 394 | **412** | **Meest complete en recente export** (bevat +76 `INDI` en +30 `FAM` t.o.v. 2025) |
| `data/gedcom/springorum_original_with_sources.ged` | 1,78 MB | **924** | 353 | **382** | Oudere export (juli 2025) met uitgebreidere inline `SOUR`/`NOTE`-velden; op 1 persoon na (`@I500373@`) volledig vervat in `latest` |

**Verschil tussen `original_with_sources.ged` en `latest_2026-03-25.ged`:**
- 5 afwijkende namen in `original_with_sources` zijn louter spellingsvarianten van personen die al in `latest` staan (o.a. `@I500612@ Johann Georg Jobst 1710–1713` = `@I0461@ Jean Jürgen Jost`, `@I500613@ Margarete Sibylla 1713` = `@I0462@`, `@I500639@ August Friedrich Wilhelm 1890–1942` = `@I0488@ August Frederik Wilhelm`).
- **Slechts 1 historische Springorum** komt uitsluitend in `original_with_sources.ged` voor: **`@I500373@ Johan Diedrich Matthias Springorum (1696 – 22 okt. 1713)`** als kind van *Caspar Reinhard & Anna Margaretha Mayland* (mogelijk dubbel/verwarring met *Johann Bernhard 1696* of *Johan Dietrich 1690* — opgenomen onder Categorie 3).

## 2. Totaaloverzicht vergelijking `springorum_latest_2026-03-25.ged` vs. `data/persons/`

| Categorie | Aantal `INDI` | Toelichting |
|---|---:|---|
| **Reeds aanwezig in `data/persons/`** | **178** | Komen overeen met 178 YAML-personen + 3 bewust gesplitste YAML-personen (`johann_heinrich_springorum_kirchende`, `hermann_springorum_1637`, `philipp_hermann_springorum_bochum`) = **181 personen** |
| **Categorie 1 — Nieuwe historische Springorums & directe partners** | **355** | Overleden / geboren vóór ~1925, direct te koppelen aan bestaande takken (kandidaten voor `secondary_only`) |
| **Categorie 2 — Aangetrouwde families / schoonouders & zijlijnen** | **387** | Voorouders/ouders/zijlijnen van aangetrouwde echtgenoten (geen Springorum-lijn) |
| **Categorie 3 — Twijfelgevallen, duplicaten & spookpersonen** | **25** | Conflicten met primaire bronnen, interne duplicaten, lege placeholders, *Springmüller*, onbewezen losse naamdragers (+ `@I500373@` uit `original_with_sources`) |
| **Categorie 4 — Uitgesloten wegens privacy** | **55** | Levende personen, geboren ≥ 1925 zonder overlijdensdatum, en moderne naoorlogse generaties |
| **Totaal (`springorum_latest_2026-03-25.ged`)** | **1000** | 100% sluitend geclassificeerd |

## 3. Categorie 1 — Nieuwe historische Springorums & directe partners per tak

| Tak | Totaal | Nakomelingen | Directe partners | Aanbeveling / prioriteit |
|---|---:|---:|---:|---|
| Vroeg-Bochum (vóór Reinhard) | **6** | 2 | 4 | Laag/middel — eerst checken tegen Höfken I & NAP (o.a. *Anna von Eickel*, *Johann Schriver*) |
| Dortmund/Kirchende — Reinhard (1593) & kinderen | **1** | 0 | 1 | Hoog (1 partner: *Georg Brockhaus*, echtgenoot van Göde 1633) |
| Tak Clara Christine Elisabeth (1662) | **1** | 0 | 1 | Hoog (1 partner: *Jost Hansemann*) |
| Tak Anna Sophie Adelheid (1669) | **1** | 0 | 1 | Hoog (1 partner: *Hermann Möllenhoff*) |
| Tak Bernhard Jacob (Langendreer) | **5** | 4 | 1 | Hoog (5 pers.: *Margarete Bolte* + 4 *Springorum-Bolte*-kinderen) |
| Tak Johann Friedrich (1672) | **12** | 7 | 5 | Hoog (12 pers.: compacte, overzichtelijke tak 1705–1778) |
| Tak Heinrich Johann (1698) | **5** | 4 | 1 | Hoog (5 pers.: *Anna Bühren* + 4 kinderen incl. *Helene Gertrud 1731* [doopafschrift lokaal!] en *Anna Elisabeth 1741* [doopscan lokaal!]) |
| Tak Caspar Reinhard (1660) — Herdecke / Didrig / Dortmund | **174** | 104 | 70 | Middel/groot (170 pers.: o.a. *Johann Bernhard sr./jr.*, *Didrig 1732–1810* in Amsterdam [lokale scans!], *J.H. Wilhelm 1741–1742*, en Herdecke/Dortmund-tak) |
| Tak Johann Georg (1664) — Bernhard Friedrich | **150** | 113 | 37 | Middel/groot (149 pers.: *Bernhard Friedrich ca. 1693* → *Thomas Melchior*, *Bernhard Gottfried*, *Bernhard Diedrich* en nakomelingen) |

### Vroeg-Bochum (vóór Reinhard) (6 personen)

| GEDCOM ID | Naam | Data (geb./doop / overl.) | Rol | Gekoppelde ouder(s) / partner(s) |
|---|---|---|---|---|
| `@I0935@` | Karden | * ABT 1395 / † (onbekend) | Directe partner | ∞ Dietrich Springorum |
| `@I0995@` | Johann Schriver | * ABT 1418 / † ABT 1490 | Directe partner | ∞ Nese Springorum |
| `@I0943@` | Baten Springorum | * ABT 1439 / † (onbekend) | Springorum / directe nakomeling | Ouders: Dietrich Springorum & Karden |
| `@I0944@` | Anna von Eickel | * ABT 1470 / † ABT 1515 | Directe partner | Ouders: Everhard von Eickel & Anna Von Hauss; ∞ Detmar Von der Berswordt, Johann Schriver genannt Springorum |
| `@I0945@` | Maria Beckmann | * ABT 1535 / † (onbekend) | Directe partner | ∞ Johann Springorum |
| `@I0994@` | Agnes Springorum | * 1542 / † 1568 | Springorum / directe nakomeling | Ouders: Johann Springorum & Margarete von der Hembecke |

### Dortmund/Kirchende — Reinhard (1593) & kinderen (1 personen)

| GEDCOM ID | Naam | Data (geb./doop / overl.) | Rol | Gekoppelde ouder(s) / partner(s) |
|---|---|---|---|---|
| `@I0413@` | Georg Brockhaus | † 1673 | Directe partner | ∞ Göde Springorum |

### Tak Clara Christine Elisabeth (1662) (1 personen)

| GEDCOM ID | Naam | Data (geb./doop / overl.) | Rol | Gekoppelde ouder(s) / partner(s) |
|---|---|---|---|---|
| `@I0460@` | Jost Hansemann | † (onbekend) | Directe partner | ∞ Clara Christine Elisabeth Springorum |

### Tak Anna Sophie Adelheid (1669) (1 personen)

| GEDCOM ID | Naam | Data (geb./doop / overl.) | Rol | Gekoppelde ouder(s) / partner(s) |
|---|---|---|---|---|
| `@I0459@` | Hermann Möllenhoff | † (onbekend) | Directe partner | ∞ Anna Sophie Adelheid Springorum |

### Tak Bernhard Jacob (Langendreer) (5 personen)

| GEDCOM ID | Naam | Data (geb./doop / overl.) | Rol | Gekoppelde ouder(s) / partner(s) |
|---|---|---|---|---|
| `@I0525@` | Johann Moritz Springorum Bolte | * 12 JUL 1706 / † 29 MAY 1786 | Springorum / directe nakomeling | Ouders: Bernhard Jacob Springorum & Margarete Bolte |
| `@I0526@` | Catharine Elisabeth Springorum Bolte | * 28 NOV 1713 / † (onbekend) | Springorum / directe nakomeling | Ouders: Bernhard Jacob Springorum & Margarete Bolte |
| `@I0528@` | Peter Caspar Springorum Bolte | * 25 MAY 1717 / † 30 JUL 1740 | Springorum / directe nakomeling | Ouders: Bernhard Jacob Springorum & Margarete Bolte |
| `@I0527@` | Else Springorum Bolte | † 15 FEB 1739 | Springorum / directe nakomeling | Ouders: Bernhard Jacob Springorum & Margarete Bolte |
| `@I0524@` | Margarete Bolte | † (onbekend) | Directe partner | ∞ Bernhard Jacob Springorum |

### Tak Johann Friedrich (1672) (12 personen)

| GEDCOM ID | Naam | Data (geb./doop / overl.) | Rol | Gekoppelde ouder(s) / partner(s) |
|---|---|---|---|---|
| `@I0962@` | Anna Margaretha Rosendahl | * 26 JUN 1686 / † 13 FEB 1732 | Directe partner | ∞ Johann Georg Springorum |
| `@I0458@` | Anna Josine Guda Vaerst | * 1693 / † 2 JAN 1763 | Directe partner | ∞ Johann Friedrich Springorum |
| `@I0963@` | Christine Gertrud Rosendahl | * 1 OCT 1700 / † 24 MAR 1754 | Directe partner | ∞ Johann Georg Springorum |
| `@I0947@` | Johann Georg Springorum | * 1705 / † 24 MAR 1754 | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum; ∞ Anna Margaretha Rosendahl, Christine Gertrud Rosendahl |
| `@I0461@` | Jean Jürgen Jost Springorum | * 22 MAR 1710 / † 30 OCT 1713 | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum & Anna Josine Guda Vaerst |
| `@I0462@` | Margarete Sibilla Springorum | * 22 OCT 1713 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum & Anna Josine Guda Vaerst; ∞ Hermann Hohmann |
| `@I0463@` | Elisabeth Margarete Springorum | * 5 MAR 1716 / † 1 MAR 1778 | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum & Anna Josine Guda Vaerst; ∞ Johann Christian Bratzel |
| `@I0465@` | Johann Christian Bratzel | * 1722 / † 24 JUN 1774 | Directe partner | ∞ Elisabeth Margarete Springorum |
| `@I0964@` | Heinrich Georg Springorum | * 2 DEC 1735 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Georg Springorum & Christine Gertrud Rosendahl |
| `@I0965@` | Johann Peter Springorum | * 14 MAY 1742 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Georg Springorum & Christine Gertrud Rosendahl |
| `@I0464@` | Hermann Hohmann | † (onbekend) | Directe partner | ∞ Margarete Sibilla Springorum |
| `@I0966@` | Elisabeth Katharina Springorum | † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum |

### Tak Heinrich Johann (1698) (5 personen)

| GEDCOM ID | Naam | Data (geb./doop / overl.) | Rol | Gekoppelde ouder(s) / partner(s) |
|---|---|---|---|---|
| `@I0953@` | Helene Gertrud Springorum | * 30 SEP 1731 / † (onbekend) | Springorum / directe nakomeling | Ouders: Heinrich Johann Springorum & Anna Bühren |
| `@I0954@` | Anna Elisabeth Springorum | * 13 JUN 1741 / † (onbekend) | Springorum / directe nakomeling | Ouders: Heinrich Johann Springorum & Anna Bühren |
| `@I0955@` | Johann Christian Springorum | * 19 MAY 1747 / † (onbekend) | Springorum / directe nakomeling | Ouders: Heinrich Johann Springorum & Anna Bühren |
| `@I0956@` | Anna Catharina Elisabeth Gerhardi Springorum | * 22 NOV 1749 / † 28 MAY 1812 | Springorum / directe nakomeling | Ouders: Heinrich Johann Springorum & Anna Bühren; ∞ Schmidt |
| `@I0952@` | Anna Bühren | † (onbekend) | Directe partner | ∞ Heinrich Johann Springorum |

### Tak Caspar Reinhard (1660) — Herdecke / Didrig / Dortmund (174 personen)

| GEDCOM ID | Naam | Data (geb./doop / overl.) | Rol | Gekoppelde ouder(s) / partner(s) |
|---|---|---|---|---|
| `@I0187@` | Anna Margaretha Mayland | * SEP 1659 / † 3 FEB 1736 | Directe partner | ∞ Caspar Reinhard Springorum |
| `@I0257@` | Johann Melchior Rath | * 1675 / † 27 MAY 1750 | Directe partner | ∞ Anna Sofia Springorum |
| `@I0958@` | Johann Caspar Springorum | * 1687 / † (onbekend) | Springorum / directe nakomeling | Ouders: Caspar Reinhard Springorum & Anna Margaretha Mayland; ∞ Elisabeth Lehnemann |
| `@I0959@` | Anna Katharina Springorum | * 1688 / † 27 MAY 1754 | Springorum / directe nakomeling | Ouders: Caspar Reinhard Springorum & Anna Margaretha Mayland; ∞ Bernhard Hellmann |
| `@I0255@` | Johan Dietrich Springorum | * 10 DEC 1690 | Springorum / directe nakomeling | Ouders: Caspar Reinhard Springorum & Anna Margaretha Mayland |
| `@I0254@` | Anna Sofia Springorum | * 4 NOV 1693 / † (onbekend) | Springorum / directe nakomeling | Ouders: Caspar Reinhard Springorum & Anna Margaretha Mayland; ∞ Johann Melchior Rath |
| `@I0185@` | Gertrud Elisabeth Brenschede | * 23 DEC 1694 / † 15 JUL 1775 | Directe partner | ∞ Johann Bernhard Springorum |
| `@I0183@` | Johann Bernhard Springorum | * 19 MAY 1696 / † 13 SEP 1778 | Springorum / directe nakomeling | Ouders: Caspar Reinhard Springorum & Anna Margaretha Mayland; ∞ Gertrud Elisabeth Brenschede |
| `@I0777@` | Johann Peter Keuchen | * 1705 / † 1786 | Directe partner | ∞ Anna Helena Gertrud Springorum |
| `@I0466@` | Johann Abraham Eickelkamp | * MAR 1720 / † 12 MAY 1752 | Directe partner | ∞ Anna Helena Gertrud Springorum |
| `@I0405@` | Georg Philipp Overweg | * 7 MAR 1722 / † 5 SEP 1811 | Directe partner | ∞ Anna Catharina Elisabeth Springorum |
| `@I0210@` | Anna Helena Gertrud Springorum | * 16 DEC 1724 / † 1801 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Gertrud Elisabeth Brenschede; ∞ Johann Abraham Eickelkamp, Johann Peter Keuchen |
| `@I0709@` | Eva Kaa | * 11 MAR 1725 / † 4 APR 1797 | Directe partner | Ouders: Jacobus Kaa & Breghje Van Baalen; ∞ Joan Diederich (Didrig) Springorum, Jan Hinderman |
| `@I0182@` | Johann Bernhard Springorum | * 19 OCT 1726 / † 2 NOV 1790 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Gertrud Elisabeth Brenschede; ∞ Anna Eva Catharina Gertrud Steinhaus, Adolphina Katharina Christiana Wilhelmina Schmitz |
| `@I0448@` | Johann Caspar Hundeicker Rese | * BET 1727 AND 1729 / † 26 MAY 1778 | Directe partner | ∞ Anna Cunigunda Springorum |
| `@I0249@` | Johann Dietrich Springorum | * 4 SEP 1728 / † 24 FEB 1732 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Gertrud Elisabeth Brenschede |
| `@I0250@` | Johann Peter Springorum | * 14 JUL 1730 / † 27 JUL 1734 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Gertrud Elisabeth Brenschede |
| `@I0925@` | Joan Diederich (Didrig) Springorum | * 7 MAY 1732 / † 6 AUG 1810 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Gertrud Elisabeth Brenschede; ∞ Eva Kaa, Anna Catharina Holtzhey |
| `@I0251@` | Anna Cunigunda Springorum | * 10 APR 1734 / † 3 APR 1786 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Gertrud Elisabeth Brenschede; ∞ Johann Caspar Hundeicker Rese |
| `@I0252@` | Anna Catharina Elisabeth Springorum | * 5 OCT 1736 / † 12 NOV 1777 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Gertrud Elisabeth Brenschede; ∞ Georg Philipp Overweg |
| `@I0706@` | Anna Catharina Holtzhey | * ABT 1738 / † 2 DEC 1815 | Directe partner | Ouders: Georg Wilhelm Holtzhey; ∞ Nicolaas Albrecht, Joan Diederich (Didrig) Springorum |
| `@I0184@` | Anna Eva Catharina Gertrud Steinhaus | * 3 OCT 1739 / † 20 DEC 1772 | Directe partner | Ouders: Jelmer Haviczn. Steenhuis & Elsebyna Ringels; ∞ Johann Bernhard Springorum |
| `@I0253@` | Johan Heinrich Wilhelm Springorum | * 17 JAN 1741 / † 20 FEB 1742 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Gertrud Elisabeth Brenschede |
| `@I0467@` | Johann Heinrich Wilhelm Leithäuser | * 19 MAY 1747 / † 3 APR 1818 | Directe partner | ∞ Johanna Catharina Gertrud Springorum |
| `@I0469@` | Johann Hermann Meininghaus | * 30 SEP 1747 / † 29 OCT 1799 | Directe partner | ∞ Johanna Elisabeth Philippina Springorum |
| `@I0202@` | Adolphina Katharina Christiana Wilhelmina Schmitz | * 14 JAN 1748 / † 15 MAY 1819 | Directe partner | ∞ Johann Bernhard Springorum |
| `@I0710@` | Johanna Maria Springorum | * 20 OCT 1754 / † 16 MAR 1755 | Springorum / directe nakomeling | Ouders: Joan Diederich (Didrig) Springorum & Eva Kaa |
| `@I0198@` | Johanna Catharina Gertrud Springorum | * 24 NOV 1761 / † 4 FEB 1835 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Anna Eva Catharina Gertrud Steinhaus; ∞ Johann Heinrich Wilhelm Leithäuser |
| `@I0173@` | Johann Bernhard Springorum | * 10 SEP 1763 / † 2 DEC 1805 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Anna Eva Catharina Gertrud Steinhaus; ∞ Clara Christine Johanna Catharina (Christine) Natrop |
| `@I0199@` | Johanna Clara Elisabeth Springorum | * 24 NOV 1765 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Anna Eva Catharina Gertrud Steinhaus; ∞ Hermann Wönckhaus |
| `@I0200@` | Johanna Wilhelmina Henrietta Springorum | * 11 MAY 1768 / † 19 FEB 1827 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Anna Eva Catharina Gertrud Steinhaus; ∞ Franz Wilhelm Kampmann |
| `@I0790@` | Fransiscus Clemens Marcks | * 30 AUG 1770 / † (onbekend) | Directe partner | ∞ Johanna Elisabeth Philippina Springorum |
| `@I0201@` | Johanna Elisabeth Philippina Springorum | * 22 FEB 1771 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Anna Eva Catharina Gertrud Steinhaus; ∞ Johann Hermann Meininghaus, Fransiscus Clemens Marcks |
| `@I0212@` | Peter Caspar Theodor Emmanuel Goebel | * 1 JAN 1771 / † 14 JUN 1819 | Directe partner | ∞ Adolphina Theodora Henrietta Springorum |
| `@I0211@` | Adolphina Theodora Henrietta Springorum | * 15 DEC 1775 / † 18 APR 1843 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Adolphina Katharina Christiana Wilhelmina Schmitz; ∞ Peter Caspar Theodor Emmanuel Goebel |
| `@I0204@` | Carl Philipp Theodor Springorum | * 13 MAR 1777 / † 7 DEC 1839 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Adolphina Katharina Christiana Wilhelmina Schmitz; ∞ Johanna Friederike Catharine Margarete (Friederike) Overberg |
| `@I0205@` | Helene Maria Frederica Springorum | * 26 APR 1779 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Adolphina Katharina Christiana Wilhelmina Schmitz; ∞ Johann Friedrich Theodor Natorp |
| `@I0206@` | Johann Frantz Wilhelm Springorum | * 4 JAN 1781 / † 13 JAN 1781 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Adolphina Katharina Christiana Wilhelmina Schmitz |
| `@I0213@` | Johanna Friederike Catharine Margarete (Friederike) Overberg | * 25 MAR 1781 / † 14 MAY 1831 | Directe partner | ∞ Carl Philipp Theodor Springorum |
| `@I0174@` | Clara Christine Johanna Catharina (Christine) Natrop | * OCT 1782 / † 13 MAR 1861 | Directe partner | ∞ Johann Bernhard Springorum |
| `@I0207@` | Friedrich Wilhelm Springorum | * 10 JAN 1782 / † 6 MAY 1838 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Adolphina Katharina Christiana Wilhelmina Schmitz; ∞ Theodora Heilenbeck, Augusta Henriette Sternenberg |
| `@I0472@` | Arnold Theodor Reinoldt | * 1782 / † (onbekend) | Directe partner | ∞ Anna Theodore Margarete (Anna) Springorum |
| `@I0208@` | Sophia Henrietta Caroline Christiane Springorum | * 24 NOV 1784 / † 24 JUL 1868 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Adolphina Katharina Christiana Wilhelmina Schmitz |
| `@I0209@` | Anna Theodore Margarete (Anna) Springorum | * 19 FEB 1787 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Adolphina Katharina Christiana Wilhelmina Schmitz; ∞ Arnold Theodor Reinoldt |
| `@I0203@` | Hermann Heinrich Wilhelm Springorum | * 28 JAN 1790 / † 17 OCT 1867 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Adolphina Katharina Christiana Wilhelmina Schmitz; ∞ Rosalia Schnabel |
| `@I0216@` | Theodora Heilenbeck | * 20 FEB 1791 / † 13 DEC 1812 | Directe partner | ∞ Friedrich Wilhelm Springorum |
| `@I0217@` | Augusta Henriette Sternenberg | * 2 MAY 1797 / † 15 MAY 1872 | Directe partner | ∞ Friedrich Wilhelm Springorum |
| `@I0385@` | Wilhelm Karl Heinrich Cöster | * 16 MAY 1798 / † 23 JUL 1872 | Directe partner | ∞ Julie Auguste Springorum |
| `@I0408@` | August Wilhelm Sternenberg | * 24 NOV 1799 / † 24 JUL 1860 | Directe partner | ∞ Bertha Constance Springorum |
| `@I0230@` | Rosalia Schnabel | * 10 JAN 1802 / † 24 MAY 1861 | Directe partner | ∞ Hermann Heinrich Wilhelm Springorum |
| `@I0454@` | Caspar Daniel Theodor Goebel | * 19 MAR 1803 / † 28 AUG 1869 | Springorum / directe nakomeling | Ouders: Peter Caspar Theodor Emmanuel Goebel & Adolphina Theodora Henrietta Springorum; ∞ Sophia Wilhelmina (Sophie) Springorum |
| `@I0470@` | Johann Diedrich Wilhelm Frielinghaus | * 14 SEP 1804 / † 22 MAR 1883 | Directe partner | ∞ Friederike Wilhelmine Christine Springorum |
| `@I0197@` | Sophia Wilhelmina (Sophie) Springorum | * 19 FEB 1805 / † 28 SEP 1829 | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Clara Christine Johanna Catharina (Christine) Natrop; ∞ Caspar Daniel Theodor Goebel |
| `@I0214@` | Friederike Wilhelmine Christine Springorum | * 11 JUL 1807 / † 12 NOV 1860 | Springorum / directe nakomeling | Ouders: Carl Philipp Theodor Springorum & Johanna Friederike Catharine Margarete (Friederike) Overberg; ∞ Johann Diedrich Wilhelm Frielinghaus |
| `@I0502@` | Gustav Büsche | * 14 AUG 1807 / † 3 MAR 1890 | Directe partner | ∞ Eugenie Ottilie Springorum |
| `@I0215@` | Carolina Wilhelmina Luise Springorum | * 11 SEP 1810 / † 16 SEP 1810 | Springorum / directe nakomeling | Ouders: Carl Philipp Theodor Springorum & Johanna Friederike Catharine Margarete (Friederike) Overberg |
| `@I0218@` | Bertha Constance Springorum | * 31 JAN 1812 / † 27 FEB 1882 | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Theodora Heilenbeck; ∞ August Wilhelm Sternenberg |
| `@I0501@` | Wilhelm Julius Moeller | * 9 MAY 1815 / † 29 MAR 1883 | Directe partner | ∞ Mathilde Emilie Springorum |
| `@I0219@` | Julie Auguste Springorum | * 23 DEC 1817 / † 16 JAN 1892 | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Augusta Henriette Sternenberg; ∞ Wilhelm Karl Heinrich Cöster |
| `@I0510@` | Julius Moeller | * 23 JAN 1817 / † (onbekend) | Directe partner | ∞ Adeli Auguste Springorum |
| `@I0220@` | Allwine Louise Springorum | * 4 NOV 1819 / † (onbekend) | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Augusta Henriette Sternenberg |
| `@I0232@` | Maria Adolphina Springorum | * 30 SEP 1820 / † (onbekend) | Springorum / directe nakomeling | Ouders: Hermann Heinrich Wilhelm Springorum & Rosalia Schnabel; ∞ Wilhelm Rudolf Merten |
| `@I0221@` | Mathilde Emilie Springorum | * 24 JUN 1821 / † 18 AUG 1898 | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Augusta Henriette Sternenberg; ∞ Wilhelm Julius Moeller |
| `@I0473@` | Wilhelm Rudolf Merten | * 28 AUG 1821 / † 6 JUN 1890 | Directe partner | ∞ Maria Adolphina Springorum |
| `@I0233@` | Johann Bernhard Springorum | * 31 AUG 1822 / † 15 JUL 1894 | Springorum / directe nakomeling | Ouders: Hermann Heinrich Wilhelm Springorum & Rosalia Schnabel; ∞ Ottilie Rosalie Wilhelmine Striegnitz |
| `@I0409@` | Julius Beyer | * 13 AUG 1822 / † 17 JAN 1909 | Directe partner | ∞ Emilie Sophie Springorum |
| `@I0222@` | Eugenie Ottilie Springorum | * 24 JUN 1823 / † (onbekend) | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Augusta Henriette Sternenberg; ∞ Gustav Büsche |
| `@I0234@` | Carl Hermann Wilhelm Springorum | * 21 JUL 1824 / † 31 MAY 1895 | Springorum / directe nakomeling | Ouders: Hermann Heinrich Wilhelm Springorum & Rosalia Schnabel; ∞ Amalie Philippine Schuberg |
| `@I0242@` | Amalie Friedrike Schuberknecht | * 21 JUL 1824 / † (onbekend) | Directe partner | ∞ Wilhelm August Hermann "Hermann" Springorum |
| `@I0493@` | Carl Hueck | * 9 NOV 1824 / † 10 FEB 1862 | Directe partner | ∞ Friederike Wilhelmine Rosalie Springorum |
| `@I0223@` | Friedrich Moritz August Springorum | * 21 JUN 1825 / † 14 MAR 1890 | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Augusta Henriette Sternenberg; ∞ Emma Jonghaus |
| `@I0235@` | Theodor Daniel Hermann Springorum | * 6 SEP 1826 / † 7 JUN 1827 | Springorum / directe nakomeling | Ouders: Hermann Heinrich Wilhelm Springorum & Rosalia Schnabel |
| `@I0287@` | Emma Jonghaus | * 19 JAN 1826 / † 27 JUL 1885 | Directe partner | ∞ Friedrich Moritz August Springorum |
| `@I0476@` | Amalie Philippine Schuberg | * 7 MAR 1826 / † (onbekend) | Directe partner | ∞ Carl Hermann Wilhelm Springorum |
| `@I0224@` | Adeli Auguste Springorum | * 21 JUN 1827 / † 2 JUN 1897 | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Augusta Henriette Sternenberg; ∞ Julius Moeller |
| `@I0236@` | Friederike Wilhelmine Rosalie Springorum | * 27 JUN 1828 / † 10 FEB 1900 | Springorum / directe nakomeling | Ouders: Hermann Heinrich Wilhelm Springorum & Rosalia Schnabel; ∞ Carl Hueck |
| `@I0225@` | Moritz August Bernhard Springorum | * 24 APR 1829 / † 23 NOV 1901 | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Augusta Henriette Sternenberg |
| `@I0520@` | August Friedrich Georg Disselhoff | * 25 NOV 1829 / † 9 MAR 1903 | Directe partner | ∞ Paulina Antonia Henriette Springorum |
| `@I0237@` | Wilhelm August Hermann "Hermann" Springorum | * 26 NOV 1830 / † 16 APR 1909 | Springorum / directe nakomeling | Ouders: Hermann Heinrich Wilhelm Springorum & Rosalia Schnabel; ∞ Amalie Friedrike Schuberknecht, Pauline Henriette Becker, Theodora Luise Krupp |
| `@I0226@` | Emilie Sophie Springorum | * 9 FEB 1831 / † 20 SEP 1913 | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Augusta Henriette Sternenberg; ∞ Julius Beyer |
| `@I0444@` | Ottilie Rosalie Wilhelmine Striegnitz | * 6 JAN 1831 / † (onbekend) | Directe partner | ∞ Johann Bernhard Springorum |
| `@I0227@` | Hermann Wilhelm Springorum | * 15 OCT 1832 / † 21 AUG 1887 | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Augusta Henriette Sternenberg; ∞ Henriette Kratz |
| `@I0239@` | Elise Johanna Auguste Springorum | * 24 OCT 1833 / † (onbekend) | Springorum / directe nakomeling | Ouders: Hermann Heinrich Wilhelm Springorum & Rosalia Schnabel |
| `@I0451@` | Henriette Kratz | * 30 DEC 1833 / † 12 JUN 1912 | Directe partner | ∞ Hermann Wilhelm Springorum |
| `@I0228@` | August Eduard Springorum | * 1 JAN 1835 / † 21 OCT 1935 | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Augusta Henriette Sternenberg |
| `@I0258@` | Wilhelm Friedrich Springorum | * 1 JAN 1835 / † 7 OCT 1908 | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Augusta Henriette Sternenberg; ∞ Emilie Groneweg |
| `@I0238@` | Emilie Julie Emma Springorum | * 23 FEB 1836 / † 25 OCT 1837 | Springorum / directe nakomeling | Ouders: Hermann Heinrich Wilhelm Springorum & Rosalia Schnabel |
| `@I0229@` | Paulina Antonia Henriette Springorum | * 18 JUL 1837 / † 1866 | Springorum / directe nakomeling | Ouders: Friedrich Wilhelm Springorum & Augusta Henriette Sternenberg; ∞ August Friedrich Georg Disselhoff |
| `@I0240@` | Elise Therese Sophie Springorum | * 22 SEP 1838 / † (onbekend) | Springorum / directe nakomeling | Ouders: Hermann Heinrich Wilhelm Springorum & Rosalia Schnabel |
| `@I0246@` | Pauline Henriette Becker | * 19 OCT 1840 / † 11 JAN 1892 | Directe partner | ∞ Wilhelm August Hermann "Hermann" Springorum |
| `@I0497@` | Carl Anton Valsechi | * 8 FEB 1840 / † (onbekend) | Directe partner | ∞ Anna Gertrud Springorum |
| `@I0241@` | Anna Gertrud Springorum | * 28 JAN 1842 / † (onbekend) | Springorum / directe nakomeling | Ouders: Hermann Heinrich Wilhelm Springorum & Rosalia Schnabel; ∞ Carl Anton Valsechi |
| `@I0231@` | Karl Friedrich Springorum | * 4 JAN 1845 / † 19 DEC 1921 | Springorum / directe nakomeling | Ouders: Hermann Heinrich Wilhelm Springorum & Rosalia Schnabel; ∞ Johanna Julia Sophia Waldthausen |
| `@I0336@` | Emilie Groneweg | * 9 FEB 1851 / † 7 SEP 1908 | Directe partner | ∞ Wilhelm Friedrich Springorum |
| `@I0478@` | Carl Wilhelm Georg Springorum | * 19 MAR 1852 / † (onbekend) | Springorum / directe nakomeling | Ouders: Carl Hermann Wilhelm Springorum & Amalie Philippine Schuberg & Wilhelm August Hermann "Hermann" Springorum & Amalie Friedrike Schuberknecht; ∞ Sabine Luise Marianne Schartow |
| `@I0244@` | Carolina Rosalie Springorum | * 9 APR 1853 / † (onbekend) | Springorum / directe nakomeling | Ouders: Wilhelm August Hermann "Hermann" Springorum & Amalie Friedrike Schuberknecht |
| `@I0248@` | Johanna Julia Sophia Waldthausen | * 20 FEB 1855 / † 29 JAN 1929 | Directe partner | ∞ Karl Friedrich Springorum |
| `@I0479@` | Sabine Luise Marianne Schartow | * 27 OCT 1856 / † (onbekend) | Directe partner | ∞ Carl Wilhelm Georg Springorum |
| `@I0245@` | Carl Hermann Wilhelm Springorum | * 16 MAR 1857 / † 27 JAN 1911 | Springorum / directe nakomeling | Ouders: Wilhelm August Hermann "Hermann" Springorum & Amalie Friedrike Schuberknecht; ∞ Maria Anna de Gier |
| `@I0445@` | Johann Bernhard Springorum | * 12 AUG 1857 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Ottilie Rosalie Wilhelmine Striegnitz |
| `@I0288@` | Friedrich Johannes Springorum | * 1 APR 1858 / † 18 MAY 1938 | Springorum / directe nakomeling | Ouders: Friedrich Moritz August Springorum & Emma Jonghaus; ∞ Louise Friederike Henriette Wenker |
| `@I0289@` | Louise Friederike Henriette Wenker | * 30 DEC 1858 / † 4 JUL 1911 | Directe partner | ∞ Friedrich Johannes Springorum |
| `@I0484@` | Maria Anna de Gier | * 22 AUG 1859 / † 22 AUG 1929 | Directe partner | ∞ Carl Hermann Wilhelm Springorum |
| `@I0446@` | Ottilie Rosalie Amalie Springorum | * 17 MAY 1860 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Ottilie Rosalie Wilhelmine Striegnitz; ∞ Johannes Carl Julius (Jean) Steenbeck |
| `@I0731@` | John Henry Burn | * 1860 / † 5 APR 1935 | Directe partner | ∞ Maud Amelia Sybilla Springorum |
| `@I0503@` | Ernst Carl Springorum | * 23 FEB 1861 / † 1 FEB 1943 | Springorum / directe nakomeling | Ouders: Friedrich Moritz August Springorum & Emma Jonghaus; ∞ Anna Margaretha Diehl |
| `@I0504@` | Anna Margaretha Diehl | * 24 JAN 1861 / † (onbekend) | Directe partner | ∞ Ernst Carl Springorum |
| `@I0500@` | Franz Georg Karl Winter | * 8 DEC 1862 / † (onbekend) | Directe partner | ∞ Else Rosalie Bertha Springorum |
| `@I0447@` | August Carl Paul Springorum | * 9 JUN 1863 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Bernhard Springorum & Ottilie Rosalie Wilhelmine Striegnitz; ∞ Lina Martin |
| `@I0247@` | Theodora Luise Krupp | * 12 MAR 1864 / † (onbekend) | Directe partner | ∞ Wilhelm August Hermann "Hermann" Springorum |
| `@I0475@` | Lina Martin | * 19 AUG 1864 / † (onbekend) | Directe partner | ∞ August Carl Paul Springorum |
| `@I0494@` | Adolphine Luise Rosalie Springorum | * 5 AUG 1864 / † 8 MAR 1889 | Springorum / directe nakomeling | Ouders: Wilhelm August Hermann "Hermann" Springorum & Pauline Henriette Becker |
| `@I0452@` | Friedrich Wilhelm Hermann Springorum | * 2 AUG 1865 / † 1942 | Springorum / directe nakomeling | Ouders: Hermann Wilhelm Springorum & Henriette Kratz; ∞ Hanna Hackstroh |
| `@I0453@` | Paul Moritz Springorum | * 29 APR 1867 / † 14 MAR 1938 | Springorum / directe nakomeling | Ouders: Hermann Wilhelm Springorum & Henriette Kratz; ∞ Lucie Margarethe Theodora Bärthold |
| `@I0495@` | Anna Sophie Auguste Pauline Springorum | * 10 JAN 1868 / † (onbekend) | Springorum / directe nakomeling | Ouders: Wilhelm August Hermann "Hermann" Springorum & Pauline Henriette Becker |
| `@I0338@` | August Jäger | * 5 JUL 1869 / † 23 MAR 1959 | Directe partner | ∞ Pauline Friederike Julie Emilie Springorum |
| `@I0519@` | Wilhelm Heine | * 30 APR 1870 / † (onbekend) | Directe partner | ∞ Anna Maria Elisabeth Springorum |
| `@I0337@` | Pauline Friederike Julie Emilie Springorum | * 4 APR 1873 / † 16 NOV 1945 | Springorum / directe nakomeling | Ouders: Wilhelm Friedrich Springorum & Emilie Groneweg; ∞ August Jäger |
| `@I0512@` | Ernst Julius Johannes Springorum | * 3 FEB 1873 / † 1947 | Springorum / directe nakomeling | Ouders: Hermann Wilhelm Springorum & Henriette Kratz |
| `@I0513@` | Wilhelm (Willy) Springorum | * 29 APR 1874 / † 21 SEP 1958 | Springorum / directe nakomeling | Ouders: Wilhelm Friedrich Springorum & Emilie Groneweg; ∞ Lotte Jordan |
| `@I0514@` | Anna Maria Elisabeth Springorum | * 27 JAN 1879 / † (onbekend) | Springorum / directe nakomeling | Ouders: Wilhelm Friedrich Springorum & Emilie Groneweg; ∞ Wilhelm Heine |
| `@I0515@` | Lotte Jordan | * 23 DEC 1880 / † 1969 | Directe partner | ∞ Wilhelm (Willy) Springorum |
| `@I0498@` | Else Rosalie Bertha Springorum | * 21 JUN 1881 / † (onbekend) | Springorum / directe nakomeling | Ouders: Karl Friedrich Springorum & Johanna Julia Sophia Waldthausen; ∞ Franz Georg Karl Winter |
| `@I0732@` | Arend Brink | * 10 MAR 1883 / † 20 MAY 1965 | Directe partner | ∞ Vera Springorum |
| `@I0726@` | Lucie Margarethe Theodora Bärthold | * 14 AUG 1884 / † 19 OCT 1949 | Directe partner | ∞ Paul Moritz Springorum |
| `@I0485@` | Maud Amelia Sybilla Springorum | * 26 FEB 1885 / † 22 APR 1956 | Springorum / directe nakomeling | Ouders: Carl Hermann Wilhelm Springorum & Maria Anna de Gier; ∞ John Henry Burn |
| `@I0376@` | Friedrich August Johannes "Fritz" Springorum | * 6 JUN 1886 / † 16 APR 1942 | Springorum / directe nakomeling | Ouders: Friedrich Johannes Springorum & Louise Friederike Henriette Wenker; ∞ Klara Wenker |
| `@I0486@` | Charlotte Augusta Georgina Springorum | * 2 APR 1887 / † 15 DEC 1960 | Springorum / directe nakomeling | Ouders: Carl Hermann Wilhelm Springorum & Maria Anna de Gier |
| `@I0505@` | Ernst Carl August Springorum | * 14 APR 1887 / † 5 MAY 1966 | Springorum / directe nakomeling | Ouders: Ernst Carl Springorum & Anna Margaretha Diehl |
| `@I0874@` | Hedwig Emma Luise | * 12 DEC 1887 / † 12 MAY 1891 | Springorum / directe nakomeling | Ouders: Friedrich Johannes Springorum & Louise Friederike Henriette Wenker |
| `@I0406@` | Klara Wenker | * 1888 / † 1942 | Directe partner | ∞ Friedrich August Johannes "Fritz" Springorum |
| `@I0487@` | Amalia Maria Springorum | * 20 JAN 1889 / † DEC 1976 | Springorum / directe nakomeling | Ouders: Carl Hermann Wilhelm Springorum & Maria Anna de Gier |
| `@I0377@` | Otto Ernst Fritz Springorum | * 8 NOV 1890 / † 8 APR 1955 | Springorum / directe nakomeling | Ouders: Friedrich Johannes Springorum & Louise Friederike Henriette Wenker |
| `@I0480@` | Ruth Amalie Dorothea Springorum | * 14 JUL 1890 / † (onbekend) | Springorum / directe nakomeling | Ouders: Carl Wilhelm Georg Springorum & Sabine Luise Marianne Schartow; ∞ Nicolas Haase |
| `@I0488@` | August Frederik Wilhelm Springorum | * 24 AUG 1890 / † 20 JUL 1942 | Springorum / directe nakomeling | Ouders: Carl Hermann Wilhelm Springorum & Maria Anna de Gier; ∞ Maria Frederica Wilhelmina Hilda |
| `@I0499@` | Kurt Friedrich Gustav Adolf Springorum | * 20 MAY 1890 / † (onbekend) | Springorum / directe nakomeling | Ouders: Karl Friedrich Springorum & Johanna Julia Sophia Waldthausen |
| `@I0489@` | Geraldine Marie Springorum | * 4 APR 1891 / † 2 JUL 1926 | Springorum / directe nakomeling | Ouders: Carl Hermann Wilhelm Springorum & Maria Anna de Gier |
| `@I0506@` | Max Wilhelm Friedrich Springorum | * 6 JUL 1891 / † 1915 | Springorum / directe nakomeling | Ouders: Ernst Carl Springorum & Anna Margaretha Diehl |
| `@I0290@` | Oskar Wilhelm Walter (Walter) Springorum | * 17 OCT 1892 / † 3 FEB 1973 | Springorum / directe nakomeling | Ouders: Friedrich Johannes Springorum & Louise Friederike Henriette Wenker; ∞ Stefanie Lutterbeck |
| `@I0482@` | Auguste Wilhelmine Caecilie Springorum | * 25 JAN 1892 / † (onbekend) | Springorum / directe nakomeling | Ouders: Carl Wilhelm Georg Springorum & Sabine Luise Marianne Schartow |
| `@I0733@` | Alfred Abbott Dickens | * 10 NOV 1893 / † 24 FEB 1950 | Directe partner | ∞ Irene Springorum |
| `@I0490@` | Vera Springorum | * 23 FEB 1894 / † 12 DEC 1975 | Springorum / directe nakomeling | Ouders: Carl Hermann Wilhelm Springorum & Maria Anna de Gier; ∞ Arend Brink |
| `@I0716@` | Werner Schüler | * 29 JUN 1894 / † 15 FEB 1966 | Directe partner | ∞ Ilse Springorum |
| `@I0001@` | Maria Frederica Wilhelmina Hilda | * 1895 | Directe partner | ∞ August Frederik Wilhelm Springorum |
| `@I0483@` | Carl Wilhelm Friedrich Springorum | * 27 AUG 1895 / † (onbekend) | Springorum / directe nakomeling | Ouders: Carl Wilhelm Georg Springorum & Sabine Luise Marianne Schartow |
| `@I0496@` | Amalie Johanna Emma Springorum | * 17 AUG 1895 / † (onbekend) | Springorum / directe nakomeling | Ouders: Wilhelm August Hermann "Hermann" Springorum & Theodora Luise Krupp |
| `@I0491@` | Irene Springorum | * 11 JUN 1896 / † SEP 1983 | Springorum / directe nakomeling | Ouders: Carl Hermann Wilhelm Springorum & Maria Anna de Gier; ∞ Alfred Sidney Steel, Alfred Abbott Dickens |
| `@I0492@` | Friedrich (Fritz) Springorum | * 4 DEC 1898 / † 23 JAN 1979 | Springorum / directe nakomeling | Ouders: Carl Hermann Wilhelm Springorum & Maria Anna de Gier |
| `@I0507@` | Carl Viktor Albrecht Springorum | * 22 APR 1900 / † 27 SEP 1975 | Springorum / directe nakomeling | Ouders: Ernst Carl Springorum & Anna Margaretha Diehl; ∞ (naamloos) |
| `@I0516@` | Hans Wilhelm Springorum | * 23 JAN 1903 / † 23 DEC 1965 | Springorum / directe nakomeling | Ouders: Wilhelm (Willy) Springorum & Lotte Jordan; ∞ Joan Clement |
| `@I0725@` | Joan Clement | * 25 DEC 1903 / † NOV 1979 | Directe partner | ∞ Hans Wilhelm Springorum |
| `@I0518@` | Ilse Springorum | * 25 NOV 1905 / † 17 MAR 1976 | Springorum / directe nakomeling | Ouders: Wilhelm (Willy) Springorum & Lotte Jordan; ∞ Werner Schüler |
| `@I0727@` | Paul Werner Springorum | * 1 APR 1910 / † 1980 | Springorum / directe nakomeling | Ouders: Paul Moritz Springorum & Lucie Margarethe Theodora Bärthold; ∞ Ingrid Holm-Petersen |
| `@I0728@` | Hans Gerd Springorum | * 5 NOV 1911 / † 11 NOV 1995 | Springorum / directe nakomeling | Ouders: Paul Moritz Springorum & Lucie Margarethe Theodora Bärthold |
| `@I0407@` | Friedrich A. Springorum | * 23 DEC 1912 / † 2000 | Springorum / directe nakomeling | Ouders: Friedrich August Johannes "Fritz" Springorum & Klara Wenker; ∞ Marieluise Durrer-Etricht |
| `@I0729@` | Paul Kurt Otto Eberhard Springorum | * 1915 / † 1986 | Springorum / directe nakomeling | Ouders: Paul Moritz Springorum & Lucie Margarethe Theodora Bärthold |
| `@I0002@` | Iris Hilda Springorum | * 20 DEC 1918 | Springorum / directe nakomeling | Ouders: August Frederik Wilhelm Springorum & Maria Frederica Wilhelmina Hilda |
| `@I0730@` | Ingrid Holm-Petersen | * 1919 / † 2000 | Directe partner | ∞ Paul Werner Springorum |
| `@I0849@` | Mechthild Paula Theodora Springorum | * 1 FEB 1919 / † (onbekend) | Springorum / directe nakomeling | Ouders: Paul Moritz Springorum & Lucie Margarethe Theodora Bärthold |
| `@I0529@` | Marieluise Durrer-Etricht | * 1920 / † 2009 | Directe partner | ∞ Friedrich A. Springorum |
| `@I0003@` | Maureen Springorum | * 29 MAR 1921 | Springorum / directe nakomeling | Ouders: August Frederik Wilhelm Springorum & Maria Frederica Wilhelmina Hilda |
| `@I0004@` | Garnet William Springorum | * 2 AUG 1923 | Springorum / directe nakomeling | Ouders: August Frederik Wilhelm Springorum & Maria Frederica Wilhelmina Hilda |
| `@I0717@` | Horst Schüler-Springorum | * 15 OCT 1928 / † 5 SEP 2015 | Springorum / directe nakomeling | Ouders: Werner Schüler & Ilse Springorum; ∞ (naamloos) |
| `@I0378@` | Stefanie Lutterbeck | † (onbekend) | Directe partner | ∞ Oskar Wilhelm Walter (Walter) Springorum |
| `@I0456@` | Hermann Wönckhaus | † (onbekend) | Directe partner | ∞ Johanna Clara Elisabeth Springorum |
| `@I0468@` | Franz Wilhelm Kampmann | † (onbekend) | Directe partner | ∞ Johanna Wilhelmina Henrietta Springorum |
| `@I0471@` | Johann Friedrich Theodor Natorp | † (onbekend) | Directe partner | ∞ Helene Maria Frederica Springorum |
| `@I0474@` | Johannes Carl Julius (Jean) Steenbeck | † (onbekend) | Directe partner | ∞ Ottilie Rosalie Amalie Springorum |
| `@I0481@` | Nicolas Haase | † (onbekend) | Directe partner | ∞ Ruth Amalie Dorothea Springorum |
| `@I0511@` | Hanna Hackstroh | † (onbekend) | Directe partner | ∞ Friedrich Wilhelm Hermann Springorum |
| `@I0517@` | Bernd Springorum | † (onbekend) | Springorum / directe nakomeling | Ouders: Wilhelm (Willy) Springorum & Lotte Jordan |
| `@I0734@` | Alfred Sidney Steel | — | Directe partner | ∞ Irene Springorum |
| `@I0960@` | Elisabeth Lehnemann | † (onbekend) | Directe partner | ∞ Johann Caspar Springorum |
| `@I0961@` | Bernhard Hellmann | † (onbekend) | Directe partner | ∞ Anna Katharina Springorum |

### Tak Johann Georg (1664) — Bernhard Friedrich (150 personen)

| GEDCOM ID | Naam | Data (geb./doop / overl.) | Rol | Gekoppelde ouder(s) / partner(s) |
|---|---|---|---|---|
| `@I0264@` | Thomas Melchior (Melcher) Springorum | * BEF 27 SEP 1736 / † 28 OCT 1823 | Springorum / directe nakomeling | Ouders: Bernhard Friedrich Springorum & Katharina Elisabeth Wünnemann; ∞ Jannae Mariae Duallman, Marie Küppers |
| `@I0270@` | Bernhard Gottfried Springorum | * 1740 / † (onbekend) | Springorum / directe nakomeling | Ouders: Bernhard Friedrich Springorum & Katharina Elisabeth Wünnemann; ∞ (naamloos) |
| `@I0319@` | Bernhard Diedrich Springorum | * DEC 1747 / † 29 JUL 1797 | Springorum / directe nakomeling | Ouders: Bernhard Friedrich Springorum & Katharina Elisabeth Wünnemann; ∞ Anna Clara Katharina Bothe |
| `@I0320@` | Anna Clara Katharina Bothe | * SEP 1751 / † (onbekend) | Directe partner | ∞ Bernhard Diedrich Springorum |
| `@I0271@` | Johann David Springorum | * 1760 / † (onbekend) | Springorum / directe nakomeling | Ouders: Bernhard Gottfried Springorum & (naamloos); ∞ Maria Catharina Wuesterfeld |
| `@I0530@` | Gottfried Henrich Mathias Lähnemann | * 26 OCT 1767 | Directe partner | ∞ Johanna Clara Maria Springorum |
| `@I0388@` | Marie Küppers | * ABT 1770 / † (onbekend) | Directe partner | ∞ Thomas Melchior (Melcher) Springorum |
| `@I0373@` | Johann Friedrich Springorum | * 28 APR 1774 / † 7 MAY 1778 | Springorum / directe nakomeling | Ouders: Bernhard Diedrich Springorum & Anna Clara Katharina Bothe |
| `@I0266@` | Moritz Cardel Wilhelm Springorum Springorum | * 5 MAY 1775 / † (onbekend) | Springorum / directe nakomeling | Ouders: Thomas Melchior (Melcher) Springorum & Jannae Mariae Duallman; ∞ Johanna Wilhelmina Mummenhoff |
| `@I0369@` | Johanna Clara Maria Springorum | * 3 JUN 1776 / † 20 JAN 1859 | Springorum / directe nakomeling | Ouders: Bernhard Diedrich Springorum & Anna Clara Katharina Bothe; ∞ Gottfried Henrich Mathias Lähnemann |
| `@I0292@` | Johannes Abraham Springorum | * NOV 1777 / † 1 DEC 1849 | Springorum / directe nakomeling | Ouders: Johann David Springorum & Maria Catharina Wuesterfeld; ∞ Maria Catharina Pfeil |
| `@I0322@` | Johanna Maria Catharin Lappa | * 1777 / † (onbekend) | Directe partner | ∞ Johann Friedrich Springorum |
| `@I0321@` | Johann Friedrich Springorum | * 1 DEC 1778 / † 4 JUN 1823 | Springorum / directe nakomeling | Ouders: Bernhard Diedrich Springorum & Anna Clara Katharina Bothe; ∞ Johanna Maria Catharin Lappa, Anna Wilhelmina Christina Sophia Preller |
| `@I0735@` | Johann Peter David Springorum | * 1779 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann David Springorum & Maria Catharina Wuesterfeld |
| `@I0293@` | Maria Catharina Pfeil | * 1780 / † BEF 1839 | Directe partner | ∞ Johannes Abraham Springorum |
| `@I0371@` | Johanna Henriette Wilhelmine Springorum | * 24 SEP 1782 / † 26 SEP 1783 | Springorum / directe nakomeling | Ouders: Bernhard Diedrich Springorum & Anna Clara Katharina Bothe |
| `@I0277@` | Johannes Peter Caspar Springorum | * 29 APR 1784 / † 23 MAR 1820 | Springorum / directe nakomeling | Ouders: Johann David Springorum & Maria Catharina Wuesterfeld; ∞ Maria Catharina Christina Hageman |
| `@I0370@` | Thomas Diedrich Anton Springorum | * 8 SEP 1784 / † 10 APR 1836 | Springorum / directe nakomeling | Ouders: Bernhard Diedrich Springorum & Anna Clara Katharina Bothe; ∞ Friederike Theodore Sassenhoff |
| `@I0278@` | Maria Catharina Christina Hageman | * 23 MAY 1787 / † (onbekend) | Directe partner | ∞ Johannes Peter Caspar Springorum |
| `@I0372@` | Bernhard Diedrich Wilhelm Springorum | * 1790 / † 15 JUL 1791 | Springorum / directe nakomeling | Ouders: Bernhard Diedrich Springorum & Anna Clara Katharina Bothe |
| `@I0267@` | Johanna Wilhelmina Mummenhoff | * 1791 / † (onbekend) | Directe partner | ∞ Moritz Cardel Wilhelm Springorum Springorum |
| `@I0389@` | Johann Heinrich Springorum | * 15 SEP 1795 / † 25 MAY 1876 | Springorum / directe nakomeling | Ouders: Thomas Melchior (Melcher) Springorum & Marie Küppers; ∞ Anna Amalia Renckhoff |
| `@I0390@` | Friedrich Springorum | * 17 MAY 1798 / † (onbekend) | Springorum / directe nakomeling | Ouders: Thomas Melchior (Melcher) Springorum & Marie Küppers |
| `@I0523@` | Franz Eduard Karl Ludwig Müller | * 5 MAY 1800 / † 17 MAY 1866 | Directe partner | ∞ Friederike Wilhelmine Henrine Springorum |
| `@I0294@` | Catharina Maria Springorum | * 11 JUN 1802 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johannes Abraham Springorum & Maria Catharina Pfeil |
| `@I0295@` | Wilhelmina Springorum | * 28 MAY 1803 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johannes Abraham Springorum & Maria Catharina Pfeil |
| `@I0324@` | Johan Friederich Wilhelm Springorum | * 21 MAR 1803 / † 3 MAY 1832 | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum & Johanna Maria Catharin Lappa |
| `@I0391@` | Wilhelm Springorum | * 14 MAR 1803 / † 29 AUG 1852 | Springorum / directe nakomeling | Ouders: Thomas Melchior (Melcher) Springorum & Marie Küppers; ∞ Maria Gertraud Drieskamp |
| `@I0296@` | Maria Catharina Springorum | * 6 JUN 1805 / † 13 OCT 1881 | Springorum / directe nakomeling | Ouders: Johannes Abraham Springorum & Maria Catharina Pfeil |
| `@I0325@` | Johan Thomas Diederich Wilhelm Springorum | * 26 FEB 1805 / † 27 OCT 1805 | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum & Johanna Maria Catharin Lappa |
| `@I0279@` | Johann Fridrich Carl Springorum | * 23 NOV 1806 / † 17 APR 1807 | Springorum / directe nakomeling | Ouders: Johannes Peter Caspar Springorum & Maria Catharina Christina Hageman |
| `@I0326@` | Thomas Diedrich Friedrich Springorum | * 3 SEP 1806 / † 26 NOV 1848 | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum & Johanna Maria Catharin Lappa; ∞ Theodore Caroline Schneider, Louise Deodore Friederiecke Schneider |
| `@I0678@` | Maria Gertraud Drieskamp | * 17 MAR 1806 / † 13 OCT 1881 | Directe partner | ∞ Wilhelm Springorum |
| `@I0297@` | Catharina Elisabeth Springorum | * 10 MAY 1808 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johannes Abraham Springorum & Maria Catharina Pfeil |
| `@I0522@` | Friederike Wilhelmine Henrine Springorum | * 20 NOV 1808 / † 12 FEB 1879 | Springorum / directe nakomeling | Ouders: Thomas Diedrich Anton Springorum & Friederike Theodore Sassenhoff; ∞ Franz Eduard Karl Ludwig Müller |
| `@I0280@` | Maria Catharina Carolina Springorum | * 30 AUG 1809 / † 6 AUG 1880 | Springorum / directe nakomeling | Ouders: Johannes Peter Caspar Springorum & Maria Catharina Christina Hageman |
| `@I0327@` | Adolfina Theodora Wilhelmina Springorum | * 2 DEC 1809 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum & Anna Wilhelmina Christina Sophia Preller |
| `@I0443@` | Caroline Hopstensach | * ABT 1809 / † 12 DEC 1880 | Directe partner | ∞ Johann Gottfried Carl Springorum |
| `@I0432@` | Wilhelm Johann Adam Anton Coerschulte | * 11 DEC 1810 / † 9 AUG 1848 | Directe partner | ∞ Justina Wilhelmiena Springorum |
| `@I0281@` | Carl Theodor Springorum | * 15 DEC 1811 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johannes Peter Caspar Springorum & Maria Catharina Christina Hageman |
| `@I0298@` | Carolina Springorum | * 3 MAY 1811 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johannes Abraham Springorum & Maria Catharina Pfeil |
| `@I0299@` | Johannes Caspar Springorum | * 16 NOV 1812 / † 8 MAY 1893 | Springorum / directe nakomeling | Ouders: Johannes Abraham Springorum & Maria Catharina Pfeil; ∞ Karoline Drese |
| `@I0328@` | Johan Heinrich Gottfried Springorum | * 6 AUG 1812 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum & Anna Wilhelmina Christina Sophia Preller |
| `@I0392@` | Theodore Caroline Schneider | * 24 JAN 1814 / † 10 AUG 1841 | Directe partner | ∞ Thomas Diedrich Friedrich Springorum |
| `@I0282@` | Wilhelmina Springorum | * 2 JAN 1815 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johannes Peter Caspar Springorum & Maria Catharina Christina Hageman |
| `@I0329@` | Johann Gottfried Carl Springorum | * 6 JAN 1815 / † 22 APR 1890 | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum & Anna Wilhelmina Christina Sophia Preller; ∞ Caroline Hopstensach |
| `@I0436@` | Anna Amalia Renckhoff | * 27 DEC 1815 / † (onbekend) | Directe partner | ∞ Johann Heinrich Springorum |
| `@I0301@` | Karoline Drese | * 31 MAR 1816 / † 14 MAY 1873 | Directe partner | ∞ Johannes Caspar Springorum |
| `@I0283@` | Caspar Wilhelm Springorum | * 5 MAR 1817 / † 23 SEP 1889 | Springorum / directe nakomeling | Ouders: Johannes Peter Caspar Springorum & Maria Catharina Christina Hageman; ∞ Louise Dickhaus |
| `@I0330@` | Heinrich Ludwig Friedrich Theodor Springorum | * 25 JUN 1817 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum & Anna Wilhelmina Christina Sophia Preller |
| `@I0284@` | Louise Springorum | * 11 MAY 1819 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johannes Peter Caspar Springorum & Maria Catharina Christina Hageman |
| `@I0331@` | Johan Christian August Springorum | * 10 DEC 1819 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum & Anna Wilhelmina Christina Sophia Preller |
| `@I0318@` | Friederica Springorum | * 15 DEC 1820 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johannes Abraham Springorum & Maria Catharina Pfeil |
| `@I0449@` | Friedrich Henrich Wilhelm Springorum | * 24 FEB 1820 / † 17 NOV 1877 | Springorum / directe nakomeling | Ouders: Moritz Cardel Wilhelm Springorum Springorum & Johanna Wilhelmina Mummenhoff; ∞ Frederica Römer |
| `@I0268@` | Carl Heinrich Melchior Springorum | * 23 SEP 1821 / † 3 JUL 1866 | Springorum / directe nakomeling | Ouders: Moritz Cardel Wilhelm Springorum Springorum & Johanna Wilhelmina Mummenhoff; ∞ Emma Henriette Zapp |
| `@I0285@` | Johan Caspar Friedrich Springorum | * 9 NOV 1822 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johannes Peter Caspar Springorum & Maria Catharina Christina Hageman |
| `@I0332@` | Justina Wilhelmiena Springorum | * 29 DEC 1822 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Friedrich Springorum & Anna Wilhelmina Christina Sophia Preller; ∞ Wilhelm Johann Adam Anton Coerschulte |
| `@I0323@` | Anna Wilhelmina Christina Sophia Preller | † AFT 1823 | Directe partner | ∞ Johann Friedrich Springorum |
| `@I0450@` | Friedrich Ludwig Wilhelm Springorum | * 5 NOV 1824 / † (onbekend) | Springorum / directe nakomeling | Ouders: Moritz Cardel Wilhelm Springorum Springorum & Johanna Wilhelmina Mummenhoff |
| `@I0679@` | Wilhelm Thomas Heinrich Springorum | * 26 NOV 1826 / † 15 FEB 1831 | Springorum / directe nakomeling | Ouders: Wilhelm Springorum & Maria Gertraud Drieskamp |
| `@I0286@` | Friedrich Carl Springorum | * 5 DEC 1827 / † 1890 | Springorum / directe nakomeling | Ouders: Johannes Peter Caspar Springorum & Maria Catharina Christina Hageman |
| `@I0680@` | Maria Catharina Christina Springorum | * 12 OCT 1828 / † FROM 1867 | Springorum / directe nakomeling | Ouders: Wilhelm Springorum & Maria Gertraud Drieskamp |
| `@I0681@` | Charlotte Wilhelmine Springorum | * 22 JUL 1830 / † 30 OCT 1902 | Springorum / directe nakomeling | Ouders: Wilhelm Springorum & Maria Gertraud Drieskamp |
| `@I0269@` | Emma Henriette Zapp | * 1831 / † (onbekend) | Directe partner | ∞ Carl Heinrich Melchior Springorum |
| `@I0682@` | Maria Katharina Henriette Springorum | * 8 AUG 1832 / † 25 SEP 1913 | Springorum / directe nakomeling | Ouders: Wilhelm Springorum & Maria Gertraud Drieskamp |
| `@I0674@` | Frederica Römer | * 1834 | Directe partner | ∞ Friedrich Henrich Wilhelm Springorum |
| `@I0683@` | Carl Philipp Friedrich Springorum | * 22 MAY 1834 / † 17 APR 1835 | Springorum / directe nakomeling | Ouders: Wilhelm Springorum & Maria Gertraud Drieskamp |
| `@I0684@` | Christina Bertha Springorum | * 22 APR 1836 / † 11 MAR 1837 | Springorum / directe nakomeling | Ouders: Wilhelm Springorum & Maria Gertraud Drieskamp |
| `@I0685@` | Friedrich Wilhelm Springorum | * 22 APR 1836 / † 7 JUN 1897 | Springorum / directe nakomeling | Ouders: Wilhelm Springorum & Maria Gertraud Drieskamp |
| `@I0368@` | Carl August Springorum | * 12 MAY 1837 / † 27 AUG 1905 | Springorum / directe nakomeling | Ouders: Johannes Caspar Springorum & Karoline Drese; ∞ Caroline Alwine Cappel |
| `@I0393@` | Johann Friedrich Springorum | * 23 JUL 1838 / † 27 MAY 1881 | Springorum / directe nakomeling | Ouders: Thomas Diedrich Friedrich Springorum & Theodore Caroline Schneider |
| `@I0562@` | Caroline Alwine Cappel | * 14 OCT 1838 / † 22 JAN 1919 | Directe partner | ∞ Carl August Springorum |
| `@I0695@` | August Sudhaus | * 13 JUL 1838 / † (onbekend) | Directe partner | ∞ Friederike Wilhelmine Caroline Springorum |
| `@I0300@` | Heinrich Springorum | * 31 AUG 1839 / † 5 JAN 1898 | Springorum / directe nakomeling | Ouders: Johannes Caspar Springorum & Karoline Drese; ∞ Luise Krüger |
| `@I0686@` | Amalia Bertha Springorum | * 1 JAN 1839 / † 25 NOV 1910 | Springorum / directe nakomeling | Ouders: Wilhelm Springorum & Maria Gertraud Drieskamp |
| `@I0687@` | Amalia Catharina Henriette Springorum | * 20 FEB 1841 / † 6 OCT 1915 | Springorum / directe nakomeling | Ouders: Wilhelm Springorum & Maria Gertraud Drieskamp |
| `@I0437@` | Carl Wilhelm Springorum | * 21 MAR 1842 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Heinrich Springorum & Anna Amalia Renckhoff |
| `@I0438@` | Maria Catharina Springorum | * 13 JUN 1843 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Heinrich Springorum & Anna Amalia Renckhoff |
| `@I0439@` | August Heinrich Springorum | * 27 JUL 1844 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Heinrich Springorum & Anna Amalia Renckhoff |
| `@I0694@` | Friederike Wilhelmine Caroline Springorum | * 9 JUN 1844 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Gottfried Carl Springorum & Caroline Hopstensach; ∞ August Sudhaus |
| `@I0364@` | Eduard Springorum | * 26 MAR 1845 / † 3 FEB 1849 | Springorum / directe nakomeling | Ouders: Johannes Caspar Springorum & Karoline Drese |
| `@I0688@` | Josephine Amalia Springorum | * 17 MAR 1845 / † 1 JUL 1907 | Springorum / directe nakomeling | Ouders: Wilhelm Springorum & Maria Gertraud Drieskamp |
| `@I0440@` | Hermann Springorum | * 12 AUG 1846 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Heinrich Springorum & Anna Amalia Renckhoff |
| `@I0689@` | Gertraud Elisabeth Springorum | * 19 NOV 1846 / † 25 SEP 1917 | Springorum / directe nakomeling | Ouders: Wilhelm Springorum & Maria Gertraud Drieskamp |
| `@I0737@` | Wilhelmine Caroline Springorum | * 23 JAN 1846 / † JAN 1927 | Springorum / directe nakomeling | Ouders: Caspar Wilhelm Springorum & Louise Dickhaus |
| `@I0441@` | Anna Julie Springorum | * 8 SEP 1847 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Heinrich Springorum & Anna Amalia Renckhoff |
| `@I0365@` | August Springorum | * 23 MAR 1849 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johannes Caspar Springorum & Karoline Drese |
| `@I0366@` | Mina Springorum | * 29 APR 1852 / † 9 FEB 1853 | Springorum / directe nakomeling | Ouders: Johannes Caspar Springorum & Karoline Drese |
| `@I0673@` | Carl Friedrich Wilhelm Springorum | * 19 OCT 1852 / † 27 MAY 1882 | Springorum / directe nakomeling | Ouders: Friedrich Henrich Wilhelm Springorum & Frederica Römer |
| `@I0738@` | Heinrich Albert Springorum | * 11 NOV 1853 / † (onbekend) | Springorum / directe nakomeling | Ouders: Caspar Wilhelm Springorum & Louise Dickhaus |
| `@I0442@` | Anna Heinriette Springorum | * 13 FEB 1854 / † (onbekend) | Springorum / directe nakomeling | Ouders: Johann Heinrich Springorum & Anna Amalia Renckhoff |
| `@I0367@` | Auguste Springorum | * 12 SEP 1855 / † 22 APR 1859 | Springorum / directe nakomeling | Ouders: Johannes Caspar Springorum & Karoline Drese |
| `@I0675@` | Wilhelmine Johanne Springorum | * 26 JUL 1855 / † (onbekend) | Springorum / directe nakomeling | Ouders: Friedrich Henrich Wilhelm Springorum & Frederica Römer |
| `@I0863@` | Wilhelmine Henriette Laura Springorum | * 23 JAN 1855 / † (onbekend) | Springorum / directe nakomeling | Ouders: Carl Heinrich Melchior Springorum & Emma Henriette Zapp; ∞ Theodor Vosswinkel |
| `@I0744@` | Carl Friedrich Springorum | * 6 FEB 1856 / † 22 AUG 1920 | Springorum / directe nakomeling | Ouders: Caspar Wilhelm Springorum & Louise Dickhaus; ∞ Wilhelmine Emma Krüger |
| `@I0865@` | Bertha Springorum | * 7 JUL 1856 / † 28 JUL 1857 | Springorum / directe nakomeling | Ouders: Carl Heinrich Melchior Springorum & Emma Henriette Zapp |
| `@I0676@` | Ludwig Eduard Springorum | * 2 APR 1857 / † (onbekend) | Springorum / directe nakomeling | Ouders: Friedrich Henrich Wilhelm Springorum & Frederica Römer |
| `@I0866@` | Carl Springorum | * 10 JUL 1857 / † 17 JUN 1858 | Springorum / directe nakomeling | Ouders: Carl Heinrich Melchior Springorum & Emma Henriette Zapp |
| `@I0867@` | Carl Ludwig Eduard Springorum | * 2 AUG 1858 / † (onbekend) | Springorum / directe nakomeling | Ouders: Carl Heinrich Melchior Springorum & Emma Henriette Zapp; ∞ Anna Ottilie Emilie Gerold |
| `@I0677@` | Carl Friedrich Springorum | * 9 SEP 1860 / † 10 JAN 1889 | Springorum / directe nakomeling | Ouders: Carl Heinrich Melchior Springorum & Emma Henriette Zapp |
| `@I0742@` | Caroline Auguste Springorum | * 6 APR 1860 / † 29 SEP 1861 | Springorum / directe nakomeling | Ouders: Caspar Wilhelm Springorum & Louise Dickhaus |
| `@I0745@` | Wilhelmine Emma Krüger | * 2 MAR 1860 / † (onbekend) | Directe partner | ∞ Carl Friedrich Springorum |
| `@I0563@` | Anna Auguste Springorum | * 31 MAR 1861 / † 25 SEP 1862 | Springorum / directe nakomeling | Ouders: Carl August Springorum & Caroline Alwine Cappel |
| `@I0741@` | Wilhelmine Emma Springorum | * 25 MAY 1862 / † (onbekend) | Springorum / directe nakomeling | Ouders: Caspar Wilhelm Springorum & Louise Dickhaus |
| `@I0869@` | Carl Gustav Ferdinand Springorum | * 20 MAY 1862 / † (onbekend) | Springorum / directe nakomeling | Ouders: Carl Heinrich Melchior Springorum & Emma Henriette Zapp; ∞ emma Viebahn |
| `@I0564@` | Albert Gustav Springorum | * 10 APR 1863 / † 29 JAN 1866 | Springorum / directe nakomeling | Ouders: Carl August Springorum & Caroline Alwine Cappel |
| `@I0565@` | Emma Springorum | * 13 AUG 1865 / † (onbekend) | Springorum / directe nakomeling | Ouders: Carl August Springorum & Caroline Alwine Cappel |
| `@I0743@` | August Springorum | * 15 MAY 1865 / † 27 MAY 1866 | Springorum / directe nakomeling | Ouders: Caspar Wilhelm Springorum & Louise Dickhaus |
| `@I0566@` | August Springorum | * 5 MAY 1867 / † (onbekend) | Springorum / directe nakomeling | Ouders: Carl August Springorum & Caroline Alwine Cappel |
| `@I0739@` | Friedrich Wilhelm Ewald Springorum | * 8 MAY 1868 / † (onbekend) | Springorum / directe nakomeling | Ouders: Caspar Wilhelm Springorum & Louise Dickhaus; ∞ Ida Kickuth |
| `@I0746@` | Ida Kickuth | * 23 APR 1868 / † (onbekend) | Directe partner | ∞ Friedrich Wilhelm Ewald Springorum |
| `@I0302@` | August Springorum | * 10 OCT 1869 / † 13 AUG 1933 | Springorum / directe nakomeling | Ouders: Heinrich Springorum & Luise Krüger; ∞ Lina Auguste Rittinghaus |
| `@I0567@` | Anna Springorum | * 21 SEP 1869 / † 30 OCT 1873 | Springorum / directe nakomeling | Ouders: Carl August Springorum & Caroline Alwine Cappel |
| `@I0740@` | Ida Springorum | * 11 JUL 1870 / † 23 JUL 1870 | Springorum / directe nakomeling | Ouders: Caspar Wilhelm Springorum & Louise Dickhaus |
| `@I0305@` | Lina Auguste Rittinghaus | * 9 NOV 1872 / † 29 JAN 1934 | Directe partner | ∞ August Springorum |
| `@I0568@` | Casper Karl Gustav Springorum | * 10 JAN 1872 / † (onbekend) | Springorum / directe nakomeling | Ouders: Carl August Springorum & Caroline Alwine Cappel |
| `@I0868@` | Anna Ottilie Emilie Gerold | * 20 AUG 1872 / † (onbekend) | Directe partner | ∞ Carl Ludwig Eduard Springorum |
| `@I0870@` | emma Viebahn | * 9 AUG 1876 / † (onbekend) | Directe partner | ∞ Carl Gustav Ferdinand Springorum |
| `@I0308@` | Adolf August Springorum | * 29 AUG 1892 / † 24 SEP 1892 | Springorum / directe nakomeling | Ouders: August Springorum & Lina Auguste Rittinghaus |
| `@I0309@` | Walter Gustav Springorum | * 4 NOV 1893 / † 4 DEC 1935 | Springorum / directe nakomeling | Ouders: August Springorum & Lina Auguste Rittinghaus; ∞ Emma Schmoll |
| `@I0310@` | Paul Heinrich August Springorum | * 3 JUN 1896 / † 13 OCT 1917 | Springorum / directe nakomeling | Ouders: August Springorum & Lina Auguste Rittinghaus |
| `@I0815@` | Otto Ernst Schneider | * 24 NOV 1897 / † 28 JUN 1967 | Directe partner | ∞ Lina Springorum |
| `@I0311@` | Hermann Hugo Springorum | * 13 MAR 1898 / † 18 JUL 1918 | Springorum / directe nakomeling | Ouders: August Springorum & Lina Auguste Rittinghaus |
| `@I0813@` | Emma Schmoll | * 10 MAR 1898 / † 14 JAN 1961 | Directe partner | ∞ Walter Gustav Springorum |
| `@I0871@` | Walther Springorum | * 20 SEP 1898 / † 23 FEB 1899 | Springorum / directe nakomeling | Ouders: Carl Gustav Ferdinand Springorum & emma Viebahn |
| `@I0312@` | Hugo Springorum | * 25 DEC 1899 / † 28 JAN 1900 | Springorum / directe nakomeling | Ouders: August Springorum & Lina Auguste Rittinghaus |
| `@I0872@` | Emma Maria Springorum | * 4 MAR 1900 / † (onbekend) | Springorum / directe nakomeling | Ouders: Carl Gustav Ferdinand Springorum & emma Viebahn |
| `@I0306@` | Pauline Kukiolczinski | * 27 JAN 1901 / † 19 JAN 1986 | Directe partner | ∞ Alfred Springorum |
| `@I0313@` | Lina Springorum | * 11 JAN 1901 / † 9 AUG 1990 | Springorum / directe nakomeling | Ouders: August Springorum & Lina Auguste Rittinghaus; ∞ Otto Ernst Schneider |
| `@I0873@` | Martha Springorum | * 1901 / † (onbekend) | Springorum / directe nakomeling | Ouders: Carl Ludwig Eduard Springorum & Anna Ottilie Emilie Gerold |
| `@I0816@` | Hedwig Theresia Amalie Stiller | * 6 DEC 1902 / † 27 AUG 1993 | Directe partner | ∞ Friedrich Springorum |
| `@I0314@` | Friedrich Springorum | * 10 JAN 1903 / † 7 JAN 1962 | Springorum / directe nakomeling | Ouders: August Springorum & Lina Auguste Rittinghaus; ∞ Hedwig Theresia Amalie Stiller |
| `@I0304@` | Alfred Springorum | * 11 APR 1905 / † 16 DEC 1980 | Springorum / directe nakomeling | Ouders: August Springorum & Lina Auguste Rittinghaus; ∞ Pauline Kukiolczinski |
| `@I0315@` | Alma Springorum | * 11 APR 1905 / † 16 SEP 1981 | Springorum / directe nakomeling | Ouders: August Springorum & Lina Auguste Rittinghaus |
| `@I0814@` | Walter Otto Springorum | * 29 APR 1922 / † 1944 | Springorum / directe nakomeling | Ouders: Walter Gustav Springorum & Emma Schmoll |
| `@I0817@` | Hanni Springorum | * 11 MAY 1930 / † 24 OCT 2006 | Springorum / directe nakomeling | Ouders: Friedrich Springorum & Hedwig Theresia Amalie Stiller |
| `@I0307@` | Inge Springorum | * 21 AUG 1935 / † 2 MAR 2016 | Springorum / directe nakomeling | Ouders: Alfred Springorum & Pauline Kukiolczinski; ∞ Otto Gotthilf Kull |
| `@I0317@` | Otto Gotthilf Kull | * 5 MAR 1938 / † 20 SEP 2009 | Directe partner | ∞ Inge Springorum |
| `@I0263@` | Katharina Elisabeth Wünnemann | † (onbekend) | Directe partner | ∞ Bernhard Friedrich Springorum |
| `@I0265@` | Jannae Mariae Duallman | † (onbekend) | Directe partner | ∞ Thomas Melchior (Melcher) Springorum |
| `@I0273@` | Maria Catharina Wuesterfeld | † (onbekend) | Directe partner | ∞ Johann David Springorum |
| `@I0274@` | Johan Heindrich Springorum | † (onbekend) | Springorum / directe nakomeling | Ouders: Johann David Springorum & Maria Catharina Wuesterfeld |
| `@I0275@` | Reinhard Springorum | † (onbekend) | Springorum / directe nakomeling | Ouders: Johann David Springorum & Maria Catharina Wuesterfeld |
| `@I0276@` | Bernhard Friedrich Springorum | † (onbekend) | Springorum / directe nakomeling | Ouders: Johann David Springorum & Maria Catharina Wuesterfeld |
| `@I0291@` | Friedrich Moritz Springorum | † (onbekend) | Springorum / directe nakomeling | Ouders: Johann David Springorum & Maria Catharina Wuesterfeld |
| `@I0303@` | Luise Krüger | † (onbekend) | Directe partner | ∞ Heinrich Springorum |
| `@I0394@` | Louise Deodore Friederiecke Schneider | † (onbekend) | Directe partner | ∞ Thomas Diedrich Friedrich Springorum |
| `@I0521@` | Friederike Theodore Sassenhoff | † (onbekend) | Directe partner | ∞ Thomas Diedrich Anton Springorum |
| `@I0736@` | Louise Dickhaus | † (onbekend) | Directe partner | ∞ Caspar Wilhelm Springorum |
| `@I0864@` | Theodor Vosswinkel | † (onbekend) | Directe partner | ∞ Wilhelmine Henriette Laura Springorum |

## 4. Categorie 2 — Aangetrouwde families / schoonouders & zijlijnen (387 personen)

Deze personen behoren niet tot de Springorum-afstammingslijn maar zijn voorouders, ouders of broers/zussen van aangetrouwde partners (en enkele niet-Springorum zijlijnen). Aanbeveling: **voorlopig niet importeren** (of optioneel alleen directe schoonouders van kernpersonen).

| Familienaam (top 30) | Aantal personen |
|---|---:|
| Van den Broek | 9 |
| Ambergen | 6 |
| Collet | 6 |
| Lemmen | 6 |
| Schlepers | 6 |
| Van Galen | 6 |
| Vegter | 6 |
| Blaauwgeerts | 5 |
| Snelders | 5 |
| Soppe | 5 |
| Van Bergen | 5 |
| Bosman | 4 |
| Drieman | 4 |
| Kaa | 4 |
| Kattenbelt | 4 |
| Oldenboom | 4 |
| Siebelhoff | 4 |
| Van Ommen | 4 |
| Van Rotterdam | 4 |
| Van den Heuvel | 4 |
| op de Woerd | 4 |
| von Eickel | 4 |
| Albrecht | 3 |
| Boef | 3 |
| Brouwer | 3 |
| Dictus | 3 |
| Elst | 3 |
| Heins | 3 |
| Ibink | 3 |
| Ibink Melenbrink | 3 |
| *Overige 178 familienamen* | 254 |

## 5. Categorie 3 — Twijfelgevallen, duplicaten, conflicten & spookpersonen (25 in `latest` + 1 in `original_with_sources`)

Deze records mogen **niet** blind worden geïmporteerd vanwege conflicten met primaire scans, interne duplicaten, andere familienamen (*Springmüller*) of ontbrekende onderbouwing:

| Bron & ID | Naam | Data | Reden van markering / conflict |
|---|---|---|---|
| `latest` `@I0005@` | Elisabeth Catharina Springorum | * CAL 1702 / † 11 JAN 1758 | Losse niet-gekoppelde component ('Elisabeth Catharina ca. 1702–1758'); relatie met kernboom onbewezen. |
| `latest` `@I0007@` | Bernardus Fredrik Hendrik Springorum | * estimated 1700 / † unknown | Losse niet-gekoppelde component ('Bernardus Fredrik Hendrik est. 1700'); relatie met kernboom onbewezen. |
| `latest` `@I0103@` | Henrich Springorum | * ABT 15 FEB 1800 / † (onbekend) | Losse niet-gekoppelde vermelding ('Henrich ged. 16-2-1800'); wel een lokale ongelezen doopscan aanwezig in resources/primary/dopen_en_getuigen/. |
| `latest` `@I0189@` | Clara Reinermann | * 1632 / † (onbekend) | Open bronconflict (RB-006 / clm_johannes_spouse_clara_reinermann): 'Clara Reinermann' (website) vs. naam onbekend in Höfken I. |
| `latest` `@I0194@` | Philippus Hermann Springorum | * 6 APR 1637 / † 2 SEP 1673 | Foutieve samenvoeging (RB-001): voegt Reinhards zuigeling Hermann (1637–1637) samen met Bochumse notaris Philipp Hermann († 1673). |
| `latest` `@I0262@` | (naamloos) | † (onbekend) | Lege placeholder-echtgenote zonder naam (onder Johann Georg 1664). |
| `latest` `@I0272@` | (naamloos) | † (onbekend) | Lege placeholder-echtgenote zonder naam (onder Bernhard Gottfried 1740). |
| `latest` `@I0374@` | Springorum | * 16 JAN 1857 / † 16 JAN 1857 | Naamloos / levenloos geboren kind (16 jan. 1857) in tak Caspar Reinhard. |
| `latest` `@I0375@` | Springorum | * 4 JUN 1868 / † 4 JUN 1868 | Naamloos / levenloos geboren kind (4 jun. 1868) in tak Caspar Reinhard. |
| `latest` `@I0396@` | Springorum | * 1666 / † 1667 | Naamloos kind (1666–1667) onder de foutief samengevoegde @I0194@ Philippus Hermann. |
| `latest` `@I0397@` | (naamloos) | † (onbekend) | Naamloze echtgenote onder de foutief samengevoegde @I0194@ Philippus Hermann. |
| `latest` `@I0455@` | Goebel | * 27 SEP 1829 / † 27 SEP 1829 | Naamloos / levenloos geboren kind Goebel (27 sep. 1829) in tak Caspar Reinhard. |
| `latest` `@I0477@` | Carl Christian Hermann Wilhelm Springorum | * 16 MAR 1854 / † 27 JAN 1911 | Interne GEDCOM-duplicaat: Carl Christian Hermann Wilhelm (16-3-1854 – 27-1-1911) vs. @I0245@ Carl Hermann Wilhelm (16-3-1857 – 27-1-1911, identieke sterfdatum). |
| `latest` `@I0509@` | (naamloos) | † (onbekend) | Lege placeholder-echtgenote zonder naam (onder Carl Viktor Albrecht Springorum). |
| `latest` `@I0569@` | Springorum | * 15 JAN 1882 / † 15 JAN 1882 | Naamloos / levenloos geboren kind (15 jan. 1882) in tak Johann Georg. |
| `latest` `@I0918@` | Gabriel Springmüller | † (onbekend) | Andere familienaam (Springmüller, geen Springorum). |
| `latest` `@I0920@` | Isabella Springmüller | * 25 DEC 1770 / † (onbekend) | Andere familienaam (Springmüller, geen Springorum). |
| `latest` `@I0921@` | Anna Maria Springmüller | * 24 JUN 1761 / † (onbekend) | Andere familienaam (Springmüller, geen Springorum). |
| `latest` `@I0922@` | Elizabeth Springmüller | * 29 JUL 1773 / † (onbekend) | Andere familienaam (Springmüller, geen Springorum). |
| `latest` `@I0938@` | Gerrich (Gerich) Springorum | * ABT 1532 / † (onbekend) | Losse 16e-eeuwse vermelding zonder ouders ('Gerrich ca. 1532'); eerst verifiëren in Höfken I / Darpe. |
| `latest` `@I0939@` | Sibertus (Sibert) Springorum | * ABT 1533 / † (onbekend) | Losse 16e-eeuwse vermelding zonder ouders ('Sibertus ca. 1533'); naamgenootrisico Sibertus I/II/Iserlohn. |
| `latest` `@I0940@` | Dietherich Springorum | * ABT 1534 / † (onbekend) | Losse 16e-eeuwse vermelding zonder ouders ('Dietherich ca. 1534'); eerst verifiëren in Höfken I / Darpe. |
| `latest` `@I0941@` | Anna Springorum | * ABT 1535 / † (onbekend) | Losse 16e-eeuwse vermelding zonder ouders ('Anna ca. 1535', ∞ @I0942@); eerst verifiëren in Höfken I / Darpe. |
| `latest` `@I0950@` | Bernhard Friedrich Springorum | * 1693 | Interne GEDCOM-duplicaat / vaderconflict: Bernhard Friedrich (1693) onder Johann Heinrich (Kirchende) naast @I0261@ Bernhard Friedrich (ca. 1693) onder Johann Georg (1664). |
| `latest` `@I0957@` | Schmidt | † (onbekend) | Partner zonder voornaam ('Schmidt', onder Anna Catharina Elisabeth Gerhardi 1749). |
| `original_with_sources` `@I500373@` | Johan Diedrich Matthias Springorum | * 1696 / † 22 OCT 1713 | Enige historische Springorum die uit `latest` verdween (kind van Caspar Reinhard & A.M. Mayland, geb. 1696, overl. 22-10-1713); mogelijk verwarring met broer Johann Bernhard (1696) of Johan Dietrich (1690) — eerst in Höfken II checken |

**Extra waarschuwing voor reeds aanwezige personen in `data/persons/` met afwijkende GEDCOM-data:**
- `@I0025@` (*Johann Heinrich*): GEDCOM voegt Kirchende en Henrichenburg samen (wij houden ze strikt gescheiden conform RB-002).
- `@I0192@` (*Christopffer 22-1-1628*) en `@I0193@` (*Göde 24-6-1633*): GEDCOM bevat verouderde Höfken-data; onze St. Nicolai-scans bewijzen `20 feb. 1628` en `6 nov. 1633`.
- `@I0039@` (*Barend*), `@I0021@` (*Willem*), `@I0017@` (*Gerrit 1816*), `@I0013@` (*Arnoldus 1887*), `@I0011@` (*Petrus Gijsbertus 1915*), *Henricus Josephus 1751*, *Anna Maria Catharina 1756*: onze primaire scans in `data/` bevatten reeds gecorrigeerde exacte data (`proven_primary`) die altijd voorrang houden op GEDCOM.

## 6. Categorie 4 — Uitgesloten wegens privacy (55 personen)

Conform het projectbeleid worden levende personen, personen geboren na ~1925 zonder overlijdensdatum en ongedateerde moderne gezinsleden **niet** individueel opgesomd of opgenomen in `data/persons/`.

| Tak | Aantal uitgesloten personen (privacy) |
|---|---:|
| Tak Henrichenburg/NL — Johann Heinrich (koster) | 48 |
| Overig / aangetrouwd | 3 |
| Tak Caspar Reinhard (1660) — Herdecke / Didrig / Dortmund | 3 |
| Tak Johann Georg (1664) — Bernhard Friedrich | 1 |
