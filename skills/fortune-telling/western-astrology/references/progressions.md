# Progressions — secondary, tertiary, minor, converse; progressed Sun, Moon, lunation cycle

> **Use this file when** you compute or interpret progressed charts: day-for-a-year math, choosing a progressed-angle
> method, the progressed Sun changing sign/house, the progressed Ascendant changing sign/decanate, progressed house
> cusps, the progressed Moon's 2½-year chapters, the progressed lunation phase (~29.5-year cycle), progressed
> stations, progressed aspects and parallels to natal (orbs ~1°), timing rules for combining them, and the other
> "symbolic time" keys (tertiary, minor, Minor Moon, converse). Solar arc directions have their own file
> (`solar-arcs.md`); primary directions too (`primary-directions.md`). Tropical zodiac throughout.

## Contents
1. What progressions are (and how schools read them)
2. Computing secondary progressions (formulas, ACD, location)
3. Progressed angles: five methods with formulas
4. Orbs and durations
5. What to look at, in priority order
6. Progressed Sun (sign/house changes, aspects)
7. Progressed Moon (cycles, houses, signs, aspects)
8. The progressed lunation cycle (Rudhyar, Boele, Forrest)
9. Progressed planets: sign/house changes and stations; progressed Ascendant/decanates; progressed house cusps
10. Other progression keys: tertiary, minor, converse, degree-for-year, duodenary
11. Combining progressions with transits/eclipses; workflow
12. Pitfalls and ethics
13. Sources

---

## 1. What progressions are

- **Secondary progressions** ("secondaries", "day-for-a-year"): the planets' real positions *n days after birth* symbolize the conditions of the *n*-th year of life. (Rudhyar LC ch.7; Teal IPT ch.1; Hope-Milburn PHS)
- **Why "secondary"**: historically subordinate to *primary* directions (diurnal rotation); Hope-Milburn (1928) still lists "primary direction" (progressing the angles/signs), "secondary direction" (the planets) and transits as the three tools.
- **Readings by school**
  - [Mod/humanistic] Rudhyar: progressions describe **subjective "duration"**, inner conditions and readiness, not events; events are the joint product of progressions and transits. (Rudhyar LC ch.7)
  - [Mod] Forrest: progressions are the *maturational* timetable — the "developmental genetic code" of the chart (Forrest CS ch.7).
  - [Trad-leaning/event] Mason, Teal, Hope-Milburn, Leo: progressions show what is "ripe" to happen (marriage, moves, career, health); transits and eclipses decide the *when*. Mason's clock: progressions = hour hand; eclipses/major transits/progressed Moon = minute hand; lunations/daily transits = second hand. (Mason DP)
  - [Mod] Arroyo: properly understood, transits explain ~90% of major life periods; progressed Sun/Moon aspects mark few events, but those are of "extraordinary importance". He calls "progressions = inner, transits = outer" an artificial dichotomy. (Arroyo AKT pp.284, 287–290, es. ed.)
- **Natal promise rule**: no progression produces what the natal chart does not support (Hope-Milburn PHS; Teal IPT; Mason DP). When two planets that aspect each other natally are re-linked by progression (any aspect), the *natal* aspect describes how the new contact will behave. (Teal IPT)
  - Leo: the radix limits the progression — a strong natal square is only slightly softened by a later progressed trine between the same planets, and a strong natal trine is not overturned by a hard progression; natally well-aspected planets resist hard directions, closely afflicted natal pairs stay lifelong trouble spots (Leo PH pp.71, 193). Hope-Milburn's case: natal Sun square Jupiter → the later progressed Sun–Jupiter conjunction brought "practically no results" (PHS p.18).

## 2. Computing secondary progressions

### 2.1 Core formula
```
age_years   = (JD_target − JD_birth) / 365.242199      # tropical years (365.25 is a common, negligible variant)
JD_prog     = JD_birth + age_years                     # one day of ephemeris per year of life
positions   = ephemeris(JD_prog)                       # Sun, Moon, planets, nodes, Chiron, etc.
```
- Use **UT/TT consistently** (the birth instant in UT; the progressed instant is UT-based too).
- Example: born 6 Feb 1870, on the 58th birthday the progressed date is 58 days later = 5 Apr 1870 at the birth time. (Hope-Milburn PHS)
- Year-length choice (365.2422 vs 365.25) changes the progressed instant by ~1.5 minutes at age 50 — irrelevant except for the Moon at the arc-minute level.
- Compute with the engine's progression facility; don't hand-calc except for checks.

### 2.2 Adjusted Calculation Date (ACD, "limiting date") — for working from a printed ephemeris
If the ephemeris is for 0h UT and the birth was Δh hours after 0h UT (0 ≤ Δh < 24), then the ephemeris positions for date
"birth date + N days" equal the progressed positions on:
```
ACD(N) = birthday of year N  −  Δh × (365.2422/24) days   ≈  birthday − Δh × 15.22 days
```
(each hour after midnight UT moves the ACD ~15 days earlier; for a noon ephemeris measure Δh from 12h UT — negative Δh puts the ACD after the birthday).
Use the ACD to read off which year a progressed aspect perfects: the progressed day *d* after birth "lands" on ACD(*d*).

### 2.3 Location for progressed houses/angles — a disagreement
- **Birthplace** (traditional; Hope-Milburn: "the same latitude and longitude must be used as are given for the place of birth").
- **Current residence** (Teal IPT: "Always!" — progressed angles can shift 1–2° with relocation and she gives a Princess Diana Paris example).
Default: compute progressed angles for the **birthplace**; if the person lives far from it, compute the relocated progressed angles too and present them as a secondary check.

## 3. Progressed angles — the five common methods

Let RAMC = right ascension of the MC (= local sidereal time × 15°), ε = obliquity of date, φ = geographic latitude.
From any RAMC the angles are (standard formulas; engine should match):
```
MC  = atan2( sin RAMC ,  cos RAMC · cos ε )                          (quadrant: same half as RAMC)
ASC = atan2( cos RAMC , −( sin RAMC · cos ε + tan φ · sin ε ) )       (take the solution east of the MC)
```

