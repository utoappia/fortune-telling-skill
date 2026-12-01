# Vedic astrology (Jyotish) — method guide

> `astro vedic …` below runs the Western engine (`astro`, see `../SKILL.md`) on its
> ephemeris. It takes the birth moment and coordinates, not a city name: `astro geo --q "<city>"` gives the latitude,
> longitude and time zone. `astro help` lists every option. The references are in `references/`.

**What the method is.** Jyotish, the astrology of India, reads a birth chart cast in the **sidereal** zodiac with
**whole-sign houses**, nine grahas (the Sun to Saturn plus the lunar nodes Rahu and Ketu; no outer planets), the Moon's
**nakshatra** (27 lunar mansions), **divisional charts** (vargas: the Navamsa D-9 for marriage and dharma, the Dasamsa
D-10 for career …) and **dasas**, planetary and sign periods that time the life (Vimshottari from the Moon's nakshatra;
Narayana and Drig from the signs). On top of the Parashari chart this library teaches the **Jaimini tools of the Sri
Jagannath Center (SJC) school** — chara karakas (the Atmakaraka), arudhas (the image of each house, AL, UL), rasi drishti
(sign aspects), argala (intervention) and the rasi dasas — plus a Nadi career method, a book on the nodes, nakshatra
lore and a remedies manual.

## 1. What the library supports, and what it does not

