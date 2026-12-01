# Time-Lords: Hellenistic & Persian Timing Techniques

> **Use this file when** you need to say *which* natal promises are "switched on" in a given year, month or multi-year chapter of life: annual/monthly profections and the lord of the year (with Abu Ma'shar's and Dorotheus' rules for judging it), Valens' handing over between planets, firdaria, zodiacal releasing (Spirit/Fortune), decennials, planetary periods with ascensional times, distributions (circumambulations) through the bounds, and Abu Ma'shar's integrated revolution system. Every technique is given as an exact algorithm with a worked example so results can be checked against the engine. Techniques the engine does not compute (handing over, Valens' month and day counts, the lord-of-year judgement) are marked.
> Tropical zodiac, whole-sign houses and traditional (seven-planet) rulers unless stated. Indian material (Tājika munthā/year-lord selection, daśās) is deliberately excluded.

## Contents
1. Predictive hierarchy — how the techniques fit together (incl. Rhetorius' ranking)
2. Shared inputs (sect, rulers, Chaldean order, lots, planetary years, calendars)
3. Annual profections & the lord of the year (Abu Ma'shar's tests, Dorotheus' activation, Valens' starting points, handing over)
4. Continuous, monthly & daily profections (incl. Valens' month and day); lord of the orb
5. Firdaria (fardārs)
6. Zodiacal releasing (ZR)
7. Decennials (Valens' 10 years 9 months)
8. Planetary periods + ascensional times (minor-year activation)
9. Distributions / circumambulations through the bounds
10. Abu Ma'shar's revolution system (profection + SR + time lords)
11. Synthesis workflow, weighting, pitfalls, ethics
12. Sources

---

## 1. Predictive hierarchy

| Level | Technique | Scope | Who says |
|---|---|---|---|
| 1 (universal) | Primary directions / distributions through the bounds (circumambulations) | multi-year "divisions" | Ptolemy, Rhetorius via (George TL); (Gansten APT ch.4–6) |
| 2 | ZR, decennials, firdaria | chapters of years | (Brennan HA ch.18), (Valens VI), (Dykes PN4 IV) |
| 3 (annual) | Profection → lord of the year; solar revolution (SR) | one year | (Brennan HA ch.17), (Gansten APT ch.7–8) |
| 4 | Monthly/daily profections, monthly revolutions | months/days | (Gansten APT ch.9), (Dykes PN4 IX) |
| 5 (triggers) | Transits, especially of/through time lords; stations | days–weeks | (Brennan AP), (Gansten APT ch.9) |

Rules of thumb:
- **Lower levels modify, never overturn, higher ones.** Masha'allah (quoted by Sahl, via Gansten APT ch.7): the lord of the division is the shepherd, the lord of the year a hired hand — a strong shepherd protects the flock whatever the hireling does. [Trad]
- George TL: circumambulations set the overall character; zodiacal releasing, decennials, profections, periods-and-ascensions and SRs investigate particular years/topics but "cannot contradict" the higher lord; transits sit near the bottom.
- **Transits matter mainly when a time lord is involved** — Dorotheus-attributed and Anubio-attributed transit texts say to examine only the ingresses of the time lords (Brennan HA ch.17; Brennan AP).
- **A transit cannot override the time lord** (Valens VI.5, Schmidt pp.74–75): ingresses are strong ("taut") only on the prospering places while the planet is a time lord, or when they hit the time lords by body, square or opposition. Even a stronger transiting planet "yields to the laws of the life-period". A time lord goes "slack" once its period ends. [Trad]
- **Nothing manifests that the nativity does not promise** (SRB; Brennan AP: "whatever a planet promises... is delivered when it is activated"; George AAS p.216: SR conditions are temporary and do not supersede the natal indications).
- **Scale every period to the natal "support"** (Valens IV.16). In a strong nativity, malefic periods bring trouble and fear but the overall standing survives. In a weak one, benefic periods deliver little and malefic ones do little extra harm: "the particular cannot change the universal". Size the reading of any period to the natal promise.
- **When a natal promise fires (Valens V.1) [Trad]:** a natal indication activates when the planets that make it **hand over to each other as time lords**, fully when the general (long-period) and yearly lords agree; a harsh one backed by benefic support arrives in a milder, substitute form (`hellenistic-traditional.md` §11). In the year the transiting ascending node enters a sign, Valens says it disables time lords there until they leave (V.2; `hellenistic-traditional.md` §5).
- **Life-thirds by triplicity lords:** the Dorothean two-period scheme for the sect light and Bonatti's 30-year Ascendant thirds are in `hellenistic-traditional.md` §7 (do not use the popular "third lord = last third of life").
- Multiple independent techniques pointing to the same planet/sign = high confidence; one technique alone = low confidence (Gansten APT ch.5 "the more ways a signification is activated, the more certain").

### 1.1 A Hellenistic ranking of methods (Rhetorius, CCAG VIII.1, quoted in Valens V–VI, Schmidt preface pp.ii–iii)
The only explicit ancient hierarchy in the library. Apply it top-down; lower items refine higher ones:
1. Circumambulations (directions) of Sun, Moon, ASC, MC and Fortune, by Ptolemaic degree and by ascensions. Each year, note the bound each releaser is in and the planets (and 1st–2nd magnitude fixed stars) it contacts (§9).
2. Planetary periods (perfect/middle/least years, also their halves and thirds) and their contacts (§8).
3. Distributions of Fortune and Spirit (cf. §6).
4. Handing over (§3.8).
5. Lord of the year and the ASC of the year (Dorotheus): its phase, position, witnesses, and natal state (§3.4–3.6).
6. The year's ingresses (transits).
For a topic, start from its lot: Lot of Father for the father, Lot of Mother for the mother.

---

## 2. Shared inputs

### 2.1 Sect (day/night)
- Diurnal = Sun above the horizon (above the ASC–DSC axis) at birth; nocturnal otherwise (Hand N&D; Brennan HA).
- Edge case: Sun within a few degrees of the horizon. Brennan treats George Lucas (Sun a few degrees *below* the ASC, about to rise) as diurnal by judgment (Brennan HA ch.18 fn.19). Flag such charts and show both results.
- Sect drives: firdaria sequence, lot formulas, decennial releaser, benefic/malefic of sect in ZR quality.

### 2.2 Traditional domicile rulers
Aries/Scorpio–Mars; Taurus/Libra–Venus; Gemini/Virgo–Mercury; Cancer–Moon; Leo–Sun; Sagittarius/Pisces–Jupiter; Capricorn/Aquarius–Saturn. All sources in this file use these; none uses outer-planet rulers for time lords (AP-docx lists the traditional set explicitly).

### 2.3 Chaldean order (descending)
Saturn → Jupiter → Mars → Sun → Venus → Mercury → Moon → (Saturn…). Used for firdaria sub-periods and lord-of-the-orb sequence.

### 2.4 Lots used here (whole-sign placement is what matters for ZR)

| Lot | Day formula | Night formula |
|---|---|---|
| Fortune | ASC + Moon − Sun | ASC + Sun − Moon |
| Spirit | ASC + Sun − Moon | ASC + Moon − Sun |

(Paulus via Sadalsuud ZR; Brennan HA.) Normalise to 0–360°. Fortune ↔ Moon/body/circumstances; Spirit ↔ Sun/mind/action/career (Valens IV.4 via Brennan HA).

### 2.5 Planetary years (verify-checked)

| Planet | Minor (least) | Mean | Greater | Firdaria |
|---|---|---|---|---|
| Saturn | 30 | 43.5 | 57 | 11 |
| Jupiter | 12 | 45.5 | 79 | 12 |
| Mars | 15 | 40.5 | 66 | 7 |
| Sun | 19 | 69.5 | 120 | 10 |
| Venus | 8 | 45 | 82 | 8 |
| Mercury | 20 | 48 | 76 | 13 |
| Moon | 25 | 66.5 | 108 | 9 |
| N. Node / S. Node | — | — | — | 3 / 2 |

- Minor years: Valens IV (Schmidt intro, Hand), George TL, Crane PG, Brennan HA — all agree; **sum = 129**. Minor years derive from synodic return cycles; the Sun's 19 from the Metonic cycle; the Moon's 25 from phase-calendar recurrence (George TL).
- George TL's article table OCR shows Saturn mean "43.3"; the arithmetic mean of 30 and 57 is 43.5 — treat 43.3 as an OCR/typo error.
- Greater years = total degrees of each planet's Egyptian bounds (George TL; Hand in Valens II).

### 2.6 Calendar conventions (critical for code)

| Technique | Ancient unit | Modern software common choice |
|---|---|---|
| ZR | **360-day year, 30-day month** (Valens IV.9–10; Brennan HA) | some programs use 365.25 — must be an option |
| Decennials | 360-day year (Valens VI.6 converts elapsed calendar years by adding 5¼ days per year) | varies |
| Firdaria | Abu Ma'shar states sub-periods in 30-day months (Dykes PN4 §12) | Solar Fire uses ~365.25-day years (Firdaria SF dates) |
| Profections | the birthday/SR (Brennan HA; Abu Ma'shar uses the SR moment) | birthday |

Always state which convention a printed date uses.

---

## 3. Annual profections & the lord of the year

### 3.1 Algorithm (whole-sign, from the ASC)
```
inputs: natal ASC sign index a (0=Aries..11=Pisces); age A in completed years
profected_sign  = (a + A) mod 12
profected_house = (A mod 12) + 1            # whole-sign house from ASC
lord_of_year    = domicile_ruler(profected_sign)
period          = from the A-th birthday (or exact SR) to the next
```
- Ages 0, 12, 24, 36, 48, 60, 72, 84, 96 → 1st house; 1, 13, 25… → 2nd; 11, 23, 35, 47… → 12th (Brennan HA; Brennan AP).
- Year 1 of life (age 0) = rising sign; the profection moves one sign per year in zodiacal order (Brennan AP).
- Start point: Hellenistic/modern practice uses the birthday; Abu Ma'shar and Gansten use the moment of the SR (they coincide within ~1 day).

### 3.2 Quadrant-house complication (Abu Ma'shar, via Dykes PN4 §6)
Profections are sign-based. If you also use quadrant cusps:

| Cusp situation | Profect from | Direct from |
|---|---|---|
| Cusp on its own sign | that sign | cusp |
| Cusp falls in the next sign (no doubling) | **both** signs | cusp |
| Two cusps on one sign | only the sign holding the cusps | each cusp |

Dykes notes this is not fully worked out by Abu Ma'shar; default to whole-sign.

"30° increments" (equal-house profection from the exact ASC degree) is reported but not standardized; Abu Ma'shar does not actually use it (Dykes PN4 §6).

### 3.3 Who is lord of the year? — variants (flag to user when they disagree)

| School | Rule |
|---|---|
| Majority (Dorotheus, Ptolemy, Paulus, Abu Ma'shar, Gansten) | domicile ruler of the profected sign |
| Valens (IV.11) | a **natal planet in** the profected sign takes over; if empty, the ruler; if empty but a planet is **transiting** it at the SR, that planet (Brennan HA ch.17 fn.10). Valens V.7 refines the empty case: count the same years **from the empty sign's lord** and read the planet that count reaches (§3.8) |
| Brennan (HA ch.17, after ~10 yrs testing Valens) | **both** the ruler and any planets in the sign are activated |
| Abu Ma'shar (Dykes PN4 §5) | a planet actually in the sign may act "like" the lord of the year (location > rulership) |
| Gansten APT ch.7 | ruler is the most consistent indicator; natal planets in the sign "often have a say"; planets only there at the SR have little effect unless configured with the ruler |
| Luminary as lord (Abu Ma'shar II.13–14, II.22 via Dykes) | use proxies: distributor, lord of directed releaser, planet in Leo/Cancer (root or SR), planet the luminary next applies to in the same sign (Moon: lord of her sign if void) |

Dykes' practical suggestion: keep the luminary as lord for condition/rulership, but track transits of the planet closely conjoined to it in the SR.

### 3.4 Interpretation checklist
1. **Topic of the profected house** (Brennan HA examples: 2nd → inheritance at 25; 3rd → sibling's death; 5th → child; 7th → met spouse; 10th → career peak; 12th → imprisonment). Abu Ma'shar/Dykes: if the sign is empty, de-emphasise the house topic (except angles) and emphasise the lord and its location.
2. **Natal condition of the lord of the year** decides *how the year goes*: sect, dignity, angularity, configuration with benefics/malefics, under beams, aversion (Brennan AP: Coppola's Venus vs Saturn years; Brennan HA: Dr Dre Moon bonified by Venus; RFK Moon overcome by Mars contrary to sect).
3. **House the lord occupies natally** adds the second topic (Lisa Marie Presley: 2nd-house year, ruler Mercury in 8th → inheritance; Brennan HA).
4. **Natal planets in the profected sign** (Valens/Brennan) — benefic of sect = easy; malefic contrary to sect = hard (Charlie Sheen, Saturn in 10th, night chart).
5. **Real-time condition at the SR**: Abu Ma'shar compares natal vs SR state of the lord (better at SR → temporary improvement; worse → temporary deterioration) (Gansten APT ch.5). Its SR house shows where it acts; angular = effective, cadent (esp. 6th/12th) = weak (Gansten APT ch.5).
6. **Natal planets in the sign = fundamental/long-running themes; SR planets in it = incidental to this year** (Dykes PN4 §5).
7. **Lots in the profected sign** (Obert LFS, `lots.md` §9): the year the profection reaches a lot's sign makes that lot's topic important; Valens and Lilly also profect Fortune itself, and Abu Maʿshar/Bonatti direct or profect the **Pars Hyleg** (general themes only, never length of life; `lots.md` §6, §9).
8. **Phrase for the native's age.** The same lord or pair falls at very different ages. For a child, Valens gives the effects to the parents (or a master), or only to what a child can undergo, until the native reaches "the acme" (Valens IV.16). Solar Fire's firdaria report words the same sub-period differently at age 5 (parents, school) and at 49 (caring for ageing parents) (Firdaria SF pp.1–3). Never read an adult event (marriage, career) literally for a child.

### 3.5 Judging the lord of the year: Abu Ma'shar's tests (Dykes PN4 II.3–II.6) [Trad]
Not computed by the engine. Judge it by hand from the natal `chart` and the SR (`return`) output. Judge the lord "in the two times": root (natal) and revolution (SR). Good condition means direct, eastern and out of the beams, in its own sect, in a sign where it has dignity, aspected by fortunes, and in a good house from the natal ASC, the sign of the year and the SR ASC.

| Root | SR | Year (II.3,5–8) |
|---|---|---|
| good | good | the lord's promises are delivered: assets, rank, property, children, according to its nature and houses |
| good | bad (Rx, combust, exile, western, infortunes) | weakening; less of everything promised |
| bad | good | some improvement and revival |
| bad | bad | difficulty concentrated in its significations |

**Reception, place, visibility**
- Good in both times, well placed and **received** → gains and power. The same but **unreceived** → comes to the brink of gain, then it slips (II.3,10–11). Bad in both times but received → small gains from humble sources (II.3,12).
- **In its own domicile or exaltation** → acts for itself and is praised. **In an alien sign but received** → handles the matter on someone else's behalf (trustee, manager) and is praised. **Alien and unreceived** → the same work, but blamed or accused; worse with a harmful Mars aspect. Retrograde worsens it (II.6,1–3).
- **Who knows about it** (II.3,13–18): an afflicted lord on an SR angle → the trouble is public. Not angular but aspecting the ASC → only family and close friends know. In the places averse to the ASC (2, 6, 8, 12) → hidden. A planet aspecting it from an angle → it comes out later. If the lord applies to that angular planet, the native discloses it.
- In the SR houses averse to the SR ASC (2, 6, 8, 12) and badly placed → idleness, little benefit. Eastern, received or in its own house there → fine but under-occupied (II.6,22–24).
- **Same house both times** (its natal house = its house counted from the sign of the year or from the SR ASC), in similar condition → "firmer" results. Otherwise blend the two houses (II.6,25–26).
- An infortune lord in good condition does no harm by trine or sextile and may signify good. A fortune in bad condition is weakened, and when afflicted it takes on the afflicter's harm (II.4,1–5).

**How strongly is a promise delivered?** (II.5,70–74)

| Promised in | Result |
|---|---|
| root and SR | complete, abundant |
| both, root stronger / equal / SR stronger | above average / middling / below average |
| SR only | weak: an impulse that is not completed; lasts only that year |

A planet that aspects the lord of the year shows its result when it later rules a month or day of the year (II.5,75).

**House template: Saturn as model lord of the year** (II.6). Abu Ma'shar says to apply it analogously to every planet. Health and confinement items are softened here.

| Lord's house (in both times) | own sign / received | alien and unreceived, or Rx |
|---|---|---|
| an angle of the natal chart, terminal sign or SR (MC strongest) | land, building, property management | does the same for others and is blamed; harm if Mars afflicts |
| 11th / 5th | friends, guarantees, long-term investments; praised | worry over children or siblings, shortfalls; property loss if Rx |
| 3rd / 9th | work for future reward, purposeful travel, relatives and foreigners | gossip about beliefs, trouble abroad, family friction |
| 2nd | finances set right (if alien but received: gains from an unexpected direction) | assets and crops spoiled |
| 8th | benefit through the dead or an inheritance | assets squandered; worry over forebears |
| 6th | minor complaints that respond to treatment | chronic complaints (refer to professionals) |
| 12th | enemies placated, praise — but little productive work | hardship from enemies, constraint |

For the George/Hephaistio SR test of the lord of the year (can it witness the profected house and its own natal place?), see `returns.md` §15.

### 3.6 Profections + transits (Brennan AP; Brennan HA citing Hephaestio II.27; Dorotheus CA IV.1)
Weight these transits up in the profection year:
1. Transits **to** the natal lord of the year.
2. Transits **by** the lord of the year to natal points.
3. Transits **through** the profected sign (esp. ingresses of malefics/benefics; whole-sign).
Hellenistic transits are sign-based: begin at ingress into the relevant sign, peak near exact degree, end at final egress (Brennan HA: Saturn return spans the whole sign). Gansten APT ch.9 adds: **stations** of the lord of the year (or of planets configured with it) are disproportionately frequent at event times.

**Dorotheus' activation rules** (Dorotheus CA IV.1 and IV.4,6, as reconstructed by Dykes, intro pp.50–56) [Trad]. In *Carmen* the SR is essentially a set of transits to the nativity.
1. **Protect the sign of the year.** It is "vulnerable". Best: a luminary (probably the sect light) trines it at the SR. Failing that: the lord of the year in one of its own dignities. If the lord is in its "enemy's" house (detriment or fall) → an unstable year. Transits from the sign **opposite** the sign of the year harm it, according to the transiting planet's nature.
2. **A natal planet in the sign of the year needs a transit to switch it on.** (a) *Self-activation*: at the SR the same planet is in, or aspects, its natal sign. Quality ranking: **trine > overcoming (superior) square > overcome (inferior) square > opposition**; aversion = no self-activation. (b) *Activation by another planet* by body or major aspect: the transiting planet acts in its own nature on the natal planet's topics. Example: transiting Saturn on natal Mercury in the sign of the year → Saturnine worry over Mercurial matters; a trine is milder than a square.
3. The **natal angles** are the most important signs of the year; watch transits to them by conjunction or major aspect.
4. Condition of the lord of the year: eastern, out of the rays, direct and fast → constructive and sooner. Western, under the rays, retrograde and slow → corrupted or delayed. Always measured against the natal promise.
5. Dykes' suggested transit priority (intro pp.55–56): (i) at the SR, transits to the sign of the year and to natal planets in it; (ii) to the natal position of the lord of the year; (iii) the SR position of the lord of the year itself; (iv) any planet to any natal planet, including itself, especially by body or opposition; (v) ongoing transits through the year to the sign of the year and to the natal lord, and transits by the lord.

### 3.7 Valens' advanced profections: starting points, topics, "process"
- Profect from **any** point for its topic: start point = context, end point = outcome (e.g. profect the 7th for marriage) (Brennan HA; Valens IV.11–12, IV.16).
- Valens' three primary starting points for the year: **sect light, ASC, luminary contrary to sect** (Valens V.7 via Brennan HA). Valens V.7: the most active is the Sun by day or the Moon by night, especially if angular, then the ASC. IV.27 (a "Hermetic" variant): use the Sun if angular by day (the Moon by night); otherwise the ASC; Fortune if it is angular and the lights are not. Brennan: when the ASC profection is silent, the sect-light profection often shows it.
- Abu Ma'shar also profects the Lot of Fortune and other significators (Dykes PN4 §9). Every point profects at the same rate, so each has its own "sign of the year"; beginners should stick to the ASC (Dykes PN4 intro p.34).
- **Topic → starting point** (Valens IV.11, end). For profecting or handing over the years:

| Start from | For questions of |
|---|---|
| ASC | life, body, mental activity |
| Sun | reputation, privilege, father, superiors |
| Moon | bodily risks and ailments (frame as health care) |
| MC | action, livelihood, skills |
| Lot of Fortune | good fortune, acquisition |
| DSC | endings, charges, vexations (frame as legal or closure matters) |
| IC | foundations, buildings, hidden matters |
| Venus | wife/partner, women, intimacy |
| Mars | military and public affairs |
| Saturn | dismantling, acquisition, hidden ailments, paternal inheritance |
| Jupiter | reputation, friendship, alliances, acquisition |
| Mercury | community, subordinates, gifts and receipts, writings |
| house of the topic (7th for marriage, 5th for children…) | that topic (IV.16) |
| Lot of Father / Lot of Mother | the parents (Rhetorius, §1.1) |

- **Profection "process"** (Dykes PN4 intro p.34; Abu Ma'shar VI.4,32–33). The year reaches a sign holding a planet that does not rule it: the planet delivers only part of its result that year. It **completes** when the profection reaches a sign the planet rules. Abu Ma'shar's example: Moon in Taurus → completes when the year reaches Cancer. Dykes generalises: an activated sign starts a process that culminates when the profection reaches the sign holding that sign's lord (Fortune in Sagittarius at age 24 → culminates at 26, when the year reaches natal Jupiter's sign). Years to culmination = signs counted from the sign to the lord's natal sign. Use it as a timing heuristic; short distances are easier to see.

### 3.8 Valens' handing over (paradosis) of the year [Trad]
This is a separate system from ZR and from the ASC-only profection. Every natal point is profected at once, and a point "hands over" the year to whatever occupies the sign it reaches (Valens IV.11–25; V.6–7). **Not computed by the engine**: its `profection` command covers only the ASC. Compute by hand from natal sign positions.

**Counting.** Valens speaks of the *N*-th year of life (N = completed age A + 1). He casts out 12s and counts the remainder **inclusively** (the giver's own sign = 1). This equals an offset of A mod 12 signs, the same as an ordinary profection (Hand's note, Valens V–VI p.24).
```
points: 7 planets, ASC, MC (and IC, DSC), Fortune, Spirit, Eros, Necessity  — natal sign index of each
k = A mod 12                              # A = completed years
for each giver G:
    target = (sign[G] + k) mod 12
    if target holds natal points R (R != G): emit G -> R          # "G hands over to R"
    elif G in {Sun, Moon, ASC}: empty-sign rule (below)
weigh all emitted pairs together (below)
```
Valens' own check (IV.11). Sun and Mercury in Aquarius; Moon in Scorpio; Saturn in Cancer; Jupiter in Libra; Venus in Capricorn; Mars and ASC in Virgo. "35th year" (A = 34, k = 10): **ASC and Mars → Saturn** (Cancer), **Moon → Mars** (Virgo), **Venus → Moon** (Scorpio). All three handovers are active that year.

**Empty sign or no handover: Valens' fallbacks**, in order:
1. **From Sun, Moon or ASC onto an empty sign**: count the same number of years **from the domicile lord of that empty sign**, and read the natal or transiting planet that count reaches. If the count from that lord also lands on an empty sign, use the lords of the places (V.7, p.47). A planet that transits into the empty sign later in the year takes the time over from then (IV.11; V.7). Schmidt and Hand note that Book IV is ambiguous about whether the lord itself becomes the time lord; V.7 profects *from* it.
2. **Multiples ("canon")** (V.6, pp.24–26; Pingree's reconstructed table p.49). A pair r signs apart (inclusive) is also active in years that are multiples of r: 2 apart in years 2, 4, 6, 8…; 3 apart in 3, 6, 9…; and so on. First use the remainder after casting out 12s (year 20 → look for an 8-apart pair). Only if there is none, use its factors: year 20 → 4s, then 2s; year 27 → 3 and 9; years 19 and 21 → 7, the "diameter" (19 − 12 = 7; 21 = 3 × 7); year 24 → 3.
3. **Years 13, 25, 37** (remainder 1) return to the giver's own sign. A planet there hands over to planets in the **next** sign; it hands the year to itself only as a last resort (V.6, p.26).
4. **Releasing by degree** (V.6, pp.27–29). If no sign-based handover exists, direct *every* planet by degree (by ascensions, like a circumambulation) to the bodies and rays of the others. A retrograde planet releases backwards. Malefics reaching the ASC, Sun or Moon mark crisis periods; reaching the MC or "places of opportunity", stalls and disturbance. Benefics bring reputation and gains. Topics follow the planet: Saturn/Mars → health of self or parents, enmity of superiors; Venus → women, censure; Mercury → lawsuits, documents; Jupiter → reputation, inheritance, children, advancement (p.28). Arithmetic as in §9 and `primary-directions.md`.
5. If everything fails, the first-year releasing stands until another handover concurs (V.7).

**Judging the year**
- **Count them.** When several handovers occur, compare benefic and malefic ones and "assign the prize" to the majority; if they are equal, the year is irregular and mixed. If the Sun, Moon and ASC releasings disagree → a diverse year (IV.11, IV.16). Malefics ruling the year while the three releasings are benefic → an effective, notable year after disputes and worry (IV.11).
- **Direction matters.** Giver = the matter, receiver = the form it takes, so **A → B ≠ B → A** (Hand, Valens IV intro; IV.17 commentary). Better a malefic handing to a benefic than the reverse (IV.16). Ranking: benefic → benefic best, malefic → malefic worst (V.7).
- **Places** (IV.11; V.7). From pivot to pivot, or between "prospering" places (ASC, MC, 11th, 5th, Fortune, Spirit, Eros, Necessity) → effective. 9th, 3rd, DSC, IC → middling. Other places are weak unless planets occupy or witness them. Benefics giving or taking from pivots, exaltations or prospering places → great good; from succedents → middling; from cadents → weaker. Malefics angular → worst; succedent → middling and later; cadent → lesser. Oppositions ("diameters") are full of upset. A malefic in the superior (overcoming) position taking from the planet it overcomes is worst; a trine softens it (V.7, pp.47–48). Read each house together with its opposite, and check the sign of the giver's and receiver's lords (IV.12).
- **Dignity** (IV.13). Exaltation → exaltation, or domicile ↔ exaltation, with the lords there and benefics witnessing → "most active and glorious". Fall → fall → middling, irregular. Saturn or Mars handing over well placed from their own domicile, exaltation or a prospering place → great activity: Saturn → land, inheritance, revenue; Mars → leadership. Malefics handing over improperly from *others'* domiciles or exaltations "throw down from heights or from quadrupeds", with wounds, bloodshed, dangerous diseases, fires or shipwrecks; in a well-supported nativity only a dip in livelihood or reputation. Planets of the chart's sect are more effective for good.
- **2nd and 8th** (IV.12): Valens' "idle places pertaining to death". A handover involving them → benefit "on the occasion of fatality"; with benefics present → great benefits (legacies). With malefics → contentions over legacies, "the year will be full of danger"; malefics alone (or with the Sun, Moon or Mercury) → accusations of murder or dangerous undertakings; with Venus testifying → trouble over poisons or arrest as plotters; Saturn's places tied to death and legacy, handing over to Jupiter → inheritance.
- **Taut vs slack** (V.7; IV.11): givers or receivers rising or stationing act strongly; setting or retrograde ones act weakly. A setting benefic gives "only appearances".
- **Recurrence.** The same handover returns every 12 years but not with the same effect. Compare the year's revolution and transits: if they repeat the natal figure, the effect is constant (IV.11). Transiting planets reaching the givers, receivers or pivots add their own nature.
- **Scale by natal support** (IV.16, §1). Phrase by age (§3.4 item 7).

**Delineations by pair** (Valens IV.17–25, condensed; Schmidt trans.). Valens' own death, illness and violence lines are kept (in *italics*); report them as his reading, scaled by natal support (IV.16) and softened when benefics witness (V.1 mitigation, `hellenistic-traditional.md` §11), and close health or death answers with the doctor referral.

| Giver | → receiver: year tone |
|---|---|
| Sun | →Saturn: hindrances, friction with superiors, elders or father, upheaval; *diseases or eye trouble, attacks by subordinates, the death of the father or a father-figure* (IV.17) · →Jupiter: brilliant: honours, offices, alliances with superiors, gifts, conception, marriage for the unmarried · →Mars: *unhealthy and precarious: danger for the father*, losses, quarrels, exile, *cuts and bloodshed* (IV.17) · →Venus: pleasing: friendships, gifts, marriage, children, purchases · →Mercury: effective, good for give-and-take; with malefic witnesses, lawsuits and paperwork worries · →Moon: practical: help from men and women, marriages, benefits from abroad · →self: acclaim, alliances with superiors (weaker by night) |
| Moon | →self: unsettled; friction with superiors and family, income fluctuates; *with a malefic regarding, bodily weakness and sudden dangers* (IV.18) · →Sun: heavy expenses, hopes unmet; the established travel for business · →Saturn: suspense: *weakness or death of the mother if she is still alive*, change of residence, activity cools, *bodily dangers*, worse when the Moon is waning · →Jupiter: acquisition, help from superiors, reputation, gifts from women, marriage or children · →Mars: difficult: *dangers and weaknesses, bloodshed, falls or fire, deaths of females or separations*, confinements, family unsettled · →Venus: on target: reputation, alliances, marriages; family jealousies if afflicted · →Mercury: effective with women and alliances; with malefics, disputes over money or writings |
| ASC | →Saturn (worst by night) or Mars (worst by day): "the worst time": *bodily dangers*, fears, troublesome accusations, *falls or injuries* · →Jupiter: brilliant: acquisition, rank, rescue from trouble · →Venus: amorous, alliances, purchases, relief · →Sun: favour of superiors, advancement · →Moon: steady, travels, help from women · →Mercury: profitable; disputes if malefics regard. Planets handing to the ASC act the same, according to their natal state (IV.19) |
| Saturn | →self: vexation, inactivity, hindered applications · →Sun: *danger or death of the father if weakness is already present in him*, suspense, penalties, recurring ailments · →Moon: *danger to the mother* (or women), separations, *bodily weakness, unexpected ailments* · →Mars: "the worst and most dangerous year": *weakness, deaths and troubles from one's own*, betrayals, family strife, *the death of the father or older persons* · →Jupiter: good: inheritances or legacies, help from elders, property and building · →Venus: separations, trouble with women, unstable intimacy; *some behold deaths*, trials of drugs, weakness and fevers · →Mercury: disputes over old matters, money or documents; *deaths of relatives*; studious, inquisitive (IV.20) |
| Jupiter | →self: gifts from friends, matters accomplished, children · →Sun: honours, offices, public favour · →Saturn: moves, unstable partnerships, *the deaths of some*, things finished late · →Mars: harmful: slanders, betrayals, enmity of superiors, *dangers, precarious illnesses, crises or deaths of one's own*, expenses (for public or military natives: advancement amid fear) (IV.21) · →Venus: acquisition, benefit through women, marriage, conception · →Mercury: profitable commerce, speech, writing, partnerships with superiors · →Moon: accomplishment, offices, deliverance from difficulty, children |
| Mars | →self: troublesome by day, fine by night (especially in prospering signs) · →Sun: *danger of the father* (or a father-figure), *precarious diseases, danger from fire, falls or animals, bloodshed and blows*, jealousy, hard travel · →Moon: perilous: lawsuits, fears, *danger for the mother or women, weakness, bloodshed or falls, fire and shipwreck*, eye injuries (worse by day with a waxing Moon); *for women: bodily dangers, bloodshed and abortion* · →Saturn: "the worst": lawsuits, losses, *dangers and deaths and destruction of their own, violent affairs, raids of robbers, sudden dangers* · →Jupiter: fine: help from superiors, hopes fulfilled, promotion · →Venus: separations, unsettled family, *the death of the mother* (or of women), transient affairs, exposure (IV.22) · →Mercury: disturbance: losses through papers or money, contention |
| Venus | →self (well placed): friendships, gifts, marriage, good will of family · →Sun: reputation, acquisition, marriage, father's favour · →Moon: display and gains, but envy and rivalry; gains incomplete · →Saturn: suspense: separations, quarrels, trouble from women or elders · →Jupiter: acquisition, favour of superiors, offices, marriage, conception · →Mars: fights with women, separations, *bloodshed, ruin, death of women or the mother*, scandal (IV.23) · →Mercury: commerce, friendships, education, wedlock |
| Mercury | →self: shrewd, persuasive, effective in speech and calculation · →Sun: alliances with superiors, requests granted after delays · →Moon: effective; with malefics, judgments or threats from superiors · →Saturn: trouble and danger: losses over writings or loans, *weakness, wasting and disease, trials of drugs, the deaths of siblings and children* (IV.24) · →Jupiter: effective and successful, but crowd scandals and untimely expenses · →Mars: not good: enmities, judgments, losses, betrayals · →Venus: good for give-and-take, purchases, love, education |
| Lots (IV.25) | Fortune: in prospering places with benefics → advancement, fulfilled expectations, *benefits arising from deaths*; cadent or afflicted → transitory results. Spirit: plans resolved, good counsel, alliances. Eros: desires turned to good aims (education, arts). Necessity: alliances with superiors, *destructions or deaths of enemies*; with malefics → lawsuits and expense |

### 3.9 Worked example (hypothetical chart used throughout this file)
Born 1990-03-15, day chart, ASC 10° Gemini, Sun 24° Pisces (10th WS), Moon 5° Leo (3rd), Mercury 8° Pisces, Venus 20° Aquarius (9th), Mars 15° Capricorn (8th), Jupiter 1° Cancer (2nd), Saturn 22° Capricorn (8th). *(Illustrative positions, not an ephemeris.)*
- Age 35 (2025-03-15 → 2026-03-15): (Gemini + 35) mod 12 = Gemini + 11 → **Taurus, 12th house**, lord of year **Venus** (natal 9th, in Saturn's sign Aquarius; day chart → Venus is the benefic contrary to sect, so milder benefit). No natal planet in Taurus → per Dykes, de-emphasise 12th topics, emphasise Venus/9th-house matters (travel, study, beliefs) handled in a 12th-house atmosphere of withdrawal.
- Age 36 (from 2026-03-15): Gemini → 1st house, Mercury lord of year (natal 10th with the Sun).
- **Handing over at age 35** (§3.8, k = 11, i.e. one sign back): Sun and Mercury (Pisces) → **Venus** (Aquarius); Moon (Leo) → **Jupiter** (Cancer); Venus (Aquarius) → **Mars and Saturn** (Capricorn); Jupiter (Cancer) → ASC (Gemini). Mars and Saturn → Sagittarius: empty. The ASC → Taurus is empty, so count 11 from Taurus' lord Venus → Capricorn: again Mars and Saturn. Tally: four handovers to or from benefics against two Venus → malefic ones, so the "prize" goes to the benefics. The sect-light releasing (Sun → Venus) is pleasing. The repeated Venus → Saturn/Mars marks strain in relationships or with women, consistent with a Venus lord-of-year in a 12th-house year.

---

## 4. Continuous, monthly & daily profections; lord of the orb

### 4.1 Continuous annual profection = 'greater condition' (ʿUmar al-Ṭabarī; Abu Ma'shar IX) (Gansten APT ch.9)
```
start  = profected ASC degree at the birthday  (natal ASC longitude + 30°·A)
rate   = 30°/year = 2°30'/month ≈ 1° per 12.175 days (Abu Ma'shar 12;10,30 days)
point(t) = start + 30° · (days_since_birthday / 365.25)
```
When the point meets the **body or aspect ray** of a planet (natal or SR), that planet becomes chronocrator until the next encounter; if no planet/ray in the bound, the bound lord rules (Abu Ma'shar); Kūshyār uses the sign lord until the first encounter. Kūshyār: natal planets dominate only if also angular in the SR; two or more SR indications can trump a natal one.
Example (Gansten, native H): ASC profected to 14°54' Sag; 219 days into the year → 219/12.175 ≈ 18° → ~2°54' Capricorn.

### 4.2 'Lesser condition' (Gansten APT ch.9)
Start at the **SR ascendant**; move 360°/year = **0°59'08" per day** (mean Sun). Alternative: keep the SR's Sun–ASC distance constant and add it to the transiting Sun. Same as the "progressed SR Ascendant" of the Solar Return Book (SRB uses 0°59'10.7"/day = 360/365; the 360/365.2422 value is the astronomically correct mean rate).

### 4.3 Monthly profections — conventions (flag which you use)

| Convention | Month length | Sequence | Source |
|---|---|---|---|
| Ptolemy | **28 days** (13 per year → continuous with annual cycle; no sign skipped) | month 1 = sign of the year, then +1 sign per 28 days | Gansten APT ch.9 (argues the 28 is 365.25/13, not lunar) |
| Abu Ma'shar | **solar month**: month *k* begins when the transiting Sun reaches the natal Sun's degree in the *k*-th sign after it | month 1 = sign of the year (= SR); then +1 sign per solar month; restart next SR | Dykes PN4 §9; Gansten APT ch.9 |
| Paulus / modern | 12 equal months (~30.44 d) or calendar months counted from the birthday | +1 sign per month | Gansten; AP-docx (modern calendar-month version); George AAS p.215. **Engine `profection` uses this (12 equal parts)** |
| **Valens IV.28** (sect-dependent arc) | continuous | by **day**: take the arc from the transiting Sun to the natal Sun and count it from the sign of the year; by **night**: the arc from the transiting Moon to the natal Moon, from the sign of the year | Valens IV.28. Not in the engine |
| **Valens V.4** ("prospering month") | transit-defined | preferred: the months when the **transiting Sun passes through the year's activated signs** (the profected or handover signs) **or their squares and opposition**. Mars, Venus, Mercury and the Moon ingressing there do the same. An ingress there **together with a phase** (station, heliacal rising or setting) → completion or innovation; a mere pass-through → no completion | Valens V.4, pp.11–12. Not in the engine |

- Valens IV.28 algorithm, as read here: `month_sign = sign_of_year + whole_signs((λ_natal − λ_transit) mod 360)`, using the lot convention "from A to B, equal from C" = C + (B − A). Valens gives no worked example, so the direction of the arc and degree-vs-sign counting are interpretations; state them. Under this reading the day version steps **backwards** one sign per solar month. The night version (Moon) changes sign every ~2½ days.
- Valens V.4 also reports two others' methods: (a) a lot from the transiting Sun to the natal Moon (night) or from the transiting Moon to the natal Sun (day), projected from the ASC (Hand: probably the ASC of the antigenesis, see `returns.md` §18.5); (b) the month in which the Moon regains its natal elongation from the Sun (natal phase return).
- Gansten: monthly profections are a continuous handover at 30° intervals; when a sign is activated, natal and SR planets in it come into focus (more so if already chronocrators).
- Continuous monthly profection (Kūshyār): 390°/year (13 signs) = **1°04'04" per day** from the profected ASC. Example (Gansten): day 279 × 1°04'04" = 297°54' added to 14°54' Sag = 12°48' Libra.
- Zoller rule (Brennan HA ch.18 fn.24): the month whose profection reaches the **sign containing the lord of the year** is often the key month of the year. [Mod-Trad] George AAS p.215 gives the same rule: in her example a relationship begun at the birthday showed its outcome in that month.
- AP-docx's claim that Ptolemy's 28 days "aligns with the lunar orbit" is disputed by Gansten (no 28-day lunar cycle exists).

### 4.4 Daily profections
Ptolemy: one sign per **2⅓ days** (corroborated by Abu Ma'shar); a strictly continuous 13-division would be ~2⅙ days, but no manuscript supports that (Gansten APT ch.9). Low weight.

**Valens' day counts** (not in the engine). They take one sign per day, counted inclusively:
```
D = A × 5¼ + d          # A = completed years, d = days since the last birthday
                        # (×5¼ converts to 360-day years; IV.29 says ×5, adding ¼ per year for Alexandrian years)
day_sign = start + ((D − 1) mod 12)
```
| Version | Start sign | Judge by | Source |
|---|---|---|---|
| Valens IV.29 | the **sign of the month** | that sign's lord and the planets witnessing it | IV.29 |
| Valens V.4 | the **natal ASC** (some count from the natal Moon) | prospering vs. averse place; the transiting Moon's "nodding" (V.5) and whether it witnesses the day's sign; the day's lord and transits to it | V.4, pp.12–13 |

- Valens' check (V.4): 36 full years × 5¼ = 189, plus 243 days = 432; minus 360 = 72. Counted from the ASC Virgo, 72 lands on **Leo**, the 12th place: a tense day with a quarrel involving a subordinate. Formula check: (72 − 1) mod 12 = 11 → Virgo + 11 = Leo.
- The two versions disagree on the start sign: state which you use. Hours (IV.29): from the day's sign, one sign per 2 hours, counted from the birth hour. Very low weight; use only for elections or curiosity.

### 4.5 Lord of the orb (Abu Ma'shar VI.1; Dykes PN4 §13) — optional, low weight
- Age 0: lord of the **planetary hour of birth** (unequal hours: daylight or night ÷ 12; first hour = day ruler; Chaldean succession).
- Each subsequent year: next planet in descending Chaldean order, looping continuously (so after 12 years the orb lord differs: Dykes' example — Venus at age 0, Mars at age 12).
- Dykes: "never seen an astrologer use this in practice"; include only for completeness.

---

## 5. Firdaria (fardārs) — Persian, not Hellenistic

### 5.1 Major periods (Abu Ma'shar IV.1; Hand N&D; Dykes PN4 §12; Firdaria SF)

| # | Diurnal | Years | Ends (age) | Nocturnal (Abu Ma'shar, Hand) | Years | Ends (age) |
|---|---|---|---|---|---|---|
| 1 | Sun | 10 | 10 | Moon | 9 | 9 |
| 2 | Venus | 8 | 18 | Saturn | 11 | 20 |
| 3 | Mercury | 13 | 31 | Jupiter | 12 | 32 |
| 4 | Moon | 9 | 40 | Mars | 7 | 39 |
| 5 | Saturn | 11 | 51 | Sun | 10 | 49 |
| 6 | Jupiter | 12 | 63 | Venus | 8 | 57 |
| 7 | Mars | 7 | 70 | Mercury | 13 | 70 |
| 8 | N. Node | 3 | 73 | N. Node | 3 | 73 |
| 9 | S. Node | 2 | 75 | S. Node | 2 | 75 |

After 75 the cycle restarts from the sect light (Dykes; Firdaria SF restarts the Sun at 75).

### 5.2 ⚠ Nocturnal node-placement variant — always flag

| Variant | Nocturnal order | Who |
|---|---|---|
| **A — nodes last (default)** | Moon 0–9, Saturn 9–20, Jupiter 20–32, Mars 32–39, Sun 39–49, Venus 49–57, Mercury 57–70, NN 70–73, SN 73–75 | Abu Ma'shar (Arabic & Latin, IV.7,24 per Dykes); Hand N&D; Firdaria SF ("Al-Biruni/Schoener" label) |
| **B — nodes after Mars** | Moon 0–9, Saturn 9–20, Jupiter 20–32, Mars 32–39, **NN 39–42, SN 42–44**, Sun 44–54, Venus 54–62, Mercury 62–75 | Medieval Latin variant, conventionally attributed to **Bonatti**; Dykes traces its origin to al-Qabīsī's Introduction listing only the diurnal series and saying the nocturnal "works the same" from the Moon. The Lilly CA edition in this library prints a "Nodal Variation" table for Lilly's night birth with nodes at 39–44. |

Diurnal sequences are identical in both (nodes after Mars = nodes last). Bonatti's own text is not in the library — attribution to him is conventional, not verified here.

Also flag: **Crane PG gives Head 2 / Tail 2** (sum 74) — contradicts Abu Ma'shar's 3/2 (sum 75); treat Crane's "2" for the Head as an error.

### 5.3 Sub-periods
```
for each planetary major period of length Y:
    sub_len = Y / 7
    sub_lords = [period_lord] + next 6 planets in descending Chaldean order (cyclic)
nodal periods: NO sub-periods (nodes have no houses; Abu Ma'shar IV.1,8)
```
Sub-lengths: Sun 1.4286 y (Abu Ma'shar: 1 y 5 m 4 d 6 h in 30-day months), Venus 1.1429 y, Mercury 1.8571 y, Moon 1.2857 y (Crane: 1 y 3 m 13 d), Saturn 1.5714 y, Jupiter 1.7143 y, Mars 1.0 y.
Example order inside Moon period: Moon, Saturn, Jupiter, Mars, Sun, Venus, Mercury. Inside Sun period (Firdaria SF): Sun, Venus, Mercury, Moon, Saturn, Jupiter, Mars.
- Dykes: Abu Ma'shar gives equal sevenths, although proportional sub-periods would arguably be more logical — "worth investigating"; do not use proportional sevenths unless asked.
- Convert with an explicit year length (§2.6). Check: Firdaria SF (born 1953-06-10, day): Sun/Venus begins 1954-11-14 (= 10/7 × 365.25 d).

### 5.4 Interpretation (Dykes PN4 §12; Abu Ma'shar IV)
- Read like distributions: major lord = background/"objective" tone; sub-lord = partner adding people/actions.
- Natal condition (dignity, house, rulership, sect) of both lords; their natal configuration with each other is activated.
- Compare natal vs real-time condition when the lord takes over (major lords change at a birthday ≈ SR; sub-lords at odd dates — check transits then).
- If the fardār lord is also lord of the year (profection), its indications intensify that year.
- Sect logic: Mars periods harder for day births (malefic contrary to sect), Saturn for night births; night natives meet Saturn's fardār at 9–20 (Dykes).
- Abu Ma'shar wrote age-appropriate delineations because the same pair falls at very different ages by sect (e.g. Moon fardār 31–40 by day, 0–9 by night). **Presentation rule:** word each sub-period for the native's actual age and life stage. The same pair reads as parents and school at 5 and as caring for ageing parents at 49 (Firdaria SF pp.1–3; §3.4 item 7).
- Nodes (70–75): Firdaria SF/Abu Ma'shar: NN period expansive/rewarding; SN period letting go/contraction. [Trad, generic]

### 5.5 Worked example (hypothetical chart, day; 365.2422-day years)
Major: Sun 1990-03-15 → Venus 2000-03-14 → Mercury 2008-03-14 → **Moon 2021-03-14 → Saturn 2030-03-15**.
Moon sub-periods (9/7 y): Moon 2021-03-14; Saturn 2022-06-27; Jupiter 2023-10-10; **Mars 2025-01-21**; Sun 2026-05-06; Venus 2027-08-18; Mercury 2028-11-30.
→ On 2026-11-12 the native is in **Moon/Sun**. If the chart were nocturnal: age 36 = Mars period (32–39), sub Mars/Mercury (35–36) → Mars/Moon (36–37); at age 40 Variant A gives Sun/Sun, Variant B gives N. Node — show both.

---

## 6. Zodiacal releasing (ZR) — Valens Anthology IV only

### 6.1 Which lot
- **Spirit** → action, career, reputation, life direction (Valens IV.4,3–4; Brennan HA).
- **Fortune** → body, health, vitality, material circumstances; Valens' example releases from Fortune to the sign of Saturn (night chart) with shipwreck, illness, death (Brennan HA). Use it for health, injury and danger periods, reported as Valens' reading (§11.4; `longevity.md` §6).
- Schmidt/Sadalsuud: other Hermetic lots (Eros etc.) can be released for their topics — modern extension, low consensus. [Mod-Trad]

### 6.2 Sign periods (L1 years; also months/units at lower levels)

| Sign | Years | Basis |
|---|---|---|
| Aries, Scorpio | 15 | Mars minor |
| Taurus, Libra | 8 | Venus minor |
| Gemini, Virgo | 20 | Mercury minor |
| Cancer | 25 | Moon minor |
| Leo | 19 | Sun minor |
| Sagittarius, Pisces | 12 | Jupiter minor |
| **Capricorn** | **27** | half of half the Moon's greater years (108/2 = 54, /2 = 27) given to the sign opposite her domicile |
| **Aquarius** | **30** | half of half the Sun's greater years (120/2 = 60, /2 = 30) given to the sign opposite his domicile |

Sources: Brennan HA ch.18 (with Valens IV.6,1–4); Valens IV.10 OCR ("Capricorn: 27 years, 27 months…"). **Correction to a common assumption: Saturn's signs do NOT both get 30 — Capricorn is 27.** Sum of the 12 signs = **211** (= 17 y 7 m at month level; Valens IV).

### 6.3 Level durations (Valens IV.10; Brennan HA)

| Level | Unit per "sign-year" | Example Aries (15) | Example Capricorn (27) |
|---|---|---|---|
| L1 | 360 days | 15 × 360 d | 27 × 360 d |
| L2 | 30 days | 15 × 30 d = 450 d | 810 d |
| L3 | 2.5 days | 37.5 d | 67.5 d |
| L4 | 5 hours | 75 h = 3 d 3 h | 135 h = 5 d 15 h |

Each level = 1/12 of the one above. Valens converts calendar time to 360-day years by adding 5¼ days per elapsed year (Valens IV, Fortune example).

### 6.4 Algorithm
```
lot_sign = sign containing Spirit (or Fortune)
L1: start at birth with lot_sign for its full period; then next signs in zodiacal order, each its full period.
For any parent period P (sign S, duration D) at level n, subperiods at level n+1:
    cur = S; elapsed = 0; count = 0; loosed = False
    while elapsed < D:
        if count == 12 and not loosed:           # cycle would return to S
            cur = S + 6 (opposite sign); loosed = True   # LOOSING OF THE BOND
        len = years[cur] * unit(n+1)
        emit(cur, min(len, D - elapsed))          # last subperiod truncated at parent's end
        elapsed += len; cur = cur + 1; count += 1
    # only ONE loosing per parent period; a later return to S is taken normally ("completion")
```
- **Loosing of the bond (LB)** happens only in parents longer than 211 sub-units: at L1 only in **Gemini, Cancer, Leo, Virgo, Capricorn, Aquarius** (periods > 17 y 7 m) (Brennan HA; Valens IV.4,20–22; Sadalsuud ZR "signs of Sun, Moon, Mercury, Saturn"). Same rule at L2→L3 and L3→L4.
- Valens' own LB example (Valens IV OCR): a 20-year Gemini period runs 17 y 7 m through the 12 signs, then the remaining 2 y 5 m go "from the diameter": 1 year to Sagittarius, the rest to Capricorn.
- **Completion period**: in Capricorn/Aquarius parents the post-LB sequence eventually reaches the original sign again; Brennan calls it a "completion" — things come full circle.

### 6.5 Interpretation
**Quality** (Brennan HA ch.18; Valens' two examples):
1. Natal planets **in** the activated sign (strongest testimony).
2. Natal planets **configured** to it — Valens cites only co-presence, squares, oppositions; Brennan ranks a planet's power over a sign: in it > overcoming (superior) square > opposition > inferior square. Planets can testify to **empty** signs.
3. Condition of the sign's ruler (Valens' introduction stresses it; Sadalsuud/Schmidt stress the "functional lord" — see below).
4. Sect: signs angular to the **benefic of sect** = easiest periods; angular to the **malefic contrary to sect** = hardest; malefic of sect = "surmountable difficulties" (Brennan HA).

**Peak periods (Spirit releasing)** — Valens IV.7: when releasing from Spirit reaches the 10th from Fortune or Fortune itself → leadership/visibility; angles to Fortune more "energetic" than natal angles.

| Sign relative to Fortune's sign | Brennan's label |
|---|---|
| 1st (Fortune) and 10th | major peak |
| 7th | moderate peak |
| 4th | minor peak |

Peaks = activity and prominence, **not necessarily good**. Peak at L1 and L2 simultaneously = strongest (Lucas: Scorpio L1 + Aquarius L2 when *Star Wars* released).

**Angular triads from Fortune** (Brennan): sign before a Fortune angle = preparation; angle = culmination; sign after = consolidation/consequences. Sadalsuud: cadent-from-Fortune preparatory, succedent carry consequences.

**Other markers**
- LB at L1/L2 in Spirit releasing → major career/life-direction pivot (Brennan: Lucas' car crash at ~17.5 → film; Schwarzenegger); the period after LB often shows the settled new situation (Schmidt via Sadalsuud). Releasing to the opposite sign can land on a Fortune angle → sudden prominence (Gore).
- **Turning points** (Schmidt via Sadalsuud): activation of the sign containing the **lord of the lot** (e.g. ruler of Spirit) at any level, strongest at higher/multiple levels.
- Key events in a long L1 often fall when L2 reaches the sign containing the L1 ruler (Brennan HA fn.24).
- Transitions: configuration between consecutive lords colours the handover (conjunct = seamless; square = harsh; trine = smooth; aversion = abrupt switch) (Schmidt via Sadalsuud). [speculative]
- "Functional lord" hierarchy for a sign (Sadalsuud/Martien Hermes): domicile lord → exaltation lord → planet relaying testimony to an averse domicile lord → "elemental sect mate" → remaining triplicity lord → planet in the sign. Explicitly the author's/Hermes' working hypothesis — **do not present as Valens' rule.** [Mod-Trad, speculative]

### 6.6 Worked example (hypothetical chart: day, ASC 70°, Sun 354°, Moon 125°)
- Fortune = 70 + 125 − 354 = −159 → **201° = 21° Libra**; Spirit = 70 + 354 − 125 = 299 → **29° Capricorn**.
  ⚠ Spirit at 29° Capricorn is sign-sensitive: a few minutes of birth time could push it into Aquarius. Always test lot-sign stability against ±5 min birth time.
- Assume Spirit = **Aquarius** for the demo (birth slightly later). Fortune angles: Libra (major), Cancer (10th, major), Aries (7th, moderate), Capricorn (4th, minor). Lord of Spirit = Saturn (natal Capricorn) → Capricorn activations = turning points.
- L1 Aquarius 30 y: 1990-03-15 → **2019-10-09** (30 × 360 d; note: ~5 months before the 30th birthday).
- L2 inside Aquarius: Aqu 30 m (1990-03-15), Pis 12 (1992-08-31), Ari 15 (1993-08-26, moderate peak), Tau 8, Gem 20, Can 25 (1997-03-08, major peak), Leo 19, Vir 20, Lib 8 (2002-06-10, major peak), Sco 15, Sag 12, Cap 27 (2005-04-25, minor peak + turning point) → 211 months used → **LB 2007-07-14 → Leo** 19, Vir 20, Lib 8 (2010-09-26), Sco 15, Sag 12, Cap 27 (2013-08-11), **Aqu 30 (2015-10-30, completion)**, Pis 12, Ari 6 (truncated; 2019-04-12 → 2019-10-09).
- L1 **Pisces 12 y**: 2019-10-09 → 2031-08-07. L2: Pis 12 m, Ari 15 (2020-10-03, peak), Tau 8, Gem 20, Can 25 (2024-04-15, major peak), **Leo 19 (2026-05-05)**, Vir 20 (2027-11-26), Lib 8 (2029-07-18, major peak), Sco 15, Sag (truncated 2 m).
- L1 Aries 15 y from 2031-08-07 (L1 moderate peak).

---

## 7. Decennials ("10 years 9 months") — Valens VI.6–7

### 7.1 Algorithm
```
releaser:
   day birth  -> Sun   if well situated
   night birth-> Moon  if well situated
   if the sect light is badly placed -> the other luminary (Valens IV summary: "if the Sun is not well situated, begin from the Moon")
   if both badly placed -> first planet after the ASC in zodiacal order (Valens VI) / "the ruler or some other well-situated star" (Valens IV summary)
order: releaser, then the other six planets in the order they FOLLOW it in zodiacal longitude in the nativity (cyclic)
major period: every planet gets 129 months (= 10 y 9 m) in that order; 7 × 129 = 903 months = 75.25 years (360-day years)
sub-periods: within planet P's 129 months, P first, then the others in the same natal zodiacal order from P, each receiving its MINOR YEARS as MONTHS (Sat 30, Jup 12, Mars 15, Sun 19, Ven 8, Merc 20, Moon 25; total 129)
sub-sub: a planet Q's sub-period of m months is split among the seven in the same order proportionally:  share(R) = m · minor(R) / 129
calendar: 360-day years, 30-day months (Valens converts elapsed years by adding 5¼ days each)
```
- Valens rejects the alternative fixed "seven-zoned" order (Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon for everyone) because it gives the same lords to most people (Valens VI.7; Valens 2022 "fifth-century addition").
- Brennan HA does not treat decennials; the 2022 Valens translation and Schmidt's Book VI agree on the method. Crane PG summarises it the same way (but does not mention the 360-day convention). Schmidt's note: "decennials" is a later, somewhat misleading Latin name.
- Variant (Valens VI.7): a parallel 129-**day** cycle (count total days since birth ÷ 129; cycles of seven assigned from the releaser) — rarely used.

### 7.2 Valens' check example (Valens VI.6, Schmidt)
Night birth; Moon releaser (Pisces), order Moon → Venus (Aries) → Jupiter (Libra) → Saturn (Sag) → Mars (early Aquarius) → Sun (Aquarius) → Mercury (Pisces). Four decennials = 43 y; fifth (Mars) to 53 y 9 m. Within Mars: Mars 15 m, Sun 19 m, Mercury 20 m, Moon 25 m, Venus 8 m, Jupiter 12 m → 51 y 3 m; then Saturn 30 m. Saturn's 30-month sub-period gives itself 6 m 29 d 7½ h (= 30 × 30/129 months) — matches the proportional rule.

### 7.3 Worked example (hypothetical day chart; releaser Sun assumed well placed)
Zodiacal order from Sun 354°: Jupiter 91°, Moon 125°, Mars 285°, Saturn 292°, Venus 320°, Mercury 338°.
Decennials (3870-day blocks): Sun 1990-03-15; Jupiter 2000-10-18; Moon 2011-05-24; **Mars 2021-12-27**; Saturn 2032-08-01; Venus 2043-03-07; Mercury 2053-10-10.
Mars sub-periods: Mars 15 m (2021-12-27), Saturn 30 m (2023-03-22), Venus 8 m (2025-09-07), **Mercury 20 m (2026-05-05)**, Sun 19 m (2027-12-26), Jupiter 12 m (2029-07-18), Moon 25 m (2030-07-13).

### 7.4 Interpretation (Valens VI.6)
Judge by the natal nature/condition of the general lord and the sub-lord and their mutual configuration ("familiar or foreign"). When a benefic takes over from a malefic, even a short malefic remainder is outweighed — predict improvement; benefic → malefic handovers bring enmity, loss, sudden charges. The same lord can act well or badly depending on who hands over to it.

---

## 8. Planetary periods + ascensional times (George TL; Valens)
Hellenistic "activation dates" for a planet/configuration, derived from the natal chart alone. Target ages for a planet P in sign S:
1. P's minor years.
2. Minor years of P's domicile lord.
3. Ascensional time of S (degrees → years) at the birth latitude.
4. Minor years of P + ascensional time of S.
5. Sums of two or three of the above; for an aspect between P and Q: minor(P) + minor(Q).
Ascensional time of a sign: `OA(end) − OA(start)` where `OA(λ) = RA(λ) − AD`, `sin AD = tanφ · tanδ`, `RA = atan2(sinλ·cosε, cosλ)`, `δ = asin(sinε·sinλ)`.
Check values at 41°N (computed, ε = 23.44°): Ari/Pis 17°45', Tau/Aqu 21°28', Gem/Cap 28°39', Can/Sag 35°43', Leo/Sco 38°21', Vir/Lib 38°04'. George TL's printed table gives Gem/Cap 28°30' and Can/Sag 35°52' (likely OCR/rounding; the other four match).
George's example (Jackie Kennedy Onassis, Scorpio rising, Mars in Virgo): ages 15 (Mars), 37–38 (ascension of Virgo/Scorpio), 53 (15 + 38); Mars–Saturn square → 45 (15 + 30). Use as **supporting** testimony only.

---

## 9. Distributions (circumambulations) through the bounds

### 9.1 Concept (Dykes PN4 §7; George AATP2 ch.96; Gansten APT ch.6)
A releaser (most often the **ASC** = life in general; MC = action/career; Sun = honours; Lot of Fortune; or the hyleg) is directed by primary motion through the **Egyptian bounds**:
- **Distributor** (Ar. qāsim; Pahlavi jār-bakhtār) = lord of the bound the directed point is in.
- **Partner** = the last planet whose **body or ray** the directed point has met (at birth: the most recent one by body/ray in the same sign).
- Distribution is named "distributor–partner" (e.g. Mercury–Moon). Usually one changes while the other carries over.

### 9.2 Algorithm
```
for the ASC:  arc(λ) = OA_φ(λ) − OA_φ(ASC_natal)   # oblique ascension at birth latitude
              years  = arc in degrees × 1 (Ptolemy's key: 1° of ascension = 1 year)
bound entry times: solve arc(bound_boundary) for each successive bound boundary
partner times:     arc(planet body or aspect point longitude) for each body/ray (conj, sextile, square, trine, opposition; both sides)
other releasers:   need full (semi-arc) primary directions — use the engine's directions function, not this shortcut
Hellenistic shortcut (George AATP2): years in a bound = bound degrees × (ascensional time of the sign / 30)
```
- Egyptian bounds of Aries for checking: Jupiter 0–6, Venus 6–12, Mercury 12–20, Mars 20–25, Saturn 25–30 (Dykes Fig. 23; full table: see the dignities reference).
- Dykes' worked list (ASC 9°45' Aries): Venus–Venus at birth → Mercury–Venus at bound entry (1°11' of arc, ~1.2 y) → Mercury–Moon (sinister sextile) → Mercury–Mercury → Mercury–Mars → Mars–Mars (5°29') …
- **Terms and zodiac**: Gansten notes Dorotheus, Valens and the Persians used sidereal bounds; this skill uses tropical bounds (state this).

### 9.3 Interpretation (Abu Ma'shar III via Dykes)
- Distributor = fundamental tone, the native's own situation, "how things resolve"; partner = modifies, adds people/actions and reactions (fortune distributor + infortune partner → good things but discontent).
- Partner ranking by contact: body > opposition > square > trine > sextile; same planet as distributor and partner = clearest.
- A distribution activates the natal configuration between distributor and partner if they aspect natally.
- Planets natally aspecting the distributor colour its whole period ("mood" planets).
- **With the SR**: planets transiting in or aspecting the current bound at the SR modify the year incidentally; fortunes with distributor/partner at SR alleviate (Abu Ma'shar III.8; Gansten: SR planets "casting an aspect into the division" are among the most important contacts).
- Active years: when the distributor is also lord of the year, or the profection reaches its natal place, or it aspects its bound at the SR (Dykes).
- Dykes advises ignoring Abu Ma'shar's corrupt distribution example (III.1,19–45).

---

## 10. Abu Ma'shar's revolution system (Dykes PN4; Gansten APT)

### 10.1 The 19 indicators of the year, strongest first (PN4 II.1)
1 sign of the terminal point (profected ASC) and its lord · 2 distribution/distributor · 3 partner · 4 fardār lord and its sub-lord · 5 lord of the orb · 6 SR ascendant and its lord · 7 the Moon and the planet she next connects with in her sign (void → lord of her sign) · 8 transits of planets over their own natal places and over each other · 9 lord of the year's SR house · 10 planets' positions relative to their own houses · 11 "turning" of planets and houses · 12 terminal sign or SR ASC falling on a natal house with an SR planet in it · 13 terminal sign or SR ASC on natal planets · 14 planet changing house between nativity and SR · 15 connections between house lords · 16 each planet's movement through houses/bounds over the year · 17 connections during the year · 18 planets in own/others' houses and bounds · 19 the Nodes.

### 10.2 Body vs soul indicators (PN4 II.2)
- **Body (5)**: terminal sign; bound reached by the directed ASC; bound reached by the directed longevity releaser; Moon; SR ascendant.
- **Soul (8)**: lord of the year; distributor of ASC; distributor of releaser; their partner(s); fardār lord; lord of the orb; planet receiving the Moon's connection; lord of the SR ascendant.
- Harmony/duration of life signified when most of these are well placed and free of infortunes. The body indicators include the bound reached by the directed **longevity releaser** (hyleg): see `longevity.md` §2, §5.

### 10.3 Key principles
- SR "resembles" a profection but the profection is **more powerful** (rooted in the nativity) (PN4 via Dykes §8).
- Natal house rulerships stamp a planet's significations for life; SR house shows the arena this year (Gansten; Abu Ma'shar VI.6: favour natal meanings, keep connections within one house scheme, favour applying over separating).
- Abu Ma'shar repeatedly mixes three house sets (natal, profected, SR); Gansten and Dykes both advise judging SR planets by SR houses and avoiding the three-way mix.
- Abu Ma'shar ranks the SR ascendant and its lord almost as high as the profected ASC; **Gansten tested this (tropical and sidereal) and judges it exaggerated** — useful only to reinforce an existing chronocrator. Flag.
- "Governor": a sign/planet that is the activated place for most indicators (e.g. profected ASC, profected Lot, SR ASC, SR Lot all in Taurus) → predominant for the year/month.
- SR lots are recalculated; the SR Lot of Fortune shows how well the profected natal Lot performs (Dykes §8).
- Monthly revolutions: cast when the Sun reaches the natal degree in each sign, at the birthplace; seven monthly indicators (five "rooted" in the nativity/SR — including the monthly-profected natal ASC, natal Lot of Fortune and SR Lot; two calculated from the MR itself; Dykes ignores the Indian ninth-part one) — see Dykes PN4 §9 / IX for the full scheme; Abu Ma'shar himself condenses to "three quick methods" (IX.5,107–126).
- Year length: Abu Ma'shar's text endorses Ptolemy's tropical year twice but elsewhere uses a sidereal year and sidereal examples (Gansten APT ch.5) — the source is internally inconsistent.

---

## 11. Synthesis workflow, weighting, pitfalls, ethics

### 11.1 Annual reading workflow (Greek/Arabic only)
1. Confirm birth time sensitivity: ASC sign, lot signs, bound of ASC (§6.6 warning).
2. Sect → firdaria lord/sub-lord; decennial lord/sub-lord (if used).
3. ZR from Spirit (L1–L2, optionally L3) and from Fortune; note peaks, LB, turning points.
4. Distribution of the ASC (distributor/partner) if primary directions are available.
5. Profection → sign of year, lord of year (state the variant rule used), planets in that sign. Optionally, Valens' handing over from Sun, Moon and ASC (and the topic's starting point) (§3.8).
6. Cast the SR (see returns.md): condition and SR house of each time lord (Abu Ma'shar's two-times and reception tests, §3.5); Dorotheus' protection and activation of the sign of the year (§3.6); repetitions; SR planets aspecting the current bound.
7. List planets that recur across 2–6 → these are the year's protagonists. Scale the size of the reading to natal strength (Valens IV.16), and word it for the native's age.
8. Timing inside the year: transits/stations of the protagonists, transits through the profected sign; monthly profections (state the convention); Valens' prospering months (the Sun through the activated signs); greater/lesser conditions.

### 11.2 Weighting

| Evidence | Weight |
|---|---|
| Same planet = lord of year + distributor/fardār/ZR lord + prominent (angular) at SR | very high |
| Lord of year alone, angular/dignified at SR | moderate–high |
| Lord of year cadent (esp. 6th/12th) in SR | its significations weakened this year (Gansten) |
| SR-only planet in the profected sign, not configured with the lord | low (Gansten) |
| Sign of the year unprotected at the SR (no luminary trine, lord not dignified) | unstable year (Dorotheus) — moderate |
| Valens handover agreeing with the lord of the year or another time lord | moderate–high; a handover alone = moderate (its rules are numerous and partly reconstructed) |
| Transit by a non-time-lord | low unless slow, stationing, or hitting a directed point (Gansten ch.9) |
| Lord of the orb, daily profections (incl. Valens' day counts), monthly revolutions | very low (Gansten, Dykes) |

### 11.3 Pitfalls
- Using 365.25-day years for ZR without saying so (drifts ~5 days/year → months after a few decades).
- Giving Capricorn 30 years in ZR (it is 27).
- Applying LB in an 8-, 12- or 15-year sign (never happens at L1).
- Forgetting firdaria nocturnal variants; forgetting the nodes have no sub-periods.
- Profecting with quadrant houses without saying so; mixing three house systems.
- Treating peaks as "good" periods, or malefic-ruled periods as uniformly bad (sect, house rulership and testimony can invert: Sadalsuud; Brennan).
- Using outer planets as lords of the year (not in any source here).
- Mixing Valens' inclusive counting ("the 35th year" = completed age 34) with completed-age arithmetic: an off-by-one puts every handover in the wrong sign (§3.8).
- Treating a handover, Valens month/day count or the lord-of-year judgement as engine output: the engine does not compute them; show the hand calculation.
- Over-reading low-tier techniques when higher-tier ones are silent: "If a given area of life is not activated at all, this indicates a lack of change in that area" (Gansten ch.5).

### 11.4 Ethics
- Many source examples are deaths, illnesses, accidents (Valens' Fortune releasing and handovers, Brennan's Fortune examples, Abu Ma'shar's body indicators, Gansten's case files). When asked, report what the technique says, attributed and at the author's confidence (reading policy, `../../SKILL.md`), with the author's mitigations (benefic testimony, natal support); length of life and climacteric years are in `longevity.md`. Close with the reference-only reminder and, for health, the doctor referral.
- Brennan notes ZR's precision "raises a number of philosophical and ethical issues"; present timing as tendencies and invitations, not verdicts.
- No financial/legal/medical directives; time lords describe emphasis, not instructions.

---

## Sources

| Shorthand | Work | Local file (text cache) |
|---|---|---|
| Gansten APT | Martin Gansten, *Annual Predictive Techniques of the Greek, Arabic and Indian Astrologers* (2020) — Greek/Arabic material only | 622429596-Annual-Predictive-Techniques-of-the-Greek-Arabic-and-Indian-Astrologers.txt |
| Dykes PN4 | Abū Maʿshar, *On the Revolutions of the Years of Nativities* (Persian Nativities IV), trans. B. Dykes (OCR) | 596162192-497578867-Dykes-Benjamin-Persian-Nativities-IV-Abu-Ma-Shar-on-the-Revolutions-of-the-Years-of-Nativities.pdf_by_PaddleOCR-VL-1.5.txt |
| Brennan HA | Chris Brennan, *Hellenistic Astrology: The Study of Fate and Fortune*, ch.17–18 | AR___OceanofPDF.com_Hellenistic_Astrology_-_Chris_Brennan.txt |
| Brennan AP | Chris Brennan, "Hellenistic Time-Lord Techniques: Annual Profections" (2014) | 479285060-Chris-Brennan-on-Annual-Profections.txt |
| AP-docx | "Annual Profections in Traditional Astrology" (web-sourced notes; low authority) | 885824355-Annual-Profections-in-Traditional-Astrology.txt |
| George TL | Demetra George, "Hellenistic Time Lords: Planetary Periods and Ascensional Times" | 62315820-tic-Time-Lords-Demetra-George.txt |
| George AATP2 | Demetra George, *Ancient Astrology in Theory and Practice* vol. II, ch.96 | 766087434-Ancient-Astrology-in-Theory-and-Practice-...-Volume-II-....txt |
| Valens IV | Vettius Valens, *Anthology* Book IV, trans. R. Schmidt (OCR; cite by chapter: IV.11–25 handing over, IV.16 natal support, IV.27–29 starting points, month, day) | 72500900-Vettius-Valens-The-Anthology-Book-IV.pdf_by_PaddleOCR-VL-1.5.txt |
| Obert LFS | Charles Obert, *The Lots of Fortune and Spirit: An Exploratory Study* (lots in timing) | `519065807-The-Lots-of-Fortune-and-Spirit-by-Charles-Obert.txt` |
| Valens V–VI | Vettius Valens, *Anthology* Books V–VI, trans. R. Schmidt; printed page numbers (V.1 activation and mitigation pp.1–4, V.2 nodes p.8, V.3 antigenesis p.10, V.4 month/day pp.11–13, V.6 canon pp.24–29, V.7 releasing pp.46–49, VI.5 ingresses pp.74–75; Rhetorius in the preface pp.ii–iii) | 526245943-13-Valens-V-VI.txt |
| Dorotheus CA | Dorotheus of Sidon, *Carmen Astrologicum* (ʿUmar al-Tabarī version), trans. B. Dykes (Book IV and Dykes' intro §8, printed pp.49–56) | 757049812-Carmen-Astrologicum-The-Umar-Al-Tabari-Translation-Dorotheus-Of-Sidon-Umar-Al-Tabari-Z-Library.txt |
| George AAS | Demetra George, *Astrology and the Authentic Self*, ch.12 (profections with the SR; monthly profections) | AR___OceanofPDF.com_Astrology_and_the_Authentic_Self_-_Demetra_George.txt |
| Valens 2022 | Vettius Valens, *The Anthology* (complete English ed., 2022) | 927722928-Vettius-Valens-The-Anthology-2022.txt |
| Sadalsuud ZR | "Zodiacal Releasing according to Schmidt" (Sadalsuud) | 701392012-Zodiacal-Releasing-according-to-Schmidt-by-Sadalsuud.txt |
| Firdaria SF | Solar Fire "Firdaria (Al Biruni/Schoener)" interpretation report | 427831302-Firdaria-pdf.txt |
| Hand N&D | Robert Hand, *Night and Day: Planetary Sect in Astrology* | 589889780-Robert-Hand-Night-and-Day.txt |
| Crane PG | Joseph Crane, *A Practical Guide to Traditional Astrology* | 662955876-A-Practical-Guide-to-Traditional-Astrology-Joseph-Crane-Z-Library.txt |
| Lilly CA-ed | William Lilly, *Christian Astrology* (edition with "Firdaria (Nodal Variation)" table) | 108678613-Christian-Astrology-Vol-1-William-Lilly.txt |
| SRB | *Solar Return Book* / "Steps in Forecasting Events" (author unknown) | 257251783-119277629-Solar-Return-Book-pdf.txt |
| Skimmed, no time-lord content | Silva Mari *Predictive Astrology*; Carol Rushman *The Art of Predictive Astrology*; Alice Bell *Trust Your Timing* | 732744787-…Silva-Mari.txt; AR___…Carol_Rushman.txt; AR___…Alice_Bell.txt |
