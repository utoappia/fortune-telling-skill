# Panchanga, annual charts (Tithi Pravesha) and mundane charts

**Use this file when** you need the five limbs of the panchanga (tithi, vara, nakshatra, yoga, karana), the lunar month
and adhika masa, the Tithi Pravesha annual chart and its year lord, the new-year charts of mundane jyotish, nomination /
oath charts, a country's houses, or the few muhurta notes the library has. It is thin: muhurta and prashna are not
covered (`../GUIDE.md` §10).

Contents: §1 panchanga · §2 months and the year · §3 Tithi Pravesha · §4 mundane charts · §5 muhurta notes (named only) ·
§6 engine.

Tags as in `../GUIDE.md` §12.

## 1. Panchanga

| Limb | Rule in the library | Element (PVR L22 #17–18; L13 #29) | Source |
|---|---|---|---|
| Tithi (lunar day) | Moon − Sun in 30 parts of 12°; the 1st when the Moon is 12° ahead … the 30th at 348°; shukla (waxing) and krishna (waning) paksha; Amavasya (conjunction), Purnima | water | PVR L5 #32 (PDF 17); KOCH PDF 99; WEB p.5; RS |
| Vara (weekday) | the weekday of the last sunrise; the day is sunrise to sunrise; weekday lords Sun … Saturn (Ravi-, Soma-, Mangala-, Budha-, Guru-, Sukra-, Sani-vara) | fire | PVR L5 #1–7 (PDF 16); PKD p.24; WEB p.7 |
| Nakshatra | the Moon's nakshatra (`nakshatras.md`) | air | PVR |
| Yoga (luni-solar) | **formula not in the library**; RS names only the inauspicious Ganda, Vyatipata, Atiganda, Shoola | ether | PVR L5; RS |
| Karana (half a tithi) | 6°; 11 karanas (4 fixed, 7 movable × 8); Vishti worst — no table | earth | PVR L5; RS |

- **Tithi lords** (KOCH PDF 99–100): 1/9 Sun, 2/10 Moon, 3/11 Mars, 4/12 Mercury, 5/13 Jupiter, 6/14 Venus, 7/15 (Purnima)
  Saturn, 8/30 (Amavasya) Rahu. BTS: `spirituality.md` §6.
- **Tithi classes** (RS): nanda, bhadra, jaya, rikta, poorna (plus "dagdha, visha, hutashan" inauspicious) — no table of
  which tithi is which.
- **Festival day**: the civil day at whose sunrise the tithi is running; the tithi itself starts at the same instant
  everywhere (geocentric) (PVR L5 #42–50, PDF 18–19).
- **Horas**: 24 from sunrise in the order Sa, Ju, Ma, Su, Ve, Me, Mo; the 25th (next sunrise) gives the next weekday
  (PVR L5 #1–7); equal 1-hour horas are an engine convention (`chart-conventions.md` §5).
- PKD p.25: the tithi names pratipat … chaturdasi + purnima/amavasya; its "16 lunar days correspond to 14 solar days" and
  "the lunar day is 4 hours shorter" are wrong (a tithi averages ~0.98 day and varies ~19–26 hours).
- RS (muhurta notes): gentle days Mon, Wed, Thu, Fri; cruel Tue, Sun, Sat; Saturday good for operations, Thursday for
  starting education, Wednesday for business.

## 2. Months and the year

- **Amanta** (a new month after the new moon; Karnataka/Andhra; mundane) vs **suklanta / purnimanta** (after the full moon;
  Varahamihira and Jaimini; spiritual) (PVR L5 #36, L36 #12–21). Names Chaitra … Phalguna from the nakshatra the full Moon
  is likely to occupy; Chaitra when Sun and Moon conjoin in Pisces (PVR L5 #37–38, L36 #12).
- **Adhika masa**: two new moons with the Sun in the same sign. PVR L5 #39–40 calls the first "Nija" and the second
  "Adhika" ("Nija Jyestha followed by Adhika Jyestha"); classical usage puts the intercalary month **before** the nija
  month (a calendar source is needed; PKD p.25 names it "Purushottama adhika masa", favourable to spiritual life). Use
  the 擇日 / calendar engine only for Chinese months; there is no Hindu-calendar engine.
- **Solar calendar**: a solar day = 1° of the Sun; Mesha masa = the Sun in sidereal Aries; "the 4th day of Mesha masa =
  the Sun in the 4th degree" (PVR L5 #12–18). Six ritus: vasanta, grishma, varsha, sarad, hemanta, sisira (PKD p.25).
- **Abhijit muhurta** = local noon (the Sun in the 10th) (PVR L1 #16, L36 #9); RS's Abhijit nakshatra-portion:
  `nakshatras.md` §8.

## 3. Tithi Pravesha (TP) — the annual chart (PVR L13 #20–28, L14, L17, L24 #14–17, L26 #7, L31 #1, L39 #84, L40 #36, L42, L45; PDF 39–40, 44–45, 64, 76, 98, 101, 105, 110–113)

- **The chart** for the moment, in the birth's solar month, when the Sun–Moon angle equals the natal value (the same
  tithi with the same fraction left). Example as printed: born on Vaisakha amavasya with 46.47 % left → "TP 2000: 12 Jan
  2000, 8:12:40 AM" (L39 #84; the date as printed). The TP nakshatra need not be the birth star (L31 #1). A TP year is 355
  or 384 days (KOCH PDF 245).
- **The lord of the year = the hora lord at the TP moment** (hora counted from sunrise; the sunrise definition matters,
  L26 #7). A "Mahakala hora lord" uses fixed time (L13 #27). The hora lord's placement, yogas and lordships set the year:
  if it is the Lagna lord or a yogakaraka, a good year; the 8th/12th lord, problems (L24 #14). For finance: the hora lord
  in the TP D-2 (PVR L43 #20–22).
- **The TP lagna from the natal lagna** shows the karmic area triggered (the 8th = pains from sins, the 9th = good karma)
  (L40 #36, L45 #15).
- Inside the TP year use the **Tithi Ashtottari** dasa (compressed to the year; not in the library) and an **annual
  Narayana dasa** (compressed; "works better than Vimshottari" in TP charts, L24 #17; `rasi-dashas.md` §6).
- Rectification by TP (L13 #25, L16 #13, L17 #10–13); marriage timing by TP (Tendulkar 1995, PDF 110–113).
- Guru-chandala (Jupiter + Rahu) in a TP chart = danger to the person of that house, worst in TP charts (PVR L24 #20–21,
  L39 #79); the 9th lord eclipsed by the nodes in a TP D-6 → avoid surgery (`topics.md` §6).
- **Engine**: the TP moment and its hora lord are **not computed** by `astro vedic` (needs the Moon–Sun angle search and
  sunrise at the place of residence). Find it with the Western engine's Sun and Moon positions (the moment the sidereal
  elongation equals the natal one, in the natal solar month) and compute the hora from sunrise; say it was hand-found.

## 4. Mundane charts (PVR L5 #19–22, L21, L36, L40; PDF 17, 53–56, 90–93, 100–101)

- **New-year charts**: the Sun's entry into sidereal Aries (high-level politics), into Capricorn (the masses; Kali yuga),
  into Ardra (rain); Chaitra sukla pratipada (general); Kartika sukla pratipada (finance, Diwali); the annual full moon
  (Vaisakha purnima; dharma) (PVR L5 #19–22, L36 #11–21, #47–56). PVR's US lunar new year 2004 (Chaitra sukla pratipada,
  20 Mar 2004, Washington DC): Su–Mo conjunction in Pi; the Lagna lord Su in the 8th, the 8th lord Ju in the Lagna (PDF
  91–92).
- **Finding the moments**: `astro vedic-newyear --year Y [--ayanamsa lahiri]` lists the year's Makara and Mesha
  sankranti, the Sun's entry into Ardra, Chaitra and Kartika sukla pratipada (the new moon that starts each month; two in
  one sign = an adhika month, flagged, §2) and the Vaisakha purnima, in UTC. Cast each with `astro vedic --utc <utc>
  --lat --lon` for the capital (or the user's place). It reproduces PVR's 2004 chart moment (the new moon of 20 March
  2004, 17:41 in Washington) and the 2010 adhika Vaisakha.
- **Nomination / oath / filing charts** as the "birth" of a candidacy; only 6–7 vargas; houses re-read (the 5th =
  popularity, the 6th = obstacles); for a country the 3rd = climate / bravery, the 6th = war, the 7th = foreign policy, the
  9th = judiciary / religion, the 10th = the executive (PVR L21 #1–3, L36 #27). Kerry 29 Jan 2004 and Bush 2 Sep 2004
  nomination charts (PDF 53–54); India 15 Aug 1947 00:00 Delhi, Pakistan 14 Aug 1947 00:00:01 Karachi (PDF 33–34, 100);
  the D-9 shows a country's foreign policy (`vargas.md` §5).
- **Orb rule for mundane raja yogas**: within 6° strong, up to 10° acceptable, beyond 10° ineffective; applying works,
  separating does not; not for natal charts (PVR L21 #9–11, #22).
- **Lagna Vimshottari** for mundane charts if the Lagna is stronger (PVR L43 #25).
- Party karakas (US): Democrats Saturn (blue, donkey), Republicans Jupiter/Mars (elephant, red) (PVR L21 #34).
- TRIVEDI's mundane rules (Ketu with Mars, Saturn and Pluto; WW1, WW2, Hiroshima, the USA): `rahu-ketu.md` §9.
- For a year's world forecast the skill also has Western mundane astrology and 五運六氣 (`../../SKILL.md`); this file adds
  only the sidereal charts above.

## 5. Muhurta notes (named only)

The Moon is never to be in the 8th in a muhurta (PVR L21 #5). The nakshatra lists (panchaka, adhomukha, dagdha pairs,
Guru-Pushya) are in `nakshatras.md` §8; the weekday notes in §1. There are no muhurta rules beyond these (*Muhurta
Chintamani*, Raman's *Muhurtha* are missing). For choosing a date use `../../shared/zeri.md`, `best-time`, or Western
electional astrology, and say the Vedic muhurta rules are not in the library.

## 6. Engine

`astro vedic` prints the birth panchanga: tithi (number, paksha, name, fraction elapsed, lord), BTS, vara, the hora number
and lord, day or night birth. Panchanga yoga and karana are not printed (no source). Mundane and annual charts are run as
ordinary charts for their moment and place (`astro vedic --date … --time … --tz … --lat … --lon …`).

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| PVR | Rao, *Lessons* vol. I: L1 #16; L5 #1–50 (PDF 16–19); L13 #20–29 (39–40); L14; L16 #13; L17 #10–13 (44–45); L21 #1–34 (53–56); L22 #17–18; L24 #14–21; L26 #7 (64); L31 #1 (76); L36 #9–56 (90–93); L39 #79, #84 (98); L40 #36 (101); L42; L43 #20–25; L45 #15 (110–113); PDF 33–34, 91–92, 100 | `.cache/text/vedic/147066945-Vedic-Astrology.txt` |
| KOCH | Koch, *The Spiritual Dimensions*: PDF 99–100, 245 | `.cache/text/vedic/608985638-Jyotish-the-Spiritual-Dimensions-of-Vedic-Astrology-R-Koch.txt` |
| WEB | anonymous web course: p.5, 7 | `.cache/text/vedic/213761546-116416794-Vedic-Astrology.txt` |
| PKD | Parama Karuna Devi, *Introduction to Vedic Knowledge* vol. 4: pp.23–25 (names of rasis, varas, tithis, ritus; two errors noted) | `.cache/text/vedic/413453240-Introduction-to-Vedic-Knowledge.txt` |
| RS | *Unique Meanings of the Rising Signs* (.docx): "Tithi, yoga, karana, nakshatra"; "Vaar" | `.cache/text/vedic/464492961-Unique-Meanings-of-the-Rising-Signs-in-Vedic-Astrology.txt` |
