# Vimshottari dasa and the conditional nakshatra dashas

**Use this file when** you compute or read Vimshottari periods: the years, the balance at birth, the sub-period order,
the year length, the seed (Moon, Lagna, Sun, utpanna), the levels down to deha, bhoga, the exchange of results, how to
judge a mahadasa and antardasa, and which conditional dasha (Dwisaptati, Shashti-hayani, Ashtottari …) applies. Rahu and
Ketu periods in detail: `rahu-ketu.md` §6. The sign-based dasas (Narayana, Drig): `rasi-dashas.md`.

Contents: §1 years and order · §2 balance · §3 sub-periods and levels · §4 year length · §5 seed · §6 conditional
dashas · §7 how to read a period · §8 bhoga · §9 exchange of results · §10 other nakshatra dashas · §11 engine.

Tags as in `../GUIDE.md` §12.

## 1. Years and order

| Lord | Ke | Ve | Su | Mo | Ma | Ra | Ju | Sa | Me | total |
|---|---|---|---|---|---|---|---|---|---|---|
| Years | 7 | 20 | 6 | 10 | 7 | 18 | 16 | 19 | 17 | 120 |
| Nakshatras | Ashwini, Magha, Mula | Bharani, P.Phalguni, P.Ashadha | Krittika, U.Phalguni, U.Ashadha | Rohini, Hasta, Shravana | Mrigashira, Chitra, Dhanishtha | Ardra, Swati, Shatabhisha | Punarvasu, Vishakha, P.Bhadrapada | Pushya, Anuradha, U.Bhadrapada | Ashlesha, Jyeshtha, Revati | |

