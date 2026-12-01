# Natal Synthesis — How to Read a Whole Birth Chart

> **Use this file when** you have a computed natal chart and must turn it into a coherent reading or written
> report. It gives an ordered workflow (data check → structure → emphasis → patterns → themes), the formulas the
> engine should match, weighting heuristics, how to blend traditional and modern layers, how the major modern authors
> approach a chart, topic procedures (vocation, relationships, parents, money, education), and a report template.
> Cookbook meanings live in `planets-in-signs.md`, `planets-in-houses.md`,
> `aspects.md`; presentation and ethics in `consultation-ethics.md`.

## Contents
0. Philosophy in one paragraph
1. The workflow at a glance (checklist)
2. Step-by-step detail
   2.1 Data & birth-time reliability · 2.2 Sect · 2.3 Chart ruler & its condition · 2.4 Luminaries (Sun–Moon blend)
   2.5 Angles & angular planets · 2.6 Emphasis: element, modality, polarity, hemisphere, quadrant, stellium
   2.7 Chart shape (Jones patterns) · 2.8 Dispositor chain & final dispositor · 2.9 Aspect patterns
   2.10 Retrogrades & stations · 2.11 Lunar nodes · 2.12 Part (Lot) of Fortune · 2.13 Vocation indicators
   2.14 Relationship indicators · 2.15 Theme-finding: the "three repetitions" rule
   2.16 Other topics: George's topic method, parents (incl. their deaths), children and fertility, money screens,
   education; length of life → `longevity.md`
3. Weighting heuristics (scoring table)
4. Blending traditional and modern layers
5. Author approaches: Tyl, Forrest, Arroyo, Green, Greene, Herring, Jones, Hickey/Oken/Lofthus
6. Natal report template
7. Common pitfalls
8. Sources

---

## 0. Philosophy
A chart is not read by adding up cookbook sentences. Tyl: illumination comes from "an artful synthesis of several
or many" measurements, framed humanistically — ask "how many measurements do we need to begin a meaningful
conversation?" (Tyl GAC). Herring: a chart usually has **one central theme (two at most)** that many separate
placements support; you discover it when you notice you are repeating yourself (Herring EA). Oken: no single factor
gives the portrait; tabulate first, interpret second (Oken ACA). Arroyo: the chart shows energy potentials, not the
specific manifestation; inner attitude cannot be read from the chart alone (Arroyo AKT).

---

## 1. Workflow at a glance

| # | Step | Output you should write down |
|---|---|---|
| 1 | Verify data; rate birth-time reliability (A–D) | Which factors are safe to use (houses/angles/Moon degree) |
| 2 | Sect (day/night) | Benefic & malefic of sect; luminary of sect |
| 3 | Ascendant, chart ruler, its condition | 1–2 lines on approach to life + "where the life's energy goes" |
| 4 | Sun–Moon blend (sign, house, phase, aspects) | Core energy + reigning need sentence |
| 5 | Angles: MC/IC/Asc/Dsc signs, angular planets | Public direction, roots, relating style; dominant planets |
| 6 | Emphasis: elements, modalities, polarity, hemispheres, quadrants, stelliums | "Weight" summary; missing/overloaded element |
| 7 | Chart shape (Jones) | Temperament type + focal planet (handle/leading/rim) |
| 8 | Dispositor chain; final dispositor; mutual receptions | Who "runs" the chart |
| 9 | Major aspects & patterns (T-square, grand trine, yod…) | Developmental tension networks; talents |
| 10 | Retrogrades, stations, combust/cazimi, peregrine planets (say which sense: Tyl = **unaspected**; [Trad] = no essential dignity) | Special "brush strokes" |
| 11 | Nodal axis (+ planets conjunct/square), Pluto (evolutionary layer if used) | Growth direction |
| 12 | Lot of Fortune (and Spirit) | Material/bodily fortune; spirit/agency |
| 13 | Vocation indicators | 2–4 vocational themes |
| 14 | Relationship indicators | Needs, patterns, what is projected |
| 15 | Theme list → keep those repeated ≥ 3 times | 1 core theme + 1–2 subthemes |
| 16 | (If asked) current timing — transits/progressions/solar arcs/profection | Only after the natal portrait |

---

## 2. Step-by-step

### 2.1 Data and birth-time reliability
Ask for date, time, place, **and the source of the time** ("How do you know?" — Tyl asks every client; GAC, SA).

| Grade | Source of time | Safe to use |
|---|---|---|
| A | Birth certificate / hospital record (note: even these can be written down late — Tyl SA) | Everything, incl. house cusps, degree-level angle work |
| B | Baby book, family bible, parent's clear memory to the quarter hour | Angles approximate; houses OK except planets within ~5° of cusps |
| C | "Morning", "around 3", rounded hour | Ascendant sign maybe; prefer whole-sign houses; flag every house claim |
| D | Unknown | No houses/angles/Lot of Fortune/Moon degree precision; use solar (Sun-on-Asc) or noon chart; say so |

Red flags: times with seconds (probably another astrologer's rectification — Tyl SA); rounding to :00/:15/:30
(common before WWII in Europe — Tyl SA); births near midnight (date error); DST/war-time zone errors; old local mean
time. Let the engine handle time zones; never hand-guess historical offsets.

Sensitivity rules (for the agent):
- MC moves ~1° per 4 minutes of clock time; Ascendant speed varies (fast in signs of short ascension, slow in long
  ascension; extreme at high latitudes).
- Moon moves ~12–15° per day (~0.5°/hour): its sign can change for an unknown-time birth — compute at 00:00 and
  23:59 local; if the sign differs, give both readings.
- Above ~66° latitude, Placidus/Koch can fail; use whole-sign or Porphyry/equal.
- Whole-sign houses only change when the Ascendant changes sign — more robust to time error (Hand WSH).

### 2.2 Sect
**Rule:** if the Sun is above the horizon (between Descendant and Ascendant through the MC, i.e. in the upper half of
the chart; altitude > 0°) → **day chart**; otherwise **night chart** (Brennan HA; Brennan & co. *Sect in Astrology*).

| | Day chart | Night chart |
|---|---|---|
| Luminary of sect | Sun | Moon |
| Benefic of sect (most helpful) | Jupiter | Venus |
| Malefic of sect (more constructive) | Saturn | Mars |
| Malefic contrary to sect (most difficult) | Mars | Saturn |
| Mercury | Diurnal when it rises before the Sun (oriental); nocturnal when it sets after (occidental) | same |

Edge case: Sun within ~1–2° of the horizon — sect is ambiguous; Brennan notes the operative range below the horizon is
"a matter of ongoing research". Report both and weight less. **[Mod]** psychological astrology usually ignores sect;
mention it in the traditional layer only.

Hand's *Night and Day* extends sect to all planets (e.g. upper/lower hemisphere and oriental/occidental conditions);
use only if the user asks for deeper traditional detail (Hand ND).

### 2.3 Ascendant, chart ruler, and its condition
- Ascendant sign = style of approach, first reactions, body/vitality [Trad], persona [Mod]. Planets within ~5° of the
  Ascendant (esp. in the 1st) colour the whole chart (Oken ACA).
- **Chart ruler** = traditional domicile ruler of the Ascendant sign (modern co-rulers for Scorpio/Aquarius/Pisces
  as a second layer). Its **house** = where the life's energy is poured; its **sign** = how (Avelar & Ribeiro OHS;
  HRH).
- **Condition checklist** (traditional; see dignities reference): essential dignity (domicile/exaltation/
  triplicity/term/face vs detriment/fall/peregrine); house strength (angular/succedent/cadent; averse to Asc?); sect;
  direct/retrograde/stationary; speed; solar phase — combust (< ~8.5° from Sun), under the beams (< ~15°), cazimi
  (< ~0°17′); aspects from benefics/malefics; reception from its dispositor.
- If the ruler aspects the Ascendant itself the person identifies easily with its agenda; Café Astrology notes ruler
  square the Ascendant → inconsistency in self-presentation (HRH).
