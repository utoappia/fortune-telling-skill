# Partner Description — what a future (or present) partner may be like

> **Use this file when** someone asks "What will my future spouse/partner be like?", "How or where will we meet?",
> "Will I marry more than once?", "Will they be older or younger?", "What will they do for a living?", or "Describe
> the person I'll marry" (horary). It is a step-by-step procedure for describing the **partner the chart shows**,
> drawn from the traditional marriage chapters (Dorotheus II, Valens II.38, Lilly) and modern relationship authors
> (Burk, George). Tropical zodiac.
> **Not here:** the general natal relationship reading (`natal-synthesis.md` §2.14), comparing two real charts
> (`synastry.md`), the couple's chart (`composite.md`), and *when* (`relationship-timing.md`). Link to those; do
> not repeat them.

## Contents
1. Ground rules (gender, sexuality, specificity, ethics)
2. What to compute (engine commands and fields; lots the engine does not give)
3. Step 1 — the Descendant and the sign of the 7th
4. Step 2 — planets in the 7th
5. Step 3 — the ruler of the 7th: sign, house, condition, aspects
6. Step 4 — Venus and Mars, and the gendered traditional significators
7. Step 5 — the Lots of Marriage
8. Step 6 — the Vertex [Mod]
9. Turning a significator into a person: looks, temperament, work, origin
10. How many marriages or major partnerships?
11. Age difference; early or late
12. Where and how the meeting happens
13. Horary variant: "Describe the person I'll marry"
14. Procedure and report pattern
15. Pitfalls
16. Sources

---

## 1. Ground rules

- **Describe tendencies, not a photo-fit.** Frawley: "This is no place for precision" — a querent should not refuse
  "the perfect spouse because he is 6' 4"" when the chart said 6' 3"; keep job answers broad ("something artistic"
  beats "second viola in the London Symphony Orchestra") (Frawley HT pp.142–145 and ch.23).
- **Natal promise first.** Whether partnership comes easily is judged in `natal-synthesis.md` §2.14 (George AAS
  pp.195–197; Rushman). This file only *describes* the partner. Do not say "you will never marry" (Forrest CS;
  `consultation-ethics.md` §1, §9).
- **Gender-neutral by default.** Use the 7th house, its ruler, planets in it, Venus and Mars for everyone. The
  traditional texts assume a man asking about a wife or a woman asking about a husband (§6). Report those rules as
  **the source's convention**, apply the planetary functions to whoever is involved, and say which set you used
  (`synastry.md` §14 item 9). Same-sex couples and non-binary people get the same 7th-house method; do not
  reassign planets by gender unless the user asks for the traditional variant (then run both sets, §6).
- **Marriage = committed partnership.** The old rules speak of marriage, wives and husbands; modern readers mean any
  committed bond. Several old rules (death of spouses, slave-women, "harlots") reflect their era; omit or soften them.
- **Race and looks.** Hair, skin and eye colour are mostly set by ancestry, and Frawley knows of no way to read
  ancestry from a chart (Frawley HT pp.142–145). Describe build, manner and style, not ethnicity.
- **Consent.** Describing a hypothetical future partner needs no one's consent. Describing a *named* person ("is it
  my crush?") moves into `synastry.md` §1 rules: keep it about the client's patterns.
- **Birth time.** Steps 1–3, 6 and the lots need a reliable birth time (grade A/B). With an unknown time, use only
  Venus, Mars and the Moon/Sun by sign and aspect, and say so (`GUIDE.md` §3; `consultation-ethics.md` §6.2).
- Every reply ends with the reference-only reminder (`consultation-ethics.md` §1).

## 2. What to compute

