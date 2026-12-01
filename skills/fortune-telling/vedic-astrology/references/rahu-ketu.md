# Rahu and Ketu: dignities, aspects, maturity, dispositors, the nodal axis, Kala-sarpa, dashas (Trivedi and the others)

**Use this file when** a reading turns on the lunar nodes: their dignity (every source differs), their aspects, their
nakshatras and navamsa, when they "mature", what their dispositors show, the meaning of the Rahu–Ketu axis by sign and
house, Kala-sarpa and its variants, Shakti yoga and Guru-chandala, or how to read a Rahu or Ketu mahadasa. Their transits
and returns are in `transits.md` §7; their remedies in `remedies.md` §3.

Contents: §1 dignity and friendship · §2 aspects · §3 nakshatras and navamsa · §4 motion, time, maturity · §5 Kala-sarpa
and other node yogas · §6 Rahu and Ketu dashas · §7 the karmic control planets · §8 the axis by sign and house ·
§9 synastry, family, mundane · §10 significations in the other works.

Main source: Prash Trivedi, *The Rahu–Ketu Experience* (Sagar, 2002; foreword by David Frawley) — TRIVEDI, cited by PDF
page of the Vision OCR (printed = PDF − 22). Rahu = the future, desire, expansion, "maya"; Ketu = the past, completion,
liberation, past-life talent (TRIVEDI ch.3). Trivedi uses Uranus, Neptune and Pluto alongside the nodes; that part is his
modern addition and is left out. Other tags as in `../GUIDE.md` §12.

## 1. Dignity and friendship

### 1.1 Dignities — every source differs

| Scheme (engine option) | Rahu own | Rahu exalted / debilitated | Rahu MT | Ketu own | Ketu exalted / debilitated | Ketu MT | Source |
|---|---|---|---|---|---|---|---|
| **`pvr` (default)** | Aq | Ge / Sg | Vi | Sc | Sg / Ge | Pi | PVR L3 #11, PDF 14 (= SVP "Table 6", the layout of PVR's *Integrated Approach*) |
| `trivedi` | Aq (with Saturn, "the view of Sage Parashara"), also Vi ("some wise men") | Ge / Sg (his preference) | **Sc** | Sc (with Mars), also Pi | Sg / Ge | **Ar** | TRIVEDI p.73–78, 116–121 |
| `web` | **Pi** | Ge / Sg | **Ta** | **Vi** | Sg / Ge | **Sc** | WEB p.20 ("later authors") |
| Trivedi's report of Parashara | Aq | **Sc** / Ta (others Ta / Sc) | **Ge** | Sc | other views: Ar, Ge, Vi, Sc, Pi | **Sg** | TRIVEDI p.73–78 |
| SVP second slide; RS | — | **Ta / Sc** (RS: deep exaltation 20° Ta) | — | — | **Sc / Ta** (RS: 20° Sc) | — | SVP slides 56–57; RS images 55–56 |
| KOCH | — | Ge / Sg for **phalita** (result) dasas; **Ta / Sc for ayur** (longevity) dasas | Vi ("moolatrikona", PDF 188) | — | Sg / Ge (phalita); Sc / Ta (ayur) | — | KOCH PDF 188, 227, 252 |

Default `--node-dignity pvr` (it is also KOCH's for phalita dasas, and the period lengths of `rasi-dashas.md` §3 use
Ge/Sg). Say which scheme a dignity statement uses when it matters. Raghuraman lists the nodes in his friendship table but
gives no node dignities (NADI p.14–15).

### 1.2 Friendship

| Source | Rahu friends / neutral / enemies | Ketu friends / neutral / enemies |
|---|---|---|
| PVR L4 #3 (PDF 15) (default) | as Saturn: friends Me, Ve; neutral Ju; enemies Su, Mo, Ma; Ra, Ke and Sa friends | the same |
| TRIVEDI p.73–78, 116–121 | Sa, Me, Ve / Ma, Ju / Su, Mo (more hostile to the Sun) | Ma, Ju / Sa, Me, Ve / Su, Mo (more hostile to the Moon) |
| SUTTON p.129 | Me, Ve, Sa / Ma / Su, Mo, Ju (both nodes) | the same |
| NADI p.14–15 | Jupiter counts both nodes as friends; Mars counts Ketu a friend and Rahu an enemy; Mercury counts Rahu a friend and Ketu an enemy | — |

### 1.3 Good signs, strong degrees, yogakaraka lagnas (TRIVEDI)

