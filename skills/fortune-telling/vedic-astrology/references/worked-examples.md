# Worked examples: the books' charts, what they state, and what reproduces

**Use this file when** you want to see a rule applied to a real chart from the books, check the engine against printed
values, or find a regression set. Each case gives the birth data as printed, the values the book states, and whether the
skill's engine (Lahiri, mean node unless stated, 365.25-day Vimshottari years, Sun-based rasi-dasa years) reproduces
them ("engine check" — computed, not a book). Book misprints are named.

Contents: §1 Koch's Vaisnava monk (Drig dasa) · §2 PVR's own chart (Narayana dasa, D-10) · §3 PVR's lady (Vimshottari) ·
§4 Sanjay Rath (D-24, HL/GL, Sarada) · §5 Clinton and Reagan (raja-yoga timing) · §6 Aurobindo and Aishwarya Rai
(vargas) · §7 the web course's solved chart (true node, five dasa levels, ashtakavarga) · §8 Trivedi's 31 charts ·
§9 Raghuraman's dated charts · §10 Sutton's Sun-nakshatra ingresses · §11 other charts with data.

Commands use `astro vedic` (Western engine `astro vedic`); `--lat` north positive, `--lon` east positive.

## 1. Koch's Vaisnava monk (KOCH charts 2.1, 4.4, 5.2, 6.1; PDF 75, 133–134, 170, 250–262)

`astro vedic --date 1947-09-18 --time 08:23:43 --tz -08:00 --lat 37.767 --lon -122.417 --text`

| Body | Book (PDF 250, read from the page) | Engine | Karaka (book = engine) |
|---|---|---|---|
| Asc | 1 Li 28 | 1 Li 28 | — |
| Su | 1 Vi 47 | 1 Vi 47 | GK |
| Mo | 21 Li 17 | 21 Li 17 | MK |
| Ma | 29 Ge 32 | 29 Ge 31 | AK |
| Me | 17 Vi 59 | 17 Vi 58 | PiK |
| Ju | 0 Sc 15 | 0 Sc 16 | DK |
| Ve | 5 Vi 52 | 5 Vi 51 | PK |
| Sa | 24 Cn 43 | 24 Cn 42 | BK |
| Ra (mean) | 3 Ta 15 | 3 Ta 13 | AmK (30 − 3.2) |
| Ke | 3 Sc 15 | 3 Sc 13 | — |

- **D-9** ✓ all ten: Asc Li; Mo Ar; Ma, Me Ge (Ma vargottama; **Karakamsa Ge**); Ve, Sa Aq; Ju, Ke Cn; Su, Ra Cp. The 12th
  from KL (Ta) is empty → **Ista-devata Venus** (its lord).