| Need | Command | Field |
|---|---|---|
| Descendant, 7th cusp | `astro chart …` | `angles.dsc`; `houses.cusps[6]` (7th cusp, quadrant system); whole-sign 7th = the sign opposite the Asc |
| Planets in the 7th | `chart` | `points[].house == 7` (quadrant) and `points[].wholeSignHouse == 7`; report both if they differ |
| Ruler of the 7th | `chart` | domicile ruler of the 7th cusp sign (`signs.md` §1; traditional rulers first, modern noted), then that planet's `points[]` entry: `sign`, `house`, `essential` (dignity score), `sect`, `solarPhase` (`oriental` = morning rising), `retrograde`; aspects in `aspects` |
| Venus, Mars, Moon, Sun | `chart` | `points[]`, `aspects`, `dispositors` |
| Vertex | `chart` (no flag needed) | `angles.vertex` |
| Lots of Marriage | `chart` | `lots[]` named **`Marriage (men)`** (Asc + Venus − Saturn), **`Marriage (women)`** (Asc + Saturn − Venus), **`Marriage (Valens)`** (Jupiter→Venus by day, reversed by night); each has `sign`, `house`, `lord` |
| Lots the engine does not give | compute by hand (arithmetic mod 360) | Dorotheus' Venus→7th lot = Asc + Dsc − Venus; Dorotheus II.6 = Venus + Moon − Sun (projected from Venus; women: from Mars, i.e. Mars + Moon − Sun); Frawley's horary Part of Marriage = Asc + Dsc − Venus (`lots.md` §5) |
| Unknown birth time | `chart --time-unknown` | `timeUnknown` block: what not to read |
| Horary | `astro horary --lat --lon --tz <zone>` | `rulers`, `applyingAspects`, `chart.lots` |

Note that **Asc + Dsc − Venus** is both Dorotheus' Venus-to-the-7th lot (later writers moved the "degree of the
7th sign" to the Descendant degree; Dykes' note to Carmen II.5) and Frawley's horary Part of Marriage.

## 3. Step 1 — the Descendant and the sign of the 7th

- **Modern:** the Descendant sign describes the partners one **consciously** attracts; the more one-sidedly a person
  lives their rising sign, the more extreme the Descendant-sign partner (Burk ARH pp.168–175). Use the axis table in
  `synastry.md` §2.1. The Descendant's **element** shows the need the partner meets: Fire freedom and power, Air
  communication, Earth material security, Water emotional safety (George AAS pp.195–197).
- **Projection:** modern astrology reads the 7th sign as both the positive qualities of the ideal partner and the
  disowned qualities one projects onto partners (George AATP2 pp.728–729). A Libra rising who never owns their Aries
  side may first find the partner brave, later "reckless and domineering".