- **George's "Level 2" reading of the ruler** (AAS pp.86–88; condition read as life direction):
  1. Is the ruler's **sign** configured to the Asc sign by a Ptolemaic aspect (whole-sign)? Yes = a "line of
     communication" between helmsman and helm, so directed progress is possible. In **aversion** (2nd, 6th, 8th or
     12th sign from the Asc) = the life can drift or be taken off course.
  2. Domicile/exaltation = ample resources; detriment/fall = short of resources or respect. 3. If weak by sign, can
     its own dispositor help it? 4. Angular/succedent/cadent = how much focus goes toward the destination.
  5. Benefic (conj/trine/sextile from Venus, Jupiter) vs malefic (conj/square/opp from Mars, Saturn) witnesses.
  6. Retrograde: [Trad] results come later or are "taken back"; [Mod] an internalised, individual path.
  7. Under the beams = its own significations diminished. 8. A Moon applying to it assists.
  Then write the life-direction sentence (George pairs it with the Sun–Moon "life purpose", AAS ch.5).
- **Further traditional tools, kept in their home files:** Obert's whole-chart dignity scan (7 steps, run before
  judging single planets; "two minor dignities ≈ one major") in `dignities.md` §17; the Ascendant ruler by house,
  aversion, Paulus' 3° mitigation and George's counselling advice (if efforts keep failing, look to Fortune's lord and
  the sect light's triplicity lords; read all the rulers together, never one factor) in `hellenistic-traditional.md` §8a.

### 2.4 Luminaries — the Sun–Moon blend
- Tyl's core sentence: **Sun = the energy one uses to live; Moon = the "reigning need" that leads the personality
  toward fulfilment**; write a blend line ("the energy to X fuels the need to Y") (Tyl GAC; reigning needs by Moon
  sign are in `planets-in-signs.md` §4).
- Then modify by aspects to Sun and Moon (Tyl: aspects "temper, modify, enhance, jar" the blend) and by houses.
- Lunation phase (angle Moon − Sun, 0–360°): new (0–45), crescent (45–90), first quarter (90–135), gibbous
  (135–180), full (180–225), disseminating (225–270), last quarter (270–315), balsamic (315–360) — Rudhyar's
  lunation types (Rudhyar LC) give a temperament overlay; use lightly.
- **Forrest's lunar-phase layer [Mod/Evol]** (BoM; he weights phase as heavily as Moon sign and house, p.35). Same
  45° divisions as Rudhyar, but very different keynotes (e.g. Rudhyar's disseminating "teacher" vs Forrest's 225–270°
  "Shaman") — name the school you use.
  - **Waxing (0–180°)** = orientation to *doing*: eager, trusting, future-facing; virtues faith and energy; shadow
    naive, intrusive. **Waning (180–360°)** = orientation to *being*: reflective, cautious, past-aware; virtues
    wisdom, humility, forgiveness; shadow resigned, fatalistic; often happier in the second half of life (pp.103–105).
  - **Dark half (270°→90°, through New)** = inward, archetypal, idealistic, otherworldly (shadow: ungrounded,
    fanatical); **bright half (90°→270°, through Full)** = engaged, social, nurturing (shadow: enmeshed,
    overextended) (pp.107–111).

  | Phase (Forrest) | Name | Gist |
  |---|---|---|
  | 1 New 0–45° | The Living Symbol | Presence, charisma, becomes symbolic to others; naive, vague |
  | 2 Waxing Crescent 45–90° | The Extremist | Hunger, drive, imbalance; success and its costs |
  | 3 First Quarter 90–135° | The Crusader | Self vs group, causes, battles, sacrifice |
  | 4 Waxing Gibbous 135–180° | The Helper (Lover) | Service, partnership, co-creation, teamwork |
  | 5 Full 180–225° | The Human Being | Committed, sometimes inescapable involvements; family complexity, caregiving |
  | 6 Waning Gibbous 225–270° | The Shaman | Deep inner work, surrender, help around crisis; ego humbled |
  | 7 Last Quarter 270–315° | The Pilgrim | Longing, solitude, graceful endings, art as inner search |
  | 8 Waning Crescent 315–360° | The Ghost / Mystic Wanderer | Psychic sensitivity, ancestors, clean endings |

  (Forrest BoM pp.144–190; each chapter adds "Shadow" and "Evolutionary Intention" sections.)
- Other lunar-phase layers, kept in their own files: the Hellenistic phases of the Moon from the Sun [Trad]
  (`aspects.md` §10.4) and Hand's Triple-Goddess archetypes [Mod/mythic] (`planets.md` §8.4). Name the scheme you use.
- **Moon speed** (Forrest BoM pp.48–50): mean 13°10′35″/day, range ≈ 11.6°–14.8° (compare the positions 12 h either
  side of birth). Fast Moon = quick to trust and connect, initially revealing, fast processing (may jump to
  conclusions), reflexive "yes"; slow Moon = guarded, careful, resists change, notices detail, reflexive "no". Ignore
  for roughly the middle half of the range; never equate speed with intelligence.
- **Moon near a sign boundary:** software gives the geocentric Moon; the topocentric (parallax) Moon can differ by up
  to ~1°, enough to change sign or degree symbol and shift Moon-based timing. Forrest is undecided which to use
  (BoM pp.43–44) — flag any natal Moon within ~1° of a cusp and read both signs.
- Traditional layer: luminary of sect's condition matters for overall vitality and fortune.

### 2.5 Angles and angular planets
- MC sign/ruler = public direction, vocation (see 2.13). IC = roots, private base, end of matters. Dsc = what is
  sought in/projected onto others. Asc = approach.
- **Angular planets** (≤ ~8–10° to an angle; tightest ≤ 3°) are among the strongest in the chart (Herring EA;
  Gauquelin's research zones are just *past* the rising and culminating points — Gauquelin CC; his planet→profession
  table is in §2.13). Treat a planet conjunct an angle as a chart signature.
- **Most elevated planet** (closest to the MC): has a marked influence at some point in life (Mason YYA p.4).
- **Aries Point** (0° of cardinal signs): Tyl reads planets/midpoints there as projection into the public eye (GAC;
  VN).

### 2.6 Emphasis — elements, modalities, polarity, hemispheres, quadrants, stelliums
**Counting scheme (heuristic, consistent with Oken's order of importance: luminaries > Asc, its ruler, MC and its
ruler > other planets; nodes and Fortune "relatively unimportant" for this — Oken ACA):**

| Factor | Points |
|---|---|
| Sun, Moon, Ascendant | 3 each |
| MC | 2 |
| Mercury, Venus, Mars | 2 each |
| Jupiter, Saturn | 1 each |
| Uranus, Neptune, Pluto | 0.5 each |
| Chart ruler | +1 bonus |

Total ≈ 23.5. Dominant element/modality ≈ ≥ 35% of points; **lacking** = ≤ 1 point or no personal planet there.
(This exact weighting is this file's heuristic; authors differ.)

- **Elements** fire (spirit/enthusiasm), earth (practicality), air (thought/relationship), water (feeling) — Herring
  EA. An **empty element** is often more telling than a strong one; it may be overcompensated or sought in partners.
  Arroyo built his practice on elemental balance (Arroyo AKT and his *Astrology, Psychology & the Four Elements*,
  not in this library).
- **Missing element — Martin's rules [Mod]** (MtP2 pp.257–270, 278). A deliberately different count from the table
  above: **only the seven traditional planets** (no angles, outer planets, nodes, Chiron); two planets in an element is
  average, not a lack. A lone outer planet/Chiron/node in an element expresses it impersonally and archetypally.
  Earth *houses* or an angular Saturn do **not** supply missing earth (likewise water houses/Neptune for water).
  A lack acts like a complex — compulsive, humourless, harsh over-striving, often projected onto partners:
  - no fire → "false fire": a fanatical, exhausting drive for recognition, meaning, risk;
  - no earth → despises yet craves authority, money, status; obsessive about body/work/food;
  - no air → rigid opinions, wants to be respected as intelligent, mistrusts experts;
  - no water → feelings erupt or are dramatised, theorised or "worked with" instead of felt.
  Combine a missing element with a missing mode to name the problem sign (no earth + no mutable → Virgo issues).
  **Consultation tip:** don't tell a client they "lack" an element — expect denial; describe the striving, and its
  gift (Martin: great achievements often come from the gap).
- **Modalities**: cardinal (initiating), fixed (sustaining), mutable (adapting). Oken's Kennedy example: Sun, Moon,
  Asc all mutable outweigh a numerical cardinal majority — luminaries/Asc decide ties (Oken ACA).
  - **Client-friendly role vocabulary (Edut AA, audiobook):** cardinal = *Innovator* (initiates the idea), fixed =
    *Authority* (builds and systematises it), mutable = *Maven* (communicates and promotes it) (1:07:48); two-mode
    blends are named too (e.g. "Authority-Maven", 0:47:24). In love: fixed-dominant = secure, loyal attachment but may
    stay too long in an unsatisfying situation and process breakups slowly (0:57:45); cardinal-dominant = needs
    autonomy, "doesn't always have a type" (0:51:14). Pop-level [Mod]. **Don't copy their count**: the "IAM" profile
    counts 13 points with equal weight — Sun, Moon, Asc, Mercury–Pluto **and both Nodes** (1:20:02; noon if the time is
    unknown, 0:28:45). Both Nodes always share a modality, so the nodal axis is double-counted, and generational outer
    planets weigh as much as the Sun. Use the weighted table above and borrow only the role words.
- **Polarity**: projective (fire/air) vs receptive (earth/water) (Herring EA).
- **Hemispheres** (houses): eastern = 10–12 & 1–3 (left), western = 4–9 (right), southern/above = 7–12, northern/
  below = 1–6.

| Emphasis | Common modern reading (Herring/Sasportas) | Tyl's diagnostic question (GAC) |
|---|---|---|
| East (Asc side) | Self-directed, initiates own circumstances | "Much defensiveness — why?" |
| West (Dsc side) | Other-oriented, life shaped through relationships | "Being taken advantage of / giving self away — what need to be accepted?" |
| South (above) | Public, objective, outer achievement | "Swept by life's winds, vulnerable — why?" |
| North (below) | Private, subjective, personal foundations | "Unfinished business in the early home — what was it?" |

Tyl also: a group of retrograde planets in one hemisphere calls attention to the *opposite* hemisphere (GAC).
Use ≥ 7 of the 10 planets in one hemisphere as "emphasis"; 6 is mild.
**Why it works (Martin MtP2 pp.29–32):** with the planets crowded into one hemisphere, the houses of the *opposite*
hemisphere are ruled by planets in the crowded one, so that territory stays "unfamiliar". Below-horizon emphasis:
the outer/public world never fully fulfils; above: the private inner world is awkward; east: relationships are the
puzzle (such clients usually consult about relationships), though it is easier to leave destructive ones; west:
defining oneself outside relationships is the puzzle. No orientation is better than another.

- **Quadrants** (1–3 self-development, 4–6 personal expression/foundations, 7–9 relationship and social
  understanding, 10–12 public/collective) (Sasportas H; Herring EA).
- **Three phases of houses** (Martin MtP2 pp.32–33, after Sasportas): 1–4 personal ("me-in-here"; development,
  security), 5–8 social ("me meets you"; relationships), 9–12 universal ("us"; contribution to the whole). Within
  each phase: fire house (enthusiasm) → earth (consolidate) → air (understand) → water (withdraw and digest).
- **Stellium** (Cunningham SH): **4+ planets in one sign** (sign stellium) or **4+ in one house** (house stellium);
  she does not accept "three's a stellium", though she grants triple conjunctions special status. Strength factors,
  in rough order: number of planets; closeness (conjunctions); same sign *and* house; within 10° of Sun, Moon, Asc or
  MC; includes outer planets ("considerably stronger"); part of a T-square/grand trine/yod; includes the ruler of the
  sign/house. Split across two houses/signs dilutes. A strong stellium is a life "mission" area.
  - **House stellium across two signs** (SH pp.89–90): the first sign (usually the one on the cusp) sets the tone
    when something new arises; if it holds only one planet, the approach switches abruptly to the majority sign
    (confusing to self and others; a feeling of repeatedly starting over during slow transits). The minority planet
    is a check and balance (Capricorn realism tempering Sagittarius optimism). Common in 1987–89, 1995–96, 2010–12
    births.
  - **Empty houses** multiply with stelliums (SH pp.92–95): an empty house is compensated by planets in its natural
    sign (empty 2nd but several Taurus planets) or met through the stellium house (friends found among co-workers
    with a 6th-house stellium); slow transits through an empty house bring years of new demands there. Balance a
    stellium through the **opposite house** (10th stellium → invest in home life); oppositions from planets there can
    feel as if they block the mission.
- **The big overpowers the small** (Herring EA pp.350–351): when a heavily supported combination (Sun + Moon in
  Capricorn, Cancer rising) conflicts with a lone contrary placement (Jupiter in Aries), the lone need is usually
  subverted, not erased — it surfaces where risk is small or controlled. Point it out and help the client give it a
  voice; don't average the two.

### 2.7 Chart shape — Marc Edmund Jones's seven patterns
Use the 10 planets Sun–Pluto only (Jones). Classify by best fit; Jones himself resolves borderline cases by the
most distinctive feature (Jones GHI).

| Pattern | Rule (operational) | Temperament keyword (Jones) | Focal point |
|---|---|---|---|
| Splash | Planets spread around the wheel, most signs occupied; even a square-sized gap can still be splash | Universal interests, scattered | None — breadth |
| Bundle | All planets within a trine (≈ 120°) | Concentrated, specialised, self-contained | Leading (first clockwise) planet |
| Locomotive | All within ≈ 240°, leaving an **empty trine** | Driving, self-motivated power | Leading planet at the clockwise edge of the empty space |
| Bowl | All within an opposition (≈ 180°); "rim" = defining opposition | Self-contained, senses something missing; mission | Rim planets; leading planet |
| Bucket | Bowl + one isolated **handle** (singleton) roughly opposite | Channelled talent through the handle planet | Handle planet's sign/house |
| Seesaw | Two roughly opposed clusters with empty spaces between (rule of thumb ≥ 60° each) | Weighing alternatives, oscillation, awareness of opposites | Axis of the groups |
| Splay | Irregular clusters; whatever fits no other type | Individualistic, uneven, intense in chosen areas | Strongest cluster |

**Jones's second step — the four planetary pairs ("lines of self-determination", GHI pp.132–185).** Read the major
aspect (conj, sextile, square, trine, opposition only) between each pair; minor aspects only if no major one exists.

| Line | Pair | Polarity |
|---|---|---|
| Vitality | Sun–Moon | Will/purpose vs response/acquiescence |
| Personality | Jupiter–Saturn | Enthusiasm, spending oneself vs sensitiveness, withdrawal |
| Efficiency (practical affairs) | Mars–Venus (Mercury an extra member) | Initiative vs valuation |
| Culture | Uranus–Neptune (Pluto an extra member) | Independence/originality vs obligation to one's group |

Aspect keywords: conjunction = concentrated activity; opposition = **awareness** (of alternatives); square =
"construction" through struggle; trine = "creation", easy momentum; sextile = "production", practical
cooperation; **no major aspect = no special emphasis on that line** (common for the non-luminary pairs).

### 2.8 Dispositor chain and final dispositor
**Algorithm:**
1. For each planet P, find D(P) = domicile ruler of P's sign (choose scheme: traditional 7 planets, or modern with
   Uranus/Neptune/Pluto ruling Aquarius/Pisces/Scorpio — run both and report).
2. Follow P → D(P) → D(D(P)) … until a planet repeats.
3. If every chain ends at the same planet X with D(X) = X (X in its own domicile) → **final dispositor X**.
4. If chains end in a 2-cycle (A in B's sign, B in A's sign) → **mutual reception as co-final dispositors**.
5. Several terminal planets (two planets in own domicile, or separate loops) → **no single final dispositor**;
   report each "family" of planets and its head.
Oken's shortcuts: no final dispositor if no planet is in its own sign, if more than one planet is in its own sign, or
if there are mutual receptions (Oken ACA). (Precise version: a single mutual-reception loop can act as a co-final
pair.) A final dispositor gets extra weight, like the chart ruler and the most elevated planet (Oken ACA); Tyl/VN:
Sun as final dispositor = strong need to be important/leader (VN). In Tyl's vocational routing each final
dispositor (or loop) is a separate "network path", and the MC chain cannot pass beyond a final dispositor except
through the aspects it makes (VN p.12).

### 2.9 Aspects and aspect patterns
(Orbs and aspect meanings: `aspects.md`.) Synthesis rules:
- **Tyl's developmental tension:** hard aspects (conjunction, square, opposition; also semisquare/sesquiquadrate in his
  practice) between planets = needs under pressure; tension builds "muscles". Mark each house whose **ruler** is under
  hard aspect and read the three house-crosses: angular 1-4-7-10 (identity, parents, relationships), succedent
  2-5-8-11 (self-worth, love given/received, sexuality), cadent 3-6-9-12 (mindset, work cooperation, education)
  (Tyl GAC).
