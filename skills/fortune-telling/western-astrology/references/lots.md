# Lots (Arabic Parts): Calculation, Fortune & Spirit, Hermetic and Medieval Lots

> **Use this file when** you need to compute or interpret a lot/part: the Lot (Part) of Fortune, Spirit, the seven
> Hermetic lots, family/marriage/illness lots, or medieval Arabic parts; when deciding whether to reverse a formula at
> night; when scoring Fortune's strength (Lilly) or reading aspects to it; or when using lots in timing (profections,
> zodiacal releasing, transits, activation orbs). Dignity/condition rules for judging a
> lot's ruler are in `dignities.md`; the Hellenistic chart workflow is in `hellenistic-traditional.md`; timing systems
> are in `time-lords.md`.

## Contents
1. What a lot is; the calculation rule
2. Day/night reversal and its debates
3. Fortune and Spirit — formulas, rationale, geometry
4. The seven Hermetic lots (Paulus) vs earlier Valens/Dorotheus versions; Greenbaum on Eros
5. Exaltation, Foundation, Accusation and other Hellenistic lots
6. Table of medieval/Arabic parts (with day/night formulas)
7. Judging a lot: condition of the lot and its lord; Lilly's Fortune strength table (7a)
8. Fortune by house, by sign and by aspect (traditional and modern)
9. Lots in timing and transits
10. Pitfalls & engine checklist
11. Sources

---

## 1. What a lot is; the calculation rule

