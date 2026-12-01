# Astrocartography (A*C*G), Parans, Local Space, Relocation

> **Use this file when** the querent asks *where* to live, work, study, travel, retire or find love; when
> reading an astrocartography (ACG) map, a relocated chart, a local-space chart, or latitude crossings
> (parans); or when timing a move (cyclocartography). It gives the exact line math (for checking the
> engine's output), the conventions that differ between programs, orb-in-distance rules by author, and
> planet × angle delineations. Tropical zodiac throughout.

## Contents
1. [What A*C*G is (Lewis)](#1-what-acg-is)
2. [The math of the lines](#2-the-math-of-the-lines)
3. [In mundo vs in zodiaco](#3-in-mundo-vs-in-zodiaco)
4. [Parans / latitude crossings](#4-parans--latitude-crossings)
5. [How far does a line reach? (orbs in distance)](#5-how-far-does-a-line-reach)
6. [Relocation charts](#6-relocation-charts)
7. [Local Space astrology](#7-local-space-astrology)
8. [The four angles in A*C*G](#8-the-four-angles) (8.1 which side of a line)
9. [Planet-on-line delineations (Sun–Pluto × AS/MC/DS/IC)](#9-planet-on-line-delineations)
10. [Chiron and Node lines](#10-chiron-and-node-lines)
11. [Crossings and combinations](#11-crossings-and-combinations) (Lewis's 45 pair keys; aspect lines; case index)
12. [Answering "where should I live / work / love?"](#12-answering-where-questions)
13. [Cyclo*Carto*Graphy and timing](#13-cyclocartography-and-timing)
14. [Pitfalls, ethics, source reliability](#14-pitfalls-ethics-source-reliability)
15. [Sources](#sources)

---

## 1. What A*C*G is

- **Astro\*Carto\*Graphy** was developed by **Jim Lewis** (work begun 1975; Marc Edmund Jones Award 1978);
  he trademarked the name, and his **Cyclo\*Carto\*Graphy** (1982) was patented (Lewis & Guttman BoM, author
  bio). Many practitioners write "astrocartography" without asterisks; Brennan avoids the asterisks
  deliberately (Brennan/Woods podcast).
- Premise (BoM intro): the birth moment is fixed, but **if you move you meet the chart you would have had
  if born there**. A planet's power depends on **angularity** (closeness to ASC, DSC, MC, IC) — ACG
  draws, on a world map, every place where each body was exactly on one of the four angles at birth.
- 10 bodies × 4 angles = **40 lines**; modern maps add Chiron, Nodes, Lilith, asteroids (Furst, Hermes,
  Woods).
- **Abbreviations** (BoM standard): SU MO ME VE MA JU SA UR NE PL; angles ASC, DSC, MH (=MC), IC.
  "SU DSC" = Sun-on-Descendant line. "SU/DSC\*UR/MH" or "SU\*UR" = a **latitude crossing (paran)**, not a line.
- **Zenith** ("little boxes" on the MC lines, BoM): the point on a planet's MC line where the planet was
  straight overhead (latitude = its declination). It's described as a centre of intense energy, and it also
  has a latitude effect (BoM).
- Lewis's working principles (BoM "Voice of Experience"):
  1. **Lines are permanent** (natal).
  2. **Lines are modified by time** — transits and progressions (Cyclo\*Carto\*Graphy).
  3. **Remote activation** — a place can affect you without your going there (dealing with it from afar, e.g.
     business, partners, news). Monahan builds whole "activate remotely" practices on this.
  4. **Places of no influence** — no line near: nothing extra is emphasised beyond natal importance; Lewis's
     booklet treats it as neutral ground "to develop what is needed".
  5. **Crossings** affect their whole latitude.
  6. **No good or bad planets** — "problems result only when one tries to use the right planet for the
     wrong purposes" (paraphrase, BoM).
- **Lines near the birthplace** = the natally angular planets → lifelong traits that don't go away when
  you move (Lewis booklet).
- **Traditional precursor [Trad]:** before maps, "where should I live?" was a horary question. Lilly (CA ch.22) chose
  the direction from the chart quarter and sign of the Ascendant ruler and favoured places ruled by the sign of L1,
  of the North Node, or of the planet the Moon applies to (recipe in `horary.md` §14.2; sign-to-country rulerships in
  `mundane.md`). Use it when a client asks a one-off "should I move to X?" question rather than for a natal map.

---

## 2. The math of the lines

Inputs for each body: **apparent geocentric right ascension α and declination δ** (true equator and equinox
of date) at the birth instant, plus **Greenwich Apparent Sidereal Time** GAST (degrees) at that UT. Longitudes λ are
east-positive and normalized to (−180°, +180°].

Basic identity: local sidereal time = **RAMC = GAST + λ_east**. A body is on the local meridian when
RAMC = α, i.e. hour angle H = RAMC − α = 0.

### 2.1 MC and IC lines (meridians — straight north–south lines)
```
λ_MC = α − GAST                    (planet culminating: RAMC = α)
λ_IC = α − GAST + 180°             (planet anti-culminating)
```
They run from pole to pole at a constant longitude. On a Mercator map they're vertical.

### 2.2 ASC and DSC lines (curves)
For each latitude φ, compute the semi-diurnal arc H₀ (geometric horizon, altitude 0°):
```
cos H₀ = − tan φ · tan δ          (requires |tan φ · tan δ| ≤ 1)
Rising (ASC line):   H = −H₀  →  λ_ASC(φ) = α − H₀ − GAST
Setting (DSC line):  H = +H₀  →  λ_DSC(φ) = α + H₀ − GAST
```
- Iterate φ from −89° to +89° in small steps (≤0.5°) and plot.
- **At the equator** H₀ = 90°: the ASC line is exactly 90° of longitude west of the MC line, and the DSC
  line is 90° east of it.
- **Existence limit:** lines exist only for |φ| < 90° − |δ|.
  - In the hemisphere **of the same sign as δ**, as φ → 90° − |δ| the body becomes circumpolar, H₀ → 180°,
    and **the ASC and DSC curves meet the IC line**.
  - In the opposite hemisphere the body never rises; H₀ → 0°, and **ASC and DSC meet the MC line**.
  - That's why high-declination bodies (Moon, Pluto, Venus at times) have curves that bend sharply at high
    latitudes. And it's why the polar regions collect many crossings — Lewis says they tend to cancel out
    but are intense and usually unpleasant places.
- **Zenith point**: on the MC line at φ = δ (must satisfy |δ| ≤ 23.44° for the Sun; Moon up to ~28.6°).

### 2.3 Convention choices the engine must state

| Choice | Common practice | Effect |
|---|---|---|
| Horizon | Geometric (alt 0°), **no refraction** | Refraction (≈0.57°) would shift ASC/DSC lines by roughly 0.6°/cos-factor; most ACG software ignores it. *(Unverified in library — flag.)* |
| Moon parallax | Usually geocentric (no topocentric correction) | Topocentric Moon can differ by ≈1°, which moves Moon lines ~100 km. Say which is used. |
| Sidereal time | Apparent (GAST) vs mean (GMST) | Difference ≤ ~1.2 s of time (≈0.005°). Negligible. |
| Mundo vs zodiaco | Lewis = **in mundo** (actual RA/Dec) | See §3. Matters for Moon, Pluto, Venus, Chiron, asteroids, Lilith. |

### 2.4 Birth-time sensitivity (critical)
- An error of **4 minutes of clock time = 1° of RAMC = 1° of longitude** shift for **all** lines. 1° of
  longitude = 111.32 × cos φ km (≈111 km at the equator, ≈72 km at 50°N).
- If the true birth time is **later**, GAST is larger and **every line shifts west**. If it's earlier, they shift east.
- So an unrectified time (±15 min) means each line is uncertain by ≈±4° of longitude (≈±300–450 km).
  Say so explicitly when the time is rounded ("about 3 pm").
- **Reverse use: rectifying by lines [experimental].** Furst shifts the birth time until the lines fall on the
  places where the person actually lived, married, studied, fought or prospered. His "Survivor" was born in 1943
  on a Manchurian battlefield under a Mars-DSC × Uranus-MC crossing. Once that piece fitted, her Venus-MC line
  ran near Sapporo and Tokyo (her husband's home, career help) and a Sun-DSC line near Hawaii (where she lives,
  supported) (FYBP pp.125–128). He tries the same on Arundhati Roy, Atatürk and the Dalai Lama (MoP pp.322–324).
  Agent rule: use it only to check a provisional rectification, require **several independent places** that match,
  and state the residual uncertainty. Maciá's school uses azimuth lines the same way (§7).

### 2.5 Distance helpers
- 1° latitude ≈ 111.0 km ≈ 69 mi (constant). 1° longitude ≈ 111.32·cos φ km.
- Near an **MC/IC line**, east–west distance d corresponds to an MC orb of d/(111.32 cos φ) degrees of RA. That's
  roughly the same as zodiacal degrees for bodies near the equinoxes; check the actual figure in the relocated chart.
- Near an **ASC/DSC line**, the relation between kilometres and the ASC orb in zodiacal degrees depends on
  latitude and declination (rising-sign speed). **Don't convert by rule of thumb.** Cast the relocated chart
  and read the actual orb.
- Great-circle distance between a city and the nearest point of a line: compute the line as a dense
  polyline and take the minimum haversine distance. Don't use the east–west offset for ASC/DSC curves, which can run diagonally.

---

## 3. In mundo vs in zodiaco

| | **In mundo** (Lewis A*C*G default) | **In zodiaco** |
|---|---|---|
| What is placed on the angle | The **body itself** as it physically rises, culminates, sets or anti-culminates | The body's **ecliptic degree** (latitude β ignored, β = 0) |
| Coordinates used | α, δ of the body (includes ecliptic latitude β) | α_z = atan2(sin λ·cos ε, cos λ); δ_z = asin(sin ε·sin λ), with λ = ecliptic longitude and ε = obliquity |
| Agrees with | Actual sky, Gauquelin sectors, Brady-style parans | The **relocated horoscope** (where ASC/MC are ecliptic degrees) |

- **Why they differ:** a planet with ecliptic latitude β ≠ 0 rises at a different moment from its ecliptic
  degree. The difference is small for the Sun (β = 0, identical), small for Mercury/Mars/Jupiter/Saturn/
  Uranus/Neptune (|β| mostly < 2–3°), **noticeable for the Moon (|β| ≤ ~5.3°) and Venus (up to ~8–9° near inferior
  conjunction)**, and **large for Pluto (|β| up to ~17°)**, Chiron (up to ~7°), and many asteroids. The effect grows at
  high geographic latitudes, where the ecliptic meets the horizon obliquely.
- **Practical consequence:** standing *on* an in-mundo Moon ASC line, the relocated chart may show the Moon
  several degrees from the zodiacal Ascendant (Brennan noted a Moon "4–5° off" natally while the ACG line
  marks where it was physically rising; Brennan/Woods). This isn't an error. The two are different
  definitions of "on the angle".
- **MC lines differ less**, but they still differ: with β ≠ 0, the body's RA ≠ the RA of its ecliptic degree.
- **Agent rule:** report which convention the engine used. If the user's relocated chart and map seem to
  disagree, explain the β effect. For interpretation, treat **in mundo lines** as the ACG standard (Lewis,
  BoM; Lewis also mentions oppositions "exact in right ascension" as a powerful *in mundo* association).
  Use the **relocated chart** to judge houses and zodiacal aspects to the relocated angles.

---

## 4. Parans / latitude crossings

### 4.1 ACG paran (Lewis): simultaneity at the birth moment
- Wherever two lines cross, **that latitude** carries the combined energy of the two planets **all around
  the world**. It's weaker than standing at the actual crossing (Lewis booklet; BoM). Example (BoM): Carter's
  Jupiter and Mars lines cross at Tehran, and both affected him in Washington, which lies at nearly the same latitude.
- Woods calls parans "make-or-break" for how a place *feels*, and invisible unless you open
  astro.com's "Show details" list. She treats Saturn–Moon, Mars–Uranus and Mars–Pluto parans as difficult, and says one bad
  paran can offset an otherwise good line (Brennan/Woods).
- **Paran orb:** Woods ≈ **70 miles (~1° of latitude) north and south**. Davis uses **±1° of latitude** too, and
  notes the band holds most steadily for slow planets, whose mutual angles change slowly (Davis AA p.36). Furst says a
  crossing's force has a radius of **≈300 mi / 500 km** around the crossing point itself (MoP glossary). Those are
  different things: Furst is measuring around the *point*, and Woods and Davis along the *latitude band*.
- **Near crossing beats distant latitude.** When a city sits near an actual crossing *and* on the latitude of a distant
  one, Davis gives the nearby crossing priority and treats the distant paran latitude as a secondary overlay. His São
  Paulo example: a nearby Moon × Jupiter crossing (warm public welcome) plus the 23°S latitude of a Mercury-IC ×
  Mars-DSC crossing over NW Australia (daring, a rougher edge) (Davis AA p.38).

### 4.2 Computing crossing latitudes
Let A and B be two bodies with (α_A, δ_A), (α_B, δ_B).

**(a) A on MC (or IC), B rising or setting** — closed form:
```
For A on MC: target RAMC = α_A     (for A on IC use α_A + 180°)
B rising:  H₀_B = α_B − RAMC      (normalize to 0..360; valid if 0 ≤ H₀_B ≤ 180)
B setting: H₀_B = RAMC − α_B      (same validity)
Then φ = atan( −cos H₀_B / tan δ_B )
Check |φ| < 90° − |δ_B|.
```
**(b) A and B both on horizon angles** (ASC–ASC, ASC–DSC, DSC–DSC). Solve numerically for φ:
```
f(φ) = (α_A ∓ H₀_A(φ)) − (α_B ∓ H₀_B(φ))   (mod 360, reduced to −180..180)
(− for rising, + for setting). Bisection over the latitude range where both H₀ exist; there can be 0, 1 or 2 roots.
```
**(c) MC–MC / IC–IC** never cross unless the RAs are equal. MC–IC can't coincide except for bodies 180° apart in RA.

### 4.3 Brady-style parans (24-hour, fixed-star school) — a different technique
- Bernadette Brady's method (used mainly with fixed stars; see `fixed-stars.md`) checks, **at the birth
  latitude only**, whether two bodies hit any of the four angles at the same moment *at any time during the birth
  day*, not only at the birth instant. Orb is about **±1° of RAMC (~4 min of time)**. *(Brady is not in the library;
  stated from general knowledge — flag.)*
- **Don't mix them up.** An ACG crossing = simultaneous **at the birth instant**, and you map it to a latitude anywhere on Earth. A
  Brady natal paran = simultaneous **at some moment of the day**, and it's tied to the birth latitude.

---

## 5. How far does a line reach?

| Author | Stated range | Notes |
|---|---|---|
| Lewis & Guttman (BoM intro) | Effects "as far as **700 miles (1,000 km)**"; strongest close in | BoM's own conversion is loose (700 mi ≈ 1,130 km). The **closest line** should still be the most potent influence "regardless of its distance". On BoM maps about ¼ inch ≈ 7 mm. |
| Lewis booklet (Bradley txt) | "Near" ≈ **about ¼ inch** on the map either side | Lines are about equal in power along their length, except at **zeniths**, which are especially strong. "**West is usually stronger**", and some people experience one side as positive and the other as negative. Halfway between two lines partakes moderately of both. |
| Davis (AA p.36) | Lewis used **300–400 mi** as the limit in some studies and **up to 700 mi** in others | If no line is near a place, the **nearest** lines are still the most activated, whatever the distance. Davis quotes Currey: orbs are largely the astrologer's choice. |
| Woods (podcast) | Lewis's 7–8° orbs ≈ **700 mi**; strongest within 100–200 mi | Use a **measuring tool** (Solar Fire, Astro Gold); astro.com has none. Paran band ≈ 70 mi. |
| Furst (FYBP, MoP) | **300 mi / 500 km** either side, the "closest estimate to a consensus" | Some go to 700 mi or more; Furst treats 300 mi as the safest bet. |
| Monahan | Up to **250 mi / 400 km** either side is a "power place" | Closer is stronger. |
| Hermes Astrology (Map Interp.) | "At least **250 km (150 mi)**" | Strongest on the line. |

**Synthesis for the agent (my own tiering, not any one author's):**
- **≤ 150 km (~100 mi): very strong**, and the line will likely dominate the experience of the place.
- **150–500 km (~100–300 mi): strong**, with the clear consensus zone.
- **500–1,100 km (~300–700 mi): noticeable but fading.** Count it mainly if no closer line competes (Lewis's
  outer limit).
- **> 1,100 km:** negligible unless it's still the nearest line. Then also check parans at that latitude.
- Lines are **not** gates that open and close. Describe the influence as a gradient.

---

## 6. Relocation charts

- **Definition:** the same UT birth moment, recast for new geographic coordinates. **Planet longitudes, signs,
  aspects and dignities stay the same.** The **angles, house cusps and house positions change**. Compute it with the engine's
  `chart` command using the original UT/date and the new latitude and longitude. Don't change the time zone in a way that changes the UT.
- **What it shows:** which natal planets become angular, which houses they occupy at the new place, and which
  planet rules the relocated ASC and MC. It **doesn't** create a new natal promise. A planet that is afflicted natally
  stays afflicted. It just gets *louder* or *quieter* (BoM, Lewis's "strength … determined by angularity").
- The ACG map and the relocated chart are **two views of the same thing**. The map shows where; the chart shows exactly how,
  with orbs (Woods cheatsheet: "relocation charts [are] different from birth charts" and must be read in
  their own right).
- **House system matters.** With quadrant houses (Placidus was BoM's convention, "Tropical Placidus"), the
  cusps shift with longitude. With whole-sign houses, house placements change only when the **rising sign** changes. A
  relocated planet can move house without being near an angle, so read the house change as a secondary effect.
- **Procedure:**
  1. Cast natal; note each planet's condition (sign, dignity, sect, aspects).
  2. Cast the relocated chart for the candidate city.
  3. List planets within ~5° (luminaries) or ~3° (others) of a relocated angle. Count these as "on the line".
  4. Note the relocated ASC ruler and MC ruler and their natal condition. Note any planets that moved into or out of
     the 1st, 10th, 7th or 4th, and the relocated 2nd, 6th and 12th if work, health or isolation is the question.
  5. Combine with the ACG lines and parans for that city.
- **Solar/lunar returns** can also be relocated to where the person *is* on the return date. That belongs with return
  techniques, but tell the user that where they spend the birthday changes the return chart's angles.

---

## 7. Local Space astrology

- Developed by **Michael Erlewine** (who knew Lewis; per Woods, Lewis was adamant about his trademark).
  Furst describes it as superimposing the birth chart on the globe with the birthplace at the centre and
  projecting each planet's **compass direction (azimuth)** as a great circle around the Earth.
- **Lines:** for each planet, compute the **azimuth A** at birth (horizon coordinates). Then draw the great circle
  from the birthplace with initial bearing A. It continues all the way round, so the back-bearing A + 180° is part of the same line.
- **Formulas:**
```
H = RAMC − α                      (hour angle)
Azimuth from north, clockwise (0°=N, 90°=E):
A = atan2( −sin H , tan δ·cos φ − sin φ·cos H )   (normalize 0..360)
Altitude: sin h = sin φ·sin δ + cos φ·cos δ·cos H     (h is ignored for the line, used only for notes)

Point at angular distance d along bearing A from (φ1, λ1):
φ2 = asin( sin φ1·cos d + cos φ1·sin d·cos A )
λ2 = λ1 + atan2( sin A·sin d·cos φ1 , cos d − sin φ1·sin φ2 )
```
- **Uses:** (1) **global**: places in the direction of a planet carry its theme (Mercury direction for writing
  and sales, Furst). (2) **local**: the same directions inside a city or a home, e.g. the Venus direction from your
  front door or the centre of the house. Local space is distinct from ACG. Woods treats it as a separate layer ("that's a separate thing").
- Local space lines depend on the **birthplace** (or the current residence, if the chart is relocated). They are **not** angularity lines.
  Planets don't need to be angular to have a direction.
- **Spanish "azimuth astrocartography" = the same lines under another name** (Miguel García & Mario Balagué, late
  1980s; Kepler software; Maciá AAA pp.7–14). The azimuth line is the great circle from the birthplace toward the point
  where the planet culminates, which is the initial bearing A above. Practitioner claims **[Mod, experimental]**:
  - natal azimuth lines often point to where the native later moves (Maciá: his Sun line through his chosen home,
    his Mercury line through the places that published his writing, his Neptune line through a place of hopes and
    disappointments; a friend's Jupiter line through the city he moved to for work);
  - an azimuth shifts about 1° per 4 minutes of birth time, so lines through places a person keeps moving to can
    help verify the time;
  - García's "radar" or "azimuth transit": trace current-sky azimuths toward the place a call, message or horary
    matter comes from. A research idea only, not a rule.
  Maciá states azimuth maps are **not predictive**; they mark "privileged directions". He also applies angular ACG and
  azimuth maps to ingress ("Gates of the year") and lunation charts in mundane work.

---

## 8. The four angles

| Angle | Lewis (BoM; booklet) | Flavor | Inner/outer (Lewis booklet) |
|---|---|---|---|
| **ASC** (rising) | The planet is expressed **through you**: personality, body, appearance. "You are identified by the planet's nature." | Self-image, health, personal initiative | **Interior** reality: the effect grows out of the self |
| **IC** | The planet **roots and centres** you: home, family, property, private life, old age, the past, inner security | Residence, retirement, family, real estate | **Interior** |
| **DSC** (setting) | You **attract** people and circumstances like the planet through unconscious projection, which challenges you to respond. "Difficult planets can be most dangerous here." | Partners, clients, open enemies, law, the public one-to-one | **Exterior**: comes from outside |
| **MC** (MH) | The planet is expressed **socially**. Your milieu resembles it and you are "socially classified" by it. BoM calls this apparently the prime position. | Career, reputation, status, authority, public role | **Exterior** |

Rule of thumb (Lewis): if a hard planet must be somewhere, **MC is usually its best angle** (Saturn MH "the best of
the four"). **DSC is usually the worst** for Mars, Saturn, Neptune and Pluto, because the energy arrives *through other people*.

**Furst's directional reading** (MoP pp.24–30, Rule I, worked on Marie Curie's map): MC lines point **up** (vocation,
being seen), IC lines **down** (material base, home, the body), ASC lines **east** (individual will and
self-expression), DSC lines **west** (relationships of every kind). Furst gives DSC lines special weight as
"relationship zones": Curie's Uranus pointing west fits a marriage to a fellow scientist and a life spent
changing other people's rules.

### 8.1 Which side of the line?
Because each angle line is also a house cusp in the relocated chart, the two sides differ (Davis AA p.43).
East of a line = the planet has just risen or culminated there, so it sits in the house *before* the angle.

| Line | East side (house before the angle) | West side (house after the angle) |
|---|---|---|
| MC | 9th side: moving toward a public role with input from many sources; legal matters (caution), metaphysics | 10th side: public life in full view, dealings with parents, personal authority |
| IC | 3rd side: neighbours, relatives, local busy-ness, faster tempo | 4th side: home, family, origins; rewriting one's personal story |
| ASC | 12th side: hidden motives come up; work with the unconscious | 1st side: strong self-projection; watch that relationships don't suffer |
| DSC | 6th side: encounters through daily work, service, health routines | 7th side: partnerships and teams; a good place to receive counsel |

Lewis's booklet adds a side preference for most lines ("West is usually stronger", Lewis bkl p.3). Per line, as
printed: **W** = west better, **E** = east better, — = none given.

| | ASC | MC | DSC | IC |
|---|---|---|---|---|
| Sun | W | W | W | W |
| Moon | E | E | W | E (unsettling events esp. west) |
| Mercury | W | W | E (work) | E |
| Venus | W (weak) | E | W | W |
| Mars | W | W | E (problems more self-made) | E (less tense) |
| Jupiter | E | W | — | W |
| Saturn | E (less rigorous) | — | W | — |
| Uranus | E (most exciting) | W (most personal power) | W | E (more secure) |
| Neptune | E | W ("by far") | E | E (inner illumination) |
| Pluto | W (less intense) | W (less dangerous) | E (slightly) | — |

A place halfway between two lines takes on both, moderately (Lewis bkl). Treat side preferences as fine tuning after
distance, angle and natal condition, and confirm with the relocated chart's house placement.

---

## 9. Planet-on-line delineations

Condensed from Lewis's interpretation booklet (Bradley txt; "Lewis bkl"), Lewis & Guttman BoM, Woods
cheatsheet (W), Furst (F), Monahan (Mon). **[Mod]** throughout. Always adjust for the planet's natal condition (§12).

### General planet zones (BoM intro summary)

| Planet | Lines bring | Danger |
|---|---|---|
| Sun | Being master of your own fate, admiration, leadership, theatre, publicity; health and rehabilitation improve | Arrogance, egotism, coming on too strong |
| Moon | Immersion in feeling, involvement with others, nurturing, sympathy, home, public | Impermanence, dependence, emotionalism |
| Mercury | Contact with the outer world: words, writing, education, skills, travel, mobility | Superficiality, lack of commitment, petty crime |
| Venus | Love and marriage partners, beauty, money, ease, art, self-esteem | Laziness, consumerism, superficiality, make-believe |
| Mars | Mastery, courage, sex, zest, athletics, engineering, building, competition | Attacks, accidents, rashness, injury, contention |
| Jupiter | Prosperity, social acceptance, contact with the powerful, publishing, lucky breaks | Complacency, pomposity, boredom |
| Saturn | Independence and perseverance won through difficulty, maturity, hard work, real power | Health, money, solitude, power struggles (people still find it hard to leave) |
| Uranus | Surprise, shattered rigidity, discovering who you are apart from your role, causes, rebellion | Instability, disruption |
| Neptune | Ideals, spirituality, art, film, music, compassion | Deception, delusion, scandal, addiction, being scapegoated |
| Pluto | Total transformation, power, notoriety, depth | Alienation, power struggles, danger |

### Sun

| Line | Keywords |
|---|---|
| **SU ASC** | Radiance, pride, leadership, courage, health improves; you identify with your creations and with your father; excellent for actors and performers; risk of narcissism, theatricality, self-aggrandisement. "Somewhat west of the line best" (Lewis bkl). W: vitality, creativity, willpower. |
| **SU MC** | Career rise, fame "more than anyplace else", promotion, keeping the right company; individuality may be surrendered to career image; ideal for launching a product (W). West of the line may be best (Lewis bkl). |
| **SU DSC** | Relationships define you; generous to partners, but may choose them for vanity; marriage sought; good for sales and networking (Lewis bkl; W). |
| **SU IC** | A good place to retire, found a family, buy property that appreciates; rehabilitation of health or psyche; becoming the "host"; fatherhood (Lewis bkl). W: joyous private life. |

### Moon

| Line | Keywords |
|---|---|
| **MO ASC** | Sensitivity, adaptability, emotional exposure, giving in to cravings (may gain weight); identifying with the mother; shy and needy, or deeply intuitive. W: tranquil, nourishing, "never want to leave". |
| **MO MC** | Public sensitivity, political awareness, helping professions, public service, domestic trades; the boss watches you; status matters emotionally; W: one of the best career lines for work *for the public*, with a risk of people-pleasing. |
| **MO DSC** | Much talked about; others involve themselves in your affairs (legal, marital); you crave relationship, may marry on another's initiative and attract dependants; W: emotional bonding, or desperation and neediness. |
| **MO IC** | Home and family absorb you; a strong need for security and privacy, yet frequent moves; "me and mine"; W: "the ultimate home line"; Lewis: unsettling events especially **west** of the line. |

### Mercury

| Line | Keywords |
|---|---|
| **ME ASC** | Identified with your mind and skills; you seem younger; mobility and coordination improve (Lewis: good for therapy of handicaps); talkative, versatile, travel. |
| **ME MC** | **The** place to find work in business, teaching, writing, media, travel, crafts, local politics; your name gets around (Lewis bkl; W "ultimate communication career line"). |
| **ME DSC** | Counselling, sales, journalism, advertising, debate, business partnerships; good with young people; sexual partnerships may lose intensity (Lewis bkl). |
| **ME IC** | Study of the past: genealogy, roots, psychoanalysis, the "archaeology of self"; W: working from home, writing, studying astrology. |

### Venus

| Line | Keywords |
|---|---|
| **VE ASC** | Becoming beautiful, fashion, self-love, ease; learning to like yourself; risk of vanity, possessiveness, an idle life (Lewis bkl); W: "glowing", indulgence. |
| **VE MC** | Social and artistic success, money as identity, style; careers in design, beauty, fashion, arts (W); ambition may soften. |
| **VE DSC** | "Probably the best place to get married" (Lewis bkl); graciousness, harmony, attracting beautiful (possibly lazy) partners; W: "THE love line". |
| **VE IC** | A beautiful home, country living, gardening, domestic arts; children born here; land and investment prosper (Lewis bkl); W: design a life you love. |

### Mars

| Line | Keywords |
|---|---|
| **MA ASC** | Physical strength, competitiveness, athletics, sexual come-on, rashness → accidents; confrontations (Lewis bkl). W: courage and leadership; beware impulsivity. |
| **MA MC** | Success through initiative in military, engineering, building, physical or male-dominated work; rebelling against authority; overwork, accident-proneness (Lewis bkl). |
| **MA DSC** | **"One of the least desirable locations"**: you attract violence, antagonism, combative relationships, failed legal matters; others find you sexually compelling (Lewis bkl). W: breakups, aggression from others. |
| **MA IC** | Home and family become arenas of tension; good for pioneering or building a home with your own hands, but you rarely feel safe; family reform tends to be radical (Lewis bkl). |

### Jupiter

| Line | Keywords |
|---|---|
| **JU ASC** | Confidence, faith, optimism, healing or religious presence; becoming "a person of consequence"; risk of pomposity, weight gain, laxity (Lewis bkl). |
| **JU MC** | **"One of the best places to be"**: meeting the rich and powerful, rising socially, preferred at work; best for religion, law, medicine, public office (Lewis bkl). |
| **JU DSC** | Help from people in high places; fortunate partners, possibly wealthy ones; good for lawyers, sales, the public; legal battles go best here; some risk of leaning on your partner (Lewis bkl). |
| **JU IC** | **Good place to retire** or to find the perfect home; family prospers, real estate appreciates, a sense of inner worth (Lewis bkl). |

### Saturn

| Line | Keywords |
|---|---|
| **SA ASC** | Taking control of your life and habits; seeming older and more authoritative; the cost is fatigue, health worries, self-consciousness and loneliness; dignity grows with time (Lewis bkl). |
| **SA MC** | **The best of Saturn's four lines**: ambition and political or personal power earned by relentless work; an "I'll show them" drive; success comes late but is all yours (Lewis bkl). |
| **SA DSC** | Relationships carry burdens and are entered for duty or power rather than affection; legal and partnership misfortune; projected self-dislike comes back as ill will; improves with time (Lewis bkl). |
| **SA IC** | **"One of the least desirable places"**: tied to family duty, the sick, outworn tradition; real estate and old-age pressures; a poor place to retire; isolation; good for coming to terms with the past (Lewis bkl). |

### Uranus

| Line | Keywords |
|---|---|
| **UR ASC** | Seen as different; the self-regulating rule-breaker; frequent reinvention of name, body or ideals; undependable; catalyses others' individuality (Lewis bkl). |
| **UR MC** | Career and status swing from obscurity to fame and back; the rebel or rescuer, the "symbol of a cause"; everyone has an opinion of you (Lewis bkl). |
| **UR DSC** | Detached, on-off relationships; you demand freedom; partners keep changing; extraordinary events through others (Lewis bkl). |
| **UR IC** | Hard to put down roots; homes disrupted; you become a "universal citizen"; ideals replace attachments (Lewis bkl). |

### Neptune

| Line | Keywords |
|---|---|
| **NE ASC** | "Invisible": others project their fantasies onto you; glamour; a confused self-image; poor health; withdrawal; media image (Lewis bkl). |
| **NE MC** | Rarely, fulfilment as a monk, artist, musician, film worker or in service; more often self-deception, unreal goals, scandal or martyrdom; you come to stand for an ideal (Lewis bkl). |
| **NE DSC** | Relationships, marriage and legal matters are problematic; being taken advantage of; idealised partners; "alcoholism, drug addiction or illness may strike you or your mate"; attracting parasites (Lewis bkl). |
| **NE IC** | "Neptune may be at its best" here: non-attachment, spiritual visions, community or monastic living; but home and real-estate matters go poorly and dependence grows (Lewis bkl). |

### Pluto

| Line | Keywords |
|---|---|
| **PL ASC** | Secrecy, intensity, sexual or competitive relating; constant self-transformation; others see you as a leader or a menace; solitude (Lewis bkl). |
| **PL MC** | Hunger for power, fame or notoriety; total change of status; risk of tyranny; "you could become famous, murdered, notorious, a fugitive or great leader", with "mortally high stakes"; your image comes to stand for an ideal or its opposite (Lewis bkl). |
| **PL DSC** | "Great danger": "a hostile world that seems intent on extinguishing you"; destructive relationships that are also turning points; "too much danger for prolonged residence" (Lewis bkl). |
| **PL IC** | The battle for identity is fought with family and roots; upheavals in home and property; "elderly persons are in danger here, and death may make itself present in your life"; you "may inherit diseases or be subject to family karma in some sudden and perilous manner"; rebirth possible (Lewis bkl). |

> The Lewis booklet is dramatic ("danger", "death may make itself present"). Report such phrases as Lewis's reading of
> the line, at his confidence, alongside its constructive uses (§14; reading policy in `../../SKILL.md`).

---

## 10. Chiron and Node lines

Lewis's original 40 lines exclude these. The sources below are later, modern additions **[Mod]**.

| Line | Furst (FYBP/MoP) | Others |
|---|---|---|
| **Chiron MC** | Recognition as a healer or alternative health practitioner; wounds around vocation and spiritual direction; the place where "we know what we ought to be doing … but are not doing it" | Hermes: healing, wisdom, confronting deepest wounds |
| **Chiron ASC** | Gaining the courage to present yourself (as a healer, or at all); worthiness and deserving; retreat from your own shadow | Woods/Brennan: Chiron "works" and can be loud and unpleasant (rejection, disappointment) as well as healing |
| **Chiron IC** | Struggles to support yourself on the "Earth plane"; poverty consciousness, scarcity mind, inherited limits | — |
| **Chiron DSC** | Healing teams; wounds of love, sex, intimacy and partnership; retreat from collaboration | Astrocartography-Key: lists Chiron as malefic ("painful") — see §14 on that source |
| **Node lines** (Furst's "Moon's Node" lines usually = North Node; the South Node line is the antipodal MC/IC pair and swapped ASC/DSC) | MC: professional teams, collectives, spiritual communities, "soul family"; karmic ties with the father. ASC: leadership within groups; introducing new communal values. IC: community building, extended family, large-scale production teams. DSC: partnerships of every kind; meeting "like-souled" people | Hermes: NN line = growth, destiny, meeting significant people. Furst links Node lines to the **18.6-yr nodal cycle** |

The nodes have ~zero ecliptic latitude by definition, so their mundo and zodiaco lines coincide.

---

## 11. Crossings and combinations

- At an actual crossing, both planets operate. Read **each planet through its own angle**. "VE ASC / MA IC" =
  Venus expressed through the self and Mars stirring home and roots (Lewis bkl example).
- The Lewis booklet gives 45 planet-pair meanings, applying most strongly at the intersection and more weakly along its
  latitude.
- Two **benefic or compatible lines crossing** (e.g., VE/JU) intensify the good (Monahan). A stressful partner line
  "affects the other" (Lewis bkl).
- **Line with two labels** = the planets were in conjunction at birth and always operate together (Lewis bkl).
- Combination keywords follow planet-pair (midpoint/aspect) logic. For the planet pairs, see the aspects and midpoints references, and
  phrase them in terms of place.

**Lewis's crossing keys, condensed** (Lewis bkl, "Interpretations for Planetary Crossings"; apply within about ¼ inch
of the intersection on his maps, weaker along the latitude). The table condenses; Lewis's own health, violence and
death wording for the harsh pairs follows it. Report it as his reading (reading policy, `../../SKILL.md`).

| Tone | Pairs and keys |
|---|---|
| **Among the most favourable** | **MO×JU** "one of the best places": loved and honoured by authority, family prospers (only risk: slackened ambition). **SU×JU** lucky, status, commerce, law, publishing. **JU×UR** "extraordinary good luck zone", rescue from difficulty, daring ideas work. **ME×VE** happy schooling, graceful speech, writing, PR, business or craft you enjoy; restorative for the depressed. **ME×JU** publishing, teaching, travel trades and business prosper. **SU×VE** attractive, prizes, praise, social life. **SU×ME** work and talents praised. **SU×UR** exciting, unexpected success, "find yourself" (but little constancy). **JU×NE** ideals meet social reality: reformer, religious or communal life (easily deceived about money). **JU×PL** publishing, money business, sudden rises. |
| **Mixed or for specific aims** | **JU×SA** moderation, hard work, slow steady gains. **MO×ME** quick wits, trade, gossip. **MO×VE** social glamour, ease, indulgence. **VE×MA** sexuality and pleasure, impatience. **VE×JU** good fortune bordering on idle excess. **VE×UR** colourful, unconventional social and love life, inconstant. **VE×PL** intense, consuming passions. **MA×JU** sport, outdoor or military vigour, spending. **MA×UR** freedom, daring, engineering and invention; accident-prone haste. **ME×UR** self-employment, original work, constant change. **ME×PL** research, obsessive detail. **MO×UR** unconventional home, upheavals. **SU×MO** crossroads of sexual and social identity, parenthood. **SA×UR** social struggle, reform. **UR×NE**, **UR×PL**, **NE×PL** spiritual awakening or radical conversion after loss; hard to sustain. **SU×NE** inspiration for artists, or self-deception. **SU×PL** lonely creative intensity, total self-conversion. |
| **Hard (short stays or deliberate inner work)** | **MO×MA** "less desirable", especially for women: quarrels, stress, home conflict. **MO×SA** dreary restriction, low mood, family burdens (good only for isolated study). **MO×NE** "best left alone" by most: oversensitivity, addiction risk, exploitation; monastic or visionary use only. **MO×PL** rejection, isolation, enforced growth. **ME×SA** hard work, little reward; good for detailed craft, accounts, research. **ME×MA** strenuous manual work and journalism; rash driving and injury risk. **ME×NE** confusion, being scapegoated; some film or photographic success. **SU×SA** recognition at a heavy price. **SU×MA** burnout, conflict. **VE×SA** disappointment in love and friends. **VE×NE** glamour with betrayal. **MA×SA** "one of the least desirable places": hardship, victimisation. **MA×NE** Lewis's "most undesirable place": hidden hostility, fear. **MA×PL** extreme competition, explosive passions. **SA×NE**, **SA×PL** solitude, the past catches up; only for strict spiritual discipline or long research. |

**Lewis's harsher wording, by pair** (Lewis bkl, crossings section): **SU×MA** "you attract attacks from others, and
fighting and war enter your life"; you "can be ruthless, harsh, or even cruel". **SU×PL** "a cruel fatefulness… that
takes away whatever you have created", "the old self must die first". **MO×MA** women "may be attacked, actually, or in
reputation, and… tend to suffer ill health"; stomach and digestive trouble, lowered resistance to infection; "dangers
of fire, attack and injury prevail in this active, perilous place". **MO×NE** a thirst for sensation "that could lead
even to addiction". **ME×MA** infections or injuries from rashness, "especially in driving". **ME×NE** "danger of health
crises, neuroses or worse", drugs, victimisation. **VE×PL** "pregnancy is dangerous in this area". **MA×SA** "one of the
least desirable places": open to "victimization, violence, cruelty and sadism"; crowds, overexertion and heights are
physical threats, "injury is likely". **MA×UR** "considerable danger of injury", accidents with guns, machinery or
driving. **MA×NE** illness including venereal disease, unprovoked attacks from strangers, drug addiction; "sex murders,
executions and other sordid realities seem to constantly intrude"; either planet on the DSC → "you may be the object of
attack". **MA×PL** "violence is thought to be the answer to everything"; crimes "to prove yourself"; explosive,
dangerous passion. **JU×PL** circumstances "upset violently", usually to your advancement. **SA×UR** erratic health,
drastic action "that leaves you open to accidental injury". **SA×NE** fatigue, poor health, allergies, disgrace,
addiction, imprisonment. **SA×PL** concern "with death, duty and responsibility"; either planet on the DSC → "grave
danger". Single lines: under any Pluto line, "risks of death" and near-death experiences that change one's outlook;
Mars lines are "accident prone".

**Aspect lines** (squares, trines, sextiles to a planet's MC position, sold by some services): Lewis held them weaker
than angular lines, and some practitioners say they are only valid when computed by ecliptic rather than equatorial
ascension (Davis AA p.47 n.6). Optional and low weight.

**Worked examples.** BoM Appendix B (PDF pp.301–310) indexes all 136 case maps by planet line and by angle, grouped
by type (activists, spiritual pioneers, entertainers, artists, writers, scientists, explorers and athletes,
politicians, nations). Use it to find a case for any line. Example: Dorothy Day had Neptune and Pluto exactly on the
ASC at New York, where she did her life's work, and a Uranus–Saturn conjunction on the IC through the Vatican (her
adult conversion and her lifelong tension with Church authority) (BoM p.18).

---

## 12. Answering "where" questions

### 12.1 Step-by-step
1. **Clarify the goal.** Love/marriage, career/visibility, home/retirement/family, creativity, study, healing,
   spiritual retreat, or a short trip. Each goal points to different planets and angles (table 12.2).
2. **Read the natal condition of the candidate planets** (sign dignity, sect, aspects, house rulership). Lewis:
   "How you will react to any planet is largely determined by other factors in your birth chart." Woods:
   not everyone has a good Sun or Venus line; you have to understand planetary condition. *A Venus afflicted by Saturn
   squares on a VE DSC line can bring the love story **and** the Saturn problem.*
3. **Find the lines** for those planets near habitable or desired places. Measure the distance and tier it (§5).
4. **Check what else is nearby**: competing lines within ~500 km, especially MA/SA/NE/PL on DSC or IC for
   residence questions.
5. **Check parans at that latitude** (§4). One harsh paran can colour a good line (Woods).
6. **Cast the relocated chart** (§6). Confirm the angular planets and orbs, the house shifts, and the relocated ASC/MC rulers.
7. **Timing** (§13). Are transits or progressions activating that line now? Lewis: give it about **one year of
   residence** for the adjustment, though effects can show within days or weeks (Lewis bkl).
8. **Practical filter and free will.** Climate, language, cost, family, visas. Astrology offers multiple-choice
   answers, and self-reflection is essential (Monahan).
9. **Deliver** ranked options with reasons, the cautions, and what to *do* there to use the energy (Monahan's
   activity suggestions: Venus trip = art, beauty, romance).

### 12.2 Quick goal → line table (synthesised from Lewis bkl, BoM, W, F)

| Goal | Seek | Use with care | Usually avoid for this goal |
|---|---|---|---|
| Love / marriage | VE DSC, JU DSC, SU DSC, VE ASC | MO DSC (dependence), UR DSC (unstable), ME DSC (cerebral) | MA DSC, SA DSC (duty-only), NE DSC (illusion), PL DSC |
| Career / fame | SU MC, JU MC, ME MC (communications), VE MC (arts), MO MC (public) | SA MC (slow and hard but lasting), MA MC (competitive fields), UR MC (volatile), PL MC (power, risk) | NE MC (unless spiritual, film or art, with a strong natal Neptune) |
| Home / retirement / family | JU IC, VE IC, SU IC, MO IC | ME IC (study, roots), NE IC (spiritual community) | SA IC, MA IC, PL IC, UR IC |
| Health / vitality | SU ASC/any Sun line (Lewis: "health is good in these zones"), JU ASC (watch weight) | MA ASC (accidents) | SA ASC, NE ASC (vitality) — no medical claims |
| Study / writing | ME lines, JU lines (higher learning), ME IC (research) | UR (innovation) | — |
| Spiritual retreat | NE IC, JU ASC/IC, MO IC | PL IC (deep transformation) | — |
| Short holiday | Pleasant lines are fine; harsh lines can also be useful briefly (Lewis bkl: Saturn zones can be good for concentrated work) | — | Long stays on PL DSC, MA DSC |

### 12.3 Weighing
- **Closest line wins** (Lewis), unless it's > 1,100 km away and a paran latitude is stronger.
- **Angle beats planet:** the same planet differs a lot by angle (Saturn MC ≠ Saturn IC).
- **The natal condition modifies everything.** A dignified malefic on a line can be constructive, and an afflicted benefic can disappoint.
  - **Natal aspects travel with the line.** Davis's natal Mars squared his Sun: on his Sun-MC line he advanced in
    business and sport, but only with long hours and exhausting effort, and his Mars lines bring solar issues
    (Davis AA p.46).
  - **Sect heuristic [Trad, practitioner lore]:** in a day chart Jupiter lines tend to be the most reliably helpful and
    Mars lines the hardest; in a night chart, Venus and Saturn respectively. Brennan raised it after Woods (a day
    chart) described her Mars-ASC place as combative and unhappy, while her Saturn-ASC residence matured her
    (Brennan/Woods). Use it as a tie-breaker, not a rule.
  - **"Shadowed" planets [Mod]:** Lewis & Irving (*The Psychology of Astro\*Carto\*Graphy*, ch.3) argue that a planet
    the ego resists (an unaspected or least-aspected planet is one of their eight indicators) tends to show up as
    difficult events on its lines, and that places can symbolise the "accepted, suppressed or protected" parts of the
    self. Couteau links unaspected-planet lines to "transcendental" experiences. Cited second-hand (Davis AA p.45;
    Brennan/Woods); the book itself is not in the library.
- **The birthplace's own lines** are lifelong traits, not something to escape (Lewis bkl).
- **Repeating patterns:** people tend to gravitate to places carrying the *same* lines elsewhere in the world, even
  challenging ones (Furst FYBP p.75).
- **Neutral places are useful too.** A location with no lines can suit rest, domestic or child-rearing phases; go to
  the active line zones in achievement mode (FYBP p.76; compare Lewis's "places of no influence", §1).
- **Couples:** "what's mine is yours". A partner's helpful line tends to benefit both while you live there, and a
  limiting line limits both (FYBP p.76). Check both maps for a shared move.
- **Mundo/zodiaco**: for the Moon and Pluto, confirm with the relocated chart before making strong claims.

---

## 13. Cyclo*Carto*Graphy and timing

- **Lewis's CCG** (1982, patented) overlays **temporary lines** on the natal map, showing where, for a given period,
  **progressed** inner bodies and **transiting** slower planets fall on the natal map's angles. BoM examples:
  Rajneesh's **progressed** SU and MA plus **transiting** JU conjoined over Oregon. Earhart's map shows **transiting**
  PL DSC crossing Howland Island and **progressed** ME and MA with **transiting** SA. BoM: "Lines are modified by time."
- Woods (podcast) describes CCG as "transits of the inner planets and secondary progressions of the outer
  planets". **This seems inverted compared with BoM's examples** (progressed inner, transiting outer). Follow BoM and flag it.
  Davis confirms the BoM reading: astrologers watch **transits of Mars through Pluto** and **progressions of the Sun,
  Moon, Mercury and Venus**; a yearly CCG review is enough even for professionals (Davis AA p.39). He also uses
  tertiary progressions in CCG (p.47 n.10).
- **How fast progressed lines move** (Davis AA p.39): progressed Sun ≈ 1° a year ≈ **55 mi (≈90 km) east** per year at
  temperate latitudes; progressed Moon about the same distance **per month**; progressed Mars ≈ 40 mi a year;
  a retrograde progressed planet's lines move **west**. Use this to estimate when a progressed line reaches a city,
  then confirm with the engine.
- **Simple agent version** (no CCG engine needed):
  1. **Transits to the place:** a transiting planet conjunct a **relocated angle** of the natal chart at that
     city. Equivalent to the transiting planet's longitude = the relocated ASC/MC/DSC/IC.
  2. **Transits to the natal planet whose line you're on.** Example from Woods: she went to her Jupiter line
     while transiting Jupiter crossed that line, i.e. transiting Jupiter was at the relocated angle.
  3. **Progressions:** progressed angles and inner planets reaching a relocated angle.
- Woods: "right place + right time" is when things get magical. Software with animation (Solar Fire, Solar Maps)
  shows lines moving.
- **Trip check (always run it).** A pleasant natal line can be overridden for the dates of a visit by a transit to the
  relocated angle. Woods's cases: a family holiday on a nice Mercury-DSC line while transiting Mars crossed that
  relocated DSC brought arguments all week; a "great" Venus line in the Canary Islands visited during a transiting
  Saturn-ASC crossing felt cold, isolating and lonely (Brennan/Woods). Before endorsing travel dates, list transits
  of Mars–Pluto to the relocated angles for those dates.
- **Durations.** A transiting Jupiter "line" takes about **4–6 months** to cross a given area. Being on one's natal
  Jupiter line while transiting Jupiter crosses it (better still, at a Jupiter return) is a window of opportunity
  (Brennan/Woods).
- **Saturn cautions** (practitioner lore, Brennan/Woods): avoid sitting on a Saturn line just when transiting Saturn
  crosses it (for example during the Saturn return); people often find it hard to leave Saturn lines; a Saturn-MC line
  can still suit a business built slowly for the long term.
- Also see the predictive-techniques files for transit orbs. Use tight orbs (≤1–2°) for transits to relocated angles.

---

## 14. Pitfalls, ethics, source reliability

**Pitfalls**
- Using a rounded birth time and drawing hard conclusions (±15 min = ±4° of longitude). Always state the uncertainty.
- Confusing a **paran latitude** with a line. Confusing an **ACG paran** with a **Brady 24-hour paran**.
- Ignoring the **mundo/zodiaco** difference for the Moon and Pluto.
- Treating lines as "good" or "bad" in themselves. Lewis: there is no good or evil planet, only the right use.
- Recommending a move from the map alone. Relocation is a life decision. Present astrology as one input and
  respect practical, family and financial realities. Don't give legal, immigration or financial directives.
- Fatalistic phrasing from the Lewis booklet ("death", "murdered", "danger for the elderly"). **Never** predict death,
  violence or illness. Convert to: "a place that tends to bring intense, transformative or stressful experiences, so it's better
  for short stays or deliberate inner work."

**Source reliability notes**
- `48191491-Donald-a-Bradley-AstroCartoGraphy.txt` is filed under Donald Bradley's name, but its content
  is the Astro\*Carto\*Graphy interpretation booklet in Lewis's system (abbreviations, MH, "West is best"). Here it's cited as
  "Lewis bkl". The attribution of the booklet is **uncertain**.
- `952041522-Astrocartography-Key` (Oracle Report, 2018, "for entertainment") labels the **Moon malefic** and **Mars,
  Uranus, Neptune benefic**. That contradicts Lewis and most authors. **Don't use it as a rule.**
- `179744190-Trip-Li-Cities.txt` is **not** about astrocartography. It's a text on **triplicities**, terms and minor
  dignities (mis-titled), so it was excluded.
- `947069231-Astro-Cartography` is a generic commercial report template with nothing technical, so it's used only for framing.
- Popular sources (Hermes, Monahan, the Woods cheatsheet) have no math. Use them for delineation tone, not technique.

---

## Sources

| Shorthand | Work | Local file (in `.cache/text/`) |
|---|---|---|
| BoM | Jim Lewis & Ariel Guttman, *The Astro\*Carto\*Graphy Book of Maps* (1989) | `905381735-The-AstroCartoGraphy-Book-of-Maps-…-Jim-Lewis-Arielle-Guttman-Z-Library.txt` |
| Lilly CA | William Lilly, *Christian Astrology* (1647), Book II ch.22 (where to live) — via `horary.md` §14.2 | `108678613-Christian-Astrology-Vol-1-William-Lilly.txt` |
| Lewis bkl | Astro\*Carto\*Graphy interpretation booklet (filed as "Donald A. Bradley, AstroCartoGraphy") | `48191491-Donald-a-Bradley-AstroCartoGraphy.txt` |
| Brennan/Woods | *The Astrology Podcast*: "Astrocartography – The Astrology of Travel and Where to Live" (Chris Brennan & Helena Woods), transcript | `Astrocartography - The Astrology of Travel and Where to Live.txt` |
| W | Helena Woods, *2025 Ultimate Astrocartography Cheat Sheet* | `2025_ultimate_astrocartography_cheatsheet.txt` |
| FYBP | Dan Furst, *Finding Your Best Places* (page numbers cited are those of the `749133189` text; the OceanofPDF text paginates differently, e.g. "Survivor" at pp.163–167) | `_OceanofPDF.com_Finding_Your_Best_Places_-_Dan_Furst.txt`, `749133189-Finding-Your-Best-Places-…-Dan-Furst-Z-Library.txt` |
| MoP | Dan Furst, *Maps of Power* | `_OceanofPDF.com_Maps_of_Power_-_Dan_Furst.txt` |
| Mon | Clarisse Monahan, *Astrocartography* | `_OceanofPDF.com_Astrocartography_-_Clarisse_Monahan.txt` |
| Hermes | Hermes Astrology, *Astrocartography Map Interpretation* | `_OceanofPDF.com_Astrocartography_Map_Interpretation_-_Hermes_Astrology.txt` |
| ACG-report | *Astrocartography Report* (generic) | `947069231-Astro-Cartography.txt` |
| ACG-Key | *Astrocartography Key* (The Oracle Report, 2018) — low reliability | `952041522-Astrocartography-Key.txt` |
| Maciá AAA | Tito Maciá, "Angular astrocartography and azimuth astrocartography" (class handout, Kepler program by Miguel García; English machine translation; cited by its printed page markers) | `972369618-astrocartography.txt` |
| Davis AA | Martin Davis, *Astrolocality Astrology* (Wessex, 1999), front matter and ch.1 only; cited by PDF page | `23430741-250510023708-da295ae1.txt` |
| (Lewis & Irving PACG) | Jim Lewis & Kenneth Irving, *The Psychology of Astro\*Carto\*Graphy* (1997) — **not in the library**; cited only via Davis AA and Brennan/Woods | — |
| — | "Trip-Li-Cities" — actually triplicities; not used | `179744190-Trip-Li-Cities.txt` |

Math in §2–4 and §7 is standard spherical astronomy (not taken from any single library book). Check it against
the engine.