- **T-square:** the planet square both ends of an opposition is the **focal/apex** planet ("point focus"; its sign and
  house hold the key) (Sakoian & Acker AH). The empty leg (opposite the apex) is often read as the release point [Mod].
- **Grand cross:** four planets in mutual squares/oppositions; AH: energy is dissipated, a perpetually rotating crisis;
  work with the planet(s) having the most supportive aspects. Modality colours it (cardinal crisis-action, fixed
  stubborn pressure, mutable scattered nerves).
- **Grand trine:** talent and ease within one element; risk of complacency or a closed, self-sufficient circuit; Tyl
  lists grand trines among defensive structures (GAC).
- **Yod (finger of God):** two quincunxes to an apex planet from a sextile base; apex = adjustment/"special task".
- **Kite:** grand trine + one planet opposing a trine corner (focus/outlet for the trine). **Mystic rectangle:** two
  oppositions linked by sextiles and trines (tension with built-in resources).
- **Unaspected planet:** acts autonomously, all-or-nothing, may be under- or over-expressed. Tyl calls it
  **"peregrine"** (his own usage, not the traditional "no essential dignity"): it "wants to take over", usually
  through the houses it rules (VN p.12).
- **Singleton (Mason YYA p.4):** a planet whose nearest neighbour on either side is no closer than a sextile
  (≥ ~60° gap both sides), whatever the chart shape. More determination "for good or ill"; transits take longer to
  reach and leave it, so its themes develop slowly and persistently.
