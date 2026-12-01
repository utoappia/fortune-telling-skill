# Disagreements between the books, with the default for each

**Use this file when** two sources give different rules, numbers or names and you need to know which one the skill uses
by default, which engine option switches it, and where each version is printed. Every topic file repeats its own
disagreements in place; this file is the complete register. When a variant would change the answer to the user's
question, say so in one plain line (`../GUIDE.md` §9).

Contents: §1 chart conventions · §2 grahas, signs, dignity · §3 nodes · §4 nakshatras · §5 aspects, argala, arudhas,
karakas · §6 dasas · §7 yogas · §8 transits and ashtakavarga · §9 calendar, remedies, other · §10 book slips (not real
disagreements).

Tags as in `../GUIDE.md` §12. "Engine" = the `astro vedic` option; "—" = no option (a reading choice).

## 1. Chart conventions

| Item | Default | Alternatives | Engine | Where |
|---|---|---|---|---|
| Ayanamsa | Lahiri (Chitrapaksha, mean) | Raman (~1.5° less), KP, Fagan–Bradley, true-Chitra (Spica 180°), none (tropical) | `--ayanamsa` | PVR PDF 18–19; WEB p.9; constants from Swiss Ephemeris (`chart-conventions.md` §2) |
| Node | mean (KOCH's and TRIVEDI's natal tables) | true (WEB's chart, TRIVEDI's ingress table) | `--node` | `chart-conventions.md` §3 |
| Houses | whole sign | bhava (±15° of the ascendant degree) for sandhi; Sripati named only | `--houses` | PVR PDF 15; KOCH PDF 55 fn. 6 |
| Sunrise | the Sun's centre on the horizon, no refraction (PVR's JHora choice) | upper limb + refraction; centre + refraction; first light (Rath) | `--sunrise-def` | PVR PDF 41, 69 |
| Hora length | equal 1-hour horas from sunrise (unsourced) | unequal (day/night) | — | PVR PDF 16 (not stated) |
| HL / GL | Sun at sunrise + 30° / 75° per hour | JHora's exact convention (not in the library); books' values differ by ≤ 2° | — | PVR PDF 69; KOCH PDF 191, 250 |

## 2. Grahas, signs, dignity