| Method | Formula | Rate | Notes / who uses it |
|---|---|---|---|
| **Solar arc in longitude** ("SA-long") | MC_p = MC_n + (☉_p − ☉_n); ASC from MC_p via its RAMC at φ | Sun's true motion (~57′–61′/yr) | Keeps MC–Sun distance constant: Mason: "the progressed Midheaven will always be at the same zodiacal distance from the progressed Sun as the natal Midheaven is from the natal Sun". Common software default. |
| **Solar arc in RA** ("true solar arc in RA") | RAMC_p = RAMC_n + (RA☉_p − RA☉_n) | Sun's true motion measured on the equator | Preferred by many for angles because the MC moves in RA. |
| **Naibod in longitude** | MC_p = MC_n + 0.98564733° × age | mean Sun, 0°59′08.33″/yr | Simple; drifts vs the true Sun (Tyl: ~1 year off by age 30 for slow-Sun births). |
| **Naibod in RA** ("mean solar arc in RA") | RAMC_p = RAMC_n + 0.98564733° × age | mean Sun in RA | Practically what you get by casting a chart for the progressed *day* at the birth clock time (the sidereal day gains ~3m56s ≈ 0.9856° per solar day). |
| **Mean quotidian** | RAMC_p = RAMC_n + 360.98564733° × age_years (mod 360) | ~361° per year | The angles of the literal chart cast for the exact progressed *instant*: they rotate once through the whole chart **every year of life** (~1°/day of real time). Used for fine timing; "apparent/true quotidian" variants replace the mean solar rate by the Sun's actual RA motion — implementations differ, check the engine's documentation. |

Other historical shortcuts: Hope-Milburn mentions (a) adding 1°/year to the MC and deriving the other cusps from a table of houses, and (b) adding the Sun's arc to the **Ascendant** directly — (b) is not equivalent to any RA-based method and is not recommended (ASC rate is not uniform).

**Behavior notes**
- The progressed MC moves ≈1°/yr under all non-quotidian methods; the progressed **ASC** speed varies strongly with latitude and sign: signs of **short ascension** (Capricorn→Gemini in the N hemisphere) pass quickly, **long ascension** (Cancer→Sagittarius) slowly. Mason (41°N): Aries rising lasts ~16 years by progression, Libra ~36 years; people with short-ascension rising signs "feel they have lived many different lives". Reverse in the S hemisphere.
- Methods diverge by up to ~1–2° after several decades; rectification-sensitive. Pick one, state it, keep it.
- Default for this skill: **Solar arc in RA** for MC (and ASC derived from it), with SA-long as an acceptable alternative; Naibod as a cross-check.

## 4. Orbs and durations

| Source | Planets (non-Moon) | Sun | Progressed Moon |
|---|---|---|---|
| Mason DP | **1°** applying/separating → ~3 years for Sun/Merc/Venus/Mars (yr 1 applying, yr 2 exact, yr 3 separating) | 1° | 1° (≈3 months: a degree applying, exact, separating) |
| Teal IPT | **1°** for planets and angles | **1.5°** (Lights) → ~3 years | 1.5° → ~3 months |
| Forrest CS | **1.5°** | **2.5°** (≈5 years for the Sun) | his orb table lists 5° (unusually wide; his worked examples use ~1–2°) |
| Rushman APA | 1° start; 2° for slow "permanent" progressions | — | **1°**, but 3° for relationship questions (learned from Katherine de Jersey) |
| Kriyananda L5 | — | — | longitude aspects ~3 months (≈6 weeks either side); **parallels** of the progressed Moon last ~8–9 months, up to ~2 years |
| Greene OP | warns orbs are often too tight: a major progression such as the Sun over a natal planet has a 3–4-year build-up | | |
| Arroyo AKT (pp.291–292, es.) | — | **30′ applying, 15′ separating** (most people register a Sun aspect only ~6 months before exact; it fades ~3 months after); exact minor aspects within 15′ (~6 months) are felt too | — |
| Hope-Milburn PHS (p.77) | rarely effective beyond **1°** | Sun/Moon may act from **2°** when a transit hastens them | idem |
| Leo PH (p.69) | slow directions may act long before/after exact when similar lunar directions or transits coincide | | **≈1 month either side** of exact, 2 for important ones; acts "promptly to the month" |

**Defaults:** progressed planets and angles **1°** (exact ±1° = peak), Sun **1.5°**, progressed Moon **1°** for events (2° to describe the mood of a period). Applying > separating. Arroyo's 30′/15′ is the tight option for the Sun when you need the felt peak.
**Durations at 1°:** progressed Sun ~2 years in orb (≈1 yr each side); fast-moving progressed Mercury/Venus ~1–2 years; Mars ~2–3 years; progressed planets near a station: up to a decade ("stalled" — Forrest); slow planets (Jupiter–Pluto): their progressed aspects can last 15–20+ years — Rushman's "permanent progressions"; the progressed Moon ~2 months. Directions **to the radical Moon** behave like slow directions (2–3 years); only those **of the progressed Moon** are short-lived (Leo PH pp.71–72). Mutual (progressed-to-progressed or progressed-to-natal planet) aspects stay in force for several years (Leo PH p.193).
**Modality modifier:** cardinal-dominant charts respond quickly (good aspects help, hard ones bring rashness); fixed-dominant charts respond slowly and stolidly; mutable-dominant charts feel Mars, Moon, Mercury (and afflicted Uranus/Neptune) aspects as nervous strain (Hope-Milburn PHS p.18). Rushman: progressions in **fixed signs** often showed little while applying and exact, then manifested **~2° (up to 3°) past** exact (her progressed Sun □ Saturn in fixed signs → a two-year legal battle starting 2° late) (APA book pp.7–8, 73). Keep fixed-sign progressions on the list a while after they separate.
**Aspects used:** major aspects suffice (Teal); Mason adds parallel, semisextile, semisquare, sesquiquadrate, quincunx. Use minor aspects only when exact and involving a prominent planet. Greene disagrees with "majors suffice": in progressions minor aspects matter, and a progressed minor aspect can set off a **major natal aspect** of the planets involved (Greene OP p.160) — so check an exact progressed semisquare or sesquiquadrate when it touches a natal major configuration.
**Declination crossings** (Westin BtS printed pp.13–14) [Mod]: a body crossing **0° declination** coincides with change of all kinds (marriage, divorce, career, moves, births); moving into north declination she reads as closure on a major matter plus a new start that expands outward, with more personal effort and control; south declination as a time to conserve and take in (learning). A progressed body going **out of bounds** brings out-of-the-ordinary situations. Check progressed declinations with the engine; treat as a supporting testimony only.
**Parallels** (Hope-Milburn PHS pp.113–114): progressed declinations act like conjunctions; orb **1°**; stronger when both bodies are on the same side of the equator. A parallel that coincides with an aspect between the same bodies strengthens it; a parallel that re-awakens a **natal** aspect of the opposite nature weakens the progressed aspect (natal sextile + progressed square + parallel → the square is softened). **Carry-over:** when the target is slow (progressed Sun □ radical Saturn, then □ progressed Saturn a few degrees on), the influence continues at reduced strength between the two exact dates; not when the target has moved far (Mercury a whole sign).

