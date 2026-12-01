# Returns: Solar, Lunar, Planetary and Other Revolution Charts

> **Use this file when** you are computing or reading a solar return (SR, "revolution of the year"), a lunar return (LR), a planetary return (Saturn/Jupiter/Venus…), the minor solar-based charts (monthly/daily revolutions, demi-solar), or alternative series (antigenesis, anlunar, sunrise/new-moon returns). It covers the exact calculation, the birthplace-vs-relocation debate, the competing interpretive schools (Abu Ma'shar/Gansten traditional, French/Volguine event-style, modern psychological, Discepolo's "aimed" returns), chart-pattern rules, timing inside the year, and compact cookbooks: SR planets in houses, SR aspects, LR Moon by house.
> Tropical zodiac. For profections, firdaria, ZR and the lord of the year — which the traditional school treats as the *key* to reading an SR — see `time-lords.md`.

## Contents
1. Computing the solar return (algorithm, precision, sanity checks)
2. Precession-corrected ("precessed") returns — optional
3. Location: birthplace vs residence vs relocated
4. How long an SR is "in force"
5. Schools of interpretation (and their disagreements)
6. Master procedure for reading an SR; general rules for any return chart
7. SR Ascendant: sign, ruler, natal house it falls in; SR MC overlay
8. Angular planets; overall chart pattern (hemispheres, shapes, modes/elements, retrogrades, interceptions)
9. SR Sun by house; Sun–Moon, SR eclipses, happy-year signature; yearly cycles of the SR chart
10. SR Moon (sign, house, phase, aspects, 19-year cycle)
11. Planets in SR houses & SR houses overlaid on natal houses
12. Repetition of natal themes (incl. Abu Ma'shar's intensity scale); aspects in the SR; orbs; SR aspect cookbook
13. Timing events within the SR year
14. Discepolo's "very important rules" (aimed SR school) — summarised and flagged
15. The traditional approach: profection + SR (Abu Ma'shar / Gansten / George)
16. Cookbook: planets in SR houses (+ SR Venus by sign)
17. Lunar returns (incl. LR Moon by house)
18. Other returns: planetary returns, Saturn/Jupiter returns, monthly & daily revolutions, demi-solar, diurnal charts, alternative series (antigenesis, anlunar, sunrise, new-moon)
19. Pitfalls & ethics
20. Sources

---

## 1. Computing the solar return

### 1.1 Definition
SR moment = the instant the transiting Sun's **geocentric tropical ecliptic longitude** equals the natal Sun's longitude **to the arc-second**. It falls within about a day of the calendar birthday (occasionally two days before in leap-year configurations) (Shea PSR; Bell CoL; SRB).

### 1.2 Algorithm
```
input: natal Sun longitude λ0 (apparent, same model the natal chart used), birth JD (UT) jd0, target year N (age N)
guess: t = jd0 + N * 365.2422
repeat:
    λ = sun_longitude(t)                         # same ephemeris & apparent/true convention as natal
    Δ = wrap180(λ0 − λ)                           # degrees, in (−180,180]
    t = t + Δ / sun_speed(t)                      # speed ≈ 0.9856°/day (0.953 in July … 1.019 in January)
until |Δ| < 1e-6°   (≈ 0.1 s of time)
cast chart at UT t for the chosen location (§3); house system as for natal
```
- Use the **same longitude convention** (apparent incl. aberration & nutation, or true) for natal and return; mixing them shifts the return by ~20" ≈ 8 minutes of time → ASC can move ~2°.
- Shea PSR: always carry the natal Sun's **seconds of arc**; the Sun moves ~2.5' per hour, so rounding can push the MC 3–4° and the ASC up to ~8° in signs of short ascension. Never use log tables or "age-regression" tables (Shea PSR).
- Historical note: Persian authors used a fixed year constant (al-Andarzaghar 365.25833 days, a sidereal value) multiplied by age; true returns vary year to year by perturbations, so this was approximate (Gansten APT ch.5). Valens' "recasting" (antigenesis) used a symbolic ascendant (the Moon returning to its natal degree while the Sun is in its natal sign) — not a true SR (Gansten APT ch.5; procedure in §18.5).

### 1.3 Sanity checks (same location every year)

| Quantity | Expected year-to-year behaviour | Source |
|---|---|---|
| Clock time of return | ≈ +5 h 49 m each year (reset ~1 day by leap days) | Clark WSR (≈6 h); Bell CoL (5 h 40 m) |
| SR MC | advances ≈ 3 signs (87–93°) per year, slipping back a few degrees each cycle | Clark WSR; Shea PSR |
| SR angles ≈ natal angles | around age **33** (sometimes 29) if still at birthplace | Shea PSR; Clark WSR |
| SR Sun's house | moves ≈ 3 houses **clockwise** per year; ~10 years in angular, ~10 succedent, ~10 cadent houses | Shea PSR; Clark WSR |
| SR Moon | ~19 distinct positions; repeats sign/degree area after **19 years** (Metonic) — so the SR lunation phase also repeats | Clark WSR; Bell CoL |
| SR Venus | only 8 positions; repeats every **8 years** | Clark WSR; Shea SRS |
| SR Mercury | within 28° of Sun; near natal position at ages ~13, 33, 46; retrograde about every 6th SR | Clark WSR |
| SR Jupiter | about one sign later each year (≈ 2 houses clockwise) | Clark WSR; Shea SRS |
| SR Nodes | ≈ 18–20° retrograde per year; nodal return ~5 months before the 19th birthday | Clark WSR |

(Arithmetic check: sidereal time at the Nth return advances by N × 0.2422 sidereal days mod 1; at N = 33 this is −0.0074 day ≈ −2.7° of RA → angles near natal.)

---

## 2. Precession-corrected ("precessed") returns — optional

- **Default here: tropical, non-precessed** (Shea PSR; Bell CoL; Clark WSR all use this).
- Option: precession-corrected return. Target longitude for age N:
  `λ_target = λ0 + p · (t − jd0)/365.25`, with general precession p ≈ 50.29"/year (≈1° per 71.6 years).
  The return then occurs ~20 minutes later per year of age than the tropical one: ~1 h later by age 3, ~12 h by the mid-30s, ~1 day by age 72 (Gansten APT ch.5; Bell CoL).
- Who used it: sidereal astrologers (Fagan school; Eshelman, *Interpreting Solar Returns*, cited by Bell); historically Persian/Arabic year constants were sidereal (al-Andarzaghar; possibly Māshā'allāh/Abu Ma'shar — though Abu Ma'shar's text twice endorses Ptolemy's tropical year) (Gansten APT ch.5). Giuntini (16th c.) reports some astrologers subtracting precession for revolutions.
- Against: Shea PSR/SRS — precessing a tropical chart "mixes apples and oranges"; her precessed charts "make no sense". Gansten calls the hybrid "precessed tropical" return inconsistent (the Sun then is no longer at its natal tropical degree), though he examined sidereal revolutions too.
- Because precessed and non-precessed returns differ by hours, they produce **different house placements and Moon aspects** — effectively two unrelated charts (Gansten). Never mix them; state which one you use.

---

## 3. Location: birthplace vs residence vs relocated

The return's planetary longitudes and aspects are identical worldwide; only the angles/houses change (Shea SRS).

| Option | Advocates (in library) | Rationale | Caveats |
|---|---|---|---|
| **Birthplace** | Gansten APT (recommends; no ancient/medieval author discusses location, so presumably birthplace); Bell CoL (uses birthplace, then also looks at relocated); Clark WSR (lifetime series at birthplace); Abu Ma'shar's monthly revolutions at birthplace (Dykes PN4 §9) | like a progression: fixed at birth | Shea: valid but "internalised", like a secondary progression |
| **Residence** | described by Shea SRS (secondary to actual location) | reflects where life is lived | doesn't reflect free-will travel |
| **Actual location at the return moment** | Morin (earliest known discussion, per Gansten); Shea PSR/SRS ("most accurate"); SRB ("MUST" use where you were at the return); Bell's colleague in Amsterdam | reflects choices | requires knowing where the native was |
| **Deliberate relocation ("aimed SR", RSR)** | Discepolo (VIR); Shea (as a conscious "intention"); Maciá AAA p.12 (Spanish school; finds the place with ACG/azimuth maps) | move angles to put benefics angular / malefics away from 1-6-12 (Maciá: keep planets out of the 12th, 8th and 6th, "areas… that can be related to diseases or harm to the individual", and put the Sun, Venus or Jupiter on an angle) | Shea: cannot cancel themes of transits/progressions/solar arcs; Discepolo claims the SR **outweighs** transits — direct disagreement |

Practice rule for the agent: default to **birthplace**; if the user lives elsewhere, also cast the residence/actual-location chart and report where they agree (agreement = stronger). Bell CoL: relocated charts "often carry similar" messages, adding layers. Never encourage travel to "avoid" a bad year as a guarantee; Shea: relocation only channels how issues are met. Maciá justifies the 12th/8th/6th rule as preventing "diseases or harm": do not repeat that framing, never suggest a planet in those houses threatens health, and never present a birthday trip as protection or treatment (see `medical.md` §0); if a client wants to aim a return, describe it as choosing which themes to emphasise.

---

## 4. How long an SR is "in force"

| Source | View |
|---|---|
| Classical/Abu Ma'shar | birthday to birthday; the SR also stands for the **first month** (Dykes PN4 §8–9) |
| Shea PSR | birthday to birthday with ~**3-month overlap** either side; often a triggering event ~3 months before; the month before the birthday is the transition |
| Bell CoL | may "breeze in a few weeks before"; the birthday itself can mirror the year |
| SRB | the last month "fizzles"; next SR already felt |
| Discepolo VIR | the **±20 days** around the birthday are the most eventful; denies any longer lead/lag |
| CG-SR | some astrologers think an SR acts longer than a year |
| George DM pp.17–18 | the month before the birthday is the "dark moon" (balsamic) phase of the personal year. Expect lower outward energy, introspection, dread of ageing, and disappointment around the birthday itself. Treat it as a natural release-and-renewal period, not an omen. Related "dark" times: balsamic natal/progressed phase, void Moons, lunar eclipses, the 12th house, Pluto transits, the end of any return cycle. [Mod] |

⚠ George also notes that suicides cluster in the 30 days before birthdays (her statistic, DM pp.17–18). If a client seems at risk, crisis guidance comes before any reading (`../../SKILL.md`); if they are low before their birthday, treat it as a cue for care and referral to support services.

---

## 5. Schools of interpretation

| School | Core stance | Key sources |
|---|---|---|
| **Traditional (Persian/Arabic)** | SR is not an independent horoscope; read it through the year's **time lords** (lord of the year, distributor, fardār lord). SR houses show where/with what force chronocrators act; natal rulerships carry the meanings. | Abu Ma'shar (Dykes PN4); Gansten APT ch.5, 8 |
| **French/European event style** (Volguine/Morin lineage) | Overlay SR cusps on natal houses ("superimposition"); SR ASC's natal house = main event of the year; planets in SR houses delineated as events | SRB; CG-SR "natal house brought to ASC" |
| **Modern psychological** | SR = "birth chart of the year", a script; read alone first, then against natal; predicts inner growth better than concrete events | Shea PSR; Bell CoL; Clark WSR; Shipman SRPH |
| **Aimed returns (Discepolo)** | houses dominate; aspects nearly irrelevant; avoid ASC/stellium/Sun/Mars in SR 1st-6th-12th; travel to choose angles | Discepolo VIR, JSR |

Explicit disagreements to flag:
- **Stand-alone vs dependent**: Shea — the SR can be read alone; Gansten — reading it alone yields "hit-and-miss" predictions; Bell (after Eshelman) — read it twice, alone and against the natal chart.
- **Aspects**: Discepolo — negligible, "a decimal fraction" of house positions; Bell, Clark, Shea, Gansten — aspects (esp. applying, partile, repeating) are central.
- **SR vs transits**: Discepolo — SR dominates transits; Shea — SR cannot override transits/progressions; Gansten — directions > profections > revolution > transits. Discepolo adds: transiting planets in natal houses must not be read like SR planets in SR houses; whether a transit (square or trine alike) acts well or badly is decided by the SR in force (VIR rules 21, 25).
- **Placement of wheel**: Shea puts the SR inside and natal outside to preserve SR houses; Bell warns bi-wheels hide the SR's own structure.

---

## 6. Master procedure for reading an SR

1. **Verify inputs** (§1.3 checks; birth-time accuracy is essential — Bell: SRs "turn to mush" with a wrong time). State location and precession choice.
2. **Time lords first** (traditional): profected sign & lord of the year, distributor/partner, fardār/sub-lord, ZR periods (time-lords.md). Find each one in the SR: house, angularity, dignity, applying aspects, retrograde/station.
3. **Read the SR alone** (Bell, Shea, Clark): overall pattern (shape, hemispheres, modes/elements, inner-planet retrogrades, interceptions — §8.2); ASC sign & ruler; angular planets (≤ ~8° per Bell); stelliums/emphasised houses; SR Sun's house; SR Moon (house, sign, phase, next application); tight aspects (§12.3).
4. **Read against the natal chart**: natal house of the SR ASC (and MC); natal planets on SR angles; SR planets on natal angles/planets (within 3° an SR planet acts as that natal planet's "agent" for the year — Bell CoL p.199); SR planets in the same house as natally (strong focus — Bell CoL p.199); repetitions of natal aspects and house placements (§12).
5. **Synthesis**: themes that appear in ≥2 of (time lords, SR angularity, natal-house overlay, repetition, transits/progressions) are the year's headlines (Gansten; Shea: "major SR themes will be repeated in other techniques").
6. **Timing** (§13).
7. **Phrase** psychologically and as tendencies; note the "script" (Shea): theme, subplots, task.

### 6.1 General rules for any return chart (Teal IPT pp.107, 130–133) [Mod]
- A return's potential **ripens within its own period**: a lunar return in ~28 days, an SR in a year, a Saturn return over ~29 years. Read it against the current secondary progressions; key planets are easy to misjudge without them.
- **First natal planet to rise to the return ASC** (by diurnal motion after the return moment) describes the trend for the return planet's affairs. Moon → fluctuation, travel or a move; Sun → opportunity, honour; Mercury → travel, young people, decisions and agreements; Venus → protection, benefits; Mars → new enterprise or conflict; Jupiter → benefit through people of standing; Saturn → delay or self-discipline that pays off; Uranus → an unexpected turn; Neptune → old ties dissolve, new form, confusion or dreams realised; Pluto → power, money or support issues, compulsion.
- **New Moon in the return** → something is born (often favourable). **Full Moon** → culmination, or a parting of the ways.
- A planet or angle at **0° of a cardinal sign** (Aries Point) → outside experts get involved; far-reaching events. Often triggered when the return planet transits that planet.
- The natal promise governs: an afflicted natal Mars that is afflicted again in the return magnifies conflict. Events always have a natal precedent.
- **Moving during the period**: recast the return for the new residence (not for holidays). It takes over from the date of the move; recast long returns (Jupiter, Saturn) especially (Teal p.107). Compare §3.

---

## 7. SR Ascendant, its ruler, and the SR MC

### 7.1 Weight
- SRB: the SR ASC's natal house = the arena of the **most important event** of the year; its sign = the **nature** of that event. SR ASC on natal ASC or MC (1° orb) = a significant year.
- Abu Ma'shar: SR ASC = body; its lord = soul/inner outlook; the SR ASC is a "partner" of the lord of the year and distributor. **Gansten** finds Abu Ma'shar exaggerated its importance — only reinforcing an existing chronocrator.
- Clark/Shea/Keys: SR ASC = how one approaches the year; compatibility of its element with the natal ASC shows ease/strain (Clark: "inferior function" element pairings water–air, earth–fire are the strain cases).
- SR ASC ruler: its SR house/sign/aspects = where the year's personal focus goes (Keys; CG-SR; SRB). Abu Ma'shar: its SR house shows what the native is involved in.
- **Natal ASC sign rising again** in the SR → a self-reliant year focused on one's own needs. **Natal DSC sign rising** → a year of feeling dependent on others (CG-SR p.4).
- The SR ASC and planets near it tend to show **soon after the birthday**; the conditions around the return moment can symbolise the year (Clark WSR p.7).

### 7.2 SR ASC sign — keywords (SRB event style [Trad-ish]; Shea/Keys temperament style [Mod])

| Sign | Event focus (SRB) | Temperament (Keys/CG-SR/Shea) |
|---|---|---|
| Aries | setting out on one's own, release from constraint, fresh start | energy, enterprise, impatience |
| Taurus | earnings, possessions, values; sensual pleasures | stability-seeking, slower pace |
| Gemini | relatives, siblings, neighbours, comings and goings, short trips | busy, curious, scattered |
| Cancer | family, home, parents, property, the past | emotional, private, protective |
| Leo | love, creativity, self-expression; success where Leo/Sun falls | confident, warm, wants recognition |
| Virgo | work duties, service, subordinate roles, details | practical, critical, health-conscious |
| Libra | partnerships, reconciliations, marriage, social life | diplomatic, relationship-oriented |
| Scorpio | struggle, legal complications, endings/deaths among associates (SRB) | intense, strategic, private |
| Sagittarius | expansion, long trips, projects, optimism (better after a hard year) | adventurous, freedom-seeking |
| Capricorn | career and status foregrounded; worries if Saturn afflicted | ambitious, serious, reserved |
| Aquarius | friends, groups, long-term goals; sudden reversals | detached, future-oriented |
| Pisces | wavering, confusion, circumstances > will; passive protection | sensitive, receptive, spiritual |

### 7.3 Natal house of the SR ASC (SRB; CG-SR) — 5° orb, exact cusp house dominant (SRB)

| Natal house | Focus of the year |
|---|---|
| 1 | freedom of action, personal initiative; results depend on own effort |
| 2 | income, finances, values |
| 3 | siblings, neighbours, studies, writing, short trips |
| 4 | home, residence change, parents, real estate, completion of a long matter |
| 5 | romance, children, creativity, pleasure, speculation |
| 6 | work routines, health maintenance, service (SRB: "poor for health" — reframe as care) |
| 7 | partnership/marriage or disputes, contracts, open rivals |
| 8 | shared resources, debts, inheritances, crises (SRB links it to deaths) |
| 9 | long-distance travel, higher learning, law, beliefs, foreigners |
| 10 | career and public standing; must act to reap |
| 11 | friends, groups, hopes and plans |
| 12 | withdrawal, hidden matters, institutions, ordeals (SRB/Discepolo very negative) |

### 7.4 SR MC in natal houses (SRB) — same overlay idea for career/goals
1st: freedom to direct one's life · 2nd: well/poorly paid year · 3rd: career needs travel/communication · 4th: property/parents central · 5th: creative/entertainment work · 6th: subordinate/service role · 7th: career through partners or legal matters · 8th: rewards from partners' money · 9th: career requires distant travel/education · 10th: good for profession/reputation · 11th: career via connections · 12th: professional ordeal, behind-the-scenes work.
- Clark WSR p.7: the natal house of the SR MC shows the area shaping the year's direction and goals; a natal planet on the SR MC is played out publicly. In SRs from birth to adolescence the SR MC describes **parental rules and expectations**, not a career.
- The remaining SR cusps can be overlaid the same way (full superimposition, §11.2).

---

## 8. Angular planets; overall chart pattern

### 8.1 Angular planets
- Bell CoL: planets on SR angles are "visible in the events and circumstances of the year" and describe the psychological orientation; orb **up to ~8°** (less toward the 6th/12th side), traces to 12°.
- Abu Ma'shar: planets "advancing" toward the axial degrees are strong and **public**; cadent but configured to the SR ASC = personal/inner circle; in aversion to the SR ASC = secret (Dykes PN4 §8). An infortune in the SR MC brings stalling or effort without benefit (II.23,18).
- Particularly important if the angular planet is also a time lord or natally in/aspecting the profected sign (Dykes; Gansten).
- Natal planets conjunct SR angles bring that natal planet's issues to the fore (Keys; CG-SR: e.g. natal Sun–Mars square with Sun on SR ASC and Mars on SR MC). Shea SRS p.17: a natal planet on the SR ASC shows the **underlying motivation or fear** that fuels the year (natal Pluto on the SR ASC: fear of going it alone together with a wish for independence). Read the SR inside and the natal chart outside to see it.
- **Foreground / middleground / background** (Bradley/Eshelman, sidereal school, as summarised by Bell CoL p.143). Foreground = angular houses **plus the last ~10° of the cadent house before each angle** → outer events. Middleground = ongoing conditions. Background = the end of the succedent house through most of the cadent house → muffled, internal. Bell's tropical corrective: close aspects and personal planets energise any house (the SR 8th is not weak).
- Discepolo VIR rule 18: a strong SR 10th can deliver **one decisive positive event** rather than a series.
- Sun conjunct an SR angle, or Sun–Moon hard aspect → a "big", transitional year (Keys).
- Bell on Saturn angular: "this is no ordinary time" — threshold, consequence, foundation-laying, responsibility; Jupiter angular: buoyancy, openness, room to take up space (but filtered through the natal temperament).
- Discepolo: Saturn near the MC beats Jupiter/Sun/Venus nearby; Jupiter near MC weaker than SR ASC in the 10th.

### 8.2 Overall chart pattern
Weigh these general factors only when they agree with the chart's main themes (Shea PSR p.39). Always compare them with the natal pattern: a cardinal or angular SR is more dramatic for a fixed-natured person (CG-SR p.4). Bell CoL p.198: is the SR shape similar to the natal one, wider or tighter?

| Factor | Threshold | Reading | Source |
|---|---|---|---|
| Hemisphere above (south) | 9–10 planets | external achievement, others' opinions matter, workaholism risk; most planets in the 12th → a year-long project recognised next year | Shea PSR pp.39–41 |
| Hemisphere below (north) | 9–10 planets | internal integration, withdrawal, planning | Shea PSR |
| East / west | 9–10 planets (Shea); "strong" (CG-SR, Clark) | east: self-motivated, feels in control; west: others shape the year, one acts through others, free will feels reduced | Shea; CG-SR p.5; Clark WSR pp.15–16 |
| Angular / cardinal | ~5+ planets | over-busy year, little time to plan, risk of hasty decisions | CG-SR p.4 |
| Succedent / fixed | preponderance | stable, building phase, little change, inertia | CG-SR p.4 |
| Cadent / mutable | preponderance | many small adjustments, a "preparation phase", busy without clear direction | CG-SR p.4 |
| Mode or element | 5+ = preponderance; 0–1 = lack | slow planets distort the counts, so weigh only if configurations (T-square, grand trine) stress them | Shea PSR p.53 |
| Missing element | 0 planets | tends to be projected onto partners, bosses, parents or children that year | Clark WSR p.17 |
| Shape (Jones) | — | bundle: focused, intense (risk of obsession); bowl: contained, one side feels empty; bucket: the handle planet drives or releases the year; locomotive: the leading planet initiates; seesaw: reconciling opposites; splash: scattered interests; splay: grounding disparate energies | Clark WSR pp.15–16. The engine's `chart` reports a Jones shape |
| Inner-planet retrograde | Mercury ~1 SR in 6; Venus 1 of its 8 SR positions; Mars | Mercury Rx: introspection, integrate what you already know, keep views private, good for writing. Venus Rx: inner values over outer trappings in love and money, financial caution, social withdrawal. Mars Rx: self-motivation needed, conflict-avoidance or passive aggression, spotting one self-defeating pattern (by Mars' SR house) | Shea PSR pp.31–36; Clark WSR p.17 |
| Outer-planet retrograde | ~half of all SRs | ignore (Shea). Clark: note outer planets that change direction between successive SRs | Shea PSR p.31; Clark WSR p.17 |
| Interceptions | — | accepted or necessary limits in those houses, not bad in themselves (Shea). The intercepted polarity is a quality hard to access this year; the two houses with duplicated cusps may blur together; read the rulers of the intercepted signs (Clark) | Shea PSR p.36; Clark WSR p.18 |

---

## 9. SR Sun by house; yearly cycles

- SR Sun's house = where one wants to shine, invests ego, can renew (Keys; CG-SR).
- Shea: angular-house decade = initiating/correcting through relationships; succedent decade = stabilising/consolidating; cadent decade = collecting information, reassessing. Combine with the 3-houses-clockwise annual step (§1.3).
- **Sun and Moon in the same SR house** = new beginning in that house's matters; same house but different signs = conscious and emotional needs pull apart (Shea SRS). Sun–Moon conjunct in one sign: the sense of newness grows the closer they are; for an adult the new experience may come through **career** whatever the house (Shea PSR p.182).
- **SR solar eclipse** (a solar eclipse within hours of the return; typically once per 19-year span, then recurring every 19 years): a year of major change, usually a new career initiative or push for advancement whatever the house. Most people judged it positive in hindsight. An SR lunar eclipse is weaker and more varied (Shea PSR pp.182–183). See also `eclipses.md`.
- **Happy years**: in Bell's informal survey, years people remembered as especially happy often had the **Sun, Jupiter or Venus in the SR 4th**, a "homecoming" to where one belongs (Merriman: house of the "true self"). The Sun there also shows the truth about oneself, not always pleasant. Saturn or Mars in the SR 4th asks what keeps one from feeling at home: check foundations; with support it can also be land, building, or the start of a long enterprise (Bell CoL pp.143–144).
- Discepolo: Sun in SR 1st, 6th or 12th = difficult year (flagged §14).
- Event-style Sun meanings in §16.

---

## 10. SR Moon

| Factor | Reading | Source |
|---|---|---|
| House | where the heart is; emotional investment, ups and downs; where one needs nurture | Keys; SR-Moon; Clark WSR |
| Angularity | angular = instinctive, reactive, close to events; succedent = steadier, can step back; cadent = adapting/preparing, less onslaught | SR-Moon |
| Sign mode | cardinal = active reactions; fixed = emotional resilience; mutable = adjustment | SR-Moon |
| Sign (examples) | Leo "one of the most favourable" (cheer, romance); Pisces endings/sensitivity; Cancer family, sometimes a birth; Capricorn work focus, emotional reserve | SR-Moon |
| Aspects | outer-planet hard aspects challenge routines/security; Sun–Moon hard aspects = major year | Clark WSR; Keys |
| Hard aspects by planet | Mercury: busy, expressive, travel, some publicity, nervousness · Venus: strong desires, sociability; often in years of pregnancy · Mars: confrontations, emotional impulsiveness · **Jupiter: the Moon aspect most often active in years when things come to people** (money, gifts, rewards), with an upbeat mood · Saturn: need for security, heavier duties, withdrawn feelings · Uranus: risk-taking, surprises · Neptune: vague moods, feeling deceived or neglected, domestic confusion · Pluto: intense feelings, routines broken (crisis possible, not a given). All are **stronger if the Moon is angular** | CG-SR p.28 |
| Next application | the planet she next joins (in her sign) shows where "management" goes; void → lord of her sign | Abu Ma'shar (Dykes PN4 §10) |
| 19-year cycle | compare with SRs 19 and 38 years earlier — themes resurface | Clark WSR; Bell CoL |
| Element sequence | Moon moves ~a trine per year through the elements (2–3 SRs per element); element change = new emotional chapter | Clark WSR |
| Lunation phase | repeats on the 19-year cycle; new = beginnings; crescent = shedding the past; first quarter = act/risk; gibbous = prepare/refine; full = culmination/clarity in relationships; disseminating = share; last quarter = reorient; balsamic = endings, gestation | Clark WSR; Bell CoL (new-Moon SRs often precede new chapters) |
| Natal house of SR Moon | an area for reflection this year | Clark WSR |

---

## 11. Planets in SR houses & SR houses overlaid on natal houses

### 11.1 Planets in SR houses
- Primary interpretive unit for Shea, Shipman, SRB, Discepolo. Shea: interpret like a natal placement but compressed in time — what is a slow tendency natally becomes a theme of the year; better predictor of inner motive than of exact events.
- Outer planets' **signs** are collective (everyone's SR has them) — only their **houses** personalise (Clark WSR).
- Gansten/Abu Ma'shar: judge SR planets by **SR house**, meanings carried from **natal** rulership. Example: Venus (natal ruler of 2nd and 7th) with the time lord in the SR 11th → relationship through friends and/or gains.
- Planets changing house between natal and SR show how the natal topic is routed this year (Morin, Abu Ma'shar VI.5 via Dykes): natal 2nd-house planet in SR 5th → money tied to children/pleasures this year.

### 11.2 SR houses overlaid on natal houses ("superimposition", SRB)
```
for each SR cusp k (1..12):
    natal_house = house of the natal chart containing SR cusp k (allow 5° orb;
                  if within 5° of a natal cusp, consider both, exact one dominant)
    meaning = topic(SR house k) expressed through topic(natal_house)
```
- SR k in natal k ("annual 2nd in natal 2nd") = natal promise of that house emphasised (good or bad).
- This full-cusp overlay is a European/Discepolo-school technique; weight it below the SR ASC and MC overlays. The *Solar Return Report* (SR Report) delineates all twelve: SR 2nd in natal 7th = earnings depend on the partner, contracts or legal outcomes; SR 7th in natal 1st = others' affairs land on the native personally, a relationship-centred year. Kacy (LR-kd pp.28–29) uses the same overlay for lunar returns (§17.2).
- Selected SRB overlays: annual 2nd in natal 7th = income through partner; annual 2nd in natal 8th (with malefics) = job/income loss risk; annual 4th in natal 1st = home/family matters personal; annual 5th in natal 1st = romance, sometimes pregnancy; annual 6th in natal 1st = little freedom, duties; annual 7th in natal 5th = question of formalising a relationship; annual 9th in natal 10th = promotion, honours via learning; annual 11th in natal 3rd = reconciliations with siblings/friends.
- Abu Ma'shar's caution: don't cross-connect house schemes ad hoc (lord of natal 2nd squaring lord of SR 9th) — stay within one scheme (Dykes PN4 §5).

---

## 12. Repetition; aspects; orbs

### 12.1 Repetition (strongest SR principle across schools)
Gansten APT ch.5 (after Abu Ma'shar):
1. **House repetition**: a time lord (or planet configured with one) rules/occupies a natal house and occupies the **same** house in the SR → that house's matters manifest strongly (Venus ruling natal 5th in SR 5th → child possible, age permitting).
2. **Planetary return in the SR**: planet back in its natal **sign < bound < degree** (each stronger) → natal significations reactivated, *if* it is a chronocrator; weaker if its SR house disagrees with its natal house. Abu Ma'shar's intensity scale (Dykes PN4 V.1, Fig. 83):

   | SR planet relative to a natal position (its own or another planet's) | Effect |
   |---|---|
   | on the natal degree, or anywhere in the same **bound** | complete |
   | outside the bound but within "half its body" (the moiety) | less |
   | beyond the moiety, applying | less still |
   | beyond the moiety, separating | faint, "only in the mind": thoughts, regret |

   Persian orbs as printed by Dykes ("on each side"): Sun 15°, Moon 12°, Saturn 9°, Jupiter 9°, Mars 8°, Venus 7°, Mercury 7°. The text's "half its body" suggests a moiety of half these values; Dykes' figure labels them per side. State which you use. A planet on **its own** natal place renews the natal promise, good and bad. An SR planet on **another** natal planet: judge by their natal relationship and by nature. Fortune on fortune = good; fortune on infortune = repairs it; infortune on fortune = undermines it; infortune on infortune = excess of harm. Abu Ma'shar's third method (derived domiciles) is called "probably bogus" by Dykes (V.2 comment); skip it. Example (V.2): Saturn back on its natal place at the SR, well placed in both charts → a move to a better status. The SR angle shows the source: MC = authorities or employer; 7th = partners or disputes; 4th = family, fathers; ASC = own effort.
   SRB (chunk 4): a planet back in its **natal sign** is read like its natal house placement.
3. A promissor returning to the bound it occupied when a past event happened → repetition of the event.
4. **Repeating configuration**: two planets configured natally and again in the SR (same > similar > dissimilar aspect type) → natal promise activated; Abu Ma'shar: repeating configuration = old cause; SR-only configuration = recent cause; neither = cause unknown.
5. SR planet on the natal degree of a chronocrator (or vice versa) colours its results.
Bell CoL: a natal square repeating as an SR trine can free a blocked pattern — or let two difficult planets act unchecked; Clark/Bell: repeating natal aspects are a priority. Bell CoL p.199: a transformed repeat (natal Saturn opposite Venus → SR conjunction) unfolds the natal pattern; an **identical** repeat can mark "a year of destiny".
**Outer-planet transits to the Sun repeat across SRs** (orb 6°): Uranus ☌ Sun can appear in up to **4** consecutive SRs, Neptune or Pluto ☌ Sun in up to **7**. One SR showing it is one year of a longer process; the SR houses of the Sun and the transiting planet show which area is being worked on that year (Clark WSR pp.9–10).
SRB/Keys: natal planets brought to SR angles activate natal issues.

### 12.2 Aspects in the SR
- Applying/partile aspects = early or certain events; separating = past, separation, or plans falling through; aspects broken by retrogradation/sign change may reverse (Gansten APT ch.5, 9).
- Translation/collection of light, reception, prohibition apply as in horary (Gansten).
- Clark WSR orbs (tighter than natal): conjunction 6°, opposition 6°, square 5°, trine 4°, sextile 3°.
- SRB orbs (chunk 35): count **applying** conjunctions and oppositions only: 8° when the Sun or Moon is involved, 6° otherwise. Separating aspects describe something before the return and count little. Usually ≤ 3 conjunctions form, and the **conjunction is the strongest SR aspect**. Major aspects produce events; minor ones (except the quincunx) act mainly psychologically (chunk 3). SR planet-to-planet aspects outweigh SR-to-natal ones, which matter mainly for Venus, Jupiter, Mars and Saturn.
- **Critical degrees** (CG-SR p.1; Keys): SR planets or points at **0° or 29°** of any sign mark significant events tied to that planet and the house it rules. The classic "critical degrees" are secondary. Single-author heuristic.
- **Relationship signatures** (CG-SR p.4, author's observation): before meeting a significant other, the author often saw SR Venus tightly conjunct the SR Node or tightly square the nodal axis, and the SR Vertex tightly conjunct the natal Vertex. Aspects override placement: SR Venus on the ASC squared by Saturn from the IC can mean a reclusive, romance-poor year.
- Bell: SR trines give a smooth path, grand trines "lift-off" (or excess of one element).
- Discepolo: aspects nearly irrelevant (minority view; flag).
- Collective outer-planet aspects appear in everyone's SR for months — personal only when tied to angles/personal planets (Clark WSR; Shea PSR).

### 12.3 SR aspect cookbook (event/pop level; soften health and violence wording)
**SR Sun aspects** (CG-SR pp.15–25, from a computer "Solar Return Report"; [Mod, pop-level]):

| Sun + | Conjunction | Square / opposition | Trine / sextile |
|---|---|---|---|
| Moon | intense new-Moon year: new starts and initiatives, heightened sensitivity | tension at home, friction with mother or female relatives | vitality, support from family and friends, changes go smoothly |
| Mercury | ≤3°: impatience, rigid opinions, ill-judged short trips; >3°: clear thinking, correspondence and trips go well | cannot form | cannot form |
| Venus | sociable, pleasure, care for looks; watch overspending | cannot form | sextile: pleasant year, helpful friends, busy social life |
| Mars | excellent for starting bold projects; restless energy needs an outlet | rashness, anger, impatience; sport helps | high energy, goals reached |
| Jupiter | happy, growth year, a touch of luck | over-reaching, exaggerated enthusiasm | favourable, lucky, problems resolve easily |
| Saturn | weight of duties, must get organised and realistic | obstacles, feeling choked by duties | life put in order, effort rewarded |
| Uranus | urge for change and freedom, new projects | restless, abrupt, stress | creativity, new or unusual interests |
| Neptune | heightened perception and intuition | idealism → being deceived, carelessness with valuables | keen perception, idealism, spiritual study |
| Pluto | profound inner change; repressed feelings surface | power struggles, inner conflicts, transformation | deep study, freeing changes |
| ASC | energy, confidence, quick recovery | energy misused, clashes of will | well-being, good relationships |
| MC | ambition, career push; superiors decisive | professional obstacles, extra effort | progress and professional success |

**SR conjunctions** (SRB chunks 35–38, event style; a selection):
- Sun–Moon: an important event; destiny-shaping if the conjunction is also natal; the **sign** is key.
- Sun–Saturn: worry, isolation, separation from or concern for a male relative. Health only if in, or ruling, the 6th or 12th. Favourable only with a natal Capricorn ASC and no hard natal Sun–Saturn aspect.
- Sun–Uranus: a sudden reversal in its house; good only if the natal Sun–Uranus is soft. Mercury–Uranus in the 10th: a sudden new professional direction.
- Moon–Jupiter: gains, gifts, material benefit. Moon–Venus: pleasure, sometimes pregnancy (personal life, not career).
- Mercury–Mars: errors and carelessness. Mercury–Jupiter: good judgement, business, earnings.
- Venus–Mars: upsets the love life **more than the opposition**, especially in the 1st, 3rd, 5th or 8th.
- Venus–Neptune: depends on the natal Venus–Neptune aspect. Soft → inspiration and luck; hard → deception and disillusion in love.
- Venus–Jupiter: prosperity, ease, pleasant holidays.
- Mars–Jupiter: a big, bold undertaking; success, or a risky one with consequences unseen. Mars–Neptune: wasted energy, unfinished projects, snags in joint ventures.
- Jupiter–Saturn: stabilises that house for the year and beyond; consolidates the career if either rules the natal or SR 10th. Jupiter–Uranus: a new direction lasting years.
- SRB's harsher entries (report as SRB's, with §19): **Sun–Mars** "violence or brutality by you or that you will suffer" (you commit it if on the ASC or MC); with a poor natal Sun–Mars or a Scorpio SR ASC, fights or wounds; "often seen in years of separation or divorce or suicide attempts". **Sun–Jupiter** afflicted by Mars: poor for health (circulation, abscesses, blood poisoning). **Moon–Mars**: excess and recklessness, worse if either rules the ASC. **Moon–Uranus**: "often seen in years of accidents or operations". **Mercury–Mars** in the 6th: cuts, burns, wounds of the arms, hands and chest; "if very afflicted can cause surgery". **Venus–Neptune** with a hard natal aspect: betrayal, fraud, "nervous depression", collapse. **Mars–Saturn**: in the 6th or 12th "a battle for health"; sometimes tooth extractions or bone operations. **Mars–Uranus**: "a sudden accident or occurrence" (self-caused if on the ASC or either rules it).

---

## 13. Timing events within the SR year

| Method | How | Source |
|---|---|---|
| Distance to perfection | close/partile applying aspects → early; wide, cross-sign or station-dependent → late | Gansten APT ch.9 |
| **Degree for a month** | orb in degrees of an applying SR aspect ≈ months after the SR; or move every SR planet 1°/month; Moon: ⅟₁₂ of its daily motion per month (≈1°/month) | Bell CoL (Martha Stewart example); Shea PSR p.593 (same Moon rate; aspects to SR planets and angles show more than aspects to natal ones) |
| Progressed SR ASC ("lesser condition") | SR ASC + 0°59'08"/day (360°/yr); contacts time events | SRB (0°59'10.7"); ʿUmar/Abu Ma'shar via Gansten |
| Progressed SR Moon | interpolate between this SR Moon and next SR Moon (120–140° per year ≈ 10–11½°/month). **This rate is ~10× Shea's/Bell's** — they are two different techniques; state which. SRB's monthly key by sign: Taurus/Cancer/Virgo favourable for that house's matters; Gemini change or trips; Libra social, risk of disorder; Scorpio troubled; Sagittarius activity, trips; Capricorn sluggish; Pisces plans, unstable gains; Aquarius follows the house's SR condition | SRB (chunks 43–44). Not in the engine |
| Transiting Sun through SR houses / aspects to SR points | conjunction starts, square struggles, opposition culminates or ends, etc. | SRB |
| Which transits to use as timers | only the Sun (at most Mercury, Venus, Mars) — **not** the outer planets; exception: if Mars or Jupiter turns retrograde after the birthday, its return over its own SR position can release the year's events | SRB (chunk 40) |
| **Slow transits over SR angles and cusps** | Jupiter, Saturn and the outer planets crossing an SR angle coincide with events (Saturn over the SR ASC on the last day of a job; Jupiter over the natal ASC, then the SR ASC: met, then married). A planet that stations short of the angle → the matter stays in planning or is a near miss. Usable for rectification. Crossings of other SR cusps add the next house's meaning | Shea PSR pp.593–595; Shea SRS p.21 — **disagrees with SRB's "no outer planets"** |
| Retrograde re-crossing | a planet retrograde at the return, or turning retrograde soon after, re-crosses its return degree; events surface on those dates | Teal IPT p.133; Shea PSR p.595 |
| Cusp proximity | SR planet just **inside** a house, on the cusp → something that happened just before the return; 1–2° **before** a cusp → something soon after | Shea PSR pp.594–595 |
| Reverse SR timing | run the **next** SR's Moon backwards ~1°/month (and its slow planets' cusp crossings) for the 2–3 months before the birthday | Shea PSR pp.601–602 |
| Planets moving through the year | each sign/house an SR planet enters during the year is activated. Yearly reach: Saturn ≤ ~13°; Jupiter up to the 3rd sign; Mars up to the 10th sign; Venus up to 16 signs; Mercury 13; Moon 13–14 signs per solar month; Nodes ~20°. A second pass need not repeat the first result (its configurations differ). Judge the moving planet from the natal ASC, the profected sign and the SR ASC | Dykes PN4 VII.1 |
| Angular clusters | near ASC → first quarter; MC → mid-year; DSC → second half; IC → last quarter | SRB |
| House-type emphasis | strong angular emphasis → months 1–4 most active; succedent → months 5–8; cadent → months 9–12. **Disagrees with SRB's angle-by-angle scheme**; both are single-author heuristics | CG-SR pp.4–5 |
| Early manifestation | the SR ASC and planets near it tend to show soon after the birthday; note the mood and events around the local time of the return, which can symbolise the year's complex | Clark WSR p.7 |
| Repeat in transit | an SR configuration tends to manifest when the same two planets aspect again in transit | Abu Ma'shar via Gansten |
| Stations | stations of time lords (or planets configured with them) mark turning points | Gansten APT ch.9 |
| Monthly profections / revolutions; Valens' prospering months | see time-lords.md §4 | Gansten; Dykes; Valens V.4 |
| Lunar returns | date events inside the SR (subordinate to it) | Discepolo VIR (LR rule 4) |

**Correction (this revision):** an earlier version said Rushman progresses SR house cusps. Rushman APA ch.5 (pp.149–152) progresses the **natal** house cusps (all twelve, Placidus, by secondary progression). She adds in one sentence that she also moves the cusps of solar returns, event charts and horaries. Low weight for SRs; the technique belongs to progressions.

---

## 14. Discepolo's "very important rules" (aimed-SR school) — summarised, flagged

Origin: Ciro Discepolo's school ("Active Astrology", relocated/aimed SR). [Mod, event-predictive, fatalistic tone]
- Most weight: (a) natal house of SR ASC, (b) SR house of a stellium, (c) SR Sun's house, (d) SR houses of malefics esp. Mars; then other house positions. Aspects/retrogradation ≈ negligible.
- "Dangerous" houses: **1st, 6th, 12th** for SR ASC, stellium (≥3), Sun or Mars — "difficult year"; stellium in 8th equally bad; keep sensitive points ≥ 2.5° from these cusps (test −15 min birth time). A stellium split across the 12th and 1st (e.g. Jupiter in the 12th, Venus and Mercury in the 1st) counts as a 12th-house stellium (rule 31).
- Health-protective configurations: **Jupiter and Venus in the SR 6th**, or Jupiter and Venus in the SR 1st/12th close to the ASC; the latter is "inconvenient for love life" (JSR).
- Rankings (JSR): Jupiter **exactly conjunct the SR MC** = his best single SR placement. Jupiter in the SR 10th is weaker than the SR ASC in the natal 10th, but has no contraindications and its results tend to last.
- Realism clause (JSR, Jupiter in 5th): a good indicator delivers only where objective preconditions exist (circumstances, the natal promise).
- 7th = legal friction/conflict; 2nd/8th = money outflow; **11th = bereavement** (more than 8th); 3rd/9th = accidents.
- Jupiter in SR 2nd/7th/8th = "bistable oscillator" — reverses the prior situation (calm → storm, war → peace) (Discepolo JSR).
- SR ASC in natal 10th = strongly positive, unless hard outer-planet transits to angles/lights coincide.
- Saturn prevails over nearby Jupiter/Venus/Sun.
- ±20 days around the birthday = key period.
⚠ Flags: (1) contradicts most other sources on aspects and on SR-vs-transit priority; (2) includes medical directives (avoid surgery/tests around birthdays) — **do not relay as advice**; (3) its death/accident attributions are reported as this school's claims (§19); (4) treat as one school's empirical claims.

---

## 15. Traditional approach: profection + SR (Abu Ma'shar; Gansten; George)

Workflow (details of time lords in time-lords.md §10):
1. Cast SR (birthplace, per Gansten).
2. Identify **chronocrators**: lord of the year (profected ASC), distributor & partner (directed ASC through bounds), fardār lord/sub-lord; optionally lord of SR ASC (low per Gansten).
3. Two ways in (Gansten APT ch.5):
   - **Open question** ("what happens this year?"): study the chronocrators and planets configured with them — nature, dignity, rulerships, SR house.
   - **Topical question** ("child? job? money?"): find the natal significators of the topic; are they chronocrators or configured with chronocrators? Are planets in the topic's SR house configured with chronocrators or aspecting the current bound? Unactivated topics → little change.
4. **SR house of a chronocrator** = force: angular (esp. 1st/10th) manifests easily; cadent (6th/12th) little power — always within natal limits (Gansten: Jupiter, ruler of natal 2nd, directed by trine and unafflicted in SR 1st or 11th → financial improvement; in SR 6th/12th → little).
5. **Natal vs SR condition**: better in SR → temporary improvement; worse → temporary deterioration (Abu Ma'shar; Tājika reading of "first/last six months" rejected as too rigid by Gansten).
6. **Sign of the year in the SR**: SR planets in/aspecting it (incidental); natal planets in it (fundamental). Some texts (Arabic Dorotheus) say a natal planet in the profected sign fully delivers only if also present in or aspecting that sign at the SR (Gansten).
7. **SR ASC falling on the sign of the year or on the lord of the year** = direct expression (Dykes PN4 §8).
7a. **Test the lord of the year in the SR** (George AAS pp.211–215, after Hephaistio's "mixture, position and phase"). Good signs: its SR sign gives it dignity; it falls in an angular or succedent, good **natal** house; it can **witness (aspect by sign) both the profected house and its own natal position**; it is direct and out of the beams; benefics in good condition configure it. The reverse (fall or detriment, cadent or bad house, unable to witness either place, retrograde, under the beams, malefics) → a problematic or uneventful year. If its **SR condition is worse than its natal condition**, the year underperforms the natal baseline for its topics. Also check the SR ASC lord: its natal house, and whether it aspects the lord of the year or is in aversion to it, natally and in the SR. George's example: a 7th-house year with lord Mercury retrograde in detriment in the SR, in aversion to the SR ASC lord → a relationship began within a week of the birthday and ended by spring. Abu Ma'shar's fuller tests (reception, visibility, same house in both charts): time-lords.md §3.5. Dorotheus' protection of the sign of the year: time-lords.md §3.6.
8. **Governor** sign/planet across indicators (Dykes).
9. Timing: transits/stations of chronocrators; transits through the bound of the directed ASC and through the profected sign (Gansten ch.9 examples).
Gansten's examples (tropical-sidereal question aside) include a death read from the hyleg's directions with the revolution (ch.8; `longevity.md` §5.3).

---

## 16. Cookbook: planets in SR houses

Compact syntheses. **E** = event-style tendencies (SRB; Discepolo JSR; MercSR) [Trad-ish/Mod-event]; **P** = psychological/developmental (Shea PSR; Shipman SRPH; Bell CoL) [Mod]. Always modify by sign, aspects, natal promise, and whether the planet is a time lord. Dignified/well-aspected → constructive; afflicted → difficult version.

### Sun

| H | E | P |
|---|---|---|
| 1 | independence, recognition; Leo-ruled house highlighted | personal "sunrise", fresh start, identity/appearance renewal, CV/self-definition (Shipman) |
| 2 | earnings easier, business luck (if unafflicted) | self-worth tied to earning; values clarified |
| 3 | siblings/cousins favoured; applications, studies | communication, learning, local networks |
| 4 | home/property; colours last third of year (SRB) | roots, family, private foundations |
| 5 | pleasure, romance, children, creative success | self-expression, play, heart's desires |
| 6 | strain on health/work; hasty career moves if afflicted by Mars | duties, routines, health habits, being useful |
| 7 | spouse/partner prominent; strong opponents in disputes | year defined through others, contracts |
| 8 | crises around shared money/debts; favourable aspects → investments, settlements (SRB: "a death") | transformation, intimacy, others' resources |
| 9 | ambition, travel, study, law favoured | widening horizons, beliefs |
| 10 | professional success, reputation, promotion | public role, achievement year |
| 11 | wishes fulfilled, important friend | groups, future goals |
| 12 | hidden matters surface; rest/treatment, retreat | behind-the-scenes year, introspection (Discepolo: "difficult") |

### Moon

| H | E | P |
|---|---|---|
| 1 | changeable, women prominent; sensitivity | feelings on the sleeve, impressionable, need detachment |
| 2 | money fluctuates; theft/loss if afflicted | security tied to possessions; fear of lack |
| 3 | short trips, local relations, gossip if afflicted | busy, voicing or rationalising feelings |
| 4 | changes in family/home, moving (blocked if fixed sign + Saturn) | heart in the home, nostalgia |
| 5 | love-life changes, possible pregnancy | need for play/romance, emotional creativity |
| 6 | health/work sensitivity | emotional investment in routines, service |
| 7 | partner's mood shapes the year; women help or hinder | emotionally tied up in relationships |
| 8 | joint finances, debts, partner's money changes | intensity, sexuality, dependence/support issues (SR-Moon); entanglement with someone who needs help or hides a dark side, or a bond with a woman (possibly deceased) tied to shared money (Shea SRS pp.22–24) |
| 9 | trips with family, intuition, study | restlessness, meaning-seeking |
| 10 | popularity, public changes; marriage if Moon rules 7th | public exposure of feelings, career focus |
| 11 | changing plans; women friends | belonging, group feelings |
| 12 | worries from women, hidden opposition; avoid launching a business (SRB) | retreat, inner work, fatigue |

### Mercury

| H | E | P |
|---|---|---|
| 1 | mental activity, students/writers favoured (Mercury's joy) | eloquent, curious, talk-too-much risk (MercSR) |
| 2 | money via Mercurial work; spending flux; theft risk if afflicted by malefics | reassessing money management |
| 3 | business trips, contracts, courses | communication intensifies; watch documents/traffic (MercSR) |
| 4 | family discussions, disagreements; moves with Moon/Jupiter contact | learning exchanges at home, relatives visiting |
| 5 | intellectual pleasures, technical study | love filtered through reason |
| 6 | overwork, nervous strain | organising routines, work skills |
| 7 | proposals, contracts; misunderstandings if afflicted | negotiation, dialogue with partner |
| 8 | investment changes, paperwork after a loss | research, probing |
| 9 | journalism, publishing, business travel | study, philosophy, foreign contacts |
| 10 | reputation for competence; hasty decisions if hit by Mars/Uranus/Pluto | career communications, visibility |
| 11 | friends/clients increase | networking, ideas shared in groups |
| 12 | abstract/secret work | private study, worry, journaling |

### Venus

| H | E | P |
|---|---|---|
| 1 | charm, pleasure, appearance improves | wish to be liked; self-care, new look |
| 2 | finances favoured (esp. Taurus/Libra/Pisces); extravagance if afflicted | valuing what one has |
| 3 | pleasant contacts; good for writers/teachers | harmonious communication, siblings |
| 4 | beautifying home, help from parents | domestic harmony |
| 5 | love life, pleasure, often a birth year; speculation luck if linked to 2nd/8th | romance, creativity |
| 6 | pleasant work climate | balance in routines |
| 7 | marriage/partnership (delayed if Venus retrograde, SRB) | relationship focus |
| 8 | favourable settlements, investments (less so in Scorpio) | intimacy, shared resources |
| 9 | pleasure trips | love of learning, foreign attractions |
| 10 | career via charm, arts, women | public favour |
| 11 | wishes met, helpful female friend | social pleasure |
| 12 | secret affection, hidden feelings; protection from intrigue if well placed | private love, compassion, art |

SR Venus by **sign** (SR-Venus-tr, Turkish blog; [pop-level, low weight]) gives the year's love tone and money source. Aries: fast starts, chasing, quick money from initiative. Taurus: stability tested, steady income. Gemini: two people or two incomes; money from writing, teaching, trade. Sagittarius: a distant or culturally different partner; money via languages or university. Capricorn: a serious, mature partner; slow, steady money. Aquarius: meeting through groups or social media; friend and lover lines blur. Pisces: idealisation, secrecy, sacrifice. Rules of thumb: SR Venus at 28–29° = an ending; 0–2° = a beginning; in a mutable sign = two people in mind.

### Mars

| H | E | P |
|---|---|---|
| 1 | burst of initiative; irritability, haste; accident-proneness (Discepolo "dangerous") | assertion, independence drive |
| 2 | impulsive spending, money conflicts | fighting for security, earning hard |
| 3 | sharp words, travel care (driving) | mental energy, debates |
| 4 | domestic friction, renovations, property disputes | anger at home, rebuilding foundations |
| 5 | risky speculation; heated romance | competitive play, sexual energy |
| 6 | overwork, work conflicts; injury risk (Discepolo "dangerous") | push for efficiency, fitness |
| 7 | arguments, legal actions, rival | confrontation in partnerships |
| 8 | partner's spending, debts | power struggles over shared resources |
| 9 | travel hazards, ideological fights | crusading beliefs |
| 10 | professional battles, risky moves | ambition, drive for achievement |
| 11 | friction with friends, overreaching plans | activism, group conflicts |
| 12 | "worst place" (SRB, Discepolo): hidden opposition, exhaustion | suppressed anger; work on it privately |

### Jupiter (Discepolo JSR distinctive; SRB)

| H | E | P |
|---|---|---|
| 1 | recovery after a bad year, optimism; weight gain; over-trust → naivety, **risk of being swindled**; very close to the ASC = an "antidepressant" after a bad year (Discepolo JSR) | expansion of confidence |
| 2 | more money moving — in **or out** (Discepolo "bistable"); SRB: income and expenses up; retrograde → profit not realised. **Which way?** (JSR) Outflow is near-certain if the same SR also stresses the 12th, 1st or 6th, or for traders with transiting Saturn in their natal 2nd/8th. With SR 4th-house emphasis, buying or renovating property → drain; selling → large inflow. The natal money promise sets the ceiling. Discepolo's 2nd is also **image and visibility**: appearing in media or photos, interest in photography, graphics or theatre, buying cameras or screens, a new look (diet, dental work, hairstyle) | generosity, values expand |
| 3 | new vehicle, travel, studies; providential escapes (with Uranus/Neptune) | learning, communication growth |
| 4 | property advantages, moves, renovations; better late in year (SRB); a good year for the parents, especially the father (JSR) | family growth |
| 5 | new love, children, creativity — only where the preconditions exist (JSR) | joy, play |
| 6 | easier work, good co-workers; excess if afflicted; with Venus, among the most health-protective SR placements (JSR) | improving routines |
| 7 | resolves marital/legal problems (Discepolo: reverses prior state — **ask about the current situation first**: troubled → reconciliation or a favourable verdict; calm → possible quarrels or litigation). The partner stands out (recovery, promotion). Shea SRS: "ask and you shall receive" — benefit through another's generosity | growth through partner |
| 8 | gifts, settlements, cooperation (Discepolo: can reverse); loans or financing easily obtained but hard to repay later ("deceptive" benefit); better sex life or a new affair (JSR) | shared abundance |
| 9 | long journeys, foreign benefits, study | worldview expands |
| 10 | fortunate career event; broadly "growth and emancipation", often irreversible: learning to drive or swim, finishing a degree, overcoming a phobia (JSR). **Exactly on the SR MC = Discepolo's best SR placement**; can show the mother doing well | recognition |
| 11 | help from influential friends (officials, judges, doctors, specialists); only "a rung below" Jupiter in the 7th (JSR); Discepolo: "possible benefits from a death. You easily overcome a risk of death for yourself or a beloved one" | social expansion |
| 12 | "guardian angel": recovery from crises (Discepolo calls it perhaps the best placement) | faith, inner support (Shea) |

### Saturn

| H | E | P |
|---|---|---|
| 1 | effort, fatigue, struggle; result depends on whole SR | "no ordinary time": maturity, separating from old identity (Bell) |
| 2 | money worries, delays; thrift | building security slowly; choosing to live on less to save for a major purchase (Shea SRS p.22) |
| 3 | delays in travel/paperwork, heavy study | serious thinking, discipline in learning |
| 4 | responsibilities at home/parents (Shea: grown child returns, aging parent) | building foundations; Saturn, Uranus or Neptune here → restlessness, "not feeling at home when at home", difficult domestic changes (Shea SRS p.22) |
| 5 | reduced pleasure, caution in romance/speculation | commitment in love, structured creativity |
| 6 | strain on health/work (care needed) | discipline in routines |
| 7 | partnership delays/tests, legal matters drag | defining commitments |
| 8 | debts, financial caution | facing fears, restructuring obligations |
| 9 | travel obstacles; deep study rewarded | philosophy matured |
| 10 | hindered promotion or hard-won stability | authority, accountability (Bell) |
| 11 | delayed hopes, fewer friends | redefining goals (Shea example) |
| 12 | need for rest/treatment; chronic matters (SRB: fatalistic) | solitude, inner discipline |

### Uranus

| H | E | P |
|---|---|---|
| 1 | sudden new interests; impulsive risks | break with old self-image |
| 2 | sudden gains/losses, income instability | new values, unusual earning |
| 3 | disrupted contracts/travel; science/astrology study | new ideas, restless mind |
| 4 | sudden domestic change, move | freedom vs roots |
| 5 | sudden romances, unexpected pregnancy themes | experimental creativity |
| 6 | unusual health issues, unorthodox remedies; job changes | changing routines |
| 7 | sudden partner complications or separations; surprise outcomes in disputes | need space in relationships |
| 8 | unexpected financial news | sudden transformations |
| 9 | change of opinion, air travel, in-law changes | ideological awakening |
| 10 | unexpected career change; external events affect job | career independence |
| 11 | new important acquaintances, plan changes | new networks |
| 12 | intrigues, unexpected opposition | sudden insights from the unconscious |

### Neptune

| H | E | P |
|---|---|---|
| 1 | illusions, hard-to-realise plans | sensitivity, image blurring; low expression: playing a role, deception about one's identity (Shea SRS p.23) |
| 2 | income insecurity; risk of fraud | idealism vs money |
| 3 | misunderstandings, lost mail, deceptive news | imaginative thinking |
| 4 | home instability, water issues (Shipman: "water in the home") | longing for sanctuary |
| 5 | idealised love, worries about children | romantic idealism, art |
| 6 | diet/nervous issues; workplace confusion | service, healing work |
| 7 | disillusion or deceit in partnership | idealising the partner |
| 8 | murky finances; vigilance with shared money | psychic/sexual merging |
| 9 | travel by water, spiritual seeking | mysticism |
| 10 | unstable career, image risks | inspired vocation |
| 11 | unreliable friends, unrealised plans | idealistic groups |
| 12 | secrets surface, fatigue; good for spiritual practice | retreat, dreams |

### Pluto

| H | E | P |
|---|---|---|
| 1 | turning point, new path | intense self-transformation |
| 2 | earnings potential exaggerated; surprises | power and resources |
| 3 | changes among close contacts; practical problem-solving | probing mind |
| 4 | family misunderstandings, withdrawal; home projects | deep roots work; difficult move (Shea example) |
| 5 | instability in love life | intense passions |
| 6 | exaggerated health fears; recovery if well aspected | overhaul of routines |
| 7 | unexpected reunions or brief complications | power dynamics with others (Silva Mari: transformation through relationships) |
| 8 | worries over debts; finances beyond control | regeneration |
| 9 | intellectual effort, desire to escape via travel | beliefs transformed |
| 10 | great activity, ambition | power in career |
| 11 | plans depend on fortunate circumstances | group power |
| 12 | preoccupation with hidden matters; projecting problems onto others (Shea) | shadow work |

---

## 17. Lunar returns (LR)

### 17.1 Computation
- Moment the transiting Moon's tropical longitude = natal Moon longitude. Same Newton iteration as §1.2 with speed ≈ 13.18°/day (11.8–15.4). Period ≈ 27.32 days → **13 or 14 LRs per SR year** (Discepolo speaks of "12–13").
- Location: same debate as the SR. Kacy (LR-kd): LRs are location-dependent — pre-computed annual LRs become wrong if the person travels; calculate from the current SR forward. Silva Mari PA: calculate for the birthplace. Discepolo: LRs can be "aimed" by brief relocation (1 minute at the return location suffices in his view; ±1 h if birth time uncertain).
- Precessed LRs exist in sidereal practice; not used here.

### 17.2 Interpretation hierarchy
1. **LR is subordinate to the SR**: it modulates, never subverts, the current SR (Discepolo VIR LR rules 1–3, 9–10, 16); Abu Ma'shar's analogous principle: monthly charts express what is in the SR (Dykes PN4 §8).
2. **Natal house of the LR ASC** = main focus of the month (LR-kd; Discepolo: read like SR).
3. **LR Moon's house** = where emotional energy goes (LR-kd; table §17.4).
4. **Aspects to the LR Moon** (LR-kd keyword lists: Mars = action/conflict, Saturn = duty/heaviness, Jupiter = opportunity/overextension, Venus = receiving/relating, Mercury = conversations, Uranus = disruption/breakthrough, Neptune = inspiration/escapism, Pluto = empowerment/compulsion). The LR Moon can never aspect itself, so for a topic read the aspects between the LR Moon and that house's **ruler** (LR-kd p.22).
5. Ruler of a house of interest (7th for relationships, 10th for career) — location and aspects. Examine rulers only for houses already active that month (LR-kd p.27). For money, overlay the LR **2nd cusp** on the natal wheel: its natal house shows where income effort pays. Check it monthly only for commission or self-employed clients, or when the 2nd, 6th or 10th is already emphasised (LR-kd pp.28–29).
6. **Angles are energetic**: planets exactly on LR angles are often significant; exact aspects manifest; repetitions of natal structures matter (Bell CoL). Eclipses in an LR can be dramatic (Bell's Martha Stewart LR).
7. Outer-planet transits show up LR after LR for months (Bell CoL).

### 17.3 LR Ascendant in natal houses (LR-kd, condensed)
1 self-initiated change, own effort · 2 money, self-esteem · 3 short trips, siblings, courses, busy mind · 4 home, rest, completing projects · 5 romance, children, creative projects · 6 routines, health habits, work tasks · 7 relationships (good/bad per ruler's aspects; rarely lasting without SR support) · 8 intimacy, shared money, inner confrontations · 9 travel, study, belief shifts · 10 career, launches, visibility · 11 community, social media, networks · 12 retreat, rest, behind the scenes (not for launches).
Bell: many practitioners find LRs "too much information" except near important events — use selectively.
Discepolo VIR (LR rule 17): an LR planet in the 4th does not *cause* events for the parents. Mars there raises the native's focus on, and worry about, the parents' problems; Venus there brings pleasure concerning them. Read LR house placements as where the native's attention goes.

### 17.4 LR Moon by LR house (LR-kd pp.15–20) [Mod]

| H | Emotional focus | "Leaking" energy | Strong use |
|---|---|---|---|
| 1 | body, identity, direction | harsh on own appearance, waffling, asking everyone | bold intuitive moves |
| 2 | money, self-worth, skills | spending as a crutch, scarcity mode, seeking validation | firm response to money matters, self-belief |
| 3 | sharing ideas, travel, siblings | fear of speaking, worst-case rumination | speaking up, learning a skill |
| 4 | family, home, unfinished projects, healing | weak family boundaries, procrastination | rest, tending home, wrapping up projects |
| 5 | children, romance, creativity, pleasure | all duty, no play | play, art, joy in relationships |
| 6 | health habits, work | tolerating bad treatment at work, poor habits | new healthy habits, work boundaries |
| 7 | one-to-one relationships | the same fight over and over, codependency | facing conflict cleanly, boundaries |
| 8 | others' resources, shadow material | draining people, unexamined trauma reactions | energetic boundaries, empowerment work |
| 9 | study, travel, beliefs | running away, dogmatic arguments | saying yes to growth, travel to learn |
| 10 | career, public role | hiding, not acting on goals | using visibility, staying true to mission |
| 11 | community, social media, hopes | any company at all, not showing up | like-minded community, working toward hopes |
| 12 | rest, retreat, endings | escapism, forcing outward activity | rest, health, meditation, accepting endings |

---

## 18. Other returns and minor revolution charts

### 18.1 Planetary returns

| Return | Interval | Notes |
|---|---|---|
| Saturn | ~29.5 y (ages ~29, ~58–59, ~88) | Alice Bell TYT: maturation, leveling up, career/home/relationship changes. Brennan HA (Hellenistic, sign-based): the return **begins at ingress into Saturn's natal sign and ends at final egress**, with a peak near the exact degree. Silva Mari PA: effect ~2 years. |
| Jupiter | ~11.86 y (ages ~12, 24, 36, 47–48, 59, 71, 83) | Expansion/renewal of natal Jupiter's promise; roughly coincides with 1st-house profection years in early life, drifting ~0.14 y per cycle. Silva Mari mentions Jupiter returns briefly. |
| Mars | ~1.9–2.1 y | retrograde loops alter spacing |
| Venus | ~1 y; exact 8-year repeat | SR Venus repeats every 8 years (Clark; Shea) |
| Mercury | ~1 y; close repeats at ~13/33/46 y | Clark WSR |
| Lunar nodes | 18.6 y | Clark: nodal return ~5 months before the 19th birthday |

**Reading a planetary return** (Teal IPT pp.202–203, 230–231, 296–303, 316, 325–327) [Mod]: read it like a natal chart, limited to the returning planet's affairs and to its period.
- The return planet's house shows where it acts; the **opposite house** is also involved.
- **Timing inside the period**: return planet angular → first third; succedent → middle third; cadent → last third. Also check where planets cluster.
- The **rising sign's natural house** tells the story (Mercury return with Sagittarius rising → travel, legal matters, publishing).
- A **Venus return** that repeats the natal rising sign and degree marks a major year for love or money. Venus returns often coincide with finalising a divorce, after a previous return with Venus cadent.
- **Jupiter and Saturn returns can be progressed** (day-for-a-year from the return moment) when the transiting planet is quiet. Jupiter crossing the angles of its return times the cycle's turning points.
- **Saturn return, Saturn's quadrant**: near the top = authority already held, must be maintained; descending toward the ASC = consolidation, then an obscure phase (voluntary withdrawal); at the IC = low point, then a new climb; at the DSC = time to win others' support.
Casting a return chart for a planet: solve longitude(t) = natal longitude; if the planet passes the degree 1 or 3 times (retrogradation), conventions differ (first pass vs. each pass) — state the choice; Discepolo VIR (transit rule 27): triple passes are "far more important".
Traditional use: a planetary return **coinciding with the SR** (same sign/bound/degree in the SR chart) reactivates the natal promise if the planet is a chronocrator (Gansten APT ch.5); Abu Ma'shar V (via Dykes) delineates planets transiting their own natal places at the revolution (intensity scale and Saturn example in §12.1).

### 18.2 Monthly and daily revolutions (solar-based, traditional)
- **Monthly revolution (MR)**: chart for when the Sun reaches the natal degree-minute in each subsequent sign (true solar months), at the birthplace (Abu Ma'shar; Tājika followed — Gansten; Dykes PN4 §9). Not a lunar return.
- **Daily revolution**: Sun entering its natal minute in each degree → 360 per year (Gansten).
- Gansten found monthly/daily revolution charts not useful; Kūshyār called them branches "far from the roots", dependent on coincidence. Low weight.

### 18.3 Demi-solar (and quarti-solar) returns
- Mentioned in the library only by Shea SRS, as a **sidereal-school** technique along with foreground/background planet emphasis (defined in §8.1 from Bell CoL); she warns these sidereal methods may not transfer to tropical SRs.
- Definition (standard usage, not detailed in the library): demi-solar = chart for the Sun reaching the point **opposite** its natal longitude (~6 months after the SR); quarti-solar = Sun at the natal Sun's **squares** (~3 and ~9 months). Treat as experimental sub-year charts; mark [unverified in library].

### 18.4 Diurnal charts
- Not described in the library sources. Modern practice casts a daily chart (e.g. for the natal clock time each day at the current location) as a day-level return; the closest traditional analogue is Abu Ma'shar's daily revolution (§18.2). Use only for curiosity; mark [unverified in library]. The engine's `diurnal` command casts one.

### 18.5 Alternative return series (none computed by the engine; solve the longitude equation as in §1.2)

| Chart | Moment | Use | Source |
|---|---|---|---|
| **Antigenesis** ("counter-nativity") [Trad] | while the Sun is still in its natal **sign**, the moment the Moon returns to its natal degree; that moment gives the ASC | compare its day and hour rulers, bound lord and ASC lord with the nativity. It **confirms or hinders** the general time lords; it does not create new effects. The earliest Hellenistic return in the library. Unresolved (Hand): degree or exact minute? Which of two possible lunar returns? | Valens V.3, Schmidt pp.10–11 |
| **Anlunar** [Mod] | each month, the Moon returns to its position in the **current SR** (not the natal Moon) | read like an LR, with extra weight on the Moon's house, the house it rules and Moon–SR contacts. Teal finds its date often marks the month's climax more reliably than the natal LR | Teal IPT p.109 |
| **Annual Sunrise / Monthly Moonrise** [Mod] | the Sun (yearly) or the Moon (monthly) reaches the **natal ASC** degree | alternative to SR/LR when the ASC or its ruler outweighs the Sun natally (e.g. a planet exactly on the ASC) | Teal IPT p.110 |
| **Annual New Moon / Monthly New Moon** [Mod] | the Sun reaches the **natal Moon** (yearly); the Moon reaches the natal Sun (monthly) | a "personal lunation"; suited to charts with a strong or dignified Moon, or a planet tightly conjunct the Moon | Teal IPT p.111 |

Pick the series that fits the natal chart's most prominent point (Teal). Treat all of them as experimental and subordinate to the SR.

---

## 19. Pitfalls & ethics

**Pitfalls**
- Inaccurate birth time → wrong SR angles (houses can shift with every few minutes; Bell, Shea).
- Mixing precessed and non-precessed or apparent and true longitudes.
- Reading outer-planet **signs** as personal (they're the same for everyone that year).
- Treating the SR as a stand-alone verdict when time lords and transits disagree (Gansten); conversely ignoring a clearly angular, repeating SR theme (Shea, Bell).
- Over-counting: an SR theme with no echo in time lords, transits or progressions → mention lightly.
- Applying Discepolo's "1st/6th/12th = disaster" rule mechanically; it is one school's claim.
- Calling an SR Moon/Venus/Mercury placement "new" when it is part of the 19/8/33-year repeats — check prior returns for precedent (Clark: look at previous and next SR; Discepolo: ask what happened 12 years ago under a similar Jupiter).
- Mixing the two "progressed SR Moon" rates (~1°/month vs ~10–11°/month, §13), or the conflicting month-timing heuristics (SRB vs CG-SR), without saying which.
- Over-promising from a good indicator: it delivers only where circumstances and the natal promise allow (Discepolo JSR; George AAS).

**Ethics**
- SRB, Discepolo and some Abu Ma'shar/Gansten examples speak of death, illness, accidents, imprisonment. When asked, report them as that author's or school's reading, at their confidence (event-level pop sources: low; reading policy, `../../SKILL.md`), with the counter-testimonies (benefics, time lords that disagree); close health answers with the doctor referral.
- Do not advise scheduling or avoiding medical procedures by birthday (Discepolo); defer to clinicians.
- Relocated "aimed" returns: present as an optional ritual/intention (Shea), not a guaranteed fix; never pressure costly travel.
- Shea's counsel: the SR shows themes and tasks; how they are met depends on the person — emphasise agency.
- CG-SR p.5: a "heavy"-looking future SR is no reason for alarm; the author's own ominous-looking SR brought changes she later valued. Use forecasts to prepare, not to worry. Comparing past SRs with what actually happened helps calibrate.
- Low mood before the birthday is common (George DM, §4): normalise it, and refer to support when needed.

---

## Sources

| Shorthand | Work | Local file (text cache) |
|---|---|---|
| Maciá AAA | Tito Maciá, "Angular astrocartography and azimuth astrocartography" (class handout, English machine translation; printed page markers) — relocated revolutions, p.12 | 972369618-astrocartography.txt |
| Shea PSR | Mary Fortier Shea, *Planets in Solar Returns: Yearly Cycles of Transformation and Growth* (3rd ed., 2018) | AR___OceanofPDF.com_Planets_in_Solar_Returns_Yearly_Cycles_of_Transformation_and_Growth_-_Mary_Fortier_Shea.txt |
| Shea SRS | Mary Fortier Shea, *Solar Returns: A Study* (e-book: tropical vs sidereal, precession, location) | 421564496-SheaSolarReturn.txt |
| Bell CoL | Lynn Bell, *Cycles of Light: Exploring the Mysteries of Solar Returns* | 894345189-Cycles-of-Light-Lynn-Bell-Z-Library.txt |
| Shipman SRPH | Sara Shipman, *Solar Returns: Planets in Houses* (2024) | AR___OceanofPDF.com_Solar_Returns_Planets_in_Houses_Predictive_Astrology_-_Sara_Shipman.txt |
| Clark WSR | Brian Clark, *Working with Solar Returns* (tutorial notes, 2014) | 420923750-Working-with-SOLAR-RETURNS.txt |
| SRB | *Solar Return Book* / "Steps in Forecasting Events" (author unknown; .md OCR) | 257251783-119277629-Solar-Return-Book-pdf.txt (orig. .md) |
| CG-SR | *A Complete Guide on Solar Returns* (Cafe Astrology feature compilation) | 463824210-A-Complete-Guide-on-Solar-Returns.txt |
| Keys | "Keys to Interpreting Solar Returns" (Cafe Astrology) | 76474579-Keys-to-Interpreting-Solar-Returns.txt |
| SR-Moon | "The Solar Return Moon" (docx; Cafe Astrology text) | 421089108-Solar-Return.txt |
| Discepolo VIR | "Very Important Rules for Solar Returns" (+ lunar-return rules), Ciro Discepolo school | 101019539-Very-Important-Rules-for-Solar-Returns.txt |
| Discepolo JSR | Ciro Discepolo, "Jupiter of SR in the Houses of the Solar Return" (two copies) | 132067186-Jupiter-in-SR-Houses.txt; 299384406-17-JupiterofSRintheHousesoftheSolarReturn.txt |
| MercSR | "Mercury in the 12 Houses — Solar Return" (anonymous, translated) | 912460631-Mercury-in-the-12-Houses-Solar-Return.txt |
| LR-kd | kacydanae, *Lunar Returns: Understanding your "personal New Moon"* | 771398093-Lunar-Returns.txt |
| Gansten APT | Martin Gansten, *Annual Predictive Techniques of the Greek, Arabic and Indian Astrologers* (Greek/Arabic material only) | 622429596-Annual-Predictive-Techniques-of-the-Greek-Arabic-and-Indian-Astrologers.txt |
| Dykes PN4 | Abū Maʿshar, *On the Revolutions of the Years of Nativities*, trans. B. Dykes (OCR) | 596162192-497578867-Dykes-Benjamin-Persian-Nativities-IV-Abu-Ma-Shar-on-the-Revolutions-of-the-Years-of-Nativities.pdf_by_PaddleOCR-VL-1.5.txt |
| Brennan HA | Chris Brennan, *Hellenistic Astrology* (sign-based Saturn return) | AR___OceanofPDF.com_Hellenistic_Astrology_-_Chris_Brennan.txt |
| Alice Bell TYT | Alice Bell, *Trust Your Timing* (Saturn return) | AR___OceanofPDF.com_Trust_Your_Timing_-_Alice_Bell.txt |
| Silva Mari PA | Silva Mari, *Predictive Astrology* (ch.10 solar & lunar returns; Saturn/Jupiter returns) | 732744787-Predictive-Astrology-...-Silva-Mari.txt |
| Rushman APA | Carol Rushman, *The Art of Predictive Astrology* (ch.5 progresses natal cusps; mentions SR cusps in passing) | AR___OceanofPDF.com_The_Art_of_Predictive_Astrology_Forecasting_Your_Life_Events_-_Carol_Rushman.txt |
| Teal IPT | Celeste Teal, *Identifying Planetary Triggers* (return basics, anlunar, sunrise/new-moon returns, planetary returns) | AR___OceanofPDF.com_Identifying_Planetary_Triggers_-_Celeste_Teal.txt |
| George AAS | Demetra George, *Astrology and the Authentic Self*, ch.12 (lord of the year in the SR) | AR___OceanofPDF.com_Astrology_and_the_Authentic_Self_-_Demetra_George.txt |
| George DM | Demetra George, *Mysteries of the Dark Moon* (month before the birthday; printed pp.17–18) | AR___OceanofPDF.com_Mysteries_of_the_Dark_Moon__The_Healing_Po_-_Demetra_George.txt |
| SR Report | "Solar Return Report", computer-generated sample in the Discepolo style (full cusp overlay) | 484856691-Report.txt |
| SR-Venus-tr | "Solar Haritada Venüs" (anonymous Turkish blog post; pop-level) | 785784050-SOLAR-HARİTADA-VENUS.txt |
| Valens V–VI | Vettius Valens, *Anthology* Books V–VI, trans. R. Schmidt (V.3 antigenesis) | 526245943-13-Valens-V-VI.txt |
