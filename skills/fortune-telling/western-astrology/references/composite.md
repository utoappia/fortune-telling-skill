# Composite and Davison Charts — the Chart of the Relationship

> **Use this file when** you need a single chart *for the relationship itself*: the midpoint composite or the Davison "relationship chart". It covers how to calculate them (with exact algorithms and the conventions programs disagree on), how to read them (house frame, sign keys, aspect cookbook, composite Chiron), and how to time them with transits and progressions.
> For the person-to-person comparison (inter-aspects, overlays), see `synastry.md`. Composite charts complement synastry; they do not replace it.
> Zodiac: **tropical**. Vedic compatibility is out of scope. Sources are tagged; see `## Sources`.

## Contents
1. What these charts are, how much to trust them, composite vs synastry weight
2. Midpoint composite: calculating the planets
3. The near-point (opposite-midpoint) problem
4. Composite angles and houses: conventions and formulas
5. Multiple-person composites
6. Davison relationship chart: calculation
7. Composite vs Davison vs other joint charts
8. Reading procedure (step by step)
9. Signs in the composite: the disagreement (+ Forrest Sun/Moon sign keys)
10. Composite houses (+ quadrant frame, packed houses, the 12th)
11. Composite planets by house (condensed keys)
12. Composite aspects (condensed keys: all of Hand's families except outer–outer)
13. Composite Nodes, Vertex, Chiron, Lilith
14. Composite ↔ natal charts (the "eternal triangle") and vs a third party
15. Timing: transits, progressions, directions, returns
16. Pitfalls
17. Sources

---

## 1. What these charts are, and how much to trust them

| Author | View |
|---|---|
| **Hand (PiC)** | First sceptical, then convinced. Shows "a clearer picture of the actual relationship" than synastry, which shows only the range of potentials. Transits and progressions to it trace the ups and downs. Hand gives a vector-addition rationale (planets as unit "pulls"). |
| **Forrest & Forrest (Skymates 2)** | Every couple is "a threesome: you, me, and what we are together". The composite is that third entity: arbiter, tie-breaker, wild card. Read it like a birth chart but for the couple's "meta-personality". |
| **CompCh (blog)** | A midpoint composite shows "who we are when we are together" (inner, energetic). A Davison shows the relationship as it lives in physical circumstances. Uses both. |
| **Burk (ARH)** | Sceptical. Use only for **well-established** relationships ("five years, not five months"). Sign and house of composite planets are uncertain (only the axis is sure), so only **composite aspects** and **transits to composite points** are on firm ground. Finds **no foundation for the Davison chart**. |
| **Hayden (HBS)** | Composites are "slippery… should be used very sparingly". He finds composite planets behave "abnormally" in his statistics, uses plain averages of all points (including Asc, MC, Vertex and Fortune), and reads neither houses nor signs. Calls the Davison the "relative chart": how the public sees the pair. |
| **Greene (CiL)** | Composites are "a rather strange idea" because they rest on midpoints, not observed sky positions, "but they appear to be helpful… the only criteria… is whether it works". |
| **Greene (OP p.160)** | Sceptical in principle ("they ought not to work"), yet finds them "uncannily truthful" about a relationship's main areas of focus and conflict, and sensitive to transits. A composite can itself be compared with a **third party's** chart (see §14). |

**Agent guidance:**
- Present the composite as a **symbolic portrait of the shared dynamic**, not a prediction.
- **Composite vs synastry weight (CompCh chunks 1–2):** a hard pairing *inside* the composite (e.g. composite Moon ☌ composite Pluto) describes the relationship's own climate and is "resolvable with work and the cooperation of both". The same pair as an *inter-chart* contact (one person's Moon on the other's Pluto) is harder, because each person's planet fights the other's. CompCh adds that "conjunctions are not the happy, stable things many assume". So read a hard composite aspect as a shared project, and a hard synastry contact as a person-to-person friction.
- Use it most for **established** relationships (Burk). For a new or hypothetical pairing, lead with synastry.
- Forrest: "only take the South Node seriously if the relationship itself is serious".
- **Ethics:** no forecasts of break-up or death. Outer-planet transits to composite angles signal *restructuring*, which couples often survive (CompCh).

---

## 2. Midpoint composite: calculating the planets

**Inputs:** the natal ecliptic longitudes of both people (tropical). Compute both charts with the engine's chart command, and use its composite routine if it has one. The algorithm below is what that routine should match.

```
# nearer (short-arc) midpoint of two longitudes λ1, λ2 in degrees
Δ   = ((λ2 − λ1 + 540) mod 360) − 180        # signed shortest difference in (−180, 180]
mid = (λ1 + Δ/2) mod 360
far = (mid + 180) mod 360                    # the "farther" midpoint
arc = |Δ|                                    # shorter arc between the natal points
```
- Same planet with same planet only: Sun with Sun, Moon with Moon, and so on (Hand; Forrest). Never Venus with Mars.
- Points to include: Sun through Pluto, the lunar Nodes (mean or true, the same type for both people), the MC, the Ascendant (as a *sensitive point*, see §4), the Vertex, and optionally Chiron and Lilith (the same type for both). Hand computes composite MC, Ascendant and Vertex this way.
- **Hand's hand method:** convert to 360° notation, add, divide by 2. If the result is the farther midpoint, flip it to the opposite sign. Hand's own example MC came out on the far side and had to be reversed.
- **Worked check (Forrest):** Moons at 15°59′ Capricorn (285.983°) and 15°58′ Cancer (105.967°). Δ = +179.983°, mid = 15°58.5′ **Aries**. It is not Libra, because that arc is longer by 0.017°.
- **Composite retrograde status** has no physical meaning. Most practitioners ignore it (no local source discusses it).

---

## 3. The near-point (opposite-midpoint) problem

When the two natal positions are close to opposite (arc near 180°), the "nearer" midpoint becomes unstable. A change of a few arc-minutes (birth-time error, true vs mean node, a different ephemeris) **flips the composite point 180°**, putting it in the opposite sign and the opposite house. Forrest compares it to "a tossed coin balancing… on its edge".

**Rules from the sources:**
1. **Hand's 150° rule:** if the shorter arc is **> 150°**, the near and far midpoints are "nearly equal in strength". Use **both**, much as you would read the Nodal axis:
   - A planet conjunct either midpoint: read as a conjunction.
   - A planet trine one and sextile the other: blend the trine and sextile readings.
   - A planet square both: read as an ordinary square.
2. **Houses as an axis:** read every composite planet's house together with the opposite house. This is essential when the arc is near 180°: "almost as if there were six paired houses" (Hand PiC ch.4).
3. **Mercury and Venus anomalies:** if the two people's Sun–Mercury–Venus clusters lie nearly opposite each other, the composite can show Sun ☍ Mercury or Mercury ☍ Venus, which is physically impossible. Hand: treat such a "Sun–Venus, Sun–Mercury or Mercury–Venus opposition" **as a conjunction**. Alternatively, take the nearer Sun midpoint and use the Mercury and Venus midpoints that lie on the **same side** as that Sun. Burk notes that some programs use the far midpoint for Mercury and Venus for this reason.
4. **The MC can be the far midpoint too.** If the natal MCs are more than 150° apart, Hand allows **two complete sets of cusps**. The nearer-MC set takes precedence; the farther-MC set is supplementary.

**Engine and agent recommendation:**
- Report `arc` for every pair. Flag `arc ≥ 150°` as "axis-ambiguous" and output both midpoints.
- In the reading, say: "the composite X is on the A/B axis; this placement is sensitive to birth-time accuracy."
- **Progressed composites (my own technical note; no source covers it):** because the two progressed bodies move at different speeds, their arc can cross 180° during the relationship, making the progressed composite point **jump 180° overnight**. Track the branch continuously (unwrap from the previous value) or flag the jump. Do not interpret a jump as an event.

---

## 4. Composite angles and houses: conventions and formulas

There is **no agreed method**. Forrest: "everything else about composite charts is currently a muddle of competing approaches." Always state which convention you used.

| # | Convention | Who | Notes |
|---|---|---|---|
| A | **Midpoint MC → derive the Ascendant and cusps for a chosen latitude.** The midpoint of the two Ascendants is kept as a separate sensitive point, the "composite Ascendant". | **Hand PiC** (latitude of the couple's **residence**, geocentric latitude, Koch houses; "any house system you prefer") | The derived first-house cusp ≠ the midpoint Ascendant. The composite Ascendant can fall anywhere from the 11th to the 2nd house of the derived chart. |
| B | Same as A, but the latitude/location is **where the couple first met**. | **Forrest** (Placidus; "adamant": never the current residence) | A composite recast for the current home is allowed but reads as "permanent transits", like a relocated chart. For couples who met online: (1) use the place of first in-person meeting; (2) use the geographic midpoint of their locations (take the coordinates from a Davison calculation); or (3) use the midpoint-cusp method. |
| C | Same as A, at the **midpoint of the two birth latitudes** | Common software default. *General practice, not described in the local sources; verify which one the engine uses.* | No residence or meeting place needed. |
| D | **Midpoint Ascendant as the 1st cusp; each cusp = midpoint of the corresponding natal cusps**, with sign order "rationalized" when a midpoint lands out of order | Many programs (Forrest describes it without favouring it) | Can yield out-of-order cusps for people born at different latitudes (Forrest's example: 2nd-cusp midpoint at 15° Libra when the Ascendant is 15° Pisces). A variant starts from the MC instead. |
| E | **No houses.** Use the averaged Asc*, MC*, Vertex* and Fortune* as points only. | **Hayden HBS** | Reads only aspects among composite points. |
| F | **No houses or signs trusted.** Composite aspects plus transits only. | **Burk ARH** | The most sceptical position. |

**Rule of thumb:** if the program does **not** ask for a location, it uses some form of D. If it asks for a place, it is A, B or C (Forrest).

### 4.1 Formulas for conventions A–C (derive cusps from a composite MC)
Inputs: composite MC longitude λ_MC (the nearer midpoint of the natal MCs), the chosen geographic latitude φ, and the obliquity ε. Mean obliquity at either birth date or their mean is fine: ε changes by under 1′ per century.
```
RAMC = atan2( sin λ_MC · cos ε , cos λ_MC )                         # right ascension of the MC
Asc  = atan2( cos RAMC , −( sin RAMC · cos ε + tan φ · sin ε ) )   # derived first-house cusp
Vertex (derived) = Asc computed with RAMC' = RAMC + 180° and φ' = 90° − φ (co-latitude)   # Hand: Vertex = "Ascendant of the IC at the co-latitude"
Intermediate cusps: run the chosen house system with this RAMC and φ (sidereal time is never needed)
```
- **Verified against Hand's worked example:** MC 27°20′ Pisces at geocentric latitude 41°36′ N gives Asc 17°27′ Cancer, exactly as Hand's table interpolation does. It also gives 17°04′ at 41° N and 17°42–43′ at 42° N.
- Hand used **geocentric** latitude. Most modern programs use **geographic** latitude, which differs by up to about 0.19° at 45°. The difference is negligible for interpretation.
- Hand calls the result the "**composite first-house cusp**" and the midpoint of the natal Ascendants the "**composite Ascendant**". Likewise there is a "**derived Vertex**" and a "**composite Vertex**" (the midpoint of the natal Vertices). Keep both and label them.

### 4.2 Which to choose (agent default)
- Default to **A/B**: midpoint MC plus derived cusps for the **place of first meeting** if known (Forrest), else the **current residence** (Hand), else the **midpoint of the birth latitudes** (C). Use the user's preferred house system.
- Always also report the **midpoint Ascendant** as a sensitive point.
- If neither birth time is reliable, skip houses and angles entirely (Burk/Hayden mode).

---

## 5. Multiple-person composites (3 or more people)

- **Old method (wrong in many cases):** sum the longitudes and divide by n. It fails when 0° Aries falls inside the arc containing the points. Hand's case: Suns at 27°10′ Aries, 5°36′ Gemini and 2°50′ Pisces give a naive mean of 21°52′ Sagittarius, outside the group. The correct answer is 21°52′ Aries.
- **Hand's rule:**
  1. Find the **shortest arc containing all n points**.
  2. Measure every longitude from 0° of the sign holding the first point in that arc, adding 360° where needed.
  3. Average.
  4. Add back the offset and reduce mod 360.
- A wrong answer differs from the right one by 360°/n (trine for 3, square for 4, etc.). When the n points are near-evenly spaced (a near grand trine for 3 people), several means are competing. The one in the shortest arc is strongest, but consider the others (as with the 150° rule).
- Practical limit is about 10 people. Most composites are two-person (Hand).
- **Caveat (flagged):** Hand states that his positions equal the resultant of planets treated as **unit vectors**. That is exactly true for two people (the vector resultant points at the nearer midpoint). For three or more it is **only approximate**: e.g. points at 0°, 10° and 100° give an arc-mean of 36.7° but a vector resultant of 32.6°. If the engine uses a vector (circular) mean, its results can differ by a few degrees from Hand's procedure. Pick one method and document it.
- Forrest's "group chart" averages the 360° values and uses the place where the group first met. He acknowledges the same logical problems.

---

## 6. Davison relationship chart: calculation

**Definition:** a real chart cast for the **midpoint in time** and the **midpoint in space** of the two births. It was devised by Ronald Davison; the name is often misspelled "Davidson" (CompCh), including by Burk.

```
JD_mid  = (JD_UT(A) + JD_UT(B)) / 2                  # midpoint instant in Universal Time (handles different time zones automatically)
lat_mid = (φA + φB) / 2
lon_mid = circular mean of λA, λB (geographic longitudes) along the SHORTER arc
          # e.g. 170°E and 170°W → 180°, not 0°; arithmetic averaging fails across the date line
then:  cast an ordinary natal chart for JD_mid at (lat_mid, lon_mid) with the engine's chart command
```
- **Two location variants (Forrest):** the "true Davison" uses the arithmetic mean of latitude and longitude. The "relationship chart" in some programs uses the **great-circle midpoint**:
  ```
  v = unit(A) + unit(B)    (unit(·) = 3-D unit vector from geographic lat/long)
  lat = atan2(v_z, √(v_x² + v_y²)),  lon = atan2(v_y, v_x)
  ```
  Results are usually close, but they diverge for widely separated birthplaces, especially at high latitudes. Forrest's experience is too limited to prefer one. State which was used.
- The location may be in the ocean, which does not matter (CompCh; Burk).
- Because it is a real moment, a Davison chart has **real planetary positions**: no impossible elongations and no near-point flips. It can be **progressed and directed like any natal chart** (CompCh).
- Example of the time midpoint: births in 1950 and 1960 give a Davison chart in about 1955 (CompCh).

---

## 7. Composite vs Davison vs other joint charts

| Chart | Built from | Character | Best for | Critics |
|---|---|---|---|---|
| **Midpoint composite** | Midpoints of like planets; MC-derived houses | Inner, energetic: "who we are when we're together"; charisma, hot spots (CompCh). Hayden: the insider's view. | Psychological dynamics; "why"; emotional climate; how long a good patch lasts (CompCh) | Burk: signs and houses uncertain. Hayden: the planets "behave abnormally". |
| **Davison** | Midpoint in time and space | The couple *in circumstances*: in-laws, children, moves, third parties, practical events (CompCh). Hayden: how the public sees the pair. | Concrete "what is happening to us" questions; progressions | Burk: "no value or foundation". Forrest: "relevance and power" but less trenchant than the composite. |
| **First-meeting chart** | Event chart for the moment of meeting | An inception chart; works well when the time is known (Forrest; CompCh) | Couples with an accurate meeting time (rare) | Data rarely available |
| **Wedding chart** | Event chart | Inception of the marriage contract (Hand's Will & Sylvia case uses it alongside the progressed composite) | Married couples | |
| **Coalescent chart** | Harmonic-based (Winstar) | Unknown | Not recommended | Forrest: "we have no experience" |

**Agent rule:** CompCh's division of labour is practical. Use the **composite** for the inner dynamic and the "why", the **Davison** for circumstances and the "what". Mention that Burk rejects the Davison and Forrest finds it weaker.

---

## 8. Reading procedure

**Hand's nine steps (PiC ch.2), lightly annotated:**
1. **Natal charts first.** Each person's relationship capacity and needs: the 5th and 7th (love and marriage) or the 2nd, 6th, 7th and 10th (business) or the 11th and 5th (friendship), with their rulers. For sexual relationships, look at the planets of the opposite polarity: for men Moon, Venus and Neptune; for women Sun and Mars, possibly Uranus. Hand prefers yin/yang to gender. Remember that some relationships exist to meet needs other than love (security, status, even pain).
2. **House emphasis:** any house holding 4 or more planets. It outranks the Sun and Moon houses for the overall thrust.
3. **Houses of the composite Sun, then Moon.**
4. **Aspects to the Sun and Moon:** often "make or break".
5. **Venus and Mars** by house and aspect. Venus–Mars, Sun–Venus and Moon–Venus aspects are "ideal" for sexual relationships.
6. **Planets near the four angles** and their aspects. Critical.
7. **The 1st, 5th, 7th and 11th houses:** the principal relationship houses. Severe afflictions here signal serious problems.
8. **Saturn's house and aspects:** the strengths and weaknesses of the bond.
9. **Everything else.** Abandon the order when the chart demands it.

**Forrest's framing of every placement as a condition (Skymates 2, chunk 320):** the bond thrives when it is fed the healthy experiences of that sign or house, and slides into its shadow when it is not. Example: the Fitzgeralds' composite Sun–Venus in Virgo in the 4th needed humility, real work and a home; without them came Virgo's shadow of mutual criticism.

**Forrest's priorities:** start with the **"primal triad"**: composite Sun (purpose and identity), Moon (emotional needs) and Ascendant (style and presentation). Then Venus and Mars (relating style), then Mercury and Saturn. Also weigh the composite Nodes (karmic story). When stumped, "pretend you're looking at an ordinary birthchart belonging to one individual".

**CompCh:** the **composite Ascendant and 1st house are the strongest points**. Strong, clean contacts there give a sense that "we belong together", which can outweigh terrible synastry. A packed 4th house similarly helps couples "overcome tremendous odds".

**Hand on outer-planet composite aspects:** aspects among Saturn, Uranus, Neptune and Pluto are shared by whole age groups. Treat them as significant **only if one of the pair is conjunct a composite angle** (Ascendant, MC, Descendant, IC). House positions of the outer planets do matter.

**Minor aspects:** Hand says they matter as much as in natal charts, and thinks the **quintile** is especially important in sexual relationships, though not yet understood.

---

## 9. Signs in the composite: the disagreement

| Position | Who |
|---|---|
| **Signs not used.** The zodiac in a composite is "an abstraction that serves only to measure"; readings without signs are "reasonably complete for psychological delineation", though signs may be needed for forecasting events. Hand leaves the question open. | Hand PiC |
| **Signs uncertain;** only the sign *axis* is known. | Burk ARH |
| **Signs and houses not read.** | Hayden HBS |
| **Signs fully used:** composite Venus in Virgo, South Node in Cancer, etc.; the Feudal/Democracy test compares signs. | Forrest Skymates 2; CompCh |

**Agent default:** lead with **house and aspect**. Add sign colour lightly, and only when the planet's arc is well under 150°, so that the sign is stable.

**Where to find sign colour (Forrest Skymates 2, evolutionary [Evol] cookbook; chunk numbers in the text file):** Sun signs 52–64, houses 65–75; Moon 77–97; Ascendant by sign 100–112; Mercury 114–131; Venus 133–157; Mars 159–180; Jupiter 181–203; Saturn 204–228; Uranus 229–248; Neptune 249–267; Pluto 268–288; South Node by sign and house, with the North Node remedy, 289–318.

Condensed Forrest keys for the two lights (what the couple must feed the bond; starve it and the sign's shadow takes over):

| Sign | Composite Sun: the relationship's fuel | Composite Moon: what nourishes the couple emotionally |
|---|---|---|
| Aries | Adventure and intensity; never let fear decide | A warrior's heart: challenges, preferably against something outside the couple |
| Taurus | Safety, comfort, physical affection, nature | Simple earthly pleasures; listen to the "inner animal" |
| Gemini | Endless exploration and novelty | Lightness, humour and fast conversation; if talk stops, something is wrong |
| Cancer | Radical commitment and promises kept ("forever", "always") | A deep, protective, family-like bond; strong for long-term commitment |
| Leo | Being seen: shared creativity, style, a home to be proud of | A regal presence; dignity and occasional splendour |
| Virgo | A shared work project, including working on each other; beware nit-picking | Serenity reached through effort; otherwise a harried, anxious mood |
| Libra | Harmony, equality, grace; they look as if they "fit" | An aura of rightness; balancing opposites |
| Scorpio | Delving into each other's depths; they "press each other's buttons", healing or draining | Shared depth and honesty, or the depths rise and break the bond |
| Sagittarius | A roller-coaster of experience, travel, changing worldviews | Freedom and an open road |
| Capricorn | Integrity, honour, dignity in a long vow | Maturity: about the best promise astrology gives for committed intimacy |
| Aquarius | Break at least one relationship "rule" both were raised to see as obvious; until then something feels wrong | The soul of a rebel; a "normal" life would be the kiss of death |
| Pisces | The sacred dimension; time tuned into the depths together | The soul of a mystic: quiet private time together, meditation |

---

## 10. Composite houses

General meanings for the relationship, merged from Hand PiC ch.4, CompCh and Forrest:

| House | Meaning in a composite | Notes and disagreements |
|---|---|---|
| 1 | The persona of the relationship: the impression it makes and how far the pair are seen as a unit. A strong 1st usually marks a significant relationship, though it can be "all show" (Hand). The **strongest point** and the "we-ness" (CompCh). | A tight conjunction from one person's natal planet to the composite Ascendant can show that person's fixation, the "one-person relationship" (CompCh). |
| 2 | Shared values; money and property. In a composite all finances are joint (Hand). Whether the relationship is valued as a resource (CompCh). | Pluto or Mars stress here means value conflicts. |
| 3 | Communication and habitual thought patterns; mental affinity, which can replace emotional exchange (Hand). Daily mind-set and environment (CompCh). | |
| 4 | Roots and the deepest compatibility of background and psyche; the home if there is one (Hand). Conscious "we" and intimacy; packed 4ths overcome bad synastry (CompCh). | Outer planets on the IC: storms before roots hold (CompCh). |
| 5 | Self-expression: can each be real with the other? Love affairs, fun, children. Not necessarily staying power for marriage (Hand). Play, creativity, sometimes impermanence (CompCh). | |
| 6 | Duties and obligations. Hard for personal ties, fine for work (Hand). Tests, refinement, devotion in daily life (CompCh). | Hand: health matters little here. |
| 7 | The pair functioning **as a unit**, "we and us"; good for marriage or partnership; badly aspected, rivals or enemies (Hand). | **Disagreement:** CompCh says do *not* read the 7th as the health of the partnership. It is the couple's face toward others, their projections and shadow; Neptune or Jupiter here can mean third parties. Forrest: the 7th means the "soul partners of the couple", i.e. other people outside the pair (mentors, role models). |
| 8 | Major transformations, and joint resources involving outsiders. Fateful, life-changing (Hand). Sexual style, merging, intensity; can feel "too hot" (CompCh). | |
| 9 | World-view; consciousness-expanding; high-level communication or ideological competition (Hand). Shared meaning, mission, travel (CompCh). | |
| 10 | The relationship's purpose, status, evolutionary direction (Hand). Public life, social role, status marriages; risk of "all show" if the IC is weak (CompCh). | |
| 11 | Friendship within the bond; shared ideals; excellent for marriage composites (Hand). Group life, causes (CompCh). | |
| 12 | Repressed material; automatic, unconscious "programs". Among the hardest; marriage "not normally recommended" if very strong, though some couples thrive (Hand). Fated, uncanny, "meant to be, but meant to part"; collective or creative service (CompCh). | |

**Quadrant frame (CompCh chunks 3–14), an awareness gradient for synthesis:**

| Quadrant | Houses | How the couple experiences it |
|---|---|---|
| 1st | 1–3 | Instinctive, largely unconscious "couple-ness": how they act, what they own, how they talk. Others see it at once; the pair has little control over it. |
| 2nd | 4–6 | The pair becomes **conscious of itself as a unit** and makes deliberate contributions. If they do not, they begin to work separately. |
| 3rd | 7–9 | The couple facing outward: the "team face" and give-and-take with others (7th), merging and testing (8th), finding and spreading their shared meaning (9th). |
| 4th | 10–12 | Social role and status (10th), ideals and groups (11th), the collective and the transcendent (12th). *CompCh discusses these houses individually and does not label this quadrant; the summary is mine.* |

**Packed houses (CompCh chunk 7):** the couple pours its energy into the house that holds a stellium. That is easier in concrete houses (a packed 4th has carried couples through terrible synastry) than in dissolving ones (a packed 12th). Forrest (Skymates 2 chunk 320) calls the composite **4th house** "the truest astrological expression of commitment 'til death do us part": a bonded relationship whose vow must be radical to work at all.

**Composite 12th in detail (CompCh chunks 16–18):**
- A planet there, especially one in hard aspect (CompCh's example: composite Mars in the 12th square Neptune), tends to act confused or diffused: "something missed or misused" between the two that the relationship exists to fix. Once the lesson is learned, the pair may move on.
- Such couples often feel instantly familiar ("old") and may report telepathic or dream links. This "Neptunian weirdness" is stronger when either natal chart has a heavy 12th.
- With a strong **6th–12th polarity**, advise shared practical service: meaningful joint projects, community or charity work.

**Hand's ranking for personal relationships:** best emphasis in the 1st, 5th, 7th and 11th; then the 3rd and 9th (keep communication alive). The 4th is good for marriage. The 2nd and 10th suit business. The 8th is fateful. The 6th and 12th are least desirable, but workable with good aspects.

---

## 11. Composite planets by house (condensed keys, Hand PiC ch.5–14)

Remember the opposite house too (§3). Read planet meaning × house meaning; these are compressed paraphrases.

**General planet meanings in a composite (Hand):** Sun = what the relationship exists for and its main issues. Moon = the emotional medium and day-to-day feeling. Mercury = communication and how the pair thinks. Venus = love and the capacity for affection (badly placed, the relationship may last without much love). Mars = ego-drive and joint action. Jupiter = where the relationship gives growth. Saturn = insecurity, structure, endurance. Uranus = the unconventional and upsets that bring insight. Neptune = idealism or delusion, transcendence. Pluto = periods of profound change.

| House | Sun | Moon | Mercury | Venus | Mars |
|---|---|---|---|---|---|
| 1 | Important; strong joint impression | Feelings prominent; not distant | Communication central | Based on love and affection | Must be a full expression; do things together |
| 2 | Material/business focus | Shared security needs and values | Value ideas, or think hard about assets | Love of beautiful possessions | Acquiring rather than keeping |
| 3 | Exchange of ideas | Feelings shape everyday attitudes | Easy, complete communication | Shared taste for beauty in daily life | Irritable daily talk if strained |
| 4 | Strong emotional involvement; home, shared background | Most natural; common background vital | Can speak of deepest feelings | Love felt intimately; beautify home | Home and inner-base conflicts if blocked |
| 5 | Excellent for love; fun, creativity | "Recreational", feel-good | Enjoy talking for its own sake | Strong sign of love or friendship | Needs room for self-expression |
| 6 | Inequality, duty; harder for personal ties | Somber task; one may feel subordinate | Mental energy on joint tasks | Uneasy: duty vs pleasure | Work to be done; strain |
| 7 | Equal partnership, a unit | Shared feelings central | Good mental partnership | Affection a major reason | Common purpose **or** enmity |
| 8 | "Fated", transformative | Introspective, analysing the couple | Bring hidden forces to light | Intense love | Ego clashes forcing new insight |
| 9 | Growth of consciousness, travel, ideas | Shared philosophy | Mental aliveness, new ideas | Love intellectualized | Strong, competing beliefs |
| 10 | Significant; purpose, public role | Getting ahead together | Consciousness of purpose | Love shapes life direction | Energy must go into goals or trouble |
| 11 | Excellent for almost any type; friends | Emotional sympathy, shared goals | Hopeful planning; friends | One of the best placements | Group work, shared causes |
| 12 | Hidden selves surface; challenging | Demanding inner work required | Private probing, not shared outside | Affection undemonstrative | Make agreements explicit; hidden anger |

| House | Jupiter | Saturn | Uranus | Neptune | Pluto |
|---|---|---|---|---|---|
| 1 | Helps each become fuller | Troublesome but can bind enduringly | Freedom; sudden start | Unclear what the relationship *is* | Projects power; changes surroundings |
| 2 | Enough of what is wanted | Material insecurity | Unusual or unstable resources | Confused values/money | Possessions as power |
| 3 | Broadens the daily mind | Rigid thought patterns | Revolutionizes thinking | Confusing communication | Deep effect on thinking |
| 4 | Big, hospitable home | Inner incompatibility; hard to live together | Unusual home base | Dreamed ideal home | Powerful forces in the roots and past |
| 5 | Growth and happiness; good for love | Hard to get love off the ground | Needs an unusual form; freedom | Idealized, refined love | Intense need to be oneself |
| 6 | Service as an ideal | Good for work; dutiful | Rebels against duties | Service ideal or unclear roles | Work and duties weighty |
| 7 | Very favourable; grow through each other | Compatible but burdened; commitment | New paths; unconventional structure | Danger of misreading or deceit | Work hard to make it viable; or power struggle |
| 8 | Continual transformation; joint assets | Joint-resource insecurity; slow change | Sudden transformations | Confusion over joint money | Natural home; intense transformations |
| 9 | "At home"; expanded awareness | Careful planning | Challenges worldviews | Strong ideals | Fundamental shift in worldview |
| 10 | Goals and status | "At home"; serious goals | Challenges others' views | Unclear social place | Powerful drive to an objective |
| 11 | Excellent; mutual idealism | Friendship limited, or loyal | Unusual ideals | Very idealistic; check expectations | Strong ideals; "not casual" |
| 12 | Hidden help or protection | Automatic, unconscious responses; hard to be open | Unconscious acts with big consequences | Natural; relatively untroublesome | Hidden traits exposed; deep change |

---

## 12. Composite aspects (condensed keys, Hand PiC)

The aspect is between two composite planets. Soft = sextile or trine; hard = square or opposition.

| Pair | Conjunction | Soft | Hard |
|---|---|---|---|
| Sun–Moon | Single-minded purpose; good for love | Basic compatibility; acceptance; "true love and friendship possible" (trine) | Square: fundamental tension. Opposition: double-edged polarity, either/or tensions |
| Sun–Venus | One of the strongest indications of love, even in friendship. Forrest: common in romantic composites ("they naturally think of themselves as lovers") and between close friends or creative partners | — | (Sun–Venus opposition is impossible; see §3) |
| Sun–Jupiter (pp.113–116) | One of the most useful: growth, well-being, contentment, a sense of having enough; broader horizons. Only risk: over-focus on possessions | Sextile: easy friendship, at ease, big-picture talk. Trine: a good start; you have what you feel you need | Square: much energy and great demands to improve; do not oversell the relationship to others. Opposition: great demands on each other's growth; help rather than demand |
| Sun–Mars | Energetic, creative, not peaceful | Vigour, accomplishment | Square: ego clashes. Opposition: "most competitive, argumentative" |
| Sun–Saturn | An important learning experience; "nothing else matters" | Sober and stable; structure, knowing what to expect | Square: cross-purposes. Opposition: misunderstanding, working against each other |
| Sun–Uranus | Challenges the core of both | Its own path; new self-expression | Surprises, instability, unconventional and upsetting |
| Sun–Neptune | Idealism or self-delusion | Idealized, possibly platonic; "union of souls" (trine) | Square: unrealistic; be very careful. Opposition: refusal to see the relationship realistically |
| Sun–Pluto | Deep, lasting effects | Regeneration, growth | Square: power, hard change. Opposition: **power struggles**, competition |
| Moon–Mercury (pp.143–146) | Can talk about feelings instead of bottling them up; either the feeling or the reasoning side may dominate | Sextile/trine: communicate intellectually and emotionally; talk problems through better than most | Square: discussions turn into emotional contests, though nothing stays hidden. Opposition: hard to discuss emotive matters with detachment |
| Moon–Jupiter (pp.152–155) | Very favourable: feel good together, protective, mutual "mothering" felt as support | Sextile: optimism, shared hopes. Trine: warm sympathy, uplifting; in marriage, a wish for children | Opposition: relatively easy; an outgoing, sociable couple; overspending, compulsive cheerfulness |
| Moon–Venus | Most positive for love or marriage | Warm emotions; emotional compatibility | Square: mild, "rather benevolent". Opposition: generally good |
| Moon–Mars | Arouse strong feelings, sign unclear | Emotional energy; can't ignore each other | Square: somewhat difficult. Opposition: **explosive**, anger and hostility |
| Moon–Saturn | Emotional barrier or heavy duty | Serious and practical; very stable (trine) | Square: lack of emotional affinity. Opposition: hard emotional interaction |
| Moon–Uranus | Excitement, not stability | Freedom in emotional expression | Square: unstable as a love bond. Opposition: constant challenge, unpredictable |
| Moon–Neptune | Understand the true nature of the bond | Idealistic, platonic leaning; spiritual union (trine) | Square: danger of deceiving self or other. Opposition: little clarity about what the relationship is |
| Moon–Pluto | Very intense feelings | Introspection; emotional intensity | Square: uprooting. Opposition: extreme emotional intensity |
| Mercury–Venus (p.182) | Affection expressed easily; shared aesthetic taste; hard things said kindly | Sextile: pleasant communication; do not dodge necessary confrontations | (Wider aspects are impossible or anomalous; see §3) |
| Mercury–Mars (pp.183–185) | Vigorous expression, from irritation to constant fighting; never repress anger | Sextile: stronger together in argument and debate. Trine: mentally vigorous; stimulate each other's learning; arguments stay controlled | Square: verbal fights, even for their own sake, unless both work at it; trivia can wreck a sound bond. Opposition: arguments with no real issue; short-lived; count to ten |
| Mercury–Jupiter (pp.185–187) | Very compatible intellectually (not necessarily emotionally); keeps perspective | Sextile/trine: intellectual compatibility, similar or complementary outlooks; consciousness-expanding, often travel | Square: one of the easier squares; over-idealism, expecting more than the bond can give; problems hard to pin down |
| Mercury–Saturn (pp.188–190) | Great potential or great danger; the couple chooses: rigid, ritualized thinking or disciplined planning. Say what you mean | Sextile: careful, methodical planning. Trine: sober, realistic, mutual respect; a pragmatic basis | Square: the problem is not that you cannot communicate but that you do not try. Opposition: must work hard to build a common view |
| Mercury–Uranus (pp.191–193) | Stimulating; never in a rut; risk of becoming addicted to excitement | Sextile/trine: stimulating new viewpoints; challenges habitual thinking | Square: restless mental life; rebellion against convention. Opposition: an extremely restless environment, not a retreat |
| Mercury–Neptune (pp.194–196) | A strange mix of logic and mysticism: confusion and self-deception, or great sensitivity. Stay in the present. Hand advises against it for business (creative partnerships excepted) | Sextile/trine: intuitive, nonverbal understanding; shared ideals | Square: keep firmly in touch with reality. Opposition: unrealistic ideas about the relationship; untruths |
| Mercury–Pluto (pp.197–199) | A strong effect on how both think; acute psychological awareness; risk of mental power struggles; can sway public opinion | Sextile/trine: deep psychological insight into the bond | Square: intellectual power struggles. Opposition: intense conflicts; "psychoanalysing" each other in arguments |
| Venus–Mars | Passionately intense, partly sexual | Balance of self and relationship needs | Square: better lovemaking but also friction. Opposition: great magnetism |
| Venus–Jupiter | One of the best aspects | Genuine liking; helps success | Even the square and opposition are easy; watch excess |
| Venus–Saturn | Problems for personal ties; reality check | Steady but restrained affection | Square: can prevent love from flourishing. Opposition: a barrier to expressing feeling |
| Venus–Uranus | Feelings change suddenly; keep things fresh | Free, open, unconventional | Square: flares and dies fast. Opposition: exciting, short-lived |
| Venus–Neptune | Idealized to unreality unless careful | Romantic idealism | Square or opposition: wariness needed; disillusion |
| Venus–Pluto | Love as transforming power | Intense yet manageable | Square: the power *of* or *in* love. Opposition: strange, unconscious behaviour |
| Mars–Jupiter (pp.247–249) | Much energy; active together; joint action succeeds | Sextile: ego drives in harmony; "fortunate action". Trine: "one of the best trines"; a growth relationship | Square: not hard; friendly competition best channelled into joint work. Opposition: one of the easiest oppositions; needs active outlets |
| Mars–Saturn | Blocked action | Exacting work possible but locked patterns | Square: cross-purposes. Opposition: conflicting lifestyles |
| Mars–Uranus | Strange, unexpected events | New paths for self-expression | Square or opposition: requires great flexibility; volatility |
| Mars–Neptune (pp.255–258) | Not easy: each undermines the other's strength; hostility goes covert (guilt, martyrdom). Workable only by detaching from ego drives, for a shared ideal | Sextile: together for an idealistic task. Trine: pursuing an ideal, or simply unclear aims; be explicit | Square: weaken each other's effectiveness; confusion or delusion. Opposition: needs total honesty; small white lies have outsized effects |
| Mars–Pluto | A strong power drive | Mutual empowerment, transformation | Square: constant challenges. Opposition: conflict and power struggles; "in extreme cases… physical violence" (Hand). Present this as a pressure point, never a prediction. |
| Jupiter–Saturn (pp.276–278) | Vacillation and mood swings in a shaky bond; cautious optimism in a stable one. Strengthens a good relationship, destabilizes a weak one | Sextile: balance of practical and ideal; realistic expectations. Trine: steady, dependable, tolerant | Square: swings between optimism and pessimism. Opposition: must find an equilibrium between expansion and caution |
| Jupiter–Uranus (pp.279–281) | Give each other breathing room; drawn together by a sense of freedom | Sextile: a new, free form. Trine: unique, creative self-expression | Square: do not try to possess each other. Opposition: individual freedom may outrank the relationship's goals |
| Jupiter–Neptune (pp.282–284) | Not of this world: a spiritual bond; stay in touch with reality | Sextile: idealistic, deep friendship. Trine: together to learn; teacher–student roles alternate | Square: "false or seeming happiness"; don't indulge fantasies. Opposition: idealizing instead of facing facts |
| Jupiter–Pluto (pp.285–287) | You came together to accomplish something; a strong drive to succeed (and a power drive) | Sextile: growth, opportunity, confidence. Trine: a success aspect; timing and foresight; ideal for joint work that changes things | Square: each sees the other's success as a threat; power struggle. Opposition: suppress ego drives or face competition and control |
| Saturn–Uranus (pp.301–303)* | Tension: one wants freedom, the other restricts; sudden outbursts | Sextile: endurance and patience. Trine: underlying restraint used creatively | Square: severe tension (common for the early-1950s generation). Opposition: one feels clamped, the other disruptive |
| Saturn–Neptune (pp.304–306)* | A quiet erosion of the couple's accustomed worldview | Sextile: balance of ideal and real. Trine: austerity; together for a higher purpose, not pleasure | Square: undermines confidence; fear and insecurity. Opposition: incompatible ideals; weaken each other's self-confidence |
| Saturn–Pluto (pp.307–309)* | Hard times together, mostly from outside (e.g. economic) | Sextile: survival power. Trine: toughness, endurance, some rigidity | Square: one feels in chains forged by the other (often alternating). Opposition: explosive outbursts; rigidity meets transformation |

Page numbers are PDF pages of the `843287714-…Composite….txt` text (headings missing from that OCR were checked in the PaddleOCR twin). \*Hand treats aspects among Saturn, Uranus, Neptune and Pluto as shared by age groups: read the starred rows only if one of the pair is conjunct a composite angle (§8). Hand gives no delineations for Uranus–Neptune, Uranus–Pluto or Neptune–Pluto composite aspects that are generational or never occur, and says the Uranus–Neptune trine and Uranus–Pluto sextile usually do not personalize. Example: the Neptune–Pluto sextile is in almost every living person's composite.

Hand also delineates aspects from each planet to the **composite Ascendant** (e.g. pp.128–131 Sun, 168–171 Moon, 287–290 Jupiter, 310–312 Saturn); consult them when a planet is within orb of the midpoint Ascendant.

---

## 13. Composite Nodes, Vertex, Chiron, Lilith

**Nodes: two schools.**
- **Hand (after Witte and Ebertin):** the Nodal axis rules **unions, associations, connections**. North and South differ only when a planet conjoins one end: the North Node forms unions, the South Node dissolves them. A planet trine/sextile the axis is read without distinguishing which node.
- **Forrest [Evol]:** the composite **South Node** is the couple's karmic history: unresolved wounds, tragedies and failures that can repeat. **Read it with a deliberate negative tilt.** Sign = the past nature of the bond; house = the past setting; planets conjunct = key characters; the ruler adds detail. The **North Node** is the couple's evolutionary intention. Its sign, house and ruler, read for overlapping themes, give the "Great Work". Only read the Nodes if the relationship is serious.
- The construction is consistent: the composite South Node is always exactly opposite the composite North Node. Use the same node type (mean or true) for both people.

**Vertex:**
- Hand finds the Vertex significant in composites but gives no delineations.
- There are two composite Vertices: the **composite Vertex** (the midpoint of the natal Vertices) and the **derived Vertex** (from the composite MC at the chosen latitude). Townley advocated using the Vertex in composites (cited by Hand).
- Strong Vertex ties are linked to "fateful" encounters (Hand; CompCh).

**Chiron (Greene CiL Part 4):**
- The composite Chiron is the relationship's **"incurable wound"**: a sore point built into the bond that both must accommodate.
- It is not identical to either person's wound. It appears only when the two are together, and it carries a quality of fate.
- House and aspects show where it is felt.
- **How to work with it (Greene CiL chunks 128–130):** a composite cannot "do therapy", so the entry point is the **aspects from composite Chiron to each partner's natal chart**. These usually differ, which is one reason partners in counselling describe the relationship's hurt so differently. Composite Chiron often points back to patterns common to both people's and both families' histories, pre-dating the relationship (a common case: a former marriage, an ex-partner or children from it). When the natal Chirons are conjunct (people born close together or about 50 years apart), composite Chiron conjoins both natal Chirons.
- **Alternative framing (Blaschke, lecture report) [Evol]:** Chiron in synastry and composite charts shows **the goal of the partnership**, i.e. what the bond is for, rather than only its wound. Single, second-hand source; offer it as a complement to Greene's reading (see `minor-bodies.md` §2.6).
- **Orbs (Greene CiL chunk 138):** Greene uses natal orbs in composites: 10° for conjunction, square and opposition; 6° sextile; 2° for minor aspects.

**Lilith:** the BML-docx author prefers the midpoint composite to the Davison because "all 3 Liliths are very active" in the Taylor–Burton example. This is anecdotal; use Lilith in composites as colour only.

---

## 14. Composite ↔ natal charts (the "eternal triangle")

**Forrest's three "political" patterns (Skymates 2 ch.3):**

| Pattern | Test | Dynamic | Advice |
|---|---|---|---|
| **Culture Shock** | The composite resembles **neither** natal chart | The relationship demands experiences alien to both | Make room for three kinds of experience: his, hers, and the couple's. Generous autonomy. |
| **Feudal System** | The composite resembles **one** partner: 2 or more of the composite Sun/Moon/Ascendant signs match that person's Sun/Moon/Ascendant signs (by sign, not slot); weaker evidence is a repeated house stellium or a shared missing element | Events favour the "sovereign"; the other feels powerless | The sovereign shares power consciously; the "serf" asserts reasonably and avoids passive aggression |
| **Democracy** | Both partners are represented | The easiest pattern | Don't disenfranchise the parts of each person the composite doesn't support |

**Rule One (Forrest):** in composite-to-natal aspects, weight **the composite's effect on each natal chart** more than the reverse ("the entity haunts the couple more than they haunt it"). At minimum, check aspects from the composite Sun, Moon, Ascendant, Venus and Mars to each natal chart, then Mercury and Saturn.

**One-sided relationships (CompCh):** the person hooked by the relationship usually has a natal planet tightly conjunct the **composite Ascendant**, often also contacting the composite Moon, Venus or Saturn. The uninterested party has nothing touching the composite intensely. Watch for a natal Venus–Neptune or Mars–Pluto aspect falling on the composite angles: the relationship becomes the stage for that person's natal dilemma.

**Hayden's "outs":** he finds the composite most "alive" where composite points are **conjunct** natal planets of the partners. Other angles to natal planets "matter very little" in his data.

**Composite vs a third party (Greene OP p.160):** compare the composite with the chart of a child, in-law, rival or business partner to see how that person affects the couple. Read it like synastry (`synastry.md` §3–§4).

**Biwheel and triwheel practice (CompCh):** put each natal chart around the composite to see how each person reacts to the shared dynamic. A triwheel of composite, one natal chart and transits shows one person's experience of a transit to the relationship.

---

## 15. Timing: transits, progressions, directions, returns

| Technique | How | Source and status |
|---|---|---|
| **Transits to the composite** | Exactly as for a natal chart. Priorities: composite angles (especially the Ascendant), Sun, Moon, Venus, Saturn | Hand; CompCh ("both charts highly sensitive to transits") |
| **Transits to composite midpoints** | Hand is cautious ("midpoints of midpoints") but notes the Uranian precedent and some positive indications | Hand: undecided |
| **Progressed composite** | Progress **each natal chart** (secondary progressions) to the date, then build a composite of the two progressed charts by the same rules | Hand ("works quite well"; the Will & Sylvia case); CompCh |
| **Solar-arc composite** | Arc = progressed composite Sun − natal composite Sun; add it to every natal composite point | Hand: untested, "ought to work" |
| **Tertiary composites** | A composite of the two tertiary-progressed charts | Hand: suggestion only |
| **Composite solar return** | Cast for the transiting Sun's return to the composite Sun, which must be computed to the arc-second | Hand: experimental; he doubts returns generally |
| **Davison progressions and directions** | Progress the Davison chart like a natal chart | CompCh |
| **Transits over synastry contacts** | A transit to both people's points involved in a synastry aspect (especially by the same planet) marks when that contact's meaning manifests | Greene CiL |
| **"Event composite"** | Composite of the transit chart and a natal chart, to describe a person's relationship to an event | Hand: suggestion |

**Reading guidance:**
- Outer-planet transits to the composite **Ascendant or angles** often coincide with crises of identity for the couple ("we aren't who we thought we were"). They are times the relationship **must change to survive**, not verdicts (CompCh).
- **Orbs** for transits to composite points: no source specifies them. Use your natal transit orbs, tighter if anything (about 1–2° for outer planets, 1° for progressions). This is a convention.
- Before attributing an event to the relationship, check that **both** natal charts and the composite agree. Hand insists the natal transits and progressions explain the "needs of the moment".
- Progressed-composite branch jumps: see §3.

---

## 16. Pitfalls
1. **Not stating the convention.** The same couple can get different houses under conventions A–D. Always say which one, and which latitude.
2. **Trusting signs and houses near the 150–180° zone.** Read the axis instead (Hand).
3. **Reading impossible configurations literally** (Sun ☍ Mercury or Venus). Treat them as conjunctions (Hand).
4. **Reading the 7th house as "how good the marriage is".** CompCh and Forrest disagree with that reading; Hand partly supports it.
5. **Reading composite outer–outer aspects** unless one planet is on an angle (Hand).
6. **Composites for brief or hypothetical relationships.** Burk wants years of relationship; Forrest says composites always exist but matter in proportion to the relationship's importance (he says the same about the South Node).
7. **Averaging three or more charts naively** across 0° Aries (Hand §5).
8. **Treating the Davison and the composite as interchangeable.** Their sources say they answer different questions (CompCh), and some reject the Davison outright (Burk).
9. **Ignoring the natal charts.** "Many relationships… don't seem to make sense… unless you check the natal charts" (Hand).
10. **Fatalism.** Hand's harshest notes (Mars–Pluto violence; Saturn in the 4th "very difficult to live together") are pressure points, not forecasts.

---

## Sources

| Tag | Work | Local file (in `.cache/text/` unless noted) |
|---|---|---|
| Hand PiC | Robert Hand, *Planets in Composite: Analyzing Human Relationships* (Para Research 1975), ch.1 Casting, ch.2 Reading, ch.4–14 delineations | `843287714-Planets-in-Composite-Analyzing-Human-Relationships.txt` (page-broken; aspect page refs use it) and its twin `843287714-…pdf_by_PaddleOCR-VL-1.5.txt` (cleaner headings); the `AR__1001703440-Robert-Hand-Planets-in-Composite…txt` extraction is empty, 191 bytes |
| Greene OP | Liz Greene, *The Outer Planets and Their Cycles* (CRCS 1996), Lecture Six Q&A on composites (book pages) | `570355823-Liz-Greene-The-Outer-Planets-and-Their-Cycles-….txt` |
| Forrest Skymates 2 | Steven & Jodie Forrest, *Skymates II: The Composite Chart* (chunk refs = 3000-char chunks of the text file) | `739983694-Steven-Forrest-Skymates-2-The-Composite-Chart-Astrology-Steven-Forrest-Jodie-Forrest-Z-Library.txt` (orig. `.docx`) |
| CompCh | Anonymous blog series "Composite Charts" (houses by quadrant; 12th house; Vertex vs Nodes) | `381207139-Composite-Charts.txt` (orig. `381207139-Composite-Charts.docx`) |
| Burk ARH | Kevin B. Burk, *Astrological Relationship Handbook* (2006), ch.12 "Composite Charts" | `469771786-Astrological-Relationship-Handbook-Kevin-B-Burk-2006-Serendipity-Press-compressed.txt` |
| Hayden HBS | *Hayden's Book of Synastry* (OCR), ch.16, 21–22 (composite and "relative" charts) | `406773757-Hayden-s-Book-of-Synastry-…pdf_by_PaddleOCR-VL-1.5.txt` |
| Greene CiL | Liz Greene, *Chiron in Love*, Part 2 (transits over synastry), Part 4 (Chiron in the composite; chunk refs = 3000-char chunks) | `713943437-Chiron-in-Love-the-Astrology-of-Envy-Rage-Compassion-and-Wisdom-Liz-Greene-Z-Library.txt` |
| Blaschke | Linda Anderson, report of Robert Blaschke's lecture "The Chiron Transit Cycle" | `322122696-Blaschke-Chiron-Cycle.txt` |
| BML-docx | "Black Moon Lilith in Synastry" (docx, Taylor–Burton composite example) | `403463809-BLACK-MOON-LILITH-IN-SYNASTRY-docx.txt` |
| (checked) | `synastry_database.json`: its 60 "composite_chart" entries (5 planets × 12 houses) are unattributed, templated text; **not used** (see `synastry.md` §15) | `astrology books/synastry_database.json` |
