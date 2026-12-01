# Rasi (sign) dasas: Narayana dasa and Drig dasa

**Use this file when** you compute or read the sign-based dasas of the Jaimini/SJC school: Narayana dasa (the "reality"
dasa, from the stronger of the Lagna and the 7th) and Drig dasa (spiritual events, from the 9th/10th/11th), their
sequence, direction, period lengths, sub-periods, the strength tests they share, the year length, compression, and how a
sign's period is judged. The nakshatra-based Vimshottari is in `vimshottari.md`.

Contents: §1 what they are · §2 Narayana: start, order, direction · §3 Narayana: periods, sub-periods, reading helpers ·
§4 stronger co-lord · §5 stronger of two signs · §6 year length and compression · §7 judging a rasi-dasa period ·
§8 Drig dasa · §9 the Kendradi family (named) · §10 engine.

Tags as in `../GUIDE.md` §12. "Odd-footed" = Ar Ta Ge Li Sc Sg; "even-footed" = Cn Le Vi Cp Aq Pi (PVR L29 #5, PDF 75 =
KOCH PDF 224). "Odd sign" = Ar Ge Le Li Sg Aq. Counting is inclusive.

## 1. What they are

- **Narayana (Padakrama) dasa**: "the most perfect dasa, gives reality"; shows the progression of Narayana / the true
  self (PVR L18 #5, L12 #5, PDF 46, 75–89). BPHS 48.155–189 and MJUS 2.3–4 via KOCH PDF 46; details deferred by both
  books to Sanjay Rath's *Narayana Dasa* (2001), not in the library.
- **Drig dasa**: BPHS 48.185–187 via KOCH; "the quintessential dasa system to indicate the periods of spiritual
  illumination": meeting the guru, initiation, sadhana, jyotisha study (KOCH PDF 14, 47, 224). PVR: spiritual progress;
  a dasa sign containing or aspected by Ketu → spiritual awakening (PVR L12 #5, L35 #32, L44 Q6).
- KOCH: rasi dasas are judged from the Lagna or its 7th, Vimshottari from the AL (PDF 161–162). For Narayana dasa use
  **only rasi drishti** (PVR L29 #3b).

## 2. Narayana dasa — start, order, direction

1. **Start sign** s0 = the stronger of the Lagna (Brahma) and the 7th (Shiva). PVR's tests in order (L29 #3): (a) more
   planets; (b) rasi aspect of Jupiter, Mercury or the sign's own lord; (c) exalted planets in it; (d) a sign whose lord
   is in a sign of different oddity wins; (e) the lord with more degrees. The engine uses the full list of §5, of which
   these are a subset.
2. **Order by the type of s0** (PVR L29 #4; KOCH PDF 46):

| s0 is | Signs in order (counted from s0) |
|---|---|
| movable | consecutive: 1, 2, 3 … 12 |
| fixed | every 6th sign: 1, 6, 11, 4, 9, 2, 7, 12, 5, 10, 3, 8 |
| dual | trines: 1, 5, 9, then 10, 2, 6, then 7, 11, 3, then 4, 8, 12 (PVR prints the third group "7, 1, 3", a slip) |

3. **Direction**: forward (zodiacal) if the **9th from s0** is odd-footed, backward if even-footed (PVR L29 #5).
4. **Exceptions**: **Saturn in s0 forces forward** ("Brahma") progression; **Ketu in s0 reverses**; if Rahu and Ketu are
   both relevant take the stronger, by default Rahu (PVR L32 #23, L36 #1–2). Saturn **and** Ketu both in s0: KOCH PDF 225
   — forward in an even sign, the default direction in an odd sign (engine default `--sa-ke sign`); KOCH PDF 253 — the one
   with more degrees (Ketu's from the end of the sign) decides (`--sa-ke degrees`).
5. Worked (PVR's own chart, PVR PDF 81–84; engine check): Lagna Vi (empty) vs 7th Pi (Sun) → Pi; dual → trine order;
   9th from Pi = Sc, odd-footed → forward: **Pi 5 (1970-04-04), Cn 5, Sc 5 (Mars the stronger co-lord, three co-tenants),
   Sg 10 (1985-04-04 → 1995), Ar 12 (1995-04-04 → 2007)**, Le 5, Vi 5, Cp 8, Ta 11, Ge 10, Li 6, Aq 9. Book: "Sg dasa April
   1985 – April 1995", "Ar present dasa", its first slot "April 1995 – April 1999", "Cn is the second dasa" ✓.

## 3. Narayana dasa — periods, sub-periods, reading helpers

- **Length of a sign's dasa** (the formula PVR lacks, given by KOCH PDF 226–227 for rasi dasas and "almost exactly the
  same as Narayana dasa", PDF 228; it reproduces PVR's dates): take the sign's lord L (Scorpio and Aquarius: the stronger
  co-lord, §4). **If L is in the sign itself → 12 years.** Otherwise count from the sign to L's sign — **forward if the
  dasa sign is odd-footed, backward if even-footed** — and subtract 1; **+1 if L is exalted, −1 if debilitated** (Rahu
  exalted Ge / debilitated Sg, Ketu exalted Sg / debilitated Ge for these phalita dasas, KOCH PDF 227); **Mercury in
  Virgo counts as own sign for the Virgo dasa (12) but as exalted (+1) when it is the lord of another dasa sign** (Gemini
  3 + 1 = 4) (KOCH PDF 226, 252–254). Range 0–12 years (Sagittarius with Jupiter in Capricorn: 2 − 1 = 1, −1 = 0, KOCH PDF
  252).
- **Second cycle**: the same order, each sign 12 − (its first-cycle years); total 144 years (KOCH PDF 228, 255; PVR L29
  #6: "maximum 144 years").
- **Antardasas**: 12 equal parts of the MD (a 12-year MD = 12 ADs of 1 year) (PVR L33 #5e). **The AD start sign and order
  are not stated for Narayana dasa** in either book; the engine provisionally uses KOCH's Drig-dasa AD rule (§8 step 3),
  labelled provisional until Rath's *Narayana Dasa* is in the library. PVR reads ADs from the **dasa-pravesha chakra**
  (the chart for the moment the MD starts) instead (L29 #7).
- **Three angles of judgement** (PVR L29 #7, L32 #15): (1) the dasa sign's house from the natal Lagna, plus its lord's
  house and the planets aspecting it; (2) the **progressed Lagna**: the dasa sign taken as lagna if the progression
  started from the Lagna, else the 7th from the dasa sign, and the natal chart read from it; (3) ADs from the dasa-pravesha
  chakra. For divisional NDs use only (1) for now (L32 #24).
- From the dasa sign as lagna: benefics in kendras/trikonas good, malefics in 3/6/11 good; Saturn in the 12th from the
  dasa sign bad (PVR L35 #17–19); Ketu in the 8th from the dasa sign → occult studies (L31 #8).
- **Three-parts rule** (PVR L33 #5, L34 #8, #12–18, L35 #1–8, L42 #9–10, L43 #1–4; PDF 81–89, 105–106): divide each MD into
  three equal slots.
  - The **sign's own result** comes in slot 1 if the dasa sign is sirshodaya (Ge Le Vi Li Sc Aq), slot 3 if prishtodaya
    (Ar Ta Cn Sg Cp), slot 2 if ubhayodaya (Pi).
  - The **lord's result** takes the first free slot if the lord sits in a sirshodaya or ubhayodaya sign, the last free
    slot if in a prishtodaya sign.
  - The remaining slot = the **associations**: planets occupying or rasi-aspecting the dasa sign, divided into equal parts
    in **decreasing order of longitude in their signs** (nodes by 30° − deg; Rahu before Ketu by tradition, or by
    strength). A planet's results peak in its part. PVR's Aries dasa: Mo, Ma, Sa, Ra, Ke, Ve, Me ✓ (engine check).
  - The lord's slot is quartered: a benefic lord → (1) the sign occupied, (2) the houses owned, (3) yogas, (4) avastha;
    a malefic lord → the reverse (avastha, yogas, houses owned, house occupied). Natural benefic/malefic only; Mercury
    by association; the Moon by paksha. MDs of about a year need no subdivision; use Tithi Pravesha.
  - The sign's slot: judge by the sign's nature, its house from the Lagna and the AL, and rasi aspects.
- **Divisional Narayana dasas** (PVR L32 #23, L34 #10–11, #21, #24, #28, L35 #33–35, #42, #52, L42 #16–19, L43 #4; PDF
  80, 85–89): **D-10** — take the D-1 10th lord (the stronger of two), see its sign in D-10, start from the stronger of
  that sign and its 7th; dasas of the D-10 lagna, 5th and 10th signs give jobs. **D-24** — the D-1 4th lord's D-24 sign
  (material learning) or the 12th lord's (spiritual). **D-12** — default seed the D-1 12th lord (relationship with
  parents); the mother's fortune from the stronger of the 4th and 10th of D-12, the father's from the stronger of the 9th
  and 3rd. **D-9** — three variants: the D-1 9th lord's D-9 sign (dharma in marriage), the 7th lord's (intelligence in
  the relationship), the D-9 7th vs lagna (the spouse). **D-3 / D-7** — a "paka ND" from the stronger of the sign of the
  sibling's/child's lord and its 7th. **D-2** — finance; "ND is the best dasha for D-2" (L42). Not computed by the
  engine (the D-1 ND only); compute by hand from the engine's varga positions.
- **Annual ND** (compressed) works better than Vimshottari in Tithi Pravesha charts (PVR L24 #17).

## 4. The stronger co-lord of Scorpio (Ma/Ke) and Aquarius (Sa/Ra) (KOCH PDF 226–227)

The first decisive test wins:
1. If one co-lord is in the sign itself, the **other** is the lord used.
2. The one conjoined with more planets.
3. The one rasi-aspected (or occupied, by implication) by more of: Jupiter, Mercury, its own dispositor (equal weight).
4. Exalted beats not; debilitated loses (Rahu Ge / Ketu Sg exaltation).
5. The one in a sign of higher natural strength: dual > fixed > movable.
6. The one giving more years to the dasa.

The same rule picks the lord for arudhas (`karakas-and-arudhas.md` §6). PVR's Scorpio dasa: Mars stronger than Ketu
(three co-tenants) (PVR PDF 81–84, engine check).

## 5. The stronger of two signs (dasa sign vs its 7th; arudha and graha-arudha lords) (KOCH PDF 227–228)

1. More planets.
2. Occupied or rasi-aspected by more of: Jupiter, Mercury, the sign's own lord.
3. For Scorpio / Aquarius consider either lord (not both).
4. Occupied by an exalted planet (beats one with a debilitated planet).
5. Natural strength: dual > fixed > movable.
6. A sign whose lord is in a sign of **different oddity** beats one whose lord is in a sign of the same oddity.
7. The sign whose lord has more degrees in its sign (Rahu/Ketu counted from the end).

## 6. Year length and compression

- **Sun-based years (default for rasi dasas, `--rasi-year-length sun`)**: a dasa boundary falls when the sidereal Sun has
  advanced (elapsed years) × 360° since its birth position. KOCH's Table 6.2 (the monk's Cancer ADs of 9 months) is
  reproduced to ±1 day **only** this way; 365.25-day years drift up to 3 days (Scorpio AD 1979-06-19 instead of 06-16)
  (KOCH PDF 255–257, engine check). PVR's ND dates are given to the month and fit either.
- **Compression for short-lived charts** (KOCH PDF 245): dasa years × (lifespan of the chart / 120); thumb rule: years ×
  lifespan / 10 = months (a 12-year Virgo dasa in a 4-year appointment = 4.8 months). A Tithi Pravesha year = 355 or 384
  days → compress to the actual lunar year. `--lifespan Y` (years, ≤ 120) compresses the rasi dasas.

## 7. Judging a rasi-dasa period (KOCH PDF 245–250; PVR)

- **Vantage points**: the dasa sign as lagna; or the MD from the Sun, the AD from the Moon, the PD from the Lagna.
- **Deha** = the dasa sign; **jiva** = as many signs from the dasa sign as it is from the Lagna; malefics afflicting the
  jiva → low spirits.
- **Paka rasi** = the sign of the dasa sign's lord (how the dasa ripens; use it if it has more planets than the dasa sign);
  **bhoga rasi** = the **arudha of the dasa sign** (the final fruit). The engine prints `paka` and `bhoga` per MD.
- More planets in the 7th from the dasa sign than in it → read the dasa from the 7th (the period's strongest desire).
- Dasas in kendra/trine to the Lagna or AL give significant results; malefics in the dasa sign or in kendra/trine to it,
  or papa-kartari on it → negative results or anxiety (for spiritual people grace through suffering).
- A planet with unobstructed argala on the MD sign often rasi-aspects the AD sign. GL's aspect or argala on the dasa sign
  → a rise in power; HL's → wealth; GL, HL and the Lagna (or their lords) all rasi-aspecting it → raja yoga in the dasa.
- Arudhas in kendra/trine to the dasa sign flourish; chara karakas aspecting it bring their people; **A5** aspecting, in
  trine or in the 7th → initiation; **A10 + GL** → career; **A6/A8** → health crises, scandal. The dasa of a sign forming
  argala to the AL → e.g. ordination; the AD of the AL itself = the event.
- **Marana karakas** counted from the dasa sign trouble their sub-periods (only in those dasas); badhaka from the dasa
  sign; pisaci badhaka (Ketu/Gulika in it) (KOCH PDF 248–249).
- **Transits**: Saturn or Rahu over the dasa/AD sign harmful, Jupiter helpful; time events by the karaka's transit over
  the AD sign.
- **Ashtakavarga** (rules not in the library): the SAV of the dasa sign > 28 → stronger, < 28 weaker; planets with 0–1
  bindus in the dasa sign in their own BAV trouble their sub-periods (KOCH PDF 249–250).
- **The AK**: the Narayana and Drig dasas of the AK's sign (or signs aspecting it) bring achievement, especially if the
  Lagna lord aspects or joins the AK (KOCH PDF 51).
- **Death** (KOCH PDF 229–232): ordinary people die in rasi dasas (esp. Shoola) of the 3rd or 8th from the AL; saints
  (samadhi) in the Drig dasa of the 3rd or 8th from the **AK**; maraka lords from the AK for unusual deaths. Shoola dasa
  itself (longevity, PVR L25 #16) is not computed.

## 8. Drig dasa (KOCH PDF 224–228, 245, 251–257)

1. **Sets.** Three sets of four signs: set 1 starts from the **9th house** and continues with the three signs that
   **rasi-aspect** it; set 2 from the **10th**; set 3 from the **11th**. **Dual-sign Lagna:** the sets start from the
   **9th, 8th and 7th** instead.
2. **Order inside a set**: forward if the starting sign is odd-footed, backward if even-footed; **Saturn in the starting
   sign → forward** regardless; **Ketu there → the normal order reversed**; both: §2 step 4 (`--sa-ke`). Saturn/Ketu
   change only the **order**, never the direction of counting for the period lengths.
3. **Periods** as §3 (12 for the lord at home, count − 1, ±1 for exaltation/debility, Mercury in Virgo); second cycle 12 −
   first.
4. **Antardasas**: each 1/12 of the MD; start from the **sign occupied by the lord of the stronger of the dasa sign and its
   7th**; forward if that lord's sign is **odd** (odd/even, not odd/even-footed), backward if even; **Saturn in the
   stronger sign → forward** regardless; **Ketu there → reverse** the normal order (e.g. lord in an even sign + Ketu →
   forward). Pratyantardasas proportionally (KOCH PDF 255).
5. Example (Libra rising, KOCH PDF 225): Ge, Vi, Sg, Pi | Cn, Ta, Aq, Sc | Le, Ar, Cp, Li. With Saturn in Cancer (the
   monk's chart, Table 6.1, PDF 255) the second set runs forward: Cn, Sc, Aq, Ta. (The numbered list on PDF 252 is an OCR
   scramble of a 3 × 4 grid.)
6. **The monk** (KOCH Tables 6.1–6.2; reproduced in full by the engine): Ge 4 (1947-09-18), Vi 12 (1951), Sg 11 (1963),
   Pi 4 (1974), Cn 9 (1978), Sc 7 (1987), Aq 7 (1994), Ta 3 (2001), Le 11 (2004), Ar 2 (2015), Cp 6 (2017), Li 10 (2023 →
   2033); every AD start and direction; the Cancer ADs to ±1 day with Sun-based years (`worked-examples.md` §1).
7. **Drig-dasa event rules** — meeting a guru, diksha, siddhis, authorship, pilgrimage, death of saints — apply to charts
   with a spiritual disposition: `spirituality.md` §5.

## 9. The Kendradi family (named only; KOCH PDF 46–47; PVR)

- **Lagna Kendradi**: from the Lagna through the kendras 1/4/7/10, then the panapharas 2/5/8/11, then the apoklimas
  3/6/9/12; times raja yogas.
- **Sudasa**: the same kendradi order from the **Sri lagna**; prosperity, blessings (PVR L12 #5). Needs the Sri lagna
  (no formula in the library).
- **AK Kendradi**: from the AK's sign; the soul's self-determination.
- **Moola dasa** (roots, past-life karma, curses; past good karma fructifies — PVR L6 #80, L17 #51, #57, L22 #5–7);
  **Shoola dasa** (longevity, PVR L25 #16); **Lagnamsaka dasa** (when D-9 abilities fructify, PVR L41 #43); Chara,
  Sthira and Niryana-shoola (KOCH PDF 45).
- Their periods are presumably those of §3 (unstated); details are deferred to PVR's *Vedic Astrology: An Integrated
  Approach* (2001) — not computed.

## 10. Engine

`astro vedic … --dasas vimshottari,narayana,drig` (all three by default) prints each MD with its years, dates, lord, paka,
bhoga and the AD signs; `--at DATE` adds the running Narayana and Drig MD/AD; `--year Y` / `--from --to` lists the
periods in a window. Options: `--rasi-year-length sun|365.25`, `--sa-ke sign|degrees`, `--lifespan Y`. The Narayana ADs
are provisional (§3).

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| KOCH | Koch, *The Spiritual Dimensions*: PDF 14, 45–47, 51, 161–162, 224–232, 245–257 (Tables 6.1–6.2), with his BPHS 48.155–189 and MJUS 2.3–4 citations | `.cache/text/vedic/608985638-Jyotish-the-Spiritual-Dimensions-of-Vedic-Astrology-R-Koch.txt` |
| PVR | Rao, *Lessons* vol. I: L6 #80; L12 #5; L17 #51, #57; L18 #5 (PDF 46); L22 #5–7; L24 #17; L25 #16; L29 #3–7 (75); L31 #8; L32 #15, #20, #23–24; L33 #5 (81); L34–L35 (82–89); L36 #1–2; L41 #43; L42 #9–19; L43 #1–4 (105–106); L44 Q6 | `.cache/text/vedic/147066945-Vedic-Astrology.txt` |
| engine check | PVR's ND dates and KOCH's Drig tables recomputed with the skill's engine; not a book | `../../western-astrology/engine/` |