- **When aspects show in life (Mason YYA p.4):** aspects among the personal planets (Sun–Mars) act early; slow-planet
  aspects (Jupiter–Pluto) mature after about age 21, unless a personal planet is involved (Sun square Pluto
  operates in the formative years, then is moderated as the person learns compromise).
- Tyl's special measurements: quintile (72°) = creativity, notable when ≥ 3; quindecile (165°) = intensification,
  obsession; midpoints (90° sort) for refinement (GAC). Optional, Tyl-specific.
- Out-of-sign aspects count but are weaker in whole-sign/traditional practice.

### 2.10 Retrogrades and stations

| School | Reading of a natal retrograde |
|---|---|
| **[Trad]** | Accidental debility (Lilly's table −5): the planet's significations delayed, reversed, unreliable; stationary planets are powerful (Lilly CA; Inglis RP compiles the older views). |
| **[Mod]** | Function turned inward: reflective, re-examining, unconventional timing; Lofthus: Mercury Rx introspective, Venus Rx difficulty projecting feelings, Mars Rx energy directed within (Lofthus SAA). |
| **[Evol]** | Karmic/unfinished business (Schulman RR). |
| Erlewine | Retrogradation is a geocentric appearance of the Earth overtaking (or being overtaken by) the planet; interpret through its heliocentric relationship and the "burn rate" of the loop (Erlewine RA). |
| Tyl | **Saturn retrograde** frequently = an inferiority legacy tied to a father/authority figure who was absent, passive or tyrannical — raise as a question (GAC). |

Base rates (approx.): Mercury ~19% of births, Venus ~7%, Mars ~9%, Jupiter ~30%, Saturn ~36%, Uranus/Neptune/Pluto
~40%+. Don't over-read outer-planet retrogrades. Note: some Inglis material cites Indian views (retrograde = exalted) —
excluded here (Vedic).
A planet **stationary** within ~1–2 days of turning (Mercury) or a week+ (outer planets) is emphasised.

### 2.11 Lunar nodes
- Compute mean or true node (difference up to ~1.5–2°; state which; Herring EA notes both methods).
- **[Trad]** North Node increases/benefits what it touches; South Node diminishes (medieval/Lilly usage).
- **Tyl:** any planet **conjunct or square the nodal axis (≤ 2.5° orb)** points to a remarkable maternal/feminine
  influence expressed through that planet; Saturn there → "the mother ran the show" (GAC).
- **[Evol] Herring's Nodal Foundation Checklist** (EA, ch.13) in order: (1) South Node sign/house — what one is too good
  at, blind spots; (2) planets conjunct SN — talents in the comfort zone; (3) planets opposite SN — obstacles;
  (4) planets square SN — repeated stumbling blocks that loop one back; (5) trines/sextiles to SN — ease that keeps one
  in the comfort zone; (6) North Node sign/house — growth direction; (7) planets conjunct NN — needs to be learned
  anew; (8) planets opposite NN; (9) planets square NN — gateway; (10) trines/sextiles to NN — resources to repurpose.
- **[Evol] Jeff Green's sequence:** Pluto (deepest past desire) → Pluto's polarity point (opposite sign/house = growth)
  → South Node (how the past was acted out) → ruler of SN (supporting past pattern) → North Node (how to evolve)
  → ruler of NN (facilitator). Pluto conjunct SN, Pluto conjunct NN, and planets squaring the nodes have special rules; Green says determine which of his three conditions applies by **asking about the life**, not
  from the chart alone (Green PSJ).
- **Spiller:** North Node sign/house = soul's purpose; South Node = overdeveloped past habits to release (Spiller AS).
- Hickey's karmic note: South Node path "already trodden"; redeem by releasing resentment (Hickey ACS).

### 2.12 Lot (Part) of Fortune and Spirit
**Formula (Hellenistic, reversed by sect — Valens/Paulus via Brennan HA):**
- Day chart: Fortune = Asc + Moon − Sun; Night chart: Fortune = Asc + Sun − Moon (mod 360°).
- Spirit is the mirror: Day = Asc + Sun − Moon; Night = Asc + Moon − Sun.
- **Disagreement:** Ptolemy does **not** reverse by night (Tetrabiblos 3.11, cited by Brennan HA); many modern
  astrologers use the day formula always. State the formula used; the engine should expose both.
- Edge: if sect is ambiguous (Sun on horizon) compute both.
Reading: Fortune = body, circumstances, material fortune; its house and its **ruler's** condition matter (Obert LFS;
Goldsmith; Schulman JPF for a modern "joy" reading). Valens's zodiacal releasing uses the 10th sign from Fortune as a
peak/career place (Brennan HA). Unknown birth time → don't use the Lots.

### 2.13 Vocation indicators
**Traditional:** 10th house (sign, planets), ruler of the 10th (its house = where the career is realised —
Avelar & Ribeiro OHS: Agatha Christie's 10th ruler Venus in the 3rd → writing), planets angular or rising,
Ptolemy's "significator of action" among Mercury/Venus/Mars (the best-placed of them, especially oriental or near
the MC), the 2nd/6th/10th earth houses (money/work/career), Lot of Fortune and the 10th from it.

**Tyl's Midheaven Extension Process (via VN):**
1. MC sign → its ruler (double-bodied MC sign: two careers, simultaneous or sequential?).
2. Follow dispositor links outward to other planets (**contact matters more than aspect type; retrogradation plays
   no role**).
3. High influence: a planet on/aspecting the MC or tightly on any angle.
4. Mutual reception involving the MC or its ruler.
5. A stellium focuses a house.
6. The **oriental planet** (first to rise before the Sun) — the house(s) it rules; tells how one needs to portray
   oneself (meanings below).
7. A **peregrine** planet — in Tyl's sense **unaspected** (no major aspect), not the traditional "no essential
   dignity" — the house(s) it rules are strongly emphasised (VN p.12).
