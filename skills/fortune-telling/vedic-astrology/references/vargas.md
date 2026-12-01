# Vargas (divisional charts): rules, what each shows, how to read D-9 and D-10

**Use this file when** you need how a divisional chart is computed, which ones the library actually sources, what each
varga shows and which house to read in it, the amsa deities (D-10 dikpalas, D-60 names), vargottama, or a step-by-step
reading of the Navamsa (D-9) or Dasamsa (D-10). Topic recipes that use vargas (children D-7, siblings D-3, parents D-12,
learning D-24, finance D-2) are in `topics.md`; the spiritual D-20 in `spirituality.md`.

Contents: §1 planes and sets · §2 computation, sourced · §3 the Navamsa in detail · §4 not sourced (engine flags) ·
§5 what each varga shows · §6 amsa deities · §7 how to read D-9 · §8 how to read D-10 · §9 using vargas (arudhas, dasas,
transits, rectification).

Tags as in `../GUIDE.md` §12.

## 1. Planes and sets

- **Planes** (PVR L6 #33, #56–73, L8, L40 #33–35; PDF 22–24, 101): D-1…D-12 physical; D-13…D-24 conscious / mental;
  D-25…D-36 subconscious; D-37+ supra-conscious (D-40, D-45, D-60). KOCH (PDF 48, 73–74, 97, 232–236) gives five cycles
  of twelve: D-1–12 physical; D-13–24 conscious mind (Parashara uses D-16 possessions/luxuries, D-20 spirituality, D-24
  knowledge); D-25–36 subconscious (D-27, D-30); D-37–48 ancestral/etheric (D-40, D-45); D-49–60 past lives (D-60).
- Parashara teaches 16 vargas; Jaimini and Tajika (Neelakantha) add others (PVR L6). "There is no D-5, D-6, D-8 in
  Parashara's teachings" (PVR L6 #56e) — yet PVR uses D-6 for health (L24, L25): D-6 comes from other texts (source
  needed).
