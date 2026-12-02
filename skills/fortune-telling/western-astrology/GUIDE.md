# Western Astrology — method guide

Tropical zodiac. This covers Hellenistic, medieval/Renaissance (Lilly) and modern psychological/evolutionary practice.
**Never mix in Vedic/sidereal material.** If someone asks for Vedic or sidereal astrology, say it isn't part of this
module yet and offer a tropical reading instead.

Paths in this file are relative to this folder (`western-astrology/`):
- `astro` (`python3 run.py astro …` from the skill folder): the calculator; `astro help` lists every command.
- `references/*.md`: distilled knowledge from the author's library, with sources cited inside each file.

---

## 1. Workflow

1. **Classify the request** using the table in §2. It tells you which commands to run and which references to read.
2. **Intake** (§3). Get the birth data, place and time zone. Grade how reliable the birth time is. For anyone other
   than the asker, confirm consent.
3. **Compute.** Always use the engine, never mental arithmetic or memorised ephemerides. Check that `input.utc` and
   `input.tzOffsetMinutes` match what the person said, and repeat the birth data back to them.
4. **Interpret.** Load only the references you need, and follow `references/natal-synthesis.md` for weighting. Look
   for themes that repeat. State which conventions you used (house system, lot reversal, orbs) whenever they change
   the reading.
5. **Deliver** (§5). Talk about results, not techniques (`../SKILL.md`, "Presenting the answer"). Phrase
   predictions as tendencies with time windows, and follow the ethics rules in `references/consultation-ethics.md`.

## 2. Request → commands → references

