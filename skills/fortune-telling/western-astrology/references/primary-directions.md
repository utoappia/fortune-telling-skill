# Primary Directions

> **Use this file when** you need to explain, compute, check or interpret primary directions — the diurnal-rotation
> timing technique of Ptolemy, the medieval/Renaissance tradition, Placidus and Regiomontanus — including the time keys
> (Ptolemy, Naibod, true solar arc), zodiacal vs mundane, direct vs converse, promissor/significator (incl. Ptolemy's
> sect-ordered releaser), mundane and rapt parallels, rectification, and the exact
> spherical formulas (ascensional difference, semi-arcs, oblique ascension under a pole) precise enough to verify an
> engine implementation. Interpretation is [Trad]. Tropical zodiac.

## Contents
1. Concept and vocabulary
2. Time keys (arc → years)
3. Significators and promissors (who may direct to whom)
4. Direct vs converse (classical vs modern meaning)
5. Zodiacal vs mundane directions; latitude
6. Spherical-astronomy building blocks (formulas)
7. Method A — Placidus semi-arc (mundane proportion)
8. Method B — Regiomontanus (under the significator's pole)
9. Method C — Placidus "under the pole" (Sepharial's method)
10. Special cases, mundane/rapt parallels, edge cases, and a numeric test vector
11. Interpretation and practice
12. Disagreements and cautions
13. Sources

---

## 1. Concept and vocabulary

- **Primary motion** = the daily east-to-west rotation of the sky (Earth's rotation; the old *primum mobile*). Premise: the motion of the heavens in the hours after birth, carrying planets and points to significant places in the natal chart, shows the unfolding of life events, **≈ 1° of rotation per year of life**. (Gansten PD ch.1)
- 1° of rotation ≈ 4 minutes of clock time, so **1 hour after birth ≈ 15 years**, six hours ≈ 90 years. Gansten's examples: the Moon rising 117 min after birth → ~29¼ years (an academic appointment at 29y6m); another Moon rising 93 min after birth → ~23¼ years (a depression after a breakup). (Gansten PD ch.1)
- The arc is measured **on the equator** (right ascension / oblique ascension), not in ecliptic longitude: a planet 16° of longitude from the Asc may need 29° of rotation to rise, and one 30° away only 23°, because signs rise at unequal rates (worse at high latitudes). (Gansten PD ch.1; Sepharial PDME ch.1)
- **Direction** = arc of the equator that passes the meridian while one point is carried to the place (or aspect) of another. (Sepharial PDME ch.1)
- **Significator** (passive, "what area of life"), **promissor** (active, "what kind of event"). Old texts say "the Ascendant directed to the Moon" although physically the Moon (promissor) is carried to the Ascendant (significator) — beware the wording. (Gansten PD ch.1; al-Bīrūnī quoted there)
- Hope-Milburn (1928) and some modern writers loosely call "1° per year added to the MC" a *primary direction*; that is a progressed-angle shortcut, not the spherical technique described here. (Hope-Milburn PHS)

## 2. Time keys (arc → years)

| Key | Rule | Notes |
|---|---|---|
| **Ptolemy** | 1° of RA = 1 year | Sepharial's worked example uses it (55½ yrs = 55°30′) |
| **Naibod** | years = arc / **0.98564733** (mean solar motion in RA, 0°59′08.33″/yr) | Most common modern default (16th-c. Naibod) |
| **True solar arc (Placidus key)** | years = the age *t* at which RA☉(JD_birth + t days) − RA☉(JD_birth) = arc | Uses the Sun's actual secondary motion in RA; individual |
| Other historic keys | Cardan, Kepler, Simmonite, Brahe variants exist | Not documented in the library — don't invent values |

Tyl's history: Naibod's mean key drifted ~1 year by age 30 for March–September births; the true solar arc solves that. (Tyl SA ch.1)
Always state the key. Ptolemy vs Naibod differ by ~1.5% (≈ 9 months at age 50).

## 3. Significators and promissors

| Authority | Significators | Promissors |
|---|---|---|
| **Ptolemy** (via Gansten) | Five "hylegiacal" points: **Asc, MC, Sun, Moon, Lot of Fortune** | Planets and their aspects |
| **Lilly** (*CA* 1659, quoted by Gansten) | Asc, Moon, Sun, MC, Lot of Fortune **plus** Saturn, Jupiter, Mars, Venus, Mercury, each for its own matters (Asc: life, body, manners; Moon: body, journeys, marriage, women; Sun: health, honor, father; MC: honor, office, profession, mother; ⊗: riches; Saturn: inheritance, buildings, fears; Jupiter: renown, children, religion; Mars: war, lawsuits, brothers; Venus: marriage, love, ornaments; Mercury: wit, trade, journeys, learning) — margin note: "it's not usual to direct but the former five" | Planets, aspects, **fixed stars** |
| al-Rijāl, Morin | All seven planets as significators (Morin: also all 12 cusps) | idem |
| **Sepharial** | Only **Sun, Moon, Asc, MC** (planets directed to each other is "contrary to acknowledged practice"; otherwise "no end to the array of arcs") | Planets (and Sun/Moon to the angles) |

**Ptolemy's sect-ordered choice of the single releaser (apheta/hyleg)** (Tetrabiblos III, Ashmand tr., quoted in Hand ND PDF pp.41–42 / printed 39–40). Aphetic places: the Asc sign from 5° above to 25° below the horizon, the 11th, 10th, 9th and 7th.
- **Day:** the Sun if in an aphetic place; else the Moon; else the planet with the most (≥ 3 of 5) dignities over the places of the Sun, the prenatal **New** Moon and the Asc; else the Asc.
- **Night:** the Moon if in an aphetic place; else the Sun; else the planet with the most dignities over the Moon, the prenatal **Full** Moon and the Lot of Fortune; else the Asc if a New Moon preceded birth, Fortune if a Full Moon did.
Hand's point: the light of the sect comes first, and the fallbacks themselves change by sect. Historically this point was directed for length of life — here it is **technique only** (see §11, §12).

Typical significations (Sepharial PDME): **MC** = honor, credit, status; **Sun** = male relatives, affinities with the MC; **Asc** = health, personal affairs, accidents, changes in surroundings; **Moon** = female relatives, affinities with the Asc.
The **promissor** contributes its nature and its natal condition (house, rulership, dignity, aspects) — e.g., Saturn in the 2nd directed to a significator brings the financial troubles its natal position "promised". (Sepharial; Gansten)

## 4. Direct vs converse

- **Classical (Ptolemy → 19th c.)**: both kinds use the *same* east-to-west rotation.
  - *Direct* ("into the following signs"): the **promissor** is carried to the significator's place; from the significator's viewpoint it moves forward in the zodiac.
  - *Converse* ("into the preceding signs"): the **significator** is carried by the same rotation to the promissor's place.
  Classical use of converse: mainly for retrograde planets, lots and some length-of-life work; Gansten finds converse valid generally. (Gansten PD ch.1, notes 9–10)
- **Modern (late 19th c. on)**: "converse" came to mean turning the sphere *backward* (as if before birth), i.e., negative arcs. Sepharial (1917) labels: increasing the MC's RA = direct; decreasing = converse — and explicitly rejects the "converse = prenatal" interpretation for his method. (Sepharial PDME ch.1)
- **Engine rule**: compute signed arcs (positive = sphere rotated forward = classical direct; negative = modern converse). Compute classical converse by swapping promissor/significator roles. Label which convention you report.

## 5. Zodiacal vs mundane; latitude

- **In zodiaco (zodiacal)**: the promissor is an **ecliptic point** — the planet's longitude, or the longitude of its aspect (λ ± 60/90/120/180) — normally taken **without latitude** (β = 0); some traditions use the planet's latitude for bodily conjunctions, and Bianchini-style rules assign latitude to aspect points. Compute α, δ from (λ, β) and direct it.
- **In mundo (mundane)**: the promissor is the **planet's actual body** (true α, δ with latitude), and aspects are measured in **house-space** (fractions of semi-arcs): mundane square = one full semi-arc (3 houses); sextile = ⅔ semi-arc (2 houses); trine = 4 houses; opposition = the corresponding position in the opposite hemisphere. (Sepharial: "only two Directions… to its longitude in the zodiac and… to its bodily place in the heavens"; he faults practitioners for treating all bodies as if at the same elevation.)
- **Significator position**: for both kinds the significator stays at its natal *mundane* place (its position in the diurnal circle relative to horizon and meridian).
- Placidean extras mentioned by Gansten: **rapt parallels**, mundane parallels (algorithms in §10); fixed stars as promissors.

## 6. Building blocks (formulas)

Notation: φ = geographic latitude (north +), ε = obliquity of date, RAMC = right ascension of MC (= sidereal time × 15), α = right ascension, δ = declination, all in degrees. `n180(x)` normalizes to (−180, 180]; `n360` to [0, 360).

```
# Ecliptic (λ, β) → equatorial (α, δ)
α = atan2( sin λ · cos ε − tan β · sin ε ,  cos λ )
δ = asin(  sin β · cos ε + cos β · sin ε · sin λ )

# Angles from RAMC
MC  = atan2( sin RAMC , cos RAMC · cos ε )
ASC = atan2( cos RAMC , −( sin RAMC · cos ε + tan φ · sin ε ) )

# Ascensional difference under a pole p (p = φ for the horizon)
AD(δ, p) = asin( tan δ · tan p )          # signed; |tan δ tan p| > 1 → circumpolar (never rises/sets)

# Semi-arcs (in RA-degrees)
DSA = 90 + AD(δ, φ)      # diurnal: time above horizon from rising to culmination
NSA = 90 − AD(δ, φ)      # nocturnal

# Oblique ascension / descension under pole p
OA_p = α − AD(δ, p)      # used for points in the EASTERN half
OD_p = α + AD(δ, p)      # used for points in the WESTERN half

# Meridian distance (signed: + = east of upper meridian, − = west)
MD   = n180( α − RAMC )
MD_I = n180( α − (RAMC + 180) )    # from the IC (lower meridian)
above horizon  ⇔  |MD| < DSA
```
Checks: a point rises when OA_φ = RAMC + 90; sets when OD_φ = RAMC − 90; culminates when α = RAMC. (Sepharial PDME ch.2, "Problems" 1–4, gives the same rules in logarithmic form.)
Sign rules (Sepharial, northern latitude): north declination above horizon → DSA = 90 + |AD|; south declination above horizon → 90 − |AD|; the signed formula above handles all cases (AD negative for south declination at north latitude).

Primary motion carries every point westward: after rotating by arc *a*, each point's MD becomes MD − a (RAMC effectively increases by *a*). So a **direct arc is the rotation needed for the promissor to reach the significator's position**.

## 7. Method A — Placidus semi-arc (mundane proportion)

Principle: Placidus defines position by the **fraction of its own semi-arc** a point has travelled. The promissor P must reach the same fraction of *its* semi-arc that the significator S occupies.

```
# S above horizon:                       # S below horizon:
f_S  = MD_S / DSA_S                      f_S  = MD_I,S / NSA_S
arc  = MD_P − DSA_P · f_S                arc  = MD_I,P − NSA_P · f_S
# (use P's semi-arc for the hemisphere where S lies; P's MD measured from the same meridian point)
```
- f ∈ [−1, +1], 0 = on the meridian. Sign convention (both cases): **positive = the point has not yet reached that meridian point**, so primary motion decreases MD and MD_I alike. Above the horizon: +1 = rising (Asc side), −1 = setting (Dsc side). Below the horizon (MD_I from the IC): +1 = just set (Dsc side, western lower quadrant), −1 = about to rise (Asc side, eastern lower quadrant).
- Positive arc = direct (classical); negative = modern converse.
- **Zodiacal Placidus**: P = (α, δ) of the ecliptic point (aspect point), S at its natal mundane position.
- **Mundane Placidus**: P = actual body; for mundane aspects, shift the target fraction by the house-space of the aspect (one semi-arc per 3 houses), switching to the other semi-arc when the target crosses the horizon.
- Sepharial (1917) attacks the semi-arc system as unreliable and "unduly complex", citing its failure to show 1914 in the Kaiser's chart. (Sepharial PDME preface) — a partisan view, but note it.

## 8. Method B — Regiomontanus (under the significator's pole)

Principle: draw the **Regiomontanus position circle** through the north and south points of the horizon and the significator; it cuts the equator at an equatorial distance **E** from the meridian; its **pole** (elevation above the equator) is p. Direct the promissor's oblique ascension under that pole.

For S in the **eastern** half (MD_S > 0):
```
k    = tan δ_S · tan φ
E    = atan2( sin MD_S , cos MD_S + k )          # 0 < E < 180; E = 90 on the horizon, 0 on the meridian
p_S  = atan( tan φ · sin E )                     # pole of the significator
OA_S = α_S − AD(δ_S, p_S)                         # identity check: OA_S = RAMC + E
arc  = OA_P(p_S) − OA_S(p_S) = [α_P − AD(δ_P, p_S)] − [α_S − AD(δ_S, p_S)]
```
For S in the **western** half: mirror it — use MD' = −MD_S (> 0), E from the same formula with MD', p_S = atan(tan φ · sin E), and oblique **descensions** (OD = α + AD under p_S); arc = OD_P − OD_S.
Derivation note: the position circle with pole p meets the equator at RAMC + E (east), and tan p = tan φ · sin E (the same relation that gives Regiomontanus house-cusp poles at E = 30°, 60°). Solving α_S − asin(tan δ_S tan p) = RAMC + E with that p gives tan E = sin MD_S / (cos MD_S + tan δ_S tan φ).

## 9. Method C — Placidus "under the pole" (Sepharial's method)

Sepharial computes the significator's pole from its **Placidian proportional distance** and then directs by oblique ascension/descension under that pole using tables of houses (accuracy he claims: ±15′ ≈ 3 months).
```
# S above horizon (MD from MC):           # S below horizon (MD_I from IC):
PD      = 90 · |MD_S| / DSA_S              PD      = 90 · |MD_I,S| / NSA_S
AD_pole = |MD_S| − PD                      AD_pole = PD − |MD_I,S|
tan p_S = sin(AD_pole) / tan δ_S           # = sin(AD_pole) · cot δ_S   (Sepharial: "log sine AD + log cotan decl = log tan pole")
arc     = OA_P(p_S) − OA_S(p_S)   (eastern S)    or   OD_P(p_S) − OD_S(p_S)   (western S)
```
- Shortcut used by Sepharial: the RAMC at which S rises (eastern) under its pole = OA_S(p_S) − 90, at which it sets (western) = OD_S(p_S) + 90; then add the arc (Ptolemy key) to that sidereal time and read a table of houses for latitude p_S to see which promissor reaches the significator.
- **Source typo warning**: in Sepharial's Kaiser Wilhelm example the printed latitude "51°30′" and ascensional difference "23°51′" are inconsistent with his own logarithms; the logs correspond to φ = 52°30′ (Berlin) and AD = 25°51′, which then reproduce his semi-arc 64°09′, proportional distance 58°35′, AD under the pole 16°50′ and Sun's pole 40°53′. Do not use the printed intermediate values as a test vector without that correction. His text also mixes ages 55½ and 53½ for the same arc.

## 10. Special cases, parallels, edge cases, test vector

**Special cases (all methods agree)**
- To the **MC**: arc = α_P − RAMC = MD_P (P east → positive). To the IC: MD_I,P.
- To the **Asc**: pole = φ; arc = OA_P(φ) − (RAMC + 90) = MD_P − DSA_P. To the Dsc: arc = OD_P(φ) − (RAMC − 90) = MD_P + DSA_P (P above the horizon).
- Methods differ only for significators **between** angles (intermediate positions).

**Mundane and rapt parallels** (Sepharial PDME ch. VI, pp.23–25; under-the-pole method, §9)
- *Mundane parallel* (two bodies equally distant from the meridian or horizon): take the significator's OA/OD under **its own pole** and its distance from the (upper or lower) meridian; find the point the same distance on the **other side** of that meridian; the arc = the difference between that point and the promissor's OA/OD under the **significator's** pole. The significator stays fixed. Worked: Moon (pole 33°53.5′, 44°02′ west of the IC, RA IC 171°19′) → target 171°19′ − 44°02′ = 127°17′; Saturn's OA under the Moon's pole 118°29′ → arc **8°48′** (Moon par. Saturn mundo).
- *Rapt parallel* (both bodies carried by the rotation to equal distances either side of the same meridian): take each body's OA/OD under **its own** pole, measure each one's distance from the meridian, and the arc = **half the difference** of those distances (equivalently, the midpoint of the two OA/ODs minus RAMC). Worked: Sun OD 292°45′ (58°34′ west of MC), Saturn OA 115°19′ under its own pole 39°40′ (124°00′ east of MC) → (124°00′ − 58°34′)/2 = **32°43′**.
- **Source check:** Sepharial's second mundane-parallel example (Sun par. Saturn 56°01′) subtracts the Sun's meridian distance (58°34′) directly from Saturn's OA, instead of the mirrored point RAMC + 58°34′ that his own rule requires; recompute rather than use 56°01′ as a test value. In the rapt example his "easier way" relabels Saturn's OA under its own pole as "under Sun's pole" (same number, 115°19′).

**Edge cases**
- |tan δ · tan φ| ≥ 1: circumpolar point; semi-arcs undefined → skip or flag (high latitudes).
- δ_S = 0 in Method C: AD_pole → 0 and tan p is 0/0; the limit is tan p_S = tan φ · (MD_S/90) (Placidus) — compare Regiomontanus tan p = tan φ · sin E.
- Promissor already past the target (negative arc): it is a modern-converse direction (or none, in strict classical direct-only practice).
- Arcs > ~100° are beyond a normal lifespan (Naibod).

**Numeric test vector** (computed with the formulas above; ε = 23.4392911°, φ = 51.5° N, RAMC = 330°)

| Quantity | Value |
|---|---|
| MC / ASC | 327.8187° (27°49′ Aquarius) / 92.7325° (2°44′ Cancer) |
| S = ecliptic 20° Aries (β 0): α, δ | 18.4660°, +7.8192° |
| P = ecliptic 10° Taurus (β 0): α, δ | 37.5912°, +14.8143° |
| S: AD, DSA, MD | 9.9414°, 99.9414°, +48.4660° (above horizon, east) |
| P: AD, DSA, MD | 19.4202°, 109.4202°, +67.5912° |
| **Placidus semi-arc arc (P to S, zodiacal conj.)** | **14.5285°** → Naibod 14.74 yr |
| Regiomontanus: E, pole, OA_S (= RAMC+E mod 360) | 41.8516°, 39.9896°, 11.8516° |
| **Regiomontanus arc** | **12.9224°** |
| Placidus under the pole: AD_pole, pole | 4.8210°, 31.4669° |
| **Placidus-under-pole arc** | **14.6312°** |
| P to MC (direct) | 67.5912° |
| P to ASC | −41.8290° (P already risen → modern converse) |

Use these to unit-test an implementation (tolerance ~0.001°).

## 11. Interpretation and practice

- **Read the radix first**: "what is not promised in the radix cannot take place at any time" (Gansten). Similar directions in different charts give different results, but a "family resemblance" follows the promissor's **nature** (Mars: heat, conflict, suddenness; Venus: love, pleasure), modified by its **house position and rulership** (which areas), **dignity/debility** (quality and quantity) and **aspects**. (Gansten PD ch.1)
- A direction to an angle simultaneously directs the promissor's opposition to the opposite angle (Moon to Asc = Moon's opposition to Dsc). (Gansten)
- Directions have "an extensive influence" and are **brought into action by transits and lunations**, "hastened and retarded" by transits and eclipses (Sepharial PDME p.47); treat the directed date as the center of a window (±3–6 months), and look for confirming transits/progressions (see `transits.md`, `progressions.md`). Sepharial's clock: primary directions = hour hand, transits = minute hand; go from the year's directions to the months when lunations aspect the radical places, then to the day a planet transits the directed or radical place (p.47).
- **"Telescopic view"** (Sepharial PDME pp.44–45): with the under-the-pole method you can set the current directed MC/Asc (and the Sun's and Moon's equivalents, treated as Ascendants under their poles) in a table of houses and count the meridian degrees to promissors still approaching — each degree ≈ one year ahead (King George V: Uranus 4° from the directed Asc in 1915 → 1919 flagged as a year of upheaval).
- **Quick poles for Sun/Moon** (p.46): interpolate between the poles of the two house cusps on either side, in proportion to the body's distance from them (accurate to ~15′ ≈ 3 months); for the Moon use the ecliptic degree with the same declination.
- **Rectification** (p.47): with a doubtful birth time, correct the MC first by averaging the times implied by several well-dated directions to the MC and Asc (Sepharial claims ~1′ accuracy); state the result as a rectified time.
- Benefic promissors (Jupiter, Venus, well-placed Sun) to significators → gains/honors in the significator's domain; malefic (Saturn, Mars) → obstacles, losses, conflicts, illnesses in that domain — state as tendencies, not certainties.
- Life-span (hyleg/alcocoden, "anaretic" directions) was a major historic use (Ptolemy; Gansten ch.9). When asked, direct the releaser chosen by the author's rules to the malefics' bodies and rays (Ptolemy: eastern-quadrant releaser met by malefics; western-quadrant releaser carried to the Descendant) and report the author's verdict: procedure, releaser rules and disagreements in `longevity.md` §2–§5.
- **Sepharial's death cases** (PDME pp.33–35, Placidus under the pole): father's death at an arc of 4°07′ (Asc opposition Uranus, Sun semisquare Mars, Sun conjunct Neptune, Asc square Sun); mother's death at 27°08′ (Sun opposition Moon, Sun semisquare Uranus, MC square Venus); an attempt on the native's life by poisoning at 36½ (Asc opposition Moon, Asc conjunct Mars) survived because the Asc, the hyleg, also reached Jupiter in Scorpio, "the physician and surgeon whose skill was instrumental in averting what at first appeared to be certain death". Bombay case: death of fever at 29°45′ (Asc opposition Sun from the 6th, Mars opposing), with Mars directed to the rapt parallel of the Moon, "undoubtedly hyleg" at the MC.
- Orb: directions are judged by exactness; practitioners treat ±1° of arc (≈1 year) as the active window, the exact arc as the peak.
- **Hellenistic variant — Valens' "releasing by degree"** (Valens V–VI, V.6, printed pp.27–29) [Trad]: when no sign-based handover of the year applies, Valens directs **every** planet by degree to the bodies and rays of the others, a retrograde planet releasing **backwards** ("upwards"); Valens says he tested it himself; the translator's note calls it "a curious variation on directive procedure". Malefics arriving at the Ascendant, Sun or Moon "bring on the end" (Valens, p.27), at the MC or the places of opportunity "inactivities and disturbing or dangerous causes"; benefics bring reputation and gains. Saturn's and Mars' degrees bring weakness, "climacterics or the death of the father or mother"; Venus's the deaths of a wife or women; Mercury's lawsuits or deaths of siblings or relatives (p.28). Topics and the fallback order are in `time-lords.md` §3.8 (fallback 4); use the arc arithmetic of §§6–9 here.

## 12. Disagreements and cautions
- **Is the technique alive?** Gansten: "one of the most powerful" methods, used by Dorotheus, Ptolemy, Māshā'allāh, Abū Ma'shar, Regiomontanus, Placidus, Morin, Lilly. Forrest: "out of vogue… Obsolete" (CS ch.7). Tyl: the complexity was a "detour"; solar arcs capture the essence more simply (SA ch.1). Present primaries as a traditional option, not the default.
- **Which method?** Placidus semi-arc vs Regiomontanus vs Placidus-under-the-pole give different arcs for intermediate significators (≈1.7° apart in the test vector ≈ 1.7 years). Sepharial rejects the semi-arc method; Gansten's preferences are discussed in his full book (not in the library; only the "Basics" chapter is). Choose, state, and keep consistent.
- **Key**: Ptolemy vs Naibod vs true solar arc — state it.
- **Birth time**: 4 minutes of birth-time error ≈ 1° ≈ 1 year. Primaries are only meaningful with a well-verified (or rectified) time.
- **Ethics**: the tradition directs for death and disease. Report such directions as the author's reading (reading policy, `../../SKILL.md`), with a ±1-year window per degree of birth-time doubt, and close with the reference-only reminder and a doctor referral.

## Sources

| Shorthand | Work | Local file |
|---|---|---|
| Gansten PD | Martin Gansten, *Primary Directions: Astrology's Old Master Technique* (Wessex 2009) — authorized extract ch.1 "The Basics: What are Primary Directions?" | `823575276-The-Basics-What-Are-Primary-Directions-Compress.txt` |
| Sepharial PDME | Sepharial (W. Gorn Old), *Primary Directions in Astrology Made Easy* (Foulsham, 1917) | `410836623-Sepharial-1920-Primary-Directions-Made-Easy.txt` |
| Tyl SA | Noel Tyl, *Solar Arcs* ch.1 (history of keys, Naibod) | `162839269-TylNoel-Solar-Arcs.txt` |
| Forrest CS | Steven Forrest, *The Changing Sky* ch.7 | `AR___OceanofPDF.com_The_Changing_Sky_-_Steven_Forrest.txt` |
| Hope-Milburn PHS | Leigh Hope Milburn, *The Progressed Horoscope Simplified* | `821435191-Leigh-Hope-Milburn-The-Progressed-Horoscope-Simplified.txt` |
| Lilly CA | William Lilly, *Christian Astrology* (1659), as quoted in Gansten | (quoted only) |
| Valens V–VI | Vettius Valens, *Anthology* Books V–VI, trans. R. Schmidt (V.6 releasing by degree; printed pages) | `526245943-13-Valens-V-VI.txt` |
| Hand ND | Robert Hand, *Night and Day: Planetary Sect in Astrology* (quotes Ptolemy, Ashmand tr., on the apheta; PDF page = printed + 2) | `589889780-Robert-Hand-Night-and-Day.txt` |