- **Traditional description:** Lilly reads looks from the 7th sign as a co-testimony with the significator ("observing
  also the sign on the 7th house"; Lilly/Zadkiel ITA p.193). Each sign's bodily "shape and form" is in Lilly CA
  ch.16; signs qualify, planets describe (Frawley HT ch.5).

## 4. Step 2 — planets in the 7th

- **Modern:** planets in the 7th (and 8th) are likely to be **projected onto partners**: Saturn in the 7th attracts
  Saturnine partners who carry the responsibility (Burk ARH pp.179–180). Read the planet as the partner's flavour.
- **Lilly's description rule:** if planets are in the 7th, take the one **nearest the cusp** as a describer, unless
  the Moon aspects a planet there, then take that one (Lilly/Zadkiel ITA p.193).
- **Hellenistic and Arabic verdicts disagree:** Rhetorius saw *every* planet in the 7th as a marriage problem (even
  Jupiter; Venus promiscuity; Saturn marrying a widow; Mercury a meddlesome spouse); Abu ʿAli later followed the
  benefic/malefic logic: Jupiter and Venus joy, Saturn sorrow, Mars distress, Mercury contention (George AATP2
  p.727). Report both; neither is a verdict on a modern relationship.
- **[Evol]** Hall reads 7th-house planets as relationship karma: Saturn "relationship debts", Uranus commitment
  difficulty and a need for space, Neptune a search for perfect love with past illusions (Hall PLA ch.11, pp.126–141).
  Popular level; label it.

## 5. Step 3 — the ruler of the 7th

The ruler of the 7th is individual to the chart, so for describing *this* person's partner it outranks Venus
(Brennan HA ch.13; `planets-in-houses.md` §13).

| Look at | Reading | Source |
|---|---|---|
| **Its sign** | Describes the partner's style and build (planet = the noun, sign = the adjective). Mars in a Venus sign (or Venus in a Mars sign) "is sure to be attractive" | Frawley HT pp.142–145 |
| **Its house** | What the person seeks from partnership (4th a home, 5th children, 2nd security, 11th a best friend) | George AAS pp.195–197 |
| | Where the partner comes from or is met: L7 in the 9th a "stranger" (foreigner); L1 and L7 in the same quarter, house or sign = someone living near | Lilly CA ch.49 ("From what part one shall Marry") |
| | L7 in the 3rd or 9th = a foreign spouse; L7 in the 11th favourable, in the 12th unfavourable; L7 in the 11th = met through an online network (Brennan's modern example) | Rhetorius via Brennan HA ch.13 (`planets-in-houses.md` §13 table) |
| **Its condition** | Dignified, in sect, angular, out of the beams = capacity to get that need met; debilitated, under the beams, cadent = difficulty | George AAS pp.195–197; `dignities.md` |
| **Its aspects** | Benefics helping = easier; malefics = friction. Dorotheus: infortunes aspecting the 7th sign and its lord fallen or corrupted bring "what I reported" (trouble through marriage); the lord's identity names the source: Saturn elders or the dead, Jupiter powerful people, Mercury lawsuits and words, Mars a "defective" union, Venus passion "like the burning of fire" | Dorotheus II.1, 15–20 (pp.120–121) |

## 6. Step 4 — Venus and Mars, and the gendered traditional significators

**Gender-neutral layer (default).**
- Valens' three prongs: **Venus** as the general significator of marriage for everyone, the **7th house, its
  planets and its lord** as the specific significators, and the **Lot of Marriage** (George AATP2 p.727, from
  Valens II.38). Good condition in all three = capacity for happy unions; mixed = mixed results.
- Venus shows what one values and how one attracts; Mars desire and pursuit (`natal-synthesis.md` §2.14). Venus vs
  Juno: what attracts vs what sustains commitment (George AAS, in `synastry.md` §2.1).
- **Dorotheus on Venus' triplicity lords** (II.1, 1–5, pp.118–119; II.3, 22–23, p.124): with Venus or angular and well placed =
  "full" support for marriage; fallen, under the beams = trouble. The first triplicity lord shows the early years
  of life in love, the second the later years (Dykes notes only the first two time the life).
- **Valens' Venus pictures** (II.38, Riley pp.102–105): Jupiter aspecting Venus = sociable people helped by
  partners, and it softens malefics; Venus angular and free of Saturn = happy marriages; Saturn opposing or
  ruling Venus "chills" marriages; Mercury with Venus = a young partner, and with Mars added, instability.

**Traditional gendered layer (the sources' convention; report as such).**
- Classical authors looked to Venus and Mars, **the Sun for a woman and the Moon for a man** (George AATP2 p.726,
  summarising Ptolemy, Valens, Dorotheus, Firmicus). Ptolemy's own chapter (Tetrabiblos IV.5) is not in the library;
  its content is known here only through George and Houlding (`synastry.md` §9).
- **Lilly's "What manner of person":** for a man, the planet **the Moon applies to next** describes the wife (Venus:
  "fair, slender and pleasant"); for a woman, the planet **the Sun applies to** describes the husband — Sun sextile or
  trine Saturn "grave and laborious", Jupiter "honest", Mars "violent", Venus "fond of pleasure and agreeable",
  Mercury "active and industrious". Lights in square or opposition = contention (Lilly CA ch.49; Lilly/Zadkiel ITA
  pp.192–193). Zadkiel's edition adds Uranus = "strange and eccentric"; that line is Zadkiel's, not Lilly's.
- **Dorotheus counts marriages from Venus for men and from Mars for women** (II.5; §10 below).
- **How to apply it today [synthesis]:** if the user asks for the traditional method, run both sets (Moon-and-Venus
  and Sun-and-Mars), say which one the source would use for a "man" or "woman" asker, and let the user decide which
  fits; otherwise rely on the gender-neutral layer. The traditional rules are about the asker's role in a
  heterosexual marriage of their time, not a statement about anyone's identity.

## 7. Step 5 — the Lots of Marriage

Formulas, reversal debates and quality grades are in `lots.md` §4–§6. The engine names follow the sources' sexes;
for a gender-neutral reading compute and report both Dorotheus lots, plus Valens' (which applies to everyone).

| Lot | What the sources read from it | Source |
|---|---|---|
| **Saturn→Venus** (`Marriage (men)`) and **Venus→Saturn** (`Marriage (women)`) | A planet on the lot or square it is "the indicator of the wedding"; an infortune on its angle in the 6th or 12th = much grief. **Lord of the lot** describes the spouse: Saturn (with the lord in the 7th) an older partner (Dykes: "or a sheikh"), or a relative if Saturn is in its own house; Jupiter someone "known, having a reputation"; Mars someone unknown or in a Mars trade (Sahl: a secret marriage); Venus pleasure; Mercury deception and quarrels. Lord strong, angular, aspected by benefics = "a good woman with no defect", noble benefit | Dorotheus II.2–3, II.4, 27–33 (pp.121–129) |
| **Valens' lot** (`Marriage (Valens)`): Jupiter→Venus by day, reversed by night | Its **ruler rising before the Sun (morning)** = marries early; **evening rising** = marries late; operative while setting = jealous or irregular marriage. Benefics with the "Marriage-bringer" or its ruler bring further marriages, especially in double-bodied signs. The point opposite is Valens' Lot of Adultery | Valens II.38 (Riley pp.105–106) |
| **Venus→7th** (manual: Asc + Dsc − Venus) | "Lot of pleasure and wedding": infortunes on it = unhappy choices; its lord badly placed, Venus under the beams and infortunes aspecting = marriage may not happen. Transits of Jupiter to it time the wedding (`relationship-timing.md`) | Dorotheus II.5, 4–8 (p.130) |
| **Sun→Moon from Venus** (manual) | Jupiter opposing or squaring it = marriage; women's version from Mars | Dorotheus II.6 (p.132) |
| **Valens' alternative** (men Sun→Venus, women Moon→Mars, from Asc) | Many planets with the Marriage-bringer = many marriages; Jupiter aspecting = legitimate, harmonious; Moon and Venus configured only with Jupiter and the Sun = **one marriage** | Valens II.38 (Riley pp.106–107) |

Use lots as **confirming testimonies**; they never outweigh the 7th ruler and Venus (`lots.md` §7; `synastry.md` §9).

## 8. Step 6 — the Vertex [Mod]

- Burk treats the Vertex as an **unconscious Descendant**: what one is drawn to without choosing it. Sign keys
  (Aries impulsive partners who take control … Capricorn "the adult", even a parent figure … Pisces compassionate,
  poor boundaries) are in `synastry.md` §2.1 (Burk ARH pp.176–179).
- The Vertex is the "fateful encounter" point; contacts to it arrive out of the blue (`synastry.md` §8.8).
- Needs an accurate birth time; give it little weight for births within about 23½° of the equator (Hand Essays
  p.135). Never let it carry the description alone.

## 9. Turning a significator into a person

Pick the **main significator** (ruler of the 7th; with a planet close to the 7th cusp or the Lilly Moon/Sun rule as
co-describers). Describe the planet, qualify it by its sign and that sign's ruler and other strong dignities, then
add close aspects (Frawley HT pp.142–145).

| Planet | Build (Frawley HT pp.142–145) | Lilly's portrait (CA ch.15, condensed, modernised) | Relative age (Frawley HT pp.142–145) |
|---|---|---|---|
| Saturn | Tall and slim; can give darker colouring | Dark or sallow, rough skin, looks at the ground, slow; serious, guarded | Significantly **older** (not necessarily ancient) |
| Jupiter | Big in height and build; fleshy in water signs | Comely, full face, well-spoken, honest or religious | Not stated; Frawley's scale runs from the Moon (youngest) to Saturn (oldest) |
| Mars | Short, muscular, solidly built | High colour, sharp eyes, often a scar, bold, quick to quarrel | About the same age |
| Sun | Tall and well built, big hair | Round face, bold, resolute, wants praise and esteem, outwardly decorous | About the same age |
| Venus | Short, soft-bodied | Round, lovely face, full eyes, well shaped, "rather short than tall" | About the same age |
| Mercury | Mid-height or a little above; slim; straight hair | Long face, high forehead, thin nose, slender, a busy talker, moves nimbly | Younger side (Mercury "gives signs for young people": Valens via Crane PGTA pp.62–64) |
| Moon | Fleshy, not tall; bigger if waxing | Round full face, pale; changeable; "an ordinary person" unless well dignified | **Younger** than the asker |

- **Sign adjustments:** Frawley's worked case: Mars at 4° Libra = short Mars ruled by short Venus, but in Saturn's
  exaltation and term, so mid-height, slim, not muscular; Mars in its detriment loses its usual muscle (Frawley HT
  pp.142–145). Lilly's planet portraits also vary by sign (Mars in water signs fairer hair, in earth signs brown) (Lilly
  CA ch.15).
- **Temperament:** the planet's nature and condition (dignified = its good side; debilitated = its faults) plus its
  aspects. Lilly's Sun-applies list in §6 is a ready temperament key.
- **Work:** the partner's job is the **10th from the 7th** (the radical 4th house) and its ruler; do not take the job
  from the partner's main significator, which describes the person, though it can rule options out ("a skinny little
  guy … will not be working as a blacksmith") (Frawley HT ch.23, pp.222–230; turned houses in `horary.md` §4.2). In a natal
  chart this is a derived-house reading [synthesis]: keep it to a field ("something technical", "public service").
- **Status and money:** whether the spouse is wealthy = the 8th (2nd from the 7th), its lord and planets in it
  (Lilly CA ch.49 "Whether she be rich"; Lilly/Zadkiel ITA p.193). Classical texts also read rank relative to the
  native's own eminence (George AATP2 p.726).
- **Origin:** see §12.

## 10. How many marriages or major partnerships?

Report each rule attributed; give **potential**, not a forecast. Rushman: the count of testimonies "indicates the
number of potential marriages, but is not necessarily the number of marriages the person will elect to have"
(`natal-synthesis.md` §2.14).

| Rule | Source |
|---|---|
| **Venus in a double-bodied sign** (Gemini, Sagittarius, Pisces; Virgo by some) = "not just a single marriage" | Dorotheus II.3, 13 (p.123) |
| Venus in a **movable (cardinal) sign** in her own place and strong = moving from partner to partner | Dorotheus II.4, 10 (p.125) |
| Venus in a **tropic or bicorporeal sign**, especially by night = "oft-married"; more so with Mercury | Valens II.38 (Riley p.102); Crane PGTA pp.62–64 |
| **Count the planets** between the MC and Venus (for men) or the MC and Mars (for women; if Mars is on the MC, count to Jupiter) = the number of marriages. Saturn among them = coldness; Mars = loss unless a benefic aspects | Dorotheus II.5, 1–2 (p.129); Lilly repeats it for women and calls it "Arabicall" (Lilly CA ch.49) |
| Lilly's preferred plurality test: the **lord of the 7th and the Sun** with Mars in common signs; **many planets in the 7th**; or the Sun in sextile/trine to many planets in the 7th | Lilly CA ch.49 |
| Many planets with Valens' **Marriage-bringer** = many marriages; Moon and Venus aspected only by Jupiter and the Sun = **one** | Valens II.38 (Riley pp.106–107) |
| Modality repetition: L7–L8 combinations once in fixed, twice in double-bodied, many times in movable signs (Rhetorius); use the modality idea for "how often" only, never for a partner's death | Brennan HA p.466 (`planets-in-houses.md` §13) |
| Rushman: mutable 1/7 axis, intercepted 7th, Sagittarius on the 7th, Jupiter in or ruling the 7th = more than one significant partnership | `natal-synthesis.md` §2.14 |
| **Counter-rule:** "outer-planet prone" relationship charts (outer planets tied to Venus or the 7th) feel fated and unusual but do **not** necessarily mean multiple marriages | Greene OP pp.154–155 (`synastry.md` §2.1) |

Gender-neutral use [synthesis]: run the MC count both to Venus and to Mars and report both as the source's two
conventions.

## 11. Age difference; early or late

| Indicator | Reading | Source |
|---|---|---|
| Main significator **Saturn** | Significantly older partner; **Moon** = younger; Sun, Venus, Mars = about the same age | Frawley HT pp.142–145 |
| Lord of the Saturn–Venus lot is Saturn (and in the 7th) | An older spouse | Dorotheus II.3, 4 (p.122) |
| Saturn with Venus, or Venus in Saturn's bound with Saturn aspecting | A widowed or older partner, or one "already marred" by an unpleasant matter | Dorotheus II.4, 13 (p.125) |
| Venus conjunct Saturn or ruled by Saturn **with Jupiter aspecting both** | Prominent or elderly partners | Valens II.38 (Riley p.103) |
| Saturn opposing Venus | Elderly or barren partners; with Jupiter opposing, high-ranking ones | Valens II.38 (Riley p.105) |
| **Mercury** aspecting Venus as a morning star, Saturn not involved | A young partner | Valens II.38 (Riley p.105) |
| Ruler of Valens' Marriage Lot **morning rising / evening rising** | Marries **early / late** | Valens II.38 (Riley p.106) |
| For women in Valens' text: Mars and Mercury both estranged from Venus | Marries late or stays single | Valens II.38 (Riley p.105) |
| Saturn in the 7th (modern) | Partners who are Saturnine (responsible, often older) | Burk ARH pp.179–180 |

Age gaps are also a Saturn-to-Venus transit theme ("age-gap or duty bonds"; `transits.md` §8.2), which belongs in
`relationship-timing.md`, not in the natal description.

## 12. Where and how the meeting happens

1. **House of the 7th ruler** = the life area through which the partner arrives (table in `planets-in-houses.md` §13
   "Ruler of 7": 3rd neighbourhood or study, 6th work, 9th abroad or higher study, 10th career, 11th friends and
   groups, 12th something private or institutional). Lilly adds direction: judge the quarter of the sky and the sign
   of the 7th and of L7, preferring the sign, to say from which direction the partner comes (Lilly CA ch.49).
2. **Planets in the 7th** and the **Venus house** colour the circumstances (Venus in the 10th: through work or
   status; Venus in the 9th: travel, study).
3. **The Vertex house** adds the "out of the blue" setting [Mod] (§8).
4. **Who brings it about or blocks it** (horary, but often quoted for natal): the ruler of the house whose lord helps
   or obstructs the significators — L3 siblings or neighbours, L4 parents, L11 friends, L12 hidden dealings (Lilly CA
   ch.49 "What shall be the occasion of hindring the Marriage").
5. **When:** hand over to `relationship-timing.md` (Jupiter on the lot or Venus: Dorotheus II.5, 7–10; Bell's windows).

## 13. Horary variant: "Describe the person I'll marry"

- Cast for the moment the question is understood: `astro horary --lat --lon --tz <zone>`. Method,
  strictures and significators: `horary.md` §3, §5, §7; relationship recipe: `horary.md` §14.2.
- **Significator of the future partner = the ruler of the 7th** (traditional rulers). The planet need not "look
  like" the person (`horary.md` §5.1); but for a description, describe *that* planet by sign and dignities as in §9
  (Frawley HT pp.142–145). Lilly also lets a planet in the 7th near the cusp, and the planet the Moon (asker's
  traditional co-significator in relationship questions) applies to, add to the description (Lilly/Zadkiel ITA
  p.193).
- **Profession:** the 10th from the 7th (radical 4th) and its ruler (Frawley HT ch.23, pp.222–230).
- **Whether and when they meet:** needs an applying aspect between L1 (or the Moon) and L7 with suitable reception;
  application to the 7th cusp or to the Part of Marriage is not enough (Frawley; `horary.md` §14.2). If there is no
  perfection, describe the 7th-house person as "the kind of partner the situation points to" and do not promise a
  meeting.
- **Default option:** "Will I ever marry?" is judged against what happens if nothing changes (`horary.md` §3).

## 14. Procedure and report pattern

**Procedure (natal).**
1. Intake and birth-time grade (`GUIDE.md` §3). Confirm it is the user's own chart.
2. Run `astro chart …`. Note the 7th cusp sign (quadrant and whole-sign), planets in the 7th, the 7th ruler's
   full condition, Venus, Mars, Moon, Sun, `angles.vertex`, and the three `Marriage` lots with their lords. Compute
   Asc + Dsc − Venus by hand if you want Dorotheus' Venus lot.
3. Natal promise in one sentence, from `natal-synthesis.md` §2.14 (not repeated here).
4. Pick the **main describer** (L7), plus up to two co-describers (planet nearest the 7th cusp; Venus; the Lilly
   Moon/Sun planet if the user wants the traditional layer). Write the description from §9 (build, manner,
   temperament, relative age), qualified by sign.
5. Add the Descendant/Vertex modern layer (§3, §8): what the person consciously and unconsciously seeks.
6. Add circumstances (§12), number (§10) and age (§11) **only if asked**, each attributed.
7. Look for **repetition**: three testimonies pointing the same way (e.g. Saturn ruling the 7th, Saturn on the lot,
   Venus in Capricorn → an older, serious partner) carry the reading; single testimonies are colour
   (`natal-synthesis.md` §2.15).
8. Point to `relationship-timing.md` for "when" and to `synastry.md` once a real person is in view.

**Report pattern.**
> **What the chart describes.** (Two or three sentences: the partner's manner and style from L7 in its sign, with
> co-describers; relative age if clear.)
> **What you look for in a partner** (Descendant element; Vertex [Mod]) and **what partnership asks of you**
> (projection note).
> **How and where** (house of L7; Venus house), with the source.
> **More than one partnership? Age?** (only if asked; each rule named with its author and a plain-English caveat).
> **Traditional variant** (if requested): Lilly's Moon/Sun rule, Dorotheus' Venus/Mars count, labelled as those
> authors' conventions.
> **Confidence:** birth-time grade; how many testimonies agree.
> *Reference only: these are traditional and modern astrological descriptions, not predictions about any real
> person, and your choices shape your relationships.*

## 15. Pitfalls

- **Over-specifying** (height, hair colour, job title, initials). Frawley and Lilly keep descriptions broad.
- **Reading ethnicity** from colouring rules (Frawley HT pp.142–145).
- **Forcing gender.** Assigning "husband = Sun/Mars" to a user who did not ask for the traditional method, or to a
  same-sex or non-binary user. Default to L7, Venus, Mars; label any gendered rule as the source's convention.
- **Quoting era-bound verdicts** (slaves, harlots, "his women will die") as if they described a modern partner.
  Keep the planetary logic (Saturn = older, serious; Mercury = young, talkative) and drop the social frame.
- **Counting marriages as fate.** The counts are traditional *potential* (Rushman); one partner can carry several
  testimonies, and modern lives include long unmarried partnerships.
- **Lots without a birth time**, or a lot outweighing the 7th ruler and Venus.
- **Vertex in tropical latitudes** (Hand Essays p.135).
- **Duplicating other files:** natal promise → `natal-synthesis.md` §2.14; two real charts → `synastry.md`; timing →
  `relationship-timing.md`.
- **Predicting the absent partner's choices** or confirming a crush is "the one" (`synastry.md` §1).

## 16. Sources

| Shorthand | Work (sections used) | Local file (`.cache/text/`) |
|---|---|---|
| Dorotheus II | Dorotheus of Sidon, *Carmen Astrologicum*, tr. B. Dykes (al-Ṭabarī version), Book II.1–6 "On Marriage" (printed pp.118–133), with Dykes' notes | `757049812-Carmen-Astrologicum-The-Umar-Al-Tabari-Translation-Dorotheus-Of-Sidon-Umar-Al-Tabari-Z-Library.txt` |
| Valens II.38 | Vettius Valens, *The Anthology*, tr. M. Riley (2022), II.38 "Marriage, Wedlock, and Happiness" (printed pp.102–107) | `927722928-Vettius-Valens-The-Anthology-2022.txt` |
| Lilly CA | William Lilly, *Christian Astrology* (1647): ch.15 "Another brief Description of the Shapes and formes of the Planets" and "The colours of the Planets and Signs"; ch.16 signs; ch.49 "Of Marriage" (Alkindus' aphorisms: occasion of hindering, how many husbands, from what part, what manner of person, rich or not) | `108678613-Christian-Astrology-Vol-1-William-Lilly.txt` |
| Lilly/Zadkiel ITA | Lilly, *An Introduction to Astrology*, ed. Zadkiel (1852): "To describe the Person and Qualities of the future Wife or Husband" (pp.192–194) | `AR___OceanofPDF.com_An_Introduction_to_Astrology_-_William_Lilly.txt` |
| Frawley HT | John Frawley, *The Horary Textbook*: ch.5 signs; ch.12 Part of Marriage (pp.115–126); ch.15 "Physical appearance" (pp.142–145); ch.23 tenth-house questions incl. the future spouse's job (pp.222–230) | `498208551-The-Horary-Textbook-by-John-Frawley-Z-lib-org.txt` |
| George AATP2 | Demetra George, *Ancient Astrology in Theory and Practice* vol. II, ch.70 "The Seventh House" (pp.725–737) | `766087434-Ancient-Astrology-in-Theory-and-Practice-…Volume-II-….txt` |
| George AAS | Demetra George, *Astrology and the Authentic Self*, ch.11 marriage analysis (pp.195–197) | `AR___OceanofPDF.com_Astrology_and_the_Authentic_Self_-_Demetra_George.txt` |
| Crane PGTA | Joseph Crane, *A Practical Guide to Traditional Astrology*, "Planets as Natural Significators: Love and Marriage" (printed pp.62–64, on Valens) | `662955876-A-Practical-Guide-to-Traditional-Astrology-Joseph-Crane-Z-Library.txt` |
| Burk ARH | Kevin Burk, *Astrological Relationship Handbook*: Asc/Dsc pp.168–175, Vertex pp.176–179, missing elements and 7th/8th projection pp.179–180 (PDF pages) | `469771786-Astrological-Relationship-Handbook-Kevin-B-Burk-2006-Serendipity-Press-compressed.txt` |
| Brennan HA | Chris Brennan, *Hellenistic Astrology*, ch.13 (Rhetorius' rulers of places) | via `planets-in-houses.md` §13 |
| Hall PLA | Judy Hall, *Past Life Astrology*, ch.11 "Past lives and relationships" (pp.126–141) [Evol, popular] | `AR___OceanofPDF.com_Past_Life_Astrology_-_Judy_Hall.txt` |
| Others via links | Rushman APA, Forrest CS (`natal-synthesis.md` §2.14); Greene OP, Hand Essays (`synastry.md` §2.1, §8.8); Bell TYT (`relationship-timing.md`) | see those files |

**Gaps:** Ptolemy's *Tetrabiblos* IV.5 (marriage) is not in the library; its rules appear only through George AATP2
and Houlding. Lilly's *Christian Astrology* Book III nativity chapters on marriage are not in the local text (only
Books I–II). No library book gives a validated method for reading a partner's **appearance** from a natal chart;
the descriptions above are horary rules applied by analogy [synthesis].