## 5. What to look at, in priority order

Synthesis of Teal IPT ("Prioritizing the Progressed Aspects"), Mason DP ("Steps to follow"), Forrest CS (nets):

1. **Angles**: any progressed planet to a natal angle; natal planet to a progressed angle; progressed planet to progressed angle. Teal: "these links will always be found when an important life event takes place"; without them the period is "likely to remain relatively routine unless the Sun is very prominent". Mason: an aspect to an angle is "the first and foremost important feature" (if the birth time is reliable).
2. **The Sun** (natal or progressed) in aspect — Teal: "very nearly always involved" at climactic events. Progressed Sun changing sign or house (Forrest net 1). Corollary (Leo PH p.94): a year with **no solar aspect** is likely less eventful, however striking the other directions look. Leo also ranks progressed Sun → *radical* planets above progressed Sun → *progressed* planets (the latter work only as far as the native has "built the foundations").
3. **Chart ruler** (natal and progressed Asc ruler).
4. **Natally prominent planets** (angular, elevated, stellium, heavily aspected).
5. **The Moon**: progressed planets to the natal Moon; the progressed Moon's aspects (short-lived "minute hand").
6. **Re-linking of natal pairs**: when two natally aspected planets come into aspect again by progression, natal potential surfaces (Teal).
7. **House rulers**: events of a house arrive when its ruler becomes progressed-active; e.g., marriage usually needs the 7th ruler + Venus + Moon/Mercury active; career needs the 10th ruler + Sun/Jupiter/Saturn. (Teal IPT)
8. Progressed planets **changing sign or house**, especially **becoming angular** (entering houses 1, 4, 7, 10). (Mason DP; Forrest net 2)
9. **Stations** of progressed Mercury, Venus, Mars (and rarely Jupiter–Pluto) — section 9.
10. Slow-planet progressed aspects (tightening of natal aspects, Rushman) — background tone.

Theme rule (Teal): list the active hits; count angles and Sun contacts ("two angles + two Sun contacts = crossroads"); note which planet/house repeats; a dominance of benefic contacts → pleasant events, of malefic/hard → difficult — but the natal condition decides. A theme needs **≥3 similar testimonies** and transit corroboration.

## 6. The progressed Sun

### 6.1 Motion and changes
- ≈ 57′ (early July) to 61′ (early January) per year; a sign takes ~29.5–31.5 years, so it changes sign **2–3 times in a lifetime** (once around age ~(30 − natal degree), then every ~30 years). [The source PSZ gives "about 58′" as the average — the mean is 59′08″.]
- House transits last from under 10 to 40+ years depending on house sizes and latitude (PSZ: 17–45 years typical at mid-latitudes).
- Interpretation: the natal Sun sign is never replaced; the progressed sign is a "superimposed photo" — the natal Sun's purpose works *through* the progressed sign's field of experience. (PSZ; Forrest CS ch.8)
- **Sign change as a change window:** Parker calls the progressed Sun changing sign "the most powerful indication of change" — if a client is considering a change, the time is right; people born in the **early degrees** of a sign often marry or settle into a lasting relationship at the first change (~age 30 − natal degree), though almost any lifestyle change can come (Parker PA PDF p.188). Arroyo gives little weight to the progressed Sun's sign/house as such (30-year backdrop, soon taken for granted) but watches the **change** periods as phases of reorientation (AKT pp.290–291).
- **Timing advice around a change** (Parker PA PDF p.188): favourable indications → act; under a negative Neptune influence (confusion) → wait; progressed-Moon aspects to Mars/Pluto or disruptive Uranus/Pluto transits → beware premature, impulsive decisions.

### 6.2 Progressed Sun through the signs (keyword gist; PSZ, paraphrased)

| Sign | Gist of the ~30-year chapter |
|---|---|
| Aries | Seek direct, personal, initiating expression; new experiences |
| Taurus | Give form; make it tangible and financially real |
| Gemini | Versatility, learning, communication, travel, experimentation |
| Cancer | Foundations, home, belonging, psychological integration |
| Leo | Self-expression, vocation as love, creativity, romance; "being you" |
| Virgo | Refinement, skill, service, self-improvement, "whittling down" |
| Libra | Relationship, balance, partnership, aesthetics |
| Scorpio | Depth, intensity, transformation, shared resources |
| Sagittarius | Expansion, meaning, travel, teaching, belief |
| Capricorn | Ambition, structure, responsibility, achievement |
| Aquarius | Individuality, groups, reform, detachment |
| Pisces | Compassion, spirituality, imagination, surrender/endings |

### 6.3 Progressed Sun aspects (to natal and progressed planets/angles)
Forrest net 1 when conj/sq/opp any natal planet or angle; net 2 when trine/sextile. The Sun "illuminates and vitalizes any planet within its rays"; it is the time a person can make a mark (Teal IPT). Keyword gist (Mason DP, Hope-Milburn PHS, Teal IPT; conj/hard/soft modify intensity and ease):

| Progressed Sun with | Gist |
|---|---|
| Moon | Inner–outer alignment; home, family, women, public; (natal-Moon contacts often coincide with domestic change) |
| Mercury | Studies, writing, contracts, travel, decisions |
| Venus | Love, marriage, social life, art, money; Teal: a classic marriage indicator when 7th-house factors agree |
| Mars | Energy, initiative, conflict, surgery/accident risk under hard contacts and malefic transits (state as caution only) |
| Jupiter | Opportunity, benefactors, expansion, travel, legal matters; note Hope-Milburn's example where Sun–Jupiter worked badly because the natal Sun–Jupiter aspect was a square |
| Saturn | Responsibility, maturity, delays, career consolidation, burdens with elders/authority |
| Uranus | Sudden change, independence, breaks |
| Neptune | Idealism, confusion, spirituality, creativity |
| Pluto | Transformation, power, endings/beginnings |
| Asc / MC | Major personal / career turning points; Teal: Sun–angle contacts often coincide with marriage, leadership, influential sponsorship |

