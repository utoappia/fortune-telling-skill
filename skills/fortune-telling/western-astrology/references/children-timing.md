# Children Timing — when conception, pregnancy or a birth is "in season"

> **Use this file when** someone asks "When will I have children?", "When will I get pregnant?", "Is this a likely year
> for a baby?", "Why is it taking so long?", or wants the outlook on children for a period. It gathers the timing rules the
> books give for children (Dorotheus, Valens, Abu Ma'shar, Lilly, Brennan, Rushman, Tyl, Bell and others) and routes to the
> technique files. Tropical zodiac. Natal *promise* is in `natal-synthesis.md` §2.16 (children and fertility); a question
> asked at a moment ("Am I pregnant?", "Will I conceive by this partner?") is horary, `horary.md` §14.2; conception elections
> and the Jonas lunar-phase cycle are in `electional.md` §8.16.
> **Reply policy (strict for this topic):** report what each method says, including infertility, miscarriage and loss,
> attributed and at the book's own confidence, and let the user decide (`../../SKILL.md`). Every reply ends with the
> reference-only reminder **and** advice to consult a doctor or fertility specialist. Never suggest delaying, changing or
> refusing medical care or treatment for astrological reasons. Never pick a caesarean or induction date. Questions about
> someone else's fertility or pregnancy need that person's consent.

## Contents
1. Ground rules
2. Natal promise first
3. Traditional timing rules (Dorotheus, Valens, Abu Ma'shar, profections)
4. Transits: Jupiter, Saturn, the Nodes and the outer planets
5. Progressions and solar arcs
6. Solar and lunar returns
7. Narrowing to the month: lunations, the Jonas cycle, horary
8. Hard readings: delay, infertility, miscarriage, loss — what the books say and how to report it
9. Related questions (sex of the child, twins, due date, adoption, the partner's chart, men)
10. Procedure and report pattern
11. Pitfalls
12. Sources

---

## 1. Ground rules

- **Natal promise first.** Lilly, even in horary: "see if their Nativity did not originally deny Children" (Lilly CA ch.39,
  p.223, `horary.md` §14.2). Rushman: no event without natal promise (APA ch.2). George: a transit cannot deliver what the
  natal chart does not promise (AAS pp.116–117). Read §2 before any window.
- **Promise is potential, not a count of what will happen.** Rushman: the applying aspects of the 5th ruler give "the
  potential number of children you can have", not the number the person will choose; couples with many such aspects often
  use birth control and "can usually get pregnant whenever they want to" (Rushman APA p.53).
- **Reality time.** Tyl: an arc that "suggests romance or the birth of a child" can only show it when life allows it; he
  gives over ~15 as the lower bound and says childbearing is "practically out of the question" for women over about 40,
  while men with younger partners can show a birth through such arcs later (Tyl SA ch.2). Frawley sets the horary default by
  age (`horary.md` §14.2). Modern medicine (IVF, donors, adoption) changes what is possible: state the author's view, then
  that a doctor is the authority on the person's actual situation.
- **Overlap is the signal.** One Jupiter transit is not a pregnancy. Look for two or three independent techniques pointing to
  the 5th house, its ruler, Jupiter, Venus or the Moon, or the children lots, in the same months (Gansten's principle,
  `time-lords.md` §1; Lilly: "seldom conclude without two testimonies", CA p.222).
- **Both partners.** The traditional rules are written for one native, usually male (Dorotheus, Abu Ma'shar) or female
  (Lilly's and Frawley's horary, Valens' women's rules). Read each partner's own chart, with consent, and say which rules
  are gender-specific (`natal-synthesis.md` §2.14 note on gendered rules).
- **Sensitive by nature.** People asking this question may be grieving, in treatment, or after a loss. Ask gently what they
  want to know. If someone seems in crisis, support and professional help come before any chart (`../../SKILL.md`).

## 2. Natal promise first

Don't repeat the natal checklist; run `natal-synthesis.md` §2.16 "Children and fertility" and note the answers:
- **Dorotheus II.8–II.13** (Dykes printed pp.135–141): Jupiter's triplicity lords (both good → children; one good, one bad →
  children "with hardship"; both cadent and under the rays → "not blessed with children"); the number count from the stronger
  triplicity lord; the 5th sign and its lord with Jupiter and Venus witnessing (II.13,17–19); the **when** rule: the
  indicator in the Ascendant, MC or 11th → children in youth; in the 2nd, 7th, 8th or IC → in the middle or end of life
  (II.9).
- **Lot of Children** (Jupiter→Saturn from the Ascendant; engine `lots[]` "Children") and Dorotheus' readings of it (II.10).
- **Valens II.39**, the Place and Lot of Children, Petosiris' rule (Jupiter, Venus, Mercury unafflicted → fine offspring).
- **Rushman**: applying aspects of the 5th ruler (potential number); planets aspected describe the children; 5th = first
  child, 7th = second, 9th = third (APA p.53).
- **Fruitful and barren signs** (Lilly: Cancer, Scorpio, Pisces fruitful; Gemini, Leo, Virgo barren; Dorotheus' longer list
  disagrees, so name whose list you use).
- George's topic method: Jupiter (general significator), the 5th and its ruler ("final authority"), the Lot of Children
  and its lord (`natal-synthesis.md` §2.16).

Natal points that later **timing** acts on, so list them with degrees first: 5th cusp and ruler, planets in the 5th,
Jupiter, Venus, the Moon, natal **Mars** (Dorotheus' pregnancy transit, §3.1), Mercury (Dorotheus IV.1,31), the Lot of
Children, the **Lot of transit** (§3.1; compute by hand), the Lots of male and female children (Dorotheus II.12: Jupiter→Sun
and Moon→Venus from the Ascendant; the engine's medieval "Sons" and "Daughters" in `lotsExtended[]` use different formulas,
grade C).

## 3. Traditional timing rules [Trad]

### 3.1 Dorotheus
- **Lot of transit** (II.11, Dykes printed p.138): count from Mars to Jupiter and project from the Ascendant (Asc + Jupiter −
  Mars, day and night; the engine doesn't compute it, so add it by hand and normalise to 0–360°). "If Jupiter transited over
  this Lot and its opposition, or he looked at it from the square, then a child will be born to that native"; Venus
  transiting it "indicates children"; "if the year reached where Jupiter and Venus were, it indicates children"; Saturn
  reaching that place does too. (Lilly's "Part of Children" for horary birth timing is the same Mars→Jupiter formula,
  `horary.md` §14.2.)
- **Pregnancy transit** (II.13,5–6, p.141): "whenever Jupiter transits where Mars was, or he looked at him from the
  opposition, square, and triplicity, then she will be pregnant." Dykes compares it with the Lot of transit.
- **Profection reaching natal planets** (IV.1,27–35, printed pp.201–202): the year reaching the sign of natal **Jupiter**,
  with Jupiter in it or aspecting it at the revolution → "if he ought to have children, he will have them"; reaching
  **Venus** → "if he is of the age to marry, he will marry and have a child", if Venus is suitably placed natally; reaching
  **Mercury**, suitable → "a child will be born to him", but with Saturn aspecting, "he will be humiliated because of his
  child"; reaching the **Ascendant** with Jupiter and Venus aspecting → "joy, and a child". Note the riders "if he ought
  to" and "suitable position in the root": the natal promise governs.
- **Lord of the year Jupiter**, eastern and out of the rays: "if a child had been judged for him", the child will inherit
  (IV.1,18).

### 3.2 Valens
- **Profect the 5th** (or its lord) for children: Valens' rule that any topic's house can be the starting point (IV.16;
  `time-lords.md` §3.7).
- **Handing over** (IV.17–25, `time-lords.md` §3.8; not computed by the engine): pairs that bring children or conception:
  Sun→Jupiter (conception), Sun→Venus (children), Moon→Jupiter (marriage or children), Jupiter→self (children), Jupiter→Venus
  (conception), Jupiter→Moon (children), Venus→Jupiter (conception). Harsh pair: Mercury→Saturn, *"the deaths of siblings and
  children"* (IV.24). Valens' mitigation principle applies: a harsh indication with benefic support arrives in a milder form
  (`consultation-ethics.md` §7.6).
- **Releasing by degree** (V.6, p.28): Jupiter's directions bring "reputation, inheritance, children, advancement"
  (`time-lords.md` §3.8).

### 3.3 Abu Ma'shar (Dykes PN4)
- **Sign of the year or SR Ascendant on the natal 5th** (VI.3,54–64): "there will appear what it had indicated in the root
  (of good and bad) concerning children". With **Jupiter** in it at the revolution → "a child will be born to him"; with the
  **North Node** → "a child will be born to him, and some of his children will be elevated"; with the South Node → "his child
  will have something detestable"; the Sun there → "distressed because of children"; Mars → "one of his children will have an
  ailment". [Fatalistic wording; report attributed]
- **Jupiter's transit counted from "the three positions"** (natal Ascendant, SR Ascendant, profected sign; VII.3): a child
  is named when Jupiter is in the 1st (all three the same sign), the **4th** ("his wife will become pregnant by him"), the
  **5th** (unafflicted: "a child will be born to him"), the **7th**, the **11th** ("a male child") and even the 12th.
  Judge Jupiter's condition: "if Jupiter was made unfortunate, it will take away from the good" (VII.3,17).
- **Lord of the year** by house (Abu Ma'shar's Saturn template, II.6, to be applied by analogy to every planet;
  `time-lords.md` §3.5): in the 5th or 11th, alien and unreceived or retrograde → "worry over children or siblings".

### 3.4 Profections in practice
- 5th-house years fall at ages **4, 16, 28, 40, 52** (whole-sign from the Ascendant; `profection`). Brennan's case: a native
  entering a 5th-place year at 28 learned his girlfriend was pregnant and "they had their first and only child five months
  later" (Brennan HA ch.17 p.540). Brennan's list of profection topics includes "5th → child" (`time-lords.md` §3.4).
- Also weigh: the year whose lord is the **5th ruler** or Jupiter; the year reaching the sign of the Lot of Children or of
  the Lot of transit (Obert: the profection reaching a lot's sign makes that lot important, `lots.md` §9); the year reaching
  natal Jupiter's or Venus's sign (Dorotheus above).
- Abu Ma'shar's "process" rule: a planet in the profected sign that does not rule it delivers part of its result; it
  completes when the profection reaches its own sign (`time-lords.md` §3.7).
- ZR has no specific children rule in the library; Schmidt/Sadalsuud's releasing of other lots is a low-consensus extension
  (`time-lords.md` §6.1). Don't use it for children without saying so.

## 4. Transits

| Transit | Reading | Source |
|---|---|---|
| Jupiter ☌ □ ☍ △ natal **Mars** | Pregnancy (Dorotheus' rule) | Dorotheus II.13,6 |
| Jupiter or Venus over the **Lot of transit**, its square or opposition | Birth of a child | Dorotheus II.11 |
| Jupiter aspecting the natal **Moon** (~a year, peak at exact) | Moving in, buying a home, **a baby**, emotional openness | Bell TYT p.205 (`relationship-timing.md` §2.2) |
| Jupiter through the **7th** | For couples, closeness or a milestone ("marriage, a child") | Bell TYT p.203 |
| Jupiter through the **5th** | Creativity and relationships expand; "if you have children" the relationship with them improves. Hand does not name births here | Hand PiT p.268 |
| Nodes on the **1st/7th** axis | Very common when people meet a life partner, marry **or have a first child**; strongest on the exact Asc/Dsc degree | Bell TYT pp.207–209 |
| Transiting Node ☌ natal **Mars** | "Wish for children" (also a sexual relationship) | Ebertin T (`transits.md` §10.1) |
| Uranus through the **5th**, into Leo, or aspecting the Sun | "A sudden love alliance or an unexpected pregnancy"; changes in the life of children, especially the eldest | Rushman APA ch.6 (pp.172–173) |
| Pluto through the 5th, into Leo, or aspecting the Sun | Life "dramatically transformed because of the birth of a child"; radical changes with children | Rushman APA ch.6 (pp.180–181) |
| Uranus ☌/hard the Sun | Among Shea's possible outer events: birth or pregnancy, job switch, marriage or divorce, a move | Shea MCOP (`transits.md` §8.3) |
| Saturn through the **5th** | Children "may become a heavy responsibility for some reason"; love affairs hard; disciplined creativity | Hand PiT pp.320–321 |
| Saturn to the 5th ruler, Jupiter, Venus or the Lot of Children | Delay or responsibility (Rushman's Saturn on the progressed 5th cusp, §5); Obert: Saturn's stay in a lot's sign sets a tone | Rushman APA ch.5; `lots.md` §9 |

Bell's caveat for love applies: Jupiter alone is rarely enough without Saturn, a Node or a time lord (`relationship-timing.md`
§2). Ebertin: Jupiter is usually overestimated (`transits.md` §8.1).

## 5. Progressions and solar arcs

Run `progress --target DATE` and `solar-arc --from … --to …`.
- **Progressed Moon in Cancer**: "Frequently this is a time when a couple will have a new baby" (Rushman APA ch.4). **In
  Cancer or Leo**: "A woman can get pregnant more easily" (ch.4). Progressed Moon through the **5th**: children, romance,
  creativity (`progressions.md` §7.3).
- **Progressed Moon in hard aspect to Uranus**: "There may a miscarriage or an unexpected pregnancy"; Rushman's advice for
  the period is not to make irreversible changes (ch.4). Report attributed; see §8.
- **Progressed 5th cusp** (Rushman's progressed house cusps, ch.5): "Frequently, a woman will find herself pregnant when her
  progressed fifth-house cusp makes a harmonious aspect"; on a planet in Gemini, possibly twins or two children close
  together; **on Saturn**, conception delayed (her client took two years) (p.147). Her IVF case: a 40-year-old client tried
  while the progressed 5th cusp was on Saturn and failed, then succeeded the next year as the cusp trined Venus/Uranus
  ("Uranus represents new technology") (p.136). **Do not turn this into advice to postpone treatment**: treatment timing is
  the doctor's decision; report the case only as Rushman's observation.
- **Solar arcs** (Tyl SA): SA **Venus = MC or Asc** "initially suggests romance or the birth of a child (for men and women)",
  within reality time (ch.2); **Venus–Sun** contacts "always suggest romance, love affairs, marriage, birth of a child,
  when they occur at the time of life when such reality is reasonable" (ch.2; `solar-arcs.md` §6.2 "Sun = Venus: … birth").
  Orb 1° ≈ 1 year; refine with transits and the progressed Moon.

## 6. Solar and lunar returns

Run `return --type solar --year Y` (state the location). Read the SR against the natal promise.

| Factor | Reading | Source |
|---|---|---|
| A time lord ruling the natal 5th placed in the SR 5th (house repetition) | "Venus ruling natal 5th in SR 5th → child possible, age permitting" | `returns.md` §12.1 |
| Jupiter in the SR 5th | New love, children, creativity, "only where the preconditions exist" | Discepolo JSR (`returns.md` §16) |
| Moon in the SR 5th | Love-life changes, possible pregnancy | `returns.md` §16 |
| Uranus in the SR 5th | Sudden romances, unexpected pregnancy themes | `returns.md` §16 |
| Neptune in the SR 5th | Worries about children | `returns.md` §16 |
| SR Moon in hard aspect to Venus | "Often in years of pregnancy" | `returns.md` §10 |
| SR Moon–Venus aspect generally | Pleasure, sometimes pregnancy | `returns.md` §12.3 |
| Annual 5th in natal 1st (overlay) | Romance, sometimes pregnancy | SRB (`returns.md` §11.2) |
| SR Ascendant or sign of the year on the natal 5th with Jupiter or the North Node in it | A child born (Abu Ma'shar, §3.3) | Dykes PN4 VI.3 |
| Topical question method | Are the natal significators of children (5th ruler, Jupiter, Lot of Children's lord) chronocrators, or configured with them? Unactivated topics → little change | Gansten APT ch.5 (`returns.md` §15) |

Lunar returns narrow the month inside the SR year: LR Ascendant in the natal 5th, the LR 5th ruler (`returns.md` §17).

## 7. Narrowing to the month

1. **Lunations in the 5th** (Rushman APA ch.8, p.230): "A New Moon in the fifth house is good time to try to get
   pregnant because there is new life"; "a fabulous time to try if there is a pair of eclipses in the fifth and eleventh
   houses"; a Full Moon in the 5th "throwing a good aspect or setting off a good progression or transit could also result
   in pregnancy". A lunation conjoining a working slow transit is the trigger (Bell's rule, `relationship-timing.md` §5).
2. **The Jonas lunar-phase cycle** (March, `electional.md` §8.16): the "astrological fertility" moment recurs when the
   transiting Sun–Moon elongation equals the woman's natal elongation, about every 29.5 days. March calls it "totally
   unreliable" for birth control and rates sex selection by the Moon's sign "maybe" at best. Offer it only alongside medical
   care; with assisted procedures she chose within the clinic's window, never instead of it.
3. **Monthly profection** (`profection` `months[]`): the month whose sign is the 5th, or holds Jupiter, Venus or the Lot of
   transit.
4. **Horary timing of conception** (Lilly CA p.223, `horary.md` §14.2): L5 in the 1st → the first year; 2nd → second; 10th →
   third; 7th → fourth; 4th → fifth; swift, direct or movable-sign significators hasten, fixed signs delay. Horary needs a
   sincere question asked at a real moment (`horary.md` §1).
5. Give a month or a season, never a day; conception is not an exact-transit event.

## 8. Hard readings: delay, infertility, miscarriage, loss

The reading policy says to report these when asked, from the method, attributed and at the author's confidence, without
softening them into something else or adding certainty the author doesn't claim. How to do it well:

**What the books say (selection; full rules in the linked files):**
- **Natal infertility/few children:** Dorotheus II.9–13 (both triplicity lords of Jupiter cadent and under the rays → "not
  blessed with children"; Saturn on the Lot of Children → "sterile or having few children"; Venus opposed by Saturn without
  Jupiter → "sterile or of few children"; the Moon in a stake at the equinoctial degrees → sterility; Jupiter and Mercury
  in their fall or decline → children absent or not surviving). Valens II.39 (the Place of Children afflicted by Saturn and
  Mars → "childlessness or the loss of children"). `natal-synthesis.md` §2.16.
- **Delay:** Saturn on the progressed 5th cusp (Rushman: two years) (§5); Saturn through the 5th (Hand: responsibility).
- **Miscarriage:** Lilly's horary rules (South Node in the 5th "shewes abortion"; Mars → "by a flux of blood", Saturn → "by
  sickness, fear, frights"); Frawley's correction that a malefic or the South Node in the 5th is only a *potential*:
  "miscarriage is an event, not a potential" and needs supporting action, e.g. L5 entering the 8th (`horary.md` §14.2).
  Rushman: progressed Moon hard Uranus, "a miscarriage or an unexpected pregnancy" (§5). Dorotheus II.10: the Lot of
  Children unaspected → the first child "will miscarry or die quickly".
- **Loss of a child:** Dorotheus II.10–13; Valens' Mercury→Saturn handover (IV.24); Abu Ma'shar's Mars or Sun in the
  sign of the year on the 5th (§3.3); Lilly's horary "Will the child live?" (`horary.md` §14.2).

**How to report:**
1. Ask first whether they want the traditional verdicts, including difficult ones, and whether the question is about
   their own body or someone else's (consent).
2. State whose rule it is and its confidence: "Dorotheus reads both of Jupiter's triplicity lords under the rays as 'not
   blessed with children'; Dykes notes the sources disagree on the barren signs; Rushman counts potential, not outcome."
   Give counter-testimony from the same chart when it exists (Lilly's two testimonies; Valens' mitigation).
3. Say that these are pre-modern rules written before fertility medicine, and that a doctor or fertility specialist is the
   authority on the person's situation. Never advise starting, delaying, stopping or changing treatment on astrological
   grounds.
4. After a loss: Greene's wording on Neptune in the 5th where there is childlessness or an ill child is the model: the
   planet does not cause it; the chart describes the parent's experience, and no one can judge another's choices
   (`consultation-ethics.md` §9). No blame, no karma language (`consultation-ethics.md` §7.6).
5. End with the reference-only reminder and the doctor referral. If the person seems in acute distress, offer support and
   crisis resources first.

## 9. Related questions

- **"Am I pregnant?" / "Will I conceive by this partner?"** → horary (`horary.md` §14.2). A pregnancy test and a doctor
  answer this better; say so.
- **Sex of the child, twins, number:** Dorotheus II.12–13 (Lots of male and female children; masculine/feminine sign of
  the 5th and its lord); Lilly and Frawley in horary (`horary.md` §14.2); Rushman's progressed 5th cusp on a Gemini planet →
  twins (§5). Report at their confidence; March: sex selection by the Moon "maybe" at best.
- **Due date / when will the baby come?** Lilly's horary timing (the Sun and Mars conjoining L5; L5's distance to the 5th
  cusp; directing the Part of Children one day per degree) may be reported as a curiosity (`horary.md` §14.2). The birth
  date is a medical matter.
- **Choosing a caesarean or induction date:** not offered. Defer entirely to the obstetrician (`medical.md` §0, which
  `../GUIDE.md` also applies to surgery and medical dates). Conception elections (Robson, March) are in `electional.md` §8.16 and only alongside medical
  care.
- **Adoption, step-children, surrogacy:** Frawley's adoption rule: the hoped-for child is L11 (5th from the 7th) until adopted,
  then the 5th (`horary.md` §14.2). For natal timing the agent may read the same 5th-house windows, labelled as synthesis.
- **The partner's chart:** read it only with their consent; Dorotheus' and Abu Ma'shar's rules are written for the father
  (IV.1 "a child will be born to him"), Valens and Lilly also give women's rules. Both charts showing a window in the same
  year is stronger (agent's synthesis of the overlap rule).
- **Men:** Tyl's arcs work for men too (§5); Abu Ma'shar's "his wife will become pregnant by him" (VII.3,6, 9).
- **Grandchildren:** the 5th from the 5th (the natal 9th) is the derived-house convention (`houses.md` §7);
  Abu Ma'shar's Jupiter in the 1st from the three positions: "a child will be born to him (or one will be born to his
  child)" (VII.3,1).

## 10. Procedure and report pattern

1. **Intake**: birth data and time grade (profections, lots and the 5th cusp need A/B); whose chart (consent); age and
   circumstances the person wants to share (trying now, in treatment, after a loss, planning later). Ask how much
   traditional detail they want, including hard verdicts.
2. **Natal promise** (§2): `chart`; run `natal-synthesis.md` §2.16; list the children set with degrees; compute the Lot of
   transit (Asc + Jupiter − Mars).
3. **Traditional windows** (§3): `profection --target` for this and the next few years (5th-house years, years reaching
   Jupiter's, Venus's, Mercury's or the lots' signs); Jupiter's transits over natal Mars and the Lot of transit
   (`transits --bodies jupiter,venus --from … --to …`); Abu Ma'shar's three positions with the SR Ascendant
   (`return --type solar`).
4. **Modern windows** (§4–5): `forecast --from now --to +2–3 years`; Jupiter to the Moon, Nodes on the 1/7 axis and on Mars,
   Uranus/Pluto in the 5th; `progress --target` (progressed Moon sign and house; progressed 5th cusp if using Rushman's
   method); `solar-arc` (Venus to angles, Venus–Sun).
5. **Returns** (§6): this and next year's SR 5th, Moon–Venus, house repetition of the 5th ruler.
6. **Look back**: earlier 5th-house profection years (12 years ago), Jupiter's last pass over Mars, previous births or
   pregnancies if the person mentions them, to calibrate.
7. **Mark overlaps**: windows where two or three independent techniques agree = main windows; one technique alone =
   possible.
8. **Narrow** (§7): lunations and eclipses in the 5th, monthly profection; the Jonas cycle only alongside medical care.
9. **Report**: the natal picture in a sentence (attributed), 1–3 windows with the techniques behind each, difficult
   indications stated per §8, what the person can do (look after health, see a specialist, involve the partner), and no
   fixed outcomes. End: "This is for reference only. Please talk to your doctor or a fertility specialist about your health
   and any plans for pregnancy."

**Example phrasing:** "The traditional books point to 2027–28 as the most marked window: you enter a 5th-house profection
year in June 2027, and Jupiter crosses the point Dorotheus calls the Lot of transit in the autumn, which he reads as 'a child
will be born'. Rushman's progressed 5th cusp is also moving to a trine of Venus. Your natal chart (Jupiter strong in the 11th)
fits Dorotheus' rule for children 'in youth'. For reference only; please talk to your doctor about your health and any plans
for pregnancy."

## 11. Pitfalls

- Promising a pregnancy from one Jupiter transit, or from the Jonas cycle.
- Reading Saturn in the 5th or on the 5th cusp as infertility; the books give it as delay, responsibility or heavy duty.
- Forgetting reality time and medicine: the books' age limits are pre-modern; the doctor decides.
- Using house-based points (5th cusp, lots, profections) on an unreliable birth time.
- Using the engine's medieval "Sons"/"Daughters" lots as if they were Dorotheus' Lots of male and female children (different
  formulas).
- Turning Rushman's IVF case or any window into advice to delay or schedule treatment; picking caesarean or induction dates.
- Reading a partner's or daughter's fertility without their consent.
- Treating Abu Ma'shar's and Discepolo's event lists as certainties.

## 12. Sources

| Shorthand | Work | Local file (`.cache/text/`) |
|---|---|---|
| Dorotheus | *Carmen Astrologicum*, trans. B. Dykes: II.8–II.13 children, Lot of children, Lot of transit, pregnancy transit (printed pp.135–141); IV.1 revolution of years (pp.197–205, esp. 200–202) | `757049812-Carmen-Astrologicum-…-Z-Library.txt` |
| Valens | *Anthology*: II.39 children (Riley printed pp.108–109); IV.16–25 topics and handing over (Schmidt); V.6 releasing by degree (Schmidt p.28) — via `time-lords.md` §3.7–3.8 | `927722928-Vettius-Valens-The-Anthology-2022.txt`; `72500900-Vettius-Valens-The-Anthology-Book-IV…txt`; `526245943-13-Valens-V-VI.txt` |
| Abu Ma'shar PN4 | Dykes, *Persian Nativities IV*: VI.3,54–64 (sign of the year on the natal 5th); VII.3 (Jupiter "from the three positions"), cited by sentence | `596162192-…-Revolutions-of-the-Years-of-Nativities…txt` |
| Brennan HA | Chris Brennan, *Hellenistic Astrology*, ch.17 (5th-place profection year, p.540) | `AR___OceanofPDF.com_Hellenistic_Astrology_-_Chris_Brennan.txt` |
| Rushman APA | Carol Rushman, *The Art of Predictive Astrology*: children promise (p.53); progressed Moon (ch.4); progressed 5th cusp (ch.5, pp.136, 147); Uranus and Pluto in the 5th (ch.6); lunations in the 5th (ch.8) | `AR___OceanofPDF.com_The_Art_of_Predictive_Astrology_Forecasting_Your_Life_Events_-_Carol_Rushman.txt` |
| Tyl SA | Noel Tyl, *Solar Arcs*, ch.2 (Venus arcs and the birth of a child; reality time) | `162839269-TylNoel-Solar-Arcs.txt` |
| Bell TYT | Alice Bell, *Trust Your Timing*, ch.16 (Jupiter to the Moon; Nodes 1/7 and a first child, pp.203–209) | `AR___OceanofPDF.com_Trust_Your_Timing_-_Alice_Bell.txt` |
| Hand PiT | Robert Hand, *Planets in Transit*: Jupiter in the 5th (p.268), Saturn in the 5th (pp.320–321) | `AR___OceanofPDF.com_Planets_in_Transit_Life_Cycles_for_Living_-_Robert_Hand.txt` |
| Lilly CA / Frawley HT | Lilly, *Christian Astrology* ch.39–40 (pp.222–234); Frawley, *The Horary Textbook*, pregnancy (pp.173–178) — via `horary.md` §14.2 | see `horary.md` |
| Others via linked files | Ebertin T, Shea MCOP (`transits.md`); Discepolo, SRB, Gansten APT (`returns.md`); March MM6, Robson EA (`electional.md` §8.16); Greene NSHA (`consultation-ethics.md` §9); Obert LFS (`lots.md`) | see those files |

Not in the library: Lilly's *Christian Astrology* Book III (natal directions for children), Firmicus, Bonatti, Sahl's
*Nativities* (only through Dykes' notes). No book in the library gives a zodiacal-releasing rule for children.