- **D-20** ✓ all ten: Asc Ar; Mo Ge; Me Cn; Sa Le; Su Vi; Ve Sc; Ju Sg; Ra, Ke Aq; Ma Pi.
- **AL = Le** (lord Ve in Vi, the 12th from Li → the 12th from Vi); **A5 = Sg** (Aquarius's stronger lord Saturn in Cn) ✓.
- **Drig dasa** (Table 6.1) ✓: Ge 4 (1947-09-18), Vi 12 (1951-09-18), Sg 11 (1963-09-18), Pi 4 (1974-09-18), Cn 9
  (1978-09-18), Sc 7 (1987-09-18), Aq 7 (1994-09-18), Ta 3 (2001-09-18), Le 11 (2004-09-18), Ar 2 (2015-09-18), Cp 6
  (2017-09-18), Li 10 (2023-09-18 → 2033-09-18). The second set runs Cn, Sc, Aq, Ta forward because Saturn is in Cancer.
  AD starts ✓: Ge/Vi/Sg/Pi from Vi backward; Cn from Li forward (Saturn); Sc from Ge backward; Aq from Cn backward; Ta from
  Ge backward; Le from Cn backward; Ar from Vi backward; Cp from Li forward; Li from Vi backward.
- **Cancer ADs** (Table 6.2, 9 months each) with Sun-based years: Li 1978-09-18, Sc 1979-06-17 (book 06-16), Sg
  1980-03-15, Cp 1980-12-17 (book 12-16), Aq 1981-09-18, Pi 1982-06-16, Ar 1983-03-16, Ta 1983-12-17, Ge 1984-09-18 (book
  09-17), Cn 1985-06-16, Le 1986-03-16, Vi 1986-12-17 → 1987-09-18 — ±1 day; with 365.25-day years the boundaries drift
  up to 3 days (Sc 1979-06-19).
- **Events** (Table 6.3) fall in: 1970-01-10 Sg/Pi (met his guru); 1970-06-16 Sg/Aq; 1971-03-12 Sg/Cp; 1975-03-20 Pi/Le;
  1975-05-20 Pi/Cn; 1981-04-05 Cn/Cp; 1987-10-01 Sc/Ge (began jyotish); 1989-05-29 Sc/Ar; 1994-02-15 Sc/Cn; 1999-06-13
  Aq/Sc; Sep 2000 Aq/Vi; 2002-10-13 Ta/Aq (`spirituality.md` §5).
- **HL / GL**: book HL 16 Sc 23, GL 5 Pi 55; the plain rule gives HL 14 Sc 43 (no refraction) / 16 Sc 16 (centre +
  refraction), GL 4 Pi 17 / 8 Pi 10 — a known gap (`karakas-and-arudhas.md` §9).
- Yogas KOCH reads: Tapasvi in D-9; partial Parivraja (celibacy for a time, PDF 258); the Ketu-argala anomaly (Jupiter
  with Ketu counted in reverse, PDF 261; `drishti-and-argala.md` §6).

## 2. P. V. R. Narasimha Rao (PVR L9, L33; "Example chart 1/2"; PDF 29–33, 71, 81–84)

`astro vedic --date 1970-04-04 --time 17:47:13 --tz Asia/Kolkata --lat 16.167 --lon 81.133 --text` (Machilipatnam)

| Body | Engine (sidereal) | Book |
|---|---|---|
| Asc | 14 Vi 09 | Vi |
| Su | 20 Pi 52 | Pi (7th, badhaka) |
| Mo | 28 Aq 33 | Aq (6th) with Ra; **AK** |
| Ma | 26 Ar 40 | Ar (8th; own, MT) |
| Me | 3 Ar 07 | Ar (LL, 10L) |
| Ju | 9 Li 46 R | Li (2nd), retrograde, inimical sign |
| Ve | 7 Ar 54 | Ar (2L, 9L) |
| Sa | 15 Ar 06 | Ar (debilitated; 5L, 6th co-lord) |
| Ra / Ke | 16 Aq 54 / 16 Le 54 | Aq (6th) / Le (12th) |

- **Karakas** ✓: AK Mo, AmK Ma, BK Su, MK Sa, PiK Ra (30 − 16.9 = 13.1), PK Ju, GK Ve, DK Me; "no karaka replacement".
- **Narayana dasa** ✓ (`rasi-dashas.md` §2): Pi (it has the Sun; Vi is empty) → dual, trine order, forward: Pi 5, Cn 5,
  Sc 5, **Sg 10 (Apr 1985 – Apr 1995)**, **Ar 12 (from Apr 1995)**; three-parts association order in Aries: Mo, Ma, Sa,
  Ra, Ke, Ve, Me ✓. "Cn is the 2nd ND" ✓.
- **D-10** ✓: Lagna Vi; Me Ta; Ve Ge (Me–Ve parivartana); Ju, Ke Cp; Ma Sg. Book: the 10L Me in Ta, the 9L Ve in Ge, the
  AL of D-10 in Cp with Ju and Ke (Lagna lord Me in Ta, the 9th from Vi → the 9th from Ta = Cp), a second AL in Sg with
  Ma, A10 in Ar.
- D-1 AL = Sc (Me in Ar, the 8th from Vi → the 8th from Ar) (engine). PVR also reads Bhaskara and Kalanidhi yogas and Mars
  in the Nrityalipsa avastha.

## 3. PVR's lesson-27 lady (PVR R2, PDF 69–74)

`astro vedic --date 1970-01-21 --time 22:47:54 --tz Asia/Kolkata --lat 16.533 --lon 81.733 --dasas vimshottari --text`
(Palakollu; 22:50 rectified to 22:47:54)

- Sidereal: Asc 18 Vi 00; Su 7 Cp 50; **Mo 28 Ge 58 (Punarvasu 3, Jupiter)**; Ma 4 Pi 13; Me 21 Sg 03; Ju 11 Li 14; Ve
  7 Cp 05; Sa 8 Ar 55; Ra 20 Aq 45.
- **Vimshottari** (365.25-day years) ✓: Jupiter balance 5.24 y; Ju MD to 1975-04-18; Sa to 1994-04-17; **Me MD
  1994-04-17 → 2011-04-18**; Me–Me to 1996-09-13 (book: first job 1995 ✓); **Me–Ve 1997-09-10 → 2000-07-11** (book
  1997–2000 ✓); **Me–Ra 2003-10-14 → 2006-05-03** (book "Oct 2003 – May 2006" ✓); Me–Ju → 2008-08-07/08 (book "… – Aug
  2008" ✓; its start "2005 May" is a typo); **Ke–Ra 2014-03-18 → 2015-04-05** (book "2014–2015" ✓). The book's "Me dasa
  (1996–2011)" is a typo for 1994–2011.
- The D-10 lagna was rectified from Sc to Li; married 7 Mar 1993; D-9 lagna Ta/Ge (PVR).

## 4. Sanjay Rath (KOCH chart 5.5, PDF 191; PVR L7, PDF 24–25)

`astro vedic --date 1963-08-07 --time 21:15:40 --tz Asia/Kolkata --lat 21.45 --lon 83.967 --text` (KOCH prints 21:15:00)

- Sidereal (engine) vs KOCH: Asc 14 Pi 05 (14 Pi 05); Su 21 Cn 04 (21 Cn 05, BK); Mo 19 Aq 59 (19 Aq 59, MK); Ma 13 Vi 40
  (13 Vi 41, PK); Me 13 Le 22 (13 Le 23, GK); Ju 26 Pi 08 (26 Pi 08, AmK); Ve 14 Cn 55 (14 Cn 56, PiK); Sa 26 Cp 50 R
  (26 Cp 50, **AK**); Ra 25 Ge 45 (25 Ge 46, DK).
- **D-24** (21:15:40) ✓: Lagna Ge with Me and Ve; Ma Ta; Sa, Ra, Ke Ar; Ju Pi; Mo and **Su** Sc (PVR's list prints "Sa" for
  the Sun — a student's slip).
- **HL / GL**: book 12 Sc 05 / 28 Li 32; plain rule 11 Sc 29 / 28 Li 03 (no refraction) — within 1°.
- **Sarada yoga** ✓: the Moon in the 2nd drekkana of Aquarius (fixed) and Mercury in a mutual kendra (Le–Aq). **Hamsa**
  (Jupiter in Pisces in the Lagna) (KOCH PDF 191).

## 5. Bill Clinton and Ronald Reagan (KOCH charts 5.7, 5.8; PDF 201–205)

- **Clinton** (rectified, Cancer rising): `astro vedic --date 1946-08-19 --time 03:44 --tz -06:00 --lat 33.667 --lon
  -93.583 --text`. Sidereal vs book: Asc 8 Cn 09 (8 Cn 09); Su 2 Le 41 (2 Le 42, GK); Mo 24 Ar 12 (AK); Ma 13 Vi 06
  (13 Vi 07, MK); Me 14 Cn 20 (BK); Ju 0 Li 05 (DK); Ve 17 Vi 47 (AmK); Sa 9 Cn 00 (9 Cn 01, PiK); Ra 24 Ta 10 (PK); book HL
  3 Ge 21, GL 8 Pi 39. KOCH chose Cancer rising because the Ju–Mo raja yoga across the 4th/10th fructifies in youth and
  did so at 32 (Jupiter's natural period); the Moon sustains; Jupiter in the AL (`yogas.md` §9).
- **Reagan**: 6 Feb 1911, 01:20 (−6:00), 41°37′N 89°47′W. Book: Asc 28 Li 51; Su 23 Cp 48 (AmK); Mo 19 Ar 24 (MK); Ma 11 Sg
  16 (PiK); Me 28 Sg 47 (AK); Ju 21 Li 07 (BK); Ve 10 Aq 54 (PK); Sa 8 Ar 12 (GK); Ra 21 Ar 54 (DK). Long life by Mo/Sa in
  Aries with the Lagna/HL in cardinal signs; Viparita-ayur nullified by Jupiter in the Lagna; raja yogas in the 3rd and
  7th fructified in old age.

## 6. Aurobindo and Aishwarya Rai (PVR PDF 20–25, 28, 31)

- **Aurobindo**: 15 Aug 1872 05:08 with zone +5:53:23 = `astro vedic --utc 1872-08-14T23:14:37Z --lat 22.533 --lon 88.367
  --vargas 24 --text` (the engine's `--tz` takes no seconds). The printed "(5:53:23 LMT)" is the zone offset. D-24 ✓: Lagna Cp; Me, Ve, Sa Aq; Su, Ra, Ke Le; Ma Sc; Mo, Ju Sg. With
  +05:30 the D-24 lagna comes out Ta (wrong).
- **Aishwarya Rai**: `astro vedic --date 1973-11-01 --time 04:07 --tz Asia/Kolkata --lat 12.9 --lon 74.85 --vargas 1,10
  --text`. Rasi lagna Vi; the 10th Ge with Sa + Ke; Graha-malika from the 2nd. D-10 ✓: lagna Le; Ju + Ve in the 5th (Sg);
  Ma in the 10th (Ta); Ve in Indra amsa, Ju in Kubera amsa; AL in Cp; the 6th from AL Sa + Ke.

## 7. The web course's example chart (WEB p.10–11, 15, 19, 23–28)

No birth data is printed; the degree table fixes the moment: **1970-05-27 13:37:03 UT, Lahiri, true node** (place: any
point on the line where the ascendant is 15°46′03″ Sc, e.g. 19.08°N 76.53°E).
`astro vedic --utc 1970-05-27T13:37:03Z --lat 19.08 --lon 76.53 --node true --text`

| Point | Printed (p.11) | Nakshatra, pada |
|---|---|---|
| Asc | 15°46′03″ Sc | Anuradha 4 |
| Su | 12°23′53″ Ta | Rohini 1 |
| Mo | 07°31′13″ Aq | Shatabhisha 1 |
| Ma | 02°45′42″ Ge | Mrigashira 3 |
| Me | 20°48′19″ Ar | Bharani 3 |
| Ju R | 03°41′13″ Li | Chitra 4 |
| Ve | 12°31′40″ Ge | Ardra 2 |
| Sa | 21°47′49″ Ar | Bharani 3 |
| Ra | 14°01′22″ Aq (true; mean 14°04′50″) | Shatabhisha 3 |
| Ke | 14°01′22″ Le | Purva Phalguni 1 |

- Every printed value reproduces to ≤ 2″ with the true node (engine check).
- **Vimshottari** (p.26) ✓ ±1 day: Ra MD from 1969-04-01 (balance 16.85 y), Ju 1987-04-02, Sa 2003-04-02, Me 2022-04-01, Ke
  2039, Ve 2046, Su 2066, Mo 2072, Ma 2082; Ra–Ju 1971-12-13, Ra–Sa 1974-05-08, Ra–Me 1977-03-14, Ra–Ke 1979-10-01, Ra–Ve
  1980-10-19, Ra–Su 1983-10-19/20, Ra–Mo 1984-09-12, Ra–Ma 1986-03-14; PDs Ra–Ra–Ju 1969-08-27 … Ra–Ra–Ma 1971-10-17;
  sookshma Ra–Ra–Ra–Ju 1969-04-24 …; prana Ra–Ra–Ra–Ra–Ju 1969-04-05 … Ra–Ra–Ra–Ra–Ma 1969-04-22. 360-day years miss by
  months.
- **Lordship walk-through** (p.15–16): Scorpio lagna; the LL Mars in the 8th; the 2nd/5th lord Jupiter in the 12th; the
  3rd/4th lord Saturn in the 6th; the 6th lord Mars in the 8th ("good"); the 7th/12th lord Venus in the 8th; the 8th/11th
  lord Mercury in the 6th ("good" as 8th lord, "bad" as 11th lord); the 9th lord Moon in the 4th; the 10th lord Sun in the
  7th.
- **Ashtakavarga oracle** (p.23–24; for when BPHS's contribution rules are added; Mercury's row reconstructed from the
  column totals):

| | Ar | Ta | Ge | Cn | Le | Vi | Li | Sc | Sg | Cp | Aq | Pi | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lagna (not in SAV) | 7 | 1 | 4 | 6 | 5 | 4 | 3 | 4 | 1 | 6 | 5 | 3 | 49 |
| Sun | 4 | 3 | 4 | 3 | 4 | 3 | 2 | 4 | 6 | 5 | 6 | 4 | 48 |
| Moon | 6 | 1 | 2 | 5 | 7 | 4 | 5 | 4 | 3 | 3 | 6 | 3 | 49 |
| Mars | 5 | 1 | 2 | 5 | 3 | 5 | 2 | 3 | 3 | 4 | 3 | 3 | 39 |
| Mercury | 6 | 3 | 4 | 4 | 4 | 7 | 3 | 3 | 5 | 5 | 5 | 5 | 54 |
| Jupiter | 5 | 4 | 4 | 6 | 6 | 4 | 3 | 4 | 6 | 4 | 4 | 6 | 56 |
| Venus | 4 | 3 | 6 | 4 | 5 | 4 | 3 | 3 | 5 | 4 | 7 | 4 | 52 |
| Saturn | 4 | 3 | 2 | 1 | 5 | 4 | 1 | 5 | 3 | 2 | 5 | 4 | 39 |
| **SAV** | **34** | **18** | **24** | **28** | **34** | **31** | **19** | **26** | **31** | **27** | **36** | **29** | **337** |

  The Sun's BAV by contributor: Saturn 8, Jupiter 4, Mars 8, Sun 8, Venus 3, Mercury 7, Moon 4, Lagna 6 bindus.
- **Gochara 16 Apr 2003** from the natal Moon (Aq) ✓: Su, Me 3rd; Ra 4th; Sa 5th; Ju 6th; Mo 8th; Ke 10th; Ma 12th; Ve 1st.

## 8. Trivedi's charts (TRIVEDI §9: p.279–394)

32 charts; 31 with LMT birth data (chart 4, Krishna, is mythological); "All charts are constructed using Lahiri" (p.8);
the natal tables fit the **mean** node. Use as oracles with UT = LMT − longitude/15 (Julian calendar before 1583):
- **Reliable** (Sun–Saturn within a few arc-minutes): 2 Nietzsche, 3 Freud (Mercury: book Ar, computed Ta — a sign typo),
  5 B. V. Raman, 7 Cayce, 8 Napoleon, 11 Hendrix, 14 Kennedy (Jupiter sign typo Ar for Ta), 16 Gandhi, 17 Bose, 18 Edison
  (Mercury sign typo Aq for Cp), 19 Nostradamus (Mars/Jupiter/Saturn 2–4° off, 1503 ephemeris), 21 Queen Victoria, 22
  Bruce Lee, 24 Vivekananda (Sun sign typo Cp for Sg), 25 Nehru, 27 WW1 (Venus typo Cp for Cn), 28 WW2 (Saturn 4° off),
  29 Hiroshima, 30 USA, 31 Hirohito (Sun typo Cn for Ar), 32 the 2001 solstice eclipse (Mercury typo Pi for Ta). Lahiri +
  mean node reproduce them to ±2′ (Sun), ±10′ (Moon), ±5′ (planets). The ascendants run 1–4° below the computation
  (rectified times): assert the sign, not the degree.
- **Header misprints**: chart 10 Hitler fits Braunau, 20 Apr 1889, 18:30 LMT, 48°15′N 13°02′E (the header prints "6:30
  A.M." and Gandhi's Porbandar coordinates; its dasa list copies Napoleon's "Moon 29-06-1770"); chart 20 Osho matches
  neither Madras nor Kuchwada; chart 26 B. Suryanarain Rao's date and place do not match the table.
- **Copied tables** (book errors): chart 12 Morrison repeats Hendrix's degrees; chart 23 Indira Gandhi repeats
  Nostradamus's; chart 1 Krishnamurti mixes in WW2's numbers; chart 6 Einstein's Mars, Mercury, Jupiter are wrong; chart
  15 Chengiz Khan (1186) matches nothing. Skip 1, 4, 6, 12, 13 (asc ~20° off), 15, 20, 23, 26.
- **Dasa lists** use the book's own Moon and 365.25-day years: where the Moon agrees, the next dasa agrees within days
  (Victoria: Mo balance 8.30 y, next Ma 1827-09-10/11; Nehru: Me 15.27 y, next Ke 1905-02-20/21; Vivekananda, Bose,
  Raman); where it is ~7′ lower, 1–3 months later (Nietzsche).
- **Rahu ingress table 2000–2020** (p.414) = the true node, every month (Ge 31 Aug 2000, Ta 1 Mar 2002, Ar 29 Aug 2003,
  Pi 23 Feb 2005, Aq 9 Nov 2006, Cp 6 May 2008, Sg 3 Nov 2009, Sc 4 May 2011, Li 15 Jan 2013, Vi 14 Jul 2014, Le 10 Jan
  2016, Cn 9 Sep 2017, Ge 24 Mar 2019, Ta 20 Sep 2020).

## 9. Raghuraman's dated charts (NADI §8; p.53–145)

58 numbered charts → 47 distinct horoscopes; **22 give a date, none a time or place; 17 a Vimshottari balance**; signs
only. With the balance and the lagna the birth time can be recovered (Lahiri, Bangalore 12.97°N 77.59°E assumed):
- **Consistent**: Ex 10 (29.1.1954, Vi lagna, Saturn 2y 6m at ~22:55 IST), 11 (29.3.1965, Ge, Mars 3y 1m; Mercury at
  29°59′ Pi — book Ar, borderline), 12 (20.4.1944, Sc, Saturn 13y 3m), 16 (22.3.1962, Ar, Moon 5y 4m at ~08:10), 17
  (5.11.1957, Ge, Mercury 2y 3m), 19 (20.4.1966, Ta, Mercury 2y 5m at ~09:05), 20 (8.7.1959, Ge, Saturn 3y; Mars at 29°02′
  Cn — book Le, borderline), 21 (12.8.1930, Aq, Jupiter 4y), 22 (printed **11.7.63 — a misprint for 1953**; Saturn
  16y 8m 13d ≈ 02:30 IST on 12 Jul 1953, "still the 11th" before sunrise), 42 (29.7.1954, Vi, Saturn 18y 9m), 43
  (5.7.1936, Le, Venus 1y 9m); and the dasa/bhukti statements of 24 and 40.
- **Approximate**: Ex 18 ("about 16 years"); Ex 30 (printed **10.7.60 — a misprint for 10.8.1960**; Saturn 16y 11m 21d at
  ~08:15 IST).
- **Inconsistent** (book errors, not engine errors): Ex 13 (Venus "around 4 years"), 14 (Sun 2y 7m), 15 (Ketu 3m 22d), 32
  (Rahu 14y 7m) — each falls outside the stated lagna's window.
- Under Raman's ayanamsa all balances fit worse (shift ~1–2 years): the author's balances are Lahiri-based.
- Test recipe: take (date, stated balance) → solve the IST time for the Moon → assert the lagna sign.

## 10. Sutton's Sun-nakshatra ingresses (SUTTON p.139–145)

The exact time the Sun enters each nakshatra, 1940–2010, GMT: **Lahiri, UT, ±1 minute** (checked: Ashwini 1940-04-13
02:37 / engine 02:37; 1941 08:54 / 08:53; 1942 15:06 / 15:05; 1943 21:11 / 21:10; Bharani 1940-04-26 18:33 / 18:32;
1941-04-27 00:45 / 00:44). Her worked example (p.7: Bharani 1973 at 17:53 GMT on 27 April) is wrong (05:34 UT). KP would be
~2h23m earlier, Raman ~1.5 days earlier, Fagan–Bradley ~1 day later. A 70-year regression set; read the staggered
columns on the page images.

## 11. Other charts with data

- **KOCH** (degree tables to read from the page): Al Gore 31 Mar 1948 12:58 (−5:00) 38°53′N 77°02′W (AL Ta with Ve; UL
  and A7 in Li with Ke; PDF 162–163); Sri Chandrasekhara Saraswati 20 May 1894 13:25 (+5:30) 11°57′N 79°32′E (Saturn R AK
  26 Vi 51; Tapasvi yoga in D-1 and D-9; the Moon in a Mars navamsa aspected by Saturn; PDF 174–175; PVR prints 13:22,
  NADI Ex 44 the same date); Sridhara Maharaja 12 Oct 1895 23:38 (+5:52) 22°34′N 88°11′E (Lagna in Punarvasu 4; Dhimantah
  yoga from the Lagna, AL and AK; PDF 189–190); Sri Achyuta 30 Jan 1510 22:00 (+5:44) 20°30′N 85°00′E (PDF 194);
  **Vivekananda** 12 Jan 1863 06:33 (+5:53) 22°32′N 88°22′E (Asc 26 Sg 03; Su 28 Sg 26 AK; Krishna Saptami with 49.85 %
  left → **BTS 0°36′ Li**, PDF 101; PVR's Appendix prints wrong coordinates); and the Punya-chakra (death) charts PDF
  138–150, plus Ramanujacharya, Edgar Cayce, Yogananda, Padre Pio, Prabhupada, Sri Caitanya and others (PDF 115–153,
  205–211, 267–394).
- **PVR** (Appendix B, PDF 115–122, and the lessons): George W. Bush 6 Jul 1946 07:26 (−4:00) New Haven (Dwisaptati-sama;
  Ju dasa 2000–2009, peak Ju–Mo 2006; Gaja-kesari; Ju in Vahni shashtyamsa; Ra replaced by Sa as GK; PDF 42, 54–55); M. S.
  Subbulakshmi 16 Sep 1916 09:30 Madurai (Gaja-kesari Ju + Mo in the 7th; Tapasvi Sa, Ve, Ke in the 10th; died in DSSD
  Ju–Mo; PDF 62–63); R10 21 May 1974 15:58 IST Bangalore (Ma 25°11′07.51″ Ge, Ve 25°10′39.39″ Pi → Ma AK, Ve AmK; PDF 44);
  R11 16 Sep 1961 14:22 IST Secunderabad (married 8 Dec 1986 in Ke–Ve; AK Su; first job Me–Ra; PDF 44–45); R12 13 Jun
  1949 10:52:04 IST Palayamkottai (came to the USA in 1985 in Ra–Ve; PDF 31–33, 49–52); Bill Gates 28 Oct 1955 21:21:30
  (−8:00) Seattle (SAV 6/8/12 average 26, 9/10/11 average 34; Saturn with 0 bindus transiting Ge 2004–05; PDF 95–98);
  Tendulkar 24 Apr 1973 16:28 IST (married 25 May 1995 in Ju–Ve; PDF 110–113); India 15 Aug 1947 00:00 IST Delhi; Pakistan
  14 Aug 1947 00:00:01 Karachi; the Kerry and Bush nomination charts (PDF 53–54); and some 25 more natives with data only.

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| KOCH | Koch, *The Spiritual Dimensions*: charts 2.1, 3.1, 3.3, 4.4, 5.1–5.8, 6.1 and Tables 6.1–6.3 (PDF 75, 101, 115–153, 162–163, 170–205, 250–262) | `.cache/text/vedic/608985638-Jyotish-the-Spiritual-Dimensions-of-Vedic-Astrology-R-Koch.txt` |
| PVR | Rao, *Lessons* vol. I: R1–R18 and Appendix B (PDF 20–33, 42–55, 62–63, 69–74, 81–84, 91–100, 110–122) | `.cache/text/vedic/147066945-Vedic-Astrology.txt` |
| WEB | anonymous web course: the example horoscope p.10–11, 15–16, 19, 23–28 | `.cache/text/vedic/213761546-116416794-Vedic-Astrology.txt` |
| TRIVEDI | Trivedi, *The Rahu–Ketu Experience*: p.8, chart pages 279–394, p.414 | `.cache/text/vedic/655190687-Astrology-Vedic-Eook-Prash-Trivedi-Rahu-Ketu-Experience.ocr.txt` |
| NADI | Raghuraman, *Vedic Nadi Astrology & Career*: examples p.18–145 (read from the page images) | `.cache/text/vedic/487352180-Jyotish-1996-Vedic-Nadi-Astrology-and-Career-pdf.txt` |
| SUTTON | Sutton, *Vedic Astrology: … Indian star sign*: p.7, 139–145 | `.cache/text/vedic/753994265-Jyotish-2000-Vedic-astrology.txt` |
| engine check | every "✓" and "engine" value above, computed with the skill's engine; not a book | `../../western-astrology/engine/` |
