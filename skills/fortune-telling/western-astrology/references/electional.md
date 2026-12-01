# Electional Astrology (Elections, Planetary Hours, Lunar Mansions)

> **Use this file when** a client wants to *choose* a moment to start something (wedding, launch, contract,
> trip, elective surgery, lawsuit filing, property purchase, moving in, a loan or will, an exam, building work,
> a petition or application, planting or harvesting), wants planetary days/hours computed, or asks what the Moon's current
> mansion/phase/void status means for timing. Tropical zodiac throughout. §8.0 maps each purpose to its houses,
> significators, moment of finality and the engine's `elect --purpose` value.
> For horary judgment of a moment already given, see `horary.md`. For body-part rulerships see `medical.md`.

## Contents
1. What an election is (and is not) — ethics and limits
2. Core workflow (step-by-step algorithm)
3. Significators: who/what to fortify; picking the day by transits; personalising the election (radical election)
4. The Moon in elections (phase, combust hours, impediments/corruptions incl. Dorotheus and Valens, applying aspects, last aspect)
5. Void-of-course Moon — competing definitions
6. General rules: angles, benefics/malefics, retrogrades, combustion, Part of Fortune, sign quality
7. Eclipses, lunations, occultations, "critical" degrees
8. Electing by purpose (index; marriage, business, contracts, travel, surgery/medical, legal, property, moving in,
   buying/selling, employment, money matters, study/exams, construction, favours/messages, games, conception,
   gardening, Frawley's horary shortcut)
9. Planetary days and hours — exact algorithm + significations
10. Lunar mansions (28, tropical) — boundaries, names, natures, uses
11. Weighing and compromise; common pitfalls
12. Sources

---

## 1. What an election is — and its limits

- **Definition.** An election is a horary/inceptional chart built *in advance*: you pick the moment so that the
  start-chart of the undertaking is strong for its purpose (Robson EA ch. I; Hampar EA intro). The rules are
  horary rules applied in reverse (Hampar; Robson).
- **The natal chart comes first [Trad].** Robson cites Ptolemy's *Centiloquy* aph. 6 in substance: choosing days
  and hours helps only if the nativity supports the matter; an election cannot rescue what the nativity or current
  directions deny. Hampar agrees in modern terms: an election "stacks the deck" for a qualified candidate; it does
  not create qualifications. Frawley (HT) states a full election cannot properly be done without the birth chart.
  - *Radical election* = blended with the natal chart; *ephemeral election* = chart alone (Robson). Prefer radical
    when birth data are reliable.
  - *Disagreement [Mod]:* March (MM6 p.149) treats the election chart as primary and the natal chart as
    secondary: satisfy the electional rules first, then look for good contacts to the nativity. Campion (PA ch.19)
    asks for election planets to trine/sextile the natal planets (John Dee timed Elizabeth I's coronation so the
    lights and benefics aspected her natal Sun, Venus and Jupiter). Default: natal promise first (Ptolemy/Robson),
    then build the election, then check natal contacts.
- **Lilly wrote no electional treatise.** In CA's preface he says any competent student of his book can frame
  elections from horary principles (Lilly CA, "To the Reader"). Treat "Lilly rules" for elections as
  horary-derived.
- **Moment of finality (the time to elect).** Use the instant control passes out of the client's hands: the
  pronouncement in a wedding (not the procession), the moment signed papers leave your possession (dropped in the
  mailbox / handed to the registrar), first incision rather than hospital admission (Hampar). For launches, the
  official filing or the first public act. If the moment cannot be controlled (e.g., emergency surgery), an
  election is not appropriate (Hampar).
- **Ethics / scope.** Never advise a client to postpone necessary medical care, ignore legal deadlines, or make a
  financial decision on astrological timing alone. Offer elections as *optimizing a choice among practical
  options*. For surgery: only for elective procedures, with the surgeon's agreement, and medical judgment always
  overrides. Perfect elections almost never exist — say so (Warnock MM ch. IV; Hampar).

---

## 2. Core workflow (algorithm)

Inputs: purpose, location of the event, practical window (dates/hours allowed), client's natal chart (if known).

1. **Classify the matter** → house of the matter (e.g., 7th marriage, 10th business, 9th long travel, 4th
   property) and natural significator(s) (Venus marriage; Mercury contracts/papers; Sun, Jupiter, Saturn
   business; Mars surgery) (Hampar; Robson ch. II).
2. **Check the natal chart.** Is the matter promised? Are there heavy transits (Hampar stresses transiting Saturn
   to the natal Sun for business/career elections; difficult Saturn–Sun transits slow results)? Find natal
   houses/planets the election should *not* afflict (Robson ch. I: don't let the election's malefics hit the
   radical Moon/angles; fortify the radical house of the matter). `elect --natal` scores these contacts (§3.2).
3. **Screen days (coarse).** Using an ephemeris (compute with the engine's chart/ephemeris functions), drop days with:
   - Moon void of course for the usable hours (§5);
   - Moon combust / within ~12° of the Sun, or in Via Combusta (15° Libra–15° Scorpio) (§4);
   - Moon applying to a malefic or to a retrograde planet (§4);
   - natural significator or Ascendant-ruler candidate retrograde, combust, or in fall/detriment;
   - ±1 week around an eclipse (Hampar) (§7);
   - Mercury retrograde for contracts, purchases, launches, surgery (Hampar) unless "re-doing" something.
   Prefer days with Moon **waxing** (increasing in light) for growth, waning for ending/reducing (§4).
4. **Pick the Moon's sequence.** On each candidate day, list the Moon's *applying* aspects until she leaves her
   sign. First applying aspect = how it starts; **last aspect before sign change = outcome** (Hampar). Want the
   Moon applying by sextile/trine (or benign conjunction) to the matter's significator and/or a benefic, and the
   last aspect positive.
5. **Set the hour (fine).** Rotate the chart through the day (Ascendant moves ~1° per 4 minutes on average —
   much faster/slower for signs of long/short ascension) to:
   - put a suitable sign on the Ascendant whose ruler is strong, direct, unafflicted and connects (aspect,
     reception) with the ruler of the house of the matter;
   - put benefics (or the Part of Fortune) angular or in the house of the matter; keep malefics off the angles,
     especially the 1st (and per Hampar out of the 1st quadrant);
   - avoid Sun or Moon in the Ascendant (Robson), avoid 0° or 29° on angles (Hampar, modern);
   - choose angle modality to suit: cardinal = speed/initiative, fixed = permanence, mutable = flexibility
     (Robson; Hampar).
   - **Let the good aspects choose the houses (Hampar EA p.73, p.46).** If two planets are in easy applying aspect
     that day, set the Ascendant so that they rule the client (1st) and the matter's house; keep afflicted planets
     from ruling key houses. The Moon, co-ruler of the person acting, can always be used to tie the rulers
     together.
6. **Optional layers.** Planetary hour ruler congruent with the purpose (§9); Moon in a favourable mansion (§10).
   These are secondary refinements (Robson calls hours "supplementary"; Warnock treats mansions as one factor
   among many in full-chart elections).
7. **Score and compromise** (§11). Document why the time was chosen and its residual weaknesses for the client.

---

## 3. Significators — what to fortify

| Factor | Signifies | Priority |
|---|---|---|
| **Moon** | the action itself; co-ruler of the person acting; carries the matter to completion | **Highest** in every election (Robson ch. II–III; Hampar; Warnock/Picatrix) |
| Ascendant + its ruler (and ruler's dispositor) | the person electing / initiating | High |
| House of the matter + its ruler | the thing sought | High (Hampar: equal to the natural ruler) |
| Natural significator of the matter | e.g., Venus marriage, Mercury papers | High — Hampar ranks it *primary* over the natal house ruler |
| MC + ruler | outcome in public/career matters | Medium–high for business |
| 4th house + ruler | end of the matter (Robson; Hampar "end of the matter") | Medium |
| Part of Fortune + dispositor | gain/profit | Medium (Robson; Hampar) |
| Ruler of the hour | colour of the moment | Low/secondary |

**Weighting order (Hampar):** Moon first → natural ruler of the matter = house ruler of the matter → aspects between
the rulers → signs occupied and quality of the angular signs.

**Fortifying a planet (Robson ch. II):** own sign or exaltation; angular (or at least succedent); direct; not
combust; in good aspect or reception with the other significators; in good aspect to one of its own signs
(e.g., an afflicted Ascendant-ruler should at least sextile/trine the rising degree). Cadent placement usually
means failure/delay unless the matter is a cadent-house matter.

**Natal override (Robson):** if a "malefic" is the natal significator of the matter or the native's Ascendant
ruler, it is not treated as a malefic for that person; conversely a natal benefic that afflicts the matter at
birth is no help in the election.

**Planet of the matter (Dorotheus CA V.31) [Trad].** Even if the benefics aspect the Moon and the Ascendant, the
inception fails when the planet of the matter is under the rays, afflicted, in a bad (cadent) place or averse to the
Ascendant. Dorotheus' allocation: Saturn and Jupiter = land, estate management; Mercury = gifts, lawsuits,
partnerships, business, study; Venus = marriage, love, pleasure, food, perfume; Mars = war, weapons; Jupiter =
petitions to rulers; Sun with Jupiter = public, open matters. Jupiter improves every matter; Venus helps only in
lesser matters unless Jupiter joins or aspects her.

**Natal-chart links (Robson ch. I; Hampar):** putting the natal Ascendant sign (if unafflicted) or the natal 10th/11th
sign on the election Ascendant is helpful; put the natal Ascendant ruler angular/succedent and oriental of the Sun;
Robson adds the natal Ascendant should fall on the election's 10th/11th/12th rather than 2nd/3rd/4th. For
business, Robson: put the natal MC sign on the election Ascendant.

### 3.1 Picking the day from the client's transits [Mod] (Ebertin T ch.13; Hampar)
Cosmobiology's personal layer: choose, inside the practical window, days when good transits hit the natal points
that suit the plan. Use it to pick the *day*; then build the election chart for the hour.

| Plan | Favourable transits (Ebertin T pp.49–51) |
|---|---|
| Intellectual work | good transits of/to Mercury, Neptune (imagination), Uranus (intuition), Saturn (concentration), Venus (art) |
| Physical work | Mars, Sun, Sun–Mars, Saturn (endurance), Uranus, Mercury |
| Career entry, promotion | Jupiter or Saturn to Sun, Mercury, Asc, MC |
| Talks with superiors | Jupiter to Sun, Jupiter, Asc, MC |
| Change of job | Uranus to Asc, MC, Sun, Mercury |
| Marriage | transits to Sun and Moon, Venus/Mars/Node, Jupiter, Asc/MC |
| New friendship, romance | Jupiter or Uranus to the lights, angles, Venus, Mars; Neptune → disappointment, Saturn → estrangement |
| Moving house | Uranus to Asc/MC (also Mercury, Jupiter, Saturn) |
| Lawsuits | Jupiter transits; Jupiter trine Mars best (even Jupiter square/opposite Mars often decides favourably) |
| Examinations | good Jupiter, Uranus or even Saturn transits |
| Holidays | Jupiter well placed to Mercury, Uranus, Saturn; Neptune for sea voyages |

Hampar adds that business elections suffer under hard transiting Saturn to the natal Sun (§2), and that
"winning" elections need the natal 5th/2nd/8th activated by transit first (§8.15). Ebertin warns against becoming
"a slave" to transits.

### 3.2 Personalising the election (radical election) — rules and engine weights
Robson's *radical election* (§1) blends the election with the nativity; March (MM6 p.149) keeps the natal contacts
secondary — satisfy the electional rules first. The engine follows March's order: `elect --natal` (with the native's
`--birth-date --birth-time --birth-tz --birth-lat --birth-lon`, or `--birth-utc`/`--birth-jd`) keeps every base
reason and adds the natal ones below, each tagged with its source, summed in `natalScore` and included in `score`.
Contacts use a 3° orb (`natal.orb`); rising-sign rules go by sign. Robson and Hampar pages are the local-file pages
(see Sources).

| Rule | Weight | Source |
|---|---|---|
| Natal Ascendant sign rising (no natal Mars/Saturn in it, except an exempt one) | +2 | Robson EA p.15 |
| Natal 10th- or 11th-cusp sign rising, if "fortunate" (no natal malefic in it, its ruler not natally in detriment/fall); the 10th counts +2 for a 10th-house matter (business, launch, job, `--for-house 10`) | +1 / +2 | Robson EA p.15, p.28–29 (also p.91, p.144) |
| Natal Asc ruler angular/succedent in the election (+1) or cadent (−1); oriental of the Sun (+1), or occidental and in the Moon's sign (−1) | ±1, ±1 | Robson EA p.15 |
| Election Asc ruler sextile/trine the natal Asc ruler (as it now stands) | +1 | Robson EA p.29, p.95 |
| Moon's next application a conjunction/sextile/trine to the natal Asc ruler | +1 | Robson EA p.33, p.63 |
| Moon's next application harmonious to the natal ruler of the matter's house | +1 | Hampar EA p.9 |
| Natal ruler of the matter's house in the election: retrograde/combust/under the beams (−1), else dignified or angular (+1) | ±1 | Robson EA p.14–15 |
| **Natal override:** Mars/Saturn ruling the natal Ascendant or the matter's house "is not harmful to the person": the base scan's malefic-in-angle, malefic-on-angle and Moon-applies-to-malefic penalties for it are given back, and it is skipped in the natal malefic rules below | +penalties | Robson EA p.15, p.22 |
| Election Mars/Saturn conjunct/opposite (−2) or square (−1) the natal Asc, MC, Moon or Sun | −2 / −1 | Robson EA p.14 (Moon and angles not to be afflicted); Dorotheus CA IV.4 (infortunes on the natal lights); Hampar EA pp.16–17 (Saturn to the natal Sun) |
| Election Moon conjunct/square/opposite natal Mars or Saturn | −1 | Robson EA pp.33–34 ("afflictions from the unfortunate radical planets"); Dorotheus CA IV.4 (Moon on natal Mars) |
| Election Moon opposite the natal Moon | −1 | Dorotheus CA IV.4 (a planet reaching the place it opposed at birth) |
| Election Sun, Moon, Venus, Jupiter trine/sextile the natal Sun, Venus, Jupiter (one point per contact) | +1 each, max +3 | Campion PA ch.19 (Dee's election for Elizabeth I) |
| Election Asc/MC on the natal Sun, Moon, Venus, Jupiter or Asc ruler; election Venus/Jupiter on the natal Asc/MC | +1 each, max +2 | Robson EA p.144 (Moon and Ascendant "agree with the birth map"), p.119 (benefics in the radical MC at a wedding: children in the first year); Hampar EA p.80 (transiting Venus on the natal Ascendant in her example) |
| Election Asc/MC on natal Mars or Saturn | −1 | Robson EA p.14, p.34 |
| Moon–Sun phase angle as at birth ("it is said") | +1 | Robson EA p.34 |

With `--birth-time-unknown` only the rules that need no natal angle, house or Moon degree remain (malefics on the
natal Sun, the Moon against natal Mars/Saturn, Campion's contacts without the natal Moon).

**Not scored (check by hand):**
- Robson's "it is said" rule that the natal Ascendant should fall in the election's 10th–12th, not its 2nd–4th
  (p.15–16). It contradicts his own advice on the same page to raise the natal 10th sign, which puts the natal
  Ascendant in the election's 4th.
- Hampar's natal eclipse contacts (5° orb, p.42) and her day-picking by transits to the natal house of the matter
  (p.34). Ebertin's transit table (§3.1) is not scored either.
- No source in this library puts the election Moon or Ascendant in the native's 6th/8th/12th, or ties elections to
  the native's profection or solar return. The nearest rules are Robson p.105 (beginning medicine: the Moon not
  conjunct or opposite the lords of the 6th, 8th or 12th of the patient's radical map) and p.27 (3rd-house elections:
  the planets chosen should not rule the 6th, 8th or 12th).
- Robson's warning that a natal benefic which afflicts the matter at birth is no help (p.22). Judge it from the natal
  chart.

---

## 4. The Moon in elections

### 4.1 Phase (light)
- **Elongation** E = (λMoon − λSun) mod 360°. Waxing (increasing in light) if 0° < E < 180°; waning if
  180° < E < 360°. Quarters at 90°/180°/270°.
- **Waxing for growth/increase/start; waning for reduction, completion, consolidation, removal** (Robson ch. III;
  Hampar; Picatrix via Warnock MM ch. IV).
- Picatrix (Warnock MM ch. IV), paraphrased: from New Moon to Full Moon (through the waxing square) is good for buying
  and selling, lawsuits, asking for repayment, debates and councils; from Full Moon to New (through the waning
  square) is good for paying what you owe, returning goods, and seeking wisdom/truth.
- **New Moon itself** is poor for beginnings except things meant to stay secret (Robson; his lunar-aspect notes say
  Moon–Sun conjunction suits only private/hidden matters). Dorotheus agrees: the Moon under the rays is a
  corruption, yet good for anything meant to stay hidden, and better still as she emerges from the rays
  (Dorotheus CA V.6).
- **Margins around the lunations.** Campion (PA ch.19): best from ~3 days after New Moon to ~3 days before Full
  Moon; avoid both lunations; a Moon faster than average brings quicker success. March (MM6 p.146): wait at least
  12 h after the exact New Moon. Dorotheus (V.40) for surgery: wait until the Moon is 13° from the Sun.
- **Combust hours [Trad, Robson]:** first 12 h after exact New Moon = combust/unfortunate; next 72 h fortunate
  (if the Moon is strong and well aspected at the start of the 13th hour); then 12 h unfortunate, 72 h
  fortunate, and so on through the month. Hampar keeps only "avoid the first 12 hours after New Moon".
- **After a lunation (Robson ch. III):** note the planet the Moon applies to after separating from the
  New/Full Moon. Good lunation + Moon to benefic = good start and end; bad lunation + Moon to malefic = bad end;
  mixed = mixed (good start/bad end or vice versa).
- **Full Moon** is avoided for surgery (Hampar) and the Moon within 12° of the opposition is an impediment
  (Robson list, below).

### 4.2 Impediments of the Moon [Trad] — Robson's ten (ch. III, "the ancients"), then Dorotheus and Valens
1. Combust: within 12° of the Sun (worse applying; most of the harm passes once she is ~12° past).
2. In her fall, Scorpio, esp. 3° Scorpio.
3. Within 12° of opposition to the Sun, esp. applying.
4. Conjunction, square or opposition of a malefic.
5. Within 12° of either Node.
6. In the late degrees of a sign that contains a malefic (or, per Avelar & Ribeiro, late degrees generally —
   always malefic terms).
7. Cadent, or in **Via Combusta** (15° Libra – 15° Scorpio).
8. In detriment (Capricorn), or in Aries or Libra — the signs square her own sign Cancer (Robson; the
   scanned text is OCR-damaged here, reading reconstructed from the "afflict her own sign" logic).
9. Slow: moving less than her mean daily motion (Robson gives 13°11′/day).
10. Void of course.

**Dorotheus' corruptions of the Moon (CA V.6) [Trad, the oldest list]** overlap Robson's ten and add:
- eclipsed — worse if in the sign of the natal Moon or its trine;
- in the twelfth-part (dodecatemorion) of Mars or Saturn (Dorotheus uses the ×12 method: `hellenistic-traditional.md` §12;
  his lost-goods use of the Moon's twelfth-part is in `horary.md` §13.2);
- opposite the Sun — indicates contention/lawsuits, and the junior party loses;
- slow (under 12°/day) — the work becomes slow and laborious;
- in the "burned path" (Libra–Scorpio; the later tradition's 15° Libra–15° Scorpio);
- in the last degrees of a sign (the malefics' bounds);
- falling from the MC into the 9th in a double-bodied sign — the work is nullified or keeps changing.
- **Remedy if the start cannot wait:** put Jupiter or Venus in the Ascendant or the MC (V.6).

Dorotheus also judges the other planets: under the rays, retrograde, cadent, or with/aspected by a malefic →
little power for the work (V.6).

**Valens on the Nodes (Anth. V.2) [Trad].** Valens' strongest inception rule: do not begin anything (sailing,
marriage, building, planting, meetings, oaths, medical treatment, public gifts) while the Moon transits the
ascending Node **or its squares or opposition**, worst to the degree; in the same sign only = delays and
impediments. Benefics near those points achieve nothing fully good. This extends Robson's "within 12° of either
Node" to the square points of the nodal axis (the "bendings").

Via Combusta in Lilly is listed among cautions for *judging* (CA, considerations), with "as some say"; Robson calls it the
worst zodiacal zone for the Moon — bad for buying/selling, travel and marriage; his marriage rules say it portends
a bad end to a marriage.

### 4.3 Sign of the Moon
- Generally good: Cancer, Taurus, plus signs suited to the matter (Robson: unless otherwise specified, put her in
  Cancer, Taurus, [Sagittarius?] or Pisces — third sign OCR-garbled; Lilly's list of signs where a VOC Moon still
  "performs somewhat" is Taurus, Cancer, Sagittarius, Pisces). Weak: Scorpio (fall), Capricorn (detriment).
- Modality (Hampar): cardinal Moon = the initiator keeps more control; fixed = slow to start but lasting;
  mutable = room for change.
- Hampar's (modern) mood keywords: Aries fast action; Taurus caution/money (good for business and real estate);
  Gemini indecision/changes; Cancer domestic; Leo generosity/risk; Virgo detail/work; Libra partnership; Scorpio
  secrecy/passion; Sagittarius exploration; Capricorn serious slow work; Aquarius groups/unexpected; Pisces
  art/spirit, misunderstandings. (Hampar uses modern co-rulers Pluto/Uranus/Neptune; traditional practice uses
  Mars/Saturn/Jupiter.)
- **Never intercepted** (Hampar — applies only to quadrant houses) and not at 0° or 29° (Hampar).

### 4.4 House of the Moon
- Best: in the house of the matter, or angular **except the 1st** (Robson). Robson treats Moon in the Ascendant as
  bad for nearly everything unless strong by sign and well aspected; Hampar is more lenient (angular Moon "brings
  attention").
- Above the horizon = matter is public; below = private (Hampar).
- For things that should be quick/ephemeral, don't make the Moon too strong; put Mercury or the Moon's speed to
  work instead (Robson).
- **Forced start with a bad Moon (Robson):** if the Moon must apply to a malefic, make that malefic the Ascendant
  ruler; if she is weak, keep her angular/succedent but *unconnected* to the Ascendant, its ruler and the matter's
  significators; if haste is essential, put her cadent and unaspected to the Ascendant, with a benefic rising.

### 4.5 Applying aspects and the last aspect
- Only **applying** aspects matter; separations describe the past (Hampar; Robson; Frawley).
- Hampar counts all aspects the Moon perfects before leaving her sign, regardless of orb. Traditional practice
  (Lilly orbs/moieties) asks whether she is within orb; for elections the practical question is the same: *what
  does she perfect next, and what last, before changing sign?*
- **Which hard aspects matter most (March, MM6 p.146):** avoid the Moon's *squares* above all; oppositions are
  milder (antagonism from someone), quincunxes milder still (delays, need to reorganize); quincunxes otherwise
  count for little in elections.
- Aspect quality for starting things (Hampar): conjunction usually favourable (new beginning); sextile =
  opportunity/communication; trine = easiest; square = work to overcome, does not deny; opposition = usually
  difficult, agreement only with concessions; parallel ≈ conjunction (help from another); contraparallel =
  temporary help. Quincunx (Hampar, modern) = restructuring needed.
- **Last aspect must be favourable** (Hampar). Last aspect to a retrograde planet: possible success but repetition
  or reversal (Hampar). **Refranation** (the aspected planet changes sign or turns before perfection) as the last
  aspect = abandonment (Hampar). March (MM6 p.149) independently warns: if the planet the Moon is heading for
  leaves its sign before she arrives, her "last aspect" is void and the election tends to withhold its result —
  always check sign changes before perfection.
- **Never let the Moon apply to a retrograde planet** for important starts — the thing quickly "falls" (Robson
  ch. III).
- Better no aspect to a malefic at all than a "good" aspect, unless the malefic signifies the matter (Robson). If an
  affliction is unavoidable: Mars harms less when the Moon is waning; Saturn harms less when she is waxing (Robson).
- Picatrix (Warnock MM ch. IV): the Moon should separate from one benefic and apply to another by sextile/trine, be
  dignified, and be free of Saturn, Mars and combustion.
- **Translation of light** by the Moon between the two principal significators is a classic way to connect them
  (Avelar & Ribeiro worked example: Moon separating from Asc-ruler and applying to 7th-ruler).

Robson's quick lunar-aspect notes (Moon applying to …) — use only as a rough day-filter:

| Moon to | Favourable for | Unfavourable for |
|---|---|---|
| Sun | (trine/sextile) favours from superiors, preferment, new ventures | conjunction: anything but secret matters; square/opp: changes, travel |
| Mercury | conj/sext: writing, accounts, contracts, messengers, study | square: agreements/writing; opp: contracts |
| Venus | love, marriage, money, adornment, new clothes | opp: extravagance |
| Mars | sext/trine: tools, contests, martial dealings | conj/sq/opp: journeys, marriage, friendship, most purposes |
| Jupiter | lawyers, doctors, clergy, investment, decisions, new ventures | square: speculation, lawsuits |
| Saturn | sext/trine: building, land, agriculture, repairs, elders | conj/sq/opp: journeys, medicine, love, new ventures, hiring |
| Uranus/Neptune [Mod] | good aspects: novel/technical (U), arts, sea, spiritual (N) | hard aspects: travel, contracts, surgery/anaesthetics (N) |

---

## 5. Void-of-course (VOC) Moon — definitions differ

| Author | Definition | Notes |
|---|---|---|
| **Lilly CA** [Trad] | A planet is void when separated from one planet and not applying to any other while it remains in its present sign. Matters "go hardly" with a VOC Moon unless the main significators are very strong; yet she still performs *somewhat* if VOC in **Taurus, Cancer, Sagittarius or Pisces**. | Classic text definition; sign-based. |
| **Frawley HT** [Trad, modern practitioner] | VOC if the Moon perfects no aspect before leaving her sign; an aspect perfecting just after the sign change does not count (she is void now). Aspects to Parts do not count. Also *effectively* void if her next in-sign aspect is "a long way" off (he suggests ~15°+). A Moon crossing a whole sign with no aspect is "feral" (emphatic void). | Traditional seven planets only. |
| **Avelar & Ribeiro OHS** [Trad] | Void = makes only separating aspects. Notes the dispute over out-of-sign applications; regards it as academic: an application that perfects only in the next sign means circumstances change before action happens. | Interpretive, not mechanical. |
| **Hampar EA** [Mod] | Void after the last major (Ptolemaic) aspect until sign ingress; includes Uranus, Neptune, Pluto; parallels are noted but do not stop the void. | Including outer planets makes VOC periods shorter/rarer than the traditional count. |
| Orb-based reading (some moderns reading Lilly's orbs) | Moon not void while within moiety-of-orbs of an applying aspect, even across the sign boundary. | Not stated by the sources here; mention only as a variant. |

**Engine rule (recommend):** report VOC under *both* the traditional (7 planets, sign-bound, Ptolemaic aspects) and
the modern (adds Uranus/Neptune/Pluto) definitions, with the start time (last exact aspect) and end time (sign
ingress). Elections: avoid the VOC window under the traditional definition at minimum; tell the client which
definition is in play.

Effect in elections: nothing much comes of what is begun; plans fall through or are not acted on (Hampar; Lilly).
Exception used by some: activities where *nothing should happen* (Frawley: VOC = status quo preserved, in horary).
March (MM6 p.146, p.201) uses a VOC Moon deliberately for such cases: posting a tax return you hope draws no
follow-up, or a diagnostic biopsy where you hope "nothing comes of it" — never for an action meant to succeed.
**Reframe for the client [Mod]:** George (LN pp.231–232) treats each VOC window as the Moon's monthly "dark phase": a
time to rest, reflect, incubate and do inner or creative work rather than launch. Offer it as the positive side of
"don't start things now" (see `minor-bodies.md` §4.2).

---

## 6. General rules

### 6.1 Ascendant and angles
- Ascendant never contains a malefic (Robson); keep difficult planets out of the 1st/first quadrant (Hampar:
  Saturn = delay, Uranus = disruption, Neptune = misinformation, Pluto = something must be eliminated [Mod]).
- Benefics angular, malefics cadent (Robson, trade/profession and property rules; Hampar for surgery: Jupiter,
  Venus or Sun on the Ascendant are protective).
- **Avoid the Sun on the Ascendant** — said to undo the election unless in Aries or Leo and well aspected; **avoid
  the Moon on the Ascendant** for almost everything; both together worst (Robson ch. II).
- **South Node (Cauda)**: not on the Ascendant and not with the luminaries, esp. at a lunation (Robson). North Node
  conjunct the Ascendant is also avoided by Avelar & Ribeiro ("source of disturbance" in their example).
- **Signs of long ascension** (in the N. hemisphere Cancer → Sagittarius) are preferred for the Ascendant and Moon
  (speed and success), short ascension (Capricorn → Gemini) bring hindrance — but this rule yields to everything
  else, and Scorpio is the long-ascension sign most to avoid (Robson). *Southern hemisphere: long/short ascension
  are reversed.*
- Modality of angles: cardinal quick, fixed lasting (marriage, property to keep, business), mutable flexible
  (Robson; Hampar).
- **Dorotheus on the rising sign (CA V.2–5) [Trad].** Crooked (short-ascension) sign rising → the work is hard,
  slow and laborious unless benefics are in or aspect the Ascendant; straight (long-ascension) sign → easy unless
  malefics are there; both kinds present → mixed. **Convertible (cardinal) Ascendant** → the work is broken off
  before completion and begun again; **double-bodied (mutable) Ascendant** → another matter enters and is
  completed before the first. **Sect agreement:** by day a diurnal Ascendant (fire/air) and the Moon in a
  diurnal sign, by night nocturnal (earth/water) for both — "most excellent", especially for travel and voyages.
  (Straight/crooked reverse in the southern hemisphere, Dykes' note.)
- **Sect filter (Brennan Sect, lecture ~2:45–2:48, 3:03) [Trad revival].** Emphasise the benefic of the chart's sect
  (Jupiter in a day election, Venus at night), e.g. on the Ascendant or MC, and keep the contrary-to-sect malefic
  off the angles (Mars in a day election, Saturn at night). His example: a day wedding with Mars on the Ascendant
  ended in divorce. The engine's `elect` does not score sect — check it by hand.
- **Malefics and outer planets (Campion PA ch.19; MM6 pp.146–147).** Mars and Saturn as weak as possible unless the
  matter is theirs (a contest, a new responsibility); never applying by square/opposition to the Ascendant ruler,
  Sun, Moon or the rulers of the matter's houses. Saturn cadent unless the matter is Saturnine (building,
  administration); Uranus (and often Mars) off the angles; Uranus/Neptune/Pluto insignificant unless they signify
  the matter. Neptune in the 1st/10th suits only film, shipping or oil ventures; elsewhere it misleads (MM6).
- **Elevation (MM6 p.147):** most elections benefit from the Sun, Moon, Venus and Jupiter above the horizon.
- **Choose the rising sign for the matter** (MM6 p.146: Gemini, Virgo or Sagittarius to publish a book; §8.10 has
  her Ascendant keywords for interviews).

### 6.2 Retrograde
- Ascendant ruler must be direct (Robson: retrograde causes trouble and delay even in a fine chart).
- Natural rulers of the matter direct (Hampar). Mercury direct for any new start involving papers/news; Mercury
  retrograde acceptable only for re-doing something tried before, ideally with the Moon well aspecting Mercury
  (Hampar).
- Surgery/purchases/sales: avoid retrograde Mercury, Venus, Mars (Hampar).
- Travel: retrograde Mercury delays departure but hastens return (Robson).
- **Modern leniency (March, MM6 p.148):** interceptions are not weak, and a retrograde planet hurts an election only
  when it rules the Ascendant or the house of the matter (10th business, 7th marriage). Even then Mercury Rx can be
  sidestepped by keeping Mercury-ruled signs off the Ascendant and the matter's houses; avoid Venus Rx for weddings
  and costly purchases, Jupiter Rx ruling the 7th/9th for lawsuits. Campion (PA ch.19) is stricter: avoid
  retrogrades generally, Mercury Rx especially. Default: the traditional rule for the Ascendant ruler and the
  matter's significators; March's leniency for other planets.

### 6.3 Combustion, cazimi, under the beams

| Condition | Lilly CA | Frawley HT | Hampar EA |
|---|---|---|---|
| Cazimi (fortified) | within 17′ of the Sun | within 17½′ | — |
| Combust | within 8°30′ of the Sun, *in the same sign* | half of 17½° | within 8°; **Mars excepted** (her experience; non-traditional) |
| Under the beams | aphorism text gives 12° | up to 17½°; need not be same sign | — |

- More harmful when the Sun is applying to the planet than separating (Lilly).
- Combust significators are disabled; avoid for the matter's ruler, the Ascendant ruler and Venus (marriage).

### 6.4 Part of Fortune
- Fortify it and its dispositor, well aspected by benefics (Robson; Hampar). Good in the house of the matter or with
  the Ascendant (Hampar); weak in the 8th/12th unless the matter belongs there (Hampar).
- Robson: Fortune may be cadent, but the Moon must not be separating from it, and the Moon should not be in the 2nd,
  6th, 8th or 12th sign from Fortune (inclusive count). Fortune with the Ascendant ruler is good for profit.
- Compute Fortune with the engine (day: Asc + Moon − Sun; night: Asc + Sun − Moon — verify the engine's sect
  convention; some moderns use the day formula always).
- **Hellenistic katarchic rule [Trad]:** Hephaestio, citing Dorotheus, and a scholion ("for every katarchē one must
  observe the 4 lots") judge an inception by the four angles (Ascendant = the one acting, Descendant = the thing acted
  on, MC = the gods/higher purpose, IC = the reason and the completion of the matter), the planets' places and phases,
  and the lots of **Fortune, Daimon (Spirit), Eros and Necessity** (Greenbaum Eros pp.7, 15; the source is a ritual
  katarchē). For a traditional election, judge each lot's place and condition as you would Fortune above; formulas and
  the Eros/Necessity variants are in `lots.md` §4–4b.

### 6.5 Mutual reception
Two planets in each other's domiciles cooperate and add flexibility (Hampar). Reception between the Ascendant
ruler and the matter's ruler is one of the best links (Robson, partnerships; marriage).

### 6.6 House-by-house general rules (Robson ch. II, condensed)

| Election under… | Fortify |
|---|---|
| 2nd (money) | Jupiter and the radical Asc-ruler; put either in the 2nd unafflicted; Jupiter not combust |
| 3rd | Fortune, Moon + dispositor, 1st & 3rd and rulers |
| 4th | radical & electional 4th rulers; Moon applying to good aspects |
| 5th | radical 5th sign/ruler in the election 2nd; Jupiter/Venus aspecting 5th cusp |
| 6th | Moon in Taurus, Gemini, Virgo or Capricorn; radical 2nd-ruler in election 6th |
| 7th | 7th-ruler and Moon free of malefics and Cauda; Leo or Aquarius rising (Robson) |
| 8th | Asc, its ruler and Moon; Asc-ruler and Moon applying well to Saturn |
| 9th | radical and electional 9th rulers unafflicted |
| 10th | radical MC on election Asc; Moon, Asc-ruler, 10th-ruler fortified |
| 11th | Jupiter and Venus in the 11th; 11th-ruler well aspecting radical Asc-ruler |
| 12th | Asc-ruler and Moon unafflicted and well aspecting radical 12th-ruler |

### 6.7 Rescuing an afflicted planet
Put a planet that is badly aspected into a trine/sextile with the angles or their rulers — or, per the ancients, with
the Part of Fortune (MM6 p.149). Dorotheus' general remedy is a benefic in the Ascendant or MC (§4.2).

---

## 7. Eclipses, lunations, occultations, "critical" degrees

- **Eclipses:** avoid electing within about **one week before and after** a solar or lunar eclipse (Hampar —
  a rule of thumb, "no hard and fast rule"). Solar eclipses tend to start new directions (effects up to a year),
  lunar eclipses bring closure/emotional upsets (up to ~6 months); orb to natal points 5° (Hampar). Avoid
  Cauda with a luminary at a New/Full Moon (Robson, "possibly because it would be an eclipse").
- **Preceding lunation [Trad, Robson ch. I–III]:** if the degree of the previous New/Full Moon is dignified and well
  placed in the election, the matter is well established; its dispositor oriental and in its own sign, aspecting the
  lunation degree, is good. Some ancients also checked the Aries ingress chart and the ruling Jupiter–Saturn
  conjunction (see `mundane.md`) — the election's Ascendant and matter-significator should not be afflicted there.
- **Occultation** (Moon conjunct a planet with matching declination, i.e., actually covering it): the occulted
  planet's benefits are withheld (Venus → money/love short; Mercury → missing information) (Hampar). Useful only to
  mute a troublesome planet that is not a significator.
- **"Critical" degrees [Mod, Hampar]:** 0° (premature) and 29° (too late) on angles or for planets; "malefic
  degrees" 24° Taurus, 29° Taurus, 19° Scorpio. These lists are modern/Hampar-specific; not attested in the
  traditional sources consulted — use as minor tiebreakers at most. The traditional concern is simply late degrees
  (impending sign change, malefic terms) (Avelar & Ribeiro; Lilly).

---

## 8. Electing by purpose

Each block: houses / significators → must-haves → avoid. Sources cited inline; Hampar = modern practitioner,
Robson = compendium of medieval rules (Haly, Bonatti, et al.), Warnock = Picatrix/Ramesey, Dorotheus = *Carmen*
Book V (the oldest surviving inception rules) [Trad]; MM6 = March & McEvers, modern practitioners [Mod].

### 8.0 Purpose index (houses, moment, engine coverage)

| Purpose | House(s) | Natural significator(s) | Moment to elect | Engine `elect` |
|---|---|---|---|---|
| Marriage, commitment | 7 | Venus; Sun–Moon | the first "I do" / pronouncement | `--purpose marriage` or `relationship` (7, Venus) |
| Business launch | 10 (+11 income) | Sun, Saturn, Jupiter, planet of the trade | doors open / first customer; incorporation = state approval (noon if unknown) (MM6 p.187) | `business` / `launch` (10, Sun) |
| Contract, partnership | 7 (3 = papers) | Mercury | signed papers leave your hands | `contract` (7, Mercury) |
| Travel | 9 long, 3 road | Mercury, Moon; Mars for vehicles | setting off from home | `travel` (9, Mercury); road trip: `--for-house 3` |
| Surgery, medical | 1 + 8 (6 check-ups, 12 admission) | Mars; Mercury (health); Venus (cosmetic); Saturn (dental) | first incision / appointment | none: `--for-house 8` (or 6), then §8.5 by hand |
| Legal action | 1 v 7; 9 filing; 10 judge; 4 verdict | Jupiter, Mercury | filing | `legal` (7, Jupiter) |
| Buying/selling property | 4 (+1/7 parties, 2/8 money, 10 value) | Moon | signing and handing over the contract | `property` (4, Moon) |
| Moving in | 4 (+1) | Moon | first personal item carried in | `move` (4, Moon) |
| Goods, car, valuables | 2 (car = 3) | Venus (value); Mercury (car, contract); Mars (machinery) | money changes hands / contract signed | `money` (2, Jupiter) only approximates; check Venus/Mercury/Mars by hand |
| Job, interview, audition | 10 (+6 job, 1 impression, 5 talent) | Sun, Jupiter | arrival; leaving home if the start is uncontrolled | `job` (10, Sun) |
| Loans, debts, wills, tax, insurance | 2/8 (7 = the other party) | Jupiter (loans); Mercury (papers); Mars (tax) | signing / posting | `money` covers 2nd/Jupiter only; use `--for-house 8` for tax, insurance, wills |
| Study, exams, licences | 3 tests; 9 higher study, licences | Mercury; Jupiter (licence) | pen picked up / application sent | `study` (9, Mercury); for an exam `--for-house 3` |
| Construction, renovation | 4 (+1, 2; 10 for tall buildings) | Moon, Saturn | ground-breaking | none: `--for-house 4` |
| Favours, petitions, messages | 11 (+7, 10) | planet of the person approached | sending / arriving | none: `--for-house 11` (or 10) |
| Creative work, parties | 5 (+11) | Venus | start of the event | `creative` (5, Venus) |
| Games, contests (entertainment) | 5 (+2/8; 1 v 7) | Sun | first bet / start of play | none: `--for-house 5` |
| Conception (fertility cycle) | natal Sun–Moon angle | Moon | — | not supported |

**What the engine scores:** generic factors only — Moon phase, void, combust/under the beams, Via Combusta and
dignity; Ascendant ruler's motion, solar phase and strength; malefics/benefics angular; the house ruler's and
significator's retrogradation, solar phase and dignity; eclipses within 7 days; the hour ruler; the Moon's next
aspect. It does **not** score purpose-specific rules (angle modality, Moon-sign avoidances, retrograde
Venus/Mars by purpose, sect, Dorotheus' corruptions, Valens' nodal squares, Neptune in the 2nd/7th, etc.). Check
those by hand from the blocks below.

### 8.1 Marriage / committed partnership (7th; Venus; also Mars, Sun/Moon, Jupiter)
- Significators (Robson, traditional): man = Asc, its ruler, Sun, planet the Moon last separated from; woman = 7th,
  its ruler, Venus, planet the Moon next applies to; 10th = what passes between them; 4th = how it ends. In modern
  same-sex or non-gendered practice use Asc/7th and their rulers for the two partners.
- **Venus is the chief significator**: not cadent, combust, retrograde, in fall/detriment, or afflicted (Robson). No
  good marriage with a weak Venus; hard to be very bad with a strong one (Robson). Venus never retrograde (MM6).
- Moon waxing (ideally past first quarter — Robson), strong by sign, never VOC, last aspect positive, applying to the
  7th ruler/a 7th-house planet or to Venus/Mars (Hampar). Moon must not apply to Saturn or Mars *even by good aspect*
  (Robson); no malefic with the Moon in the Ascendant. March: no squares from the Moon at all before she changes
  sign (MM6 p.151).
- Venus–Jupiter sextile/trine or reception; Moon in a sign/term of Venus or Jupiter (Robson). Asc-ruler and 7th
  ruler in good aspect (Hampar; Ramesey via Warnock; MM6).
- Sun–Moon in good aspect; luminaries and benefics above the horizon (Hampar; MM6: three of the four will do).
  Malefics and outer planets cadent or succedent (Hampar).
- **Fixed angles** for durability (Hampar); Moon and Venus both in cardinal signs → joy does not last (Robson).
  March's rising-sign order: fixed best, then Libra, Capricorn or Cancer; Aries and mutable signs rising →
  short-lived (MM6 p.152).
- **March's Saturn/Uranus rules [Mod] (MM6 pp.152–153):** Saturn cadent (else succedent) and, if possible, no
  applying aspects to Saturn at all, conjunction included — misunderstanding or sadness when they perfect; Uranus
  off the angles, especially the 1st/7th; the Sun or Moon applying by square/opposition to Uranus marks a
  separation risk when it perfects. She times such strain by the degrees to perfection — present that as a
  stress point to prepare for, never as a forecast of divorce.
- Moon sign: avoid Scorpio (MM6; Robson's fall); Libra Moon works well, Leo Moon for strong, well-matched couples
  (MM6). Avoid Moon in Via Combusta (bad end) and combust (Robson). Avoid Moon occulting Venus (Hampar).
- **Sect (Brennan Sect):** day wedding → emphasise Jupiter, keep Mars off the Asc/MC; night → Venus, keep Saturn off
  the angles (§6.1).
- Robson's (medieval) Moon/Asc/Venus sign table for marriage — condensed: Aries bad; Taurus 0–19° good, rest bad;
  Gemini first half good; Cancer bad (except remarriage); Leo good but one party deceives about money; Virgo bad (except remarriage); Libra good for
  betrothal, bad for marriage; Scorpio first half good, second half bad; Sagittarius indifferent; Capricorn
  first 10° bad, rest good; Aquarius bad; Pisces good. *Gender-coded and archaic; use only as tiebreaker.*
- Mansions (Picatrix via Warnock): favourable for love/marriage 3, 6, 7, 8, 10, 12, 14, 17, 20, 23, 24, 26, 28; avoid
  1, 2, 4, 9, 15, 16, 18, 21, 22, 25 (see §10 for conflicts).
- Hours: Venus or Moon or Jupiter hour (Robson; Avelar & Ribeiro); avoid Sun and Mercury hours for marriage (Robson).

### 8.2 Business launch / opening (10th; Sun, Jupiter, Saturn; Venus for money; 11th = income)
- Sun, Jupiter, Saturn and the 10th ruler strong and mutually well aspected; Moon applying well to at least one of
  them (Hampar). March treats the Moon and Sun as near co-equal significators of a business (MM6 p.187).
- **The MC describes the business itself** and matters more than the Ascendant (the owner) (MM6 p.187). Put the
  planet of the trade (e.g., Mercury for a bookshop) strong/angular or its sign on the MC; direct (Hampar; MM6).
  March's trade rulers include: Jupiter publishing, banks; Mercury bookshops, doctors' offices; Moon real estate,
  restaurants, hotels; Venus gift and clothing shops; Saturn building trades, hardware; Sun jewellery, cinemas;
  Mars bakeries, gyms; Uranus airports, garages, antiques (MM6 p.186).
- **Place the Sun or the MC ruler in the house of the goal** (MM6 p.187): 11th for income, 10th for reputation, MC
  ruler in the 3rd for an information business.
- Benefic in the 10th; Venus/Jupiter/Sun in the 11th for cash flow; **Mars in the 10th** good (Hampar); **Saturn
  in the 10th avoided** (delays growth) — prefer Saturn sextile/trine the MC; Neptune in the 10th unfavourable
  unless the business is Neptunian (Hampar). March: Saturn well placed (Sun trine/sextile Saturn = organisation)
  but off the angles unless the trade is Saturnine or run by one person; Sun trine/sextile Jupiter = early success
  (MM6 p.188).
- Avoid the Moon, Sun, Saturn or MC ruler applying by hard aspect to Neptune or Pluto within ~2° — March links it to
  trouble in the first couple of years (MM6 p.188). Avoid Venus Rx, a retrograde ruler of the trade, and Mercury Rx
  if papers are signed (MM6 p.187).
- **Moon sign by trade (MM6 p.188) [Mod]:** Taurus money, steadiness; Gemini publishing; Virgo routine work; Leo
  showmanship, advertising; Sagittarius sales, travel; Capricorn organisation; Aries daring ventures; Aquarius
  electrical goods; Scorpio mortuary; Libra law firms, beauty salons; Pisces photography, liquor; Cancer
  restaurants, hotels, groceries. Hampar: Moon in Taurus good for ventures. Fixed signs on angles for permanence.
- **Visibility [Trad]:** Campion's Bombay Brasserie example was timed for the first day in eight weeks that Mercury,
  Venus and Jupiter were all out of the Sun's beams (Campion PA ch.19).
- Robson (setting up a trade): natal MC sign rising; Asc-ruler and Moon sextile/trine the rulers of the 10th and
  2nd; benefics angular, malefics cadent (unless a malefic rules the trade).
- Moment = the first public act of trading (MM6) or filing of signed papers (Hampar). Mansions for trade: 6, 7, 11,
  13, 24, 27, 28 (Picatrix via Warnock).
- Hours: Jupiter (Robson; PH-TfM "open a new business in the hour of Jupiter"); Sun for dealings with authority.

### 8.3 Contracts, agreements, partnerships (3rd/7th; Mercury)
- Mercury direct, not combust, well aspected (Hampar). If Mercury Rx cannot be avoided, keep Mercury-ruled signs off
  the Ascendant and the matter's houses (MM6 p.148).
- Robson (partnerships): Asc + ruler + planet the Moon separates from = initiator; 7th + ruler + planet she applies to
  = other party; 10th = what passes between them; 4th = end. Prefer **mutable** signs (esp. Gemini, Virgo) for the
  Moon, Asc and its ruler; fixed and cardinal signs unfavourable except Leo and Capricorn. Moon waxing in light and
  motion; Asc-ruler and 7th ruler in aspect or reception. *Tension:* this mutable preference runs against the
  "fixed for lasting" rule used for marriage and property — Robson's partnership rule is about flexibility between
  partners; for a contract meant to bind for years, weigh fixed angles instead.
- Making contracts (Robson): Moon in the Ascendant or in a sign of the same triplicity, dignified; 11th ruler strong.
- Mercury is the planet of partnerships, business and agreements (Dorotheus CA V.31): it must not be under the rays,
  afflicted or cadent.
- Hour of Mercury (signing papers) (Robson; Avelar & Ribeiro; PH-TfM).

### 8.4 Travel (3rd short/road, 9th long/air/foreign; Mercury, Moon)
- **Dorotheus (CA V.22) [Trad]:** Asc = traveller, 7th = destination, MC = the business of the trip, IC = its outcome.
  Depart with the Moon increasing (in speed; Hephaistion adds light), Mercury free of the rays and the malefics, the
  Moon not in the 6th or 12th, and neither the Asc ruler nor the Moon's ruler under the rays and cadent. Benefics on
  the Asc → the journey turns out well; in the 7th → profit at the destination. The Moon with Saturn or Mars on the
  Asc or 7th → illness, loss or quarrels on the way. Asc ruler or the Moon's ruler stationary → a long, slow stay
  abroad. Dorotheus also wants the Ascendant and the Moon in signs of the chart's sect (§6.1), "most excellent" for
  journeys and voyages.
- Robson: Asc = departure point, 7th = destination, 10th = outward circumstances, 4th = return. Moon waxing in light
  and speed, well aspected to the Sun, unafflicted (an afflicted Moon is worse than an afflicted Ascendant). Moon
  best in 10th/11th; acceptable 3rd/5th/9th; worst in 1st, 2nd, 6th, 8th, 12th. Benefic in the Ascendant or an
  angle. No malefic in the 8th or angles; Mars not in 2nd/3rd/9th. Fortify 8th (what happens on arrival), 7th
  (leaving the destination), 2nd (return home). Moon in Via Combusta or peregrine at departure → illness or loss.
- Water signs for sea voyages; fixed signs for inland journeys (Robson).
- **Road trips (Hampar EA pp.65–67) [Mod]:** moment = getting into the car and setting off. Mercury (vehicles) and
  Mars (machinery) well aligned with Venus/Jupiter for a pleasure trip, with the Sun/Saturn for business; Moon in
  Leo, Gemini or Sagittarius for recreation; easy aspects between the Moon or Asc ruler and the 3rd ruler (add the
  9th ruler for a long drive); a benefic in the 3rd, or on the Ascendant, or in the 5th/9th trine the Ascendant;
  for safety no hard aspects among Mars, Mercury and Uranus, nor from the Asc ruler or Moon to Uranus; difficult
  planets out of the first quadrant.
- Hampar [Mod], air travel → strong 9th, benefic in 9th trine Asc, avoid hard aspects to Uranus and Mars–Uranus hard
  aspects; cruises → Moon–Neptune harmony.
- **Counterweight [Mod]:** March & McEvers stopped electing trips (MM6 pp.202–203): departures are rarely under
  the client's control, malefic aspects in trip charts proved misleading (a Mars–Pluto square meant only a
  transport strike), and contorting one's schedule makes one astrology's "slave". Offer a trip election only when
  the departure can really be chosen and the trip matters.
- Mansions for travel: 1, 3, 5, 6, 7, 8, 14, 17 favourable; avoid 9, 15 (Picatrix via Warnock).
- Hours: avoid Saturn and Mars hours for journeys (Robson); Mercury/Moon/Venus/Jupiter hours acceptable for departure
  (Robson), but don't *return* home in the hours of Venus, Mercury or Moon (Robson).

### 8.5 Surgery and medical treatment (1st = patient, 8th = surgery/surgeon [Hampar]; 6th illness; Mars)
**Only elective procedures; the surgeon must agree to the time; medical advice always overrides.** March notes
operations rarely start on time — elect the day and keep the hour loose (MM6 p.199).
- **Moon not in the sign ruling the part operated on** (Robson; Hampar; MM6) — some authors add: not even aspecting
  that sign (Robson). Ascendant and its ruler also not in that sign (Robson; Dorotheus V.40). Body-part rulerships
  (melothesia, Lilly CA; see `medical.md`): Aries head/face; Taurus neck/throat; Gemini shoulders/arms/lungs; Cancer
  breast/stomach; Leo heart/upper back; Virgo bowels/abdomen; Libra kidneys/lower back; Scorpio
  genitals/bladder/rectum; Sagittarius hips/thighs; Capricorn knees; Aquarius shins/ankles; Pisces feet. March's
  modern list adds Aries upper teeth, Taurus lower teeth/thyroid/ears, Libra veins, Sagittarius arteries,
  Capricorn skin/bones/teeth (MM6 p.200).
- Where no blood is drawn (e.g., medicine), the Moon *may* be in the sign of the affected part (Robson).
- **Dorotheus (CA V.40–41), the classical source [Trad]:** avoid the Ascendant or Moon in Taurus, Virgo, Capricorn
  or Pisces; avoid the days from New Moon until she is 13° from the Sun, and the waning Moon just after the Full;
  Mars not on the Ascendant, not with the Moon, not aspecting either — and Mars with Saturn aspecting them warns of
  a complicated outcome or a repeat procedure; best a **decreasing** Moon, no malefic in the sign following hers,
  Venus or Jupiter with or aspecting the Moon/Ascendant; a Moon in a cardinal or double-bodied sign only if
  benefics aspect her. Eye treatment (V.41): Moon increasing in light and speed, with Jupiter/Venus, free of Mars.
- **Phase — authors disagree (corrected; the waning view is sourced).** Robson wants the Moon increasing in light and
  motion. Dorotheus (V.40) prefers a decreasing Moon for cutting. March (MM6 p.201): avoid the Full Moon (more
  bleeding); the New Moon phase suits many operations, but surgery on veins, arteries or the heart is best on a
  waning Moon. Hampar: avoid the Full Moon. **Default:** avoid the Full Moon and the first ~13° after New Moon; for
  vascular/cardiac procedures prefer a waning Moon; otherwise let the other factors decide. Robson's blood-letting
  rules vary the phase by temperament and age.
- Moon applying well to Jupiter or Venus, unaspected by Mars (Robson); Moon making only favourable aspects (Hampar);
  no applying Moon squares, oppositions matter less (MM6). **Moon in Scorpio unfavourable for any surgery** (MM6
  p.201). VOC Moon: acceptable for a diagnostic biopsy where one hopes nothing follows, not for removing a growth
  (MM6).
- Moon in a fixed sign preferred (secondary to keeping her out of the part's sign) (Robson).
- Fortify the sign/ruler of the affected part; Asc-ruler in the 1st or 10th, unaspected by Mars; Moon and Asc-ruler
  not cadent (Robson).
- Saturn/Mars afflictions → complications/infection, esp. with the Moon within ~12° of the Sun (Robson).
- **Mars strong and well aligned with the Moon**, free of hard aspects to Saturn/outer planets (Hampar). Mercury,
  Mars, Venus direct (Hampar; MM6: Mercury Rx → part of the procedure may need redoing; Venus Rx → no cosmetic
  surgery; Mars Rx → avoid, Mars rules surgery and surgeon, who is also the 7th). Harmonious aspects to the Sun,
  Moon, the planet of the operation, the 8th ruler or the Ascendant; a strong Jupiter protects (MM6 p.201).
  Benefic or Fortune in the 8th trine the Ascendant (Hampar). Cosmetic: Venus emphasized; dental: good aspects to
  Saturn; Moon not in Aries/Taurus for dental (Robson); anaesthetics: Neptune well aspected [Mod].
- Transiting Mars through the natal 8th (or by progression to the Sun/Asc/8th ruler) only shows surgery may be
  needed — not a warning sign (MM6 p.201).
- Starting medicine/treatment (Robson): Asc = sign of the diseased part, free of affliction; Moon not conjunct/opposite
  the rulers of the 6th, 8th, 12th; Moon in the eastern half. Avoid medicine with the Moon in the first 15° of Aquarius or of one other sign (OCR-garbled in
  the scan; unverified), or with Saturn/Jupiter/Mars aspecting her or each other. Prepare medicines outside Saturn and Mars hours.
  Laxative-type treatments (Dorotheus V.39): Moon in Libra or Scorpio, aspected by benefics.
- Robson phlebotomy/transfusion detail: Moon conjunct Saturn/Mars/Sun hinders for ±1 day, opposition ±12 h, square
  ±6 h; Moon not in Leo, Taurus or the incision's sign. Phase by temperament: sanguine New→1st Q; choleric 1st Q→Full;
  phlegmatic Full→last Q; melancholic last Q→New.
- **Routine check-ups (Hampar EA pp.86–87):** Mercury and the 6th; the Sun (vitality) well placed; 6th free of
  difficult planets; a benefic in the 1st; Asc ruler, Moon and 6th ruler well aligned; avoid the Moon in Scorpio or
  in the 1st or 6th; cardinal angles for quick results; moment = the appointment.
- Mansions for medicine: 1, 14, 22, 23 (Picatrix summary via Warnock); Picatrix per-mansion text also names 27.
- Hours: **disagreement** — Robson: Jupiter and Venus hours unfavourable for surgery, Saturn hour bad for medicine,
  Mercury hour good for taking medicine; Avelar & Ribeiro: Mars hours good for starting treatment/medication, Jupiter
  and Mercury hours good for treatments, Saturn not.
- Hospital/rehab admission (12th; Hampar): Asc-ruler, Moon and 6th/12th rulers in good aspect; Sun and Mercury
  (vitality/health) well aligned with Moon and Asc-ruler; benefic in the 1st; no Saturn affliction to the main rulers.

### 8.6 Legal action (Hampar, MM6 [Mod]; Dorotheus [Trad])
- 1st = plaintiff/you, 7th = opponent, 9th = your attorney / filing, 10th = judge, 4th + Moon's last aspect = outcome.
  Natural rulers: Jupiter (attorneys, filing), Mercury (papers); Mars, Venus, Saturn also involved.
- **Asc-ruler stronger than the 7th ruler** (Hampar; MM6 — by dignity, elevation, aspects); Asc-ruler in good aspect
  to 9th and 10th rulers (or the Moon linking them). Aries/Scorpio rising = staying power; strong Mars (Pluto [Mod])
  helps the initiator (Hampar; MM6). Mars in or ruling the 9th, well aspecting the Asc/its ruler = assertive lawyer.
- Keep Saturn out of the client's 12th — unwanted testimony surfaces (MM6 p.204). Avoid a retrograde Jupiter ruling
  the 7th, 9th or the Ascendant (MM6 p.148).
- For settlement: 1st and 7th rulers in harmony or mutual reception; a benefic in the 1st favours the plaintiff.
- **Phase (Dorotheus V.44):** from the waxing square to Full Moon is good for opening a lawsuit; from the waning square
  to New Moon favours those seeking truth and justice. The Moon opposite the Sun at an inception signals contention,
  with the junior party losing (V.6). Personal timing: file under good Jupiter transits (Ebertin, §3.1).
- Moment = filing of the complaint. Mansions: Robson's (non-Picatrix) list names 15, 18, 19, 25, 27 for beginning
  lawsuits; Picatrix phase rule favours lawsuits and claims in the waxing half (Warnock).
- Confidence: March had only two lawsuit elections to test (MM6 p.204); say the rules are thinly tested.

### 8.7 Buying / selling property (4th = property; 1st/7th = parties; 10th = price/value)
- Robson: Asc + ruler + planet the Moon separates from = buyer; 7th + ruler + planet she applies to = seller;
  4th + ruler + Moon = the property; 10th = price. Fortify 4th, its ruler, the Moon, Sun and their dispositors; none
  retrograde, in detriment/fall, or aspected by malefics — **Mars aspects especially** (property soon lost). Fixed
  sign rising; Moon in Cancer or Taurus well aspecting the Asc and the 4th and 2nd rulers; 7th ruler applying to the
  Asc-ruler (buyer advantage). Taurus, Leo or Aquarius on the 4th cusp; benefics in angles; no retrograde planets
  on angles. Dorotheus (V.10–11) uses the same angles (Asc buyer, 7th seller, MC price, IC the property); for land:
  IC = the soil, MC = trees, 7th = crops, Asc = its cultivation.
- Hampar (EA pp.67–71): rulers of 1st, 4th, 7th and Moon in good mutual aspect; avoid hard aspects from
  Mars/Saturn/outers; difficult planets off the angles and out of the 1st, 2nd, 4th, 7th; fixed angles to keep,
  cardinal angles for a quick sale; avoid retrograde Mercury, Venus, Mars; Moon in Taurus/Cancer. **The 10th shows
  the property's current value** — planets there describe its worth (Saturn there depreciates it); Neptune in the
  4th warns of water damage or leaks (or describes waterfront property). Primary moment = handing the signed
  contract to the agent (or posting it); secondary moments worth electing = listing with a broker, putting up the
  sign, making the verbal offer.
- March: avoid Saturn in the 12th when buying houses or land (a hidden defect surfaces later); avoid Mercury and Venus
  Rx for the purchase (MM6 pp.146, 169).
- Renting/letting (Robson): for the tenant's advantage let the 7th ruler apply to the Asc-ruler; for the owner's,
  the reverse; Jupiter and Saturn in good mutual aspect keep both faithful.

### 8.8 Moving in (4th + 1st; Moon)
All three main sources agree on the core: fixed signs if the client means to stay, the Moon strong, the Ascendant
ruler linked to the 4th ruler, and malefics (and Uranus) off the angles.
- **Robson (EA pp.136–138):** own home → Ascendant and Moon in fixed signs; rented → mutable. Fortify Asc + ruler,
  Moon + dispositor, Fortune + dispositor, the 2nd and 4th + rulers; Moon waxing and well aspecting benefics in the
  4th or 1st; 2nd ruler strong, above the horizon, well aspecting the 7th/8th rulers (the new place). Taurus or Leo
  on the 4th = a sound, dry house; avoid Scorpio on the 4th (pests, drainage — worse with Mars aspecting). Taking
  possession: Moon in her greatest dignity, aspecting Jupiter or Venus and the 4th and 2nd rulers, untouched by
  Saturn/Mars; fixed sign rising; no Saturn or Mars in the 7th; Asc and 7th rulers in good aspect/reception; if
  Mars rules the Ascendant keep it out of the 2nd and unaspected to the 2nd ruler.
- **Hampar (EA p.72):** moment = opening the door and carrying in the first item; the Moon co-rules the client and
  the home; easy aspects between the Asc ruler and the 4th ruler; a fixed Moon or fixed angles to stay; Uranus not
  angular.
- **March (MM6 pp.168–169):** moment = the first personal object moved in; Moon rules as usual (no squares, no VOC);
  Asc ruler trine/sextile/conjunct the 4th ruler; fixed Ascendant unless the stay is temporary; Saturn, Mars and
  Uranus cadent rather than angular (her case: Uranus in the 4th of a move chart → weeks of electrical mishaps);
  luminaries and benefics elevated; Mercury/Venus Rx matter for buying a house, not for moving in.
- Personal timing: Uranus transits to the natal Asc/MC favour a change of residence (Ebertin, §3.1).

### 8.9 Buying vs selling goods; valuables; cars
- **Robson:** *buying cheaply* — Moon waning, in a sign of short ascension, separating from malefics and applying to
  benefics; Mercury fortified. From Full to last quarter good for buying; last quarter→New for things to keep
  secret. *Selling dear* — Moon waxing, in a sign of long ascension, fast, joined to benefics; first quarter→Full
  best. Keep Moon and Mercury free from Mars (wrangling). Robson notes a contradictory older sign rule and rejects
  it as likely a transmission error.
- **Dorotheus (CA V.10, V.44) [Trad]:** the Moon = the goods, the planet she separates from = the seller, the one she
  applies to = the buyer and the price; benefics or malefics joined to any of them bring joy or trouble to that
  party. Price by the Moon's motion: ascending in latitude (toward the northern limit) and fast → one buys dear;
  descending, slow and waning → one buys cheap. By phase: emergence from the beams → waxing square = a fair price;
  waxing square → Full = good for selling (and for opening lawsuits); Full → waning square = good for the buyer;
  waning square → New = for those seeking truth and justice. Agrees with Robson on the two middle quarters and adds
  "fair price" for the first.
- **Valuables, jewellery (Hampar EA pp.54–57):** Venus strong and aligned with the Asc ruler and the Moon; the Sun,
  Venus or Jupiter in the 2nd raises the item's value; waning Moon to buy cheaper, waxing to sell higher; Moon well
  aspected to Mercury for smooth negotiation; **keep Neptune out of the 2nd and 7th** (misrepresentation, unfair
  price). Her diamond case: Neptune retrograde ruling the 7th — the seller misgraded the stone, and an independent
  appraisal saved the deal; mutable angles eased the compromise.
- **Cars (Hampar EA pp.58–60; MM6 pp.181–182) [Mod]:** Mercury (vehicles, contract), Mars (machinery) and Venus
  (purchase) direct and well aligned with the Moon or Asc ruler; avoid Mercury Rx and Mars Rx (anything
  mechanical). Moment = signing the contract (a car built to order, or financing) or the money changing hands (a
  used car). Waning Moon lowers the price; fixed Moon to keep the car long. March: the buyer's (Asc) planets
  stronger than the seller's (7th); 3rd ruler (the car) and 2nd ruler (money) in easy aspect to the Ascendant or
  each other = a sound buy at a fair price; for a luxury car Venus direct and flowing to the Ascendant.

### 8.10 Employment, interviews, auditions (10th; 6th = the job; 1st = impression)
- Robson: luminaries dignified or at least unafflicted by malefics; Jupiter in the 1st and Sun in the 10th; 7th and 2nd
  houses free of malefics. Hampar: strengthen 6th (job, co-workers) and 10th (career).
- **Job interview (MM6 pp.204–205) [Mod]:** a day with no Moon squares before she changes sign; Jupiter or Venus in
  the 1st or a well-aspected Asc/Asc ruler; Asc and 6th (the job) in positive aspect; MC or its ruler (the boss)
  harmonious with the Ascendant. Choose the rising sign for the impression wanted: Aries assertive, Taurus
  steadfast, Gemini alert, Cancer dedicated, Leo dramatic, Virgo neat and careful, Libra charming, Scorpio assured
  and incisive, Sagittarius easy-going, Capricorn organised, Aquarius quick with new ideas, Pisces sensitive and
  imaginative. Interviews rarely start on time — say so.
- **Audition / casting call (Hampar EA pp.46–49):** 1st (impression) + 5th (talent) + 7th (the judges) + 10th
  (success). Leo rising or a Leo Moon for recognition; Venus, the Sun or Jupiter in the 1st, or the Asc ruler in the
  5th trine the Ascendant; the Moon applying to the 5th and 7th rulers; difficult planets out of the first
  quadrant. If the start time cannot be controlled, elect the moment the client leaves home.
- Approaching an employer or official for a favour: §8.14. Personal timing (Jupiter/Saturn to Sun, Asc, MC): §3.1.

### 8.11 Money matters: loans, debts, wills, tax, insurance (2nd/8th; 7th = the other party)
- **Borrowing and lending (Robson EA pp.81–84):** Asc = borrower, 7th = lender, Mercury and the Moon = the thing lent
  (the Sun instead if the Moon is within 17° of him). Asc and 7th rulers in good aspect or reception (or the 7th
  ruler in the Ascendant). Moon not in 15° Libra–15° Scorpio; neither the Moon nor the Ascendant in the first degree
  of Gemini, Leo or Sagittarius (Dorotheus V.21 gives the same signs). Never lend in Saturn's hour, with Jupiter
  afflicted, or with Jupiter within 17° of the Sun. *To borrow money:* fortify the 2nd ruler and the 2nd cusp (natal
  and electional) and Jupiter; Moon waning; Jupiter or Venus aspecting the Ascendant or the Moon and not cadent; Moon
  unafflicted (Mars → pressure and quarrels; Saturn → delay or failure). Fixed angles with the Asc ruler, Moon and
  2nd ruler in fixed signs → the money lies idle a long time; cardinal → spent quickly.
- **Dorotheus (CA V.21) [Trad]:** Asc = the creditor (owner of the money), 7th with the Moon and Mercury = the debtor.
  Take on debt with the Moon in Leo, Scorpio, Sagittarius, Aquarius or Pisces, waning, and Jupiter, Venus or Mercury
  aspecting the Ascendant and/or the Moon (both together is stronger). Mercury with Saturn → confusion or deception
  in repayment; Mercury with Mars → disputes. *Disagreement:* Robson's Asc = borrower vs Dorotheus' Asc = creditor —
  default: the Ascendant is always your client, whichever side.
- **Recovering money owed (Robson):** fortify the natal Asc ruler and Jupiter, one of them in the 2nd, dignified and
  well aspected; the 8th ruler applying well to the Asc ruler or the 2nd ruler — failing that, Asc ruler and 2nd ruler
  in mutual reception.
- **Signing a will:** Robson (EA pp.85–86) — Ascendant, its ruler and the Moon in fixed signs (cardinal → soon
  altered); Moon waxing and slow; the Asc ruler and Moon applying to good aspects (Robson's glyphs are OCR-garbled;
  the readable one is Saturn). For the heirs: a sign of Jupiter or Venus on the 8th cusp, or the 8th fortified and
  aspecting/in the terms of Jupiter or Venus; the 8th ruler in reception with the 2nd or Asc ruler. Dorotheus (CA
  V.43, with Dykes' correction) — avoid a convertible sign for the Ascendant and Moon (the will gets changed); Moon
  waxing, slow, north/ascending in latitude, applying to a planet at its station, not under the rays; keep Mars away
  from the Moon and the Ascendant and its squares (the will contested, altered or lost); Saturn there delays
  completion. **Wills made in illness** (both authors read the testator's life or death from the same election):
  Dorotheus V.43,2–6 (Dykes printed pp.323–324) — the Moon applying to a planet at its station that is under the rays
  "indicates sudden death" (not if that planet is in another sign and leaving the rays); Mars with the Moon, in the
  Ascendant or its square or opposition, or aspecting the Moon or Ascendant → "the sick person will die from that illness
  of his", and the will is overturned, rewritten or stolen; Saturn there instead → the will is delayed but completed
  and not overturned; Venus or Jupiter there → "some of the lifespan of the will's owner will remain, and he is going to
  alter the will". Robson (EA p.86, "a will made in emergency during illness") agrees: the Moon slow, unaspected,
  combust or under the beams → "the testator will die and the will remain unaltered", especially with the Moon
  conjunct Mars (glyph garbled; Mars per Dorotheus), with a danger the will is lost or stolen; Saturn so placed and not
  aspecting the Ascendant → "the testator will live" and the will stands (altered if Saturn afflicts the Ascendant);
  Jupiter or Venus so placed → "the testator will recover, and subsequently revoke the will". Report as the authors'
  readings; health questions close with the doctor referral.
- **Tax filing (Hampar EA pp.98–100) [Mod]:** 8th and Mars (traditional ruler; Pluto modern) = the tax authority;
  moment = submitting/posting the return. Difficult planets out of the 1st, 8th and first quadrant; easy aspects
  among the Asc ruler, the Moon and the 8th ruler; the Sun, Venus or Jupiter in the 8th aspecting the Ascendant or
  its ruler protects; the Moon or Asc ruler in the 12th keeps a low profile. Frame it as a smooth, uneventful filing
  — never as evasion. A VOC Moon suits a filing you hope draws no follow-up (MM6 p.146).
- **Insurance claims (Hampar EA pp.101–102):** 8th = the insurer, 7th = the other party/agreement, 9th and Jupiter =
  adjusters, 2nd = the client's money. Asc ruler and Moon favourably aligned with the 7th and 8th rulers; **Mars and
  Venus** (rulers of the money houses) in good mutual aspect; a benefic in the 2nd aligned with the 8th ruler, or the
  Moon applying well to a planet in or ruling the 8th; Libra Moon, Libra rising or Libra on the 7th favours a
  settlement.

### 8.12 Study, examinations, licences (3rd tests; 9th higher learning, licences; Mercury)
- **Exams (Hampar EA pp.62–64) [Mod]:** Mercury strong by sign (dignity or exaltation), well aspected and **direct** —
  retrograde only for a retake, and then with the Moon well aligned to Mercury. Licences add Jupiter and the 9th.
  Reinforce the 3rd (9th for a licence) with a benefic aspecting the Asc or its ruler; link the 1st to the 3rd/9th by
  applying aspects (the Moon can make the link); bring in the 10th (success) if possible; keep malefics out of the
  3rd/9th (Saturn delay, Uranus complications, Pluto loss). The 4th ruler aspecting the 1st or the matter's ruler
  confirms the result. Moment = picking up the pen; for a postal/online submission, sending it.
- **Starting a course or serious study (Robson EA pp.89–92):** human signs rising and holding the Moon; Moon waxing and
  not descending in latitude, conjunct or well aspecting a strong, dignified Mercury; Mercury well aspecting the Asc
  ruler; the Asc ruler in or entering the 10th; the 9th and 10th rulers aspecting the Ascendant; the 9th ruler in
  reception with the Asc ruler. For serious or religious study also fortify the 3rd and its ruler, the Sun and
  Jupiter; luminaries in Sagittarius or Pisces, or one of those signs rising.
- **Sending a child to school (Robson EA p.124):** fortify Mercury, the Moon and the 9th ruler in both the natal and
  electional charts; the Moon well aspected (conjunction, sextile, trine), ideally in Gemini or Virgo.
- Mansion 5 favours students learning a trade (Picatrix, §10.3). Personal timing: good Jupiter, Uranus or Saturn
  transits for exams (Ebertin, §3.1).

### 8.13 Construction and renovation (Robson EA ch. XIII)
- Fortify the Asc and its ruler, the Moon and her dispositor, the planet she applies to, the 4th and 2nd and their
  rulers (the 10th too for a tall building). Significators above the horizon (the Moon may be in the 3rd or 5th if a
  benefic or significator above the horizon aspects her); Fortune angular with a strong dispositor.
- Moon waxing in light and speed, free of Saturn and the South Node, applying to Jupiter. **Saturn not in the 1st or
  4th** (work hindered, the building stands empty or keeps needing repairs); no Mars affliction to the
  significators. South Node best in the 12th, never in the 1st, 2nd or 4th (North Node may be anywhere).
- Best of all: the Moon in Aquarius, or Aquarius rising with the Moon, Jupiter and Venus aspecting the rising degree.
- Demolition reverses all of this (Haly via Robson). Saturn may be angular for Saturn-ruled matters such as building
  (MM6 p.146). Picatrix construction mansions: §10.2.

### 8.14 Favours, petitions, applications, reconciliation, social occasions, pets
- **Asking a favour / petitioning an authority (Robson EA pp.99–103):** fortify the 11th and its ruler, the Asc and its
  ruler, Fortune and its dispositor. The 7th ruler (the person approached) applying to the Asc ruler or Ascendant;
  the Moon separating from the 7th ruler and applying to the Asc ruler, received by the 11th ruler and by the planet
  of the thing sought. Use the planet of the person approached: Saturn elders; Jupiter judges, lawyers, clergy,
  doctors; Venus women; Mercury writers, editors, clerks; the Sun or 10th ruler bosses and officials. With
  officials: Jupiter in the 1st in good aspect and reception with the 10th ruler (or the 10th ruler in/aspecting the
  Ascendant), the Moon in the 10th unimpeded, Saturn and Mars not angular. Your significator must be in good aspect
  or reception with theirs.
- **Sending an important message, application or email (Robson EA pp.150–152):** the Moon applies to the significator
  of the recipient (4th ruler father, 7th spouse, 10th a superior…) and that planet receives the Moon or the Asc
  ruler. To superiors: the Moon in aspect with reception to the Sun or 10th ruler, which stands in the 1st, 10th or
  11th (3rd, 5th, 9th second-best); the Moon not in Gemini or Pisces. Letters and ingenious work: the Asc ruler
  fortified; Mercury dignified, direct, aspecting the Ascendant, its ruler and the Moon; the Moon in Gemini applying
  to Mercury, Venus or Jupiter. **Confidential matters:** the Moon in Scorpio below the horizon, under the beams but
  not combust, separating from the Sun and applying to a benefic; the Asc and its ruler not aspecting the Sun
  (agrees with Dorotheus V.6 on the hidden Moon).
- **Reconciliation (Robson EA pp.96–97):** take the other person's house (3rd sibling/neighbour, 4th father, 10th
  mother, 7th spouse, 5th child, 6th employee); fortify the Asc and its ruler, the Moon and her dispositor, that house
  and its ruler; its ruler conjunct or in good aspect **with reception** to the Asc ruler. Fortify Venus for women,
  Saturn for elders or superiors, Mars for equals, Mercury for young people.
- **Joining a club or association (Robson EA pp.97–98):** the Asc ruler applying to the 11th ruler (or the reverse),
  in reception, or the Moon translating light between them. **Parties:** fortify the 5th and 11th and their rulers;
  Ascendant or Moon in Leo or Libra, well aspecting Venus; no angular malefics (Mars quarrels, Saturn tedium). For a
  garden party strengthen Jupiter rather than Venus — a strong Venus risks rain.
- **Pets (Hampar EA pp.82–85):** the 6th and Mercury (small animals, papers); moment = signing papers, paying, or taking
  possession; Mercury direct and strong, aligned with the Asc ruler and the Moon; strengthen the 6th (Sun, Venus or
  Jupiter there, or Mercury there aligned with the Moon); easy aspects between the 6th and 11th rulers (the 11th = the
  pet's health, 6th from the 6th); 1st and 7th rulers aligned if bought from someone.

### 8.15 Games, contests, gambling — entertainment only
Never advise staking money because of an election. Hampar herself says winning must be shown in the natal chart and
activated by transits first, and that otherwise the potential for loss is magnified; Campion says the astrologer who
bets needs a sense of humour (PA ch.20).
- **Hampar (EA pp.75–82) [Mod]:** cast for the place of play; moment = the first bet, throw or pull. The Sun strong
  and well aligned with the Ascendant and Moon; the Moon applying to the 5th ruler or a 5th-house planet; the Sun,
  Venus, Jupiter or Moon (or the natal Asc ruler) in the 5th trine the Ascendant; Fortune in the 5th trine the
  Ascendant or on the Asc/2nd/8th cusp; Saturn out of the 2nd, 5th, 8th and 11th. She reports hard aspects among the
  2/5/8/11 houses — supported by soft ones — and Uranus contacts at big wins.
- **Robson (EA pp.153–156) [Trad]:** Asc = challenger, 7th = opponent; fortify the side to be favoured; Ascendant,
  its ruler and the Moon cardinal → a short contest, fixed → long, mutable → medium; the Moon applying to a benefic
  then a malefic → wins first, loses later (and the reverse); a benefic on the Ascendant favours the starter.
- Judging (not electing) a contest from its start chart: Campion's event-chart method in `horary.md` §14.2.

### 8.16 Conception and fertility timing — March (MM6 ch.10) [Mod]; handle with great care
- Offer alongside medical care, never as contraception: March calls the cycle "totally unreliable" for birth
  control (MM6 p.207). Report chances as she does, without promising conception. On choosing the baby's sex by the
  Moon's sign at conception her verdict is "maybe" at best (p.213), so state that confidence if asked; she found no
  link between the conception chart and the child's birth chart (p.213). Horary fertility and pregnancy questions:
  `horary.md` §14.2; natal children rules: `natal-synthesis.md` §2.16.
- **Robson's traditional conception election** (EA pp.121–122, "Conception", after older sources) [Trad]:
  significators are the Ascendant, the 5th and their lords, and the Moon and her dispositor; fortify them and put them
  in **masculine signs for a boy, feminine signs for a girl**. If the sexes balance, use the lord of the hour and the
  planet the Moon applies to; still equal → "an hermaphrodite may be born"; double-bodied signs → likely twins. For a
  boy also: fixed signs on the angles, a masculine sign of long ascension rising unafflicted, strong benefics, no
  malefic or feminine planet angular, strong luminaries with the Moon in good aspect to the Sun, and the Ascendant
  lord fortunate in the 7th–10th months after conception. "According to the ancients" odd planetary hours favour a male,
  even hours a female. **Speed and hindrance:** Venus and the Moon weak or afflicted → conception hindered; for quick
  conception the Moon rising, Moon and Ascendant strong, and Jupiter on the 10th cusp well aspected (failing that, on the
  11th or 5th cusp sextile or trine the Ascendant, its lord or the Moon), the Moon or Ascendant lord in the 5th within
  5° of the cusp; the Moon in Gemini, Leo or Virgo applying to or aspecting a malefic (glyph garbled) and unaspected by
  Jupiter hinders it. Some sign and planet glyphs on these pages are OCR-garbled; only readable rules are given.
  **Marriage charts** (pp.118–120): Jupiter or Venus in the 10th at the wedding "is said to indicate immediate
  conception"; benefics in the radical MC at the time of marriage → issue in the first year; the natal 10th lord in the
  9th → no conception in the first month. March rates sex choice by the Moon's sign "maybe" at best (above): give both.
- **Jonas cycle:** the "astrological fertility" peak recurs whenever the transiting Moon–Sun elongation equals the
  woman's natal elongation E = (λMoon − λSun) mod 360° — about every 29.5 days, 13 times a year (the transiting
  Moon falls about one sign later each month). Find the instants from the ephemeris (engine Moon/Sun longitudes);
  the engine has no dedicated command.
- March narrows the window to about ±6–7 h around the peak, reads the Moon's applying aspects in that chart (avoid
  the Moon square Mars or Uranus, or opposite Saturn; she finds Moon–Pluto conjunctions acceptable), then the
  chart's aspects to the natal chart. When natural ovulation drifts toward the peak, skipping a month sometimes
  helped; for assisted procedures she chose within the clinic's window, as close to the peak as possible, and timed
  the implantation (MM6 pp.217–219).

### 8.17 Planting, gardening, harvesting (Campion PA ch.22) [Trad, folk]
- **Plant by its ruler:** sow or plant when the plant's ruling planet is strong — in dignity, ideally in the 6th, with
  applying trines to the Moon, Jupiter or Venus (Campion's example: ginger, a Mars plant, with Mars in Aries, Scorpio
  or Capricorn). Take the best compromise available.
- **Moon phase:** traditions differ between sowing near the New Moon (the more common rule) and near the Full Moon;
  some sow root crops only in the waning Moon. Harvest for **storage** near the New Moon (driest) and for **eating
  fresh** near the Full Moon (most succulent). Avoid eclipses for sowing (Campion reports they can inhibit germination).
- **Moon sign (tropical tradition):** water signs are best for sowing and germination; earth signs, especially Taurus
  and Capricorn, suit root crops; air signs are indifferent; fire signs are harmful.
- **Excluded:** Maria Thun's biodynamic calendar (root/leaf/flower/fruit days by the Moon's element) uses the
  **sidereal** zodiac and its constellation boundaries (Campion PA p.284). This skill is tropical, so do not compute or
  recommend Thun days; mention them only if the user asks, and say they use a different zodiac.
- Campion's "evidence" paragraph (sap flow, water uptake and metabolism peaking at Full Moon) cites no studies in
  this text; present it as his report, not as established science.

### 8.18 Frawley's "horary election" shortcut (when no full election is possible)
Take the horary chart for "When should I…?", identify the one relevant ruler (Lord 1, 5, 10…), find when it next
gains strength (enters dignity, joins a benefic/the North Node, leaves combustion), and convert the degrees to time
units as in horary timing. Do *not* cast a new chart for the chosen day — that is a full election and needs the
birth chart. Expect day-level, not minute-level, precision (Frawley HT).

---

## 9. Planetary days and hours

### 9.1 Day rulers and the Chaldean order
- **Chaldean order** (slowest → fastest): Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon (Robson; Avelar &
  Ribeiro; PH articles).
- **Day rulers:** Sunday Sun · Monday Moon · Tuesday Mars · Wednesday Mercury · Thursday Jupiter · Friday Venus ·
  Saturday Saturn.
- The **1st hour after sunrise** belongs to the day's ruler; each following hour takes the next planet in Chaldean
  order, cycling continuously through day and night. The 25th hour (next sunrise) lands on the next weekday's ruler
  (Sun → Moon → Mars → Mercury → Jupiter → Venus → Saturn), which is why the weekdays have that order.
- **The planetary day begins at sunrise**, not midnight: hours between midnight and sunrise belong to the *previous*
  weekday's sequence (PH-TfM; Robson).

### 9.2 Algorithm (unequal / temporal hours)
Inputs: moment *t* (UTC), latitude φ, longitude λ, (elevation optional).

```
1. Compute sunrise/sunset events around t for (φ, λ):
     SR0 = the latest sunrise ≤ t
     SS0 = the first sunset after SR0
     SR1 = the first sunrise after SS0
2. Weekday W = local civil weekday of SR0 (the date on which that sunrise occurs, local time).
   day_ruler = {Sun:Sun, Mon:Moon, Tue:Mars, Wed:Mercury, Thu:Jupiter, Fri:Venus, Sat:Saturn}[W]
3. If SR0 ≤ t < SS0 (daytime):
       L_day = (SS0 − SR0) / 12            # length of one day-hour
       n = floor((t − SR0) / L_day)       # 0..11
   else (night, SS0 ≤ t < SR1):
       L_night = (SR1 − SS0) / 12         # length of one night-hour
       n = 12 + floor((t − SS0) / L_night) # 12..23
4. CHALDEAN = [Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon]
   hour_ruler = CHALDEAN[(index(day_ruler) + n) mod 7]
5. Hour number for display = n+1 (1–12 day hours, 13–24 = night hours 1–12).
   Start of hour n: SR0 + n·L_day (day) or SS0 + (n−12)·L_night (night).
```
- Shortcut: 1st night hour ruler = CHALDEAN[(i+5) mod 7] (e.g., Sunday night begins with Jupiter — matches Avelar &
  Ribeiro's worked example for Sunday 1 Jan 2006).
- Day-hours and night-hours are equal (~60 min) only near the equinoxes; in summer day-hours are long and night-hours
  short, reversed in winter (PH-TfM; Avelar & Ribeiro example: winter Lisbon-type day-hour 47m36s, night-hour
  1h12m25s).
- Daylight-saving time is irrelevant if sunrise/sunset are computed as absolute instants.

**Day sequences (hour 1 → 24):**

| Day | Hours 1–7 (repeats: 8–14, 15–21, then 22–24 = first three) | 1st night hour (13) |
|---|---|---|
| Sun | Sun, Venus, Mercury, Moon, Saturn, Jupiter, Mars | Jupiter |
| Mon | Moon, Saturn, Jupiter, Mars, Sun, Venus, Mercury | Venus |
| Tue | Mars, Sun, Venus, Mercury, Moon, Saturn, Jupiter | Saturn |
| Wed | Mercury, Moon, Saturn, Jupiter, Mars, Sun, Venus | Sun |
| Thu | Jupiter, Mars, Sun, Venus, Mercury, Moon, Saturn | Moon |
| Fri | Venus, Mercury, Moon, Saturn, Jupiter, Mars, Sun | Mars |
| Sat | Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon | Mercury |

So the day ruler also rules hours 8, 15 and 22 (Lilly: Thursday's Jupiter rules the 1st and 8th hours after sunrise).

### 9.3 Sunrise/sunset caveats (state which convention you use)
- **Standard almanac convention:** Sun's *upper limb* touches the horizon with mean refraction → Sun's centre at
  altitude −0°50′ (−0.833°). Using the geometric centre at 0° instead shifts sunrise later / sunset earlier by a few
  minutes (more at high latitude). Historical tables (Lilly's planetary-hour tables by Sun's place, CA) are
  approximations; modern software usually uses −0.833°. Differences only matter near hour boundaries — avoid electing
  within a few minutes of a boundary.
- Elevation and local horizon (mountains) change visible sunrise; conventional practice ignores them.
- **Polar day/night:** above ~66.5° latitude there may be no sunrise or sunset → temporal hours are undefined.
  Options: fall back to equal 60-minute hours from local midnight/noon, or use the nearest latitude with events;
  flag to the user.
- **Variant division [Robson]:** some moderns split day at local noon and night at midnight (six hours in each half).
  Robson considers the difference electionally minor; the standard is 12 equal parts sunrise→sunset and
  sunset→sunrise.
- Weekday edge case: a moment at 03:00 Tuesday local belongs to **Monday's** planetary day (night hours of Monday).

### 9.4 How to use hours
- Hours are a **supplementary** layer; they never replace a sound chart (Robson). Choose an hour whose ruler suits
  the matter **and is itself in good condition** (dignity, angularity, speed, aspects) — a debilitated ruler spoils
  its hour (Avelar & Ribeiro; Robson: "if the Sun is afflicted avoid Sun-matters in its hour" — applies to all).
- Day ruler gives the general tone; hour ruler is more specific and weightier for the moment (Avelar & Ribeiro).
  Day + hour pairs [Mod] (PH-TfM): Mars day + Sun hour to finish a stalled project; Saturn day + Venus hour to
  change a habit (discipline plus ease); Jupiter day + Mercury hour (or the reverse) for consultations and teaching.
- **Personalise by the natal chart [Mod] (PH-TfM):** if the client's natal Venus is badly configured, a Venus hour may
  bring laziness or naivety rather than romance — choose another suitable planet. This extends the "ruler in good
  condition in the sky" rule above to its natal condition; a modern practitioner heuristic.
- Avelar & Ribeiro also use the hour ruler in horary as a validity check (hour ruler with no link to the
  Ascendant-ruler/chart = question poorly framed).

### 9.5 Hour significations (comparison)

| Hour | Good for (consensus) | Avoid / notes | Disagreements |
|---|---|---|---|
| **Saturn** | long-term, patient work; land, property, agriculture, mines, antiques; organizing, tedious tasks, contemplation | borrowing, journeys, new clothes, haircuts, medicine; illness begun here is long (Robson); treatment, authorities, construction, partnerships/marriage (Avelar & Ribeiro) | Robson: good to *deal in* land/houses; Avelar: bad for construction |
| **Jupiter** | almost everything: lawyers, doctors, clergy, bankers, favours, loans, employment, social events, engagement, opening a business | Robson: not for boarding ships, buying animals, surgery | Avelar: good for medical treatment, construction, travel |
| **Mars** | force, fire, metals, competitive/physical effort, dealings with soldiers/surgeons | most things, esp. journeys (Robson); negotiations, travel (Avelar) | **Avelar & Ribeiro: good for starting treatment/medication**; Robson: unfortunate for most purposes |
| **Sun** | preferment, authorities, public visibility, speaking, promotions | buildings, moving in, new clothes, spending, love/courtship/marriage (Robson; PH-web) | Avelar: neutral for business, marriage, construction |
| **Venus** | love, courtship, marriage, women, arts, pleasure, adornment, reconciliation | surgery, new clothes (Robson); serious hard work (Avelar); returning home | — |
| **Mercury** | buying/selling, writing, signing, study, school, messages, medicine (Robson) | marriage (Robson: never), buying land, hiring, re-entering home after a journey | Avelar: good even for marriage proposals and treatments |
| **Moon** | courtship/marriage, domestic matters, hiring servants/staff, advertising, opening shops, water travel, short-lived things | buying animals, building, lending, medicine, clothes (Robson); lending/borrowing, binding contracts (PH-web) | Avelar: favours swift but not stable undertakings |

---

## 10. Lunar mansions (28, Western/Arabic, tropical)

### 10.1 Frame and computation
- **Use the tropical, equal mansions:** 28 equal divisions of 360°/28 = **12°51′25.714″** each, mansion 1 starting at
  **0° Aries tropical** (Warnock MM ch. I & App. A; Avelar & Ribeiro). Warnock notes these standardized tropical
  mansions are what the Arabic/Latin tradition and Picatrix used; the irregular star-based ("constellational")
  mansions exist but he does not use them.
- **Mansion index** = floor(λMoon_tropical / 12.857142857°) + 1. Each lasts roughly a day (Moon's mean motion ~13°/day,
  so 0.8–1.2 days depending on her speed). Compute the Moon's longitude with the engine; times of ingress follow from
  the Moon's ephemeris.
- Every 7th boundary falls exactly on a cardinal point (0° Aries/Cancer/Libra/Capricorn) — each quadrant holds 7
  mansions.
- **Do not use Robson's mansion starting degrees**: he starts mansion 1 at a precessed constellational point
  (~19° Aries in his era) — a sidereal-type frame excluded here. His *significations* (below, "Robson") are
  included as a secondary opinion only.
- **Warnock text error:** the printed 14th-mansion boundary ("24 Libra to 4 Scorpio") is wrong; by his own scheme it
  is 17°08′ Virgo – 0° Libra. Warnock rounds boundaries down to whole minutes (12°51′, 25°42′, 8°34′…).
- **Avelar & Ribeiro's table** pairs a "sidereal" and "tropical" number (offset of two) and gives significations that
  differ from Picatrix (e.g., their "Many Little Ones" = tropical 3 "avoid weddings and water journeys", whereas
  Picatrix calls mansion 3 good for sea travel and marital love). Treat mansion delineations as **source-dependent**;
  default to Picatrix (Warnock).
- Picatrix's "Indian sages" remark notwithstanding, these are Arabic/Latin Western mansions; no nakshatra material is
  used here.

### 10.2 Picatrix election lists (Warnock MM ch. IV, summary from Picatrix I.4)

| Purpose | Auspicious mansions | Inauspicious |
|---|---|---|
| Journeys / travel | 1, 3, 5, 6, 7, 8, 14, 17 | 9, 15 |
| Love & friendship | 3, 6, 7, 8, 10, 12, 14, 17, 20, 23, 24, 26, 28 | 1, 2, 4, 9, 15, 16, 18, 21, 22, 25 |
| Medicine | 1, 14, 22, 23 | — |
| Trade & business | 6, 7, 11, 13, 24, 27, 28 | — |
| Construction | 6, 11, 13, 17, 18, 21, 25 | buildings & cities: 2, 4, 6, 24 |
| Harvest & growth (also personal/spiritual growth, per Warnock) | 2, 12, 13, 19 | 9, 14, 16 |
| Finding treasure | 2, 4, 18 | — |
| Securing / captivity (binding, keeping) | 2, 3, 8, 12 | — |
| Liberation (release) | 13, 16 | — |
| Pest control | 4, 7, 8 | — |
| Streams/fountains | — | 2, 4 |
| Crops & trees | — | 6, 14, 16 |
| Ships | — | 12, 19 |

Note the summary list has internal tensions (e.g., 6 is "good for construction" yet "bad for buildings and cities";
the 12th mansion's own entry does not mention love). Use the per-mansion entries below for nuance.

**Rules for using mansions (Warnock MM ch. IV, from Picatrix):** check the Moon's phase as well — waxing for
increase, waning for diminishing; the Moon should be dignified, free of Saturn/Mars hard aspects and of combustion;
she should separate from one benefic and apply to another. Mansions are best integrated into full-chart elections,
not used alone.

### 10.3 The 28 mansions

Start = exact tropical start (end = next start). Nature = Warnock's keywords (condensed). "Picatrix +" = activities
favoured; "Picatrix −" = the malefic workings listed for that mansion (read as: avoid starting the opposite / benign
version then). "Robson" = his (non-Picatrix, medieval-compiled) electional notes.

| # | Name (meaning) | Start (tropical) | Nature (Warnock) | Picatrix + | Picatrix − | Robson |
|---|---|---|---|---|---|---|
| 1 | Al-Sharatain ("the two signs/signals"; Aries' horns) | 0°00′00″ Ari | primal force, beginnings, aggression | journeys (safe return), beginning medicines | discord between spouses/friends, servants fleeing → poor for love | travel, taking medicine (laxatives); avoid quarrels |
| 2 | Al-Butain ("little belly") | 12°51′26″ Ari | serene power, reconciliation; good to petition authority | digging wells/water, finding treasure, sowing grain, securing captives | destroying buildings before completion, provoking anger | treasure, captives, water travel, buying animals, sowing |
| 3 | Al-Thurayya ("many little ones", Pleiades) | 25°42′51″ Ari | fortune, abundance | sea travel & safe return, alchemy/fire-work, hunting, love between spouses, securing captives | — | hunting, chemistry, trade, land (not sea) journeys |
| 4 | Al-Dabaran ("the follower") | 8°34′17″ Tau | discord, enmity, hindrance | killing/driving off reptiles & vermin | destroying buildings/cities, discord between spouses, ruining wells & fountains | bad: building, wells, marriage, voyages; good: sowing |
| 5 | Al-Haq'a ("white spot") | 21°25′43″ Tau | favour, learning, health, safety | students learning trades, travellers' safety and quick return, sailing, improving buildings, favour between spouses (Moon rising in a "humane" sign, free of Saturn/Mars/combustion) | breaking friendships | building, return journeys, school, commerce, voyages, marriage, medicine |
| 6 | Al-Han'a ("a mark/brand") | 4°17′09″ Gem | attraction, affinity, friendship | friendship between two people, hunting | besieging, vengeance, ruining crops, spoiling medicines | hunting, war; bad: sowing, medicine, peaceful acts |
| 7 | Al-Dhira ("the forearm") | 17°08′34″ Gem | gain, supplication, glorification | trade & profit, safe travel and sailing, crops, friendship among allies, approaching rulers; expelling flies | harming officials | money, friendship, love, sowing; **bad for travel and authority** (conflicts with Picatrix) |
| 8 | Al-Nathra ("the gap") | 0°00′00″ Can | support, victory, alliance | love & friendship, overland travel, alliances, securing captives; expelling mice/vermin | harming captives | love, social life, journeys, medicine; bad for prisoners |
| 9 | Al-Tarf ("the eyes/glance") | 12°51′26″ Can | severity, infirmity, misfortune | self-defence against attack | harming crops and travellers, division among allies → avoid travel, love, growth | voyages ok; bad land journeys, sowing; quarrels |
| 10 | Al-Jabhah ("the brow") | 25°42′51″ Can | power, success, healing, help | love between spouses, strengthening/completing buildings, mutual aid of allies, securing captives | destroying enemies | love, marriage, building, obtaining help, sowing; bad voyages |
| 11 | Al-Zubrah ("the mane") | 8°34′17″ Leo | lordship, prestige, charisma | ransoming/rescuing captives, trade & profit, safe travel, firm buildings, increasing allies' wealth | besieging | voyages, commerce, bail/rescue, sowing; bad purgatives |
| 12 | Al-Sarfah ("the changer") | 21°25′43″ Leo | strife, separation, hindrance | harvests & plants, steadfastness of allies/servants | destroying riches and ships | sowing, marriage, helping others; bad voyages |
| 13 | Al-Awwa ("the barker"; Warnock: "the wings") | 4°17′09″ Vir | union, vital energy | trade & profit, harvests, good journeys, completing buildings, freeing captives, gaining from nobles | — | sowing, finance, marriage, journeys, releasing prisoners, messengers, charity |
| 14 | Al-Simak ("the unarmed", Spica) | 17°08′34″ Vir | severance of restrictive bonds | love of spouses, healing with medicine, safe sailing, kings' advancement, friendship | destroying harvests, impeding road travel, destroying lust | sowing, medicine, voyages; bad land journeys; doubtful for marriage |
| 15 | Al-Ghafr ("the covering") | 0°00′00″ Lib | veiling, wishes realized, hidden things | digging wells, seeking buried treasure | impeding travellers, separating spouses, discord, scattering/ruining enemies → avoid love, travel | treasure, mining, digging, starting lawsuits; bad marriage, social, building, travel |
| 16 | Al-Zubana ("the claws") | 12°51′26″ Lib | merchant, transaction (Warnock keyword) | liberating captives | destroying merchandise and crops, discord, impeding journeys → avoid trade, love, travel, growth | unfavourable for all but freeing prisoners |
| 17 | Al-Iklil ("the crown") | 25°42′51″ Lib | protection, guardianship | **lasting friendship/love**, firm buildings, safe water travel, besieging | furthering deception | love, building, buying animals, business; bad voyages (conflict) |
| 18 | Al-Qalb ("the heart", Antares) | 8°34′17″ Sco | poison & medicine, protection | strong buildings, freeing captives | conspiracy, vengeance, separating friends → avoid love | building, sowing, voyages, freeing prisoners, lawsuits, secret work; bad marriage |
| 19 | Al-Shaulah ("the sting") | 21°25′43″ Sco | precaution, birth/contraception | besieging and taking places, road travel, harvests, captives' escape | destroying ships and wealth, expelling people, killing captives | war, sowing, voyages, lawsuits; loss of position |
| 20 | Al-Na'aim ("the ostriches/beam") | 4°17′09″ Sag | targeted pursuit, taming | taming animals, quick-return travel, bringing good people together, securing captives | harming allies' riches | hunting, training animals, strong-rooms; bad company promotion, marriage |
| 21 | Al-Baldah ("the city") | 17°08′34″ Sag | defeat, division (Warnock) | strengthening buildings, harvests, profit and **keeping money**, safe travel | separating wives from husbands | building, sowing, business, travel, legal; bad marriage (divorce) |
| 22 | Sa'd al-Dhabih ("fortune of the sacrificer") | 0°00′00″ Cap | escape, liberation, healing | curing illness, flight/escape, goodwill between allies | discord between two people | voyages, medicine; bad new clothes, hiring |
| 23 | Sa'd Bula ("fortune of the swallower") | 12°51′26″ Cap | devouring, diminishment | healing illness, joining friends, escape | dividing spouses | medicine, freeing prisoners, voyages; bad marriage, borrowing/lending |
| 24 | Sa'd al-Su'ud ("luckiest of the lucky") | 25°42′51″ Cap | multiplication, good luck, increase | increasing merchandise/profit, goodwill between spouses, military victory | harming allies' money, blocking access to officials | marriage, medicine, sowing, beginning war; hinders government |
| 25 | Sa'd al-Akhbiyah ("fortune of the tents/hidden things") | 8°34′17″ Aqu | expansion, preservation | quick messages, securing buildings and prisons, besieging | revenge, separating spouses, ruining harvests, "binding" | building, messengers, lawsuits, travel, friendship, **marriage** (conflicts with Picatrix) |
| 26 | Al-Fargh al-Awwal / al-Mukdim ("upper spout") | 21°25′43″ Aqu | goodwill, love, favour | mutual love, safe roads, strengthening buildings, securing captives | harming captives | **unfavourable except medical** (strong conflict with Picatrix) |
| 27 | Al-Fargh al-Thani / al-Mu'akhkhar ("lower spout") | 4°17′09″ Pis | damage, obstruction (Warnock) | increasing merchandise/profit, uniting allies, harvests, healing illness | hindering building, peril at sea, prolonging captivity | sowing, commerce, marriage, medicine, lawsuits; bad building, voyages |
| 28 | Batn al-Hut ("belly of the fish") | 17°08′34″ Pis | culmination, gathering, harvest | increasing merchandise, harvests, safe road travel and return, peace between spouses, securing captives | harming sailors, destroying treasure | commerce, medicine, marriage, sowing, prisons; bad borrowing, any travel (conflict on travel) |

(End of mansion 28 = 0° Aries. Starts rounded to the nearest arc-second: 12°51′25.7″ → 12°51′26″, etc.)

### 10.4 Weighing mansions
- A favourable mansion does not override a VOC, afflicted or combust Moon; an unfavourable mansion is a mild
  negative that a strong chart can carry. Use mansions mainly to choose *between* otherwise comparable windows, or
  for "Moon-only" quick elections (Warnock's basic method: find the mansion window, convert ingress times to local
  time).
- When Picatrix and Robson conflict (mansions 7, 17, 25, 26, 28 especially), prefer Picatrix (older, primary source
  translated in Warnock) and mention the conflict if the mansion is decisive.
- **Natal use (Warnock MM ch. VII) [Trad-magic, minor].** Warnock suggests adding the natal Moon's mansion "nature"
  (§10.3 keywords) to the usual Moon reading. His only traditional natal list (*Astromagia*, 13th c.) is a set of
  blunt character verdicts, several gendered or fatalistic, with mansions 1, 7, 14 and 28 blank — do not quote it as
  a judgement of a person; at most use the neutral keywords.
- Talismanic/magical uses in Warnock (images, suffumigations, invocations, including malefic workings) are outside
  the scope of readings; do not prescribe rituals intended to harm anyone.

---

## 11. Weighing, compromise, pitfalls

**Priority stack when you cannot satisfy everything** (synthesized from Hampar's ordering, Robson ch. II–III, Warnock):
1. Moon: not VOC, not combust/Via Combusta, not applying to a malefic or retrograde planet; last aspect good.
2. Natural significator + ruler of the house of the matter: direct, not combust, dignified or at least not debilitated,
   connected (aspect/reception/translation) to the Ascendant ruler or Moon. Dorotheus (V.31): a benefic-aspected Moon
   and Ascendant cannot save an inception whose matter-planet is under the rays, afflicted or cadent.
3. Ascendant ruler strong and direct; no malefic in the 1st; Sun/Moon not on the Ascendant.
4. Benefics angular / in the house of the matter; malefics cadent.
5. Phase suited to purpose (waxing for growth).
6. Angle modality suited to duration.
7. Eclipse buffer, Moon not on the nodal axis or its squares (Valens), sect emphasis, mansion, planetary hour,
   "critical degrees" — tiebreakers (promote Valens' nodal rule if the start is meant to last).

Robson: if you cannot fortify both the Asc/4th rulers and the Moon + matter-significators, the latter take
precedence. Warnock: observe as many rules as practicable — perfect elections don't exist.

**Pitfalls**
- Electing to the minute when the client cannot control the minute (surgery start times drift; ceremonies run late).
  Choose windows with slack: keep the Ascendant degree away from sign changes and malefic angles for ±15–30 min.
- Forgetting **location**: the election chart is cast for where the act happens (Hampar), and planetary hours use that
  place's sunrise/sunset.
- Mixing definitions: VOC under modern (with outer planets) vs traditional definitions can differ by hours — state which.
- Using midnight-to-midnight days for planetary hours (wrong; days start at sunrise).
- Using sidereal/constellational mansion boundaries (Robson's starting degrees) — not used here.
- Over-reliance on lists (mansions, hours, Moon-aspect tables): these are coarse filters.
- Ignoring the natal chart: a perfect election for a natally denied matter disappoints (Ptolemy via Robson).
- Gendered medieval rules (marriage significators, "masculine/feminine" outcomes): translate to the partners'
  houses; don't present gender stereotypes as predictions.
- Medical: never imply a timing choice makes a procedure safe; never steer a client away from urgent care.

**Quick-election (no chart) recipe (Hampar):** pick a time when the Moon's *next* applying aspect is favourable and
check her *last* aspect before changing sign for the outcome; avoid VOC; prefer waxing for new things.

---

## Sources

| Shorthand | Work | Local file |
|---|---|---|
| Hampar EA | Joann Hampar, *Electional Astrology: The Art of Timing* (Llewellyn 2005) | `.cache/text/728496408-Electional-Astrology-The-Art-of-Timing-Joann-Hampar-2005-...txt` (books: `.pdf`) |
| Robson EA | Vivian E. Robson, *Electional Astrology* (Kessinger reprint; orig. 1937) — the "Electional-Astrology" pdf | `.cache/text/293615689-Electional-Astrology.txt` (text ends partway through ch. XV; chs. XVI–XX on lawsuits, agriculture, public affairs not available) |
| Warnock MM | Christopher Warnock, *The Mansions of the Moon* (Picatrix I.4 and IV.9 translations; Agrippa) | `.cache/text/_OceanofPDF.com_The_Mansions_of_the_Moon_-_Christopher_Warnock.txt` |
| Lilly CA | William Lilly, *Christian Astrology* (1647) — definitions (VOC, combustion, cazimi, Via Combusta), planetary-hour tables, preface remark on elections | `astrology books/108678613-Christian-Astrology-Vol-1-William-Lilly.md` |
| Avelar & Ribeiro OHS | Helena Avelar & Luís Ribeiro, *On the Heavenly Spheres* — planetary hours (calculation and meanings), VOC, lunar mansions | `astrology books/518684605-Helena-Avelar-Luis-Ribeiro-On-the-Heavenly-Spheres-...md` |
| Frawley HT | John Frawley, *The Horary Textbook* — VOC, combustion/sunbeams, "Electing with Horary" | `astrology books/498208551-The-Horary-Textbook-by-John-Frawley-Z-lib-org.md` |
| PH-TfM | Article "Planetary hours" by the author of *A Time for Magick* (attributed to Maria Kay Simms; author name not printed in the extract) | `.cache/text/753818583-planetary-hours-Copy.txt` |
| PH-web | Anonymous web article, "Planetary hours of planets" | `.cache/text/753818571-Planetary-hours-of-planets-Copy.txt` |
| Dorotheus CA | Dorotheus of Sidon, *Carmen Astrologicum*, Book V "On Inceptions" (ʿUmar al-Tabari version, trans. B. Dykes) — cited by chapter (V.2–6, V.10–11, V.21–22, V.31, V.39–44) | `.cache/text/757049812-Carmen-Astrologicum-The-Umar-Al-Tabari-Translation-Dorotheus-Of-Sidon-Umar-Al-Tabari-Z-Library.txt` |
| Valens Anth. | Vettius Valens, *Anthology* Books V–VI (trans. R. Schmidt), V.2 "Concerning Inceptions" | `.cache/text/526245943-13-Valens-V-VI.txt` |
| MM6 | Marion D. March & Joan McEvers, *The Only Way to Learn About Horary and Electional Astrology* (vol. 6, 1994) — electional lessons by March; printed page numbers | `.cache/text/493780332-Marion-D-March-Joan-Mcevers-The-Only.txt` |
| Campion PA | Nicholas Campion, *The Practical Astrologer*, ch.19 (electional), ch.20 (contests), ch.22 (gardening) | `.cache/text/411954320-Nicholas-Campion-The-Practical-Astrologer.txt` |
| Ebertin T | Reinhold Ebertin, *Transits: What Days Favor You?* (AFA 2015), ch.13 "The Best Day to Realize Plans" | `.cache/text/544240763-Reinhold-Ebertin-Transits-What-Days-Favor-You-American-Federation-of-Astrologers-2015.txt` |
| Greenbaum Eros | Dorian Greenbaum, "From Love to Desire: The Lot of Eros in Hellenistic Astrology" (katarchic four lots) | `.cache/text/683082245-Lot-of-Eros-Greenbaum.pdf_by_PaddleOCR-VL-1.5.txt` |
| George LN | Demetra George, *Las Lunas Negras* (Spanish ed. of *Finding Our Way Through the Dark*), VOC Moon as "dark phase" | `.cache/text/462514932-Demetra-George-Las-lunas-negras-pdf.txt` |
| Brennan Sect | Chris Brennan, "Sect in Astrology" (lecture transcript; electional section ~2:45–2:48, 3:03) | `.cache/text/900257692-Sect-in-Astrology-Chris-Brennan-Adriana.txt` |

Page numbers for Hampar EA and Robson EA are the page numbers of the local text/PDF files (Hampar's run about two
ahead of the printed folios); Dorotheus is cited by chapter; MM6 by printed page.