**Sources** (book notes in `../book-notes/vedic-astrology/`; tags used in every reference, §12):
- **The core — two real jyotish books of the same school (SJC, Sanjay Rath's lineage)** whose rules agree, whose charts
  carry birth data, and whose printed positions and dasa dates the engine reproduces: P. V. R. Narasimha Rao, *Lessons on
  Vedic Astrology* vol. I (**PVR**, students' summaries of 45 lessons, 2004–05) and Robert Koch, *The Spiritual
  Dimensions of Vedic Astrology* (**KOCH**, c. 2005; the full Drig-dasa algorithm with a dated worked chart).
- **Supporting works**: V. Raghuraman, *Vedic Nadi Astrology & Career* (**NADI**, 1996: a Saturn-based career method from
  the Nadi texts; 58 charts); Prash Trivedi, *The Rahu–Ketu Experience* (**TRIVEDI**, 2002: the nodes; 31 charts with
  data); Komilla Sutton, *Vedic Astrology: … your Indian star sign* (**SUTTON**: nakshatra attributes, compatibility
  factors, Sun-nakshatra ingress tables 1940–2010); an anonymous web course (**WEB**: dignity degrees, combustion orbs,
  varga spans, a fully solved chart with ashtakavarga and five dasa levels); Sannu Ahmed, *Vedic Astrology Rituals &
  Remedies* (**AHMED**: remedies, flagged); two Sri Vedaang School slide decks (**SVI**, **SVP**) and an anonymous Word
  scrapbook, *Unique Meanings of the Rising Signs* (**RS**), used for tables and as conflicts.
- **Not jyotish**: five older "Vedic" files (two on Vedic mathematics, two on Vedic philosophy, a publisher's sample)
  give only vocabulary (PKD) and a list of the classics (BHAR).

**The classics are not in the library.** *Brihat Parashara Hora Shastra* (BPHS), Jaimini's *Upadesa Sutras* (MJUS),
*Phaladeepika*, *Saravali*, *Brihat Jataka*, *Jataka Parijata*, *Uttara Kalamrita*, *Prasna Marga*, *Muhurta
Chintamani* — none is held. Where a rule is known only because KOCH or PVR quote a verse, the references say "BPHS via
KOCH" or "MJUS via KOCH": **second-hand, not checked against the classic**. Constants no book prints (the Lahiri formula,
the rules of nine vargas) are labelled **engine convention, book pending**.

| | Supported (sourced, and testable on the books' charts) | Thin (names, partial rules) | Not in the library |
|---|---|---|---|
| Chart | sidereal (Lahiri, options), mean/true node, whole signs, nakshatra and pada, tithi, BTS, vara, hora | panchanga yoga and karana (names only); HL/GL to ±2° | Sri lagna, Pranapada, Gulika/Mandi, sahamas (no formulas); KP; bhava-chalit / Placidus |
| Strength | dignities by sign and degree, friendship, combustion (four sets), MKS, badhaka, gandanta, baladi ends | avasthas (only the baladi ends and names) | shadbala, vimshopaka, planetary war, ishta/kashta |
| Vargas | D-1, D-2, D-3, D-9, D-10, D-20, D-24 (rules and checks); what all 16 show | D-4, D-7, D-12, D-16, D-27, D-30, D-40, D-45, D-60 (used, rule unstated; engine BPHS rule, flagged) | D-60 deities; even-sign dikpala order |
| Jaimini | chara karakas (8/7), sthira karakas, bhava and graha arudhas, rasi drishti, argala, devatas | — | chara dasha and the ayur dasas (Shoola, Niryana-shoola) |
| Dasas | Vimshottari (to deha), the conditional-dasha tests, Narayana (start, order, periods, three-parts rule), Drig (complete) | Narayana antardasa order (provisional) | the conditional dashas' periods, Kalachakra, Yogini, Ashtottari, Kendradi, Sudasa, Moola |
| Yogas | ~60 with exact conditions and timing rules | neecha-bhanga (partial) | nabhasa, lunar/solar yogas, Manglik, the classical dhana/arishta lists |
| Transits | Moon-based gochara, sade sati, murthis, node transits, Nadi transits over natal planets | ashtakavarga thresholds and one oracle chart | ashtakavarga rules, vedha table |
| Delineation | SJC topic dictums (career, marriage, children, siblings, parents, learning, money, travel, health, longevity, spirituality); Nadi career | — | planet-in-sign / planet-in-house / bhava-phala / dasa-phala of the classics |
| Other | Tithi Pravesha (rules), mundane new-year and nomination charts | muhurta (a few lists) | muhurta, prashna (horary), ashtakoota matching, KP |

## 2. How jyotish differs from Western astrology, and when to use it

| | Western (`../western-astrology/`) | Jyotish (here) |
|---|---|---|
| Zodiac | tropical (signs from the equinox) | **sidereal** (signs from the stars): every position ~24° earlier today, so the Sun sign is usually the previous Western sign |
| Houses | quadrant systems by default (Placidus, …) | **whole signs**: the rising sign is the 1st house |
| Planets | + Uranus, Neptune, Pluto, asteroids | the nine grahas; Rahu and Ketu are full grahas with dignities and dasas |
| The Moon | one factor among many | central: the nakshatra, the Vimshottari seed, gochara from the Moon |
| Timing | transits, progressions, solar arcs, returns, profections | **dasas** (Vimshottari, Narayana, Drig) first, then transits |
| Detail | aspects with orbs | **vargas** (one chart per life area), sign aspects, argala, arudhas |

- **Never mix the zodiacs.** A Vedic placement and a Western one are different statements; give each in its own terms.
  The hard rule of this library: no Vedic content goes into `../western-astrology/`.
- **Use it** for a life reading by topic (career, marriage, children, learning, money, health, longevity, spirituality),
  for "which period am I in?" (the dasas), the year ahead (dasas + transits + the Tithi Pravesha chart), sade sati, Rahu /
  Ketu periods, the user's nakshatra, and whenever the user asks for Vedic, Indian or sidereal astrology, jyotish, kundli,
  dasha, nakshatra or a Hindu-calendar item.
- **Alongside the other methods** (`../SKILL.md` "Which methods?"): for a life or timing question it is an independent
  witness next to Western, 八字 and 紫微; run it when the birth time is known. Report agreements briefly and
  contradictions plainly ("the Vedic periods put the change in 2027, the Western transits in late 2026"). Its dasas are
  the counterpart of 大運 and of Hellenistic time-lords; do not merge them.
- **Not here**: a yes/no question asked now (Vedic prashna is not in the library: use Western horary, 奇門, 梅花 or 六爻);
  choosing a date (muhurta is missing: use `../shared/zeri.md`, `best-time` or Western electional); a 36-point marriage
  match (ashtakoota is missing: use SUTTON's factors as hers, plus Western synastry or 八字 合婚); KP readings.

## 3. Intake

Ask once, briefly, for what is missing:
1. **Birth date, time and place.** The time matters more than in most methods: the D-9 lagna changes every ~9 minutes,
   the D-20 every ~6, the D-24 every ~4, the D-60 every ~2 (`references/chart-conventions.md` §7). Ask how exact the time
   is (a birth certificate, "around 3 pm").
2. **The time zone the clock used** (war time, local mean time before standard zones; `chart-conventions.md` §6). Look the
   place up with `astro geo --q "<city>"`.
3. **The question** (life overview, one topic, a period or year) and the dates of interest.
4. Optional: whether they follow a particular ayanamsa (Raman, KP) or node, and known life events (marriage, first job,
   children) if the time is uncertain (rectification, `chart-conventions.md` §7).
- **Unknown time**: read the planets by sign and nakshatra (the Moon's nakshatra only if it does not change that day),
  the Vimshottari dasa only if the Moon's nakshatra is certain (the balance shifts with the hour), and transits from the
  Moon; skip the Lagna, houses, vargas, arudhas, karakas that depend on close degrees, and the rasi dasas. Say so.

## 4. Commands

```
astro geo --q Chennai                                                                  # latitude, longitude, time zone
astro vedic --date 1970-04-04 --time 17:47:13 --tz Asia/Kolkata --lat 16.167 --lon 81.133 --text      # natal chart, all three dasas
astro vedic --date 1970-04-04 --time 17:47:13 --tz Asia/Kolkata --lat 16.167 --lon 81.133 --at 2026-11-28 --text   # + running periods and transits
astro vedic --date 1970-01-21 --time 22:47:54 --tz Asia/Kolkata --lat 16.533 --lon 81.733 --year 2027 --levels 3 --text  # the periods in 2027 to PD level
astro vedic --date 1947-09-18 --time 08:23:43 --tz -08:00 --lat 37.767 --lon -122.417 --dasas drig --text   # Koch's monk: Drig dasa only
astro vedic --utc 1970-05-27T13:37:03Z --lat 19.08 --lon 76.53 --node true --levels 5 --from 1969-04-01 --to 1969-05-01   # the web course's chart, to prana level
```

| Option | Values (default first) | Meaning | Reference |
|---|---|---|---|
| `--ayanamsa` | `lahiri` \| `raman` \| `kp` \| `fagan-bradley` \| `true-chitra` \| `none` | sidereal zero point | `chart-conventions.md` §2 |
| `--node` | `mean` \| `true` | lunar node | `chart-conventions.md` §3 |
| `--houses` | `whole` \| `bhava` | bhava adds the ±15° sandhi view | `chart-conventions.md` §4 |
| `--sunrise-def` | `centre` \| `limb` \| `refraction` | sunrise for hora, vara, HL/GL, the day/night tests | `chart-conventions.md` §5 |
| `--karakas` | `8` \| `7` | chara karakas with Rahu, or the 7-scheme for entities | `karakas-and-arudhas.md` §2 |
| `--vargas` | `1,2,3,9,10,20,24` (also `4,7,12,16,27,30,40,45,60`, flagged unsourced) | divisional charts printed | `vargas.md` |
| `--dasas` | `vimshottari,narayana,drig` | which dasas | `vimshottari.md`, `rasi-dashas.md` |
| `--seed` | `moon` \| `lagna` \| `sun` \| `utpanna` | Vimshottari seed | `vimshottari.md` §5 |
| `--year-length` | `365.25` \| `365.2425` \| `360` \| `sun` | Vimshottari year | `vimshottari.md` §4 |
| `--rasi-year-length` | `sun` \| `365.25` | Narayana / Drig year | `rasi-dashas.md` §6 |
| `--levels N` | 2 (3 with a window); up to 6 with `--year` or `--from/--to` | dasa depth (MD … deha) | `vimshottari.md` §3 |
| `--at DATE` | — | running periods and transits on that date | `transits.md` |
| `--year Y`, `--from D --to D` | — | list the periods inside a window | — |
| `--lifespan Y` | 120 | compress the rasi dasas (an event or institution chart) | `rasi-dashas.md` §6 |
| `--rahu-aspects` | `koch` \| `pvr` \| `trines` \| `seventh` | Rahu's graha drishti | `drishti-and-argala.md` §2 |
| `--ketu-aspects` | `none` \| `trines` | Ketu's graha drishti | same |
| `--node-dignity` | `pvr` \| `trivedi` \| `web` | Rahu/Ketu dignities | `rahu-ketu.md` §1 |
| `--combustion` | `classical` \| `koch` \| `pada` \| `deck` | combustion orbs and exceptions | `grahas-and-signs.md` §6 |
| `--argala` | `koch` \| `pvr` | argala scheme | `drishti-and-argala.md` §5 |
| `--mks-mercury` | `7` \| `4` | Mercury's marana karaka sthana | `grahas-and-signs.md` §8 |
| `--malika` | `no-nodes` \| `nodes` | Graha-malika with or without the nodes | `yogas.md` §8 |
| `--sa-ke` | `sign` \| `degrees` | Saturn and Ketu both in a rasi-dasa start sign | `rasi-dashas.md` §2 |
| `--text` | JSON | the printed tables | — |

Output: the header (ayanamsa value, node, houses), the Lagna with its nakshatra, lord, Paka lagna and badhaka; the
panchanga; a graha table (position, nakshatra and pada with lord, house, dignity, compound relation to the sign lord,
flags: retrograde, combust, vargottama, gandanta, MKS, baladi state; chara karaka); the house table; each varga with its
lagna margin in minutes; chara karakas, Karakamsa, Ista-devata, sthira karakas; bhava and graha arudhas; HL, GL, yogada;
graha drishti; argala per house (with bandhana); yogas with their condition, strength notes and fructification;
conditional dashas that apply; Vimshottari with bhoga; Narayana and Drig dasas with paka, bhoga and AD signs; with `--at`
the running periods and the transits from the Moon. JSON blocks carry `source` keys for citation. Not computed:
ashtakavarga, shadbala, Tithi Pravesha, panchanga yoga/karana, Sri lagna, Pranapada, Gulika, sahamas, the ayur dasas.

## 5. Reading procedure

1. **Conventions.** Run the chart; check the header (Lahiri, mean node, whole signs unless the user asked otherwise),
   the birth-time margins of the vargas you will use, and the nakshatra / sign borders (`chart-conventions.md`).
2. **The D-1 frame.** The Lagna, its lord and its placement; the Moon (sign, nakshatra, paksha); the Sun; dignities,
   combustion, retrogression and MKS of each graha; functional benefics and the yogakaraka for the lagna
   (`grahas-and-signs.md`); the houses and lords (`houses.md`).
3. **The topic varga** (`vargas.md` §5): the D-10 for career, D-9 for marriage and dharma, D-7 children, D-3 siblings,
   D-12 parents, D-24 learning, D-2 money, D-4 property and residence, D-20 spirituality. In it: **the house → its lord →
   the occupants → rasi drishti → graha drishti → argala / virodhargala → kartari**, then the karaka (`houses.md` §4,
   `drishti-and-argala.md`).
4. **Karakas** (`karakas-and-arudhas.md`): the AK and its condition; the topic's chara karaka (AmK career, DK spouse, PK
   children, MK mother, PiK father, BK siblings and guru); sthira karakas for relatives.
5. **Arudhas** (`karakas-and-arudhas.md` §6–7): the AL (image), the 2nd, 3rd/6th, 7th and 12th from it; the topic's
   arudha (A10 work, A7 / UL partner and marriage, A5 recognition, A9 fortune, A6 / A8 troubles); the three views of the
   house (real, tangible, perceived).
6. **Yogas** (`yogas.md`): which yogas the engine found; their strength in D-9; when they fructify (by house, natural
   ages, the Sun igniting and the Moon sustaining).
7. **Timing** — always from the engine's dates (`../SKILL.md` "Time frames"):
   - **Vimshottari** (`vimshottari.md`): the MD and AD lords, what they rule, occupy and aspect, bhoga, the AK's dasa,
     arudhas in the ADs; judged from the AL (KOCH);
   - **Narayana dasa** (`rasi-dashas.md`): the dasa sign from the Lagna, the progressed lagna, the three-parts slots,
     paka and bhoga; judged from the Lagna or its 7th;
   - **Drig dasa** for spiritual events (`spirituality.md` §5);
   - the conditional dasha that applies, if any (mention it).
8. **Transits** (`transits.md`): Saturn and Jupiter (and the nodes) from the Moon, over the AL and the dasa signs; sade
   sati; for career Raghuraman's transits over natal planets (`nadi-career.md`).
9. **Topic rules** (`topics.md`, `nadi-career.md`, `spirituality.md`, `rahu-ketu.md`): apply the books' dictums for the
   question.
10. **Synthesis.** Tie each theme to two or three testimonies (a varga, a karaka, an arudha, a dasa); when the books
    disagree and it matters, use the default and say a variant exists (`references/disagreements.md`).

## 6. Request → reference

| User says… | Run | Read |
|---|---|---|
| "Do my Vedic chart / kundli" | `astro vedic … --text` | §5; `grahas-and-signs.md`, `houses.md`, `yogas.md` |
| "Which dasha am I in? What does it mean?" | `--at today` | `vimshottari.md` §7, `rasi-dashas.md` §7, `rahu-ketu.md` §6 |
| "What will next year bring?" | `--year Y --levels 3` (and `--at` dates) | `transits.md`; `annual-and-mundane.md` §3 |
| "What will the year bring for the world / a country?" (when asked, or as a world method) | `astro vedic-newyear --year Y`, then `astro vedic --utc <moment> --lat --lon` for the capital: the Mesha sankranti and Chaitra charts first | `annual-and-mundane.md` §4 |
| "My career / job change / promotion" | `--vargas 1,10 --at …` | `topics.md` §1; `vargas.md` §8; `nadi-career.md` |
| "When will I marry? My spouse?" | `--vargas 1,9` | `topics.md` §2; `vargas.md` §7 |
| "Are we compatible?" | both charts | `topics.md` §3; `nakshatras.md` §5–6 |
| "Children" | `--vargas 1,7` (D-7 flagged) | `topics.md` §4 |
| "Health / longevity" | — | `topics.md` §6 (policy) |
| "Am I in sade sati?" | `--at today` | `transits.md` §3 |
| "Rahu dasha / Ketu / Kala-sarpa" | — | `rahu-ketu.md` |
| "My nakshatra" | — | `nakshatras.md` |
| "My Atmakaraka / spiritual path / guru / deity" | `--vargas 1,9,20 --dasas drig` | `spirituality.md`; `karakas-and-arudhas.md` |
| "Remedies / gemstone / mantra" | — | `remedies.md` (policy) |
| "How is this computed? Which ayanamsa?" | — | `chart-conventions.md`; `disagreements.md` |
| "Show a worked example" | — | `worked-examples.md` |

## 7. Defaults (full list with every alternative: `references/disagreements.md`)

Lahiri, mean node, whole-sign houses, the Sun's centre for sunrise; 8 chara karakas (Rahu by 30° − degrees); Rahu aspects
5/7/9/12, Ketu none; PVR's node dignities (exalted Ge/Sg); the classical combustion orbs; Mercury's MKS the 7th; KOCH's full
argala; Vimshottari from the Moon with 365.25-day years; rasi dasas with Sun-based years; Graha-malika without the nodes;
the standard nakshatra deity list; the Moon's nakshatra (not the Sun's); gochara from the Moon.

## 8. Pitfalls

- **Tropical positions.** Never read a Western chart's signs as Vedic; always run `astro vedic`.
- **A varga on a doubtful time.** Check the engine's lagna margin before reading a varga's houses.
- **Quoting a classic you have not seen.** "BPHS says" only with "as Koch quotes it"; never from memory.
- **Unsourced vargas.** D-7, D-12, D-30, D-60 come from the engine's BPHS rules, not a library book: say so if a verdict
  rests on them.
- **Inventing periods.** The conditional dashas, Kalachakra, Yogini, Shoola and the Kendradi dasas have no computation
  here; never estimate their dates.
- **Ashtakavarga from memory.** The bindu rules are missing; use the thresholds only with a computed table (none yet).
- **Mixing schools.** Raghuraman's Saturn method, Trivedi's node rules and the SJC rules are separate; attribute each.
- **Sutton's Sun nakshatra** is not the classical janma nakshatra.
- **Remedies as necessities.** Never (§9, `remedies.md`).

## 9. Presenting the reading; policy

- **Results, not technique** (`../SKILL.md` "Presenting the answer"): "the next two years favour a move into a more
  independent role; mid-2027 is the clearest window", not "Jupiter AD with bhoga in the 10th, A10 aspected by GL".
  No Sanskrit terms, planet or dasa names, book names or citations unless the user asks how. Echo the birth data and the
  conventions only when a variant would change the answer (e.g. "with the Raman ayanamsa your Moon would be in the
  previous nakshatra").
- **Reading policy** (`../SKILL.md`): longevity, death, illness, children, accidents and legal matters are read from the
  books' rules at their own confidence (PVR's and KOCH's dictums, Trivedi's "death-inflicting period if other factors
  point the same way") — neither softened nor made more certain; single-factor dictums (a planet in the 8th) are
  presented as single factors. Every reply ends with a short reference-only reminder; health questions add: consult a
  doctor. Crisis referral first if someone seems at risk; a third party's private matters need their consent.
- **Remedies** are recorded as attributed traditional practice: never presented as needed, no fear, no purchase, no
  substance or treatment (`references/remedies.md`).

## 10. Gaps

- **The classics** (BPHS, Jaimini Upadesa Sutras, Phaladeepika, Saravali, Brihat Jataka, Jataka Parijata, Uttara
  Kalamrita, Prasna Marga, Muhurta Chintamani) and the SJC books the two core books defer to — Sanjay Rath's *Narayana
  Dasa* (2001) and *Varga Chakra* (2002), PVR's *Vedic Astrology: An Integrated Approach* (2001), the Jagannatha Hora
  manual — are missing (`../book-notes/MISSING-BOOKS.md`). Bhardwaj's sample lists the standard texts of each branch
  (Siddhanta, Samhita, Hora: Jataka, Tajika, Prashna) (BHAR pp.16, 20–22).
- **Unsourced engine conventions**: the Lahiri constant, nine varga rules, equal horas, HL/GL to ±2°, the Narayana AD
  order.
- **Absent techniques**: ashtakavarga rules, shadbala, avasthas in full, planetary war, panchanga yoga/karana, Sri lagna,
  Pranapada, Gulika/Mandi, sahamas, the conditional dashas' periods, Kalachakra, Yogini, chara and ayur dasas, Tithi
  Pravesha computation, muhurta, prashna, ashtakoota, Manglik, KP, the classical planet-in-house delineations.
- **Engine notes for the lead**: see the final report of this batch.

## 11. Reference index

| File | Contents |
|---|---|
| `references/chart-conventions.md` | sidereal zodiac, ayanamsa options, mean/true node, whole-sign and bhava houses, sunrise and hora, LMT, birth-time sensitivity and rectification, chart styles |
| `references/grahas-and-signs.md` | sign and planet tables, dignities with degrees, strength order, retrogression, friendship (natural, temporary, compound), combustion sets, avasthas, MKS, badhaka, gandanta, functional benefics by lagna, lagna portraits |
| `references/nakshatras.md` | the 27 with span, lord, deity, yoni, gana, guna, aim, nadi; symbols, stars, Sun bands; padas; Moon vs Sun; tara bala; compatibility factors; node nakshatras; muhurta lists |
| `references/houses.md` | the twelve bhavas, groups, house karakas, judging a house (the project analogy), three views, planet as lagna, bhavat bhavam, lordship rules, the 8th house |
| `references/drishti-and-argala.md` | graha drishti, the four Rahu-aspect schemes, rasi drishti table, argala / virodhargala, Ketu reversal, bandhana, kartari |
| `references/vargas.md` | planes and sets, the sourced varga rules, the Navamsa, unsourced vargas, what each varga shows, amsa deities, how to read D-9 and D-10 |
| `references/karakas-and-arudhas.md` | naisargika, chara (8/7) and sthira karakas, ties, the AK; bhava and graha arudhas and their reading; Paka, Hora, Ghati lagnas, yogada, other points |
| `references/yogas.md` | raja, dusthana, benefic, wealth, learning, Moon/Jupiter, Maha-purusha, AL, karaka, malefic and node yogas with conditions; fructification timing; ascetic yogas |
| `references/vimshottari.md` | years, balance, AD table, levels, year length, seeds, conditional dasha tests, how to read a period, bhoga, exchange of results |
| `references/rasi-dashas.md` | Narayana dasa (start, order, periods, ADs, three-parts rule, divisional NDs), strength tests, Sun-based years, compression, judging a sign period, Drig dasa, the Kendradi family |
| `references/transits.md` | Moon-based gochara, sade sati, murthis, vedha, AL and dasa-sign transits, ashtakavarga thresholds, Rahu/Ketu transits and returns, eclipses, Raghuraman's transits over natal planets |
| `references/annual-and-mundane.md` | panchanga, months and adhika masa, Tithi Pravesha, mundane new-year and nomination charts, muhurta notes |
| `references/topics.md` | career, marriage, compatibility, children, siblings and parents, health and longevity, learning, travel, money; question → files |
| `references/nadi-career.md` | Raghuraman's Saturn method: directions and purusharthas, Nadi rules, Saturn in signs and combinations, career timing |
| `references/spirituality.md` | AK, Karakamsa, devatas and deity lists, D-20, Drig-dasa events, tithi and BTS, death and after-death |
| `references/rahu-ketu.md` | node dignities (all schemes), aspects, D-9 importance, maturity, Kala-sarpa variants, Shakti yoga, Rahu/Ketu dashas, karmic control planets, the axis by sign and house |
| `references/remedies.md` | mantras, node propitiation, deity worship and fasting, trees and yantras, gem rules, observances — attributed, with the policy |
| `references/worked-examples.md` | Koch's monk, PVR's own chart and lady, Rath, Clinton, Reagan, Aurobindo, Aishwarya Rai, the web chart; the Trivedi, Raghuraman and Sutton regression sets |
| `references/disagreements.md` | every disagreement between the books with the default and the engine option |

## 12. Sources

| Tag | Work | Local file |
|---|---|---|
| PVR | P. V. R. Narasimha Rao, *Lessons on Vedic Astrology*, vol. I (lessons 1–45), compiled by the students of SJC-Boston, 2005; cited by PDF page of the text (each PDF page = two printed pages) and lesson #point (note `rao-lessons-on-vedic-astrology-vol1`) | `.cache/text/vedic/147066945-Vedic-Astrology.txt` |
| KOCH | Robert A. Koch, *The Spiritual Dimensions of Vedic Astrology* (Paravidya, c. 2005); PDF page of the OCR text (note `koch-jyotish-spiritual-dimensions`) | `.cache/text/vedic/608985638-Jyotish-the-Spiritual-Dimensions-of-Vedic-Astrology-R-Koch.txt` |
| NADI | V. Raghuraman, *Vedic Nadi Astrology & Career* (Sterling, 2nd ed. 1996); PDF page, printed = PDF − 8 (note `raghuraman-vedic-nadi-astrology-career`) | `.cache/text/vedic/487352180-Jyotish-1996-Vedic-Nadi-Astrology-and-Career-pdf.txt` |
| TRIVEDI | Prash Trivedi, *The Rahu–Ketu Experience* (Sagar, 2002); PDF page of the Vision OCR, printed = PDF − 22 (note `trivedi-rahu-ketu-experience`) | `.cache/text/vedic/655190687-Astrology-Vedic-Eook-Prash-Trivedi-Rahu-Ketu-Experience.ocr.txt` |
| SUTTON | Komilla Sutton, *Vedic Astrology: How to discover the secrets of your Indian star sign* (c. 2000); PDF page, printed = PDF + 1 (note `sutton-vedic-astrology-indian-star-sign`) | `.cache/text/vedic/753994265-Jyotish-2000-Vedic-astrology.txt` |
| WEB | anonymous web course "Introduction to Indian Vedic astrology", lessons 1–10 + "Eighth house" (c. 2003–08); PDF page (note `anon-vedic-astrology-basic-lessons`) | `.cache/text/vedic/213761546-116416794-Vedic-Astrology.txt` |
| AHMED | Sannu Ahmed, *Vedic Astrology Rituals & Remedies* (Kindle, c. 2025); PDF page (note `ahmed-vedic-astrology-rituals-remedies`) | `.cache/text/vedic/935086186-Jyotish-Sannu-Ahmed-Vedic-Astrology-Rituals-and-Remedies-Kindle.txt` |
| SVI | Sri Vedaang School, *Vedic Astrology — Introduction and Basics; Nakshatras* (slides); slide number (note `sri-vedaang-introduction-basics-vedic-astrology`) | `.cache/text/vedic/523927146-Introduction-and-Basics-to-Vedic-Astrology.txt` |
| SVP | Sri Vedaang School, *Planets in Vedic Astrology* (slides); slide number (note `sri-vedaang-vedic-astrology-planets`) | `.cache/text/vedic/439588598-Vedic-Astrology-Planets.txt` |
| RS | anonymous scrapbook, *Unique Meanings of the Rising Signs in Vedic Astrology* (.docx); by heading or embedded image (note `anon-unique-meanings-rising-signs`) | `.cache/text/vedic/464492961-Unique-Meanings-of-the-Rising-Signs-in-Vedic-Astrology.txt` |
| PKD | Parama Karuna Devi, *Introduction to Vedic Knowledge* vol. 4 (2012), pp.22–28 only: names of rasis, varas, tithis, ritus (note `parama-karuna-devi-vedic-knowledge-vedangas`) | `.cache/text/vedic/413453240-Introduction-to-Vedic-Knowledge.txt` |
| BHAR | K. K. Bhardwaj, *The Essence of Vedic Astrology* (publisher's sample), pp.16, 20–22: the list of classical texts (note `bhardwaj-essence-of-vedic-astrology`) | `.cache/text/vedic/512050148-Essence-of-Vedic-Astrology.txt` |
| not used | R. K. Thakur, *The Essentials of Vedic Mathematics*; B. K. Tirtha, *Vedic Mathematics*; P. C. and K. Nayak, *Vedic Vichar* — no jyotish (notes `thakur-essentials-vedic-mathematics`, `tirtha-vedic-mathematics`, `nayak-vedic-vichar`) | `.cache/text/vedic/635405987-The-Essentials-of-Vedic-Mathematics-by-Rajesh-Thakur-260820173117.txt`; `.cache/text/vedic/77102820-Vedic-Mathematics-ORIGNAL-BOOK.txt`; `.cache/text/vedic/527550322-Vedic-Vichar.txt` |
| engine check | the skill's engine run on the books' birth data (Lahiri, mean/true node); not a book | `../western-astrology/engine/` |