- Rahu strong in Ge, Vi, Sc, Aq; "Parashara's dictum: functions well in Cn, Vi, Sc, Sg" (p.78); ch.9 list: Cn, Vi, Sc, Sg,
  Aq, Pi. Ketu strong in Ar, Sc, Sg, Pi; sometimes Le with Jupiter's aspect (p.121); ch.9 list: Ar, Le, Sc, Sg, Pi.
- **Strongest degrees** (the navamsa in an own/exaltation/MT sign; p.75–78, 118–121, method p.145; bold = strongest):
  Rahu in Aq 3°20′–6°40′, **16°40′–20°**, 26°40′–30°; in Vi 0°–3°20′, **16°40′–20°**, 26°40′–30°; in Ge 3°20′–6°40′,
  **13°20′–16°40′**, 26°40′–30°; in Sc **6°40′–10°**, 16°40′–20°, 26°40′–30°. Ketu in Sc **16°40′–20°**, 20°–23°20′; in Pi
  13°20′–16°40′, **16°40′–20°**, 26°40′–30°; in Sg **0°–3°20′**, 23°20′–26°40′, 26°40′–30°; in Ar **0°–3°20′**,
  23°20′–26°40′, 26°40′–30°.
- **Natural benefic / yogakaraka for lagnas**: Rahu for Ta, Ge, Li, Aq (Aquarius rising: Rahu in 1/5/9/10); Ketu for
  Cn, Sc, Aq, Pi in ch.3 (p.118), Cn, Sc, Pi in ch.9 and ch.15 (default the latter).

## 2. Aspects

The four options (KOCH 5/7/9/12 for Rahu and none for Ketu — default; PVR 2/5/9; TRIVEDI trines both ways for both nodes;
NADI the 7th only) are tabled in `drishti-and-argala.md` §2. TRIVEDI (p.78–79, 121–122): conjunction and trines are what
matter; whole sign, no orb needed, but within 5° = full effect; Rahu in the 10th influences only the 10th, 2nd and 6th;
proximity to the ascendant, MC, house midpoints or a luminary strengthens a node.

## 3. Nakshatras and navamsa (TRIVEDI ch.4, p.129–146)

- Ketu's nakshatras Ashwini, Magha, Mula; Rahu's Ardra, Swati, Shatabhisha; planets in them and a node in a planet's
  nakshatra: `nakshatras.md` §7.
- **A node's importance in D-9** rises with each of: (1) with the atmakaraka; (2) with a luminary; (3) with a planet in
  its own or exaltation sign; (4) with the D-9 lagna lord or the lord of the Moon's nakshatra; (5) in D-9 house 1 or 10;
  (6) vargottama or in an own/MT/exaltation sign. Two or more = the node is "paramount"; three = influence "boosted by a
  factor of three" (p.145–146).

## 4. Motion, time, maturity

- Always retrograde ("permanent retrogression works"), "speed 3′ to 11′ per day" (p.79). The cycle is ~18.6 years
  (~18 months per sign); Trivedi's "one round in around 18 months" (p.79, 122, 227) is a slip.
- **Vehicles**: Rahu a lion (lazy, then a sudden pounce; results in a series of events), Lal Kitab an elephant (slow,
  persistent); Ketu a vulture, also a snake (a single sudden strike), Lal Kitab a dog. Distances: Rahu 20 yojanas, Ketu 7
  (p.79–81, 122–124).
- **Time** (p.82–83, 124–125): Rahu with Saturn = peak winter; Ketu with Sun and Mars = peak summer; malefics incl. the
  nodes stronger in **dakshinayana** (tropical 21 Jun – 22 Dec; p.124 mislabels it "northern residence"); strong on days
  the Moon is in their own nakshatras; tithi Rahu ashtami (also panchami), Ketu chaturthi; Ketu strong in krishna paksha;
  weekdays (his view) Rahu Wednesday and Saturday (Wednesday stronger), Ketu Tuesday and Thursday (Thursday stronger);
  hours Rahu sunset and after, Ketu pre-dawn (brahma muhurta) and sunrise.
- **Maturity ages: Rahu 42 ("Rahu-time" 42–47), Ketu 47 ("Ketu-time" 47–54)**; a change "surely takes place" in the 42nd
  year (p.83, 125). The usual Parashari maturity list (Jupiter 16, Sun 22, Moon 24, Venus 25, Mars 28, Mercury 32, Saturn
  36, Rahu 42, Ketu 48) gives Ketu **48** — that list is not in the library (named in the Trivedi extraction); default
  Trivedi's 42/47 for the nodes, mention 48.
- Kala-sarpa breaks: KOCH 45/46, PVR ~40 (§5). Rahu returns 19, 38, 57 … (`transits.md` §7).

