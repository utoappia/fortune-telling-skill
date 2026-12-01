# Jyotish chart conventions: sidereal zodiac, ayanamsa, node, houses, day, time, rectification

**Use this file when** you set up or check a Vedic chart: which zodiac and ayanamsa, mean or true node, whole-sign houses
or bhava, the day and sunrise used for the panchanga, time zones and local mean time, chart styles, and how sensitive
each varga is to the birth time. The signs and grahas themselves are in `grahas-and-signs.md`; the divisional charts in
`vargas.md`; every disagreement with its default in `disagreements.md`.

Contents: §1 sidereal zodiac · §2 ayanamsa · §3 the nine grahas and the node · §4 houses · §5 day, sunrise, hora · §6 time
zone and LMT · §7 birth-time sensitivity and rectification · §8 chart styles · §9 what the engine does with all this.

Tags: PVR = Rao, *Lessons* vol. I (PDF page, lesson #point); KOCH = Koch, *Spiritual Dimensions* (PDF page); WEB = the
anonymous web course; TRIVEDI, NADI (Raghuraman), SUTTON as in `../GUIDE.md` §12. "engine check" = computed with the
skill's engine against the books' printed positions (not a book).

## 1. Sidereal zodiac

- Jyotish uses the **sidereal (nirayana)** zodiac: 12 signs of 30° counted from Mesha (Aries), "based on real stars"
  (PVR L1 #7, PDF 9). Koch: Dhruva "establishes the fixity of the sidereal zodiac … the relevance of the ayanamsa"
  (KOCH PDF 34). The Western engine's default is the tropical (sayana) zodiac; the two differ by the **ayanamsa**,
  about 24° today, so most people's Vedic Sun sign is the Western sign before it: "the Sun enters Aries on 14 April, not
  21 March" (WEB p.8–9).
- The physical explanation WEB gives for precession (axial tilt "tilting east", a spinning tennis ball, p.9) is wrong;
  do not repeat it. Parama Karuna Devi calls Makara sankranti the winter solstice and Mesha sankranti the spring
  equinox; both are sidereal ingresses about 24° after the tropical points (PKD pp.24–25, an error).
- Geocentric positions are recommended; topocentric ones differ by "a minute or two" (PVR L5 #45–49, PDF 18).

## 2. Ayanamsa

| Point | What the books say | Where |
|---|---|---|
| Choice | **Chitrapaksha = Lahiri**: "very popular", "90 % of astrologers use [it] … recommended" | PVR L5 #55–58, PDF 18–19; WEB p.9 |
| Raman | "1.5 degrees difference from Lahiri" | PVR L5 #56, PDF 19 |
| Why it matters | "Varga chakras are severely afflicted if the right ayanamsa is not used"; a planet near a nakshatra border can change rasi/nakshatra with the ayanamsa | PVR L5 #57–58, PDF 19 |
| A value | Lahiri "23:58:43 on 23 June 2008"; "the present shift started in 285 AD"; Varahamihira's precession "50.32″" | WEB p.9 |
| Koch | names none; his printed charts match Lahiri (+ mean node) to 1′ on four charts | engine check (KOCH PDF 191, 201, 250) |
| Others' data | Raghuraman's 17 Vimshottari balances fit Lahiri and fit worse under Raman (all shift 1–2 years); Trivedi: "All charts are constructed using Lahiri Ayanamsa" (p.8); Sutton's Sun-nakshatra ingress tables are Lahiri, UT, ±1 min | NADI §8 check; TRIVEDI p.8; SUTTON p.139–145 check |

**Default: Lahiri (Chitrapaksha, mean).** No book in the library prints the Lahiri *formula*. The engine's constant
(23.8570923° at J2000 plus IAU 2006 general precession) and the other modes (Raman 22.410791°, KP 23.760240°,
Fagan–Bradley 24.740300° at J2000; `true-chitra` = Spica at 180°) are **engine conventions taken from Swiss Ephemeris,
book pending** (the 1955 Calendar Reform Committee report / *Indian Astronomical Ephemeris*, `../../book-notes/MISSING-BOOKS.md`).
WEB's 2008 value is 11″ from Swiss Ephemeris Lahiri (engine check).

- The engine removes nutation before subtracting the ayanamsa (the Swiss Ephemeris sidereal convention); without that
  step positions move by up to 15″. The books print truncated arc-minutes; all residuals fall inside the truncation
  window (engine check on PVR and KOCH charts).
- A KP (Krishnamurti) chart is not only a different ayanamsa: KP uses Placidus cusps and sub-lords, which the library
  does not cover (§4).

## 3. The nine grahas; the node

- Seven bodies (Sun–Saturn) and the two nodes Rahu (north) and Ketu (south, always opposite). Uranus, Neptune and Pluto
  are **not grahas** in PVR or KOCH; Trivedi uses them alongside the nodes "throughout" (TRIVEDI ch.0, ch.7), which is
  his modern addition — not used here.
- **Mean or true node: no book states which it uses.** The printed numbers decide:

| Source | Fits | Evidence |
|---|---|---|
| KOCH charts | **mean** node | monk: Rahu 3 Ta 15 printed, mean 3 Ta 13 (engine check, KOCH PDF 250) |
| TRIVEDI natal tables | **mean** node | Rahu within 0–2′ of the mean node in the good charts, 50–150′ from the true (TRIVEDI §9 check) |
| TRIVEDI ingress table 2000–2020 | **true** node | every month matches the true node; the mean node is off by up to ~6 weeks (TRIVEDI p.414 check) |
| WEB example chart | **true** node | Rahu 14°01′22″ Aq = true node to the second; mean 14°04′50″ (WEB p.11 check) |

**Default: mean node** (both SJC books' charts); `--node true` for the true node. Always say which was used. Ketu =
Rahu + 180° in the rasi chart (PVR L7 #8, PDF 25). The nodes are always retrograde (TRIVEDI p.79, "permanent
retrogression"); Trivedi's "one round in around 18 months" (p.79, 122, 227) is an error for ~18.6 years, as his own
ingress table shows (~18 months per sign).

## 4. Houses

- **Whole-sign houses**: "as per Parasara, whole rasi becomes the house" (PVR L4 #10, PDF 15); KOCH uses signs = houses
  throughout. The Lagna's sign is the 1st house, the next sign the 2nd, and so on. Sripati paddhati is named as an
  alternative and not taught (PVR PDF 15).
- **Bhava (for sandhi only)**: a bhava is the 15° on either side of the ascendant degree (and the same from each
  later 30°), used to say a planet sits at a house junction (sandhi) (KOCH PDF 55 fn. 6). `--houses bhava` adds this; it
  does not replace the whole-sign houses for lordship and counting. AK in rasi- or bhava-sandhi: physically weak but
  not spiritually (KOCH PDF 55).
- Any reference point gives a chart: Chandra lagna (Moon's sign), Surya lagna (Sun's sign), AL, a planet taken as
  lagna (PVR L3, PDF 13–14; WEB p.16–17). "Bhavat bhavam": the house of a relative's matter is counted from that
  relative's house — the wife's younger sister = 3rd from the 7th = 9th; a child's spouse = 7th from the 5th (WEB p.17).
- Placidus, KP sub-lords, Sripati and equal-house cusps are not covered (no source; `../GUIDE.md` §10).

## 5. Day, sunrise, hora

| Item | Rule | Where |
|---|---|---|
| Day | sunrise to sunrise; the weekday (vara) is that of the last sunrise | PVR L5 #1–6, PDF 16 |
| Horas | 24 horas from sunrise in the order Sa, Ju, Ma, Su, Ve, Me, Mo; the 25th hora (next sunrise) gives the next weekday. Equal or unequal hora length **not stated** | PVR L5 #1–7, PDF 16 |
| Sunrise definition | JHora offers (1) the Sun's upper edge on the horizon, (2) the Sun's **centre** (PVR's choice), (3) first rays (Sanjay Rath's choice; weather-dependent) | PVR L15 #17, L26, PDF 41, 69 |
| Tithi at sunrise | a festival falls on the civil day at whose **sunrise** the tithi is running; the tithi itself starts at the same instant everywhere (geocentric) | PVR L5 #42–50, PDF 18–19 |
| Abhijit muhurta | local noon (Sun in the 10th); universally good, but not when the Sun is the 8th lord | PVR L1 #16, L36 #9 |

**Engine default**: sunrise = the Sun's centre on the horizon, no refraction (PVR's JHora choice); `--sunrise-def limb`
(upper limb + refraction) or `refraction` (centre + refraction). Horas are equal 1-hour horas from sunrise (unsourced;
flagged). The sunrise matters for the hora (Tithi Pravesha year lord), vara, Hora and Ghati lagna and the conditional
dasha tests (`vimshottari.md` §6, `karakas-and-arudhas.md` §7).

## 6. Time zone and local mean time

- **LMT = zone time + 4 minutes per degree of longitude difference**; enter whichever time the clock actually showed
  (PVR L45 #2–8, PDF 110–111). Check the software's default zone: Gary, Indiana in 1958 was 5 h west, not 6 (PVR PDF 78).
- PVR's Aurobindo chart prints "(5:53:23 LMT)": that is the **zone offset** (+5:53:23), not a clock time; with +5:30
  the D-24 Lagna comes out wrong (Ta instead of Cp) (engine check, PVR PDF 24–25).
- Trivedi's charts are all in LMT (TRIVEDI §9); several headers are misprinted (`worked-examples.md` §8).
- Raghuraman's charts give a date only; times can be recovered from the stated Vimshottari balance and lagna sign
  (NADI §8 check; `worked-examples.md` §9).

## 7. Birth-time sensitivity and rectification

| Varga | The lagna changes about every | Where |
|---|---|---|
| D-1 | ~2 hours (30°) | — |
| D-3 | 10° of the ascendant | PVR L18 #1–2, PDF 46 |
| D-9 | 3°20′ of the ascendant | PVR L18 #1, PDF 46 |
| D-20 | ~6 minutes | PVR L44 Q1, PDF 108 |
| D-24 | ~4 minutes | PVR L44 Q1, PDF 108 |
| D-60 | ~2 minutes; Parashara's finest distinction between two births = 48 seconds | PVR PDF 108; KOCH PDF 236 |

- **Rectification** (PVR L16–L18, L26, L27, L44, L45; PDF 43–48, 64–66, 71–72, 108, 110–111): see how far the time is
  from a sign change in D-1, D-9, D-3, D-10, D-24 and choose by events — marriage via D-9 and Tithi Pravesha, jobs via
  D-10, siblings via D-3, children via D-7. Appearance can decide the Lagna (Aries: round face; big eyes = Venus).
  Omens during the consultation (nimitta) as confirmation (PVR L34 #19, L45).
- Pranapada changes in seconds; use it only with a very accurate time (PVR L27 #33).
- The engine prints, for every varga, how long the lagna has been in its sign and when it changes (`lagna for … min,
  changes in … min`); use those margins before reading a fine varga. With an unknown birth time, read only the D-1
  planets by sign, the Moon's nakshatra if it does not change that day, and transits; skip Lagna, houses, arudhas,
  fine vargas and the rasi dasas (`../GUIDE.md` §3).

## 8. Chart styles

South Indian (fixed signs, clockwise; Pisces top-left), North Indian (fixed houses, Lagna top centre, signs numbered,
anticlockwise), East Indian (fixed signs, anticlockwise) and circular (WEB p.10–13). Raghuraman's 58 charts are South
Indian boxes (NADI §0); Trivedi's are North Indian (TRIVEDI §9). The engine's text output lists houses as a table, which
avoids the layout question.

## 9. What the engine does

`astro vedic` takes the tropical apparent positions of the Western engine, removes nutation, subtracts the chosen ayanamsa,
and builds whole-sign houses from the sidereal ascendant. Defaults: `--ayanamsa lahiri --node mean --houses whole
--sunrise-def centre`. The header line prints the ayanamsa value used, the node and the house system; echo them to the
user when a variant would change a sign, a nakshatra or a varga lagna.

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| PVR | P. V. R. Narasimha Rao, *Lessons on Vedic Astrology* vol. I (SJC-Boston 2005): L1 #7, #16 (PDF 9); L4 #10 (15); L5 #1–7, #42–58 (16–19); L7 #8 (25); L15 #17 (41); L16–L18 (43–48); L26 (64–69); L27 #33; L34 #19; L44 Q1 (108); L45 #2–8 (110–111); PDF 24–25, 78 | `.cache/text/vedic/147066945-Vedic-Astrology.txt` |
| KOCH | R. Koch, *The Spiritual Dimensions of Vedic Astrology*: PDF 34, 55 (fn. 6), 191, 201, 236, 250 | `.cache/text/vedic/608985638-Jyotish-the-Spiritual-Dimensions-of-Vedic-Astrology-R-Koch.txt` |
| WEB | anonymous web course "Introduction to Indian Vedic astrology": p.8–13, 16–17 | `.cache/text/vedic/213761546-116416794-Vedic-Astrology.txt` |
| TRIVEDI | P. Trivedi, *The Rahu–Ketu Experience* (2002): p.8, 79, 122, 227, 414; the natal tables (§9 of its extraction) | `.cache/text/vedic/655190687-Astrology-Vedic-Eook-Prash-Trivedi-Rahu-Ketu-Experience.ocr.txt` |
| NADI | V. Raghuraman, *Vedic Nadi Astrology & Career* (1996): the chart conventions and dated examples | `.cache/text/vedic/487352180-Jyotish-1996-Vedic-Nadi-Astrology-and-Career-pdf.txt` |
| SUTTON | K. Sutton, *Vedic Astrology: … Indian star sign*: cusp tables p.139–145 | `.cache/text/vedic/753994265-Jyotish-2000-Vedic-astrology.txt` |
| PKD | Parama Karuna Devi, *Introduction to Vedic Knowledge* vol. 4: pp.24–25 (an error noted) | `.cache/text/vedic/413453240-Introduction-to-Vedic-Knowledge.txt` |
| engine check | the skill's engine against the books' printed positions (Lahiri, mean/true node); not a book | `../../western-astrology/engine/` |