## 7. The progressed Moon

### 7.1 Mechanics
- Moves ~12–15° per year (≈1–1.25° per month) depending on natal lunar speed; ~2–2.5 years per sign/house (Teal; Mason; Forrest).
- **Progressed Moon return** after ~27.3 years (tropical month 27.32 days → 27.3 yrs): ~27.3, 54.6, 81.9. Squares ~6.8 and ~20.5, opposition ~13.7 (in each cycle). Clark also counts the **trines to the natal Moon (~9 and ~18 years into each cycle)**, giving three ~9-year sub-cycles. (Clark PM p.3)
- **Lunar return + Saturn return pairs:** the progressed lunar return (27y4m, 54y8m) is the inward, private initiation; the Saturn return a year or few later (≈29.5, ≈59) is its outward, social version (Forrest BoM pp.221–222). Parker: the first lunar return "stirs feeling" that the first Saturn return turns into practical planning (PA PDF p.188).
- Clark's three circuits: **0–27.3 "maiden/youth"** (absorbing the family's feeling life), **27.3–54.6 "adult/mother"** (new attachments, re-membering the first cycle), **54.6–82 "elder/crone"** (integration, mentoring). The second return (~54.6) falls ~1 year before the nodal return at ~55.8 (Clark calls it the "fourth" nodal return, apparently counting the birth position as the first) and midway between the Chiron return (~50) and the second Saturn return (~59); Clark finds clients often present then sensing a major transition. (Clark PM) [Mod]
- Kriyananda L5: the progressed Moon's *parallels* last much longer (~8–9 months) than its longitude aspects (~3 months).