A lot is a point found by taking the arc between two chart factors and projecting the same arc from a third point
(usually the Ascendant). Hellenistic texts describe it geometrically ("count from the Sun to the Moon, cast the same
from the Hour-Marker"); modern books write it algebraically (Brennan HA; Obert LFS; Greenbaum Eros).

**Rule (all lots):** "from A to B, projected from C"

```
Lot = C + (B − A)        normalised to [0, 360)
    = C + B − A
```
- A = the starting factor, B = the ending factor, C = projection point (Ascendant unless stated).
- Always measure **in zodiacal order** (counter-clockwise) from A to B, then the same distance in zodiacal order from C
  (Paulus as quoted by Brennan). Measuring the shorter arc in either direction and projecting the same way gives the
  identical point (Brennan) — the algebra is the same.
- Modern list notation "Asc + B − A" therefore means "from A to B". Zoller-compilation and Payton lists use that form.
- Positions = ecliptic longitudes (tropical). Lots using house cusps depend on the house system — state it.
  Whole-sign users sometimes take the **beginning of the sign** for a "house" (Schmidt's reading of the Lot of
  Livelihood, per Brennan).
- **Sign-counting variant:** Valens' worked examples often count whole signs ("from the Moon to Taurus is eleven signs,
  the same from the Ascendant in Libra brings me to Leo"). For sign-only lots this gives the lot's sign directly.
- **"Add 30° if the projection point is not between A and B" caveat:** some medieval-derived modern sources and
  software offer this correction (the result is pushed forward one sign when the Ascendant does not fall between the
  two significators in zodiacal order). It was **not found in the local primary-source translations** (Brennan, Valens,
  Dorotheus/Dykes) and is not used by Hellenistic revivalists. Default: **off**; expose as an option and label it.

---

## 2. Day/night reversal and its debates

**Default (Dorotheus, Valens, Paulus, most medieval):** many lots reverse A and B in night charts.
Day/night = Sun above/below the Ascendant–Descendant degree axis (see `dignities.md` §11a).

```
Day:   Lot = Asc + B − A
Night: Lot = Asc + A − B      (reversed)
```

Variants for the Lot of Fortune (Brennan HA ch. 16; Greenbaum "Calculating the Lots of Fortune and Daemon", cited by
Brennan; Obert LFS):

| Position | Who | Rule |
|---|---|---|
| Reverse at night | Dorotheus, Valens (in practice), Paulus, Firmicus, Persian/Arabic, Bonatti; modern Hellenistic revival (Brennan, George, Obert's "traditional") | Day Sun→Moon; night Moon→Sun |
| Never reverse | **Ptolemy** (Tetrabiblos III.11 — always Sun→Moon); Renaissance followers; most 20th-c. modern astrology (Kramer/"Advanced Astrology", Schulman, the Zoller-compiled modern parts) | Asc + Moon − Sun always |
| Reverse only if the Moon is above the horizon at night | Valens' own reading of a cryptic Nechepso passage (he does not follow it in his examples) | Night formula only when Moon is above the earth |
| Conditional swaps | Serapio fragment: Fortune "becomes" Spirit when the sect light is in a bound of a contrary-sect planet, in a sign of the wrong gender, or not "eastern" in its hemisphere | Obscure; not practical |
| Use both | Goldsmith (draws diurnal and nocturnal Fortune; says both are relevant) | — |
| Never reverse, on principle [Mod] | **Rudhyar** (*Lunation Cycle* pp.57–70): Fortune is the "soli-lunar index", the Sun–Moon phase angle measured from the Ascendant, so it must always be Asc + Moon − Sun | Asc + Moon − Sun always |

- **Lilly's own position** (CA, "Of the Part of Fortune"): some take it by night from the Moon to the Sun, but
  "Ptolemy, day and night takes it as above directed, with whom all practitioners at this day consent". Lilly-style
  horary therefore uses the unreversed formula.
- **Rudhyar's geometry [Mod]:** with the unreversed formula Fortune sits on the Asc at the New Moon, on the IC at the
  First Quarter, on the Desc at the Full Moon and on the MC at the Last Quarter, moving forward through the houses as
  the Moon waxes and wanes (latitude shifts the quarter positions off the meridian). Its house therefore mirrors the
  natal lunation phase (Lilly gives the same check table). Meaning for Rudhyar: where life flows with ease ("happiness
  = ease of function") and the style of personal radiance.
- **Hand's rule for which way an arc runs** (ND pp.36–39), useful when a source omits the night formula: for lots that
  switch with sect and concern **external or physical** matters (Fortune, Father, Mother, Theft, Treachery, Necessary
  Place), the arc runs **from the planet more in sect to the one less in sect**. **Spirit is the only exception**, being
  about soul and mind. For these purposes Fortune counts as lunar (nocturnal) and Spirit as solar (diurnal). Lots that
  do not switch but concern a sex start from the matching planet (Male Marriage from Saturn, Female Marriage from
  Venus). Hand attributes Ptolemy's unreversed Fortune to his general neglect of sect.

Guidance: For traditional technique (profections from Fortune, ZR, lord of Fortune) **reverse by sect**. When reading
modern authors' house-by-house Fortune text, remember they assume the unreversed formula (see §8). Tell the client which
version you are using; if they were born at night, check both points for activity.

**Which lots reverse?** Zoller's compilation gives the modern rule of thumb "reverse any formula that uses the Sun or
Moon"; the classical texts are lot-specific (e.g., Dorotheus/Paulus do *not* reverse Siblings, Children, Marriage;
Valens/Firmicus *do* reverse Siblings). Follow the table entries below, which say so per lot. Brennan warns that
Pingree's English Dorotheus wrongly implies night reversal for Father, Siblings, Marriage and Children (Dykes: not in the
Arabic).

---

## 3. Fortune and Spirit

### 3a. Formulas

| Lot | Day | Night | Note |
|---|---|---|---|
| **Fortune** (klēros tychēs, Pars Fortunae) | Asc + Moon − Sun (Sun→Moon) | Asc + Sun − Moon (Moon→Sun) | "From the sect light to the other light" |
| **Spirit** (klēros daimonos, Daimon; medieval "Part of the Absent/Future") | Asc + Sun − Moon (Moon→Sun) | Asc + Moon − Sun (Sun→Moon) | Mirror of Fortune |

Checks the engine must satisfy:
- Fortune and Spirit are always **symmetrical about the Ascendant**: (Fortune + Spirit)/2 = Asc (Obert; Zoller
  compilation "always opposite each other" is wrong in general — they are mirror images across the Ascendant degree,
  opposite only when ±90° from it).
- Fortune's distance from the Ascendant equals the Sun–Moon elongation in the relevant direction (Brennan): New Moon →
  Fortune on the Ascendant; Full Moon → on the Descendant; quarter Moons → square the Ascendant (near the 4th/10th).
- Worked check (Goldsmith, night chart): Asc 23° Aries (23), Sun 29° Leo (149), Moon 14° Leo (134) → 23 + 149 − 134 =
  38 → **8° Taurus**. (Her text first states the Sun as 22° Leo then uses 29° Leo — an internal typo; with 22° Leo the
  answer would be 1° Taurus.) Day example: Asc 25° Libra (205), Moon 0° Capricorn (270), Sun 3° Cancer (93) → 382 −
  360 = **22° Aries**.

### 3b. Meaning (traditional)
- **Fortune = body, livelihood, material circumstances, things that happen *to* you**; Paulus: body, the practical
  business of life, possessions, reputation, privilege. Valens calls it the "archetypal lot"; it signifies "body and
  handicraft". Associated with the **Moon** (Paulus).
- **Spirit = soul, mind, intention, what you *do***; Paulus: soul, temperament, intelligence, every exercise of power,
  sometimes profession. Valens: soul, intellect, actions through discourse and through giving and receiving. Associated
  with the **Sun**.
- Rationale (Brennan): Fortune counts from the luminary that is shining (sect light) to the one that is darkened →
  light→dark = embodiment; Spirit counts dark→light = mind/soul.
- Dorotheus & Valens: if the triplicity lords of the sect light are poorly placed, look to Fortune and its lord — a
  well-placed Fortune can still bring luck and some success despite an unstable foundation.
- Greenbaum (cited by Brennan): of ~300 surviving Hellenistic charts, 91 compute Fortune and 33 Spirit — the two were by
  far the most used lots.
- **Documentary glosses** (P. Princeton 75, 2nd c. CE, via Greenbaum Eros p.13): Fortune = "a measure of fortune";
  Daimon = "the habit of character and conduct"; Eros = "friendship and association"; Necessity = "enemies and every
  kind of misfortune". A short attested summary beside Valens and Paulus.

### 3c. Geometry (Obert LFS)
- Any lot's four points (A, B, C, Lot) form an **isosceles trapezoid**: A→B = C→Lot, C→A = Lot→B, and the midpoints
  coincide: midpoint(C, B) = midpoint(A, Lot). For Fortune by day: Asc/Moon midpoint = Fortune/Sun midpoint.
- Hence a lot is formally the same structure as a Uranian **planetary picture** (A + B − C = D) — Obert's bridge between
  lots and modern midpoint work. Obert (with Dykes) rejects the claim that Bonatti used midpoints; Ebertin likely misread
  lots as midpoints.
- Obert's key concepts: relation, integration, stimulus, action, balance, and luck. A **planet conjunct a lot activates
  it natally**; people with a planet on a lot strongly identify with that planet ("they make their own fortune").
- **Synastry use (Obert LFS pp.37, 142–146) [Mod, exploratory]:** in close relationships the two charts repeatedly
  contact each other's Fortune, Spirit and their **midpoint axes** (the shared midpoint above, read on the 90° dial);
  see `synastry.md` §8.13, with Schulman's and Goldsmith's partner-on-Fortune notes.

---

## 4. The seven Hermetic lots

### 4a. Paulus' list (Introduction ch. 23, from the *Panaretos* attributed to Hermes; Brennan HA Table 16.1)
Notation "Asc + B − A" (= from A to B). F = Lot of Fortune, S = Lot of Spirit (computed with sect reversal).

| Lot (planet) | Day | Night | Significations (Paulus via Brennan) |
|---|---|---|---|
| Fortune (Moon) | Asc + Moon − Sun | Asc + Sun − Moon | body, livelihood, possessions, reputation, privilege |
| Spirit (Sun) | Asc + Sun − Moon | Asc + Moon − Sun | soul, temperament, intelligence, power, sometimes profession |
| Eros (Venus) | Asc + Venus − S (S→Venus) | Asc + S − Venus | appetites and desires arising by choice; friendship, favour |
| Necessity (Mercury) | Asc + F − Mercury (Mercury→F) | Asc + Mercury − F | constraints, subordination, battles, enmities, hatreds, condemnations |
| Courage / Daring (Mars) | Asc + F − Mars (Mars→F) | Asc + Mars − F | boldness, treachery, strength, all wrongdoing |
| Victory (Jupiter) | Asc + Jupiter − S (S→Jupiter) | Asc + S − Jupiter | faith, good hope, contests, generosity/partnership, enterprise, success |
| Nemesis (Saturn) | Asc + F − Saturn (Saturn→F) | Asc + Saturn − F | underworld spirits, hidden things and their exposure, weakness, exile, loss, grief, quality of death |

Pattern: the diurnal planets (Sun, Jupiter) and Venus pair with **Spirit** (lot→planet by day); the others pair with
**Fortune** (planet→lot by day).

### 4b. Earlier versions of Eros and Necessity (Valens IV.25; Dorotheus fragment; Firmicus inverted)

| Lot | Day | Night |
|---|---|---|
| Eros (Valens) | Asc + S − F (F→S) | Asc + F − S |
| Necessity (Valens) | Asc + F − S (S→F) | Asc + S − F |

- Valens: Eros = desire; Necessity = enemies. Dorotheus (via Hephaestio) used Eros for friendship, in synastry and in
  katarchic (inceptional) ritual charts alongside Fortune, Daimon and Necessity. **Katarchic rule** (Hephaestio citing
  Dorotheus, and a scholion: "for every katarchē one must observe the 4 lots"; Greenbaum Eros pp.7, 15): in an
  inception chart judge Fortune, Daimon, Eros and Necessity together with the four angles (see `electional.md` §6.4).
  The two Dorothean Eros rules for relationships are in `synastry.md` §9: the **equal-ascension synastry rule** (each
  partner's Eros in one of a pair of signs of equal ascension) and the natal rule that the parents "mutually appreciate"
  each other when Eros is configured with the Sun and Moon (Greenbaum Eros p.7).
- **Valens' profection delineation of Eros** (Book IV, via Greenbaum Eros p.8): when Eros hands over or receives the
  year in a profitable place with benefics present or witnessing, desires have a good purpose — study, music, physical
  training, love of beautiful things — or turn toward sensual pleasure. **Each planet that holds the place, witnesses
  it or takes over the time "furnishes the form of the desire according to its own nature"**: Jupiter testifying makes
  the outcome trustworthy, powerful or mystical; malefics bring the desire about through pressure, penalty or risk;
  Mars and Mercury (especially in their own signs) turn it toward weapons, hunting and contests. Valens' harsher lines
  (crime, scandal) are historical; read them as "desire pursued at a cost", never as character verdicts.
- Firmicus gives the same two formulas swapped (Brennan: presumably an error; Greenbaum documents two ancient charts that
  used Firmicus' version).
- **Greenbaum ("From Love to Desire")**: six extant charts (138–905 CE) compute Eros. Four use the Valens/Firmicus
  Fortune–Spirit formula; the Paulus formula appears in Olympiodorus' example (564 CE), in a Greek version of Abu
  Maʿshar (who computes Paulus' Courage, Victory and the Mercury lot under the name "Intellect and Native Wit"), and in
  P. Berlin 9825 (319 CE), which computes all seven Paulus lots. The Valens/Firmicus pair creates a "double mirror" of
  Fortune, Daimon, Eros and Necessity around the Ascendant — Greenbaum links this to Macrobius' caduceus image of two
  entwined serpents (genesis bound by Eros and Necessity). Eros spans both the cosmic "joining" principle and personal
  sexual desire; Paulus stresses desire *by choice* and friendship, contrasting with Necessity's compulsion.
- **Abu Maʿshar → Bonatti** merged traditions: Valens/Dorotheus Eros and Necessity + Paulus' Courage, Victory, Nemesis
  (Brennan). Many medieval tables therefore show the Valens Eros ("Part of Love") with the Paulus Courage etc.
- Which to use: Hellenistic revival generally uses Valens' Eros/Necessity when using the four "operative" lots (Valens
  IV.11 and IV profections) and Paulus' set when using the planetary series. **State which.**

---

## 5. Other Hellenistic lots (Brennan HA survey; Valens; Dorotheus)

| Lot | Day | Night | Notes |
|---|---|---|---|
| Father | Asc + Saturn − Sun (Sun→Saturn) | Asc + Sun − Saturn | Dorotheus, Paulus, Firmicus. **If Saturn is under the beams:** Asc + Jupiter − Mars (Mars→Jupiter), not reversed (Dorotheus, Paulus). |
| Mother | Asc + Moon − Venus (Venus→Moon) | Asc + Venus − Moon | Dorotheus, Paulus, Firmicus (Valens' night text corrupt) |
| Siblings | Asc + Jupiter − Saturn (Saturn→Jupiter) | Dorotheus/Paulus: **same** (no reversal); Valens/Firmicus: Asc + Saturn − Jupiter | Greek "brothers" = siblings generally |
| Children | Asc + Saturn − Jupiter (Jupiter→Saturn) | same (Dorotheus, Paulus) | Valens: Sons = Asc + Mercury − Jupiter; Daughters = Asc + Venus − Jupiter (no reversal). Firmicus: Venus/Mercury, earlier→later in zodiac. |
| Marriage (male chart) | Asc + Venus − Saturn (Saturn→Venus) | same (Dorotheus, Paulus) | Firmicus reverses by night. |
| Marriage (female chart) | Asc + Saturn − Venus (Venus→Saturn) | same | Firmicus "Lot of the Husband": Mars→Venus (reversal uncertain). |
| Marriage (Valens, either sex) | Asc + Venus − Jupiter (Jupiter→Venus) | Asc + Jupiter − Venus | Valens II.38; alt.: men Sun→Venus, women Moon→Mars, no reversal. |
| Marriage (Dorotheus variants) | Venus→degree of the 7th, from Asc; or Sun→Moon projected **from Venus** (men), from Mars (women) | not reversed | Arabic Dorotheus II.5–6 |
| Livelihood | Asc + (2nd place) − (lord of 2nd) | not reversed | Dorotheus, Hephaestio; 2nd = start of 2nd sign (Schmidt) |
| Death (Dorotheus) | Saturn + (8th place) − Moon (Moon→8th, projected from **Saturn**) | — | Dorotheus IV.3,16 (Dykes printed p.217): judge the sign and its lord for the manner of death (`longevity.md` §7.1). Frawley's horary forms: Asc + 8th cusp − Moon and 8th cusp + Saturn − Moon, not reversed; a stand-in significator of death only when the planets won't cooperate (HT). |
| Illness / Accusation (malefic lot) | Asc + Mars − Saturn (Saturn→Mars) | Asc + Saturn − Mars | "from the malefic of sect to the contrary malefic". Dorotheus: chronic illness, body part by sign; Valens: "Accusation"/crisis place — fear, danger, imprisonment, relieved by benefic testimony. |
| Exaltation (of the nativity) | Sun → its exaltation (19° Aries), from Asc | Moon → its exaltation (3° Taurus), from Asc | Valens II.19: eminence; lord in 1st/10th or angular to Fortune → rank. Valens' examples count whole signs (Sun→Aries / Moon→Taurus). |
| Foundation (Basis) | shortest arc between F and S projected from Asc (F→S by day, S→F by night) | — | Valens; always equals either Eros or Necessity (Valens formulas) and falls below the horizon. |

---

## 6. Medieval / Arabic parts (Abu Maʿshar → Bonatti tradition; modern compilations)

Sources: Brennan HA (primary-text survey), Zoller-compiled "Arabic Parts" list (`924907123`, which cites Al-Biruni,
Bonatti/Lilly, Zoller, Granite, etc. by code), Payton's "Calculating the Arabic Parts" (`168993281`). Confidence column:
**A** = matches Hellenistic primary sources per Brennan; **B** = medieval form attested in the compilation, consistent with
the Abu Maʿshar/Bonatti tradition; **C** = compilation only / conflicting entries — verify before relying.

| Part | Day formula | Night | Conf. | Notes |
|---|---|---|---|---|
| Fortune | Asc + Moon − Sun | reverse | A | Bonatti reverses; Ptolemy/Lilly-era often don't |
| Spirit / Future | Asc + Sun − Moon | reverse | A | |
| Love (Eros, medieval) | Asc + S − F | reverse | A | Abu Maʿshar uses Valens' form |
| Necessity / Poverty | Asc + F − S | reverse | A | Compilation also lists "Despair, Penury" = Asc + F − S |
| Boldness / Courage | Asc + F − Mars | reverse | A | Paulus form |
| Victory | Asc + Jupiter − S | reverse | A | Paulus form |
| Nemesis / Captivity | Asc + F − Saturn | reverse | A/B | Compilation: "Captivity, Escape" Asc + F − Saturn |
| Father | Asc + Saturn − Sun | reverse | A | Compilation lists both directions (Father I/II) — use Sun→Saturn |
| Mother | Asc + Moon − Venus | reverse | A | |
| Siblings / Brothers | Asc + Jupiter − Saturn | (Dorotheus: no reversal) | A | |
| Children | Asc + Saturn − Jupiter | medieval tables mark "reverse"; Dorotheus/Paulus don't | A/B | |
| Marriage of men | Asc + Venus − Saturn | — | A | |
| Marriage of women | Asc + Saturn − Venus | — | A | |
| Marriage (Valens) | Asc + Venus − Jupiter | reverse | A | Compilation also has "Love & Marriage" Asc + Jupiter − Venus (opposite direction) — conflicting |
| Death | Saturn + H8 − Moon (Moon→8th cusp, projected from Saturn) | — | A/B | Dorotheus' form; the compilation's "Death (medieval) H8 + Saturn − Moon" is algebraically identical (see §5 row) |
| Anareta ("taker of life") I / II | Asc + Moon − Asc ruler / Asc + Asc ruler − Moon | I: reverse | A | compilation p.12 only (sources not stated); low authority. The anareta proper is a planet, not a lot (`longevity.md` §4) |
| Sickness / Infirmity | Asc + Mars − Saturn | reverse | A | = Valens' Accusation |
| Substance / Livelihood | Asc + H2 − Lord of 2nd | — | A | |
| Journeys / Travel | Asc + H9 − Lord of 9th | — | B | Compilation: "Journeys by land" same; "by water" Asc + 15° Cancer − Saturn (C) |
| Faith / Religion | Asc + Mercury − Moon | reverse | B | |
| Kingdom, authority (kings, rulers) | Asc + Moon − Mars | reverse | B | |
| Nobility / Honour / Exaltation | Sun→19° Aries from Asc | Moon→3° Taurus | A | = Valens' Lot of Exaltation |
| Enemies (private) | Asc + H12 − Lord of 12th | — | B | |
| Friends | Asc + Mercury − Moon | — | C | Same arithmetic as Faith in the compilation; uncertain |
| Commerce / Merchandise / Buying-selling | Asc + F − S | — | C | Compilation also: Asc + Mercury − Sun; Asc + Mars − Sun — conflicting |
| Inheritance | Asc + Moon − Saturn | — | C | |
| Hope | Asc + Mercury − Jupiter | reverse | C | |
| Sons / Daughters (medieval) | Asc + Jupiter − Moon / Asc + Venus − Moon | — | C | Differs from Valens' sons/daughters |
| **Pars Hyleg** ("root of life", *radix vitae*) | Asc + Moon − prenatal syzygy (from the last New or Full Moon before birth to the Moon) | same by day and night | B | Bonatti, *Treatise on the Parts* (via Zoller comp. pp.29–32): the "root" of all parts; Abu Maʿshar/Bonatti direct or profect it like the hyleg — reaching benefics = good, malefics = impediment. Granite's variant reverses it (Asc + syzygy − Moon). Compilation's worked example (9 Sep 1949, Coventry) → 22°34′ Scorpio, using the Moon's degree at the prior Full Moon; the compiler reads no malefic contact by direction and "would expect this native to live at least until age 75 when the Pars Hyleg would cross the IC" (p.32), adding that today many old death indicators "may indicate merely a health crisis instead". Hyleg rules: `longevity.md` §2.6. |

**Era labels** (Zoller comp. pp.3–4): read a lot's formula as "personal point (usually Asc) + significator − trigger"
to see what an era cared about. Men's marriage Asc + Venus − Saturn is a marriage of duty (the same arithmetic as the
"fraudulent marriage" lot); Asc + Venus − Sun now serves for love and entertainment (Goldstein-Jacobson 1967); the
"Love & Marriage" pair Asc + Jupiter − Venus / Asc + Venus − Jupiter first appears in 1980s publications and disagrees
on which is significator; the Part of Cancer (Asc + Neptune − Jupiter) is a 1986 invention (E. L. Hughes). Rate such
modern parts **C** or [Mod].

**Modern parts** (Uranus/Neptune/Pluto, e.g., "Catastrophe = Asc + Uranus − Saturn", "Addiction = Asc + S. Node −
Neptune" in Payton/compilation) are **[Mod]** inventions with no traditional basis; use only if a client's astrologer
expressly works with them, and say so. Payton's list also contains internally inconsistent entries (e.g.,
"Abundance = Asc + Sun − Moon" = Spirit). Zoller's compilation itself warns it is a reference list, not a
recommendation, and that parts are useless without an accurate birth time.

**How many parts to use?** Medieval authors used topic-specific parts sparingly and as secondary testimony, after the
house, its lord and natural significator (Bonatti/Abu Maʿshar tradition; Zoller compilation: "do not use formulas not
strictly applicable to the question"). Do not stack dozens of parts to find a pre-chosen answer.

---

## 7. Judging a lot (any lot)

1. **Sign and its lord.** The lot's domicile lord is its agent. George AATP2: the Lot of Fortune shows how far the
   world supports the native's prosperity; the **lord of Fortune** is the agent that seizes (or misses) opportunities.
   Valens interprets the lord of Fortune by house exactly like the lord of the Ascendant.
2. **House position (whole-sign from Asc).** Angular/succedent/favourable = good; cadent/unfavourable (6, 8, 12, often
   2 and 3) = more effort required. A poorly placed Fortune ≠ poverty; it means harder work, fewer means, less
   support (George).
3. **Witnessing.** Benefics (esp. of sect) by conjunction/trine/sextile help; malefics by conjunction/square/opposition
   harm, more so if they are debilitated or badly placed (George, Valens).
4. **Lord–lot relationship.** Lord configured to the lot (can "see" it) is better than lord in aversion (Obert).
5. **Planets conjunct the lot** activate it and characterise the native (Obert); planets angular to it (same sign,
   square, opposite) are drawn in when it is triggered.
6. **Under the beams?** Disputed whether a lot (a point) can be "under the beams"; Dorotheus is unclear whether lot or
   lord is weakened (George). Apply to the lord, not the point.
7. **Derived places from Fortune** (Valens II.18; Brennan; George): treat Fortune's sign as a 1st house.
   - 10th from Fortune: career/role leading to prosperity (also Hand per Goldsmith).
   - 11th from Fortune: "place of acquisition" — benefics there/configured → gain.
   - 8th from Fortune: Valens' place of the manner of death (II.41, Riley printed pp.112–113): the 8th sign from Fortune and its ruler name the cause ("Aries is destroyed by Scorpio"…); malefics there or aspecting its ruler → violent death, benefics → a milder cause. Sign list in `longevity.md` §7.2.
   - 11th from Fortune also shows **by what means one earns**, and the 10th from Fortune the social role of the
     occupation (Hand, via Goldsmith p.13).
8. **Medical tradition:** Fortune and Spirit and their lords were used in diagnosis (Valens II.37 via George) — mention
   only historically; no medical directives.
9. **Triplicity lords of Fortune** should aspect the Lot, or assets are squandered (Dorotheus I.28 via Dykes, *Carmen*
   intro p.47; see `dignities.md` §3d).
10. **Ruling both lots:** a single planet that rules both Fortune and Spirit becomes an integrating key planet even if
    weak (Obert LFS pp.34–36).

### 7a. Lilly's strength table for the Part of Fortune [Trad, Renaissance horary]
Lilly (CA, "Of the Part of Fortune", after the calculation rules) scores Fortune itself. The local OCR of Lilly's table
is garbled; values below follow the clean reproduction in the "contrascia" PDF (p.4), which agrees with every legible
OCR cell. Two cells could not be confirmed in Lilly's own text: the sextile value (contrascia 3; OCR looks like 2) and
the first "weak" sign (contrascia Scorpio; OCR "Vir", probably a misread glyph, since Virgo appears among the strong
signs). Use Lilly's orb conventions (partile = same degree); house numbers are Regiomontanus houses.

| Strength | Pts | Weakness | Pts |
|---|---|---|---|
| In Taurus or Pisces | +5 | In Scorpio, Capricorn or Aquarius | −5 |
| In Libra, Sagittarius, Leo or Cancer | +4 | In Aries | 0 |
| In Gemini | +3 | Partile conj. Saturn or Mars | −5 |
| In Virgo in the terms of Venus or Jupiter | +2 | Partile opposition Saturn or Mars | −4 |
| Besieged by Jupiter and Venus | +6 | Partile square Saturn or Mars (contrascia omits; OCR shows −3) | −3 |
| Partile conj. Jupiter or Venus | +5 | Besieged by Saturn and Mars | −6 |
| Partile trine Jupiter or Venus | +4 | Partile conj. South Node | −3 |
| Partile sextile Jupiter or Venus | +3 | In terms of Saturn or Mars | −2 |
| Partile conj. North Node | +3 | In the 12th | −5 |
| In the 1st or 10th | +5 | In the 8th or 6th | −4 |
| In the 7th, 4th or 11th | +4 | Combust | −5 |
| In the 2nd or 5th | +3 | Conj. Algol | −6 |
| In the 9th | +2 | Conj. another malefic fixed star | −4 |
| In the 3rd | +1 | Partile opposition / square to a malefic fixed star | −4 / −3 |
| Conj. Regulus / Spica / another benefic star | +6 / +5 / +4 | | |
| Free of combustion and the Sun's beams | +5 | | |

Lilly's reading: well placed (angular, in its strong signs, aspected by benefics) → the querent's estate is "sound and
firm"; otherwise the contrary. Lilly adds that he was "little hitherto satisfied" about Fortune's true effects. Use
the total as one testimony, after the 2nd house and its lord. Update fixed-star degrees for precession
(`dignities.md` §7b).

---

## 8. Fortune by house and by sign

**Caveat about modern texts:** Kramer ("Part of Fortune in Advance Astrology"), the advanced-astrology.com articles and
Goldsmith tie houses to the lunar phase ("1st house = born at/after New Moon; 7th = after Full Moon"). That is true
only with the **unreversed** formula (or in day charts). For a night chart using the traditional formula, Fortune's
distance from the Asc reflects the Moon→Sun arc instead. Use the house keywords, not the phase claims, for night charts.

**Source warning:** the advanced-astrology.com 8th-house article defines a day chart as "Sun above the horizon in houses
1–12"; it should read houses 7–12 (its formulas are correct). Do not quote its sect definition.

**Modern weighting rules:**
- **House over sign.** Kramer: the house placement "is far more important" than the sign; the sign gives only the
  style, and Fortune softens the negative side of the sign it occupies (*PoF in the Signs* p.2).
- **Fortune is self-generated luck** — it arises from the alignment of Sun, Moon and Ascendant, unlike Jupiter's
  "external" good fortune (AA 11th-house article p.3).
- **Timing of life:** Schulman finds Fortune "works better after mid-life" than in youth (JPF p.7); Kramer: a
  4th-house Fortune often brings prosperity in the last third of life.
- **Hemisphere [Evol, Schulman JPF pp.24–25]:** Fortune **below** the horizon = joy found in giving ("sowing");
  **above** = blessings received from others ("reaping"). Assumes the unreversed formula.
- **Destiny reading [Mod, Campion PA ch. 15]:** Fortune's house is where destiny is discovered (3rd: through writing or
  teaching; 7th: through relationships).
- **Point of Illumination [Mod, optional]** (Rudhyar LC pp.69–70): the point opposite Fortune, on the Ascendant at the
  Full Moon. Fortune indexes "organic" well-being (the waxing-Moon path); the Point of Illumination indexes the
  "conscious way" of creative joy. Rudhyar also notes Fortune moves forward through the houses during a lunation while
  Spirit moves backward, the two meeting on the Asc at the New Moon and on the Desc at the Full Moon (p.86).

### 8a. By house
Traditional column = George AATP2/Valens style judgement of strength. Modern = composite of Kramer (KR), advanced-
astrology.com "stargazer" (AA), Goldsmith (GS). Evolutionary = Schulman (MS), who reads Fortune as the point of joy
"gained by fulfilling the Sun–Moon–Ascendant harmony", with the opposite point as a "Part of Impersonal Consciousness".

| House | Traditional [Trad] | Modern [Mod] | Evolutionary [Evol] |
|---|---|---|---|
| 1 | Angular, strong; body and fortune bound to self-presentation | Success through independence, initiative, standing out (KR, GS) | Joy through authentic self-expression |
| 2 | Succedent, in aversion to Asc; gain tied to own resources; mixed | Discover true values; luck with money when it reflects real value (GS, AA) | Learning detachment from possessions (MS: 8th/2nd polarity) |
| 3 | Cadent (Moon's joy); moderate | Communication, learning, siblings/neighbours bring luck (KR, AA, GS) | Joy in sharing ideas |
| 4 | Angular; property, family base | Home, roots, emotional foundation; later public fulfilment (KR, GS) | Building roots that let goals grow |
| 5 | Good Fortune place; favourable | Creativity, children, speculation, applause (KR, GS, AA) | Joy in creating; choose companions carefully (MS, GS) |
| 6 | Bad Fortune place; effortful, health/work issues | Happiness through useful work, self-improvement, service (KR, GS) | Ordering life so it "runs like a machine"; service |
| 7 | Angular; through others/partners | Fortune comes through partners and other people (KR, AA, GS) | Union and relating as the path to self |
| 8 | Idle place, in aversion; gains via others' resources, inheritance; harder | Other people's money, crisis, investigation, regeneration (KR, AA) | Receiving what others value; letting go |
| 9 | God place (Sun's joy); travel, religion, learning | Higher learning, philosophy, travel, fortune far from home (KR, GS) | Seeking truth |
| 10 | Angular, strongest for status | Recognition, career, public role — often earned through effort (KR, GS, AA) | Finding one's place in the established order |
| 11 | Good Spirit place; very favourable | Friends, groups, hopes, reform/humanitarian aims (KR, GS, AA) | Collective ideals, dreams realised with others |
| 12 | Bad Spirit place, in aversion; hidden losses | Solitude, spirituality, inner work, help "from behind the scenes"; enemies tend to soften toward neutrality; good care from health professionals (KR, GS, AA) | Transforming/dissolving karma (KR, MS) |

### 8b. By sign
Modern keywords (Kramer "Part of Fortune in the Signs"; Goldsmith largely parallels): Aries — bold initiative,
innovation; Taurus — practical, productive, tangible results, accumulating assets; Gemini — communication, learning,
bridging people; Cancer — security, nurturing, domestic circle; Leo — recognition, generosity, creative leadership;
Virgo — mastery of detail, analysis, (Goldsmith) resourceful with health; Libra — balance, relationships,
partnership; Scorpio — intensity, strategy, power used wisely; Sagittarius — exploration, truth, law, wider horizons;
Capricorn — determination, achievement, business/public affairs; Aquarius — innovation, contribution to the common
good; Pisces — spirituality, higher ideals, compassion.

Traditional reading of the sign (George AATP2; Valens): look less at sign "style" and more at **who rules it** (benefic
or malefic, in what condition) and which planets witness it. Goldsmith's favourable list (2nd/5th/8th/11th and angular
houses; Taurus/Libra; conjunct Venus/Jupiter/Sun; trine/sextile Jupiter; trine lord of 2nd) and unfavourable list
(cadent houses; square/opposite Mars or Saturn; unaspected; retrograde ruler) mixes modern and traditional criteria —
use it as a quick screen, not a rule set.

### 8c. Planets aspecting Fortune [Mod] (Schulman JPF ch. 5 pp.84–92; Goldsmith pp.42–50, which closely follows
Schulman; Kramer; Campion PA ch. 15)
Weight: conjunction strongest, then opposition; square less, trine least (Kramer; AA 11th: "squares indicate some
frustration"). These authors use the unreversed formula and ordinary orbs.

| Aspect | Reading |
|---|---|
| **Conjunction** | Focuses and defines what brings joy; the planet's potency rises in its positive forms (Kramer). Obert found natives strongly identify with the planet on a lot. Even a malefic can define a joy (some people are happiest fighting). |
| **Square** | Inner tension that forces action; the joy is earned. Kramer: the planet is enlisted in the drive toward Fortune's promise. Malefic squares = harder road but deeper satisfaction; benefic squares = fulfilment earlier or more easily, but easily undervalued. Campion: hard aspects can drive higher achievement. |
| **Trine** | Outside people and circumstances lead to the joy; chasing it backfires, letting it come works. Malefic trines bring it through difficulties caused by others; benefic trines = repeated luck in that area. Campion: trines and sextiles benefit "in an almost Jupiterian manner"; Sun or Moon trine Fortune is the most promising aspect. |
| **Opposition** | Works best used for others, not personal gain; balances one's own needs against others' (Fortune in the 4th opposite the Moon in the 10th = career vs family). Schulman: what it takes in one area it gives in another. Kramer: a detached use of the planet. |
| **Unaspected** | Common. Read the nearest planet as the route to it, and watch transits and other people's planets that contact it. |

**Planet conjunct Fortune → typical means of earning or enjoyment** (Goldsmith pp.46–50) [Mod]; Goldsmith also reads the Sun conjunct Fortune as "often a sign of a long life" if other aspects support it, and the Moon there as able to "lengthen your life" (pp.46–47): Sun — management,
gold, through a partner; Moon — the public, music, acting, cooking, writing, silver; Mercury — writing, teaching,
accounting, computing; Venus — jewellery, fashion, cosmetics, gourmet food, music, art; Mars — sport, tools, surgery,
sales, real estate; Jupiter — publishing, media, law, academia, travel, charity; Saturn — architecture, science,
construction, administration; Uranus — technology, software, aviation, astrology; Neptune — film, photography, the
sea, oil, healing; Pluto — research, surgery, insurance, chemicals. Use as brainstorming prompts, not prescriptions.

**Synastry:** people react strongly to another person's planets on their Fortune (Schulman p.84; Goldsmith pp.13, 50).

Traditional caution: a malefic contrary to sect on Fortune (or ruling it and badly placed) is a classic signature of
material instability — read with the sect rules in `dignities.md`.

---

## 9. Lots in timing and transits

Details and algorithms: `time-lords.md`. Summary:
- **Zodiacal releasing (Valens IV):** release from **Spirit** for action, career, reputation; from **Fortune** for body,
  health, material circumstances (Brennan HA ch. 18; ZR-according-to-Schmidt file). Periods reaching Fortune's sign or
  signs angular to Fortune are the eventful/peak periods; the 10th from Fortune is a peak (George AATP2). Valens' ZR
  example: Fortune-releasing reaching Saturn's sign in a night chart coincided with shipwreck and illness — historical
  illustration only.
- **Profections from Fortune** (Valens IV; Lilly CA ch. 171 per George): the profected Fortune reaching the Ascendant
  is a time to gather wealth; each year the house the profected Fortune reaches is the source of gain. Valens also
  profects Fortune, Daimon, Eros and Necessity ("handing over" to the lords of places); his Eros readings are in §4b.
- **Pars Hyleg** (§6) is directed or profected like the hyleg in Abu Maʿshar/Bonatti: arriving at benefics = good
  periods, at malefics = "evil and impediment and danger to the native" (Bonatti via Zoller comp. p.30); see
  `longevity.md` §2.6.
- **Lot of transit** (Dorotheus II.11: Mars→Jupiter from the Asc): Jupiter or Venus transiting it, its square or
  opposition, or the profected year reaching Jupiter's or Venus's sign → the birth of a child (`natal-synthesis.md` §2.16).
- **Fortune-derived houses** as a second house frame for timing activations (George).
- **Transits (Obert, after Lind Weber):** major hard transits to the lots, especially Saturn — and especially the whole
  period Saturn spends in the same sign as a lot (Weber allowed ~10° orbs) — mark important, often defining periods;
  Jupiter transits likewise for opportunity. Check planets in the lot's stakes (same sign/square/opposite): they are
  triggered together.
- **Obert's lot-activation protocol** (LFS pp.33–36, 161–164) — orbs are his empirical ones:

  | Trigger | Rule |
  |---|---|
  | Saturn | Its whole stay in the lot's sign (Weber allowed ~10°) sets a tone, usually involving important relationships; ask about any such period in the last ~5 years |
  | Jupiter | Same structure, for opportunity |
  | Mars | Check its passage through the lot's sign when the question concerns that lot |
  | Uranus | Only within **≤ 3°**; abrupt, disruptive events |
  | Neptune, Pluto | Only within **1–2°**, if at all |
  | Profection | The year the profection reaches the lot's sign makes the lot important |
  | Progressions / directions | Any progressed planet or primary direction conjunct a lot within 1–2°; the **progressed Moon entering the lot's sign colours its whole ~2½ years** |
  | Solar return | Return lots angular or conjunct natal lots |

  - A lot is a harmonic pattern (Asc, Sun, Moon, lot): planets on the Asc, Sun or Moon fire whenever the lot is hit,
    and with a planet natally on one lot, whatever hits the other lot also hits that planet's structure.
  - If both lots share a modality (cardinal/fixed/mutable), other planets in that modality gain weight.
  - Note 45°/135° aspects to a lot (energising), planet pairs whose **midpoint falls on a lot or its axis within 4°**,
    and the Sun/Asc and Moon/Asc midpoints (the lot axes).
  - Transits to lots are "active", not good or bad: judge by the transiting planet's natal condition **and its dignity
    in the lot's sign** (Obert: Saturn over a lot in Aquarius strong, over one in Cancer, its detriment, a collapse).
- **Payton's empirical orbs** [Mod, one practitioner] for any part: eclipse or lunation **5–8°**, transit **1°**,
  secondary progression **≤ 30′ applying**. Payton times the event by how far the eclipse has passed the part
  (1–5° past → that many days, weeks or months later).
- **Phrasing rule for lot hits** (Obert LFS pp.28, 163): activations are "strokes of fortune" — things that happen to
  people, often outside their control and by surprise. Do not speak of karmic debt or "creating your own reality",
  never imply blame; the client controls only the response. (See `consultation-ethics.md`.)
- **Solar returns:** return Fortune/Spirit falling on natal angles or lots marks themes of the year (Obert's examples:
  a return near Full Moon puts both lots near the return Descendant — relationship year).
- Fortune's position depends on the Ascendant (moves ~1° per 4 minutes of birth time): **don't time with lots on an
  unrectified chart** (Zoller compilation; Goldsmith).

---

## 10. Pitfalls & engine checklist

1. Determine sect from the Sun vs the exact horizon before computing any reversing lot. **Not by clock time:**
   popular part lists (Payton) say "reverse the formula for P.M. births"; that is wrong — an afternoon birth is a day
   chart until sunset, and a pre-dawn A.M. birth is a night chart. Users often bring such tables; recompute.
2. Compute Fortune and Spirit first; dependent lots (Hermetic, Eros, Necessity, Foundation) take the **already
   sect-adjusted** F and S, then apply their own reversal. (Zoller's compilation flags "double reversal" confusion —
   this is the correct handling.)
3. Normalise every result into [0, 360).
4. Test: Fortune + Spirit ≡ 2 × Asc (mod 360). New Moon day chart → Fortune ≈ Asc.
5. Declare: reversal convention, Eros/Necessity version, house system for cusp-based lots, the "+30°" option (default
   off).
6. Lots using house cusps (Livelihood, Travel, Enemies, Death) differ between whole-sign and quadrant systems.
7. Father lot: test Saturn under the beams (within 15°, Hellenistic) → switch to Mars→Jupiter.
8. Interpretation: a lot is never stronger than its lord's condition; avoid "Part of X says event Y will happen".
9. **Ethics:** Death, Illness, Nemesis and Accusation lots are read by their authors' rules when asked (reading policy,
   `../../SKILL.md`); a lot is never the sole testimony of death (Frawley: "if death is not shown by the planets, the
   person is most unlikely to die"). Add the reference-only reminder and, for health, a doctor referral.

---

## 11. Sources

| Shorthand | Work / author | Local file (text folder) |
|---|---|---|
| Brennan HA | Chris Brennan, *Hellenistic Astrology* (ch. 16 Lots, ch. 18 ZR) | `AR___OceanofPDF.com_Hellenistic_Astrology_-_Chris_Brennan.txt` |
| Greenbaum Eros | Dorian Greenbaum, "From Love to Desire: the Lot of Eros in Hellenistic Astrology" | `683082245-Lot-of-Eros-Greenbaum.pdf_by_PaddleOCR-VL-1.5.txt` |
| Obert LFS | Charles Obert, *The Lots of Fortune and Spirit: An Exploratory Study* | `519065807-The-Lots-of-Fortune-and-Spirit-by-Charles-Obert.txt` |
| George AATP2 | Demetra George, *Ancient Astrology in Theory and Practice* vol. 2 (ch. 88 Lots) | `766087434-Ancient-Astrology-in-Theory-and-Practice-...-Volume-II-...txt` |
| Valens | Vettius Valens, *Anthology* | `927722928-Vettius-Valens-The-Anthology-2022.txt` |
| Dorotheus | *Carmen Astrologicum* (Dykes) | `757049812-Carmen-Astrologicum-...txt` |
| Zoller comp. | "Arabic Parts" alphabetical compilation (cites Al-Biruni, Bonatti/Lilly, Zoller, Granite, others) | `924907123-zoller-Arabic-parts.txt` |
| Payton | Marianne E. Payton, "Calculating the Arabic Parts" | `168993281-Arabic-Parts.txt` |
| Goldsmith | Barbara Goldsmith, *Where Is Your Part of Fortune?* | `673979051-Where-is-Your-Part-of-Fortune-Barbara-Goldsmith-Goldsmith-Barbara.txt` |
| Frawley HT | John Frawley, *The Horary Textbook*: Part of Death, Part of Surgery ("Questions on death") | `498208551-The-Horary-Textbook-by-John-Frawley-Z-lib-org.txt` |
| Schulman (JPF) | Martin Schulman, *Karmic Astrology III: Joy and the Part of Fortune* | `AR___OceanofPDF.com_Joy_and_the_Part_of_Fortune_-_Martin_Schulman.txt` |
| Kramer | Arlene Kramer, "Part of Fortune in Advance Astrology" columns (houses, planets, signs) | `264450165-Part-of-Fortune-in-Astrology.txt`; `230105859-Part-of-Fortune-in-the-Signs.txt` |
| AA | advanced-astrology.com, "Part of Fortune in the Nth House" articles (2nd–5th, 7th–12th) | `566180499-…`, `566180678-…`, `566180681-…`, `566180682-…`, `566180685-…`, `566180994-…`, `566181001-…`, `566181000-…`, `566180997-…`, `566180991-…` |
| Lilly CA | William Lilly, *Christian Astrology* vol. 1, "Of the Part of Fortune" (calculation, strength table) | `108678613-Christian-Astrology-Vol-1-William-Lilly.txt` (table OCR garbled) |
| contrascia | Antiscia/contra-antiscia web compilation, p.4 "Part of Fortune — Table of Dignities" (clean copy of Lilly's table) | `253013065-contrascia-pdf.txt` |
| Hand ND | Robert Hand, *Night and Day* (lots and sect, printed pp.34–39) | `589889780-Robert-Hand-Night-and-Day.txt` |
| Rudhyar LC | Dane Rudhyar, *The Lunation Cycle*, chs. IV–V (Part of Fortune, Point of Illumination, Part of Spirit) | `AR___OceanofPDF.com_The_Lunation_Cycle_-_Dane_Rudhyar.txt` |
| Campion PA | Nicholas Campion, *The Practical Astrologer*, ch. 15 | `411954320-Nicholas-Campion-The-Practical-Astrologer.txt` |
| Dykes, *Carmen* intro | Dykes' introduction to Dorotheus, *Carmen* (triplicity lords of Fortune) | `757049812-Carmen-Astrologicum-...txt` |
| ZR-Schmidt | "Zodiacal Releasing according to Schmidt" (Sadalsuud) | `701392012-Zodiacal-Releasing-according-to-Schmidt-by-Sadalsuud.txt` |

Not available locally: Judith Hill's Part of Fortune material (not found in the library); Bonatti's *Book of Astronomy*
and Abu Maʿshar's *Abbreviation* (known here only via Brennan and the compilation).