| Item | Default | Alternatives | Engine | Where |
|---|---|---|---|---|
| Natural friendship | PVR's table (= the MT-based rule of WEB/SVP; SVI; RS) | SUTTON (Sun–Jupiter neutral; the Moon has enemies Ve, Sa); NADI (his own table: Moon enemies Sa, Ve, nodes; Mars–Venus friends; Jupiter no neutrals …) | — | PVR PDF 13; WEB p.19; SVP 58–62; SUTTON p.129; NADI p.14–15 |
| Order of dignity | exaltation > MT > own (WEB, SVP fractions) | MT > exaltation > own (PVR L3 #12–13) | — | `grahas-and-signs.md` §4 |
| Moon's moolatrikona | Ta 3–30° (WEB) | "Ta up to 27°" (SVI); Ta 4–20° (RS) | — | WEB p.20; SVI 16; RS |
| Other MT ranges | Su Le 0–20, Me Vi 15–20 (WEB, SVI) | Su Le 4–20, Me Vi 16–20 (RS) | — | RS images 49–50 |
| Combustion orbs | classical Mo 12, Ma 17, Me 14 (12 R), Ju 11, Ve 10 (8 R), Sa 15 | `pada` (only in the Sun's pada, WEB); `deck` Mo 15, Ma/Ju/Sa 8°30′, Me 2, Ve 4 (SVP, RS "traditional"); `koch` (Me not when R, Ve only when R, Ma never) | `--combustion` | AHMED p.76–77; WEB p.21; SVP 68; RS 47–48; KOCH PDF 56 |
| Baladi avasthas | five 6° bands, reversed in even signs (implied by KOCH's ends) | AHMED: bala 0–5°, vriddha 25–30°, mrita = afflicted/combust | — | KOCH PDF 55; AHMED p.73–74 |
| Mercury's MKS | 7th (PVR L12, L13, L26, L30; KOCH) | 4th (PVR L20 #52; "some classics") | `--mks-mercury` | `grahas-and-signs.md` §8 |
| Gandanta | the last navamsa of Cn/Sc/Pi + the first of Le/Sg/Ar | any planet in the last degree of a sign (PVR L37); six "moola" nakshatras (RS) | — | PVR PDF 40, 93–94; AHMED p.124–126; RS |
| Upachaya | 3, 6, 10, 11 | 3, 11 (WEB); 3, 6, 11 (SVI) | — | `houses.md` §2 |
| Functional benefics | SVP/RS lagna table | V. K. Choudhry's Systems' Approach (nodes always malefic, no neutrals) | — | `grahas-and-signs.md` §11 |
| Avataras | PVR = KOCH (Ra Varaha, Ve Parashurama) | SVP (Varaha Shani/Rahu, Balarama Venus) | — | PVR L2; KOCH PDF 69; SVP 30 |
| Natural karakas | PVR/KOCH | NADI: Mars = husband and marriage, Ketu = law, Mercury = lands, Venus = immovable property; WEB: Mercury = medicine; RS: Rahu maternal, Ketu paternal relations | — | `nadi-career.md` §6; `rahu-ketu.md` §10 |
| Life periods by house | raja-yoga fructification by house (MJUS via KOCH) | RS: kendras childhood, panapharas middle age, apoklimas old age | — | `yogas.md` §9; RS |

## 3. Nodes

| Item | Default | Alternatives | Engine | Where |
|---|---|---|---|---|
| Dignities | PVR: own Aq/Sc, exalted Ge/Sg, debilitated Sg/Ge, MT Vi/Pi | `trivedi` (MT Sc/Ar, also own Vi/Pi); `web` (own Pi/Vi, MT Ta/Sc); Trivedi's "Parashara" (Rahu exalted Sc, MT Ge; Ketu MT Sg); Ta/Sc exaltation (SVP second slide, RS 20° Ta/Sc; KOCH for ayur dasas) | `--node-dignity` | `rahu-ketu.md` §1 |
| Friendship | as Saturn (PVR) | TRIVEDI; SUTTON; NADI | — | `rahu-ketu.md` §1.2 |
| Rahu aspects | 5, 7, 9, 12 (KOCH) | 2, 5, 9 (+7) literal (PVR); trines both ways (TRIVEDI, WEB "controversial"); 7th only (NADI) | `--rahu-aspects` | `drishti-and-argala.md` §2 |
| Ketu aspects | none (KOCH) | trines (TRIVEDI) | `--ketu-aspects` | same |
| Maturity | Rahu 42, Ketu 47 (TRIVEDI) | Ketu 48 (the usual Parashari list, not in the library) | — | TRIVEDI p.83, 125 |
| Kala-sarpa naming | KOCH: moving toward Rahu = Kala-sarpa, toward Ketu = Kala-amrita | PVR: by which node opens the hemmed arc; TRIVEDI: either direction, East / West halves; NADI: apoorna (Jupiter alone outside) | — | `rahu-ketu.md` §5 |
| Kala-sarpa break | 45 (sarpa) / 46 (amrita), KOCH | ~40 (PVR) | — | KOCH PDF 196–197; PVR L21 #25 |
| Yogakaraka lagnas for Ketu | Cn, Sc, Pi (TRIVEDI ch.9, 15) | + Aq (TRIVEDI ch.3) | — | TRIVEDI p.118 |
| Grandparents | KOCH: Rahu grandfather, Ketu grandmother | TRIVEDI's (duplicated) lists; RS maternal/paternal relations | — | `rahu-ketu.md` §9 |
| Rahu myth | Svarbhanu | Vasuki (SUTTON p.14) | — | — |
| Node cycle | ~18.6 years | "18 months" (TRIVEDI, a slip) | — | TRIVEDI p.79 |

## 4. Nakshatras

| Item | Default | Alternatives | Where |
|---|---|---|---|
| Deities, Magha–U.Ashadha | the standard list (SUTTON) | PVR's table, shifted one row (Magha Sun … U.Ashadha Brahma) | `nakshatras.md` §10 |
| Guna | KOCH's single column | SUTTON's three levels | `nakshatras.md` §1 |
| Aim of Dhanishtha | dharma (SUTTON) | kama (KOCH Table 1.6) | same |
| Dosha of Dhanishtha | pitta | kapha (SUTTON p.108 heading) | same |
| Whose nakshatra | the Moon's | the Sun's (SUTTON's "star sign") | `nakshatras.md` §4 |
| Symbols | SUTTON | AHMED (Mula roots, U.Ashadha tusk, P.Ashadha winnowing basket, Ardra tear drop, Pushya udder/lotus …) | `nakshatras.md` §2 |
| Stars of Ashwini | β, γ Arietis | "Castor and Pollux" (SUTTON p.19, a slip) | same |
| Nakshatra trees | (no classic) | AHMED vs the common nakshatra-vriksha list | `remedies.md` §5 |

## 5. Aspects, argala, arudhas, karakas

| Item | Default | Alternatives | Engine | Where |
|---|---|---|---|---|
| Argala | full (KOCH): 2/4/11, 5, 8, 7; malefics in the 3rd unobstructable; virodha 12/10/3/9/6/1 | PVR: 2/4/11 + 5; virodha 12/10/3; two or more malefics in the 3rd | `--argala` | `drishti-and-argala.md` §5 |
| Ketu reversal for planets with Ketu | not reversed (KOCH PDF 169) | reversed with him (KOCH's worked chart, PDF 261) | — | §6 there |
| Chara karakas | 8 (with Rahu) | 7 (PK merged into MK; for entities, events, muhurta) | `--karakas` | `karakas-and-arudhas.md` §2 |
| AK raja-yoga verse | AK + PK | "PiK" printed once (KOCH PDF 64, a slip) | — | KOCH PDF 64–66 |
| Arudha in parivartana | one arudha | PVR's extra arudha from the exchanged sign | — | PVR L9 #20 |
| Lordship from the AL | not used; lordship from the Lagna (PVR L12 #14) | "see only lordship of AL" (PVR L22 #24) | — | `karakas-and-arudhas.md` §7 |
| Graha-arudha counting | KOCH (planet → own sign → same again; 1st/7th → 10th) | PVR's exclusive count in the Tendulkar example (equivalent) | — | §8 there |
| Ista-devata, empty 12th | the stronger of the 12th lord and the planets rasi-aspecting the 12th (KOCH) | "the lord" (PVR) | — | `spirituality.md` §3 |
| Planet → deity | PVR / Jaimini / BPHS lists side by side | — | — | `spirituality.md` §3 |
| Drekkana rishis | KOCH Table 2.3 | KOCH's text (PDF 48, 233) | — | `spirituality.md` §3 |

## 6. Dasas

| Item | Default | Alternatives | Engine | Where |
|---|---|---|---|---|
| Vimshottari year | 365.25 days (fits PVR, WEB, NADI, TRIVEDI) | 365.2425, 360 (misses by months), Sun-based | `--year-length` | `vimshottari.md` §4 |
| Vimshottari seed | the Moon | the Lagna (if stronger; mundane), the Sun (conception), utpanna tara | `--seed` | `vimshottari.md` §5 |
| Conditional dashas | read Vimshottari, mention the one that applies | "a complete replacement" (PVR L26) | — | `vimshottari.md` §6 |
| Rasi-dasa year | Sun-based (KOCH Table 6.2 to ±1 day) | 365.25 days (drifts up to 3 days) | `--rasi-year-length` | `rasi-dashas.md` §6 |
| Saturn and Ketu both in a start sign | KOCH PDF 225: forward in an even sign, the default in an odd sign | KOCH PDF 253: the one with more degrees decides | `--sa-ke` | `rasi-dashas.md` §2 |
| Narayana ADs | provisional: KOCH's Drig AD rule | the dasa-pravesha chakra (PVR); Rath's *Narayana Dasa* (missing) | — | `rasi-dashas.md` §3 |
| Rahu and Ketu both relevant (Narayana) | the stronger, by default Rahu | — | — | PVR L32 #23, L36 #1–2 |
| Start of a dasa | — | AHMED: the first 40 days "foundational", no big decisions in the first 21 (a modern custom) | — | AHMED p.253–254 |

## 7. Yogas

| Yoga | Default | Variant | Where |
|---|---|---|---|
| Maha-purusha | own, exaltation **or MT** in a kendra (PVR) | own or exaltation (KOCH); "exalted in kendras" (PVR L14 #16) | `yogas.md` §5 |
| Lakshmi | KOCH (a)–(c) | PVR: LL + 9L together in a kendra aspecting the Lagna; "Ve, Me" | `yogas.md` §4 |
| Brahma | KOCH (a)/(b) | PVR: Jupiter + Saturn | same |
| Kalanidhi | Ju in 2/5 with Ve **and** Me (KOCH) | aspected by Me **or** Ve (PVR) | same |
| Sankha | 5L + 6L with a strong LL (KOCH) | 5L + 6L (PVR) | same |
| Vipareeta raja | dusthana lords in dusthanas, alone or together (PVR, KOCH) | — (PVR adds: fails with a good-house lord, not with a 6–8 link in D-16) | `yogas.md` §3 |
| Neecha-bhanga | PVR's three tests | AHMED's looser test (kendra from Moon/Lagna or benefic aspect) | `yogas.md` §2 |
| Tapasvi | KOCH (mutual aspect / trines; full in D-1 and D-9) | PVR (together, trines or opposite; argala; strongest in 8/12) | `yogas.md` §10 |
| Graha-malika | without the nodes (PVR L6, L7) | with them (PVR L21) — engine `--malika` | `yogas.md` §8 |
| Guru-chandala | adharma (PVR, KOCH) | TRIVEDI: philosophical in Aq/Pi; NADI: "a master of his art" | same |

## 8. Transits and ashtakavarga

| Item | Default | Alternatives | Where |
|---|---|---|---|
| Reference point | the natal Moon (PVR, WEB) | over natal planets and their trines (NADI); from the Lagna and Moon equally for the nodes (TRIVEDI) | `transits.md` §10 |
| Node transits | TRIVEDI (magnify / block) | NADI (relatives' health) | same |
| Jupiter / Saturn "bad" houses from the Moon | PVR's lists | rejected as general rules (NADI p.133) | same |
| SAV threshold | < 25 weak, > 30 good (PVR) | ≥ 25 good for transits (WEB); > 28 for a dasa sign (KOCH); > 30 in the 10th (NADI) | `transits.md` §6 |

## 9. Calendar, remedies, other

| Item | Default | Alternatives | Where |
|---|---|---|---|
| Adhika masa | the intercalary month before the nija month (classical usage; source pending) | PVR L5: nija first, adhika second | `annual-and-mundane.md` §2 |
| Ketu's bija | Sraam Sreem Sraum (AHMED; usual) | Praam Preem Prom (TRIVEDI) | `remedies.md` §2 |
| Mantra counts | as each book says | 108 / 1008 (AHMED); 108 / 117 (TRIVEDI); 18,000 / 17,000 ("Parashara" via TRIVEDI) | same |
| Mars's gem | coral | "pearl" (SVP slide 10, a slip) | `remedies.md` §6 |
| SVP "maturity" row | BPHS's apparent ages, not maturity | — | `grahas-and-signs.md` §2 |

## 10. Book slips (not real disagreements)

PVR: air signs "Ge, Vi, Aq" (for Ge, Li, Aq, L12 #10); upachaya "3, 4, 6, 11" (L19 #20); "Ju-Mo" for Guru-mangala (L21
#36e); the Narayana dual order "7, 1, 3" (L29 #4); "Me dasa 1996–2011" and "Me–Ju 2005 May" (R2); Rath's D-24 "Sa" for Su;
Jupiter's good houses repeating 5; SAV "maximum 64"; "Ar is a male sign" in the D-10 exercise; "always take Ma as AK"
(L17 #5). KOCH: "PiK" for PK (PDF 64); the OCR scramble on PDF 252. TRIVEDI: "18 months" node cycle; "northern
residence" for dakshinayana (p.124); the Ke–Ju AD "11m16d" (OCR); copied chart tables (`worked-examples.md` §8). NADI: Ex 22
year 63 → 53, Ex 30 month 7 → 8; Ex 47 Venus. SUTTON: her 1973 Bharani example; the swapped lords in her p.129 sentence;
Uttara Bhadrapada's star name. WEB: the precession explanation; "Mars ~45 days per sign". PKD: Makara sankranti as the
winter solstice; "16 lunar days = 14 solar days". RS: the swapped combustion tables; the Moon's daily motion in minutes.

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| PVR | Rao, *Lessons on Vedic Astrology* vol. I (the lessons cited above) | `.cache/text/vedic/147066945-Vedic-Astrology.txt` |
| KOCH | Koch, *The Spiritual Dimensions of Vedic Astrology* | `.cache/text/vedic/608985638-Jyotish-the-Spiritual-Dimensions-of-Vedic-Astrology-R-Koch.txt` |
| TRIVEDI | Trivedi, *The Rahu–Ketu Experience* | `.cache/text/vedic/655190687-Astrology-Vedic-Eook-Prash-Trivedi-Rahu-Ketu-Experience.ocr.txt` |
| NADI | Raghuraman, *Vedic Nadi Astrology & Career* | `.cache/text/vedic/487352180-Jyotish-1996-Vedic-Nadi-Astrology-and-Career-pdf.txt` |
| WEB | anonymous web course "Introduction to Indian Vedic astrology" | `.cache/text/vedic/213761546-116416794-Vedic-Astrology.txt` |
| SUTTON | Sutton, *Vedic Astrology: … Indian star sign* | `.cache/text/vedic/753994265-Jyotish-2000-Vedic-astrology.txt` |
| AHMED | Ahmed, *Vedic Astrology Rituals and Remedies* | `.cache/text/vedic/935086186-Jyotish-Sannu-Ahmed-Vedic-Astrology-Rituals-and-Remedies-Kindle.txt` |
| SVI | Sri Vedaang School, *Introduction and Basics* (slides) | `.cache/text/vedic/523927146-Introduction-and-Basics-to-Vedic-Astrology.txt` |
| SVP | Sri Vedaang School, *Planets in Vedic Astrology* (slides) | `.cache/text/vedic/439588598-Vedic-Astrology-Planets.txt` |
| RS | *Unique Meanings of the Rising Signs in Vedic Astrology* (.docx) | `.cache/text/vedic/464492961-Unique-Meanings-of-the-Rising-Signs-in-Vedic-Astrology.txt` |
| PKD | Parama Karuna Devi, *Introduction to Vedic Knowledge* vol. 4, pp.24–25 | `.cache/text/vedic/413453240-Introduction-to-Vedic-Knowledge.txt` |