## 5. Kala-sarpa and the other node yogas

| Definition | What counts | Source |
|---|---|---|
| **KOCH (default)** | all planets within the Ra–Ke axis; **moving toward Rahu = Kala-sarpa, toward Ketu = Kala-amrita**; the Lagna outside the axis reduces it; broken if a planet conjoins Rahu or Ketu (a broken Kala-sarpa operates to 45, Kala-amrita to 46); **Maha-padma** = Jupiter alone with Ketu breaking Kala-amrita → spiritual acceleration from 46 | KOCH PDF 196–197 |
| PVR | "Ra starting – then all planets and Ke ending = Kala Amrita; Ke first, all planets and Ra last = Kala Sarpa" (direction of counting not stated); some include the Lagna; until about 40, then a breaking event; when present other yogas may not function | PVR L21 #25, L40 #26 (PDF 54, 100) |
| TRIVEDI | all seven planets between the nodes (not the outer planets), **either direction and either half**; with Rahu drawn as North, the **Eastern half** (Rahu → Ketu through the east) holds solar-natured planets: harsh, lacking gentleness (Goebbels: Ketu Cn 2nd, Rahu Cp 8th); the **Western half** lunar-natured: soft, moody, a weak Sun (Nehru: Rahu Ge 12th, Ketu Sg 6th); the houses of the nodes dominate the life; it limits free will in life direction, not a high position | TRIVEDI p.211–214 |
| NADI | **apoorna kala-sarpa**: Jupiter the only planet outside the axis — pulled between profession and the spiritual; the planet outside keeps guiding; if the axis runs Ketu→Rahu, balance after ~30 | NADI p.78, 111 |
| AHMED | "Kala Sarpa Shanti" as a remedy without defining the yoga | AHMED (remedies) |