- **Sets** (WEB p.17–18): shad-varga = D-1, D-2, D-3, D-9, D-12, D-30; sapta-varga adds D-7; dasa-varga adds D-10, D-16,
  D-60; shodasa-varga = all 16. Dasa-varga for ordinary people ("manushya"); shodasa-varga (incl. D-40, D-45) for royal
  charts (PVR L6 #71–72, L40 #33, #35).
- **Vimshopaka bala** gives the highest weight to D-60, then D-1 and D-9 (PVR L6 #83); its numbers are not in the
  library. Counting the vargas in own / MT / exaltation across the 16: 2 = Parijatamsa, 5 = Simhasanamsa ("possibility
  1/1024"), 7 = Devalokamsa, 16 = Sridhamamsa (PVR L7 #30, PDF 26; the names as printed; the classical shodasa-varga names
  differ — BPHS pending). A kendra lord "in devaloka" gives rishi-like karma in its period (PVR L43 #24, PDF 108).

## 2. Computation — the rules the library sources

A planet at d° of sign s (0 = Ar); k = the part index from 0. Signs counted inclusively.

| Varga | Part | Rule | Source | Reproduced in the books' charts |
|---|---|---|---|---|
| D-1 Rasi | 30° | the sign | PVR L6 #34 | all |
| D-2 Hora (Parashari) | 15° | odd sign: 0–15° → Le (Sun's hora), 15–30° → Cn (Moon's); even sign: reversed | PVR L20 #6, L26 (PDF 49, 64) | — (used by the Shat-trimsa-sama test) |
| D-3 Drekkana (Parashari) | 10° | k = 0 → the sign, 1 → its 5th, 2 → its 9th | KOCH PDF 190 | Sarada-yoga check (Rath) |
| D-9 Navamsa | 3°20′ | fire signs start from Ar, earth from Cp, air from Li, water from Cn; sign = start + k | KOCH PDF 48, 233 ("only from the four cardinal signs") | Koch's monk: all ten placements |
| D-10 Dasamsa | 3° | odd sign: start = the sign; even sign: start = its **9th** | PVR L6 #35–41 (PDF 22–23); worked: Su 17° Le → part 6 → Cp; Mo 22° Sc → part 8 → 8th from Cn = Aq | PVR's own D-10, Aishwarya Rai's D-10 |
| D-20 Vimsamsa | 1°30′ | movable signs start from Ar, fixed from Sg, dual from Le | KOCH PDF 74, 234 ("from Ar, Le or Sg", the natural dharma signs); the assignment by sign type is fixed by the monk's printed chart | Koch's monk: all ten |
| D-24 Chaturvimsamsa | 1°15′ | odd sign: start = Le; even sign: start = Cn | PVR L6 #65 ("count only from Cancer and Leo"); KOCH PDF 73, 235 (Sun = para-vidya, Moon = apara-vidya) | Rath (PVR PDF 24–25), Aurobindo (with the +5:53:23 zone) |

- PVR L6 #41 says "the same logic applies to D-3, D-9, D-24 and all other" — an oversimplification (D-9 and D-24 start
  from other signs).
- Opposite signs share oddity and modality, so Rahu and Ketu fall in the **same** sign in D-20 and D-24 and stay
  opposite in D-1 and D-10 (PVR L7 #8; the arithmetic is right).
- **D-3 variants** (PVR L12 #45, #50–52): Parashari drekkana (siblings); Parivritti-traya drekkana (where determination is
  applied; not for siblings); Somnath drekkana (sexuality). No rules for the last two.
- **D-2 variant:** the "Kashinatha hora" (a different scheme) is used for wealth (PVR L26, L42); no rule given.

## 3. The Navamsa in detail

- A navamsa = a nakshatra pada (3°20′): the nine navamsas of Aries are Ar…Sg, of Taurus Cp…Vi, of Gemini Li…Ge, of
  Cancer Cn…Pi, and the cycle repeats for the next trine (KOCH; TRIVEDI p.144–145).
- **Vargottama** = the same sign in D-1 and D-9 (e.g. Pisces in both = Vishnu's sattva) (KOCH PDF 48); vargottama
  strengthens (TRIVEDI p.145). The Satabdika dasha applies when the Lagna is vargottama (`vimshottari.md` §6).
- Navamsa deities: Deva, Manushya, Rakshasa (PVR L11 #50); fixed-sign navamsas Shiva, dual Vishnu, movable Brahma (KOCH
  PDF 48).
- The D-9 lagna changes every 3°20′ of the ascendant (PVR L18 #1).

## 4. Not sourced in the library (engine: computed with the BPHS rules, flagged `unsourced`)

D-4, D-7, D-12, D-16, D-27, D-30, D-40, D-45, D-60 are **used** by PVR and KOCH but **no book in the library gives their
rules**; neither the D-60 deity table nor the D-10/D-24 deity order for even signs. The engine can print them
(`--vargas 4,7,12,16,27,30,40,45,60`) using the usual BPHS rules, flagged as an engine convention until BPHS ch. 6–7 or
Rath's *Varga Chakra* arrive (`../../book-notes/MISSING-BOOKS.md`). Say so when a reading leans on one of them.

- Spans only (WEB p.17–18): D-4 7°30′, D-7 4°17′8.5″, D-12 2°30′, D-16 1°52′30″, D-27 1°06′40″, D-30 1°, D-40 0°45′, D-45
  0°40′, D-60 0°30′.
- KOCH's saptamsa table (Table 3.3, PDF 97) gives the seven parts (0–4°17′08″ … 25°42′51″–30°) with rasas (ghrita,
  kshira, dadhi, ikshurasa, madhu, shuddha-jala, kshara), colours and musical notes; it is not a sign-mapping rule.

## 5. What each varga shows (house to read in brackets)

| Varga | Shows | Source |
|---|---|---|
| D-1 | the physical body, health, everything physical; the outer self | PVR L6, L44 Q2 |
| D-2 | wealth and resources (houses: 1 self in finance, 2 resources, 3 enterprise, 4 comfort from money, 5 earning ability, 6 service/financial obstacles, 7 desires and dealings, 8 investments/speculation, 9 fortune, 10 money activity in society, 11 gains, 12 losses) | PVR L26 #72–75, L42 #16–36 (PDF 69, 105–107) |
| D-3 | siblings (younger 3rd, elder 11th); determination | PVR L12 #35–46, L18–19 |
| D-4 | residence, property, settling abroad (12th from the 4th = 3rd: leaving home; 8th: instability) | PVR L20 #24–35, L24 |
| D-6 | health, enemies, litigation; root cause of disease (planets in its 3rd fight disease) | PVR L24–L25 |
| D-7 | children | PVR L12 #54–55, L13, L25–L27 |
| D-9 | dharma, marriage, the spouse, inner abilities, fortune; a country's foreign policy; the inner self | PVR L6, L11, L44 Q2 |
| D-10 | career, power (5th), recognition, the environment of karma | PVR L6 #42–55, L8 |
| D-12 | parents (4th mother, 9th father) and grandparents | PVR L18, L26 |
| D-16 | vehicles, accidents (6th, 8th), pleasures, mental happiness | PVR L24 #18–33 |
| D-20 | religious activity, spiritual progress, mantra | PVR L10 #20–25; KOCH PDF 234–235 |
| D-24 | learning (4 basic, 9 bachelor's, 2 postgraduate; 8/11/2/5 occult; 4 grasping, 5 retention) | PVR L7, L10 #20–27, L28 |
| D-27 | subconscious impulses; "strength" (WEB) | PVR L6; WEB p.17–18 |
| D-30 | inner evils (shad-ripus), worst sins, weaknesses causing disease (1–12 physical, 13–24 mental, 25–36 subconscious); Mandi important; misfortunes (WEB) | PVR L24–L25; WEB |
| D-40 | maternal inherited karma; auspicious/inauspicious (WEB) | PVR L6 |
| D-45 | paternal inherited karma; all areas (WEB) | PVR L6 |
| D-60 | past-life karma, "everything"; "only satya matters"; AL of D-60 = lagna of the past life; 3rd from AL in D-60 = the past-life death (phobias) | PVR L6 #74–83, L9 #34–35 |

Sources: PVR L6 #42–83, L7 #4, L10 #20, L12, L19 #20, L23 #28–32, L24, L25, L28 #1, #4 (PDF 23–25, 32, 36–38, 49, 59,
60–61, 63, 74); WEB p.17–18 (one-word uses).

## 6. Amsa deities

- **D-10 — dasa-dikpalakas**, in the order of the ten parts (PVR L8 #14, L37 #15; PDF 27, 93–94): 1 Indra (E: power),
  2 Agni (SE: transformation, engineers), 3 Yama (S: duty, ruthless execution, testing/QA), 4 Nirriti (SW: demonic or
  path-breaking; illegal/underground with Rahu), 5 Varuna (W: patience, perseverance, business, foreign), 6 Vayu (NW:
  energy, empowering others, training), 7 Kubera (N: money), 8 Isana (NE: auspicious knowledge, religion, tradition),
  9 Brahma (down: digging, research, planning), 10 Ananta (up: spiritual rise). The order for even signs is not stated;
  the engine uses this order for odd signs only and flags even signs.
- **D-24:** 24 deities (not listed). **D-60** names used without a table (PVR L10 #35–40, L11 #24, #32, #39, #52, L17 #62,
  L21 #24, L22 #6, L23 #15): Sarpa, Amruta, Vamsa-kshaya, Komala, Davagni, Kalamsa, Yaksha, Vahni, Deva, Rakshasa,
  Soumya, Seetala, Ardra, Chandra-rekha. Example: George W. Bush's Jupiter in the Vahni shashtyamsa (PVR PDF 54–55).
- Drekkana rishis (KOCH Table 2.3, PDF 72): `spirituality.md` §3.

## 7. How to read the D-9 (Navamsa)

1. **Check the time.** The D-9 lagna changes every ~9 minutes (engine margin line); with doubt, read planets' navamsa
   signs, not its houses (`chart-conventions.md` §7).
2. **Strength of the D-1 planets.** Vargottama strengthens; a planet debilitated or ill-placed in D-9 gives little in
   D-1 raja yogas, a stronger one "exponentially stronger" (KOCH PDF 198–203); Guru-chandala is full if Jupiter is
   debilitated in D-9 and cancelled if Jupiter gains strength there (KOCH PDF 185–186). Tapasvi yoga counts only if it
   holds in D-1 and D-9 (KOCH PDF 172–173). A conditional dasha is "strongly applicable" if its test holds in D-9 too
   (PVR L19 #7).
3. **The soul (from the AK).** Karakamsa = the AK's D-9 sign; the AK's house counted from the D-9 lagna (KOCH PDF
   60–62); the 12th from Karakamsa = Ista-devata; 6th from the AmK = Palana-devata; 9th from Karakamsa = Dharma-devata
   (`spirituality.md`). "AK in the D-9 lagna = a king" per Parashara (PVR L26 #44–46, BPHS via PVR). From the AK as
   lagna: karakas in its 6/8/12 — dharma suffers about them in D-9 (PVR L16 #6–8). Rahu's importance in D-9 rises with
   six factors (TRIVEDI p.145–146; `rahu-ketu.md` §3).
4. **Marriage and spouse** (`topics.md` §2): the D-9 7th and its lord; the D-9 lagna; Venus and the DK; UL in D-9 =
   the spouse (KOCH PDF 160); the 8th of D-9 = divorce/break, the 6th = fights; the 6th lord in the D-9 7th = quarrels
   (PVR L11–L45); Sa and Me on the D-9 lagna/7th — PVR L23 #16 (`topics.md` §2); the D-9 7th lord's graha arudha =
   the spouse's perceived intelligence (PVR L45 #24–37).
5. **Inner happiness**: the 4th from the Moon in D-9 (PVR L44 Q2).
6. **Narayana dasa of D-9**: three seeds (dharma in marriage from the D-1 9th lord, intelligence in the relationship from
   the 7th lord, the spouse from the D-9 7th vs lagna) (PVR L34 #10, #28; `rasi-dashas.md` §3).

## 8. How to read the D-10 (Dasamsa)

1. **Rasi 10th ≠ career.** The D-1 10th is physical work; the D-10 shows the environment of karma (PVR L6 #42–55).
2. **The artha trikona.** The strongest of the 2nd, 6th, 10th (D-1 and D-10) gives the career; strong 6th = service,
   strong 7th = business (PVR; details `topics.md` §1).
3. **D-10 houses:** 10th = actual work; 5th = recognition, power (5th lord stronger than the 10th lord = more fame than
   achievement); 3rd = short break; 8th = long break, retirement, sudden change; 9th lord in the 10th = career without
   effort (PVR L12 #31–33, L15 #28–31, L16 #14–19, L17 #17–30; PDF 37, 41, 43–45).
4. **Arudhas in D-10:** A10 = career image (KOCH PDF 160); AL of D-10 (PVR's own D-10: AL in Cp with Ju and Ke; second
   AL in Sg with Ma — PVR PDF 29–31); A8 in a dasa = break (PVR).
5. **Dikpala amsas** of the deciding planets (§6): e.g. Aishwarya Rai's Venus in Indra amsa, Jupiter in Kubera amsa
   (PVR PDF 23, 28).
6. **Professions by planet** (`topics.md` §1) and the D-10 5th-lord jyotirlinga (`spirituality.md` §3).
7. **Timing:** D-10 Narayana dasa from the D-1 10th lord's D-10 sign vs its 7th (PVR L32 #23, L34 #11); dasas of the D-10
   lagna, 5th and 10th signs give jobs (PVR L43 #4); D-10 lagna changes every ~7–9 minutes — PVR rectified two charts by
   job dates (PVR PDF 44–45, 69–74). Raghuraman's Saturn method reads the rasi only (`nadi-career.md`).

## 9. Using vargas

- **Arudhas** may be read in any varga D-1 to D-24 (physical and mental planes), not beyond, never in D-60 (PVR L9 #34,
  L11 #27, L15 #8). The engine computes the D-1 arudhas; varga arudhas are a reading step.
- **Varga charts as charts**: take the varga lagna as the 1st house and read it with the same house, lord, drishti and
  argala rules (PVR L7 #5).
- **Divisional transits**: read rasi transits over the natal varga chart (PVR L38 #17).
- **Rectification** by the varga-lagna margins (`chart-conventions.md` §7).
- Divisional Narayana dasas: `rasi-dashas.md` §3.

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| PVR | Rao, *Lessons* vol. I: L6 #33–83 (PDF 22–24); L7 #4, #8, #30 (24–26); L8 #14 (27); L9 #34–35; L10 #20–40; L11 #24–52; L12 #31–55; L15 #8, #28–31; L16 #6–8, #14–19; L17 #17–30, #62; L18 #1; L19 #7, #20; L20 #6, #24–35; L21 #24; L22 #6; L23 #15–16, #28–32; L24–L26; L28 #1, #4; L32 #23; L34 #10–11, #28; L37 #15 (93–94); L38 #17; L40 #33–35; L42; L43 #4, #24; L44 Q2; L45 #24–37; PDF 29–31, 44–45, 54–55, 69–74 | `.cache/text/vedic/147066945-Vedic-Astrology.txt` |
| KOCH | Koch, *The Spiritual Dimensions*: PDF 48, 60–62, 72–74, 97, 160, 172–173, 185–186, 190, 198–203, 232–236, 250–251 | `.cache/text/vedic/608985638-Jyotish-the-Spiritual-Dimensions-of-Vedic-Astrology-R-Koch.txt` |
| WEB | anonymous web course: p.17–18 | `.cache/text/vedic/213761546-116416794-Vedic-Astrology.txt` |
| TRIVEDI | Trivedi, *The Rahu–Ketu Experience*: p.144–146 | `.cache/text/vedic/655190687-Astrology-Vedic-Eook-Prash-Trivedi-Rahu-Ketu-Experience.ocr.txt` |