### 7.2 How to read it
- **Houses = circumstances/action; signs = mood/realization.** "As it passes through the signs and houses of the birthchart, the progressed Moon establishes life's experiential chapters." Events cluster at the **beginning and end** of a house passage, especially if the last degrees hold a natal planet. (Forrest CS ch.9)
- The progressed Moon describes where emotional attention, worry and vitality go (PM-ES), and family/mother/child atmosphere (Clark PM).
- **Cancer rising (natal or progressed):** use the progressed Moon also as the progressed chart ruler — mood shifts every 2½ years (Mason DP).
- **Who feels it most:** "lunar" natives — Cancer rising, Moon in Cancer or Taurus, Moon in the 4th — feel lunar progressions strongly; people detached from their feelings, or with a badly aspected natal Moon, may barely notice them (Parker PA PDF pp.146, 188).
- **House type and element** (Arroyo AKT pp.298–299, es.; he applies the same to transiting Saturn): angular house = marked activity; succedent = consolidation, security-building; cadent = new learning, often travel or study. Fire houses (1/5/9) = action and commitment; air (3/7/11) = planning, new contacts and ideas; water (4/8/12) = withdrawal, reflection, psychic growth; earth (2/6/10) = duties, practical burdens. Mood is noticeably lighter in fire/air houses than in earth/water (8th → 9th: heavy introspection → adventurous play). Start of a house = decisions; end = results show concretely. Arroyo (Koch cusps) often sees a decisive event as the Moon enters the **last 6–8° before the next cusp**.
- **Weight of a house passage** depends on how prominent the house's natural sign is natally: a crowded Gemini or an afflicted Mercury makes the 3rd-house passage eventful (Leo PH p.160).
- **"Look back one lunar cycle"** (Clark PM pp.10–12): when the progressed Moon enters a house, crosses an angle or re-forms an aspect, ask what happened ~27.3 years earlier (or at the first passage in childhood) — present feelings are often old ones reawakened (progressed Moon over the IC at 32 → the client's mother had died at 5, at the last crossing). Clark also finds passages coincide with **family-system** episodes (a mother's or child's crisis at the same time) and with **body** episodes ("the body remembers": eating habits, moods, fluid retention, allergies) (pp.7, 9–10) — use as reflective prompts, not medical forecasts.
- **Rectification by the Moon:** list every progressed-Moon aspect due around a well-dated event, pick the one that fits, and adjust the birth time until it is exact (Leo PH p.69).
- As a timer: the progressed Moon's exact aspects pinpoint the month inside a slower progression or solar-arc window (Tyl SA; Teal IPT; Mason DP). Leo: on its own a lunar aspect "may pass without appreciable effect"; years are eventful when lunar aspects **agree in nature** with the current solar and mutual directions — the Moon "collects" them and brings them to fruition (Leo PH pp.159–160; Hope-Milburn PHS p.77).

### 7.3 Progressed Moon through the houses (consensus of PM-ES, Forrest CS ch.9, Mason DP)

| House | Chapter |
|---|---|
| 1 | New cycle begins; more independence, spontaneity, confidence; "entering what is one's own" |
| 2 | Earning, budgeting, building security; practical values |
| 3 | Learning, communication, variety, siblings/neighbors, short travel |
| 4 | End of a cycle/seed of a new one; home, family, roots, retreat, incubation; moves |
| 5 | Confidence, creativity, romance, children, risk-taking, play |
| 6 | Work, health routines, self-improvement, service; can feel humbling |
| 7 | Partnerships begin/end (esp. near the end of the house), public dealings |
| 8 | Depth, crises, shared resources, sexuality, psychological purging; can feel like "purgatory" |
| 9 | Expansion, study, travel, beliefs; searching or teaching |
| 10 | Ambition, effort toward achievement, public role; often the *push* more than the arrival |
| 11 | Friends, groups, social responsibility, hopes |
| 12 | Withdrawal, endings, solitude, inner life; letting go before the next 1st-house cycle |

### 7.4 Progressed Moon through the signs (Silverman PMDS; Forrest CS ch.9)
Silverman: each sign ≈29 months; the shift is most noticeable at **entry and exit**; **Fire/Air = more extroverted, Earth/Water = more introverted** periods. Track partners' progressed Moons too.

| Sign | Gist |
|---|---|
| Aries | Energy up, start things, assertiveness — learn to ask for help |
| Taurus | Slowing down, routine, productive, steady |
| Gemini | Busy mind, communication, study, variety |
| Cancer | Softening, home/family, nurturing, emotional openness |
| Leo | Wants attention, creativity, self-display, joy |
| Virgo | Health, organizing, work; watch self-criticism |
| Libra | People, collaboration, partnership, aesthetics; decisions harder |
| Scorpio | Introspection, therapy, intimacy, intensity |
| Sagittarius | Joy, travel, philosophy, physical activity |
| Capricorn | Ambition, finances, planning; feelings cooler |
| Aquarius | Detachment, change, community, unconventional interests |
| Pisces | Sensitivity, solitude, spirituality, retreat |

### 7.5 Progressed Moon aspects (Kriyananda L5, Mason DP, Rushman APA)
- Duration ~2–3 months each (1° orb); describe short emotional/eventful episodes inside larger progressions.
- **Parallels** of the progressed Moon act like conjunctions and last longer (§4); Kriyananda: a Moon parallel to the Sun or Jupiter strengthens any other progression active at the same time (L5 pp.1, 10).
- **Inconjuncts** of the progressed Moon typically show as anxiety and worry rather than events (L5 p.3).
- **Moon–Saturn re-enactment** (L5 p.13): the progressed Moon and transiting Saturn both move ~12°/year, so a *natal* Moon–Saturn aspect can be re-lived for years or decades by progression and transit together. Before delineating any progressed Moon–Saturn contact, check the natal aspect and whether the Moon is applying, partile or separating.
- Harmonious to Sun: honors, support of influential people, good for public/relationship beginnings; hard to Sun: strain with authority/partners, domestic/professional pressure; **conjunct Sun = progressed New Moon** (see §8) — a new ~30-year cycle. (Kriyananda L5)
- To Mars: hard = haste, quarrels, accident proneness (counsel care); soft = energy, initiative. (Kriyananda L5)
- To Venus: affection, social/romantic contacts; to Saturn: sober, burdened, responsible months (Rushman's own "many months" of PMoon □ Saturn lifted when the PMoon reached a good aspect); to Jupiter: optimism, help; to Uranus: sudden changes; to Neptune: sensitivity/confusion; to Pluto: intense emotional episodes.
- Kriyananda's L5 delineations are strongly event-and-gender-coded (e.g., pregnancy/health warnings for women) — **do not repeat those as predictions**; translate into neutral, non-medical language.
- **Rushman's relationship rule** (from de Jersey, anecdotal): when two people meet meaningfully, each one's progressed Moon is aspecting something in their own and in the other's chart within 3°; if not, the tie "dies on the vine". Present only as a practitioner heuristic.

## 8. The progressed lunation cycle

### 8.1 Computation
```
phase_angle = (Moon_prog − Sun_prog) mod 360          # longitude difference, 0–360
phase       = floor(phase_angle / 45)                  # 8 phases of 45°
```
- One full progressed cycle = one synodic month in the ephemeris ≈ **29.5 days → ~29.5 years** (Rudhyar LC ch.7; Boele RTW). Each 45° phase lasts **~3.5–4 years**.
- First progressed New Moon occurs anywhere from infancy (born balsamic) to the late 20s (born new/crescent). (Boele RTW)
- Note the sign, degree and natal **house** of each progressed New Moon (Rudhyar also reads its Sabian symbol) and Full Moon: they describe the seed and the culmination of the cycle. (Rudhyar LC ch.7)

### 8.2 Phases (Rudhyar LC; Boele RTW; Kriyananda L5)

| Phase (angle) | Years into cycle | Meaning |
|---|---|---|
| **New** (0–45°) | 0–~3.5 | Reorientation; something has ended; a new "tone" is subconsciously impregnated, often confused/dreamy; beginnings small and invisible. Boele: like a transit over the IC — home, roots, retreat, "a hero's childhood", often a literal move back to one's roots; or the old theme reaching a higher league; can follow an ending or an achievement with "no sequel" (Thatcher's resignation; Aldrin's post-Moon-landing depression) (RTW p.1). Rudhyar: a dark moon — the change is recognized only as the Moon waxes. |
| **Crescent** (45–90°) | ~3.5–7 | Leave home/start moving even without clarity; struggle against the inertia of the past; apprenticeship, steep learning curve, accept mentors (Boele) |
| **First Quarter** (90–135°) | ~7–11 | Crisis in action; building structures; decisions that commit. Boele (≈ crossing the Descendant): leaving the private realm for the public arena — independence, launching one's own business or product, submitting work for judgement, facing competitors or bullies; **weddings and divorces are both common** (Diana's wedding; Lennon's divorce, marriage to Ono and solo career) (RTW pp.3–4) |
| **Gibbous** (135–180°) | ~11–14.5 | Refining, perfecting, analysis, preparation for culmination. Boele (≈ 9th house): horizons widen, big ambitions — and problems grow big too (RTW pp.4–5) |
| **Full** (180–225°) | ~14.5–18 | Fulfillment and clarification; climax that may also start an ending; "Then what?"; meaning sought; relationships highlighted (Rudhyar). Boele (≈ MC): climax **or anticlimax** — achievement and exposure, or scandal, burnout from Gibbous excess, a missed promotion "because there is little room at the top"; detachment and separation themes; ideally a sense of release (RTW pp.5–6) |
| **Disseminating** (225–270°) | ~18–22 | Sharing/teaching what was gained; broadcasting. Boele: the "going home" half begins — bring the gains back to the community; if the Full Moon brought a fall, a time of evaluation (RTW pp.6–7) |
| **Last Quarter** (270–315°) | ~22–25.5 | Crisis of consciousness; reorientation; dismantling outworn forms (Liszt's "emotional breakdown" at 17 and the close of his Weimar glory both fell at progressed last quarters — Rudhyar). Boele (≈ crossing the Ascendant): like retirement — loss of a collective/corporate identity, urgent "who am I, what do I want?"; the hero's return (Mandela's release) (RTW p.7) |
| **Balsamic** (315–360°) | ~25.5–29.5 | Release, seeding the future, retreat, completion. George counts the natal and progressed balsamic phase among the "dark-moon" times of release and regeneration (George DM ch.1 n.14; list in `transits.md` §7.1) (Rudhyar: Liszt met the Countess d'Agoult three "years" before his progressed New Moon). Boele: the world shrinks, energy may be low; need to say the unsaid (memoirs, confessions, therapy); **projects and relationships begun now tend to meet an early crisis at the next progressed New Moon** — if they survive, they endure the next cycle; can also be the late harvest (Mandela's presidency, Eleanor Roosevelt's UN declaration) (RTW pp.7–8) |

**Framework disagreement:** most authors map the New Moon to 0° Aries/Ascendant (so the first quarter "is like Cancer"); **Boele maps the New Moon to the IC** (midnight/midwinter), so phases correspond to houses 4→5→6… She argues this fits observed "homecoming" themes; in her mapping the issues of the opposite house also surface at each phase. State which mapping you use, or avoid house analogies.

### 8.3 Forrest's "visual" New and Full Moon windows
Alongside the eight phases, Forrest uses a simpler biographical lens (BoM pp.218–220): the **~3 years centred on the exact progressed New Moon (±18 months)** = the "Dark of the Moon", a beginning that gives no outward evidence — patience, silence, receptivity; the **~3 years centred on the exact progressed Full Moon** = maximum outward visibility, often with an inner sense of anticlimax. What starts in the visual New Moon window usually **peaks in the visual Full Moon window** (Rowling: the Potter idea / record sales; Bono: answering the band's ad / *The Joshua Tree*). Use the eight phases for inner guidance and the windows for outward biography; the window edges are impressionistic, not to the day.

## 9. Progressed planets: sign/house changes and stations

### 9.1 Sign and house changes
- A progressed planet entering a new **house** colors that house's affairs for years (Rushman: progressed Jupiter into the 2nd → money matters take a Jupiter quality). Most important: entering **angular houses** (Mason).
- Mason's age rule: in children, progressed planets entering the 1st/4th/7th/10th mostly act through parents, teachers and siblings; in adults through one's own choices (e.g., progressed Saturn into the 1st: a child may become serious/burdened, an adult accepts responsibility or a long goal).
- Slow planets (Jupiter–Pluto) move only a few degrees in a lifetime; Mason: don't bother with them relative to their own natal place, but they *can* form exact aspects to other natal points (tightening natal aspects — Rushman) and can cross 1–3 house cusps.

### 9.2 Progressed stations (Forrest CS ch.7; Mason DP; Rushman APA)
- A planet stationing in the ephemeris some days after birth stations by progression at that age (e.g., transiting Mercury turning retrograde 14 days after birth → progressed Mercury turns retrograde at age 14).
- Near a station a progressed planet barely moves: Mercury may hold one degree ~6 years, Venus ~6–8 years (Mason); Mars may be "stalled" for a decade (Forrest).
- **Stalled on a natal point** → a very long-lasting aspect (Rushman: progressed Venus stationing square Uranus produced years of quickly ending relationships).
- **Turning retrograde** → the function turns inward/quieter (Venus: social withdrawal; Mercury: inward study; Mars: less outward drive). **Turning direct** → outward release (Venus: social ease returns; Mars: new enterprise; Mercury: acting on what was learned, often a move). (Forrest; Mason)
- Mason's specifics (DP pp.382–383): Mercury turning Rx = a turning point about siblings or a move, and a quiet new course of study; turning D = acting on what was learned, a move possible. Venus turning Rx = a period of feeling unloved, unconventional partner choices (his further judgements on partners are moralising — drop them); Venus turning D = a better self-image, able to enjoy company without turning every bond into a romance.
- Mason's delineations of slow-planet stations (e.g., Jupiter/Saturn turning retrograde = deaths of relatives, illness) are fatalistic — use only as "themes that may become prominent", never as predictions.
- **Natal Mercury retrograde always turns early** (Rudhyar & Rael AA pp.161–162): Mercury's retrograde lasts ≤ ~25 days, so anyone born with it retrograde reaches the progressed inferior conjunction by ~12–13 at the latest and the progressed station direct by ~25 at the latest. Born with Mercury as evening star (Epimethean), the progressed station retrograde can come any time up to ~65. The ages at which progressed Mercury stations, conjoins the Sun or reaches greatest elongation "give direction and tone" to mental development. The same reasoning applies to Venus with longer intervals (retrograde ~40–50 days).
- Detect stations computationally: sign change of the planet's daily motion between JD_prog(age) and JD_prog(age+1).

### 9.3 Progressed Ascendant (and MC) changing sign; decanates
- **Sign change:** when the progressed Asc enters a new sign, that sign's ruler becomes the dominant planet of the period; the natal Asc and its ruler remain the base of character (Leo PH p.79; Mason DP pp.42–46). Follow the new ruler's progressed aspects, eclipses and slow transits to it while the sign lasts (Mason gives sign durations at 40°N, e.g. Aries ≈ 17 years). Parker: a progressed Asc sign change brings a felt shift in attitude and sometimes a different look — through bodily change, whereas image changes belong to a progressed Sun change; the progressed MC changing sign colours career and direction (PA PDF p.188). Birth-time sensitivity: 4 minutes ≈ 1 year.
- **Reading the progressed Asc ruler** (Mason DP pp.42–45): its **sign** (inner motivation) outweighs and outlasts its **house** (environment). Good sign / poor house = sound aims against a difficult environment; poor sign / good house = inner conflict spoils good circumstances; both poor = struggle within and without.
- **Decanates** (triplicity decans: 1st = the sign's ruler, 2nd and 3rd = rulers of the next signs of the same element, e.g. Aries Mars / Sun / Jupiter; see `signs.md`): the ruler of the decanate on the progressed Asc is the assistant ruler of the period (Leo PH p.79; Mason DP). Hope-Milburn: a progressed planet or angle in a decanate acts **as if conjunct that decanate's ruler**, and the decanate ruler rising on the progressed Asc colours the whole period, especially if natally strong or currently aspected; he applies the same to the progressed Sun and MC (PHS p.49). Note his table uses modern rulers for some decans (e.g. Cancer 3rd = Neptune). Sign-and-decanate texts: Leo PH ch. XII (PDF pp.79–94; some pages missing from the scan, e.g. Capricorn decans p.90: ambition, industry, rise through merit); Mason DP pp.46–95; Hope-Milburn ch.6. (Hope-Milburn's 2½° twelfth-part table, which he calls "the old Hindu method", is not used here.)

### 9.4 Progressed house cusps (Rushman)
Rushman progresses **all twelve cusps** (Placidus, secondary progression; ~1°/yr, ~0.5° when the rising sign is of long ascension, up to ~2° for short ascension) (APA book pp.135–138). Her observations, one practitioner's method:
- Cusps work in **pairs**: the progressed 1st/7th cusps are almost always active (changing sign or aspecting a natal/progressed planet) at a marriage or divorce; the 4th/10th at moves and career changes.
- A cusp crossing 29° → 0° = a 1–3-year transition in that house's affairs (2nd financial shift, 3rd study, 4th domestic, 10th career).
- She uses only the Ptolemaic aspects and rates the **sextile** highly (opportunity). Examples: progressed Asc ☌ Saturn at a controlling first marriage vs progressed 7th cusp ☌ Jupiter at a happy second one; progressed 5th cusp ☌ Saturn = a relationship stalls for a year or two.
- Fully birth-time dependent (4 minutes ≈ 1 year); use only with an A/B-rated time and as corroboration.

## 10. Other progression keys

| Method | Key | Formula (JD_prog for target date T) | Notes |
|---|---|---|---|
| **Secondary** | 1 day = 1 year | JD_b + (T − JD_b)/365.2422 | The standard |
| **Converse secondary** | 1 day *before* birth = 1 year | JD_b − (T − JD_b)/365.2422 | Planets "progress" backward; read aspects of converse planets to natal and to converse/natal angles; Mason uses converse charts as a supplement (with less weight on the converse Ascendant sign); Forrest: converse versions of every system exist "and have their adherents" |
| **Tertiary** (Troinski) | 1 day = 1 lunar (tropical) month of life | JD_b + (T − JD_b)/27.321582 | Fast: tertiary Moon moves ~12–15° per real month (Tyl: ~3.5–4°/week); Sun and MC ~1°/month. Tyl uses only **hard aspects**, orb **<2°**, mainly the TP Moon to angles/key planets, to pick a day inside a cluster of arcs/transits (Tyl SA ch.6). Forrest: "full of fireworks". Houck's lighter variant: no full tertiary wheel — only the tertiary planets and the tertiary solar-arc MC (with its derived Asc) against the **natal** chart; the P3 Sun moves ~1°/month, filling the gap between secondaries and transits, and the many P3 stations (Mercury ~20 in a lifetime) mark turning points (Houck AD pp.62–64; his sign work is sidereal and his book is death-oriented — take only the aspect technique). Variants ("Tertiary II" etc.) exist but are not in the library. |
| **Minor** | 1 lunar (tropical) month = 1 year | JD_b + age_years × 27.321582 | Forrest: "uncannily accurate" but too fast to show the long arc of life |
| **"Minor Moon"** (Goldstein-Jacobson, via Stellas) | Natal Moon + a fixed **~13°11′ per year** of age (~1°06′/month) | λ☽ + 13.1764° × age (the Moon's mean daily motion; her table: 10 yrs = 131°46′, 27 yrs = 355°46′) | A non-standard symbolic direction (radix system), not an ephemeris progression. Plot month by month against natal planets, major aspects only; Stellas reads the year as a traffic light — mostly soft = green, mostly hard = red (go slow), mixed = yellow; Minor Moon contacts to current transits show how the world responds. The secondary progressed Moon usually runs a little later (Stellas HBA pp.137–144) |
| **Degree-for-year** | 1°/yr added to everything | λ + age | A "quick-and-dirty solar arc" (Forrest) |
| **Duodenary** | 2.5°/yr | λ + 2.5° × age | Forrest mention only |
| **Solar arc** | Sun's progressed arc added to everything | see `solar-arcs.md` | Technically a direction, not a progression |

Note on "lunar month": Forrest specifies the **tropical month (27.32158 d)**, i.e., Moon back to the same tropical longitude, not the synodic month (29.53 d). Some authors use other months — confirm the engine's convention.

## 11. Combining and workflow

1. Natal reading first.
2. Compute progressed positions + angles (state the angle method) for the period; list all progressed→natal and progressed→progressed aspects within 1° (1.5° Sun), with exact dates (applying → exact → separating).
3. Rank per §5; identify 1–3 themes; check the progressed Sun/Moon sign/house and the lunation phase for the "season of life". **Predominant planet of the year** (Hope-Milburn PHS pp.20–21): the planet most emphasised by progressed aspects tinges the whole year — a Sun year brings character-building experiences lasting **≥ 3 years**; a Moon year many small domestic changes with "little to show for it"; a Mercury year study, writing, documents, travel, nervous tension.
4. **Which houses to read** (Leo PH pp.72, 159, 194): read a direction through the **natal** houses, unless both bodies are progressed or it falls on a progressed angle — then use the progressed chart's houses (progressed Asc bringing Mars to the progressed 7th cusp → conflict). The progressed Moon's aspects to *radical* planets read through radix houses, to *progressed* planets through progressed houses (Saturn may rule the radix 10th but the progressed 9th). Progressed-to-radical contacts tend to work out in inherited/family terms; progressed-to-progressed ones in terms of what the native has built.
5. Overlay **transits** (Teal: begin with Pluto and work inward; transits up to ~8° but look for exact hits on the progressed configuration) and **eclipses** (Mason; Rushman: an eclipse or New Moon on a progression can activate it early; an eclipse or Full Moon on it can end it).
6. Time with the progressed Moon's aspects, Sun/Mars transits, and lunations. Teal: events usually occur when the transiting planets form aspects *among themselves* that mirror the progressed theme. Further timing rules:
   - **Completion rule** (Leo PH pp.160, 193): mutual and solar directions stay in force for years but are not "complete" until the progressed Moon aspects them **and** the solar directions agree in nature.
   - **Translation by the progressed Moon** (Leo PH p.70): when the progressed Moon aspects one body of a pending slow direction and then the other, it can bring the direction into force months or years early (Queen Alexandra's progressed Sun ☍ radical Moon, still 1¾ years from exact, acted at King Edward's death in 1910). A slow direction that acts early does not exhaust itself; it can act again near exactness.
   - **Hand-over** (Leo PH p.71): when one direction involving a planet is waning and another with the same planet is forming (Sun ☌ Saturn exact at 30, Sun △ Jupiter at 36), the **midpoint in time (~33)** is the turnover — before it, lunar directions and transits to the first pair trigger events; after it, those to the second pair. If both are hard, the transition itself is critical.
   - **Angles with an uncertain birth time** (Leo PH p.69): keep directions to the angles in the list (Jupiter △ MC or Saturn □ Asc may explain a rise or a breakdown that solar and mutual directions don't), but don't trust their dates; time them by transits over the degree, eclipses/lunations on it and progressed-Moon aspects to it.
   - **Repeating New Moons** (Hope-Milburn PHS p.114): successive monthly New Moons can hit the same natal point by successive aspects (conjunction, semisextile, sextile, square…), acting more like a progressed-Moon direction than a transit.
   - **Long parallels** (Leo PH pp.193–194): a progressed planet's parallel to a natal luminary is a long-lasting background testimony (Leo's own chart: natal Jupiter 9° Leo, Sun 15° Leo; progressed Jupiter reached the natal Sun's place at 30 — a turn to prosperity — and at the same time its parallel, which he says stays in force for many years and moderates later hard directions).
7. Present: season (lunation phase, progressed Sun/Moon), themes (progressed hits), timing windows (transits/eclipses), advice.
8. **Couples:** Parker's progressed-to-progressed couple chart (orb ≤1°) and her "end or phase?" checklist are in `synastry.md` §2.2.

## 12. Pitfalls and ethics
- **Angle method and birth-time sensitivity**: progressed angles move ~1°/yr; a 4-minute birth-time error ≈ 1 year of timing error for angle contacts. Say so when the birth time is uncertain.
- **Don't read slow progressed planets as fast events.** They are climate.
- **Children**: interpret through parents and environment (Mason). Leo's developmental sequence [Mod-esoteric, Leo's view only]: the Moon dominates ages 0–4 (brain, home environment), the Ascendant gradually takes over from 4–7, and from ~7 the chart as a whole unfolds; the Sun (self-reliance) asserts itself last (Leo PH p.13).
- **Fatalistic old texts** (Mason, Hope-Milburn, Kriyananda, Leo) predict deaths/illness/divorce from single configurations; convert to themes and recommend professional help where relevant; avoid gendered assumptions.
- **Overlapping systems**: don't stack secondary + tertiary + minor + converse on one question unless they agree; Teal's rule of three still applies.
- **Sources:** Alan Leo's *The Progressed Horoscope* is now available as a noisy OCR (cite PDF pages; check the page image before quoting); no Robert Blaschke book on progressions is in the library (only a Chiron-cycle lecture summary).

## Sources

| Shorthand | Work | Local file |
|---|---|---|
| Mason DP | Sophia Mason, *Delineation of Progressions* | `734393744-Delineation-of-Progressions-Sophia-Mason.txt` |
| Hope-Milburn PHS | Leigh Hope Milburn, *The Progressed Horoscope Simplified* (1928/1936) | `821435191-Leigh-Hope-Milburn-The-Progressed-Horoscope-Simplified.txt` |
| Teal IPT | Celeste Teal, *Identifying Planetary Triggers* (Part One: Secondary Progressions) | `AR___OceanofPDF.com_Identifying_Planetary_Triggers_-_Celeste_Teal.txt` |
| Forrest CS | Steven Forrest, *The Changing Sky* (Part Three: Progressions) | `AR___OceanofPDF.com_The_Changing_Sky_-_Steven_Forrest.txt` |
| Rudhyar LC | Dane Rudhyar, *The Lunation Cycle*, ch. VII "The Progressed Lunation Cycle" | `AR___OceanofPDF.com_The_Lunation_Cycle_-_Dane_Rudhyar.txt` |
| Boele RTW | Frédérique Boele, "Riding the Wave: The Progressed Lunation Cycle" (TMA 2006 / Astrodienst) | `250669999-Riding-the-wave-The-Progressed-Lunation-Cycle-Astrodienst.txt` |
| Clark PM | Brian Clark, "Cycles of the Progressed Moon" | `831625294-the-progressed-moon-brian-clark.txt` |
| Silverman PMDS | Debra Silverman, *Progressed Moons* (2018 booklet) | `657537676-Progressed-Moon-debra-silverman.txt` |
| PM-ES | "The progressed Moon" (anonymous, translated handout; houses list) | `960668082-The-Progressed-Moon.txt` |
| Kriyananda L5 | Goswami Kriyananda, *Progressions — Lesson Five* (Temple of Kriya Yoga, 2006): progressed Moon aspects | `progressions_moon_lesson05.txt` |
| PSZ | "The Progressed Sun and the Signs of the Zodiac" (anonymous article) | `140971581-THE-PROGRESSED-SUN-AND-THE-SIGNS-OF-THE-ZODIAC.txt` |
| Rushman APA | Carol Rushman, *The Art of Predictive Astrology* (book page = PDF − 14) | `AR___OceanofPDF.com_The_Art_of_Predictive_Astrology_..._Carol_Rushman.txt` |
| Tyl SA | Noel Tyl, *Solar Arcs* (ch.6 Tertiary Progressions) | `162839269-TylNoel-Solar-Arcs.txt` |
| Greene OP | Liz Greene, *The Outer Planets and Their Cycles* | `570355823-Liz-Greene-...txt` |
| Leo PH | Alan Leo, *The Progressed Horoscope* (5th ed., 1936; tesseract OCR of a damaged scan, ~50 printed pages missing; **PDF pages** cited) | `2015.128064.The-Progressed-Horoscope.ocr.txt` |
| Arroyo AKT | Stephen Arroyo, *Astrology, Karma & Transformation* (Spanish ed.; printed pages, PDF = printed + 2) | `477678638-Astrologia-karma-y-transformacion-Stephen-Arroyo.txt` |
| Parker PA | Julia & Derek Parker, *Parker's Astrology* (1990s ed.; PDF pages) | `AR___OceanofPDF.com_Parkers_Astrology_-_Julia_Parker.txt` |
| Forrest BoM | Steven Forrest, *The Book of the Moon* (2010) | `742243087-The-Book-of-the-Moon-Discoveri-Steven-Forrest.txt` |
| Rudhyar & Rael AA | Dane Rudhyar & Leyla Rael, *Astrological Aspects: A Process-Oriented Approach* | `633437269-Dane-Rudhyar-Leyla-Rael-Astrological-Aspects-…-pdf.txt` |
| Stellas HBA | Constance Stellas, *How to Be an Astrologer* (Minor Moon after Ivy Goldstein-Jacobson) | `AR___OceanofPDF.com_How_to_Be_an_Astrologer_-_Constance_Stellas.txt` |
| Westin BtS | Leigh Westin, *Beyond the Solstice by Declination* (PDF page ≈ printed + 7) | `846465998-Leigh-Westin-Beyond-the-Solstice-by-Declination.txt` |
| George DM | Demetra George, *Mysteries of the Dark Moon* (ch.1 note 14) | `AR___OceanofPDF.com_Mysteries_of_the_Dark_Moon__The_Healing_Po_-_Demetra_George.txt` |
| Houck AD | Richard Houck, *The Astrology of Death* (tertiary-progression technique note only; sidereal/death material not used) | `715819457-The-Astrology-of-Death-Richard-Houck.txt` |