The engine names the yoga by KOCH's rule (and the Maha-padma break); give PVR's naming when the user follows it (the
names swap under PVR's reading depending on the counting direction).

- **Shakti yoga** (Jaimini, TRIVEDI p.205–207): the Moon and Rahu (1) together in the 5th or 9th, or (2) one there and the
  other aspecting it by Jaimini rasi drishti, or (3) both aspecting the 5th or 9th; from the Lagna, Moon or Sun (the
  strongest of the three). Great power from past merit, "usually used to destroy the significations of the planet placed
  in that 5th/9th or conjunct Rahu/Moon" (Hitler: Jupiter destroyed; Ramakrishna: Saturn; Einstein from the Sun).
- **Guru-chandala** (node conjunct Jupiter): `yogas.md` §8 (KOCH, PVR, TRIVEDI p.208, NADI).
- **Chaya-graha raja yoga**: `yogas.md` §2. **Eclipses**: `transits.md` §8.
- Lal Kitab equivalences (TRIVEDI p.56, 103): Jupiter + Venus conjunct "act as Rahu"; Mars + Saturn conjunct "act as Ketu".

## 6. Rahu and Ketu dashas

AD lengths: `vimshottari.md` §3 (= TRIVEDI p.216, 222).

**Rahu MD (18 years; TRIVEDI p.216–221).** Transformation and lethargy at the start (Ra–Ra, the first ~2 years; the first
6 months hardest; the first two years forecast the 18); a foreign element enters, consummated in Ra–Sa; obsessive desires,
intoxication; fame and fortune possible, best in **Ra–Ju, Ra–Sa, Ra–Me, Ra–Ve** (Mercury and Venus friends), Ra–Mo if the
Moon is strong; sub-lords in 6/8/12 from Rahu (or ruling them) = struggle, in 2/7 from Rahu = gains but danger of accident
or death "if other factors point the same way"; the dispositor in trine to Rahu = good, in 6/8/12 = upheaval; Rahu strong
in 3/6/11 and near the ascendant/MC; the nakshatra lord and planets in Rahu's nakshatras colour it; prominence when joined
to the lagna/5th/9th/10th lords, the atmakaraka, luminaries, dignified planets or the Moon-nakshatra lord; a natural
benefic for Ta, Ge, Li, Aq lagnas; disappointment from Ra–Su onward unless Sun, Moon and Mars are in trine to Rahu; "6
years building, 6 enjoying, 6 folding"; **Ra–Ke = minimum free will, karmic retribution, lie low**.

**Ketu MD (7 years; TRIVEDI p.222–227).** A sudden end of the Mercury-period affairs; Ke–Ke the most Ketu-controlled; an
unpleasant start, then past-life talents; the first 6 months forecast the 7 years; an occult element; not for new
ventures or material gain (except Ketu strong in 3/6/11 → windfalls, lotteries, hidden treasure); best in **Ke–Ma,
Ke–Ju**, Ke–Su if the Sun is strong; 2/7 from Ketu = gains but danger; the same dispositor / house / sign / nakshatra /
association rules; a natural benefic for Cn, Sc, Pi lagnas; the **second half better than the first** ("the snake's
poison is in its head"); "in many cases a death-inflicting period if other factors point the same way"; **Ke–Ra =
minimum free will**.

Other books:
- PVR: in Rahu MDs read the arudhas even at MD level (Rahu = maya) (L10 #43).
- KOCH (Drig dasa, PDF 229–232): Rahu dasas distract unless Rahu is the AK or aspected by a strong Jupiter, in the 7th/12th
  from the AK, the 2nd/4th/7th from the AL, or in the 5th/9th in raja yoga with kendra lords; Ketu's dasas bring spiritual
  events. A Drig-dasa sign containing or aspected by Ketu → spiritual awakening (PVR L44 Q6).
- NADI Ex 13/55: Rahu dasa Saturn bhukti "since 1993"; married 1994 when Jupiter transited natal Mars (p.64, 139).

## 7. The karmic control planets (TRIVEDI p.56, 103)

Trivedi's coinage: **the dispositor of Rahu** = the "karmic distribution control planet" — the house it occupies is where
the native spends his energy and usually has luck; **the dispositor of Ketu** = the "karmic suction / inlet control
planet" — the talents brought in. A strong mutual relation between the two dispositors = a "fated" life.

## 8. The nodal axis by sign and house

- **By sign** (TRIVEDI ch.11, p.244–275; one section per axis, named by Ketu's sign): Ketu's sign = the past-life domain and
  natural talent, Rahu's sign = what must be developed. Examples: Ketu Ar / Rahu Li — a past life of martial self-focus,
  explosive but friendly (p.244); Ketu Ta — a struggle for security in the first half of life, "try twice" (p.246); Ketu
  Cn — deprivation in home/mother matters, the second half better (p.251); Ketu Pi / Rahu Vi — a past life of luxury or
  isolation, extremes (p.273).
- **By house** (ch.12, p.276–375; both orientations of each axis, with example charts):

| Axis | Reading |
|---|---|
| Rahu 1 / Ketu 7 | good for projecting the personality; unusual appearance if Rahu is close to the ascendant degree (p.277) |
| Ketu 1 / Rahu 7 | worldly-wise; social standing in the 7th-house period "24–42 years" (p.284) |
| Rahu 2 / Ketu 8 | resource management, endless desires (p.292) |
| Ketu 2 / Rahu 8 | long life "as per Vedic dictums", money peculiarities, worst for speculation (p.297) |
| Rahu 3 / Ketu 9 | auspicious, upachaya (p.306) |
| Ketu 3 / Rahu 9 | fortune via foreigners (p.315) |
| Rahu 4 / Ketu 10 | contentment, attachment to the mother (p.327) |
| Ketu 4 / Rahu 10 | extremes, a difficult childhood (3–14 years) (p.334) |
| Rahu 5 / Ketu 11 | the best and worst people, abundant mental energy (p.343) |
| Ketu 5 / Rahu 11 | breaks in education, a phoenix (p.350) |
| Rahu 6 / Ketu 12 and Ketu 6 / Rahu 12 | "insanity and genius … paranoia and self-discovery", fated (p.367) |

  Ketu in the 8th "not good for male progeny" (B. V. Raman, quoted p.295); Ketu in Taurus unaspected by Jupiter "doesn't
  augur well for male progeny" (on Krishna, p.291). PVR: Ra in the 2nd = death by poison (L40 #22); Ke in the 8th =
  undiagnosable disease (L40 #10); Ra in the 8th = shocks, bad health (L10 #41); Ke in the 12th with no malefic aspect =
  moksha (L15 #40).

## 9. Synastry, family, mundane (TRIVEDI ch.10, 13, 14)

- **Synastry** (p.235–243): conjunctions of one person's node with the other's planets (same sign; 5° = strong). The Rahu
  person benefits from the planet person in that planet's matters and gives them direction; Rahu falling in a house of the
  other = luck in that house; contacts to the ascendant/MC matter most. Ketu contacts = past-life ties.
- **Genetics** (p.376–385): the nodes = the grandparents. As printed Rahu = paternal grandfather and maternal grandmother,
  Ketu = "maternal grandmother and paternal grandfather" (p.376, a duplication; his Lal Kitab remedies on p.401/407 imply
  Ketu = paternal grandmother and maternal grandfather); he also quotes Parashara: Jupiter = paternal grandfather, Ketu the
  other three. B. V. Raman and his grandfather B. Suryanarain Rao share Rahu in Pisces (p.377). KOCH: Rahu grandfather, Ketu
  grandmother (PDF 40); RS: Rahu maternal relations, Ketu paternal.
- **Mundane** (p.386–394): Ketu with Mars, Saturn and Pluto (Ketu in Scorpio or a fire sign, unaspected by Jupiter)
  triggers collective catastrophe; "Rahu a peacemaker, Ketu a war-monger" (p.389); charts of WW1, WW2, Hiroshima, the USA,
  Hirohito, the 2001 solstice eclipse (`worked-examples.md` §8).

## 10. Significations in the other works

| Source | Rahu | Ketu |
|---|---|---|
| PVR | foreign, terrorists (naisargika, L15 #9); research, electronics, high tech, photography / illusion, diplomacy, foreign (professions, L26–L41); primary karaka of foreign residence (L13, L20, L24); Durga as Ista-devata | foreign, terrorists; software, small machines, religion, ascetics; Ganesha; no guna (L2) |
| KOCH | desire, compulsion, incomplete karma, grandfather; the AK can be Rahu (many gurus) — suffers deception, be pure (PDF 58–59) | moksha, grandmother; never AK |
| NADI p.13–14 | grandfather, Muslims, deviance, uniqueness / independence, **shady but mammoth transactions, masking** | **law, lawyers**, religion, renunciation, Christianity, **thread**, obstructions, clandestine activity |
| WEB p.5–7 | foreigners, foreign travel, technical trades, gambling, the underworld; gomedh; ~1½ years per sign | grandparents, technical trades, spirituality, electronics; cat's eye |
| RS career list | software and IT, telecommunication, foreign connections | hardware, computer peripherals, the power sector |
| SUTTON p.13–15 | "chayya graha"; how past-life karma plays into the present and future | past-life karma; "born to the Jaimini family" (Mimamsa), moksha-karaka |

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| TRIVEDI | Prash Trivedi, *The Rahu–Ketu Experience* (2002): ch.3 p.56, 73–83, 103, 116–125; ch.4 p.129–146; ch.7–8 p.180–214; ch.9 p.215–234; ch.10–14 p.235–394; p.414 | `.cache/text/vedic/655190687-Astrology-Vedic-Eook-Prash-Trivedi-Rahu-Ketu-Experience.ocr.txt` (also the PaddleOCR twin `655190687-Astrology-Vedic-Eook-Prash-Trivedi-Rahu-Ketu-Experience.md.txt`) |
| PVR | Rao, *Lessons* vol. I: L2; L3 #11 (PDF 14); L4 #3 (15); L10 #41, #43; L13; L15 #9, #40; L20; L21 #25 (54); L24; L26–L41; L40 #10, #22, #26 (100); L44 Q6 | `.cache/text/vedic/147066945-Vedic-Astrology.txt` |
| KOCH | Koch, *The Spiritual Dimensions*: PDF 40, 58–59, 188, 196–197, 227–232, 252 | `.cache/text/vedic/608985638-Jyotish-the-Spiritual-Dimensions-of-Vedic-Astrology-R-Koch.txt` |
| NADI | Raghuraman, *Vedic Nadi Astrology & Career*: p.13–15, 64, 78, 111, 139 | `.cache/text/vedic/487352180-Jyotish-1996-Vedic-Nadi-Astrology-and-Career-pdf.txt` |
| WEB | anonymous web course: p.5–7, 20 | `.cache/text/vedic/213761546-116416794-Vedic-Astrology.txt` |
| SUTTON | Sutton, *Vedic Astrology: … Indian star sign*: p.13–15, 129 | `.cache/text/vedic/753994265-Jyotish-2000-Vedic-astrology.txt` |
| SVP | Sri Vedaang School, *Planets in Vedic Astrology*: "Table 6", slides 56–57 | `.cache/text/vedic/439588598-Vedic-Astrology-Planets.txt` |
| RS | *Unique Meanings of the Rising Signs* (.docx): images 55–56, "Significations of Planets", career list | `.cache/text/vedic/464492961-Unique-Meanings-of-the-Rising-Signs-in-Vedic-Astrology.txt` |
| AHMED | Ahmed, *Vedic Astrology Rituals and Remedies*: Kala Sarpa Shanti (remedies chapters) | `.cache/text/vedic/935086186-Jyotish-Sannu-Ahmed-Vedic-Astrology-Rituals-and-Remedies-Kindle.txt` |
