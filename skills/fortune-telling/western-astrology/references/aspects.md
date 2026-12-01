# Aspects: Theory, Orbs, Patterns, Chart Shapes, Declination, Midpoints

> **Use this file when** you need to decide *whether* two chart factors are in aspect (orbs, sign vs degree,
> out-of-sign, antiscia, parallels), *how strong/what kind* of contact it is (applying, partile, dexter,
> phase), or to identify and interpret multi-planet configurations (T-square and Yod apex planets, rectangles,
> etc.), Marc Edmund Jones whole-chart shapes, unaspected planets, declination/OOB, parans and midpoints
> (Munkasey's midpoint dictionary is in the library). For the meaning of a specific planet pair, go to
> `aspect-pairs.md`. For receptions, dispositors and dignity scoring, go to `dignities.md`.

## Contents
1. [Aspect basics and the two models (sign vs degree)](#1-aspect-basics-and-the-two-models)
2. [Aspect catalogue: major and minor aspects with meanings](#2-aspect-catalogue)
3. [Orbs: traditional moieties vs modern aspect-based orbs; recommended default](#3-orbs)
4. [Applying/separating, partile/platic, dexter/sinister, overcoming, out-of-sign, temperament, sign pairs](#4-dynamics-of-an-aspect)
5. [Aspect patterns (configurations); T-square and Yod apex planets](#5-aspect-patterns)
6. [Marc Edmund Jones chart shapes (codeable rules) and focal determinators](#6-marc-edmund-jones-chart-shapes)
7. [Declination: parallels, contraparallels, out-of-bounds; latitude and parans](#7-declination)
8. [Antiscia and contra-antiscia](#8-antiscia-and-contra-antiscia)
9. [Midpoints, Cosmobiology, Uranian basics, 90° dial, harmonics](#9-midpoints-cosmobiology-uranian-harmonics)
10. [Phase approach to any planet pair (Rudhyar, Forrest, Green); Hellenistic lunar phases](#10-rudhyar-phase-approach)
11. [Dispositors and mutual reception (pointer)](#11-dispositors-and-mutual-reception)
12. [How to weigh and synthesize aspects; unaspected planets, ruling aspect; pitfalls](#12-weighing-and-synthesis)
13. [Sources](#sources)

---

## 1. Aspect basics and the two models

An aspect is an angular relationship between two chart factors measured along the ecliptic (celestial
longitude), unless stated otherwise (declination aspects use distance from the celestial equator; §7).

### 1.1 Ptolemaic (classical) aspects
The five "Ptolemaic" relationships are the only ones used before Kepler: conjunction (0°), sextile (60°),
square (90°), trine (120°), opposition (180°) (Lilly CA; Brennan HA). Lilly notes calling the conjunction an
"aspect" is "very improper" — it is a bodily joining, not a ray cast (Lilly CA). In Hellenistic texts the
conjunction is "co-presence" in a sign, not a configuration (George HAC; Brennan HA).

Traditional valence (Lilly CA): sextile and trine = love, unity, friendship (trine stronger); square =
"imperfect enmity" (reconcilable); opposition = "perfect hatred" (reconciliation unlikely until the matter is
fought out); conjunction good or bad according to whether the planets are friendly.

### 1.2 Sign-based (whole-sign) aspects — [Trad] Hellenistic
- Two planets "witness" / "behold" one another if their **signs** are configured: signs 2 apart (sextile),
  3 apart (square), 4 apart (trine), 6 apart (opposition). Same sign = co-presence (George HAC; Brennan HA).
- Signs 1 apart (adjacent) or 5 apart are **in aversion**: "turned away", no testimony possible (George HAC;
  Brennan HA). Lilly preserves this as "signs inconjunct … cannot have any aspect" (Lilly CA).
- Degree closeness then grades the strength: the Antiochus/Porphyry definitions say configurations must be
  checked as "perfect by degree and not only by sign", because planets are often configured by sign "but no
  longer by degree" (Brennan HA).
- **Engagement / adherence:** applying within **3°** of an exact sextile/square/trine/opposition = engagement
  (*sunaphe*); applying within 3° of conjunction = adherence (*kollesis*); the **Moon's** range is **13°**
  (about one day's motion). A conjunction 3–15° = "assembly" (*sunodos*) (Brennan HA, citing Porphyry/Antiochus).
  These are the closest Hellenistic analogue to orbs; true planet-based orbs are a Medieval development.

| Sign distance (count signs between, 0–6) | Whole-sign relation | Degree aspect normally expected |
|---|---|---|
| 0 | co-presence (conjunction) | conjunction |
| 1 / 11 | **aversion** | semisextile (30°) |
| 2 / 10 | sextile | sextile (60°) |
| 3 / 9 | square | square (90°) |
| 4 / 8 | trine | trine (120°) |
| 5 / 7 | **aversion** | quincunx (150°) |
| 6 | opposition | opposition (180°) |

### 1.3 Degree-based aspects — [Trad Medieval/Renaissance] and [Mod]
A degree aspect exists when the angular separation is within an **orb** of the exact angle (§3). Medieval
astrologers combined both: the sign relation determines the *kind* of aspect, the degrees determine whether
it is *in effect* (within moieties) (Lilly CA "platic" aspect). Modern astrology uses degrees only, which
creates **out-of-sign ("dissociate", "hidden") aspects** (§4.5).

**Computation (engine-checkable):**
```
d   = (λ2 − λ1) mod 360            # 0..360
sep = min(d, 360 − d)              # 0..180, the shorter arc
for each aspect angle A: err = |sep − A|; aspect if err ≤ orb(A, p1, p2)
sign_gap = (sign(λ2) − sign(λ1)) mod 12 → min(gap, 12−gap) gives whole-sign relation (table above)
out_of_sign = (degree aspect found) AND (sign relation ≠ nominal relation of that aspect)
```
Compute positions/aspects with the engine's `chart` command; do not hand-calculate if the engine is available.

**Recommendation for readings:** report degree aspects (modern default) but *always* note when an aspect is
out-of-sign, and when doing traditional work also note whole-sign witnessing/aversion — the two can disagree
(e.g. a planet at 29° Gemini and one at 1° Leo are a 32° "semisextile" by degree but sextile by sign).

---

## 2. Aspect catalogue

Harmonic = 360/angle. "Hard" (dynamic, tension, event-producing) vs "soft" (flowing, talent, ease) is the
modern division; Lilly/Zadkiel instead call them "evil"/"good" (Zadkiel in Lilly IA).
- **Zadkiel's 19th-c. list [Trad, historical layer]** (Lilly IA, Zadkiel ed., printed p.24): good = semisextile, sextile,
  **quintile**, trine, **biquintile**; evil = **semisquare**, square, **sesquiquadrate**, opposition. Lilly's own
  *Christian Astrology* uses only the Ptolemaic five; Zadkiel's added minor aspects follow Kepler.
- **Mundane aspects (Zadkiel, printed p.25):** in horary, aspects can be counted **by houses** rather than degrees:
  semisextile = 1 house, semisquare = 1½, sextile = 2, square = 3, trine = 4, sesquiquadrate = 4½, opposition = 6. In
  nativities they are measured by fractions of a planet's **semi-arc** (⅓ = semisextile, ½ = semisquare, ⅔ = sextile,
  the whole semi-arc = square, 1⅓ = trine, 1½ = sesquiquadrate). Zadkiel calls the zodiacal (declination) parallel "the
  most powerful of all aspects" and mentions the mundane parallel (equal distance from the meridian). Optional; mainly
  needed for primary directions in mundo (`primary-directions.md` §5).

### 2.1 Major aspects

| Aspect | Angle | Harmonic | Nature | Core meaning (synthesis) |
|---|---|---|---|---|
| Conjunction ☌ | 0° | 1 | variable (by planets) | Fusion; the two functions act as one, hard to separate or see objectively; emphasis, focus, "subjective" (Tier DAA; SA AH: "focalized potential, direct action") |
| Sextile ⚹ | 60° | 6 | soft | Opportunity that must be *acted on*; mental stimulation, skill, cooperation; easy but weak — "things will not happen by themselves" (HZ Asp; SA AH) |
| Square □ | 90° | 4 | hard | Friction, blockage → effort, drive, building; over-drive or inhibition (Tier DAA); crisis in action (Rudhyar LC). Traditional: "imperfect enmity" (Lilly CA) |
| Trine △ | 120° | 3 | soft | Flow, talent, ease, protection; risk of complacency, laziness, "something for nothing" (Tier DAA). Traditional: strongest friendly aspect (Lilly CA) |
| Opposition ☍ | 180° | 2 | hard | Polarity, awareness through others, projection, see-saw; can reconcile into balance. "Perfect hatred" in horary (Lilly CA); "embodiment of doubt" (HZ Asp) |

### 2.2 Minor aspects (use tight orbs, §3)

| Aspect | Angle | Harmonic | Introduced | Meaning |
|---|---|---|---|---|
| Semisextile ⚺ | 30° | 12 | Kepler (Lilly CA) | Subtle, slight adjustment between adjacent-sign energies that "don't see" each other; mild stimulus, growth by small steps; subliminal (Tier DAA). Whole-sign = aversion. Zadkiel lists it as "good" (Lilly IA) |
| Semisquare ∠ | 45° | 8 | Kepler | Irritation, minor friction, stubborn small obstacles; when used, stamina for small daily challenges (Tier DAA). Rael/Rudhyar: no more than 3° orb (R&R AA). **Martin** rates both 8th-harmonic aspects as "extremely effective and productive": dynamic like the square but without its resistance or the opposition's paralysis, so *easier* to put to work (Martin MtP2 p.221) |
| Sesquiquadrate ⚼ (sesquisquare) | 135° | 8 | Kepler | Agitation more forceful than semisquare; immoderate reactions, sudden upsets, consequences of lack of restraint in relationships (Tier DAA). See Martin's more positive reading in the row above |
| Quincunx / inconjunct ⚻ | 150° | 12 (5/12) | Kepler (Lilly lists "Quincunx Vc 150°") | Adjustment, re-organization of two energies with nothing in common (incompatible element + mode); chronic low-grade strain, health/work themes (6th/8th-house analogy) (Tier DAA; AstroInc). Whole-sign = aversion. **Mechanism** (pop source, MoonQxVenus): with an opposition, balance feels possible; with a quincunx the two needs feel *un-mergeable*, so the person compartmentalises them (separate times, people or roles), spends energy switching, blames circumstances for the split and carries vague guilt; others can exploit that soft spot. The remedy starts with seeing that the split is internal |
| Quintile Q | 72° | 5 | Kepler | Creative talent, style, mastery, "one-pointed" drive; Addey links the 5th-harmonic series with use/abuse of power (Tier DAA citing Addey) |
| Biquintile bQ | 144° | 5 | Kepler | Same family as quintile; creative/technical skill, often more internalised |
| Septile S | 51°25′43″ | 7 | (Kepler per Tier DAA) | Inspiration, "fated" compulsion, mystical/irrational knowing; Saturn-Neptune flavour (Tier DAA). Orb ~1° (HZ Asp) |
| Novile N | 40° | 9 | — | Completion, spiritual idealism, compassion, "behind the scenes" preparation (Tier DAA). Orb ~1–2° |
| Decile / semiquintile | 36° | 10 | — | Quintile family (Tier DAA; HZ Asp lists 2° orb) |
| Tredecile / sesquiquintile | 108° | 10 | Kepler (Lilly CA lists "Tredecile Td 108°") | Quintile family |
| Vigintile | 18° | 20 | — | HZ Asp lists; orb 1–2° (Tompkins: ≤0.5°) |

**Quincunx status is disputed:** HZ treats it as intermediate (3° max) and refuses a 6° orb because it would
overlap the biquintile (HZ Asp); Pelletier gives 3° (Pel PiA); FAS model gives 2° (Tomp AiA). AstroInc calls it
"the not so minor aspect". Default: **3°**, and treat it as significant when tight or in a Yod.

**Aspect families (Hand's wave theory) [Mod]:** Hand groups aspects into "octave" families: 120°, 60°, 30°, 15°,
7½° are one tone (3rd-harmonic family), and 0°, 180°, 90°, 45°/135°, 22½° are another (1st-harmonic family). So the
sextile is "the octave of the trine" (the 3rd/11th vs 5th/9th distinction belongs to houses, not to the aspect), and
the conjunction behaves like a hard aspect, not a trine-like one. Multiples of one harmonic are *not* equivalent:
the 30° semisextile does not have the quality of the 150° quincunx (Hand Ess pp.23, 27–28). Use this as a
rationale, not as a rule that overrides the catalogue above.

Lilly's own attitude to minor aspects: "we seldom use more aspects than" the five; he lists Kepler's new ones
only "that finding them anywhere you may apprehend their meaning" (Lilly CA). Do not apply minor aspects in
horary or traditional natal work.

---

## 3. Orbs

### 3.1 Traditional: planetary orbs and moieties — [Trad]
In Medieval/Renaissance practice the **orb belongs to the planet**, not to the aspect. Each planet's rays
extend its full orb "before and after" (Lilly CA). Two planets are in (platic) aspect when the distance from
exactness ≤ **moiety(A) + moiety(B)**, where moiety = half the orb (Lilly CA; Zadkiel in Lilly IA: "add the
orbs of the two planets together and take half the sum").

**Lilly CA orb table** (two values given by Lilly; he says he uses "sometimes the one, and sometimes the other"):

| Planet | Lilly table (1st value) | Moiety | Alternative ("others") / value in Lilly's planet chapters | Moiety |
|---|---|---|---|---|
| Sun | 17° | 8°30′ | 15° | 7°30′ |
| Moon | 12°30′ | 6°15′ | 12° | 6° |
| Mercury | 7° | 3°30′ | 7° | 3°30′ |
| Venus | 8° | 4° | 7° | 3°30′ |
| Mars | 7°30′ | 3°45′ | 7° | 3°30′ |
| Jupiter | 12° | 6° | 9° | 4°30′ |
| Saturn | 10° | 5° | 9° | 4°30′ |

- Zadkiel's 1835 edition of Lilly's *Introduction* uses the second column (Sat 9, Jup 9, Mars 7, Sun 15, Ven 7,
  Merc 7, Moon 12) and suggests **7°** for Uranus in horary (Lilly IA, Zadkiel's note). Orbs of house cusps: 5°.
- Lilly's own worked examples use the first column: Venus–Saturn trine 8° from exact is "platic" because
  Saturn's moiety 5 + Venus's 4 = 9 ≥ 8 (Lilly CA). Separation example: Moon leaves the Sun's rays at 7°30′
  + 6° = 13°30′ (uses Sun 15, Moon 12).
- **Flag:** Lilly's text is internally inconsistent (planet chapters say Jupiter 9°, table says 12°). For
  horary, state which column you use; most modern traditionalists use Sun 15, Moon 12, Mer 7, Ven 7,
  Mars 7(.5), Jup 9, Sat 9.
- Morin derived planet orbs from heliacal visibility (Sun 17–18°) — a historical curiosity (HZ Asp).

### 3.2 Modern: aspect-based orbs — [Mod]
Modern practice assigns orbs **by aspect type**, usually with a bonus for the luminaries (and sometimes angles).

| Source | Conj | Opp | Square | Trine | Sextile | Quincunx | Semisq / Sesq | Semisextile | Quintile/Biq | Luminary rule |
|---|---|---|---|---|---|---|---|---|---|---|
| FAS model (Tomp AiA) | 8 | 8 | 8 | 8 | 4 | 2 | 2 | 2 | 2 | +2° on majors if Sun/Moon |
| Tompkins "really tight" (Tomp AiA) | 4 | 4 | 4 | 3 | 2 | 1 | 1 | 1 | 1 | — (her view of what is central in the life) |
| Hamaker-Zondag (HZ Asp) | 6–8 | 6–8 | 6–8 | 6–8 | 4–6 | 3 | 2 | 2 | 2 | higher value only if Sun/Moon; Asc/MC = 6 |
| Pelletier (Pel PiA) | 6 | 6 | 6 | 6 | 6 | 3 | — | — | — | 8° if Sun, Moon **or Ascendant**; quincunx stays 3 |
| Sakoian & Acker (SA AH) | 6 | 6 | 6 | 6 | 6 | — | — | — | — | 10° if Sun/Moon |
| Ebertin (Eb Tr) | planet-based: **5°** MC/Asc/Sun/Moon; **4°** Mercury/Venus/Mars; **3°** Jupiter–Pluto and Node (max); "a radius of 5° … should not be exceeded" | | | | | | | | | |
| Rael/Rudhyar (R&R AA) | 7 (max 10) | | | | | | 3 | | | — |
| Martin (Martin MtP2 pp.166–167, 221) | 8 | 8 | 8 | 8 | 4 | (minor: 2) | 2 | (minor: 2) | 2 | stretch for **applying** aspects; drop separating ones at that width |
| Greene (Greene OP pp.79–80) | 8–10 | 8–10 | 8–10 | (wide) | — | — | — | — | — | 10° for majors with Sun, Moon or Saturn, or with an angular planet; **same orbs for outer planets** as for personal ones |
| Munkasey midpoints (Munk Mid) | midpoint hits 1–2° (3° with discretion; 0.1° in rectification) | | | | | | | | | |
| Addey harmonics (via Tomp AiA, HZ Asp) | orb ∝ 1/harmonic: e.g. opposition 10° → square 5° (Tompkins' example; HZ cites 12° vs 3° in one harmonic scheme) | | | | | | | | | |

Other numeric guidance: semi-decile (36°)/ 22.5° aspects ≤1°, 18° ≤0.5° (Tomp AiA). Septile ~1°, novile ~2° (HZ Asp).
Tierney warns students against stretching orbs (e.g. 14° Sun–Moon trines) (Tier DAA). Tompkins: "there is
not a point where an aspect suddenly ceases"; strength fades with width; few-aspect charts make wide aspects
felt; and **smaller orbs should be used for separating aspects** (Tomp AiA). Martin makes the same asymmetry
explicit: Sun 9° *behind* Pluto still counts (it perfects by secondary progression at about age 9), but Sun 9° *past*
Pluto she would mostly leave out (Martin MtP2 p.167). Greene: a wide aspect gives the same traits as a tight one,
only diluted and with more freedom of expression; do not be "too tight" (Greene OP pp.79–80).

**Strength falls off non-linearly (Hand) [Mod]:** summing a harmonic with its octaves gives a trine-strength curve
of 6.0 exact, 4.45 at 1° off, about 0.8 at 5° off (the steepest drop is between 4° and 5°), with a small rebound near
7½° off (cf. Wangemann's trine-like 127½°) (Hand Ess pp.25–27, assuming equal amplitudes — his own caveat). Practical
reading: the first 1–4° carry most of the force, which supports the default set below.

### 3.3 Recommended default orb set (for this skill)
Use this unless the user specifies a school. It is the FAS/Tompkins model with HZ/Pelletier's quincunx.

| Aspect | Base orb | If Sun or Moon involved | Notes |
|---|---|---|---|
| Conjunction | 8° | 10° | Stellium chaining may stretch (§5) |
| Opposition | 8° | 10° | |
| Square | 7° | 9° | |
| Trine | 7° | 9° | |
| Sextile | 4° | 6° | |
| Quincunx | 3° | 3° | do not enlarge (HZ, Pel) |
| Semisquare, sesquiquadrate | 2° | 2.5° | Rael/Rudhyar allow 3° |
| Semisextile | 2° | 2° | |
| Quintile, biquintile | 2° | 2° | |
| Septile, novile, decile, tredecile | 1° | 1° | optional; only if specifically wanted |
| Parallel / contraparallel | 1° | 1° | §7 |
| Antiscion / contra-antiscion | 1°30′ | 2° | convention; no numeric orb in library sources |
| Midpoint hits | 1.5° | 2° | §9 |
| Angles (Asc, MC) | same as planets | — | only if birth time is reliable (rated A/AA); else ignore or use ≤3° |

- **Traditional/horary mode:** do not use this table — use Lilly moieties (§3.1) and the five Ptolemaic aspects only.
- **Weighting by orb** (practical rule): ≤1° = exact/partile (dominant theme); 1–3° = strong; 3–6° = moderate;
  >6° = background, use only if reinforced (configuration, midpoint, repeated theme).
- **Outer-to-outer aspects** (Uranus/Neptune/Pluto mutually, Saturn–outer in many years) are generational;
  interpret personally only when they also contact a personal planet or angle (Tomp AiA; AstroInc). Greene uses
  normal (8–10°) orbs for them too, and treats two outer planets in the same sign as having some conjunction
  feeling even out of orb (Greene OP pp.79–80).

---

## 4. Dynamics of an aspect

### 4.1 Applying vs separating
- **Applying** = becoming more exact; **separating** = already exact, moving apart. Use the *actually faster*
  planet on the day (check daily motions; Mars can outrun Mercury when Mercury is slow) (HZ Asp). In general the
  lighter applies to the heavier; the superior does not apply to the inferior unless retrograde (Lilly CA).
- Lilly's three applications: (1) faster direct planet behind a slower direct one; (2) both retrograde — an
  "ill application" (sudden perfecting or breaking off); (3) a direct planet in fewer degrees and a retrograde
  one in more degrees moving toward each other — ill application, sudden change (Lilly CA).
- Separation begins once the faster planet is 6′ past exact, but it is not "clear of the rays" until the
  distance exceeds the sum of moieties (Lilly CA). Timing in horary from degrees to perfection: see horary file.
- **Interpretation:** applying aspects are stronger, more striving and future/action-oriented; separating are
  more passive, describe "effect" more than "cause" (Tomp AiA; Addey via Tomp AiA: applying = striving,
  restlessness; separating = stability, inertia). HZ: inclining (applying) aspects perfect by primary direction
  in early childhood (roughly first 6–8 years) and are more formative (HZ Asp). Traditional authors give
  applying aspects more value (Lilly CA; HZ Asp).

**Algorithm (handles retrogrades):**
```
err(t) = | sep(λ1(t), λ2(t)) − A |            # see §1.3
applying  iff err(t + δ) < err(t), with λi(t+δ) = λi + vi·δ (vi = signed daily speed, δ ≈ 0.01 day)
separating otherwise; "stationary" if |err(t+δ) − err(t)| < tiny
```
Angles (Asc/MC) are treated as stationary points; only the planet's motion counts (HZ Asp).

**Terminology clash (flag to user):** Hamaker-Zondag uses **inclining/declining** for applying/separating, and
reserves **approaching/departing** for the *phase*: approaching = faster planet heading toward conjunction
(waning half), departing = heading toward opposition (waxing half) (HZ Asp). Sakoian & Acker likewise list both
pairs separately ("5° orb, applying, approaching") (SA AH). Do not conflate them.

### 4.2 Partile vs platic
- **Partile:** Lilly — both planets in the *same numbered degree* of their signs (Mercury 9° Aries, Jupiter 9° Leo)
  = strong sign of performance/present evil (Lilly CA). Modern usage: within 1° (some: same degree *and* sign
  relation correct). Partile aspects also appear in Lilly's accidental-dignity table (partile ☌ Jupiter/Venus
  +5, partile △ +4, ⚹ +3; partile ☍ Saturn/Mars −4, □ −3) — see `dignities.md`.
- **Platic:** within moieties but not partile (Lilly CA; Zadkiel in Lilly IA: "less powerful").
- Ebertin likewise calls exact = "exact", wider = "platic" (Eb Tr).

### 4.3 Dexter and sinister; overcoming
- **Sinister** = cast forward, in the order of signs (planet in Aries → Gemini sextile, Cancer square, Leo trine).
  **Dexter** = cast backward, against the order of signs (Aries → Aquarius, Capricorn, Sagittarius).
  "The dexter aspect is more forcible than the sinister" (Lilly CA).
- **Overcoming** (*kathuperteresis*, Hellenistic): of two planets in sextile, square or trine, the one on the
  **right** — i.e. *earlier* in zodiacal order, the one the other casts its dexter ray to — overcomes (dominates)
  the one on the left. Example: a planet in Capricorn overcomes one in Taurus (trine), Aries (square), Pisces
  (sextile). Strongest by square and trine (Brennan HA citing Porphyry). Equivalently: the overcoming planet is in
  the 9th/10th/11th sign *from* the other. A malefic overcoming a benefic is worse than the reverse.
- **Flag:** Tierney uses "lower/waxing" vs "upper/waning" for phase and relates it loosely to dexter — do not
  equate his usage with Lilly's (Tier DAA).

### 4.4 Waxing vs waning (phase)
Compute phase = (λ_faster − λ_slower) mod 360 using mean-speed order (§10). 0–180° = waxing (building,
externalising); 180–360° = waning (realising, disseminating, releasing). A waxing square is a "crisis in action",
a waning square a "crisis in consciousness" (Rudhyar LC; R&R AA).
- **Opening vs closing trine/sextile/quincunx** (Maerz A4P pp.102–105, esoteric): take the slower planet as the
  "New Moon" reference. In an **opening** (waxing) aspect the faster planet *initiates*, pushing the affairs of its
  house into the slower planet's house; in a **closing** (waning) aspect it *synthesises*, disseminates or reorients
  what the slower planet started. Maerz warns not to confuse opening/closing with applying/separating (p.108).
  (Source error: Maerz's heading labels the quincunx "135°"; it is 150°.)
- **Within-orb timing (Green) [Evol]:** a planet that has *not yet* reached the exact aspect to Pluto shows a process
  that began recently and is still unresolved; one *past* exact shows a process nearing completion; the orb measures
  how "new" or "old" it is (Green PSJ ch.3). Green's full Pluto-phase reading is in §10.3.

### 4.5 Out-of-sign (dissociate / hidden) aspects
- An aspect within orb by degree whose signs do not have the normal relation (e.g. 29° Cancer ☍ 1° Aquarius:
  180° by degree, but Cancer–Aquarius are quincunx by sign). Called "dissociate" (Tier DAA), "hidden" (SA AH).
- **Tierney's reading:** the aspect operates, but the underlying sign relation colours it:
  - dissociate conjunction (adjacent signs → semisextile undertone); dissociate sextile (square or semisextile-type
    sign undertone); dissociate square (trine or sextile undertone → less push, more resourceful);
  - dissociate trine (square or quincunx undertone → inner unease despite outer ease);
  - dissociate quincunx (trine or opposition undertone) — **keep orb ≤ 3°**;
  - dissociate opposition (quincunx undertone → relationships perceived out of focus) (Tier DAA).
- [Trad]: by whole-sign doctrine these are not the nominal aspect at all; a degree "opposition" between Cancer and
  Aquarius is an aversion. In horary, out-of-sign perfections are usually considered weak or "not yet" until the
  planet changes sign.

### 4.6 Planetary "protocol" (who dominates)
The slower/outer planet is usually read as acting upon the faster/inner one (Saturn restricts Venus), but
Tompkins warns this can be overstated — Venus also softens Saturn; weigh which planet is stronger in the chart
(Tomp AiA). Pelletier's delineations are written from the inner planet's viewpoint (Pel PiA).

### 4.7 Temperament compatibility of the two planets — [Trad]
Avelar & Ribeiro (OHS pp.124–125) grade any contact by whether the planets' primary qualities agree:
- **Compatible natures** (e.g. Moon–Jupiter share moisture; Venus–Jupiter): even squares and oppositions stay
  workable, and **the conjunction acts as a flowing aspect**.
- **Incompatible natures** (e.g. cold-moist Moon vs hot-dry Mars): tension is present **in every aspect, trines
  included**, and **the conjunction acts as a hard aspect**. Moon–Saturn are antagonistic in signification but
  share coldness, so they can steady each other.
- Friendship is not always mutual: Venus is friendly to all planets except Saturn; the Sun befriends Saturn (its
  heat tempers his cold) but Saturn does not reciprocate (OHS p.125; their friendship table is a figure).
- Procedure rule: **never start a delineation from the aspects**; judge each planet's condition (sign, dignity,
  house, sect) first, then the aspect (OHS p.124). Compare Lilly's "conjunction good or bad according to whether
  the planets are friendly" (§1.1).

### 4.8 Sign pairs in aspect (mode and element colouring) — [Mod]
Tompkins reads the *signs* holding a hard aspect as a layer of meaning in their own right, useful when the
planets are wide or in whole-sign work (Tomp AiA pp.101–117):

| Cross | Hard-aspect style |
|---|---|
| Cardinal | Overdrive; tackles conflict head-on, often without planning; starts more than it finishes; trouble with authority. Issues: self vs partner (Aries–Libra), family vs career (Cancer–Capricorn) |
| Fixed | Attachment; resolution usually requires **letting go** of something (possessions, desires, pride, ideals) |
| Mutable | Avoids confrontation; inner war between ideas and beliefs; least power-driven |

| Sign pair | Keynotes (Tompkins) |
|---|---|
| Aries–Libra | I vs we; assertion vs compromise; independence vs relationship |
| Cancer–Capricorn | Family vs career; "ideal parent" pressure; social and political concern |
| Aries–Cancer | Carter's "passionate pilgrim / stormy petrel": independence vs family pull; crusades for home, heritage, conservation |
| Aries–Capricorn | Go-getting, entrepreneurial grit; bucks authority; ends may justify means |
| Cancer–Libra | Partnership entered to build a family; home needs vs one-to-one needs; pliable, indecisive |
| Libra–Capricorn | Smooth, urbane public image; need for respect; prestige partnerships |
| Taurus–Scorpio | Builder vs saboteur; sex, money, power; possessiveness |
| Leo–Aquarius | Autocrat vs democrat; personal distinction inside egalitarian causes |
| Taurus–Leo | Solid, proud, big appetites |
| Taurus–Aquarius | Material problems of society; security vs freedom |
| Leo–Scorpio | Warm, passionate; power and status; banking and finance |
| Scorpio–Aquarius | Private vs gregarious; unconventional private life |
| Gemini–Sagittarius | Facts vs the big picture; student vs teacher; talkative, restless |
| Virgo–Pisces | Service; criticism vs compassion; martyr/rescuer risk |
| Gemini–Virgo | Indecision; read Mercury's condition |
| Gemini–Pisces | Outer facts vs inner experience; studying the "non-rational" |
| Virgo–Sagittarius | Mountains out of molehills; sceptical of others' beliefs |
| Sagittarius–Pisces | "Don't tie me down"; big dreamers; fantasy and science fiction |

Tompkins treats the element trines separately (pp.117–120); see `signs.md` for element and mode meanings.

---

## 5. Aspect patterns

**General rule:** each component aspect must be within orb (use the default set; patterns may be stretched by
~1–2° if a third factor tightens them, e.g. a planet on the midpoint). Prefer patterns built from **planets**;
Escobar insists the arms of a Yod hold planets, Paul & O'Toole accept angles/nodes/Lots — Tierney advises
starting with planets only (Tier DAA). Patterns can be **dissociate** (one leg out-of-sign); read them with the
underlying sign relations (Tier DAA).

| Pattern | Definition (detect in code) | Interpretation | Orb guidance / notes |
|---|---|---|---|
| **Stellium** | Cunningham: **4+ planets in one sign** (stellium by sign) or **4+ in one house** (by house). Classic rule: at least two must be other than Sun/Mercury/Venus (those three cluster too often to count) (Cunn SH) | Concentrated focus, a "mission", driven one-pointedness; the house is a major life arena; over-identification with sign; vulnerability when transits hit the cluster (Cunn SH) | Stronger: same sign AND house; planets conjunct; includes Sun/Moon/angle within 10°; includes outer planets; part of T-square/GT/Yod; includes the sign/house ruler (Cunn SH) |
| **Triple conjunction** | 3 planets chained by conjunction (A☌B, B☌C) even if A–C slightly beyond orb (Cunn SH) | Like a compact stellium; Cunningham found more triple conjunctions than stellia in notable charts (Cunn SH) | Conjunction 8° each link; may stretch if Sun/Moon involved. Cunningham does **not** accept 3 planets as a stellium; many moderns do |
| **T-square** | A☍B, and C □ A and C □ B. C = **apex/focal** planet; the point opposite C = **empty leg** (Tier DAA) | Dynamic, self-motivating tension; apex shows where stress is acutely felt and the driving urge; the empty leg's sign/house shows the resolution path. Common (≈40% of charts per Tracy Marks, cited by Tier DAA); frequent in high achievers. Jones: "a splendid dynamic" (Jones GHI p.177). Apex planets: §5.2 | Opp and squares within orb; apex orb strongest if near the opposition's midpoint. Transits/progressions to apex or empty leg trigger it (temporary Grand Cross) (Tier DAA). **With the Asc:** counts as a T-square; Asc at the apex is the more dynamic (identity-crisis) form; squares to the Asc tend to modify appearance/constitution, oppositions to it how one's presence is seen. **Dissociate** T-square is not automatically weaker; it depends on the apex planet (apex Saturn still works hard, apex Neptune hopes for instant relief) (Tier DAA pp.102–103) |
| — Cardinal T-square | in cardinal signs | "Most invigorating and extroverted"; constant rush, one crisis after another, bucks the establishment; must learn to look before leaping (Tier DAA) | |
| — Fixed T-square | fixed signs | Obsessive persistence, attachment to what is possessed/valued; rigid stalemates, stubborn; great power reserves (Tier DAA) | |
| — Mutable T-square | mutable signs | Mental restlessness, nervous over-stimulation, boredom, vacillation; works tension out through study, teaching, communication, travel (Tier DAA) | |
| **Grand Cross (Grand Square)** | 4 planets, two oppositions, each planet squares two others | Closed, self-contained stress pattern; can feel like being boxed in; enormous drive but lacks direction; less unstable than T-square (Tier DAA). Jones: tends to diffusion (Jones GHI p.177). The 1:1 member of Rudhyar's rectangle family (see Rectangles) | A planet trine/sextile/quintile to any corner = **relief planet** (choose the tightest, esp. if it rules an angle) (Tier DAA) |
| **Grand Trine** | 3 planets mutually trine, ideally same element | Ease, protection, talent, confidence, "charmed life"; risk of complacency, inertia, self-indulgence, never developing coping "muscles"; needs squares/oppositions elsewhere to activate (Tier DAA). R&R: static and subjective ("it simply is") unless an opposition or other focal aspect ties it into the chart; if Jupiter dominates it may keep enlarging until pressure forces it into form (R&R AA p.191). Hand: each GT planet sits on the midpoint axis of the other two, so a GT is also **three oppositions as planetary pictures**, not "pure ease" (Hand Ess p.27) | Dissociate GT (one planet in another element) = more drive, less protection (Tier DAA). Element: fire (confidence, risk), earth (material building), air (social/intellectual, detached), water (emotional, psychic, escapist). Jones: tends to diffusion (Jones GHI p.177) |
| **Kite** | Grand Trine + 4th planet opposite one GT planet and sextile the other two | GT given an outlet and direction; "more dynamic indicator of success"; the 4th planet is catalyst, the opposed GT planet shows where talents are channelled (Tier DAA). R&R: the planet at the midpoint of the bisected trine (the 4th planet) is the function through which the whole configuration is focused and released (R&R AA p.191) | HZ: more purposeful than the grand sextile (HZ Asp) |
| **Minor Grand Trine** | 2 planets trine + a 3rd sextile both (at/near their midpoint) | Less static than a GT; more inventive, communicative use of the talent (Tier DAA) | |
| **Grand Sextile** | 6 planets ~60° apart (contains 2 GTs, 3 oppositions, 6 sextiles) | Rare. Tierney: oppositions are the "saving grace", channel abundance into social causes; HZ: rather "dubious", much indecision but much can be accomplished once uncertainty is reduced (Tier DAA; HZ Asp) | Orb: sextile orbs for all links |
| **Rectangles (general rule, R&R)** | **Any chart with two oppositions:** treat them as the diagonals of a rectangle and list the aspects linking their four ends | The oppositions pose the problem (an awareness to be gained); the linking aspects show what the person must go through to reach it and how to integrate it. Family by the ratio of the angles between the diagonals: 1:1 squares (grand cross), 1:2 trines/sextiles (mystic), 1:3 semisquares/sesquiquadrates (hard), 1:4 deciles/biquintiles, 1:5 semisextiles/quincunxes, 2:3 quintiles/tredeciles (R&R AA pp.177–179) | Irregular linkages also count (Clyde Barrow, Blavatsky: oppositions joined by septiles and trines; Indira Gandhi: quincunx, semiquintile, sesquiquadrate, novile) and demand an original integration of every linking aspect (R&R AA p.190) |
| **Mystic Rectangle** | 2 oppositions whose ends are linked by 2 trines and 2 sextiles (rectangle) | "Practical mysticism" (Rudhyar's term via Tier DAA): tensions of the oppositions resolved productively by trines/sextiles | orbs up to ~6° for these "harmonic" rectangles (R&R AA p.188) |
| **Hard Rectangle** (Jayne) | 2 oppositions linked by semisquares and sesquiquadrates | Subtle pressure pushes oppositions toward reconciliation, or more antagonism (Tier DAA). R&R: productive if the person is thorough and persistent; most intense with Mars, Uranus, Pluto or the Sun (R&R AA p.188) | minor-aspect orbs (2°) |
| — Semisextile/quincunx rectangle (1:5) | 2 oppositions linked by semisextiles and quincunxes | Unnamed; the oppositions integrate through everyday work and close one-to-one relationships, self-improvement and serving a partner (R&R AA p.188; example George Sand) | small orbs only |
| — Quintile-family rectangles (1:4, 2:3) | oppositions linked by deciles + biquintiles, or by quintiles + tredeciles | Creativity in the broad sense: the capacity to leave an individual mark on one's environment (R&R AA p.189; example Krishnamurti) | tight minor-aspect orbs |
| **Isosceles triangles (general, R&R)** | Apex planet at the *inverse midpoint* of a base pair, making two equal aspects to it (Yod, T-square, quintile + 2 biquintiles, square + 2 sesquiquadrates are all members) | The apex is the "seeding"/release point, but the **base aspect may be the real operative factor** trying to manifest through the two equal legs (R&R AA pp.191–192). R&R criticise singling out the Yod while ignoring the rest of the series | Read the base pair first, then the apex |
| **Yod / Finger of God** | Apex planet **quincunx** two planets that are **sextile** each other | Pressure building over years to a "fork in the road"; abrupt reorientation when triggered; one quincunx is usually harder than the other (HZ Asp); apex = focus of adjustment; hidden talents emerge after confrontation (Tier DAA; HZ Asp). Apex planets: §5.3 | **Tierney: sextile ≤ 7°, quincunxes ≤ 3°**; stretch if a planet sits at the **reaction point** (opposite the apex) or at the sextile midpoint, or if apex rules a base planet's sign. Morrison: a "true" Yod has the apex as the slowest planet; else "double quincunx" (Tier DAA). Triggers: transits/progressions to apex, reaction point, base midpoint (Tier DAA; HZ Asp) |
| **Boomerang** | Yod + planet at the reaction point (opposite apex) | Reaction planet first destabilises, then becomes the catalyst for illumination (Tier DAA) | |
| **Cradle** | 4 planets in a chain of 3 sextiles, end planets in opposition (half a grand sextile: also 2 trines) | Supportive structure around an opposition; talents ease relationship tension; can be "too comfortable" | Common modern usage; **no library source** — present as provisional |
| **Panhandle** (Jones) | One planet opposes the main planet(s) of a stellium. "Miniature panhandle": the cluster is not a full stellium but the opposing planet gives equal focus | The stellium's concentrated force is directed "nozzle-like" to the opposite side of the wheel (Jones GHI p.177) | conjunction/opposition orbs |
| **Close pairs** (Jones) | Planets aggregate in discrete tight conjunctions (several separate pairs) | A capacity for direct attack on life's problems (Jones GHI p.178) | tight conjunctions |

### 5.1 Pattern detection algorithm
```
1. Build aspect list with default orbs (major + quincunx + sextile).
2. Graph: nodes = planets (optionally angles), edges labelled by aspect.
3. Search cliques/cycles:
   - Grand Trine: triangle of △ edges. Kite: GT + node X with ☍ to one GT node and ⚹ to the other two.
   - T-square: ☍(A,B) + □(C,A) + □(C,B). Grand Cross: two ☍ pairs, 4 □ edges.
   - Yod: ⚹(A,B) + ⚻(C,A) + ⚻(C,B) with Tierney orbs.
   - Mystic Rectangle: ☍(A,C), ☍(B,D), △(A,B), ⚹(B,C), △(C,D), ⚹(D,A).
   - Grand Sextile: 6-cycle of ⚹ with 3 ☍ diagonals. Cradle: ⚹(A,B),⚹(B,C),⚹(C,D), ☍(A,D).
   - Stellium: count planets per sign / per house ≥ 4. Panhandle: stellium + a planet ☍ its main planet(s).
   - Rectangles: for every pair of ☍ edges (A,C),(B,D), list the aspects A–B, B–C, C–D, D–A and classify by
     the angle between the diagonals (90 → grand cross, 60/120 → mystic, 45/135 → hard, 36/144, 30/150, 72/108).
     Report unclassifiable linkages too (R&R).
4. Merge: a Grand Cross contains 4 T-squares — report the larger pattern only; a Kite contains a GT.
5. Mark each pattern "dissociate" if any component aspect is out-of-sign; record the mode/element.
```

### 5.2 T-square apex planets (Tierney) [Mod]
Read with the mode (cardinal/fixed/mutable rows above). Tierney DAA pp.107–143.

| Apex | Tendency | Way through |
|---|---|---|
| Sun | Strong will and ambition for big, self-displaying achievement; pride and power struggles | Accept help on others' terms |
| Moon | Highly charged, defensive emotions; mood swings; strong security needs; intense bonds with mother/family | Works well in public-facing roles where responsiveness is needed |
| Mercury | Restless, critical intellect; rationalises motives; can lack warmth or depth | Reconnect thinking with feeling and intuition |
| Venus | Feels unloved or unfairly treated; value clashes with partners; avoids confrontation so relationships stall; indulgence, money misjudgement | Active rather than passive relating |
| Mars | Headstrong, controversial, bucks authority (openly combative in cardinal form) | Self-employment, pioneering or leading roles |
| Jupiter | Crusading questioning of moral, political or religious codes; over-promotion of self | Natural teacher/spokesperson who must practise what he preaches; as a benefic, life encourages rather than forces |
| Saturn | Early frustration, self-doubt, distrust of intimacy, delayed recognition; risk of using others | Strong organiser/manager; patience and timing |
| Uranus | Social catalyst; nervous overload; radical disruption; "a law unto himself" | Exposes others' frailties to force needed change |
| Neptune | Hypersensitive, weak ego boundaries; escapism, self-deception; idealises partners, then is hurt | Grounded service, creative or spiritual outlet |
| Pluto | "Perhaps the most difficult" apex: obsessive, one-tracked, very private; torn between manipulative use of power and purging that urge | May rise to influence after long obscurity; recognition can come very late |

**Two apex planets** (an apex conjunction): the stronger is the one in its own sign or house, closer to an angle,
stationary, or nearer the exact midpoint of the opposition (Tracy Marks, via Tier DAA p.143). Tierney adds: ruling
the Asc or MC, or naturally ruling a base planet's sign or the empty-leg sign; note an apex that is retrograde or
intercepted.

### 5.3 Yod apex planets (Tierney) [Mod]
Morrison's "true Yod" needs the apex to be the slowest of the three bodies (else a "double quincunx"); Tierney stays
agnostic (Tier DAA p.145). Common theme: life begins "out of tune" with the environment, then a turning point
reorients it (Tier DAA pp.153–168). Frame as growth through adjustment, never as fate.

| Apex | Starting maladjustment → task |
|---|---|
| Sun | Internalised ego, low self-concept → self-correction, claiming a central purpose |
| Moon | Private emotional maladjustments from distorted early impressions → re-assimilate the past |
| Mercury | Scattered or faulty thinking (like Mercury retrograde) → reorganise how one learns and reasons |
| Venus | Feels socially awkward or alienated; very analytical about people (like Venus retrograde) → revalue relating |
| Mars | Misdirected energy, anger turned on the self → redirect drive outward |
| Jupiter | Long inner search for a workable faith; usually benign |
| Saturn | "A very karmic Yod": inconsistent early authorities; the turning point must not be forced before maturity |
| Uranus | Feels very different, rebellious → temper wilfulness into constructive originality |
| Neptune | Ivory-tower escapism; fear when ideals fail → ground the vision |
| Pluto | Deepest maladjustment, intense hidden perception, withdrawal → regeneration |

Synastry use (another person's planet on one's apex or reaction point; "composite Yods" where one person's planet
quincunxes the other's sextile pair, Tier DAA pp.150–152) is in `synastry.md` §4 (multipliers).

---

## 6. Marc Edmund Jones chart shapes

Jones classifies the **distribution of the ten planets** (Sun–Pluto only; **exclude** nodes, Part of Fortune,
angles) into seven types. The type is independent of house cusps, so it survives an unknown birth time
(the Moon's daily motion rarely changes it) (Jones GHI). Jones gives qualitative definitions; the thresholds
below are a codeable operationalisation — **borderline charts should be reported as "X with Y tendencies"**.

**Preprocessing:** sort the 10 longitudes; compute the 10 circular gaps between consecutive planets;
`G1` = largest gap; `span` = 360 − G1 (smallest arc containing all planets).

| Type | Jones's definition | Codeable rule (heuristic) | Temperament (Jones GHI) |
|---|---|---|---|
| **Bundle** | All planets "within the space of a trine aspect"; least common type | `span ≤ 120°` (accept to ~128° borderline) | Concentrated, self-gathered, narrow specialised interest; trailblazer at best, selfish at worst; "least responsive to any universal stimulus" |
| **Bowl** | All planets on one side of the zodiac, "dividing the circle in halves"; ideally a defining opposition at the rim | `120° < span ≤ 180°` (accept to ~188° if rim planets oppose within orb) | Self-contained; "always has something to bear"; sense of a mission or cause; the empty half is the challenge. Leading planet is secondary; **tilt (house position) of the bowl** matters more. If the bowl coincides with horizon/meridian = hemisphere emphasis |
| **Bucket** | Bowl + one planet ("handle") in the empty half; two planets only if in exact conjunction | Remove planet p; remaining 9 have `span ≤ 180°`; p lies in their empty arc | Focused, "nozzle-like" release of energy through the handle planet; handle shows special direction/gift. Handle upright (near middle of empty arc) intensifies. If bowl rim = horizon/meridian, handle is a **singleton** |
| **Locomotive** | All planets in two-thirds of the zodiac; an "empty trine" | `G1 ≥ 120°` and `span > 180°` (i.e. 120° ≤ G1 < 180°), occupied 240° fairly evenly filled | Self-driving, executive, dynamic, practical; strong sense of a lack or task to solve; moved by external factors |
| **Seesaw** | Two groups roughly opposed; 2v8, 3v7, 4v6, 5v5 (1v9 = bucket); "two symmetrically opposite empty segments of at least a square-aspect span each"; neither < a sextile, and only one that narrow | Two gaps `≥ 60°` (ideally both ≥ 90°), at most one < 90°, roughly opposite (midpoints 150–210° apart), each group ≥ 2 planets | Awareness of opposing views, weighing alternatives, consideration of others; can vacillate; a refinement of the bucket personality |
| **Splash** | Planets "fairly evenly spaced" around the whole wheel | `G1 < 60°` (approx.), ≥ 7–8 signs occupied, no two adjacent empty signs (Jones's Böhme example: three empty houses, none adjacent) | Universal interests, wide impersonal organisation; at worst scattered |
| **Splay** | Neither even nor symmetrical; strong aggregations at irregular points; "anything left over" | Residual: fails all above; typically 3+ irregular clusters | Rugged individualist, resists pigeon-holing, purposeful emphases where the clusters fall |

**Leading planet (Locomotive and Bowl):** of the two planets bordering the empty space, the one that "forms its
aspect clockwise" across the gap (Jones GHI) — i.e. the planet at the **counterclockwise (higher-longitude) edge
of the empty arc**, the first planet met in zodiacal order after the gap. It leads the procession in diurnal
(clockwise) motion. It is "the point of application" — where and how the native applies effort. Irrespective of
applying/separating.

**Suggested test order:** Bundle → Bowl → Bucket → Seesaw → Locomotive → Splash → Splay.

**Hemisphere emphasis** (all ten planets above/below horizon or east/west of meridian) is a separate "focal
determinator" that requires a reliable birth time (Jones GHI). Singletons "by disposition" and "by hemisphere"
are also focal determinators (Jones GHI) — see `dignities.md` for final dispositors.

**Other focal determinators** (Jones GHI pp.177–178): cosmic cross (T or grand cross), grand trine, stellium,
**panhandle** and **close pairs** (§5); a **preponderance** of one sign class, house class or aspect type — and
an **element with no planets**, which marks "an active sensitiveness", a particular need; a **quintile** (talent,
artistry) or **septile** (a "fatality", underlying compulsion) in close orb; the **elevated planet** (nearest the
MC: emphasis on public position) and the **rising planet** (just *below* the horizon, nearest the Asc: emphasis on
personality). The last two need a reliable birth time.

---

## 7. Declination

Declination δ = angular distance north (+) or south (−) of the celestial equator.
`sin δ = sin β·cos ε + cos β·sin ε·sin λ` (λ ecliptic longitude, β ecliptic latitude, ε true obliquity ≈ 23°26′).
Get δ from the engine's `chart` output if available.

### 7.1 Parallels and contraparallels

| Aspect | Rule | Orb | Meaning |
|---|---|---|---|
| Parallel ∥ | same hemisphere, `|δ1 − δ2| ≤ orb` | **1°** (Tomp AiA; Denlinger in Parallels; DECLINATII: "use only one degree, anything else is too wide"); some web tools use 0.7° for synastry (DECLINATII) | Like a mild conjunction; strongly reinforces a longitudinal aspect between the same pair (Tomp AiA; Hone via Parallels). DECLINATII: can be as strong as a conjunction |
| Contraparallel ⋕ | opposite hemispheres, `|δ1 + δ2| ≤ orb` | 1° | Like an opposition (Tomp AiA; Parallels) |

- Conjunct **and** parallel = an occultation-type contact, very powerful (forum note in Parallels;
  DECLINATII). Solar eclipses are Sun–Moon conjunct and parallel.
- One article in *Parallels* argues parallels act "unconditionally", more on feeling/intuition, giving
  self-contained, individualistic expression; many parallels (6+) = self-contained, private temperament; few =
  sociable, outgoing (Parallels, delineation article — treat as one author's view). **Author variant:** that
  article counts a parallel only when the same pair is *not* also in a major longitudinal aspect within 6°, and
  makes **no distinction between parallel and contraparallel** — unlike the table above. When the pair has both,
  it calls the combination especially important (Parallels chunks 8–9). Its pair-by-pair contrasts are summarised in
  `aspect-pairs.md` §1.
- **Why parallels work (Hand):** two bodies in parallel cross the horizon and meridian in pairs at the same
  moments on *every* pair of angles, i.e. a parallel is a permanent paran (§7.3); contraparallels synchronise
  nearly as well. Hand therefore groups parallels with parans rather than with zodiacal aspects; an eclipse is both
  (Hand Ess p.101).
- **Longitude equivalents (Denlinger/Boehrer) [Mod, optional]:** convert each declination to the zodiacal degree(s)
  where the Sun has that declination (a degree and its solstice-mirror point); fold OOB declinations back inside
  ε first. Plot these "L.E." points on a separate wheel to find hidden contacts (e.g. a longitudinal semisextile
  that is also a contraparallel shows there as an opposition). Planets whose L.E. equals their own longitude sit on
  the ecliptic's own declination curve and are flagged as extra-powerful, as are bodies near 0° declination or near
  the solstitial maximum (Parallels chunks 2–7). Denlinger's claim that L.E. points explain transits that "hit early" or
  "linger" is speculative; see `transits.md`.
- **Flag:** Westin says antiscia *are* parallels and contra-antiscia *are* contraparallels (Westin BtS). That is
  exactly true only for bodies on the ecliptic (β = 0: Sun, angles, and approximately Mercury/Venus/Mars when
  latitude is small). For the Moon and Pluto (latitude up to ~5° and ~17°) declination and antiscion contacts
  differ — compute both separately.

### 7.2 Out-of-bounds (OOB)
- **Definition:** a body is OOB when `|δ| > ε` (the Sun's maximum declination, currently ~23°26′) (Westin BtS;
  term coined by Kt Boehrer). The Sun itself can never be OOB.
- **Which bodies:** Moon (frequent, follows ~18.6-year standstill cycle), Mercury, Venus, Mars, Pluto ("the known
  rogue"), occasionally Jupiter and Uranus; **Saturn and Neptune have not been OOB for centuries** (Westin BtS).
- **Meaning:** the planet's energy is "unleashed, … without reins", beyond normal controls — exaggerated, not
  necessarily good or bad; common in highly gifted (or extreme) people; outside conventional limits (Westin BtS;
  Welch in DECLINATII). Moon OOB: unconventional emotional responses; often linked to mother issues and seeking
  security/prominence as substitute for unmet nurture (Welch in DECLINATII). Mercury OOB: iconoclastic,
  boundary-pushing speech (Welch in DECLINATII).
- Applies in natal, progressions, solar arcs, transits, horary (Westin BtS). Progressed planets going OOB bring
  out-of-the-ordinary situations/opportunities.
- **Grading OOB strength** (Westin BtS pp.15–16, after Boehrer): "the less frequent the occurrence, the more
  important the datum". OOB is normal in the solstice-bordering signs (Gemini, Cancer, Sagittarius, Capricorn);
  it is more extreme when the body is OOB in **any other sign** (a "maverick"), when it is also **retrograde or
  stationary**, when it stays OOB **many days**, and when its declination is **far beyond ε**.
- **Out-of-bounds Moon:** possible only in roughly 10-year windows centred on a Major Lunar Standstill, when the
  natal mean **North Node is in Capricorn through Gemini** (Westin: from about 23° Sagittarius back to about 6°
  Cancer; Forrest: occasionally the last degree of Sagittarius or first of Cancer). With the Node between about
  6° Cancer and 22° Sagittarius (Leo–Scorpio side) the Moon stays in bounds (minor standstill, max δ ≈ 18°10′–18°30′).
  In a window the Moon goes OOB about 2–2½ days in every 10–14; at the standstill its δ can reach ≈ 28°30′ (Westin BtS
  pp.24–25; Forrest BoM pp.56, 66–67). Forrest's peak OOB-Moon birth years: 1913, 1931–32, 1950, 1969, 1987–88, 2006,
  2024–25, give or take a couple of years; the extreme cases come as the Node passes from Pisces into Aries (Node
  enters Pisces 14 Dec 1914, 25 Jul 1933, 6 Mar 1952, 6 Oct 1970, 27 May 1989, 7 Jan 2008, 18 Aug 2026, 29 Mar 2045)
  (Forrest BoM pp.56, 67). Always compute the actual declination; these figures are approximate.
- **OOB Moon themes** [Evol] (Forrest BoM pp.55–60): a felt sense of being an outsider; choosing to leave
  conventional success; bold, groundbreaking or "zany" originality; breaking out of social constructs; theological
  outlaws; "out of this world" (astronauts). Forrest also lists sociopathy and alleged criminality among his
  examples: treat these only as shadow possibilities of unbounded energy, **never as a prediction**.
- **OOB "active point"** [Mod, optional] (Westin BtS pp.68–69, after Boehrer): excess = |δ_OOB| − ε (ε = maximum
  solar declination at the preceding solstice); active declination = ε − excess, same hemisphere; convert it to its
  longitude equivalent and that point's antiscion and use them as extra sensitive points by aspect, said to act in
  "hidden, unexpected" ways. Example: Venus 27N01 (22 Apr 1996), ε 23°26′ → excess 3°35′ → active point 21N51.
- **North vs south declination; 0° crossings** (Westin BtS p.13, Westin's view): north = outward, dispersing,
  more personal effort and control, expansion; south = conserving, drawing in, learning. Bodies crossing 0°
  declination (by progression or transit) tend to coincide with changes (marriage, divorce, career, moves, births);
  entering north declination = closure on something and a new, expanding start. The solstice degrees (0°
  Cancer/Capricorn) are also treated as powerful.

### 7.3 Latitude, line-ups and parans (Hand) [Mod]
- **Latitude matters for conjunctions.** Bodies conjunct in longitude can be far apart in the sky (Moon ☌ Mars on
  3 Jul 1939 were 10°15′ apart in latitude). Charles Jayne found **"line-ups"** (conjunct in longitude *and* at
  similar latitude) much stronger than ordinary conjunctions; an eclipse is the model case (Hand Ess p.93).
- Hand's working rule: for bodies within about ±20° of the ecliptic, ecliptic aspects stand, but a large latitude
  difference alters the contact in ways not yet understood (Hand Ess p.95). Fixed stars far off the ecliptic are
  a different case (see `fixed-stars.md`).
- Jayne's lunar idea (when the transiting Moon conjoins a natal planet at that planet's latitude, it can repeat for
  months and mark a long emotional period) is a transit technique; see `transits.md`.
- **Planet-to-planet parans:** two bodies are in paran when they cross any angles (rise, set, culminate,
  anti-culminate) at the same moment at the birth latitude, whether or not they are on angles at birth. They are
  one of the oldest linkages (Babylonian; Ptolemy's *paranatellonta*); Hand suggests about a 4° orb in RAMC and gives
  a worked table of rising/culminating/setting times (Carter inauguration) (Hand Ess pp.99–101). Paran transits
  also work and depend on geographic latitude. For star parans see `fixed-stars.md`.

---

## 8. Antiscia and contra-antiscia

**Formulas** (ecliptic longitude, 0° Aries = 0):
```
antiscion(λ)        = (180° − λ) mod 360      # mirror across the Cancer/Capricorn (solstice) axis
contra-antiscion(λ) = (360° − λ) mod 360      # mirror across the Aries/Libra (equinox) axis = antiscion + 180°
```
- Lilly's hand method: find the paired sign, then subtract the planet's degree from 30°. Saturn 20°35′ Leo →
  antiscion 9°25′ Taurus; contra-antiscion 9°25′ Scorpio (contrascia, quoting Lilly). Check: 180 − 140°35′ =
  39°25′ = 9°25′ Taurus ✓. (Lilly counts degrees from 1, so "the 14th degree" = 13°xx′; the formula avoids this.)
- **Antiscion sign pairs:** Gemini–Cancer, Taurus–Leo, Aries–Virgo, Pisces–Libra, Aquarius–Scorpio,
  Capricorn–Sagittarius. **Contra-antiscion pairs:** Aries–Pisces, Taurus–Aquarius, Gemini–Capricorn,
  Cancer–Sagittarius, Leo–Scorpio, Virgo–Libra.
- Points in antiscion have equal day-length / equal declination (for β = 0) — the solstice is the midpoint
  between a planet and its antiscion (contrascia).
- **Meaning [Trad]:** antiscion contact = "equal to a sextile or trine" (friendly, hidden connection);
  contra-antiscion = "of the nature of a square or opposition" (Lilly via contrascia). But an antiscion to a
  malefic still afflicts (Lilly CA lists the Sun in "the perfect Antiscion of a malignant planet" among sickness
  testimonies). Antiscia act like hidden or secret connections; useful in horary and synastry (contrascia).
- [Mod/Uranian]: Harvey/Smerillo treat antiscia as a special case of midpoints on the Aries/Cancer axis and of the
  12th harmonic; the Aries Point functions like a sensitive axis (contrascia, Uranian Group correspondence).
- **Orb:** not specified numerically in the library; use 1°–2° (tighter in horary).

---

## 9. Midpoints, Cosmobiology, Uranian, harmonics

### 9.1 Midpoints
- A **midpoint** (half-sum) A/B is the point halfway between A and B. It exists as a pair: the near midpoint and
  its opposite; both are valid, the nearer is customarily cited (Munk Mid).
```
d = ((λB − λA + 540) mod 360) − 180      # signed shorter arc, −180..180
near = (λA + d/2) mod 360 ; far = (near + 180) mod 360
```
  Munkasey's example: Sun 13°46′ Cancer (103°46′) + Mars 24°40′ Gemini (84°40′) → 94°13′ = 4°13′ Cancer (Munk Mid).
- **Midpoint hit / triad / planetary combination:** C = A/B when C is at 0°, 180°, 90°, 45°, 135° (Cosmobiology:
  harmonics 1, 2, 4, 8) or also 22.5° multiples (Uranian: harmonic 16) from the midpoint, within orb
  (Munk Mid). **Orb 1–2°, up to 3° with discretion** (Munk Mid). Ebertin: tighter orbs for slow planets (§3.2).
- **Planetary picture** (Hamburg/Uranian school, Alfred Witte): any relation `A + B − C = D` (mod 360);
  midpoints are a special case (A/B = C/D ⇔ A + B = C + D). Arabic Parts are planetary pictures (e.g. Fortune
  = Asc + Moon − Sun) (Munk Mid).
- **Interpretation:** read C = A/B as "C activates/expresses the A–B combination". Ebertin's
  *Combination of Stellar Influences* (COSI) is the classic dictionary (cited by Munk Mid, de Montfort CMC,
  Eb Tr); COSI itself is not in the library, **but a full midpoint dictionary is: Munkasey's *Midpoints*
  (Munk Mid)** — use it as the working reference. Example from Ebertin: Mars = Uranus/Asc, "to be threatened,
  injured" — Ebertin uses such event-level keywords as possibilities, not certainties; report them as his reading, under the reading policy (Eb Tr).
- **Using Munkasey's dictionary** (Munk Mid pp.25–26, 55–366; printed pages = PDF − 1): 78 combinations = every pair of the
  10 planets + Node, Asc, MC (Sun/Moon p.55 … Asc/MC p.363), four pages each:
  1. *Basic ideas*, then three-line "Thesis" / "Anti" contrasts (Anti = contrasting, **not** "bad") for personal
     life, relationships and politics/business, plus a "With Body or Mind" list.
  2. The midpoint **activated by each other planet/point** (e.g. Sun/Saturn p.76: = Mars "abrupt, abrasive",
     endurance in competition; = Uranus unexpected barriers; = Neptune neglect of discipline; = MC realistic goals,
     need for security).
  3. Concept phrases (associative keywords).
  4. The combination with itself (for progressions/directions/transits) and the strongest/weakest example charts.
  Munkasey stresses his texts are "pure" planetary meanings: always add the sign pair and house pair the midpoint
  axis falls across (p.25). Do not read the "Body or Mind" lines as diagnoses (see `medical.md` and
  `consultation-ethics.md`).
- **Munkasey's harmonic ↔ planet equivalences** [Mod, idiosyncratic] (Munk Mid pp.17–18, App. A–B pp.367–383):
  H1 conjunction = Sun, H2 opposition = Moon, H3 trine = Jupiter, H4 square = Saturn, H5 quintile and H10 decile =
  Mercury, H6 sextile = Venus, H8 semisquare/sesquiquadrate = Mars, H9 novile = Neptune, H11 undecile = Uranus,
  H12 semisextile = Pluto, H7 none. So "Saturn sextile X" ≈ Venus/Saturn; by sign/house affinity, Saturn in the 7th ≈
  Venus/Saturn, Venus in Leo ≈ Sun/Venus, Mercury in Aquarius ≈ Mercury/Saturn and Mercury/Uranus. Use this only as
  a way into the dictionary, labelled as Munkasey's system.
- **Munkasey's weighting** (Munk Mid pp.19–22): orb 1–2° for midpoints (3° with discretion; ±½° for research;
  0.1° in rectification). His "Midpoint Weighting Analysis" scored hits at about 20 harmonics with tiered orbs
  (1.5° conjunction/opposition, 1.2° square/trine, smaller for higher harmonics) and a bell-curve weight for
  closeness, so trines, sextiles and quincunxes to midpoints counted too, breaking with the Cosmobiology
  convention of harmonics 1-2-4-8(-16). Useful if the engine ever ranks midpoint hits.
- Tompkins: a wide aspect is "pulled into" exactness by an exact midpoint (Thatcher: Sun/Mars midpoint exactly
  squares the Jupiter–Pluto opposition, so the wide Sun–Mars conjunction acts as part of an exact T-square)
  (Tomp AiA).
- Key midpoint axes: Sun/Moon (relationship, inner marriage), Asc/MC (personal identity point), and the
  Aries Point (0° cardinal) — contact with the world/public (Munk Mid; contrascia).
- Solar arc directions are the preferred timing tool of midpoint users (Munk Mid; see the predictive file).

### 9.2 The 90° dial
Dial position = λ mod 90 (the zodiac folded four times: cardinal, fixed, mutable signs overlaid). Conjunctions on
the dial = 0°/90°/180° in the chart; a pointer and its 45° opposite show 45°/135° relations. It makes harmonic
1–2–4–8–16 relationships visible at a glance (Munk Mid). Implement: for each planet compute `λ mod 90`; for every
pair compute their dial midpoint; list planets within orb of `m` or `m + 45` (mod 90).

### 9.3 Harmonics (briefly)
- Aspect = harmonic: conjunction H1, opposition H2, trine H3, square H4, quintile H5, sextile H6, septile H7,
  semisquare H8, novile H9, decile H10, semisextile H12 (Munk Mid; Tier DAA citing Addey).
- **Harmonic chart:** λ_H(n) = (n · λ) mod 360. Planets conjunct in the H-n chart are in an aspect of k·360/n in
  the natal chart. H5 = creativity/style/power, H7 = inspiration/compulsion, H9 = idealism/completion (Addey via
  Tier DAA; HZ Asp).
- Orbs scale with 1/n in strict harmonic theory (Addey via Tomp AiA) — this is why minor aspects need tight orbs.
- **Octave families (Hand):** n and 2n, 4n, 8n… share a "tone" (see §2.2): the 3-6-12-24 family is trine-like, the
  1-2-4-8-16 family conjunction/hard-like. Strings of 7½° or 11¼° micro-aspects matter only when they link into one
  chain (Hand's own chart is "one enormous string" of 11¼°s on the 90° dial); isolated ones mean little. A chart full
  of plain trines reads as contentment bordering on inertia (Hand Ess pp.23–27).

---

## 10. Rudhyar phase approach

[Mod — humanistic] Rudhyar: no aspect between two planets can be understood unless seen as **a phase of the
cycle from conjunction to conjunction**; the lunation cycle is the prototype for every planetary pair (R&R AA;
Rudhyar LC). At the conjunction the **slower** planet gives a new impulse to the **faster**; the faster "carries it
out" through the waxing half (involution, building forms) and, after the opposition, disseminates, revalues and
releases it in the waning half (R&R AA).

**Compute:** `phase = (λ_faster − λ_slower) mod 360`, using **mean-motion order**: Moon > Mercury, Venus, Sun
> Mars > Jupiter > Saturn > (Chiron) > Uranus > Neptune > Pluto. (HZ prefers the *actual* daily speed to decide
applying/separating; for the phase-cycle archetype the mean order is the standard choice.)
**Mercury–Sun and Venus–Sun:** these never reach large elongations; Rudhyar divides their cycle at the inferior
and superior conjunctions — **Promethean** (morning star, rising before the Sun, inferior → superior conjunction,
waxing: forward-looking, reforming) vs **Epimethean** (evening star, superior → inferior, waning:
precedent-based, conservative, consolidating) (R&R AA).

### 10.1 Eight-phase scheme (Rudhyar LC — the lunation types, generalisable to any pair)

| Phase | Angle (faster ahead of slower) | Keynotes |
|---|---|---|
| New | 0–45° | Subjective, impulsive, instinctive projection of a new impulse; acts before understanding |
| Crescent | 45–90° | Struggle to break free of past inertia; self-assertion, mobilising resources |
| First Quarter | 90–135° | Crisis in action; decisive building, clearing the ground, will |
| Gibbous | 135–180° | Analysis, perfecting technique, striving for meaning and growth |
| Full | 180–225° | Objectivity, illumination, relationship, fulfilment (or separation) |
| Disseminating | 225–270° | Demonstration; spreading what was realised; teaching, crusading |
| Last Quarter | 270–315° | Crisis in consciousness; reorientation of belief, letting go of forms |
| Balsamic | 315–360° | Release, completion, seed for the future, prophetic/sacrificial sense |

### 10.2 Twelve-phase scheme (R&R AA, 30° steps)

| # | Range | Name (R&R AA) | # | Range | Name |
|---|---|---|---|---|---|
| 1 | 0–30° | Being (subjective) | 7 | 180–210° | Realizing |
| 2 | 30–60° | Focusing | 8 | 210–240° | Sharing |
| 3 | 60–90° | Organizing | 9 | 240–270° | Understanding |
| 4 | 90–120° | Deciding | 10 | 270–300° | Revaluing |
| 5 | 120–150° | Expressing | 11 | 300–330° | Reorganizing |
| 6 | 150–180° | Improving | 12 | 330–360° | Releasing |

- **Source error flagged:** R&R AA prints Phase 12 as "300° to 359°59′"; it should be 330°–360°.
- The waxing square (≈82–98°) is a "change of gears": a decision and commitment that builds form; the waning
  square is a crisis of meaning (R&R AA). A waxing trine expresses/externalises; a waning trine understands and
  disseminates. A waxing sextile organises; a waning sextile reorganises (R&R AA).
- **Use:** add the phase to every major aspect ("waxing square Mars–Saturn" vs "waning square") and to unaspected
  pairs of importance (e.g. Sun–Moon phase is always relevant; Venus–Mars phase for the personal-emotional
  life; Jupiter–Saturn for social integration) (R&R AA).

### 10.3 Phase keynotes for specific pairs [Evol]
Forrest applies the eight 45° phases to three more pairs (Forrest BoM pp.226–235). Phase = faster planet's lead.

| Phase | Venus ahead of Mars (love and desire) | Jupiter ahead of Saturn (ambition vs reality) | Uranus ahead of Neptune (generational "myth of the world"; approx. entry years) |
|---|---|---|---|
| 1 (0–45°) | New contacts; innocence; sexual charisma often unrecognised; claiming sexual autonomy | Big dreams, visionary aims, utopianism, ideas ahead of their time | 1821–45, 1993–2017: a new vision slips almost unnoticed into belief |
| 2 (45–90°) | Emerging sexual identity and confidence; charm; others seen as symbols; need for breadth of experience | Pioneering, audacity, untested methods, "betting the house" | 1845–68 |
| 3 (90–135°) | Sexual drama; autonomy vs commitment; challenging partners; facing consequences | Challenging authority, breaking rules, rivalries, consequences | 1868–87 |
| 4 (135–180°) | Romantic renaissance; the big love story; seeking spiritual fulfilment through relationship | Teamwork, co-creation; risk of losing the vision "in committee" | 1886–1906 |
| 5 (180–225°) | Consummation, commitment, marriage, the long haul; fated-feeling love | Manifestation; "the person of the hour"; risk of institutional paralysis | 1906–31 |
| 6 (225–270°) | Mature love; marriage as a bond of two flawed people; the creative couple | Mastery or going through the motions; becoming an institution; calcification | 1931–54 |
| 7 (270–315°) | Tender, selfless caring; forgiveness; ritual and predictability; bonds that must be released | Passing the torch, apprentices, endgames, conserving the good of the past | 1954–72 |
| 8 (315–360°) | Mystical connection; "known you before"; completing old business; release, endings | Letting go, release of ego-investment, prescience | 1972–93 |

**Pluto-phase reading (Green) [Evol]:** Green reads every aspect *from Pluto* (count from Pluto in zodiacal order)
as a stage of one evolutionary cycle, minor harmonics included. Waxing: 0° instinctive, unselfconscious start of a
new purpose; 30° first conscious identification with it; 45° struggle to shake off old conditions; 60°
self-observation, apart from outer influence; 72° individualising the purpose; 90° a new structure must be built,
with creative tension against sliding back into old patterns; 120° full awareness of the process; 135° peak of
individual will, then challenge from the environment; 144°/150° adjusting the purpose to serve others. Waning: 180°
the purpose must be given social meaning; 225° learning society's rules; 270° crisis of consciousness; 315°–360°
completion and seeding of the next cycle. Green also holds that **the number of aspects Pluto makes shows the pace
of transformation in this life**, and that soft Pluto aspects can still bring resistance to change (Green PSJ
ch.3). Use with the evolutionary lens only (see `planets.md` for Pluto).

### 10.4 Hellenistic lunar phases [Trad]
The ancient scheme is separate from Rudhyar's eight; **ancient authors did not use phases for personality
typing** (George AATP1 pp.333–336). Porphyry gives 7 phases; Paulus, Valens and Rhetorius 11:

| # | Phase | Moon's elongation from the Sun |
|---|---|---|
| 1 | Conjunction | same degree |
| 2 | Coming forth | 1° past (not yet visible) |
| 3 | Rising (first visibility) | ~15° |
| 4 | Waxing crescent | 45° (Valens, Rhetorius) or 60° (Porphyry, Paulus) |
| 5 | First half (quarter) | 90° |
| 6 | First gibbous | 135° (Valens), 120° (Paulus), 110° (Porphyry) |
| 7 | Full | 180° |
| 8 | Second gibbous | 225° (Valens) or 240° (Paulus) |
| 9 | Second half (last quarter) | 270° |
| 10 | Waning crescent | 315° or 300° |
| 11 | Setting | from 345° (15° before conjunction) |

Paulus mentions an optional "nearly full" phase at 150°. Valens and Rhetorius read the **house of the phase and the
ruler of its sign** for particular topics (e.g. the conjunction for reputation and power, the rising phase for
length of life — the latter is not used in readings here). Ptolemy's quarters by quality: New → First Quarter
moist, → Full hot, → Last Quarter dry, → New cold (Tet. I.8, via George AATP1 p.333).

---

## 11. Dispositors and mutual reception

Pointer — full rules in `dignities.md`.
- **Dispositor:** the ruler of the sign a planet occupies "disposes" of it. Follow ruler → ruler to build a
  **dispositor chain/tree**. A planet in its own sign ends a chain: if every chain ends at one such planet, it is
  the **final dispositor** (a focal determinator; Jones calls a lone end-point a "singleton by disposition") (Jones GHI).
- **Mutual reception:** two planets each in the other's sign (or exaltation, etc.) — they "help" each other
  even without an aspect; in traditional work reception plus aspect is much stronger than aspect alone. A chain
  ending in a mutual reception loop has no single final dispositor.
- Use traditional rulers for traditional work; state when modern rulers (Uranus/Neptune/Pluto) are used.

---

## 12. Weighing and synthesis

**Step-by-step for natal aspect work**
1. List aspects with the default orbs (§3.3). Mark: orb, applying/separating, waxing/waning phase,
   out-of-sign, partile, parallel reinforcement.
2. Rank: (a) aspects to Sun, Moon, Asc ruler, MC/Asc (with reliable time); (b) tightest orbs (≤ 3°); (c)
   applying; (d) aspects forming configurations; (e) aspects repeated by another technique (same pair also in
   parallel, midpoint, antiscion, or by sign/house rulership — "aspects confirm what the chart says in other
   ways" (Tomp AiA)).
3. Identify configurations (§5) and the chart shape (§6); note the apex/handle/leading planet and singletons.
4. Read each important aspect as planet A's function × planet B's function, coloured by aspect type, then by signs,
   houses and rulerships (HZ Asp ch. 3 method). Hard aspects are often the productive ones (Tomp AiA; Tier DAA).
5. Note what is **missing**: unaspected planets (act autonomously, in "all or nothing" fashion, HZ Asp; §12.1) and
   important pairs with no contact (Tierney 1992 preface: "no-aspect aspects").
6. Note a **ruling aspect type** if one clearly predominates (§12.1).
7. Synthesise into 3–5 dominant themes; do not read every aspect.

### 12.1 Unaspected planets, duets, ruling aspect type (Hamaker-Zondag) [Mod]
- **Definition:** unaspected = no **major** aspect to another planet, however many minor aspects it has. Aspects
  only to the Asc/MC do not integrate it (a planet trine only the Asc is "virtually unaspected"), and aspects to the
  Part of Fortune or the Node help even less (HZ Asp pp.61–64).
- **Behaviour:** felt strongly but erratically, all or nothing; the person keeps searching for that function,
  struggles to grasp it, and often overcompensates, which can look like talent (HZ cites Russell, Curie, Marx and
  Gandhi with unaspected Mercury; Hamblin's composers) (HZ Asp pp.61–65).
- **Outlets:** a **reception** partner gives a channel (though HZ sometimes saw a "split personality" effect, the
  reception intensifying the planets' separate action); **another person's chart** aspecting it creates a strong,
  hard-to-explain bond, while hard aspects from a partner leave the native feeling exposed (HZ Asp p.64) — relevant
  in synastry.
- **Duet:** two planets in major aspect only with each other behave like a pair of unaspected planets: two
  inseparable but unintegrated factors acting together in all-or-nothing fashion (HZ Asp p.65). HZ gives
  per-planet sketches (pp.66–73), e.g. unaspected Sun: identity search and insecurity that can drive power-seeking;
  unaspected Moon: swings between hypersensitivity and unapproachability, a complicated bond with the mother;
  unaspected Mercury: restless mind, endless analysis.
- **Ruling aspect type** (only if one major type clearly predominates; 3 trines vs 4 sextiles is not enough;
  minor-aspect predominance is unreliable) (HZ Asp pp.76–78):

| Predominant | Reading |
|---|---|
| Conjunctions | Energy, talent, concentration; risk of one-sidedness |
| Sextiles | Potential needing development; early self-doubt |
| Squares | Resolute, not the easy path; may misjudge relationships but has the drive to repair |
| Trines | Smooth road, but brittle under later progressions: "the native with trines caves in more readily than the one with squares"; risk of immaturity and love of ease |
| Oppositions | Need to confront; devil's-advocate stance that weighs both sides; mulls longer than the square type |

**Common pitfalls**
- Stretching orbs to "find" aspects (Tier DAA); mixing up aspects at wide orbs (Tompkins mistook a quintile for
  a 6° trine) (Tomp AiA).
- Calling trines simply "good" and squares "bad" — hard aspects build character; trine-heavy charts can lack drive
  (Tier DAA; HZ Asp).
- Ignoring out-of-sign status, or treating whole-sign aversion as an aspect in traditional work.
- Using angles and Moon aspects when the birth time is unreliable (Moon moves ~13°/day; Asc ~1° per 4 min).
- Confusing applying/separating with approaching/departing (HZ terminology, §4.1).
- Reading generational outer-planet aspects as personal traits.
- Event-level keywords (e.g. Ebertin's "injury" readings, AstroInc's illness emphases for quincunxes) must not be
  turned into fatalistic predictions; frame as tendencies and areas of care, and refer health/legal/financial
  questions to qualified professionals.

---

## Sources

| Shorthand | Title / author | Local file (text cache) |
|---|---|---|
| Lilly CA | William Lilly, *Christian Astrology* Vol. 1 (1647) | `108678613-Christian-Astrology-Vol-1-William-Lilly.txt` |
| Lilly IA | William Lilly, *An Introduction to Astrology*, ed. Zadkiel (1835/1852) | `AR___OceanofPDF.com_An_Introduction_to_Astrology_-_William_Lilly.txt` |
| Brennan HA | Chris Brennan, *Hellenistic Astrology: The Study of Fate and Fortune* | `AR___OceanofPDF.com_Hellenistic_Astrology_-_Chris_Brennan.txt` |
| George HAC | Demetra George, *Elements of Hellenistic Astrology* course notes (2007) | `391637417-h3l3nistic-astrology.txt` |
| Tier DAA | Bil Tierney, *Dynamics of Aspect Analysis* (2nd ed.) (pages cited = printed = PDF − 3) | `805732331-Bil-Tierney-Dynamics-of-Aspect-Analysis.txt` |
| Tomp AiA | Sue Tompkins, *Aspects in Astrology* (pages cited = PDF pages of the OceanofPDF copy) | `AR___OceanofPDF.com_Aspects_in_Astrology_-_Tompkins.txt` (also `aspects-in-astrology-a-guide-...-62.txt`) |
| HZ Asp | Karen Hamaker-Zondag, *Aspects and Personality* (1990) (printed = PDF − 3) | `522743162-Aspects-Book-Karen-Hamaker-Zondag-1990-Aspects-A.txt` |
| Pel PiA | Robert Pelletier, *Planets in Aspect* | `Planets-in-Aspect by Robert-Pelletier.txt` |
| SA AH | Frances Sakoian & Louis Acker, *The Astrologer's Handbook* | `79765261-The-Astrologer-s-Handbook-Gnv64.txt` |
| Cunn SH | Donna Cunningham, *The Stellium Handbook* | `388169087-The-Stellium-Handbok.txt` |
| Jones GHI | Marc Edmund Jones, *The Guide to Horoscope Interpretation* (printed = PDF − 11) | `605707055-Marc-Edmund-Jones-The-guide-to-horoscope-interpretation-patterns.txt` |
| Westin BtS | Leigh Westin, *Beyond the Solstice by Declination* (printed = PDF − 7) | `846465998-Leigh-Westin-Beyond-the-Solstice-by-Declination.txt` |
| DECLINATII | Romanian compilation of declination/OOB articles (incl. Pamela Welch, "Those Wild Out-of-Bounds Planets"; S. Tarasov) | `512686756-DECLINATII.txt` |
| Parallels | Compilation: Bette Denlinger "Declination Charts"; anonymous parallels-vs-aspects article; forum notes (cited by 3000-char chunk) | `257546181-Parallels.txt` |
| contrascia | Article on antiscia/contra-antiscia quoting Lilly; Uranian Group correspondence (Smerillo) | `253013065-contrascia-pdf.txt` |
| Munk Mid | Michael Munkasey, *Midpoints: Unleashing the Power of the Planets* (1990) — the library's midpoint dictionary; printed page = PDF − 1 | `70502869-Midpoints-Unleashing-the-POwer-Of-The-Planets.txt` |
| Hand Ess | Robert Hand, *Essays on Astrology* (1982), ch.2 "Wave Theory", ch.9 on declination and latitude | `863946927-Robert-Hand-Essays-on-Astrology-Schiffer-1982.txt` |
| Martin MtP2 | Clare Martin, *Mapping the Psyche* vol. 2: Planetary Aspects and the Houses (PDF pages) | `707399148-Mapping-the-Psyche-Volume-2-Planetary-Aspects-the-Houses-of-the-Horoscope.txt` |
| Greene OP | Liz Greene, *The Outer Planets and Their Cycles* (printed = PDF − 8) | `570355823-Liz-Greene-The-Outer-Planets-and-Their-Cycles-...txt` |
| Avelar OHS | Helena Avelar & Luís Ribeiro, *On the Heavenly Spheres* (printed = PDF − 32) | `AR___OceanofPDF.com_On_the_Heavenly_Spheres_-_Helena_Avelar.txt` |
| George AATP1 | Demetra George, *Ancient Astrology in Theory and Practice* vol. I (printed = PDF − 32) | `Ancient_astrology_-_demetra_George_Vol_1.txt` |
| Forrest BoM | Steven Forrest, *The Book of the Moon* | `742243087-The-Book-of-the-Moon-Discoveri-Steven-Forrest.txt` |
| Green PSJ | Jeff Green, *Pluto: The Evolutionary Journey of the Soul* vol. 1 (Serbian translation; ch.3 "Pluto in aspect") | `254062025-Jeff-Green-Pluton.txt` |
| Maerz A4P | John Lawrence Maerz, *Astrology 4 Purpose, Power & Perspective* (esoteric) | `AR___OceanofPDF.com_Astrology_4_Purpose_Power_n_Perspective_-_Maerz_John.txt` |
| MoonQxVenus | Blog posts on Moon quincunx Venus (51percentawesome, 2013; Romanian translation with English originals) — pop source | `563568326-LUNA-INCONJUNCTIE-VENUS-Natala-Si-Tranzit-Traducere-Sait (1).txt` |
| Eb Tr | Reinhold Ebertin, *Transits: What Days Favor You* (AFA) | `544240763-Reinhold-Ebertin-Transits-What-Days-Favor-You-...txt` |
| de Montfort CMC | Gregory J. de Montfort, "Conjunctions to the Midheaven" | `118964563-Conjunctii-la-MC.txt` |
| R&R AA | Leyla Rael & Dane Rudhyar, *Astrological Aspects: A Process-Oriented Approach* (pages cited = PDF pages) | `633437269-Dane-Rudhyar-Leyla-Rael-Astrological-Aspects-...txt` |
| Rudhyar LC | Dane Rudhyar, *The Lunation Cycle* | `AR___OceanofPDF.com_The_Lunation_Cycle_-_Dane_Rudhyar.txt` |
| AstroInc | "That Inconjunct – Quincunx – The Not So Minor Aspect" (Sakoian/Acker-style delineations) | `428562042-Astro-Inconjunctions-and-Index.txt` |

Original PDFs: `~/Desktop/astrology books/` (and `additional_resources/` for `AR__` files).