8. A planet at the Aries Point.
9. The Moon's house and sign (high importance).
→ Look for **repeated house references**; synthesise into one sentence ("innovative communications administration
with big business…"). **STOP rule** (VN pp.15–16): once 3–4 deductions agree, stop and write the one-sentence
profile (worked example: "aesthetic communications in public — theatre/singing, later teaching"); further detail is
"window dressing" and clutter.
Planet → vocation keywords (VN): Sun = leadership, government, entertainment; Moon = public, care, food, real estate,
teaching; Mercury = communication, sales, writing, numbers; Venus = arts, beauty, fashion, money; Mars = promotion,
military/police, surgery, sport, mechanics; Mars–Uranus = technology/engineering; Mercury–Mars–Uranus(–Neptune) =
software.

**MEP detail tables (VN; Tyl, *Vocations*):**

| Factor | Readings |
|---|---|
| **Oriental planet** = how one must present oneself (pp.2–6) | Moon: teacher, mentor, coach, "prophet"; Mars: promoter, drum-beater for a cause; Jupiter: proves reliability under tests and deadlines, "quick study", cheerleader; Saturn: patience, long development, mature perspective, affinity with the elderly; Uranus: avant-garde, risk, constant difference; Neptune: visionary (or impractical) idealism, philanthropy; Pluto: prestige by association with powerful people |
| **Moon by house** = the work need (pp.8–10) | 1st: own thing, solo performance; 2nd: on view and evaluated while working, paid for it; 3rd: sell, persuade, inform; 6th: workaholic, needs to feel indispensable; 8th/12th: consultant who reorganises and improves others' output; 9th: show one's talents in as many places as possible; 10th: take-charge solo performer; 11th: work must meet the need for friends |
| **Jupiter by sign** = the "reward-need" (pp.10–12) | Aries personal recognition; Taurus ideal structure; Gemini to sparkle and entertain; Cancer caring/security on a grand scale; Leo theatrical importance; Virgo to be correct; Libra popularity; Sagittarius opinions respected; Capricorn things set up just right; Aquarius helping the less fortunate; Pisces compassion, idealisation |
| **Reliable pairings** (pp.4–7, 12) | Mars–Uranus (+ Mercury) = technology, invention, engineering (Gates, Marconi, Bell — "highly reliable"); any Jupiter–Saturn contact = strong sense of purpose; Jupiter/Pluto midpoint = where success or money comes from; Neptune–Pluto = astrology, the supernatural, detection; Saturn–Pluto = big business, heavy machinery, hard work |

**Tyl's six vocational channels** (VN pp.7–8) — the vocabulary for the final sentence:

| Channel | Signature | Activities |
|---|---|---|
| Communications | 3rd (and 9th: publishing) house; Mercury, Jupiter, Pluto; air; 7th/nodes = large audience | Talking, selling, writing, teaching, software |
| Performing | Fire (Leo > Sagittarius > Aries); Sun, Mars, Jupiter, Pluto, Uranus; 5th/7th/10th | "Skill put on show": boardroom to courtroom to stage; sport (Uranus, Pluto, Jupiter, Leo, 5th) |
| Creative/Aesthetic | Keyed on the 5th (also 3rd, 7th, 12th); Neptune, Venus, Mercury; water, plus Gemini/Pisces/Leo; 3+ quintiles | Arts, design, aesthetics |
| Helping/Healing | 8th, 12th, 6th; Neptune, Jupiter, Uranus; water | Medicine, alternative healing, social services, research, astrology; also finance/investment/estates via the 8th |
| Administration | Earth; Saturn and/or Mercury; 10th, 6th, Asc; 2nd/8th (finance) | Directing, managing, organising, investing |
| Human Resources | 11th (networks), 6th (social services); Aquarius, especially Saturn or Moon in Aquarius | People-routing, social services |

**Gauquelin's statistical table (CC ch. XI, PDF pp.217–228)** — planet just past rising or upper culmination, in
births of *eminent* professionals vs chance:

| Planet | Frequent | Rare |
|---|---|---|
| Mars | Scientists, physicians, athletes, military, business leaders | Writers, painters, musicians |
| Jupiter | Military, politicians, actors, journalists, playwrights | Scientists, physicians |
| Saturn | Scientists, physicians | Actors, painters, journalists, writers |
| Moon | Politicians, writers | Athletes, military |

Caveats: ordinary (census) samples showed no effect; Sun-sign vocation tests were negative (PDF pp.107–111). His
"planetary heredity" (children tend to be born with the same planet rising/culminating as a parent; Moon, Venus,
Mars, Jupiter, Saturn only — not Mercury or the outer planets; stronger if both parents share it) vanished for
induced or surgical births. Use as a statistical tendency among the famous, never an individual verdict.

**MC sign colour [Mod, popular]** (distilled from Parker DK's Sun/Asc → MC pairing pages, e.g. pp.67, 79): Aries
drive, changes of direction; Taurus beauty, agriculture/horticulture, business sense; Gemini media and
communication; Cancer hospitality, healing, caring; Leo fashion, glamour, "tycoon" ambition; Virgo science,
research, academia; Libra partnership-based business; Scorpio hard work in tough conditions; Sagittarius
philosophy, higher education, many aims; Capricorn material success; Aquarius teaching, unusual professions;
Pisces helping others, arts, music, humanitarian work. Colour only — the MC ruler process above outranks it.

**Work-style archetypes by sign (Reynolds AJ, sun-sign level only):** Aries Initiator, Taurus Financier, Gemini
Communicator, Cancer Counselor, Leo Ringmaster, Virgo Reformer, Libra Peacemaker, Scorpio Strategist, Sagittarius
Politician, Capricorn Administrator, Aquarius Humanitarian, Pisces Researcher. Apply to Sun/Asc/MC/stellium sign as
colour, not as a vocational verdict. (Reynolds's claims about full-moon crime/surgical bleeding are presented without
evidence — don't repeat them as fact.)

### 2.14 Relationship indicators
- 7th house: sign on the Descendant, planets in 7th, **ruler of the 7th** (house = where partners are met / what they
  bring; table in `planets-in-houses.md` §13).
- Venus (what one values and finds beautiful; how one attracts) and Mars (desire, pursuit) by sign, house, aspects —
  Greene/Sasportas IP for depth (Venus = "law of desire"; conflicts block it).
- Moon (emotional needs in intimacy) and its aspects; Sun–Moon harmony (inner marriage).
- 5th (romance, pleasure), 8th (intimacy, shared resources, sexuality), 11th (friendship). Tyl's succedent grand cross
  (2-5-8-11) shows self-worth ↔ ability to give/receive love ↔ sexuality (GAC).
- Saturn/Uranus/Neptune/Pluto contacts to Venus, Moon or 7th ruler: commitment fears, freedom needs, idealisation,
  power dynamics respectively — read as patterns to understand, not outcomes.
- **Traditional gendered rules** (Ptolemy/medieval: Venus/Moon for a man's wife; Sun/Mars for a woman's husband) are
  historical; use gender-neutral significators (7th ruler, Venus, Mars, Moon) unless the user wants the
  traditional method, and say which you use.
- **Rushman's "natal promise" heuristics** (APA book pp.31–33, 45–53; one practitioner's experience; she counts
  *potential*, not what the person will choose): applying aspects from slower planets to the Sun (her rule for a woman) or the Moon (for a man) —
  or, gender-neutrally, to the 7th ruler — and planets in the 7th describe the significant partners; a mutable 1/7
  axis, an intercepted 7th, Sagittarius on the 7th or Jupiter in/ruling the 7th go with more than one significant
  partnership (her astral-twin case: Jupiter in the 7th vs the 8th); Capricorn/Saturn on the 7th with caution,
  fault-finding and delay; 1st and 7th rulers in harmony = easier lasting bonds. Her count: the number of applying
  aspects to the luminary "indicates the number of potential marriages, but is not necessarily the number of
  marriages the person will elect to have" (p.53). Report it with that rider.
- Do **not** predict divorce, infidelity or "no marriage" (Forrest CS: telling someone their marriage will break up
  "is abusing astrology").

To describe the partner themselves (looks, temperament, work, where met, age gap, number of marriages, Lots of Marriage, horary variant), see `partner-description.md`. For when, see `relationship-timing.md`; for career and money timing, `career-money-timing.md`; for children, `children-timing.md`.

### 2.15 Theme finding — the "three repetitions" rule
Working heuristic (consistent with Herring's "you'll notice you've repeated yourself" and Tyl's "watch for echoes of
the first impression — they will always be there"):
1. While delineating, tag each finding with 1–3 theme words (e.g. *autonomy*, *service*, *security*, *recognition*).
2. Count independent testimonies: a sign emphasis, a house emphasis, an angular planet, an aspect pattern, a ruler
   placement, a node placement each count once. Repeating the *same* factor (Sun in Leo + Sun in 5th of a Leo
   stellium) counts once.
3. **≥ 3 independent testimonies → a theme you may state confidently**; 2 → mention tentatively; 1 → detail only.
4. Contradictions are themes too (e.g. Moon in Cancer + Saturn on the Asc + Uranus on the Dsc = need for closeness
   vs. self-protection vs. freedom); name the tension rather than averaging it away. If one side is heavily
   supported and the other a lone placement, expect the lone need to be subverted rather than alternate equally
   (Herring, §2.6).

### 2.16 Other topics — a general procedure and checklists
**George's three-part topic method** (AAS pp.192–193, generalising Valens's marriage procedure) [Trad]:
1. The topic's **general significator** (Venus marriage, Mars siblings, Jupiter children; Sun father by day /
   Saturn by night; Venus mother by day / Moon by night).
2. The topic's **house**: occupants affect it, but the **house ruler has final authority** ("the owner of the
   restaurant", the occupants being the staff).
3. The topic's **lot** and its lord.
Judge each by condition (benefic/malefic witnessing, sign dignity, direct/retrograde, under the beams, angularity).
Mostly favourable → the topic tends to come about fortunately. George's caveat: use this as background for the
session, not to tell a client a topic is unlikely.
Quick modern modifier (anonymous "Steps in Forecasting Events", SRB p.1): the **mode of the sign on the topic's
cusp** shows how events arrive — cardinal: the native makes them happen; fixed: events come that the native does not
control; mutable: slow inner change rather than events.

**Parents — two non-gendered approaches**
- **Hand (Essays pp.103–110) [Mod]:** the 4th = unconditional nurture ("mothering"), the 10th = conditional,
  performance-based initiation into society ("fathering"); assign each to whichever actual parent fits the
  symbolism (Gemini father + Mercury in the 10th → 10th = father; a heavy Moon in the 10th → a motherly 10th).
  Father complex = Sun (provider, role model, later one's own identity) + Saturn (the resisting initiator who tests
  worthiness) + Jupiter's "paternal" side (supportive social integrator). Over-developed father-complex signatures:
  Saturn angular and in (esp. hard) aspect to the Sun, Saturn hard to Mars, a weak Jupiter; strongest with Mars–Saturn–
  Sun contacts involving the 10th → perfectionism, trouble accepting praise, success that never feels achieved,
  following the parent's line of work, defensive conservatism. Often very successful outwardly; raise as a question.
- **Dorotheus (CA I.12–13, Dykes ed. PDF pp.96–98) [Trad]:** the father from the **Sun and the Sun's triplicity
  lords** — the Sun his esteem, the triplicity lord his livelihood (both well placed = wealth and reputation; the Sun
  in benefic bounds = the native inherits; a malefic with the triplicity lord = his assets decline; first vs second
  triplicity lord = early vs later conditions); the mother likewise from the Moon. Dorotheus uses only the luminaries,
  not Saturn/Venus by sect (Dykes's note). Fortune of upbringing: a benefic in the **10th sign from the Moon** =
  splendour and good fortune, a malefic there harm; a waxing Moon rising in northern latitude = good fortune late in
  life (from south to north: early and late). Health and death of the parents in the same chapters (Dykes printed
  pp.79–88): an infortune aspecting the Sun → "sickliness in his father" (I.13,8); the Moon in the IC → chronic illness
  for the mother or harm to her esteem; the Moon in a stake with Saturn or Mars square, opposite or joined to her → "his
  mother will die a bad manner of death" (I.13,13–15); the Sun and its triplicity lord cadent and out of their own
  places → the father's death "in a bad place" (I.13,16).
- **Which parent dies first** (Dorotheus I.17, Dykes printed pp.87–88): the parent whose **lot** (Lot of the Father,
  Lot of the Mother, `lots.md` §5) has the infortunes with it or square/opposite it dies first. Mars squaring the Sun
  from the left, or in the 2nd sign from the Sun → the father first, "so that she will become a widow"; the Sun squaring
  an infortune or opposing a strong one → the father "is the one doomed" (the Moon likewise for the mother). If both
  lots are afflicted, the light that reaches the IC first by diurnal rotation shows who dies first; the Sun under the
  earth with infortunes aspecting the Ascendant → the father first (the Moon so → the mother). Timing "is made clear
  from the Lot"; Saturn and Mars transiting the luminaries' natal sign "indicates the ruin of them both". Valens'
  handover equivalents (Saturn→Sun, Mars→Sun: danger or death of the father; Saturn/Mars→Moon: of the mother) are in
  `time-lords.md` §3.8. Third-party consent applies (`consultation-ethics.md` §1).

**Children and fertility** (traditional rules; report the author's verdict with his own caveats and the doctor
referral)
- **Dorotheus II.8–10** (Dykes printed pp.135–138): the **triplicity lords of Jupiter** both in good places and out of
  the Sun's rays → children and benefit from them; one good, one bad → children "with hardship, weeping, and mourning";
  both cadent and under the rays (especially with Jupiter cadent and under the rays) → "not blessed with children".
  **Number:** count the signs from the stronger triplicity lord (above the earth) to the Ascendant; Jupiter or Venus in
  between add, a double-bodied sign doubles; **Mars or Saturn in between "indicates the death of one born"** (in good
  places: more children, but one rejected). Lord in the MC → four or one; in the Descendant → seven or one. **When:** the
  indicator in the Ascendant, MC or 11th → children in youth; in the 2nd, 7th, 8th or IC → in the middle or end of life.
  The indicator and Jupiter well placed but under the rays → "he will have children but they will not survive".
- **Lot of Children** (Dorotheus II.10: Jupiter→Saturn from the Ascendant; `lots.md` §5): signs from the Lot to its lord
  = number of children; an infortune between = "the ruin of the child"; the Lot unaspected → the first child "will
  miscarry or die quickly"; in the 6th or 12th → no children, or children who end up far away; Saturn on the Lot →
  "sterile or having few children"; planets square or opposite the Lot → many. Sterile signs per this chapter: Gemini,
  Leo, Virgo, Capricorn, parts of Taurus, Libra, Aries and Sagittarius; Dykes notes no two sources agree (Lilly:
  Gemini, Leo, Virgo; Rhetorius and Sahl differ), so state whose list you use. **Lot of transit** (II.11: Mars→Jupiter
  from the Ascendant): Jupiter or Venus transiting it or its square/opposition, or the profected year reaching
  Jupiter's or Venus's sign → a child born. **Lots of male and female children** (II.12): Jupiter→Sun and Moon→Venus
  from the Ascendant; the stronger lord shows which sex predominates.
- **Valens II.39 "Children and Childlessness"** (Riley printed pp.108–109): the Place of Children (from Mercury and
  Venus) afflicted by Saturn and Mars → "childlessness or the loss of children", helped by Jupiter → "fine
  offspring"; Lot of Children: Jupiter→Mercury (men) or Jupiter→Venus (women) from the Ascendant; its ruler aspected by
  malefics "destroys children". Petosiris (quoted): Jupiter, Venus and Mercury unafflicted → fine offspring; afflicted →
  "lamenting and the deaths of children"; bicorporeal signs double the number. For a woman: Venus in a masculine sign
  with Saturn aspecting, the Moon in Mercury's places → childlessness; Venus with Jupiter but afflicted by Saturn → "a
  difficult childbirth of one infant", with the Moon also afflicted → childless.
- **Rushman (APA p.53):** the number of applying aspects the 5th-house ruler makes before leaving its sign = "the
  potential number of children you can have" (she had five aspects and five children); the planets aspected describe
  the children; the 5th is the first child, the 7th the second, the 9th the third. Her rider: couples with many aspects
  often choose fewer children.
- **Fruitful and barren signs:** Lilly (Book I, ch.16) Cancer, Scorpio, Pisces fruitful; Gemini, Leo, Virgo barren;
  Frawley uses the same classes in horary, and the 5th-house horary rules (`horary.md` §14.2) can be checked against
  the natal promise (Lilly: "see if their Nativity did not originally deny Children").
- **Modern [Mod]:** Greene's model wording (NSHA) for Neptune in the 5th with childlessness or an ill child is in
  `consultation-ethics.md` §9. Fertility timing by the lunar-phase (Jonas) cycle is in `electional.md`.

**Money screens [Mod]** (Riske CBA PDF pp.356–358; phrase as potential, never promise windfalls):
- *Earning potential:* grand trine in earth or water, or linking the 2nd–6th–10th or 4th–8th–12th houses; Jupiter
  and/or Neptune in the 2nd or 8th; planets in the 2nd/8th. Effort is still needed.
- *Family assets/legacy:* 8th ruler in the 4th, 4th ruler in the 8th, 2nd ruler in the 8th; 4th–8th or 2nd–8th rulers
  in sextile/trine; aspects among 2nd/4th/8th-house planets; Neptune in the 2nd aspecting the 8th ruler; Moon
  aspecting the 2nd ruler or 2nd-house planets. Soft aspects = smooth transfer; hard = disputes or less than hoped.
  Aspects don't show size. (A sensitive topic: talk about family resources, not anyone's death.)
- *Speculative luck:* planets in the 5th; links among 2nd/5th/8th planets or rulers; a prominent Jupiter (angular,
  many aspects, aspecting Sun/Venus); Jupiter in the 5th/8th; Jupiter–Uranus or Venus–Jupiter conjunction. Riske's
  own caveat: risk only what you can afford to lose.

**Education — a validation question (Tyl SA pp.65–66, 202):** when the 9th-house significator (its ruler, or a major
planet in the 9th) is under heavy natal tension, Tyl finds interrupted education highly probable — look for a strong
arc/transit around 18 (end of school) or 19–20 (college begun, then dropped); usual reasons: no family encouragement
or money, or escaping the family. Ask it as a question ("was your education interrupted…?"); never assume.

---

## 3. Weighting heuristics
Score each planet to find the 2–4 "dominant" ones (this table is a working heuristic synthesised from Oken, Herring,
Cunningham SH, Tyl, Lilly-style accidental dignity; not any single author's system):

| Factor | Points |
|---|---|
| Conjunct Asc or MC ≤ 3° / ≤ 8° | +5 / +3 |
| Conjunct Dsc or IC ≤ 3° / ≤ 8° | +4 / +2 |
| In an angular house (whole-sign or quadrant) | +2 |
| Rules the Ascendant (chart ruler) | +4 |
| Rules the MC, the Sun's sign or the Moon's sign | +2 each |
| Final dispositor | +3 |
| Aspects Sun or Moon ≤ 3° (major) | +2 each |
| Focal planet of T-square / yod apex / bucket handle / locomotive leader | +3 |
| Stationary at birth | +2 |
| Domicile or exaltation | +2; detriment/fall: +1 (prominence, not ease) |
| Part of a stellium | +1 |
| Combust (not cazimi) | −1 for visibility [Trad] |
| Unaspected | +1 (stands out) |

Then rank. Dominant planets colour the whole reading (e.g. Saturn-dominant: responsibility, seriousness, late bloom).

Other priority rules
- Sun, Moon, Ascendant placements & aspects make up the bulk of personality; stelliums, planets on angles and
  heavily aspected planets come next (Herring EA).
- Tight orbs beat wide orbs; applying beats separating (traditional practice).
- Personal-planet contacts with outer planets personalise the outer planet.
- Never let one factor overrule three others pointing the opposite way.

---

## 4. Blending traditional and modern layers

| Question | Use primarily | Why |
|---|---|---|
| "How capable/reliable is this planet's delivery? Circumstances? Fortune?" | **[Trad]** dignity, sect, house strength, reception, lots | Built to judge condition and outcomes |
| "What motivates me? Inner conflict? Growth?" | **[Mod]** psychological (Greene, Sasportas, Arroyo, Tyl) | Built for meaning and process |
| "Why this pattern, what is the soul learning?" | **[Evol]** (Green, Forrest, Spiller) | Only if the client welcomes a karmic frame |

Rules:
1. Keep layers labelled; don't mix modern rulers into traditional dignity scores; outer planets aspect and colour but
   don't rule in the traditional layer.
2. Where layers agree, state it strongly; where they disagree (e.g. Mars in Libra "detriment" vs "diplomatic
   assertion"), present the traditional as *circumstantial difficulty* and the modern as *how to work with it*.
3. Traditional event-language (e.g. "loss of children", "death of parents") is reported as the author's judgement
   when the user asks for it (reading policy, `../../SKILL.md`); otherwise lead with themes and questions
   (`consultation-ethics.md`).
4. Hand's caution: house > sign for individual meaning; don't equate signs and houses (Hand in Greene SNL).

---

## 5. Author approaches (use as lenses)
**Noel Tyl — psychological need theory + developmental tension (GAC; SA).** Prepare: wheel with MC vertical, aspect
grid, 90° midpoint sort, solar-arc ring, and a ≤ 2-year search of arcs/SP Moon/transits in hard aspect to natal.
Order: hemisphere emphasis → Sun–Moon blend (reigning need) → aspects to luminaries → house-ruler tension networks
(the three crosses) → special brush strokes (Saturn Rx, nodal-axis contacts, quintiles, quindeciles, peregrine
[= unaspected] planets) → **times past** (major solar arcs to angles/Sun/Moon, 1° ≈ 1 year, with a "trigger transit") → times to come.
"The planets do nothing": behaviour to fulfil needs makes things happen. Synthesis means checking that every new
observation "fits" the first impression.

**Steven Forrest — evolutionary, choice-centred (CS).** Astrology describes questions, not answers; "every accurate
astrological prediction ends with a question mark". Three levels: physical events (least predictable), emotional
response (moderately), spiritual meaning (most accurately described). Forrest frames each transiting planet as a gift, a challenge and a "lie" (its
seductive misuse) — a format worth borrowing for natal placements too; progressions/transits are developmental chapters.

**Stephen Arroyo — energy and understanding (AKT).** The chart shows energy potentials and their interplay, not
predetermined manifestations; the astrologer must be careful because inner attitude cannot be seen in the chart;
understanding is more useful than prediction; many traditional eclipse fears came from mundane astrology.

**Jeff Green — evolutionary Pluto & nodes (PSJ).** Pluto/polarity point/nodes/node rulers sequence (§2.11); four
"natural evolutionary conditions" (consensus ~75%, individuated ~20%, spiritual ~2–3%, plus a "dimly evolved" group)
which **cannot be read from the chart** — the same chart lives at different levels; three reactions to evolutionary
pressure (resist, embrace, mix). Never label a client's "stage" to them; let it inform phrasing. **Four ways Pluto
drives change** (PSJ ch.1, text lines ~600–626): (1) emotional shock that forcibly removes what was resisted;
(2) a bond with something felt as needed (person, teaching, goal) — growth without crisis; (3) growing aware of a
block, then an "eruption" of insight into its source; (4) awakening of a latent capacity. They can chain into one
another — useful for non-fatalistic Pluto phrasing ("one of four modes, not necessarily a crisis").

**Liz Greene — depth psychology (SNL; IP).** Saturn as the defended, wounded place that becomes authority through
consciousness ("lead or gold" depends on self-knowledge); watery Saturn drives feeling underground; myth and Jungian
shadow/projection; Venus–Mars as anima/animus and desire.

**Amy Herring (EA).** Psychological/symbolic; fate and free will both present; avoid stereotypes; find the central
theme; the Nodal Foundation Checklist; "weights and measures" (elements, modalities, hemispheres) as a first broad
view.

**Marc Edmund Jones (GHI).** Whole-chart patterns first (seven types), then the four planetary pairs (§2.7), then
detail — temperament before traits.

**Hickey / Oken / Lofthus (spiritual-esoteric).** "The stars impel but do not compel" (Hickey ACS; Oken ACA);
Lofthus reads aspects and retrogrades karmically and stresses free will (Lofthus SAA). Use their language only for
clients who welcome it.

**Traditional (Brennan HA; George AATP; Crane PGTA; Avelar & Ribeiro OHS).** Sect, chart ruler, house rulers,
dignities/reception, lots, time-lord systems. Best for condition and concrete topics.

---

## 6. Natal report template
```
Title: Natal reading for <name/initials> — <date, time (source, grade A–D), place>; tropical; <house system>; <node type>

0. Data note (1–3 lines): birth-time reliability and what was/wasn't used.
1. Overview / core theme (3–5 sentences): the 1–2 themes with ≥3 testimonies, in plain language.
2. Temperament: element/modality balance, hemisphere emphasis, chart shape → 1 paragraph.
3. Identity & needs: Sun–Moon blend; Ascendant & chart ruler (where the life energy goes).
4. Dominant planets (2–4): what each means for this person; dignity/condition notes (labelled [Trad]/[Mod]).
5. Key tensions & talents: main aspect patterns as developmental dynamics + strengths.
6. Life areas: work/vocation; relationships; home/family; money/values; growth/spirit (only those emphasised).
7. Growth direction: nodes (and Pluto if evolutionary lens welcomed).
8. (Optional) Current/near-term timing: ≤ 2 years, framed as themes and windows (see timing references).
9. Questions to reflect on (3–5).
10. Closing summary (Tyl's 3Rs: review, reinforce, raise spirits).
Method note & limits: what astrology can/can't say; no medical/legal/financial advice.
```
Style: plain language, jargon in parentheses at most; "this pattern suggests…", not "you are…"; give both gift and
challenge; cite which tradition a strong claim comes from when it matters.

---

## 7. Common pitfalls
- Reading placements one by one with no ranking or theme (Tyl's "measurement-bound" astrologer).
- Using houses/angles/Moon degree/Lots with an unreliable time.
- Treating generational placements as personal.
- Mixing modern and traditional rulers silently; mixing esoteric exaltations into dignity scores.
- Over-reading retrogrades and minor aspects; under-reading angular planets.
- Gendered/heteronormative assumptions in relationship and parent significators.
- Turning tensions into predictions (divorce, illness, death, bankruptcy).
- Ignoring the client's actual life: Green, Tyl and Arroyo all insist on asking questions to determine how the chart
  is being lived.

---

## 8. Sources

| Shorthand | Title / author | Local file (text/) |
|---|---|---|
| GAC | *Noel Tyl's Guide to Astrological Consultation* | `689150541-Noel-Tyl-s-Guide-to-Astrological-Consultation.txt` |
| SA | *Solar Arcs*, Noel Tyl (rectification ch. 7) | `162839269-TylNoel-Solar-Arcs.txt` |
| VN | "Vocation Notes" (on Tyl's *Vocations: The New Midheaven Extension Process*) | `354444634-Vocation-Notes.txt` |
| CS | *The Changing Sky*, Steven Forrest | `AR___OceanofPDF.com_The_Changing_Sky_-_Steven_Forrest.txt` (also `717747520-…Changing-Sky….txt`) |
| AKT | *Astrology, Karma & Transformation*, Stephen Arroyo (Spanish ed.) | `477678638-Astrologia-karma-y-transformacion-Stephen-Arroyo.txt` |
| PSJ | *Pluto: The Evolutionary Journey of the Soul*, Jeff Green (Serbian ed.) | `254062025-Jeff-Green-Pluton.txt` |
| SNL | *Saturn: A New Look at an Old Devil*, Liz Greene (foreword R. Hand) | `488023677-…Saturn….pdf` |
| IP | *The Inner Planets*, Greene & Sasportas | `AR___OceanofPDF.com_The_Inner_Planets_-_Liz_Greene_n_Howard_Sasportas.txt` |
| Sasportas H | *The Twelve Houses*, Howard Sasportas | `Howard-Sasportas-The-Houses.txt` |
| EA | *Essential Astrology*, Amy Herring | `AR___OceanofPDF.com_Essential_Astrology_-_Amy_Herring.txt` |
| GHI | *The Guide to Horoscope Interpretation*, Marc Edmund Jones | `605707055-Marc-Edmund-Jones-The-guide-to-horoscope-interpretation-patterns.txt` |
| SH | *The Stellium Handbook*, Donna Cunningham | `388169087-The-Stellium-Handbok.txt` |
| AJ | *Astrology on the Job*, Carolyn Reynolds | `AR___OceanofPDF.com_Astrology_on_the_Job_-_Carolyn_Reynolds.txt` |
| AS | *Astrology for the Soul*, Jan Spiller | `AR___OceanofPDF.com_Astrology_for_the_Soul_-_Jan_Spiller.txt` |
| ACS | *Astrology, a Cosmic Science*, Isabel Hickey | `AR___OceanofPDF.com_Astrology_a_cosmic_science_-_Isabel_M_Hickey.txt` |
| ACA | *Alan Oken's Complete Astrology* | `AR___OceanofPDF.com_Alan_Okens_Complete_Astrology_-_Alan_Oken.txt` |
| SAA | *A Spiritual Approach to Astrology*, Myrna Lofthus | `201419935-A-spiritual-approach-to-astrology-pdf.txt` |
| RP | *Retrograde Planets*, Grace Inglis (compilation; Indian material excluded) | `Grace-Inglis-Retrograde-Planets.txt` |
| RA | *Burn Rate: Retrogrades in Astrology*, Michael Erlewine | `Retrogrades-in-astrology_Michael-Erlewine.txt` |
| RR | *Retrogrades and Reincarnation*, Martin Schulman | `AR___OceanofPDF.com_Retrogrades_and_Reincarnation_-_Martin_Schulman.txt` |
| JPF | *Joy and the Part of Fortune*, Martin Schulman | `AR___OceanofPDF.com_Joy_and_the_Part_of_Fortune_-_Martin_Schulman.txt` |
| LFS | *The Lots of Fortune and Spirit*, Charles Obert | `519065807-The-Lots-of-Fortune-and-Spirit-by-Charles-Obert.txt` |
| AH | *The Astrologer's Handbook*, Sakoian & Acker | `79765261-The-Astrologer-s-Handbook-Gnv64.txt` |
| HA | *Hellenistic Astrology*, Chris Brennan | `AR___OceanofPDF.com_Hellenistic_Astrology_-_Chris_Brennan.txt` |
| Sect | *Sect in Astrology*, Brennan et al. | `900257692-Sect-in-Astrology-Chris-Brennan-Adriana.txt` |
| ND | *Night and Day*, Robert Hand | `589889780-Robert-Hand-Night-and-Day.txt` |
| WSH | Robert Hand, *Whole Sign Houses* | `390646514-Robert-Hand-Whole-Signs-Houses-Astrology.txt` |
| OHS | *On the Heavenly Spheres*, Avelar & Ribeiro | `518684605-…On-the-Heavenly-Spheres….txt` |
| AATP | *Ancient Astrology in Theory and Practice*, Demetra George | `Ancient_astrology_-_demetra_George_Vol_1.txt` |
| PGTA | *A Practical Guide to Traditional Astrology*, Joseph Crane | `662955876-A-Practical-Guide-to-Traditional-Astrology-Joseph-Crane-Z-Library.txt` |
| Lilly CA | *Christian Astrology*, William Lilly | `108678613-Christian-Astrology-Vol-1-William-Lilly.txt` |
| LC | *The Lunation Cycle*, Dane Rudhyar | `AR___OceanofPDF.com_The_Lunation_Cycle_-_Dane_Rudhyar.txt` |
| CC | *The Cosmic Clocks*, Michel Gauquelin | `AR___OceanofPDF.com_The_Cosmic_Clocks_-_GAUQUELIN.txt` |
| HRH | "House Rulers in the Houses" (Café Astrology) | `144791575-House-Rulers-in-the-Houses.txt` |
| BoM | *The Book of the Moon*, Steven Forrest (2010) | `742243087-The-Book-of-the-Moon-Discoveri-Steven-Forrest.txt` |
| MtP2 | *Mapping the Psyche* vol. 2, Clare Martin | `707399148-Mapping-the-Psyche-Volume-2-Planetary-Aspects-the-Houses-of-the-Horoscope.txt` |
| AAS | *Astrology and the Authentic Self*, Demetra George | `AR___OceanofPDF.com_Astrology_and_the_Authentic_Self_-_Demetra_George.txt` |
| Hand Essays | *Essays on Astrology*, Robert Hand (1982), ch.10 "Symbols of the Father Complex" | `863946927-Robert-Hand-Essays-on-Astrology-Schiffer-1982.txt` |
| Dorotheus CA | *Carmen Astrologicum* (Umar al-Tabari trans.), Dorotheus, tr. B. Dykes (I.12–17 parents, II.8–12 children; printed page = PDF − 18) | `757049812-Carmen-Astrologicum-…-Dorotheus-Of-Sidon-Umar-Al-Tabari-Z-Library.txt` |
| APA | *The Art of Predictive Astrology*, Carol Rushman (book page = PDF − 14) | `AR___OceanofPDF.com_The_Art_of_Predictive_Astrology_Forecasting_Your_Life_Events_-_Carol_Rushman.txt` |
| CBA | *Llewellyn's Complete Book of Astrology*, Kris Brandt Riske | `Llewellyn's Complete Book of A - Kris Brandt Riske_5069.txt` |
| YYA | *You and Your Ascendant*, Sophia Mason | `625314868-Book-1998-Sophia-Mason-You-and-Your-Ascendant.txt` |
| Parker DK | *Parker's Astrology* (DK 2007), Julia & Derek Parker | `510191106-Parker-Julia-Parker-Derek-Astrology-DK-2007.txt` |
| SRB | "Steps in Forecasting Events" (anonymous, in a Solar Return compilation) | `257251783-119277629-Solar-Return-Book-pdf.txt` |
| Edut AA | *The Astrology Advantage*, Ophira & Tali Edut (audiobook; cited by timestamp) | `Ophira Edut And Tali Edut - The Astrology Advantage.transcript.txt` |
| Valens (Riley) | Vettius Valens, *The Anthology*, trans. M. Riley (2022), II.39 children (printed pp.108–109; PDF − 68) | `927722928-Vettius-Valens-The-Anthology-2022.txt` |