| User says… | Run | Read |
|---|---|---|
| "What's my sign / read my birth chart" | `chart` | `natal-synthesis.md` (workflow and report template), `planets-in-signs.md`, `planets-in-houses.md`, `aspects.md`, `aspect-pairs.md`, `signs.md`, `houses.md`, `planets.md` |
| "Show me / draw my chart" (or with any other request, when a picture helps) | `wheel [chart flags] --out <name>.svg [--title "Name"] [--theme dark]`; biwheel with the partner's `b-` flags (`--cross-aspects` for synastry lines) or `--transits now\|DATE` | Give the user the SVG file path. Asc sits at 9 o'clock; with `--time-unknown` there are no houses and 0° Aries is at 9 o'clock (say so). |
| "What does my Venus in Scorpio / Moon in 8th / Mars square Saturn mean?" | `chart` | the matching cookbook file, plus `dignities.md` for condition |
| "I don't know my birth time" | `chart --time-unknown` (noon chart; the `timeUnknown` block gives the Moon's range over the day, sign changes that day, and what not to read) | `consultation-ethics.md` (rectification), `natal-synthesis.md` |
| "Can you find my birth time? It was between 2 and 4pm" | `rectify --date … --tz … --from-time 14:00 --to-time 16:00 --events "YYYY-MM-DD:event,…"` | `consultation-ethics.md` §rectification |
| "Horoscope for Leo today / this week" (no birth data) | `horoscope --sign leo --period week` (positions, ingresses, stations, lunations, planet-to-planet aspects, void-of-course periods) | `transits.md`, `signs.md` (solar houses = house N from the Sun sign) |
| "What's coming up for me this year / next 6 months?" | `forecast --from now [--to …]` | `transits.md` (prioritising), `progressions.md`, `solar-arcs.md`, `time-lords.md`, `returns.md`, `eclipses.md` |
| "When is my Saturn return / midlife crisis / Chiron return?" | `milestones` (exact dates plus the 1° `enter`/`leave` window) | `transits.md` (life-cycle transits), `minor-bodies.md` |
| "What does this transit / eclipse mean for me?" | `transits --from … --to …`, `eclipses`, `chart` | `transits.md`, `eclipses.md` |
| "Is Mercury retrograde? Upcoming astrology?" | `sky --from now --to …` (`retrogradeNow`, stations, shadows, ingresses, lunations), `moon-void` | `planets.md` (retrograde), `electional.md` |
| "My solar return / birthday chart" | `return --type solar --year Y [--at-lat --at-lon]` | `returns.md` |
| "Lunar return / monthly forecast" | `return --type lunar --after DATE` | `returns.md` |
| "Progressed chart / progressed Moon" | `progress --target DATE` | `progressions.md` |
| "Time lords / profection / zodiacal releasing / firdaria" | `timelords`, `profection`, `zr`, `firdaria`, `decennials` | `time-lords.md`, `hellenistic-traditional.md`, `lots.md` |
| "Primary directions / solar arcs" | `directions`, `solar-arc` | `primary-directions.md`, `solar-arcs.md` |
| "Are we compatible? / relationship reading" | `synastry` (+ `b-` flags), `composite`, `davison` | `synastry.md`, `composite.md`, `consultation-ethics.md` (third-party consent) |
| "Our relationship this year" | `transits --composite` + `b-` flags, `composite --target` | `composite.md` §timing |
| "When will I meet someone / marry? Is this relationship ending?" | `chart`, `forecast --from now [--to …]`, `transits`, `eclipses` | `relationship-timing.md` (windows, narrowing, strain signals), then `transits.md`, `consultation-ethics.md` |
| "Where should I live / travel?" | `acg --place "lat,lon;…" --parans` (lines within 1,500 km, local space, and parans within 1° of each city's latitude), `relocate --at-lat --at-lon` | `astrocartography.md` |
| "Pick a good date for my wedding / launch / contract / move" | `elect --from YYYY-MM-DD --to YYYY-MM-DD --lat --lon --tz <zone> --purpose marriage\|business\|launch\|contract\|travel\|legal\|property\|move\|job\|money\|study\|creative [--hours 09-18]`, then `moon-void`, `hours` | `electional.md` (§8 by purpose). For surgery or medical dates, defer to the doctor (`medical.md` §0). |
| "Pick a date that suits *me* (here's my birth data)" | the same `elect …` plus `--natal --birth-date D --birth-time T --birth-tz Z --birth-lat L --birth-lon L` (or `--birth-utc`; `--birth-time-unknown` for grade D), then `chart` for the native | `electional.md` §3.2 (radical election rules and weights), §1 (natal promise first) |
| "Will I get the job? Where are my keys?" (horary) | `horary --lat --lon --tz <zone>` (now) or `--date --time --tz` (when it was asked) | `horary.md` |
| "Planetary hours / lucky time today" | `hours --date … --lat --lon` | `electional.md` |
| "Lots / Part of Fortune" | `chart` (`lots`, `lotsExtended`) | `lots.md` |
| "Fixed stars / Sabian symbol of my Sun" | `chart` (`fixedStars`, `points[].sabian`) | `fixed-stars.md`, `signs.md` (Sabian lookup) |
| "Chiron / Lilith / nodes / asteroids" | `chart --asteroids` | `minor-bodies.md`; asteroids in depth: `asteroids.md` |
| "Ceres / Pallas / Juno / Vesta / Psyche / Eros / Hygeia: meaning, sign, house, aspects" | `chart --asteroids` (minor asteroids are not computed: ask the user for positions) | `asteroids.md`, `minor-bodies.md` §5 |
| "Is Juno a good match between us? / asteroid synastry" | `wheel <A flags> <b- flags> --asteroids --cross-aspects --out F.svg`, or two `chart --asteroids` runs (`synastry` omits asteroids) | `asteroids.md` §9, `synastry.md` |
| "Asteroid transits (Ceres, Juno, Vesta…)" | `transits --bodies ceres,pallas,juno,vesta`; transits *to* natal asteroids via `ephemeris --bodies …` | `asteroids.md` §11, `transits.md` |
| "Temperament / health tendencies" | `chart` (`temperament`), `decumbiture` | `medical.md` (§0 safety rules first) |
| "Which herbs / cell salt / vitamins / flower essences suit my chart?" | `chart` (Sun, Moon, Ascendant signs; 6th house; stelliums) | `medical.md` §13 (remedy framing in §0.4 on every answer; no doses) |
| "Stress, anxiety, low mood, psychosomatic symptoms in my chart" | `chart` | `medical.md` §12 (crisis → services, §0.5), `solar-arcs.md` (depression set), `transits.md` |
| "Part of Sickness / Surgery / health lots; lame (azimene) degrees" | `chart` (lots) | `medical.md` §14, `lots.md` |
| "When is a health-sensitive period?" | `transits`, `solar-arc`, `return` | `medical.md` §15 (index), then `transits.md`, `solar-arcs.md`, `returns.md` |
| "How long will I live? / When is a dangerous year? / Will they recover?" | `chart`, `directions`, `profection`, `zr` (natal); `horary` or `decumbiture` (question or illness) | `longevity.md`, `medical.md` §7–§8, `horary.md` §14.2; reading policy reminder + doctor referral |
| "When will I get a job / promotion / raise? When will money improve? Should I start my business now? Will I lose my job? When will I retire?" | `chart`, `forecast --from now [--to …]`, `transits --bodies jupiter,saturn,uranus,neptune,pluto`, `eclipses`, `progress --target`, `solar-arc --from --to`, `return --type solar --year Y`, `profection --target`, `zr --lot spirit --from --to --levels 2` (`peak`, `loosing`), `firdaria`, `timelords`; for a launch date `elect --purpose business\|launch` | `career-money-timing.md` (natal promise via `natal-synthesis.md` §2.13/§2.16, windows, strain signals, special situations), then `transits.md`, `time-lords.md` §6, `returns.md`; `horary.md` for "Will I get *this* job?"; reading-policy reminder + financial-adviser referral |
| "When will I have children / get pregnant? Will I ever have children? Am I pregnant?" | `chart` (natal; Lot of transit by hand: Asc + Jupiter − Mars), `profection --target`, `transits --bodies jupiter,venus`, `forecast`, `progress --target`, `solar-arc --from --to`, `return --type solar --year Y`; `horary` for "Am I pregnant?" | `children-timing.md` (timing rules, hard readings), `natal-synthesis.md` §2.16, `horary.md` §14.2, `electional.md` §8.16; reading-policy reminder + doctor referral; no caesarean dates |
| "What will my future partner be like? How will we meet? Will I marry more than once? Older or younger?" | `chart` (`houses.cusps[6]`, `points[]`, `lots[]` Marriage ×3, `angles.vertex`); `horary` for "describe the person I'll marry" | `partner-description.md`, then `natal-synthesis.md` §2.14, `relationship-timing.md` |
| "Are Leo and Scorpio compatible?" (signs only, no birth data) | none, or `chart --time-unknown` per person for Moon/Venus/Mars signs; `synastry` once full data and consent | `sign-compatibility.md`, then `synastry.md` §5–6 |
| "Soulmate / twin flame / karmic partner?" | `synastry` (+ `b-` flags) | `popular-questions.md` §3, `synastry.md` §8.3, §8.7–8.8 |
| "Big Three / what's my element / am I on the cusp / is my sign the worst?" | `chart` (`emphasis`, `temperament`; `--time-unknown` for cusp days) | `popular-questions.md` §4 |
| "Ophiuchus / the 13th sign / did my sign change?" | — | `popular-questions.md` §4.5 |
| "Lucky day / colour / number / gemstone / birthstone" | `hours --date … --lat … --lon …`, `chart` | `popular-questions.md` §5, `electional.md` §9 |
| "Venus or Mars return / Saturn return is ruining my life / Mercury retrograde blame" | `return --type venus\|mars --after now`; `milestones`; `sky --from now --to … --shadow-bodies mercury` | `popular-questions.md` §6, `returns.md` §18.1, `transits.md` §7 |
| "New Moon intentions / manifesting / my horoscope app said…" | `sky --from … --to …` (lunations), `horoscope --sign X`, `transits`/`forecast` | `popular-questions.md` §7 |
| "Spirit animal / starseed / angel numbers" | — | `popular-questions.md` §8 |
| World events, ingress charts, great conjunctions, markets, companies, currencies | `ingress`, `conjunctions --pairs mars-jupiter,jupiter-saturn,jupiter-uranus,jupiter-pluto,saturn-uranus`, `eclipses`, `sky` | `mundane.md` (§13 for finance: cycles, company/market charts, evidence, **no buy/sell advice; licensed financial adviser**) |
| Midpoints / Uranian / 90° dial | `midpoints` | `aspects.md` §9 |

## 3. Intake

**Required:** date, local clock time, and birthplace (city plus country or state).
1. Run `astro geo --q "<city>" [--country "<country>"]` to get lat/lon and the IANA time zone. If there are
   several matches (Springfield, Córdoba), ask which one. If the place isn't listed, use what you know or a web
   search, and ask the user to confirm.
2. Pass `--tz <IANA name>`. Do **not** convert to UTC yourself: the engine applies historical DST and war time.
3. Report the UTC time and offset back to the user. Re-check pre-1970 and rural births. If the user knows a
   different offset was in use (e.g. "my birth certificate says CST"), pass `--tz -06:00`.
4. **Grade the birth time:** A = recorded (certificate, hospital); B = memory, to within about 15 minutes;
   C = only a rough window; D = unknown.
   - Grades A and B: houses and angles are usable.
   - Grade C: treat the Ascendant, houses, Moon degree and lots as tentative, and test with `rectify`.
   - Grade D: use `--time-unknown`. Interpret only signs and planet-to-planet aspects (but not the Moon's exact
     degree). Skip houses, angles, lots, primary directions and ZR.
5. **Third parties:** don't analyse someone else's chart for health, fidelity or other private matters without
   their consent. Frame synastry around the asker's own experience.

**Dates far from today** (before about 1600 or after about 2500: historical figures, ancient events, far-future charts):
- **Year numbering:** the engine counts years astronomically, so 1 BC is `--date 0000-…`, 5 BC is `--date -0004-…`
  and *n* BC is year 1 − *n*. Dates before 15 October 1582 are read as Julian calendar dates, which is how historical
  sources give them; don't convert them to Gregorian.
- **Time zone:** before standard time (late 1800s) clocks kept local time. Use `--tz LMT`, the place's local mean time
  from its longitude, unless the source gives the hour another way, and say that the hour is approximate.
- **Accuracy by era:**
  - The Sun, Moon and planets stay within 2′ from 1001 BC to AD 3000, and the Sun, Mercury and Venus within 25″.
    That's ample for signs, aspects and degrees.
  - ΔT (clock time vs ephemeris time) is uncertain by minutes in antiquity and by tens of minutes by AD 3000. That
    moves the Moon by a few arcminutes but not the Ascendant.
  - Pluto is tabulated for 1002 BC–AD 3002.
  - Chiron, Ceres, Pallas, Juno, Vesta and Eris exist only for 1600–2500. Outside that span they come back
    `approx: true` and can be degrees off; even JPL doesn't compute them there, and Chiron's orbit is chaotic before
    about AD 700. Leave them out of the reading, or show them only with that caveat.
- **Uncertain dates:** for a well-known figure whose birth date is unknown or disputed (Jesus, the Buddha, Laozi,
  ancient rulers), say so first and give the range historians accept, with its main sources. Then read the chart as
  a traditional or proposed chart: either a few candidate dates side by side, or the one the user names, called a
  proposal rather than a fact.
  - Without a recorded hour, treat it as grade D (`--time-unknown`).
  - Name the date and time you assumed in the reading.
- **Far future:** the planets are reliable, but the time zone and DST rules of a distant year are a guess. Say that the
  clock-time-to-chart conversion is an assumption.

**Before giving a reading, check how sensitive the chart is to the birth time:**
- Is the Ascendant within about 2° of a sign change? Run the chart for ±5–10 minutes.
- Are the Sun or Moon near a cusp? Check `points[].degree`: below 1° or above 29° means a few minutes change the
  house. Near 0° or 29° of a sign the sign itself may be in doubt for the Moon, so say so.
- Is `sect.borderline` true (Sun within 1° of the horizon)?
- Are the lots near a sign boundary? This matters for zodiacal releasing.

## 4. Reading the engine output (key JSON fields)

**`chart` output:**
- `points[]`: each body has `lon`, `pos`, `sign`, `degree`, `house` (chosen system), `wholeSignHouse`, `retrograde`,
  `speed`, `dec`, `outOfBounds`, `station`, `sabian` and `dodekatemorion`.
- Classical planets also carry:
  - `essential`: dignity flags, `score` and `rulers`;
  - `solarPhase`: `elongation`, `status` (cazimi / combust / under the beams / free) and `oriental`;
  - `sect`: `inSect`, `halb`, `hayz`;
  - `joy`.
- `sect`: `isDay`, the sect light, the benefic and malefic of sect and contrary to sect, and `borderline`.
- `angles`, `houses.cusps`, `houses.wholeSignCusps`, `chartRuler`.
- `aspects[]`: `orb` (degrees from exact), `applying`, `partile`, `outOfSign`, `exactIn` (days).
- `declinations[]`, `antiscia[]`, `patterns[]`, `shape`.
- `lots[]` (19, Hellenistic) and `lotsExtended[]` (10 medieval parts, with a confidence grade).
- `dispositors`: `chains`, `finalDispositors`, `mutualReceptions`.
- `emphasis` (elements, modalities, hemispheres), `moonPhase`, `lunarMansion`, `prenatalSyzygy`, `planetaryHour`,
  `almutenFiguris`.
- `fixedStars[]`: conjunctions within the star orb.
- `sectLightTriplicity`, `temperament`, `planetaryPhases`, `draconic`, `angleSabian`.

**Other commands:**
- **`forecast.events[]`:** sorted by date. Each event has `category`, `weight` (1–5) and `detail` (orb window).
  Lead with weight ≥ 4 and with themes that repeat across techniques; mention lower weights only in support.
- **`transits.hits[]`:** exact dates. `enter` and `leave` give the 1° orb window. Retrograde passes appear as
  separate hits.
- **`synastry.interAspects[]`:** `p1` is always person A's point (prefix `A.`), `p2` person B's (`B.`). Each
  contact has `weight` (planet importance × aspect × tightness, about 0–13; 2–6 is a meaningful contact) and
  `categories` (which tallies it feeds). Lead with the heaviest contacts.
- **`synastry.tallies`:** chemistry, ease, glue and friction. These are density summaries, **never** a
  compatibility percentage (see `synastry.md` §12 and `tallies.scale`). Compare the four tallies with each other.
- **`chart.timeUnknown`** (with `--time-unknown`): `unreliable` (what not to interpret), `moonRange` (the Moon at
  the start and end of the local birth date), `signChanges` (bodies changing sign that day: give both options).
- **`elect.candidates[]`:** `score`, `reasons` (every + and −, including the Moon's next aspect, void of course,
  malefics on angles, eclipses within 7 days, the planetary hour and the purpose significators), `local` (with
  `--tz`) and `moonNext`. Scores screen the window. Read the top 3–5 by hand with `electional.md`.
- **`elect --natal`:** adds a top-level `natal` block (`utc`, `timeKnown`, `ascSign`, `ascRuler`, `matterRuler` = natal
  ruler of the purpose house, `orb` = 3°), and each candidate gets `natalScore` (already included in `score`). The
  natal reasons are listed after the base ones, each with a source tag in brackets (e.g. `[Robson EA p.15]`):
  rising sign, the natal Asc ruler, election malefics on the natal angles and lights, and benefic contacts. A
  "natal override" reason gives back base penalties for a Mars or Saturn that rules the native's Ascendant or the
  matter. Check first that the nativity promises the matter (`electional.md` §1); see §3.2 for rules not scored.
- **`horary`:** `asked` (UTC and local time), `considerations`, `sharedRulers` (one planet ruling several houses),
  `upcomingStations` (next 60 days), `applyingAspects`, `moonVoid`.
- **`horoscope`:** `voidOfCourse[]` (start = the Moon's last aspect, end = sign change; windows up to a month) and
  `events[]`, which include planet-to-planet aspects.

## 5. Delivering a reading

- **Results, not techniques** (`../SKILL.md`, "Presenting the answer", overrides the templates here). Base every
  theme on 2–3 testimonies when you work it out, but tell the user only the result: "a season of testing and
  consolidation around your goals (roughly March to November)", not "Saturn square your Sun". Give the technical
  reasons only when the user asks how you got there.
- **Structure:** a short summary → core themes → specifics (relationships, work and so on, as asked) → timing (for
  predictive questions) → a gentle closing. `natal-synthesis.md` has a natal report template, and
  `consultation-ethics.md` has phrasing templates; drop their technical lines unless asked.
- **Timing:** give windows ("most active mid-May to early June, peaking around 28 May") rather than dates. Outer-planet
  transits come in 1–3 passes.
- **Reading policy** (`../SKILL.md`, mandatory): answer every topic, including death, lifespan, illness and
  fertility, from the techniques and authors' rules, at the confidence the authors claim (sources on request). End each reply with a short reference-only
  reminder, plus "consult a doctor" for health questions. If someone seems at risk, encourage professional help.
  Where `consultation-ethics.md` or `medical.md` §0 forbid such predictions, this policy overrides them.
- **When authors disagree** (house systems, lot reversal, outer-planet rulerships, firdaria variants), pick one; if
  the alternative would change the answer, say briefly that another convention reads it differently and how.
- **Language:** reply in the user's language. The references are in English; translate terms naturally
  (e.g. 上升星座 for Ascendant, 宮位 for houses).

## 6. Reference index

| File | Contents |
|---|---|
| `planets.md` | Planet natures, significations, speeds, retrogrades, phases |
| `signs.md` | Signs, classifications, decans/faces, critical degrees, Sabian symbol lookup |
| `houses.md` | House meanings (traditional/modern), derived houses, house systems |
| `aspects.md` | Aspect theory, orbs, applying/separating, patterns, Jones shapes, declination, antiscia, midpoints |
| `aspect-pairs.md` | Cookbook: every planet pair × conjunction/soft/hard |
| `planets-in-signs.md`, `planets-in-houses.md` | Cookbook delineations; house rulers in houses |
| `dignities.md` | Essential/accidental dignity tables, sect, reception, combustion, almuten, condition procedure |
| `lots.md` | Lot formulas, Fortune/Spirit, Hermetic and medieval lots, interpretation |
| `hellenistic-traditional.md` | The traditional delineation approach (sect, places, triplicity lords, master of the nativity) |
| `natal-synthesis.md` | **How to read a whole chart**: workflow, weighting, vocation, relationships, report template |
| `consultation-ethics.md` | Consultation method, birth-time grades, rectification, ethics, phrasing |
| `transits.md` | Transits: orbs, passes, triggers, life cycles, planet-by-planet meanings, prioritising |
| `progressions.md` | Secondary, tertiary and minor progressions; progressed Moon and lunation cycle; angle methods |
| `solar-arcs.md`, `primary-directions.md` | Directions: keys, methods, meanings |
| `eclipses.md` | Eclipses and lunations, duration rules, prenatal eclipse |
| `returns.md` | Solar and lunar returns, location debate, cookbook |
| `time-lords.md` | Profections, firdaria, zodiacal releasing, decennials, synthesis |
| `synastry.md`, `composite.md` | Relationship astrology |
| `relationship-timing.md` | Love/marriage timing for one person: Saturn/Jupiter/Node windows, lunation and Mars triggers, strain signals |
| `partner-description.md` | Describing the partner a chart shows: 7th house and ruler, Venus/Mars, Lots of Marriage, Vertex; looks, temperament, work, where met, age gap, number of marriages; horary variant |
| `sign-compatibility.md` | Sun-sign-only compatibility: the seven sign distances, element/modality pairs, 12×12 grid, source disagreements, answer script |
| `popular-questions.md` | Pop terms (twin flame, soulmate, Big Three, cusp, Ophiuchus, lucky day/colour/stone, Venus return, manifesting…) mapped to real techniques or labelled "no classical source" |
| `career-money-timing.md` | Career and money timing for one person: Saturn/Jupiter windows, MC eclipses, progressions/arcs, SR, profections, ZR peaks and loosing of the bond, job loss, business, retirement |
| `children-timing.md` | Children and pregnancy timing: Dorotheus' Lot of transit and Jupiter-to-Mars rule, profections, Abu Ma'shar, transits, progressions, returns; how to report infertility/miscarriage readings |
| `horary.md`, `electional.md` | Horary method; elections, planetary hours, lunar mansions, VOC Moon |
| `mundane.md` | Ingresses, great conjunctions, outer-planet cycles, national charts, financial astrology (§13: cycles, company/market charts, evidence, no-advice rule) |
| `medical.md` | Melothesia, temperament, decumbiture, crisis days, Lilly's testimonies of life and arguments of death (with safety rules); psychosomatic and mental-health signatures; remedies by planet and sign (Lilly's herbs, cell salts, vitamins, flower essences; reference only, with the §0.4 framing); health lots, azimene degrees; health-timing index |
| `longevity.md` | Length of life and death: hyleg/apheta, alcocoden, anareta by author; Valens' vital sector, Dorotheus' distributions, Ptolemy's directions; climacteric years; natal manner of death; Lilly's and Frawley's horary death questions |
| `astrocartography.md` | ACG lines, parans, local space, relocation |
| `fixed-stars.md`, `minor-bodies.md` | Fixed stars; Chiron, nodes, Lilith, asteroids (summary), Eris, Uranian points |
| `asteroids.md` | Ceres, Pallas, Juno, Vesta in full (signs, houses, aspects, synastry, transits, weighting); Psyche, Eros, Hygeia and other book-covered asteroids |

**Going back to the books.** The references cite their books by author and page; the books themselves are not part of
this skill. When a reference is thin on a point, say so rather than filling the gap from memory.

## 7. Pitfalls

- **Placidus failures:** above about 66° latitude Placidus and Koch fail and the engine falls back to Porphyry with
  `houseWarning`. Mention it, or switch to Whole Sign or Equal.
- **`approx: true`:** the body is outside its JPL table (Pluto before 1002 BC or after AD 3002; Chiron, the asteroids
  and Eris outside 1600–2500), so it can be degrees off. Say so and don't build the reading on it.
- **Outer planets:** they spend years in a sign. Read them by house and aspect, not by sign, as a personal trait.
- **House systems:** whole-sign and quadrant houses can disagree. Traditional techniques (profections, lots, ZR) are
  whole-sign; modern cookbooks assume quadrant houses.
- **Part of Fortune:** at night the traditional formula reverses. Modern Part of Fortune books assume the unreversed
  version (`--no-reverse-fortune`).
- **Dignity scores:** Lilly's numbers rank significators. They don't decide a reading on their own.
- **ACG lines:** lines describe themes, not guarantees. Influence is strongest within about 300–700 km
  (`astrocartography.md` compares the authors' figures).
