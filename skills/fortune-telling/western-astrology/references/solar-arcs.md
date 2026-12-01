# Solar Arc Directions

> **Use this file when** you compute or interpret solar arc (SA) directions — moving every natal point forward by the
> secondary-progressed Sun's arc — to time life developments, especially arcs to/from the angles and Sun/Moon, and
> midpoint pictures. Main authority: Noel Tyl, *Solar Arcs* (Cosmobiology/Hamburg-school lineage via Ebertin).
> Combine with `transits.md` (triggers), `progressions.md` (SP Moon, tertiary), `primary-directions.md`.

## Contents
1. Definition and formulas
2. Arc speed, Naibod and the "1° = 1 year" eyeball rule
3. Aspects, orbs, applying/separating
4. Direct arcs, indirect arcs (midpoints), notation and the 90° sort
5. What to look at first
6. Key direct-arc meanings (angles, luminaries, planets)
7. Key midpoint pictures (Tyl's "strong pictures")
8. Tyl's working method: time orb, back flow, integrating transits, SP Moon, tertiary
9. Computation recipe (engine-checkable)
10. Pitfalls and ethics
11. Sources

---

## 1. Definition and formulas

```
SA(t)         = λ☉_prog(t) − λ☉_natal                    # secondary-progressed Sun minus natal Sun (longitude), 0 ≤ SA < 360
λ_SA(X, t)    = λ_natal(X) + SA(t)   (mod 360)           # every planet, node, Asc, MC, Aries Point, midpoint
converse SA   : λ_natal(X) − SA(t)
```
- ☉_prog(t) is the secondary-progressed Sun: Sun's ephemeris position at JD_birth + age_years days (see `progressions.md` §2).
- **All points move by the same arc**, so natal inter-relationships are preserved; what changes is each moving point's relationship to the *fixed* natal chart. (Tyl SA ch.1; Forrest CS: "even outer planets progress — you have a solar arc Pluto")
- Tyl advances "every planet, the nodal axis (in counterclockwise motion), the Midheaven and Ascendant axes" by the arc. (Tyl SA ch.1)
- **Angles — three conventions:**
  - *SA in longitude for both angles* (Tyl's computer practice: add the arc to MC and to Asc directly → the SA Asc is *not* the house-table Ascendant of the SA MC).
  - *SA in longitude for the MC, Asc derived from it* via its RAMC at the birth latitude (Mason DP; keeps the MC–Sun distance constant).
  - *SA in RA for the MC, Asc derived from the directed RAMC at birth latitude.*
  The last two are "progressed angles" methods (table in `progressions.md` §3). State which you use; Tyl's examples (e.g., "Ascendant arc of 31°") use the direct longitude addition.
- SA is technically a **direction** (everything moved uniformly), not a progression (Forrest CS ch.7).

## 2. Arc speed, Naibod, and the eyeball rule

- The true arc grows at the Sun's daily motion: **~57′/yr for births March–September, ~61′/yr October–February**. (Tyl SA ch.1–2)
- **Naibod key** = mean solar motion **0°59′08.33″ = 0.98564733° per year** (Naibod, 16th c.). Tyl's history: Naibod's mean key ignores the individual Sun speed; after ~30 years predictions drifted ~1 year for March–September births. The "solution" (early 20th c.) was to use each person's *actual* progressed Sun — the true solar arc. (Tyl SA ch.1)
- **Degree-for-year** (1°/yr) and **Naibod** are approximations of the true arc; Forrest calls degree-for-year "quick-and-dirty solar arcs".
- **Tyl's eye rule:** arc ≈ age in years; 60′ of arc ≈ 12 months, so **5′ ≈ 1 month**. Correct for speed: slow-Sun births reach an arc of *n*° a little *after* age *n* (≈ +1 year by age 30); fast-Sun births a little before. Example: Queen Victoria (May birth), SA MC→Jupiter arc 17°02′ → exact a month after her 18th birthday, when she became queen; her SA MC was 16′ past exact that day. (Tyl SA ch.2)
- To find the **date** an arc perfects: solve for t where SA(t) = required arc (iterate on the progressed Sun; monotonic, so bisection works). Don't use age = arc except for scanning.

## 3. Aspects, orbs, applying/separating

| Item | Tyl SA | Notes / alternatives |
|---|---|---|
| Aspects used | **Hard only**: conjunction 0°, semisquare 45°, square 90°, sesquiquadrate 135°, opposition 180° | Hamburg/Cosmobiology also emphasize the 4th–8th harmonic. Some astrologers also read SA trines/sextiles — Tyl does not ("the real issue becomes *contact* through arcs, not the nature of the contact"). |
| Orb | **1° total ≈ 1 year: ±30′ ≈ ±6 months** | "Applying (very strong)… separation (not as strong)". Kingpin direct arcs: orb outreach 30′ past and future. |
| Indirect arcs (to midpoints) | same hard set; treat as supporting; ~1-month windows | "Direct arcs should predominate over indirect arcs." |
| Equation notation | **SA X = Y** ("X arcs to hard contact with natal Y"); don't specify which hard aspect | e.g., SA Sun = MC (Elizabeth II: actually an opposition to MC, i.e., conjunct IC) |

Practical orb defaults for this skill: SA to angles/luminaries **±1° listed, ±30′ peak**; SA to planets ±1° listed / ±20′ peak; SA to midpoints ±30′ listed / ±10′ peak.
Parker is stricter still for midpoints: a progression or transit to a midpoint should be **exact**; natal midpoint pictures 2°. (Parker PDF p.77)

## 4. Direct arcs, indirect arcs, the 90° sort

- **Direct arc**: an arced planet/point to a natal planet/point (SA Mars = Asc). **Indirect arc**: an arced planet/point to a natal **midpoint** (SA Neptune = Saturn/Pluto). (Tyl SA ch.3)
- **Midpoint picture** notation: A = B/C means A is in hard aspect (4th/8th harmonic) to the midpoint of B and C. Natal pictures are read with a **90° sort/dial** (all positions mod 90 — conjunction, square, opposition collapse onto one point; 45° and 135° fall at ±45 on the dial). (Tyl SA ch.3; Ebertin T ch.11 on half-sums from Witte/Hamburg School)
- Midpoint formula: mid(B,C) = (λB+λC)/2 on the shorter arc; its opposite point is equivalent on a 90° dial.
- **Discard** any picture with the same factor on both sides (SA Venus = Venus/Saturn; Pluto = Uranus/Pluto). (Tyl SA appendix)
- **Sun/Moon midpoint** "should be noted on every horoscope": a planet configured with it dominates the personality; any arc/transit to that planet is also an arc/transit to Sun/Moon. (Tyl SA ch.3)
- **Aries Point** (0° cardinal, 0°/90° on the dial): arcs/transits to it bring public/world exposure (Tyl mentions it repeatedly, e.g., "Cancer Aries-Point Ascendant").
- Many indirect pictures occur at stressful times and some contradict each other or are impossible for the person's age/life — "common sense must prevail". (Tyl SA ch.4)

## 5. What to look at first

1. **Arcs involving the angles** (SA planet = Asc/MC and SA Asc/MC = planet). Tyl: "in predictive astrology there is nothing more important than the Angles… nothing vitally important in life development occurs without angular contact — or contact with the Sun or Moon." The MC tells "the time", the Asc "the place".
2. **Arcs involving the Sun and Moon.**
3. Direct planet-to-planet arcs, especially those involving natal rulers of key houses (Tyl uses rulerships to route the theme — ch.4 "Rulerships").
4. **Two or more arcs at the same arc length** (same age) = a highlighted period; then ask for the exact computation.
5. Indirect arcs to strong natal midpoints (Uranus/Pluto, Saturn/Pluto, Jupiter/Pluto, Sun/Moon).
6. **Early-life arcs** (first ~14–15 years: e.g., arcs of Pluto/Mars to the Asc at 14–16) to understand formative development, then the arcs to the present ("back flow").

## 6. Key direct-arc meanings (Tyl SA appendix "Natal Midpoint and Solar Arc Analysis Directory", paraphrased)

Read "X = Y" as the arcing X reaching natal Y (or vice versa where marked). These are Ebertin-derived word-images modernized by Tyl; they ignore houses/rulerships — add those from the chart.

### 6.1 Angles
**Framing for MC contacts** (de Montfort, after Ebertin and Vivia Jayne): the MC is a **public point** — no direction or progression to
it stays private. A conjunction to the MC (SA/progressed MC to a natal planet, or a planet to the natal MC) marks the end of one cycle
and the start of the next: a period of fulfilment that harvests what was sown before. Read it as the **MC/IC axis**: what moves career
and status echoes in home and family (and, in youth, the parent who defines the public self). Most people get at least one such contact. (deM pp.1–2)

| Arc | Gist |
|---|---|
| Sun = MC | Ego recognition, potential "glory", fulfillment; usually successful (Schwarzkopf's Time cover; Elizabeth II became queen under SA Sun = MC/IC) |
| MC = Sun | Professional fulfillment; getting what one deserves |
| Moon = MC | Finding one's position, often through the profession; emotional investment in status |
| Jupiter = MC | Success, recognition, good fortune, sense of purpose; often marriage (Victoria's accession) |
| Saturn = MC | Major change in family or profession; concerns within the extended family; "the father figure"; an extremely important developmental period — **Tyl's word-image includes possible death concerns; never relay that literally** |
| Uranus = MC | Extraordinary time; sudden change of direction; job/status upheaval; in childhood reorganization of the early home |
| Neptune = MC | Very important time; risk of ego "wipe-out", loss of identity in situations (incl. substances) — but also success through the arts/ideals |
| Pluto = MC | Dramatic change of perspective "practically assured"; major job adjustment; identity transformation |
| Mars = MC | Action, change of status, assertive ego |
| MC = Mars | Recognition with growing responsibility; change of status |
| Venus = MC | Love-union, marriage, fulfillment (Sun/Venus page: MC = love-union) |
| Sun = Asc | Recognition; being seen for who one is |
| Asc = Sun | Identity tested and clarified through others' reactions |
| Mars = Asc | Fighting spirit; (Asc = Mars) robustness; arguments; accident/surgery possibilities with other testimony |
| Saturn = Asc | Controlled or inhibited personality; possible illness — counsel care, not alarm |
| Asc = Saturn | Maturity, control and patience shown openly |
| Uranus = Asc | Major new start; high probability of relocation |
| Neptune = Asc | Heightened sensitivity/impressionability, spiritual projection, ego loss (Schwarzkopf's illness period two years before Sun = MC) |
| Pluto = Asc | Extremely important time: dramatic change of perspective, identity transformation, relocation, taking command — a life milestone |

### 6.2 Luminaries and planets (selection)

| Arc | Gist |
|---|---|
| Sun = Moon / Moon = Sun | Male–female; illuminated needs and relationships; "seeing the light" (Elizabeth II met Philip under SA Sun = Moon at 13) |
| Sun = Mercury | Illumination of intelligence; ideas, plans |
| Sun = Venus | Romance, love relationship, aesthetics; marriage; birth |
| Venus = Sun | Idealization, feeling love, artistic touch |
| Sun = Mars | Energy applied vigorously |
| Mars = Sun | Feeling attacked; possible accident; intensified sex drive; surgery |
| Sun = Jupiter / Jupiter = Sun | Optimism, success, expansion |
| Sun = Saturn | Ambition tested; responsibility; importance of the father |
| Saturn = Sun | Difficulty, overwork, depletion, confinement |
| Sun = Uranus | Independent, revolutionary spirit; being oneself |
| Uranus = Sun | Intensified ego; excited relationship state; possible break-up (Tyl's own dominant arc in 1999–2000) |
| Sun = Neptune | Sensitivity, imagination; possible befuddlement |
| Neptune = Sun | Sense of ego loss; hypersensitivity; spiritual possibilities |
| Sun = Pluto | Power needs; new perspectives confirmed |
| Pluto = Sun | Powerful force for major change; identity change |
| Pluto = Saturn / Saturn = Pluto | Heavy, drastic; threat of loss; hard work out of difficulty (Tyl's agency breakdown at 48½) |
| Venus = Uranus / Uranus = Venus | Sudden romantic meetings, excitement; instability in love |

For other pairs, construct the image from the two planets' principles (Tyl insists the images are to be *understood*, not memorized — there are 1,000+).

## 7. Key midpoint pictures (Tyl SA ch.3 "Some Key Arc Pictures")

Strong pictures usually combine an outer and an inner planet; "Asc = Saturn/Pluto probably packs more of a wallop than Venus = Mercury/Mars."

| Midpoint | Theme | Planet-specific notes (Tyl) |
|---|---|---|
| **Uranus/Pluto** | Upheaval, reversal, change; tables turned; new perspective | Sun there: urge for independence/nervous tension, "turned on for a month or two" when arced, with long consequences; Moon: change through applied force; Asc/MC: active force, rise to leadership; "often startling", stronger than most midpoints |
| **Saturn/Pluto** | Loss; heavy, drastic; hard work to extricate; potential self-undoing | Sun: threat to health; Moon: coldness, renunciation; Mercury: depression; Venus: troubled loss of love; Mars: suppressed frustration; Jupiter: trouble with authority; Uranus: brutal effort to establish a new order; Neptune: "being doubted, not seen for who one is"; Node: shared suffering; Asc: sadness, mourning; MC: hard work to rise again, major separation as last resort |
| **Jupiter/Pluto** | Gain; "extraordinarily reliable suggestion of success and wealth" (natally and when activated) | Tyl's career launches and his proposal of marriage coincided with arcs to his Jupiter/Pluto |
| **Depression set** | Vulnerability to depressive states (natal or by arc/transit): Neptune = Mercury/Saturn; Saturn = Neptune/Pluto; Pluto = Saturn/Asc; Asc = Saturn/Pluto (plus Saturn–Mercury contacts and 12th-house emphasis) | Tyl urges astrologers to learn about depression; **refer to mental-health professionals; never diagnose** |
| **Venus pictures** | Romance/relationship timing (Venus with Sun/Moon/Mars/Jupiter/Node/MC midpoints) | Tyl: prerequisites (self-worth, communication, openness) matter more than the measurement; therapy may come first |
| **Sun/Moon** | Personality center; planets on it dominate | Arcs/transits to it are life-relevant |

## 8. Tyl's working method

### 8.1 Preparation (Tyl SA ch.3, condensed)
1. Natal wheel with degrees clearly printed; aspect grid; **90° sort**; Sun/Moon midpoint noted.
2. Double-ringed **solar arc chart** for the consultation date; add the **secondary-progressed Moon**.
3. A **two-year projection** of hard transits and arcs (direct + indirect).
4. Mark key arcs by eye — first the angles; reconstruct the formative years (to ~15), college transition, then the arc-and-transit history to the present.
5. Barebones analytical notes; a "schedule of development".

### 8.2 Time orb (ch.4)
The **direct arc is the kingpin**; its window is ±6 months (30′). Within that window, look for **transit triggers** (partile or applying), **SP Moon** hits, and **indirect arcs** for the mood/parallel concerns. Application is usually more pronounced than separation. Example structure: two companion arcs (Saturn = Asc, Mars = Sun) partile in March–April + transits in Feb/Mar and May/June + an SP Moon hit in February → March as target; indirect arcs describe gloom, then recovery.

### 8.3 Back flow (ch.4)
Define a **target time ahead** (from the client's stated plan and the strongest arc), then work backward to the present to find the "stepping-stones" (intermediate arcs/transits). Ask the client: "What do you project for yourself in the next 6 months to a year?" — measurements are tested against plausibility.
**Gradualism** (Tyl SA pp.199–201): the norm is a build-up across those stepping-stones, so state the partile date with circumspection
and widen it to a week or a month. Events exactly on the partile day are exceptions, likelier in a "time-tuned" chart that has responded
on the day before (Tyl's own: transiting Saturn ☌ his 7th-house Sun ended a relationship at supper on the exact day). Use the peak week
for counsel — Tyl's "power of suggestion": tell the client how to conduct themselves then.

### 8.4 Integration rules
- "There will almost invariably be a major transit to trigger the suggestion of the Solar Arc"; the **SP Moon refines** the month (Victoria: SP Moon on the MC + transiting Jupiter opposite natal Jupiter in the arc month). (Tyl SA ch.2)
- Tyl's transit practice: the final direct pass of a triple Saturn transit is "usually the strongest"; transiting Saturn to natal Moon "almost always spells out an architecture of advance in one's work".
- **Arc degrees are trigger points** (Leo PH p.209 [Trad], said of directions generally): while an arc is in orb, both the arced point's
  current degree and the natal point it contacts (and their opposite points) are sensitive — a transit, lunation or eclipse there tends to precipitate the arc.
- **Tertiary progressions** collect several measurements into a day: watch the TP Moon (≈3.5–4°/week of real time) crossing/squaring an angle or making conj/sq/opp to a key planet; orbs <2°, hard aspects only; shift the TP date to "perfect" the TP Moon contact inside the cluster. (Tyl SA ch.6; see `progressions.md` §10)
- **Rectification**: SA contacts to the angles are Tyl's main rectification lever (ch.7); 1° of MC ≈ 4 min of birth time ≈ 1 year of arc timing.

## 9. Computation recipe

```
inputs: natal JD_b (UT), natal positions λ_i (planets, nodes, Asc, MC, optional midpoints), target window [T1, T2]
for each month t in window:
    age   = (t − JD_b)/365.2422
    SA    = norm360( Sun(JD_b + age) − Sun(JD_b) )
    for each moving point i and each fixed natal point j (j ≠ i):
        d = norm180( (λ_i + SA) − λ_j )            # signed separation, −180..180
        for each aspect a in {0,45,90,135,180}:
            if | |d| − a | ≤ 1.0°: record (i, j, a, orb = |d| − a signed by applying/separating)
    for each moving point i and natal midpoint (j,k), j,k ≠ i: same with 90°-dial distances
solve exact date for each recorded hit by bisection on SA(t) − required_arc
```
- "Applying" for a directed point: the arc still needs to grow to perfect the aspect (SA increases monotonically).
- Converse arcs: use λ_i − SA.
- Compute with the engine where available and compare; report the angle convention used.

## 10. Pitfalls and ethics
- **Using age = arc for dates** (off by up to ~1 year by age 30 for slow-Sun births) — compute.
- **Soft aspects**: Tyl's method does not use trines/sextiles; if you add them, label as non-Tyl.
- **Over-reading indirect arcs**: they are supporting color; direct arcs lead.
- **Birth-time sensitivity** for arcs to/from angles (4 min ≈ 1°).
- **Death/illness/accident word-images** (Saturn = MC "death concerns", Mars = Sun "accident/surgery", Saturn/Pluto "loss"): these come from Ebertin-style keyword lists. Never state them as predictions; translate into "a demanding period around family/career responsibilities", "take care with physical risk", and refer health questions to professionals. Tyl himself frames measurements as guides to discussion, using "common sense" and the client's reality.
- **Not available locally:** Ebertin's *Combination of Stellar Influences* (the source of the word-images) is cited by Tyl but is not in the library; a separate midpoints book (Michael Munkasey, *Midpoints: Unleashing the Power of the Planets*, `70502869-Midpoints-Unleashing-the-POwer-Of-The-Planets.txt`) exists and can supplement midpoint meanings.

## Sources

| Shorthand | Work | Local file |
|---|---|---|
| Tyl SA | Noel Tyl, *Solar Arcs: Astrology's Most Successful Predictive System* (Llewellyn) — chs. 1–7, Appendix 2 directory | `162839269-TylNoel-Solar-Arcs.txt` |
| Forrest CS | Steven Forrest, *The Changing Sky*, ch.7 (other progression systems) | `AR___OceanofPDF.com_The_Changing_Sky_-_Steven_Forrest.txt` |
| Ebertin T | Reinhold Ebertin, *Transits – What Days Favor You*, ch.11 (half-sums, Witte) | `544240763-Reinhold-Ebertin-Transits-What-Days-Favor-You-...txt` |
| Mason DP | Sophia Mason, *Delineation of Progressions* (SA-type MC convention) | `734393744-Delineation-of-Progressions-Sophia-Mason.txt` |
| deM | Gregory J. de Montfort, "Conjunctions to the Midheaven" (web article after Ebertin and V. Jayne) | `118964563-Conjunctii-la-MC.txt` |
| Parker | Julia & Derek Parker, *Parker's Astrology* (earlier DK ed.; PDF pages) — midpoint orbs | `AR___OceanofPDF.com_Parkers_Astrology_-_Julia_Parker.txt` |
| Leo PH | Alan Leo, *The Progressed Horoscope*, ch.XVII (OCR; PDF p.209) | `2015.128064.The-Progressed-Horoscope.ocr.txt` |