Years WEB p.24–25 (its table gives each nakshatra's starting longitude, lord and years: 0°00′ Ashwini Ketu 7 … 11s 16°40′
Revati Mercury 17), SVI slides 12, 18 and RS; the lord order is implicit in PVR's nakshatra table (PDF 57–58). A
120-year paramayus "in Kali yuga" (PVR L36 #5, #7). The dasa "shows the progression of the Moon", the state of mind, and
works for everyone (PVR L12 #5, L25 #13, L40 #2).

## 2. Balance at birth

The first dasa belongs to the lord of the seed's nakshatra (the Moon's by default) and is reduced in proportion to the
seed's progress through that nakshatra (WEB p.24–26):

- f = the elapsed fraction of the nakshatra (degrees past its start / 13°20′);
- **balance = Y(lord) × (1 − f)**; the first MD started at birth − Y × f (before birth).

Example (WEB p.26, solved chart): the Moon 7°31′13″ Aq in Shatabhisha (Rahu), elapsed 0.0640 → Rahu balance 16.85 y; the
Rahu MD began on 1 Apr 1969, before the 27 May 1970 birth. PVR's lady (R2): the Moon 28°58′ Ge, Punarvasu pada 3 →
Jupiter balance 5.24 y (engine check). Raghuraman prints balances such as "Saturn 2y 6m", "Ketu 3m 22d" (NADI p.56–83);
`worked-examples.md` §9 says which of them fit.

## 3. Sub-periods and levels

- **Antardasa (AD) of lord j inside the MD of lord i = Y_i × Y_j / 120 years**, starting with the MD lord itself and
  following the cycle (WEB p.24–26; PVR). The pratyantardasa (PD) divides an AD the same way, then sookshma (SD), prana,
  deha (PVR L10 #8–9, L27 #24, PDF 71).
- AD lengths (years-months-days, 12 months of 30 days; the Rahu and Ketu rows = TRIVEDI p.216 and p.222):

| MD \ AD | Ke | Ve | Su | Mo | Ma | Ra | Ju | Sa | Me |
|---|---|---|---|---|---|---|---|---|---|
| Ke (7 y) | 0y4m27d | 1y2m0d | 0y4m6d | 0y7m0d | 0y4m27d | 1y0m18d | 0y11m6d | 1y1m9d | 0y11m27d |
| Ve (20 y) | 1y2m0d | 3y4m0d | 1y0m0d | 1y8m0d | 1y2m0d | 3y0m0d | 2y8m0d | 3y2m0d | 2y10m0d |
| Su (6 y) | 0y4m6d | 1y0m0d | 0y3m18d | 0y6m0d | 0y4m6d | 0y10m24d | 0y9m18d | 0y11m12d | 0y10m6d |
| Mo (10 y) | 0y7m0d | 1y8m0d | 0y6m0d | 0y10m0d | 0y7m0d | 1y6m0d | 1y4m0d | 1y7m0d | 1y5m0d |
| Ma (7 y) | 0y4m27d | 1y2m0d | 0y4m6d | 0y7m0d | 0y4m27d | 1y0m18d | 0y11m6d | 1y1m9d | 0y11m27d |
| Ra (18 y) | 1y0m18d | 3y0m0d | 0y10m24d | 1y6m0d | 1y0m18d | 2y8m12d | 2y4m24d | 2y10m6d | 2y6m18d |
| Ju (16 y) | 0y11m6d | 2y8m0d | 0y9m18d | 1y4m0d | 0y11m6d | 2y4m24d | 2y1m18d | 2y6m12d | 2y3m6d |
| Sa (19 y) | 1y1m9d | 3y2m0d | 0y11m12d | 1y7m0d | 1y1m9d | 2y10m6d | 2y6m12d | 3y0m3d | 2y8m9d |
| Me (17 y) | 0y11m27d | 2y10m0d | 0y10m6d | 1y5m0d | 0y11m27d | 2y6m18d | 2y3m6d | 2y8m9d | 2y4m27d |

  Each row is read in cycle order starting from the MD lord (Rahu MD: Ra, Ju, Sa, Me, Ke, Ve, Su, Mo, Ma). TRIVEDI's OCR
  reads Ke–Ju "0y11m16d"; the value is 0y11m6d.
- **Levels and their "rulers"** (PVR L10 #8–9, L11 #20, L27 #24, #28–29, #36): MD — the Sun (sthoola AK), stable
  matters; AD — the Moon, arudhas matter; PD — the Lagna; sookshma — the AK (sookshma AK); prana — Pranapada; deha — the
  Lagna. "We can go to six levels … only with an accurate birth time" (PVR L10 #30); sookshma = days, deha = part of a day
  (L27 #24). KOCH's vantage points for rasi dasas are parallel: MD from the Sun, AD from the Moon, PD from the Lagna
  (KOCH PDF 245–250).
- WEB p.26 lists the solved chart's periods down to the prana level (Ra–Ra–Ra–Ra–Ma 22 Apr 1969); all reproduce with
  365.25-day years (`worked-examples.md` §7).

## 4. Year length

| Option | Fits | Source |
|---|---|---|
| **365.25 days (default)** | PVR's R2 ADs (Me–Ve 1997–2000, Me–Ra Oct 2003 – May 2006, Ke–Ra 2014–2015); WEB's dates to the prana level; NADI's balances; TRIVEDI's AD tables and start dates | engine checks on PVR PDF 69–74, WEB p.26, NADI §8, TRIVEDI §9 |
| 360 days (savana) | misses by months (WEB: Rahu 1969-04-07 instead of 04-01, Jupiter 1987-01-03 instead of 04-02) | engine check |
| 365.2425 days, Sun-based | engine options; no book needs them for Vimshottari | — |

`--year-length 365.25|365.2425|360|sun`. The rasi dasas default to Sun-based years instead (`rasi-dashas.md` §6).

## 5. Seed

| Seed | When | Source |
|---|---|---|
| **Moon (Chandra Vimshottari, default)** | always for human charts; "prefer Chandra even if the Lagna is marginally stronger" | PVR L10 #42, L43 #25 (PDF 33, 108) |
| Lagna (Lagna Vimshottari) | if the Lagna is stronger, judged by **counting planets in kendras from the Moon and from the Lagna**; mundane charts: the Lagna if stronger | PVR L10 #42, L22 #9–11, L27 #12, L36 #63–64, L40 #3–4 (PDF 33, 57, 100) |
| Sun (Surya Vimshottari) | the adhana (conception) chart and spiritually advanced souls; compressed into the nine months of gestation | PVR L22 #13, L40 #7 |
| Utpanna tara (the 5th nakshatra from the Moon's) | an option | PVR L36 #63, PDF 93 |

`--seed moon|lagna|sun|utpanna`. KOCH: the Moon-based Vimshottari is best judged from the AL (KOCH PDF 161–162).

## 6. Conditional nakshatra dashas — applicability tests (PVR L19 #7, L20 #1–15, L26; PDF 48–50, 64)

| Dasha | Years | Applies when (as taught) |
|---|---|---|
| Dwisaptati-sama | 72 (8 × 9) | the 7th lord in the Lagna or the Lagna lord in the 7th (rasi chart only); ≈ 1/6 of charts; shows the pursuit of desires (not marriage — use Vimshottari for that) |
| Shashti-hayani (Shashti-sama) | 60 | the Sun in the Lagna (1/12) |
| Satabdika | 100 | the Lagna vargottama |
| Shat-trimsa-sama | 36 | day birth in the Sun's hora or night birth in the Moon's hora (D-2 of the Lagna: odd sign 0–15° Sun, 15–30° Moon; even reversed); ≈ 50 % of charts |
| Ashtottari | 108 | day birth in Krishna paksha or night birth in Shukla paksha, **and** Rahu in a kendra or trikona from the Lagna |
| Dwadashottari | 116 | the Lagna in a Venus navamsa (Ta/Li in D-9); ≈ 1/6 |
| Chaturaseeti-sama | 84 | the 10th lord in the 10th (1/12) |
| Shodashottari | not stated | the Lagna in the Moon's hora in Krishna paksha or the Sun's hora in Shukla paksha |
| Panchottari | not stated | the Lagna Cancer in both D-1 and D-12; rare; for founders of lineages / institutions (needs D-12: unsourced) |

- **Priority:** when several apply, use the one that applies to the smaller share of people / the longer dasha ("take
  longer duration dasa") (PVR L19 #7, L20 #2, #14). Applicability should hold in D-9 too ("strongly applicable") (L19 #7).
- **Replace or add?** L26 says to use a special dasha "as a complete replacement" for Vimshottari; L25 #13 and every
  worked example use both. Default: **read Vimshottari, and mention the conditional dasha that applies**.
- The planets' years in these dashas, their lord sequences and starting rules are **not in the library** (PVR's
  *Integrated Approach*; BPHS ch. 46–48). The engine prints only the applicability flags; do not invent periods.
- Examples: George W. Bush — Dwisaptati-sama applies (LL in the 7th / 7L in the Lagna) (PVR PDF 42, 54–55); M. S.
  Subbulakshmi — Dwisaptati-sama applies, death in its Ju–Mo period (PVR PDF 62–63); the Palayamkottai native (R12) —
  Shat-trimsa-sama and Dwisaptati-sama both apply (PVR PDF 49–52).

## 7. How to read a period

- **The dasa lord** gives what it rules and occupies, its yogas, its dispositor (which can modify results, PVR L40 #17),
  its argala and drishti; graha drishti and argala act during the planet's dasa (PVR L8 #1, L11 #18). An MD lord in a
  yoga with the year's hora lord peaks (PVR L21 #22).
- **The AD** brings arudhas into play (the Moon rules ADs): any planet occupying or with argala on an arudha gives its
  result in its AD (PVR L10 #9–10, #31). Read the AD lord from the MD lord (6/8/12 = struggle, 2/7 = gains with danger,
  TRIVEDI p.216–221 for the nodes).
- **The AK's dasa** brings suffering / purging, especially a malefic AK (KOCH PDF 51); "the dasa of the AK is bad
  materially" (PVR L19 #6).
- **Natural periods**: a strong natural-age ruler mitigates a bad dasa and vice versa (KOCH Table 5.3; `yogas.md` §9).
- **Rahu MDs** use arudhas even at MD level (Rahu = maya) (PVR L10 #43). Rahu and Ketu MD guidelines: `rahu-ketu.md` §6.
- **Children**: the parent's current dasa planet counted from the child's lagna shows the child's current events (PVR
  L13 #12).
- **After death**: Vimshottari can run after death (PVR L12 #49).
- **Start of a dasa** (AHMED p.253–254, a modern practitioner's custom): the first 40 days of a mahadasa are
  "foundational"; avoid big decisions in the first 21 days. Recorded, not a rule of the SJC books.
- **Confirm with transits** (WEB p.26–28; `transits.md`) and, in an annual question, with the Tithi Pravesha chart
  (`annual-and-mundane.md`). PVR's worked dates: the lady's first job in Me–Me (~1995), Me–Ve 1997–2000, Me–Ra Oct 2003 –
  May 2006 (PVR PDF 69–74); marriage of R11 in Ke–Ve; Tendulkar married in Ju–Ve (PVR PDF 44–45, 110–113).

## 8. Bhoga (PVR L23 #4, L26 #6, L27 #20–22, #32, L28 #8; PDF 58, 64, 71, 74)

Count the houses from the MD lord to the AD lord; count the same number from the AD lord → the **bhoga sign**; the results
of that house (from the Lagna) are experienced in the AD. Bhoga in the 12th = loss ("if not given up voluntarily, taken
away"); in the 10th = important career developments; in the 8th (D-10) = a big setback; bhoga on the UL = marriage
possible. Bhoga is not used for Narayana dasa (PVR L32 #20). The engine prints `bhoga <sign>` on each AD.

## 9. Exchange of results (PVR L20 #46–47, L22 #12, L24 #30, L28 #7, L40 #27, L42 #3, L45 #18; PDF 51, 57, 61, 74, 100, 104, 111)

With 3+ planets in one sign, rank them from most benefic to most malefic; the most benefic gives the most malefic's
result and vice versa, working inwards (Ve, Sa, Ju, Su → Ju↔Sa, Ve↔Su in one example; Ve, Me, Mo, Su, Sa → Ve gives Sa's,
Me gives Su's, Mo its own). Not if one planet is in its own sign (it dominates); the Sun does not exchange with Rahu/Ketu;
Jupiter and the Sun do exchange; enemies (Ra–Ju) do not; parivartana is applied first. Two planets together exchange
results "as long as they are not inimical" (L42 #3). A note for the reading, never a change of dates.

## 10. Other nakshatra dashas (named, not computed)

Tithi Ashtottari dasa (inside the Tithi Pravesha year; "very accurate") (PVR L13 #20, #25, L20 #34); Kalachakra (based
on the Moon's pada; "the most important dasa system" per BPHS 48.13 via KOCH PDF 98) and Yogini (PVR L20 #8: "specific
purposes", not discussed); AK Kendradi graha dasa (the soul's evolution, PVR L22 #8). None has rules in the library.

## 11. Engine

`astro vedic` prints the balance, the MDs and ADs (`--levels 2` default; up to 6 with `--year Y` or `--from/--to`),
`bhoga` per AD, the running periods at `--at DATE`, and the conditional dashas that apply. Options: `--seed`,
`--year-length`, `--levels`. Example: `astro vedic --date 1970-01-21 --time 22:47:54 --tz Asia/Kolkata --lat 16.533
--lon 81.733 --year 2004 --levels 3 --text`.

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| PVR | Rao, *Lessons* vol. I: L8 #1; L10 #8–43 (PDF 33); L11 #18, #20; L12 #5, #49; L13 #12, #20, #25; L19 #6–7 (48); L20 #1–15, #34, #46–47 (49–51); L21 #22; L22 #8–13 (57); L23 #4 (58); L24 #30; L25 #13; L26 (64); L27 #12–36 (71); L28 #7–8 (74); L32 #20; L36 #5–7, #63–64 (93); L40 #2–7, #17, #27 (100); L42 #3; L43 #25 (108); L45 #18; PDF 42–45, 54–55, 57–58, 62–63, 69–74, 110–113 | `.cache/text/vedic/147066945-Vedic-Astrology.txt` |
| WEB | anonymous web course: p.24–28 | `.cache/text/vedic/213761546-116416794-Vedic-Astrology.txt` |
| TRIVEDI | Trivedi, *The Rahu–Ketu Experience*: AD tables p.216, 222; guidelines p.216–227 | `.cache/text/vedic/655190687-Astrology-Vedic-Eook-Prash-Trivedi-Rahu-Ketu-Experience.ocr.txt` |
| NADI | Raghuraman, *Vedic Nadi Astrology & Career*: the stated balances p.56–83 | `.cache/text/vedic/487352180-Jyotish-1996-Vedic-Nadi-Astrology-and-Career-pdf.txt` |
| KOCH | Koch, *The Spiritual Dimensions*: PDF 51, 98, 161–162, 245–250, Table 5.3 | `.cache/text/vedic/608985638-Jyotish-the-Spiritual-Dimensions-of-Vedic-Astrology-R-Koch.txt` |
| AHMED | Ahmed, *Vedic Astrology Rituals and Remedies*: p.253–254 | `.cache/text/vedic/935086186-Jyotish-Sannu-Ahmed-Vedic-Astrology-Rituals-and-Remedies-Kindle.txt` |
| SVI | Sri Vedaang School, *Introduction and Basics*: slides 12, 18 | `.cache/text/vedic/523927146-Introduction-and-Basics-to-Vedic-Astrology.txt` |
| engine check | the balances and dates above recomputed with the skill's engine (Lahiri, 365.25-day years); not a book | `../../western-astrology/engine/` |
