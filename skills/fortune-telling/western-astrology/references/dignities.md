# Essential & Accidental Dignities, Sect, Reception, Planetary Condition

> **Use this file when** you need to judge how well a planet can deliver its significations: rulership tables
> (domicile, exaltation, triplicity, terms/bounds, faces), point scoring (Lilly), almutens, reception,
> combustion/cazimi, Moon under the bonds, sect/hayz (per-planet effects, dustoria, almugea), joys, speed/stations,
> oriental/occidental, alternative scoring tables (Lilly vs Avelar vs Obert), and Hellenistic bonification/maltreatment. Tables here are the reference the engine is checked against. Tropical zodiac only.
> For lots see `lots.md`; for the overall Hellenistic workflow see `hellenistic-traditional.md`; for timing see `time-lords.md`.

## Contents
1. Conventions & degree counting (read first)
2. Domicile, detriment, exaltation (with degrees), fall
3. Triplicity rulers — Dorothean vs Ptolemy/Lilly
4. Terms / bounds — Egyptian (Hellenistic) and Ptolemaic (Lilly); variants
5. Faces / decans (Chaldean order)
6. Peregrine
7. Point scoring — Lilly's essential and accidental tables; Avelar and Obert alternatives (7d)
8. Almuten (of a degree, of a set of points, of the figure)
9. Reception and mutual reception
10. The Sun: under the beams, combustion, cazimi (with source variants); Moon under the bonds
11. Sect: day/night charts, sect of planets, hayz, halb, sect-rejoicing, per-planet effects, dustoria/almugea
12. Planetary joys (houses and signs)
13. Speed, direction, stations
14. Oriental/occidental, morning/evening star, phasis
15. Bonification & maltreatment (George AATP1)
16. Why exaltation? Why these triplicity lords? (Premier État articles)
17. Worked procedure: assessing a planet's overall condition
18. Traditional vs modern weighting; pitfalls
19. Sources

---

## 1. Conventions & degree counting

- **Seven traditional planets only** carry essential dignities: Sun, Moon, Mercury, Venus, Mars, Jupiter, Saturn.
  Modern rulers (Uranus–Aquarius, Neptune–Pisces, Pluto–Scorpio) are a **[Mod]** overlay; they have no
  exaltation/triplicity/term/face in the traditional system and receive no points.
- **Degree convention (engine):** a body at longitude-in-sign `d` (0 ≤ d < 30) is in a term whose table end value `E`
  satisfies `start ≤ d < E`. "Jupiter 0–6 Aries" means 0°00′00″ up to 5°59′59″; 6°00′ Aries belongs to the next term.
- **Ordinal trap (George AATP1):** ancient texts count degrees ordinally (the "1st degree" = 0°00′–0°59′). George
  writes bounds as "Jupiter 1–6°, Venus 7–12°…" meaning ordinal degrees; 6°03′ Aries = "7th degree" = Venus. The two
  notations describe the same boundaries. Off-by-one errors are the commonest table bug.
- Faces are 10° each: 0–10, 10–20, 20–30 (same `start ≤ d < end` rule).
- Glyph-free names are used in tables so they can be machine-checked.

---

## 2. Domicile, detriment, exaltation, fall

Cross-checked: Lilly CA (ch. on planets + table "according to Ptolemy"), Valens Anthology III.4 (exaltation degrees),
Dorotheus (via Premier État quote of Dykes' translation), George AATP1 sign tables, Avelar & Ribeiro.

| Sign | Domicile (Lilly D/N) | Detriment | Exaltation (degree) | Fall (degree) |
|---|---|---|---|---|
| Aries | Mars (day house) | Venus | Sun 19° | Saturn 21° |
| Taurus | Venus (night house) | Mars | Moon 3° | — |
| Gemini | Mercury (day house) | Jupiter | — (N. Node 3°, medieval/Lilly) | — (S. Node) |
| Cancer | Moon | Saturn | Jupiter 15° | Mars 28° |
| Leo | Sun | Saturn | — | — |
| Virgo | Mercury (night house) | Jupiter | Mercury 15° | Venus 27° |
| Libra | Venus (day house) | Mars | Saturn 21° | Sun 19° |
| Scorpio | Mars (night house) | Venus | — | Moon 3° |
| Sagittarius | Jupiter (day house) | Mercury | — (S. Node 3°, medieval/Lilly) | — (N. Node) |
| Capricorn | Saturn (night house) | Moon | Mars 28° | Jupiter 15° |
| Aquarius | Saturn (day house) | Sun | — | — |
| Pisces | Jupiter (night house) | Mercury | Venus 27° | Mercury 15° |

Notes and disagreements:
- **Saturn's exaltation degree:** 21° Libra in Valens III.4, Dorotheus (Dykes trans.), Lilly. George AATP1's sign
  tables print "Saturn (20°)" — probably the ordinal/cardinal conversion (21st degree = 20°xx′). Use **21° Libra**.
- **Exaltation is a whole-sign dignity** for scoring: Lilly gives the 4 points anywhere in the sign "whether he be
  near the very degree… or not". The exact degree matters for some techniques (e.g., Lot of Exaltation; "degree of
  maximal exaltation").
- **Nodes:** Lilly lists North Node exalted 3° Gemini (South Node 3° Sagittarius). Ptolemy and the Hellenistic
  authors give the nodes no exaltation. Nodes receive no points in any scoring table.
- **Day/night houses (Lilly):** the masculine sign of each planet is its day house, the feminine its night house
  (Saturn: Aquarius day / Capricorn night; Jupiter: Sagittarius / Pisces; Mars: Aries / Scorpio; Venus: Libra / Taurus;
  Mercury: Gemini / Virgo). Rarely used in scoring; occasionally used in horary nuance.
- **Mercury** is both domicile and exaltation lord of Virgo (unique overlap). Fall of Venus (Virgo) and Mercury's
  exaltation coincide; Pisces is both detriment and fall of Mercury.
- Fall = sign opposite exaltation; detriment = sign opposite domicile (Lilly, Avelar).
- **[Mod]** proposals for outer-planet exaltations (e.g., Uranus in Scorpio, Neptune in Leo or Cancer, Pluto in
  Aries/Leo) have no consensus and no traditional standing. Do not score them.

---

## 3. Triplicity rulers

### 3a. Dorothean scheme (Hellenistic & most medieval; used by George, Brennan, Avelar, Crane, Obert)
Source: Dorotheus Carmen I.1 (as quoted by Premier État from Dykes' translation), Valens II.1, George AATP1, Brennan HA.

| Triplicity | Signs | Day ruler | Night ruler | Participating (cooperating) |
|---|---|---|---|---|
| Fire | Aries, Leo, Sagittarius | Sun | Jupiter | Saturn |
| Earth | Taurus, Virgo, Capricorn | Venus | Moon | Mars |
| Air | Gemini, Libra, Aquarius | Saturn | Mercury | Jupiter |
| Water | Cancer, Scorpio, Pisces | Venus | Mars | Moon |

- **Order by sect** (Dorotheus I.1): by day the day ruler is *first*, night ruler *second*; by night the night ruler is
  first, day ruler second; participating ruler always third. E.g., Fire by night: Jupiter, Sun, Saturn.
- Dorotheus adds that in Virgo Mercury also has a share of the earth triplicity (Premier État, quoting Dykes).
- Simei ("The Truth About Triplicities") notes Dorotheus put **Saturn** (not Mars) as third ruler of fire; Ptolemy used
  Mars there only for winds/geography.

### 3b. Ptolemy as tabulated by Lilly (used in Lilly-style horary and Lilly scoring; Frawley follows it)
Source: Lilly CA "Table of Essential Dignities… according to Ptolomy" text; Frawley HT table (day/night columns).

| Triplicity | Day ruler | Night ruler |
|---|---|---|
| Fire | Sun | Jupiter |
| Earth | Venus | Moon |
| Air | Saturn | Mercury |
| Water | **Mars** | **Mars** |

- Lilly states that "according to Ptolemy and Naibod" Mars rules the water triplicity both day and night.
- **Disagreement:** Ptolemy's own text (Tetrabiblos I.18, as summarised by Simei) makes Mars the lord of water but with
  the Moon (night) and Venus (day) as co-rulers; Lilly dropped them. Simei calls this a loss rather than Ptolemy's intent.
  Lilly's other tables (Venus "governeth the earthly triplicity by day") are consistent with 3b.
- **Consequence for scoring:** with 3b a Venus in Cancer by day gets **no** triplicity points; with 3a she gets 3.

### 3c. How scoring programs apply triplicity (choose explicitly — engine option)

| Option | Who gets the 3 points | Source/usage |
|---|---|---|
| Lilly | Only the ruler for the chart's sect in scheme 3b | Lilly CA table + examples ("Venus in Aries, Sun in Taurus… reception by triplicity if by day") |
| Dorothean-by-sect | Day or night ruler per chart sect; participating ruler optionally | Many Hellenistic revivalists |
| Avelar & Ribeiro | **Any** of the three Dorothean rulers, regardless of sect (e.g., Mars in Virgo scores 3 as participating; Jupiter in Gemini scores 3 as participating) | Avelar worked examples (Nietzsche) |
| Price | 3 points to **each** of the three Dorothean lords; sect only reverses their order | G. W. Price essay pp.8–9 |
| Obert "Cheate Sheete" | **2** points to each of the three Dorothean lords (term raised to 3) | Obert UD p.129 (§7d) |

State which option you used when quoting a score. The all-three options are not idiosyncratic: Birchfield ("The
Triplicities of the Planets" pp.5–12) argues from Dorotheus I.1 and his examples, Valens II.1 and II.22, Māshā'allāh
and Bonatti that **all three lords have dignity whatever the sect**; sect sets only their order (which lord governs
which part of life). Lilly's "sect ruler only" is the later Ptolemaic narrowing.

### 3d. Triplicity lords in interpretation (Hellenistic)
The triplicity lords **of the sect light** describe the overall foundation, prosperity and eminence of the life
(Dorotheus I.24; Valens II.1-2; Brennan HA ch. 15; George AATP2 ch. 89). First lord = first part of life,
second lord = second part, participating lord co-operates throughout. Details in `hellenistic-traditional.md` §7.
- **Correction — only two periods:** the popular "third lord = last third of life" rule comes from an error in the
  al-Tabari Arabic *Carmen* (II.3, 22). Hephaistio II.21 and Sahl (*Nativities* 7.1, 17) show only two lords mark
  periods (Dykes, *Carmen* intro p.47, n.43–44). Web triplicity texts repeat the three-period version; flag it if a
  user quotes it. (Bonatti's three 30-year thirds from the *Ascendant's* triplicity lords are a separate medieval
  scheme — `hellenistic-traditional.md` §7.)
- **"Presence" (Dykes, *Carmen* intro pp.46–47):** good triplicity lords of a significator show that the person or
  topic is present in the life and supported; bad ones show absence or lack of support. Ascendant's lords →
  upbringing; Jupiter's → children; Venus' → marriage; Mars' → siblings; the Sun's (and probably Moon's) → having the
  father (mother) in one's life. Dorotheus also wants the lords to **see** what they support: Fortune's triplicity
  lords should aspect the Lot (or assets are squandered); Venus' lords should aspect Venus and the MC (capacity for
  pleasure); the sect light's lords should see the Moon, Ascendant or the light itself. Read absence as "less
  support", never as a prediction of loss.
- **Terms vs triplicities by function (Bonatti Tr. 2 pt 2 ch. 36, via Birchfield pp.2–3):** term lords are preferred
  "in direction" (they distribute the years, as in circumambulation through the bounds); triplicity lords "in
  nutrition" (they sustain a signification over periods of life).

---

## 4. Terms / bounds

Each sign is split into five unequal segments ruled by the five non-luminary planets. Sun and Moon have no terms.
A planet in its own term has "autonomy" (George AATP1); bound lord colours the planet's expression (benefic bound lords
help, malefic bound lords hinder — Valens' delineations of each bound; George ch. 16).

### 4a. Egyptian terms (Dorotheus, Valens, Paulus, Firmicus; default in Hellenistic & most medieval work)
Verified against: George AATP1 per-sign tables (Teucer/Valens), Obert *Using Dignities* table "Bounds according to
Dorotheus", Avelar (worked examples consistent), Valens I.3 quote for Aries (Obert). Each cell = **end degree**
(exclusive) of that planet's term. Per-planet totals = greater years: Saturn 57, Jupiter 79, Mars 66, Venus 82,
Mercury 76 (sum 360) — checked.

| Sign | 1st | 2nd | 3rd | 4th | 5th |
|---|---|---|---|---|---|
| Aries | Jupiter 6 | Venus 12 | Mercury 20 | Mars 25 | Saturn 30 |
| Taurus | Venus 8 | Mercury 14 | Jupiter 22 | Saturn 27 | Mars 30 |
| Gemini | Mercury 6 | Jupiter 12 | Venus 17 | Mars 24 | Saturn 30 |
| Cancer | Mars 7 | Venus 13 | Mercury 19 | Jupiter 26 | Saturn 30 |
| Leo | Jupiter 6 | Venus 11 | Saturn 18 | Mercury 24 | Mars 30 |
| Virgo | Mercury 7 | Venus 17 | Jupiter 21 | Mars 28 | Saturn 30 |
| Libra | Saturn 6 | Mercury 14 | Jupiter 21 | Venus 28 | Mars 30 |
| Scorpio | Mars 7 | Venus 11 | Mercury 19 | Jupiter 24 | Saturn 30 |
| Sagittarius | Jupiter 12 | Venus 17 | Mercury 21 | Saturn 26 | Mars 30 |
| Capricorn | Mercury 7 | Jupiter 14 | Venus 22 | Saturn 26 | Mars 30 |
| Aquarius | Mercury 7 | Venus 13 | Jupiter 20 | Mars 25 | Saturn 30 |
| Pisces | Venus 12 | Jupiter 16 | Mercury 19 | Mars 28 | Saturn 30 |

OCR typos seen in the local George text (do not propagate): Taurus "Jupiter 13–22" should be 15–22; Gemini
"Saturn 23–30" should be 25–30.

### 4b. Ptolemaic terms as printed by Lilly (Christian Astrology; used by Lilly, Frawley, most Renaissance/horary)
Verified against: Obert *Using Dignities* table "Bounds according to Ptolemy" (image checked), Frawley HT Table of
Dignities (Aries–Scorpio rows legible, all match), the *Essential Dignity* article table (matches except Aquarius,
below), and Lilly's own worked examples (Saturn in 27–28 Aries "in his own term"; Venus 24 Aries in Mars' term,
Mars 16 Gemini in Venus' term). Totals: Saturn 57, Jupiter 80, Mars 65, Venus 82, Mercury 76 (Ptolemy's set does
**not** reproduce the greater years exactly).

| Sign | 1st | 2nd | 3rd | 4th | 5th |
|---|---|---|---|---|---|
| Aries | Jupiter 6 | Venus 14 | Mercury 21 | Mars 26 | Saturn 30 |
| Taurus | Venus 8 | Mercury 15 | Jupiter 22 | Saturn 26 | Mars 30 |
| Gemini | Mercury 7 | Jupiter 14 | Venus 21 | Saturn 25 | Mars 30 |
| Cancer | Mars 6 | Jupiter 13 | Mercury 20 | Venus 27 | Saturn 30 |
| Leo | Saturn 6 | Mercury 13 | Venus 19 | Jupiter 25 | Mars 30 |
| Virgo | Mercury 7 | Venus 13 | Jupiter 18 | Saturn 24 | Mars 30 |
| Libra | Saturn 6 | Venus 11 | Jupiter 19 | Mercury 24 | Mars 30 |
| Scorpio | Mars 6 | Jupiter 14 | Venus 21 | Mercury 27 | Saturn 30 |
| Sagittarius | Jupiter 8 | Venus 14 | Mercury 19 | Saturn 25 | Mars 30 |
| Capricorn | Venus 6 | Mercury 12 | Jupiter 19 | Mars 25 | Saturn 30 |
| Aquarius | Saturn 6 | Mercury 12 | Venus 20 | Jupiter 25 | Mars 30 |
| Pisces | Venus 8 | Jupiter 14 | Mercury 20 | Mars 26 | Saturn 30 |

### 4c. Variants and warnings
- **Several "Ptolemaic" tables circulate** (Avelar & Ribeiro App. 3; Houlding's study of transmission cited by
  Brennan). Avelar reproduces (i) the F.E. Robbins *Tetrabiblos* version, (ii) "Ptolemaic terms from Lilly", (iii) an
  Iberian variant. In the Robbins figure the planet *order* differs from Lilly in Gemini (…Venus, Mars, Saturn),
  Leo (Jupiter, Mercury, Saturn, Venus, Mars), Libra (Saturn, Venus, Mercury, Jupiter, Mars), Scorpio (Mars, Venus,
  Jupiter, Mercury, Saturn) and Capricorn (Venus, Mercury, Jupiter, Saturn, Mars); degree values in the scanned
  figure are too small to read reliably — **not used here; do not hard-code Robbins degrees from memory.**
  (Note: Avelar's printed figure captions for "Lilly" and "third variant" look transposed in the scan; Obert, Frawley
  and Lilly's own examples agree with table 4b.)
- **Essential Dignity article (59220011) Aquarius row** gives Venus 12–22 and Jupiter 22–25 — conflicts with Lilly,
  Obert and Ptolemy's sequence; treat as an error.
- **Chaldean terms** mentioned by Ptolemy exist only in his text; no known use (Avelar).
- **Which to use:** Hellenistic/Persian/medieval reconstruction → Egyptian (George explicitly warns to check software
  defaults). Lilly-style horary and Lilly point scoring → Ptolemaic (4b). Always state the table used.
- **Order of term vs triplicity:** Ibn Ezra and some Arabic authors rank term above triplicity (Obert; Avelar notes an
  older scoring with term 3, triplicity 2 — al-Biruni, Ali ben Ragel). Lilly ranks triplicity 3, term 2.

---

## 5. Faces / decans (Chaldean order)

Faces run in Chaldean order (Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon, repeat) starting with Mars at 0° Aries.
Verified: Lilly CA table description, George AATP1 sign tables, Avelar ch. on faces.

| Sign | 0–10 | 10–20 | 20–30 |
|---|---|---|---|
| Aries | Mars | Sun | Venus |
| Taurus | Mercury | Moon | Saturn |
| Gemini | Jupiter | Mars | Sun |
| Cancer | Venus | Mercury | Moon |
| Leo | Saturn | Jupiter | Mars |
| Virgo | Sun | Venus | Mercury |
| Libra | Moon | Saturn | Jupiter |
| Scorpio | Mars | Sun | Venus |
| Sagittarius | Mercury | Moon | Saturn |
| Capricorn | Jupiter | Mars | Sun |
| Aquarius | Venus | Mercury | Moon |
| Pisces | Saturn | Jupiter | Mars |

- Face is the weakest dignity (1 point). Lilly: a planet with only face dignity is "almost like a man ready to be
  turned out of doors" — barely keeping up appearances.
- **Hellenistic counter-view (George notes pp.9, 16, 20):** domicile, exaltation, trigon and bound were treated as
  **equally important but answering different questions**; the 5-4-3-2-1 ladder (and the almuten built on it) is
  medieval. Decans were **not a rulership** for most Hellenistic authors but a descriptive layer: the Sun's decan
  describes the soul (Antiochus: Sun in Aries' 1st decan, Mars' face → "militant"; 3rd decan, Venus' face →
  "effeminate"), and the rising decan describes character and appearance (Hephaistio). A planet in its own rulerships
  delivers its significations **steadily** through life or its time-lord period; one that is in none of them, and is not
  configured to its lords, is "unknown to its host" and delivers inconsistently or briefly.
- **One modern-traditional reading of a planet in its own face** (ED art. p.6): concern or anxiety about that planet's
  matters — insecurity if the planet is otherwise ill-dignified, productive concern if well-dignified. Label it as
  that author's view.
- **Not the same as the [Mod] "triplicity decans"** (Aries decans = Mars/Sun/Jupiter by element), which some modern
  books call decanates. Never mix the two in scoring.

---

## 6. Peregrine

- **Lilly CA:** a planet is peregrine when in degrees where it has **no essential dignity** (no domicile, exaltation,
  triplicity, term or face). His example: Saturn at 10° Aries is peregrine (though also in fall); at 27–28° Aries it is
  not, being in its own term. The Sun is peregrine anywhere in Cancer (Ptolemaic water triplicity = Mars only).
- **Avelar & Ribeiro:** majority usage = no dignity *regardless* of detriment/fall; some authors restrict "peregrine"
  to planets with neither dignity nor debility.
- **Frawley HT:** peregrine = no dignity **and** not in detriment or fall. Mutual reception does not stop a planet being
  peregrine (dignity cannot be transferred).
- **Scoring consequence (engine option):** Lilly's table charges peregrine −5. Lilly-faithful: apply −5 whenever the
  planet has zero positive essential dignity, even if also in detriment/fall (e.g., Saturn 10° Aries = −4 fall −5
  peregrine = −9). Frawley-style: no peregrine penalty when detriment/fall already applies. State which.
- Peregrine planets in horary often signify thieves/strangers/wanderers (Lilly, Frawley); in natal work: a planet that
  acts without settled resources or loyalties, heavily coloured by its dispositor.
- **Natal nuances (Obert UD):**
  - A peregrine planet **"acclimates"** over the life: it is expressed through its strongest, best-aspecting ruler
    (pp.93–94; Steinem's peregrine Leo Moon carried by an exalted Sun conjunct Mars).
  - **"Backup plan"** (pp.138–139): walk a debilitated or peregrine planet's rulers in order — domicile → exaltation →
    triplicity → bound → face — until you find one in good condition that aspects it; that lord shapes how the planet
    is expressed (Obert's own Mercury at 29° Pisces carried by its triplicity lords Moon and Mars).
  - A significator in **detriment** is "opposed to the purpose": it works on something it does not really want to
    succeed (Bonatti, via Obert p.28).
  - **Outer planets** have no dignity; their traditional dispositors deliver their effects. Check those rulers
    carefully when an outer planet is angular (p.137; Dylan's 10th-house Neptune via Mercury in Gemini, square).

---

## 7. Lilly's point scoring

### 7a. Essential dignities and debilities (Lilly CA "Ready table… fortitudes and debilities")

| Essential dignity | Points | Essential debility | Points |
|---|---|---|---|
| Own house (domicile), **or mutual reception by house** | +5 | Detriment | −5 |
| Exaltation, **or reception by exaltation** | +4 | Fall | −4 |
| Own triplicity | +3 | Peregrine | −5 |
| Own term | +2 | | |
| Own face (decanate) | +1 | | |

- Avelar & Ribeiro use the same 5/4/3/2/1, −5/−4 and judge: score > +4 strong, > +5 very strong; negative = debilitated;
  below −4 clearly debilitated; minor dignities can partly offset detriment/fall (Venus 12° Virgo: fall −4, triplicity
  +3, term +2, face +1 = +2 under Avelar's triplicity rule). Avelar assigns no number to peregrine.
- Lilly's "mutual reception by house = 5" credits a planet as if it had domicile dignity; Frawley rejects the related
  modern idea that mutually received planets "swap places". Treat the +5 as a strength bonus only.

### 7b. Accidental fortitudes and debilities (Lilly CA, same table)
House numbers in Lilly are quadrant houses (he used Regiomontanus). Rows marked † are missing from the local OCR of
the table and are restored from the standard printed table — **verify against a clean copy before hard-coding**.

| Accidental fortitude | Pts | Accidental debility | Pts |
|---|---|---|---|
| In 10th or 1st house | +5 | In 12th house | −5 |
| In 7th, 4th, 11th | +4 | In 8th or 6th | −2 |
| In 2nd or 5th | +3 | Retrograde | −5 |
| In 9th | +2 | Slow in motion | −2 |
| In 3rd | +1 | Saturn, Jupiter, Mars occidental | −2 |
| Direct (not for Sun/Moon, "always so") | +4 | Mercury, Venus oriental † | −2 |
| Swift in motion | +2 | Moon decreasing in light | −2 |
| Saturn, Jupiter, Mars oriental | +2 | Combust | −5 |
| Mercury, Venus occidental | +2 | Under the Sun's beams | −4 |
| Moon increasing in light, or occidental | +2 | Partile conjunction with Saturn or Mars † | −5 |
| Free from combustion and Sun's beams | +5 | Partile conjunction with South Node | −4 |
| Cazimi | +5 | Besieged by Saturn and Mars | −5 |
| Partile conjunction with Jupiter or Venus | +5 | Partile opposition of Saturn or Mars | −4 |
| Partile conjunction with North Node | +4 | Partile square of Saturn or Mars | −3 |
| Partile trine of Jupiter or Venus | +4 | Conjunct Caput Algol (Lilly: 20° Taurus) or within 5° | −5 |
| Partile sextile of Jupiter or Venus | +3 | | |
| Conjunct Cor Leonis/Regulus (Lilly: 24° Leo) | +6 | | |
| Conjunct Spica (Lilly: 18° Libra) | +5 | | |

- **Partile** = same whole degree of aspect (Lilly: e.g., 9° Aries and 9° Leo).
- **Fixed stars have precessed** since 1647: modern positions ≈ Regulus 0° Virgo, Spica 24° Libra, Algol 26° Taurus
  (editorial notes in the local Lilly edition give J2000 values 29°50′ Leo, 23°50′ Libra, 26°10′ Taurus; add ≈ 50″/yr).
  Use current positions; the engine should not use Lilly's 1647 degrees.
- **"Free from combustion and beams" (+5)** effectively rewards every planet more than 17° from the Sun; a Sun/Moon
  entry for this row is meaningless (Lilly marks "direct" as void for the lights; apply the same logic).
- **Lilly's oriental/occidental** (see §14) is not the Hellenistic morning/evening star, and for Mars it contradicts
  Hellenistic sect-rejoicing (Mars rejoices as an evening star by sect logic).
- **Internal inconsistency:** Lilly gives Mars' mean motion as 31′27″ in the Mars chapter but 30′27″ in a worked example;
  31′27″ is correct.
- **Nodes disagree between tables:** Lilly scores a partile conjunction with the **North Node +4** and the South Node
  −4; Avelar & Ribeiro score **North Node −3** and South Node −5, because both nodes are points of instability. Avelar
  notes that "some authors" treat the North Node as benefic and give **+3** (ch. XIV p.198 and n.30). See §7d.

### 7c. Using the totals
- Lilly: add essential + accidental to compare significators ("well-poising" the testimonies); the larger total is
  the stronger planet. Strength ≠ benevolence: a strong malefic is better behaved but still a malefic.
- Frawley warns essential dignity shows *quality/willingness* (how well the planet behaves), accidental shows
  *power to act*. Do not let accidental points mask essential debility.
- Obert: points are a summary; read each factor qualitatively.

### 7d. Alternative scoring tables (declare which; the engine has no accidental-score option yet)
Same essential points (5/4/3/2/1, −5/−4) in all three unless noted. Rows show only where the tables **differ** or add
conditions; anything not listed matches Lilly (7b).

| Condition | Lilly CA | Avelar & Ribeiro (ch. XIV pp.196–199) | Obert "Charlie's Cheate Sheete" (UD pp.129–131) |
|---|---|---|---|
| Triplicity / term | sect ruler +3 / term +2 | any of 3 Dorothean lords +3 / +2 | each of 3 Dorothean lords **+2** / term **+3** |
| Peregrine | −5 | not scored (0 dignity) | **−3**; major mutual reception can cancel peregrine status |
| In 8th / in 6th | −2 / −2 | **−4 / −3** | Lilly |
| House of joy | — | **+2** | — |
| Combust / under beams / free / cazimi | −5 / −4 / +5 / +5 | **−6** / −4 / +5 / +5 (not cumulative) | heliacal rising within a week **+5** replaces the under-beams penalty; heliacal setting within a week **−5** replaces the "free" bonus |
| Increasing / decreasing in light | Moon only ±2 | any planet **±1** | Lilly |
| Partile conj. North Node / South Node | **+4** / −4 | **−3** (some authors +3) / **−5** | Lilly |
| Benefic aspects / malefic aspects | partile only | applying or very close; assisted +5, besieged −5 | antiscion of Jupiter/Venus within ~2° **+5**; antiscion or contra-antiscion of Mars/Saturn **−5** |
| Sect | — | hayz **+3**, contrary to hayz **−2**; conformity by quadrant +2; dustoria +5 | in sect **+3**, out of sect **−3** |
| Joy by sign | — | **+3** | — |
| Void of course / feral | — | −2 / −3 (not cumulative) | — |
| Moon | — | via combusta −2; eclipsed −5 | — |
| Fixed stars | Regulus +6, Spica +5, Algol −5 | benefic 1st/2nd-magnitude star +5, malefic −5 | Lilly |
| Minor (often omitted) | — | moving toward MC (IC→Asc→MC side) +2 / away −2; latitude S→N +2 / N→S −2; toward apogee (auge) +2 / perigee −2; favourable/unfavourable degrees ±1 | bounds of a benefic +2 / of a malefic −2 |

Pick one table per reading. The North Node row flips the sign of a planet's score, so always say which table you used.

---

## 8. Almuten (al-mubtazz, "the winner")

### 8a. Almuten of a degree / point (Avelar, Obert, Essential Dignity article)
Algorithm:
1. For the zodiacal point, list every planet holding a dignity there: domicile +5, exaltation +4, triplicity +3,
   term +2, face +1. Debilities are **not** counted (Avelar).
2. Sum per planet. Highest total = almuten. Ties = co-almutens (Avelar: only declare a co-almuten for a single point
   when scores are equal).
3. Declare options: which terms (Egyptian/Ptolemaic) and which triplicity rule (§3c). Avelar's examples award 3 to
   all three Dorothean triplicity lords; Lilly would award only the sect ruler (Ptolemaic).
4. **Variant "almuten with debilities"** (ED art. pp.7–10): the author's degree-by-degree table subtracts detriment
   (−5) and fall (−4) and always counts the participating triplicity lord, and calls tables without these "errors" or
   departures. Avelar does not count debilities. Results differ in some degrees, so say which convention you use. The
   same article notes that in some degrees of Pisces Mars (triplicity + term + face) outscores the domicile lord
   Jupiter, so an Ascendant around 20° Pisces would have Mars as its almuten.

Worked examples (Avelar, Nietzsche, Egyptian terms, Avelar triplicity rule):
- Mercury 4°09′ Libra: Venus 5 (domicile); Saturn 4+3+2 = 9 (exaltation, day triplicity, term 0–6); Jupiter 3
  (participating); Mercury 3 (night triplicity); Moon 1 (face). Almuten = **Saturn**.
- Ascendant 29°09′ Scorpio: Mars 5+3 = 8; Venus 3+1 = 4; Moon 3; Saturn 2 (term 24–30). Almuten = **Mars**.
- Moon 9°02′ Sagittarius: Jupiter 5+3+2 = 10; Saturn 3; Sun 3; Mercury 1 (face 0–10). Almuten = Jupiter.
- Moon + Mercury combined: Jupiter 13, Saturn 12 → Jupiter almuten, Saturn co-almuten (close second).
- Avelar's observation: a single point's almuten always turns out to be its domicile or exaltation lord. Use it as a
  tie-breaker or confirmation, not a replacement for the domicile lord.

### 8b. Almuten of a set of points
Same scoring summed over several points chosen for a purpose: e.g., Moon + Mercury for mentality (Avelar; Ptolemy's
"lord of the soul" is the planet with most dignities over Moon and Mercury — Crane); house almuten over a cusp (Avelar
treats it as co-ruler; the ordinary ruler keeps priority). Avelar warns against summing random points.
**Opposing school:** G. W. Price (essay pp.8–9) makes the **house almuten the primary ruler**, ahead of the sign ruler;
he scores 3 to each Dorothean triplicity lord (order reversed by sect), uses Egyptian terms for nativities and keeps
Lilly's terms and triplicities for horary. Default here: Avelar (sign ruler first, almuten as co-ruler); mention the
almuten when it differs.

### 8c. Almuten of the figure ("lord of the geniture") — medieval/Renaissance
- Concept (George AATP2): the planet with most dignity over the chart's key places, used mainly for constitution,
  vitality and longevity; Lilly's "Lord of the Geniture" (CA Book III) has its own procedure.
- **Ibn Ezra-style procedure as popularised in modern revival [not verifiable in this library — verify before use]:**
  score essential dignities (5/4/3/2/1) of every planet over five places — Sun, Moon, Ascendant, Lot of Fortune, and
  the prenatal New/Full Moon degree; add house-position points (1st 12, 10th 11, 7th 10, 4th 9, 11th 8, 5th 7, 9th 6,
  3rd 5, 2nd 4, 8th 3, 6th 2, 12th 1) and 7 for the day ruler, 6 for the hour ruler; highest total wins.
- Hellenistic counterparts (predominator, oikodespotes, kurios) are different procedures — see
  `hellenistic-traditional.md`. Do not conflate.

---

## 9. Reception and mutual reception

**Definitions**
- A planet in another planet's dignity is *received* by that planet (the dignity owner = "host", disposes the guest).
  Lilly: reception proper = two significators in each other's dignities; strongest by house (domicile), but possible
  by exaltation, triplicity (sect-dependent), term or face.
- **Houlding (Reception.txt):** the host's condition and attitude govern the guest's comfort; a planet badly
  related to a weak or afflicted dispositor is a bad sign. A planet received by the planet it aspects is less harmed by
  it; many authors hold that aspects without reception may fail to produce good outcomes. Mutual reception need not be by
  the same dignity (sign ↔ exaltation counts). Being received by sign/exaltation ≫ by term/face. Mutual reception
  between two debilitated planets is "two drunks helping each other home" (Callanan, cited by Houlding) — willing but
  ineffective; if they also oppose, expect a quarrel.
- **Frawley HT (horary):** read reception as *liking*: a planet loves the planets in whose sign/exaltation it stands,
  likes its triplicity/term/face lords mildly, and **dislikes** the planets in whose detriment/fall it stands.
  Negative receptions matter and show motive. Mutual reception strengthens both planets only to the degree both are
  strong essentially *and* accidentally; it never transfers dignity, and planets in mutual reception do **not** swap
  places (Frawley calls swapping a misreading of Ptolemy).
- **Avelar & Ribeiro:** use mutual reception mostly by domicile and exaltation; it creates cooperation and allows a
  planet in its host's sign to act with that host's support.
- **Lilly (horary):** if the aspects deny or are hard, mutual reception between the principal significators can still
  bring the matter to pass, quickly and to both parties' content.
- **Disposition vs reception (Avelar p.148):** Avelar reserves "reception" for planets that also aspect each other.
  Without an aspect the dispositor gives only an underlying motivation ("disposition"), an expectation that is not
  acted on (King Sebastian: Mercury–Sun–Mars in Aquarius disposed by Saturn in Pisces, impetuousness emotionally
  constricted). Some authors let *mutual* reception work without an aspect.
- **Emission of virtue** (Avelar p.148): a planet in its domicile or exaltation that aspects another lends it strength
  (Moon exalted in Taurus trine a peregrine Mercury). **Return of virtue:** a received planet that is combust,
  retrograde or cadent "returns" what its receiver sends; reception strengthens what exists but cannot cure a deep
  debility.

**Threshold for "perfect" reception (Bonatti, Dykes trans., via Houlding Rec pp.12–13):** a planet receives another
only as lord of the domicile or exaltation, or as lord of **two** minor dignities together (term + triplicity, term +
face, or triplicity + face). A single minor dignity cannot receive "without the help of another". Bonatti's example:
Moon at 3° Aries applying to Jupiter (term + triplicity lord) is received; applying to Saturn (a fire triplicity
lord, but no other dignity there) is not. Reception then works "even if they are enemies", by any aspect. Programmable rule: reception = domicile ∨ exaltation ∨ (≥ 2 minor dignities).

**Special receptions (Ibn Ezra, ʿUmar, Abu Maʿshar via Houlding Rec pp.10–11, 15–16):**
- The Sun receives the Moon from any sign (her light comes from him), but by opposition the reception is halved or
  harmful unless she has dignity where she is; if the Sun also has dignity in the Moon's sign there are "two
  receptions".
- Mercury gives a doubled reception to planets in Virgo (his domicile and exaltation).
- Mars and Saturn receive each other only by conjunction, sextile or trine, never by square or opposition.
- Strength grades: domicile/exaltation strong to moderate; a single triplicity, term or face weak; two minor
  dignities together moderate.

**Weighting rules of thumb**
1. Major receptions (domicile, exaltation) ≫ minor (triplicity, term, face). Ignore face-only reception in natal work.
2. Reception + applying aspect = active help; reception without aspect = goodwill without contact (Hellenistic texts
   stress that a lord in aversion cannot "see" its guest — George AATP1/2).
3. Mutual reception between a benefic and a malefic softens the malefic toward that planet.
4. Never count reception twice: Lilly's +5/+4 for mutual reception is already a score; do not also treat the planets as
   relocated.

---

## 10. The Sun: under the beams, combustion, cazimi

| Condition | Lilly CA | Frawley HT | Avelar & Ribeiro | Hellenistic (Brennan HA, George AATP1) | Other medieval |
|---|---|---|---|---|---|
| Under the beams | within 17° | to 17½° | within 17° | within **15°** | — |
| Combust | within **8°30′**, **same sign only** | ≈8°, same sign | within 8° | George: ~9° Hellenistic; "12° medieval" | George cites Bonatti's gradations |
| Cazimi | within **17′** | within 17½′ ("half minutes too precious") | 17′ | Rhetorius/Porphyry: within **1°** | al-Qabisi, Abu Ma'shar: **16′** |

- Lilly's 8°30′ = half the Sun's orb (17°); he notes some use half the *planet's* orb instead and rejects it. A planet
  is worse when the Sun applies to it than when separating. Combustion is only by bodily conjunction in the same sign;
  squares/oppositions of the Sun afflict but do not combust.
- Frawley: combustion is the worst accidental debility; there is no "passing through to cazimi" relief. About 8° either
  side of exact opposition to the Sun is also a strong affliction (no cazimi equivalent).
- Avelar: combustion hits moist planets (Moon, Venus) hardest; Mercury, being dry and usually near the Sun, least.
- **Chariot (George AATP1):** a planet under the beams is protected if in its own domicile, exaltation, triplicity or
  bound.
- **Hellenistic emphasis is phase, not just distance:** entering/leaving the beams (heliacal setting/rising) within
  7 days of birth is a powerful *phasis* (George) — see §14.
- Engine: compute elongation = absolute ecliptic longitude difference (0–180). Flag `cazimi` (≤ chosen arcmin
  threshold), `combust` (≤ 8.5°, optional same-sign test), `under_beams` (≤ 15° or 17°), else `free`.
  Expose the thresholds; default Lilly (17′/8.5°/17°) for medieval scoring, 1°/—/15° for Hellenistic.
- The Moon near the Sun: Lilly scores her as combust too; Hellenistic texts treat a Moon within ~15° as under the beams
  (dark Moon). Some medieval authors give smaller lunar values — not verified here.
- **Moon under the bonds (sundesmos)** (George AATP1 ch. 30, pp.341–344): the Moon within **15°** before or after the
  conjunction with the Sun **or the opposition** is "bound" (Rhetorius); Paulus extends the bond to the sextile,
  square and trine with a 5° orb. Her significations are constrained or concealed: at the New Moon, secrets and hidden
  matters; at the Full Moon, contrariety or rebellion (Bonatti, via George). A young Moon may also be sheltered by it.
  When she is "loosened" (15° past), she is weak and takes the colour of the **first planet she meets** by body or
  aspect: a benefic helps; Mars after the New Moon or Saturn after the Full Moon is the hard case. Look at her domicile
  lord and the house she rules for what is hidden. Engine test: |elongation| ≤ 15° or |elongation − 180°| ≤ 15°.
  Distinct from "under the beams", which applies to the conjunction only.

---

## 11. Sect

### 11a. Day or night chart
- **Day chart** when the Sun is above the horizon, i.e., above the exact Ascendant–Descendant degree axis (in quadrant
  terms houses 7–12, but use the degree axis, not the sign). **Night chart** otherwise (Brennan HA; George AATP1;
  Goldsmith; Zoller compilation).
- Twilight ambiguity: Brennan notes the sky is light before sunrise/after sunset and the exact switch point is still
  debated; no agreed buffer. Flag charts with the Sun within ~1° of the horizon. Obert's practical test for a
  sunrise/sunset birth (UD p.45): ask the client which malefic has caused more trouble — that one is contrary to sect.
  (He notes a Sun just below the horizon can still behave like a day chart.)

### 11b. Sect membership

| Sect | Light | Benefic | Malefic | Mercury |
|---|---|---|---|---|
| Diurnal | Sun | Jupiter | Saturn | when a morning star (rises before the Sun: lower longitude than the Sun) |
| Nocturnal | Moon | Venus | Mars | when an evening star (higher longitude than the Sun) |

(Brennan HA & sect lecture; Frawley; George; Valens.) **Mercury variant:** Valens III.5 gives Mercury the sect of
the lord of the **bound** it occupies (Hand ND p.19); Frawley lets it take the sect of the planet it is with or its
dispositor. Default: morning/evening rule; mention the variant if it changes the reading.
Brennan: sect is primarily **qualitative** — it changes whether
a planet delivers its better or worse significations, not how loud it is.
- **Benefic of the sect** (Jupiter by day, Venus by night): the most reliably helpful planet.
- **Benefic contrary to sect**: still helpful, less reliably / with strings.
- **Malefic of the sect** (Saturn by day, Mars by night): difficulties that are more constructive, bounded, workable.
- **Malefic contrary to sect** (Mars by day, Saturn by night): the most problematic planet in the chart; look here
  for the chart's hardest themes (Brennan; George).

### 11c. Hand's three sect factors, hayz and halb (Hand *Night and Day*; Frawley; Dykes' glossary in Dorotheus)
Three factors, in Hand's order of importance:
1. Planet's sect agrees with the chart's sect (most important).
2. Planet is *diurnally placed* (above horizon by day / below by night) or *nocturnally placed* (below by day / above by
   night) in agreement with its own sect.
3. Planet's sign gender agrees (masculine/diurnal signs Aries, Gemini, Leo, Libra, Sagittarius, Aquarius; feminine/
   nocturnal Taurus, Cancer, Virgo, Scorpio, Capricorn, Pisces).
- **Halb:** factor 2 alone — diurnal planet in the Sun's hemisphere, nocturnal planet in the hemisphere opposite the Sun
  (Dykes glossary). Frawley: so minor it can be ignored in horary.
- **Hayz (hayyiz):** halb + sign of its own gender (+ chart of its sect, per Hand). Exception: **Mars**, though nocturnal,
  is in hayz in a **masculine** sign, above the horizon at night (Hand; Frawley). Hand suspects an older rule wanted a
  feminine sign. Mercury takes the gender/sect of the planet it is with or its dispositor (Frawley).
- **Out of sect on all three counts:** no traditional name; Hand coins *extra conditionem* and finds it an important
  debility, especially for malefics (they become *more* malefic in quality rather than weaker).
- Hand (Firmicus): a waxing Moon applying to diurnal planets is favourable; a waning Moon to nocturnal planets.
  Hand's refinement (ND p.40 n.2): decide by **which syzygy last occurred** — after a New Moon (diurnal) her
  applications favour diurnal planets, after a Full Moon (nocturnal) they favour nocturnal planets.
- **Why Mars and Saturn are hostile** (Hand ND p.13): in any chart one of them is out of sect, so every Mars–Saturn
  contact involves a malefic contrary to sect.

### 11d. Hellenistic sect-rejoicing conditions (George AATP1 ch. 7, from Paulus, Rhetorius)
1. **Hemisphere:** as halb above.
2. **Sign:** Sun, Jupiter, Saturn in masculine signs; Moon, Venus, Mars in feminine signs (Paulus). Note the
   contradiction with the Arabic hayz rule for Mars.
3. **Solar phase:** Saturn and Jupiter rejoice as morning risers (oriental); Mars and Venus (and Moon) as evening
   (occidental). Sun has only the sign condition; Moon and Mercury have hemisphere and sign (George).
George: sect-rejoicing is fine-tuning and a tie-breaker; the primary question is in-sect vs out-of-sect.
- **General morning/evening principle** (Hand ND p.8): a planet rising before the Sun (especially within one or two
  signs) acts like a diurnal placement and suits diurnal planets; one setting after the Sun or Moon acts like a
  nocturnal placement and suits nocturnal planets (Babylonian morning Venus = warrior goddess, evening Venus = love
  goddess).
- **Valens III.5** (Hand ND p.19): among nocturnal planets **Venus rejoices most when rising or culminating**; the
  others when rising or setting.
- **Quadrant gender ("similitude")** (Hand ND p.6, after Ptolemy I.6): the quadrants Asc→MC (houses 10–12) and Dsc→IC
  (houses 4–6) are masculine; IC→Asc (1–3) and MC→Dsc (7–9) feminine. This matches Lilly's quadrant sexes
  (`houses.md` §4) and is the basis of Avelar's "conformity by quadrant" (§11f). Rationale: planets in the masculine
  quadrants are moving toward an extreme of altitude; those in the feminine ones are returning toward the horizon.

### 11e. How sect changes each planet (Hand ND pp.21–27, his synthesis of Antiochus, Firmicus, Paulus, Valens)

| Planet | In sect / diurnally placed (for day planets) or nocturnally placed (for night planets) | Out of sect |
|---|---|---|
| Saturn | Discipline, order, respect, even high standing — "not in any real sense a malefic" if not otherwise afflicted | The truly malefic Saturn of the ancients |
| Jupiter | Best expression; withstands some malefic affliction | Still benefic but loses that resilience; out of sect **and** afflicted → most of its virtue lost |
| Mars | (by night) cooled and connected: defensive, protective | (by day) worst form: hot and dry, action without feeling |
| Sun | Above the horizon: full outward power | Below: weaker outer show, but can illuminate the inner life |
| Venus | Conventional, receptive Venus | Not especially difficult; more assertive, less conventional in love (Hand's modern reading) |
| Mercury | Barely affected by sect | — |
| Moon | Nocturnal chart: strong; in hayz in the 10th, success by embodying others' aspirations (the Sun succeeds through personal strength) | Diurnal chart: a severe disadvantage even when angular (e.g., 10th-house day Moon: difficulties with women in the career, or with the mother) |

### 11f. Conformity: dustoria and almugea (Avelar pp.164–165) [Trad, medieval]
- **Dustoria ("security", Dykes: "spear-bearing")**: a planet in hayz, in an angular house, oriental of the Sun in a
  day chart (or occidental of the Moon in a night chart), with that light itself angular and in a square by house (the
  planet 10 houses from the Sun, or 4 from the Moon). Rare; a mark of fame and success (Jim Morrison's Jupiter). Avelar
  scores it +5 (§7d).
- **Almugea ("proper face")**: a planet the same number of signs from a light as in the Thema Mundi domicile scheme —
  Mercury 1, Venus 2, Mars 3, Jupiter 4, Saturn 5 signs **after the Sun** or **before the Moon**. The Sun version
  counts more by day, the Moon version by night. Slight strengthening; not the 10° "face". Not applicable to the lights.
  Engine test: (sign(planet) − sign(Sun)) mod 12 = n, or (sign(Moon) − sign(planet)) mod 12 = n.

---

## 12. Planetary joys

**By house** (Paulus, Firmicus, Rhetorius, Olympiodorus; Brennan "The Planetary Joys"; Lilly CA house chapters; Avelar):

| Planet | House of joy | Name of house (Hellenistic) |
|---|---|---|
| Mercury | 1st | Hour-marker |
| Moon | 3rd | Goddess |
| Venus | 5th | Good Fortune |
| Mars | 6th | Bad Fortune |
| Sun | 9th | God |
| Jupiter | 11th | Good Spirit |
| Saturn | 12th | Bad Spirit |

- Pattern (Brennan): diurnal planets' joys above the horizon, nocturnal below; benefics in the good succedents (5, 11),
  malefics in the bad cadents (6, 12); Sun/Moon in the 9th/3rd opposition. Manilius uses a different scheme.
- Lilly confirms Venus (5th), Mars (6th), Jupiter (11th), Saturn (12th) "joy" in his house chapters.
- Joy by house counts as an accidental plus (Frawley lists it in his checklist); a malefic in its joy in a bad house is
  still in a bad house — the joy means it fits the topic, not that the topic becomes pleasant.

**By sign (Lilly, Avelar):** Saturn–Aquarius, Jupiter–Sagittarius, Mars–Scorpio, Sun–Leo, Venus–Taurus,
Mercury–Virgo, Moon–Cancer. (Lilly: Saturn "rejoiceth in Aquarius".) Avelar: benefics rejoice by matching nature,
malefics by being tempered (Mars cooled in Scorpio, Saturn warmed in Aquarius). Do not confuse sign-joy with house-joy.

---

## 13. Speed, direction, stations

**Mean daily motions (Lilly CA)** — compare actual daily motion: faster than mean = swift (+2), slower = slow (−2).

| Planet | Mean motion | Typical range (Lilly) | Retrograde period (Lilly) |
|---|---|---|---|
| Saturn | 2′01″ | up to ~6′ | ~140 days |
| Jupiter | 4′59″ | 8–14′ | ~120 days (stationary ~5 days before, ~4 after) |
| Mars | 31′27″ | 32–44′ | ~80 days (stationary ~2 days before direction, ~1 after) |
| Sun | 59′08″ | 57′16″–61′06″ | never |
| Venus | 59′08″ | 62–76′ | ~42 days (~2 days stationary each end) |
| Mercury | 59′08″ | up to 1°40′ | ~24 days (~1 day stationary) |
| Moon | 13°10′36″ | to 15°02′ | never |

- Retrograde: Lilly −5 (one of his heaviest debilities); in horary, retrogradation shows reversal, return, failure to
  follow through. Stationary planets are intensely concentrated; a planet stationing direct is "strong" in electional and
  natal use; stationing retrograde is weak (Lilly's "stationary before retrogradation").
- **Hellenistic:** a planet making a station within 7 days of birth is emphasised (George AATP1 phase rules; Porphyry's
  kurios criteria in George AATP2). Speed and direction are part of solar phase.
- **[Mod]** psychological readings treat retrogrades as internalised/reworked functions (see natal files); do not
  equate this with the traditional debility without saying which school you are using.
- Engine: use the ephemeris daily motion (signed). Station = |speed| below a small threshold (e.g., < 10% of the
  planet's mean) — threshold is a convention, state it.

---

## 14. Oriental/occidental, morning/evening, phasis

| Term | Lilly CA (medieval/Renaissance) | Hellenistic (George AATP1, Brennan HA) |
|---|---|---|
| Superior planets oriental | from conjunction with Sun to opposition (planet rises before Sun) | morning star: rises before Sun; "effective" morning range ≈15°–120° from Sun |
| Superior planets occidental | from opposition to conjunction | evening star: ≈120°–15° behind the Sun |
| Venus/Mercury oriental | in fewer degrees than the Sun in the Sun's sign, or in the preceding sign (rise before the Sun) | heliacal (morning) rise to morning set |
| Venus/Mercury occidental | in more degrees / following sign | evening rise to evening set |
| Moon | oriental from Full to New (waning); occidental from New to Full (waxing) | waxing/waning phases |

- Max elongations: Mercury ≤ 28°, Venus ≤ 48° (Lilly, "though some allow a few more").
- Lilly scores superiors oriental +2 / occidental −2, inferiors occidental +2 / oriental −2, Moon waxing (occidental) +2
  / waning −2.
- Hellenistic **phasis**: heliacal rising or setting, or a station, within 7 days of birth gives the planet special
  prominence (George AATP1; Porphyry via George AATP2).
- Note Mercury's sect switches with morning/evening status (§11b).
- **Graded phase strength** (Bonatti and al-Biruni via Crane PGTA): the medieval authors grade the solar cycle rather than
  treating oriental/occidental as a switch (strong ~30° out of the beams, weakening toward the first station, stronger
  again after the direct station). Table and Mercury/Venus variant in `planets.md` §8.3a; Lilly's ±2 above is the
  simplified version.

---

## 15. Bonification & maltreatment (George AATP1 ch. 42–50; Porphyry/Antiochus definitions)

**Maltreatment (kakōsis)** — Porphyry's list: struck with a ray by malefics; enclosed; in connection or adherence with a
malefic; opposed or overcome by a badly situated malefic; ruled by a badly situated malefic; itself declining in an
ineffective place. Antiochus omits "opposed"; Rhetorius omits "overcome" (George's note). **Bonification** = the same
structures with benefics; only partly stated in the texts (Valens states striking by benefic rays; enclosure by benefics
is stated; others are George's extrapolation).

"Badly situated / unfortunate houses" here = **2nd, 3rd, 6th, 8th, 12th** (Antiochus/Porphyry, whole-sign).
"Fortunate houses" (for bonification) = 1st, 4th, 5th, 7th, 9th, 10th, 11th.

| # | Condition | Working definition (George) | Engine test |
|---|---|---|---|
| 1 | **Adherence** (kollēsis) | Faster planet applying to a bodily conjunction with a slower one within **3°** (Moon: within **13°**). If the slower is Mars/Saturn → faster planet maltreated; if Venus/Jupiter → bonified. Saturn direct can't be maltreated this way. | same sign, applying, separation ≤ 3° (Moon 13°) |
| 2 | **Connection** (sunaphē) by aspect | Faster planet applying to an exact aspect within 3° (Moon 13°). Maltreatment: conjunction/square/opposition to a malefic. Bonification: conjunction/sextile/trine to a benefic. | aspect by sign + applying + orb ≤ 3° |
| 3 | **Overcoming** (kathuperterēsis / epidekateia) | Planet on the right (earlier in zodiac) in a whole-sign square — i.e., the overcomer is in the **10th sign from** the other. Maltreatment needs: Mars or Saturn, in an unfortunate house (2/3/6/8/12), in superior square. Bonification: Venus/Jupiter in a fortunate house overcoming. No orb needed. | sign(malefic) = sign(target) + 9 signs (mod 12); malefic's whole-sign house ∈ {2,3,6,8,12} |
| 4 | **Striking with a ray** (aktinobolia) | A planet on the left (later in zodiac) casts its rays *backward* (against zodiacal order). George's working rule: a malefic in any house whose backward ray (usually the square) falls within **3° either side** of the target. Benefic rays within that zone "prevent destruction" (Valens III.3). | ray point = malefic − 90° (or −60/−120/−180); target within ±3° |
| 5 | **Opposition** | Whole-sign opposition from Mars or Saturn located in an unfortunate house (no orb needed if the malefic is badly placed). | opposite signs + malefic house ∈ {2,3,6,8,12} |
| 6 | **Enclosure** (emperischesis; medieval "besiegement") | Both malefics on either side — bodily, by rays, or one bodily + one ray — with **no other planet casting a ray within 7°** on either side of the enclosed planet (Antiochus). Benefics enclosing protect. Containment (perischesis) is a looser variant. | nearest bodies/rays on both sides are Mars and Saturn; no interposing ray within 7° |
| 7 | **Domicile lord** (counteraction, antanalusis) | Planet in Aries/Scorpio/Capricorn/Aquarius whose malefic lord is in an unfortunate house. Bonification (implied): planet in Taurus/Libra/Sagittarius/Pisces with its benefic lord in a fortunate house. No aspect required. | lord ∈ {Mars,Saturn} and lord's house ∈ {2,3,6,8,12} |
| 8 | **Declining in an unfavourable place** | Planet itself in the 6th or 12th (George's exercise list). | house ∈ {6,12} |

Mitigation and reading:
- A ray from the Sun (or a benefic) interposed can block maltreatment (George). Reception between maltreated planet and
  malefic softens it (medieval).
- George: maltreatment marks a "wound that does not heal" — in modern counselling terms possible trauma. Advise, refer
  to qualified help where appropriate; George does not read injury or death from it alone (for those, see `longevity.md`, `medical.md`). Bonification marks a notable gift/
  protection.
- Hard whole-sign aspects from malefics are common; true maltreatment conditions are specific and rarer. Do not label
  every square to Saturn "maltreatment".

---

## 16. Why exaltation? Why these triplicity lords? (interpretive background)

**"The Phenomenology of Exaltation" (Le Premier État)**
- Exaltation = elevation: the Sun's exaltation in Aries reflects Aries at the Midheaven of the Thema Mundi (Macrobius).
- Ancient rationales are ad hoc: Porphyry (diurnal planets' exaltations trine their domicile, nocturnal ones sextile),
  Rhetorius (seasonal light: Sun in Aries as day lengthens, Saturn in Libra as night lengthens). The author finds none
  fully convincing.
- Function (Firmicus): in exaltation a planet is raised to the maximum of its own natural force and makes its
  significations fortunate. The author maps exaltations onto Macrobius' soul-powers: Saturn = reason, Jupiter = power to
  act, Mars = boldness, Sun = perception/imagination, Venus = desire, Mercury = interpretation/speech, Moon = growth/
  nourishment, each best expressed in the host sign's tutelary deity (Manilius). Footnoted alternative: planets are
  exalted where their natures are tempered and restrained (e.g., Mars in cold Capricorn).
- Practical takeaway: exaltation = honour, elevation, being "the guest of honour" — visible, sometimes over-stated
  (Lilly: an exalted significator can show a haughty, arrogant person; Houlding: exaltation is not always comfortable).

**"The Logic of the Triplicity Lords" (Le Premier État)**
- Restates Dorotheus' lords and sect-dependent order; Valens justifies fire (Sun leads by day, Jupiter by night, Saturn
  co-worker) and earth (Moon leads at night, Venus by day, Mars co-worker) by sect, then simply stipulates air/water and
  calls Mercury "common".
- Author's own (explicitly non-historical) model: primary lord = fixed, defining moment; secondary = the reversal into
  its opposite; participating = reconciliation of both (Hegelian triad). Criticises modern revivalists (Schmidt) for
  replacing the textual sect justification with angular-triad speculation.
- Use: interpretive colour only; the operative rule remains first lord → early life, second → later life, participating
  throughout.

---

## 17. Worked procedure: assessing a planet's overall condition

Inputs: planet longitude & speed; Sun, Moon, Asc longitudes; all planet positions; house positions (whole-sign for
Hellenistic, quadrant for Lilly scoring). Compute sect first.

**Step 0 — Choose a framework and declare it.** "Hellenistic (George/Brennan)" or "Lilly scoring", terms table,
triplicity option. Mixing silently is the main source of disagreement between readings.

**Step 1 — Nature & sect** (George 1–3)
- Benefic / malefic / luminary / Mercury (common). In or out of sect? Benefic of sect, malefic contrary to sect?
- Sect-rejoicing: hemisphere, sign, phase (count how many).

**Step 2 — Essential condition** (George 4–5; Lilly 7a)
- List domicile, exaltation, triplicity, bound, face lords of the planet's degree (its "hosts").
- Own dignity? Detriment/fall? Peregrine? Mutual reception?
- Optional Lilly essential score.

**Step 3 — Solar phase** (George 6; Lilly accidental)
- Speed vs mean; direct/retrograde/stationary; distance from Sun → cazimi / combust / under beams / free; chariot?
- Morning/evening (oriental/occidental); phasis within 7 days?

**Step 4 — Position** (Brennan/George; Lilly 7b)
- House: angular/succedent/cadent; good place (1, 10, 11, 5, 7, 4, 9; 3rd borderline) vs bad (2, 6, 8, 12; the
  Antiochus/Porphyry "unfortunate" list adds the 3rd) — see `hellenistic-traditional.md`; joy?
- In aversion to the Ascendant (2, 6, 8, 12)?

**Step 5 — Testimony** (George 7–8)
- Whole-sign aspects from benefics (good) and malefics (bad); superior (overcoming) or inferior?
- Degree-based conditions: run the bonification/maltreatment tests in §15.
- Moon applying to it? Conjunct a node? Partile aspects/fixed stars (Lilly).

**Step 6 — Domicile lord** (George 9; AATP2 step 4)
- Where and how is its lord? Lord in good condition and well placed → planet supported; lord in aversion → support
  harder to reach (mitigated if signs share ascensional time or other sympathy — George).

**Step 7 — Judgment**
- George: grade A–F. Best case: in sect, rejoicing, in own rulership, fast/direct/visible, benefic testimony, bonified.
  Worst case: out of sect, no rejoicing, no rulership, detriment/fall, under beams without chariot, retrograde, malefic
  testimony without benefic help, maltreated.
- Lilly: total score; compare with other significators.
- Then translate: **essential condition → quality/integrity of results; accidental → capacity to act and visibility;
  sect/benefic-malefic → whether results are constructive or destructive for the native.**

**Whole-chart dignity scan (Obert UD pp.134–135)** — use before judging single planets:
1. Sect: benefic of sect = most helpful, malefic contrary to sect = main difficulty; note the houses they occupy and
   rule.
2. Major, then minor essential dignities. **Count two or more minor dignities as equal to one major.** Look for one
   planet dominating a single dignity type (e.g., Mercury owning most bounds → how goals are implemented).
3. Add accidental dignity; rank the planets from strongest to weakest.
4. Major mutual receptions (domicile/exaltation): Obert finds them dominant "without exception".
5. Final dispositor, or a pair of mutual co-dispositors.
6. Rulers of the Ascendant and MC, and angular planets.
7. Major aspects, always with the receptions between the planets.
For a single house: planets in it show the **beginning** of the matter, the house ruler its **later development and
end** (Obert p.137: Melville, Jupiter in the 10th = early best-sellers; ruler Saturn in fall in the 12th = obscure end).
Term and face lords of a cusp matter mainly for the four angles.

**Mini-example (illustrative; check numbers with the engine):** Day chart, Venus 12° Virgo in the 10th whole-sign house,
Jupiter in Taurus in the 6th.
- Nature/sect: benefic contrary to sect (day chart); Virgo feminine = sign-rejoicing for a nocturnal planet; above
  horizon by day = not hemisphere-rejoicing.
- Essential: fall (−4); Dorothean day triplicity ruler of earth (+3 under Lilly's 3b as well — Venus rules earth by day);
  Egyptian term Venus 7–17 (+2); face 10–20 Venus (+1) → +2 net (Avelar's example).
- Position: angular 10th — prominent, publicly visible.
- Testimony: Jupiter in Taurus trines Virgo by sign (benefic support), but Jupiter is in the 6th (weaker help).
- Domicile lord Mercury: check its condition.
- Reading: a visible, career-linked Venus whose expression is critical/modest (fall) yet self-supported (own term/face);
  good outcomes come through detailed, service-oriented work rather than effortless charm. Not "afflicted Venus".

---

## 18. Traditional vs modern weighting; pitfalls

| Topic | Traditional (Hellenistic/medieval/Lilly) | Modern psychological **[Mod]** / evolutionary **[Evol]** |
|---|---|---|
| Essential dignity | Central: predicts quality and outcome of the planet's significations | Often ignored or reduced to "comfortable/uncomfortable" expression; detriment = growth edge |
| Sect | Primary qualitative factor (Brennan, George, Hand) | Largely lost; Hand/Brennan revived it |
| Rulers | 7 traditional only | Outer planets co-rule Scorpio/Aquarius/Pisces |
| Retrograde | Debility (Lilly −5) | Internalised, karmic review [Evol] |
| Combustion | Severe weakness (except cazimi) | Usually treated as Sun–planet conjunction = identification |
| Points | Lilly's tables, almutens | Rarely used |

Weighing guidance:
1. **Don't over-trust totals.** A +15 malefic out of sect can still be the chart's main trouble; a −8 benefic of sect
   can still help (Brennan: sect changes quality; dignity changes reliability).
2. **Dignity of the significator vs dignity of its lord:** both matter; Hellenistic authors stress the domicile lord's
   placement as much as the planet's own sign.
3. **Angularity amplifies whatever is there** — good or bad.
4. **Framework consistency:** don't combine Hellenistic whole-sign houses with Lilly's quadrant-house point values
   without saying so.
5. **Pitfalls:** off-by-one term boundaries (§1); using Ptolemaic terms with Dorothean triplicities without noting it;
   applying Lilly's 1647 fixed-star degrees; treating Mercury as automatically neutral (decide its sect by phase);
   calling every planet in detriment "bad" (Avelar: minor dignities can largely offset it); declaring maltreatment
   without the house/degree conditions.
6. **Ethics:** maltreatment and debility describe difficulty, not doom. Avoid fatalistic health/death statements;
   frame as areas needing care, effort or support (George advises referral to professional help where trauma is evident).

---

## Sources

| Shorthand | Work / author | Local file (text folder unless noted) |
|---|---|---|
| Lilly CA | William Lilly, *Christian Astrology* vol. 1 (1647) | `108678613-Christian-Astrology-Vol-1-William-Lilly.txt`; tables from `~/Desktop/astrology books/108678613-Christian-Astrology-Vol-1-William-Lilly.md` |
| Lilly Intro | Lilly, *An Introduction to Astrology* (Zadkiel ed.) | `AR___OceanofPDF.com_An_Introduction_to_Astrology_-_William_Lilly.txt` |
| George AATP1 | Demetra George, *Ancient Astrology in Theory and Practice* vol. 1 | `Ancient_astrology_-_demetra_George_Vol_1.txt` |
| George AATP2 | Demetra George, *AATP* vol. 2 | `766087434-Ancient-Astrology-in-Theory-and-Practice-...-Volume-II-...txt` |
| Brennan HA | Chris Brennan, *Hellenistic Astrology: The Study of Fate and Fortune* | `AR___OceanofPDF.com_Hellenistic_Astrology_-_Chris_Brennan.txt` |
| Brennan Joys | Brennan, "The Planetary Joys and the Origins of the Significations of the Houses and Triplicities" | `285108278-The-Planetary-Joys.txt` |
| Brennan Sect | Brennan, "Sect in Astrology" (lecture transcript) | `900257692-Sect-in-Astrology-Chris-Brennan-Adriana.txt` |
| Hand ND | Robert Hand, *Night and Day: Planetary Sect in Astrology* (printed pages = PDF − 2) | `589889780-Robert-Hand-Night-and-Day.txt` |
| Avelar | Helena Avelar & Luís Ribeiro, *On the Heavenly Spheres* (printed page numbers from the `AR___OceanofPDF.com_On_the_Heavenly_Spheres_-_Helena_Avelar.txt` copy: reception p.148, dustoria/almugea pp.164–165, scoring ch. XIV pp.196–199) | `518684605-Helena-Avelar-Luis-Ribeiro-On-the-Heavenly-Spheres-...txt`; figures checked in `~/Desktop/astrology books/additional_resources/_OceanofPDF.com_On_the_Heavenly_Spheres_-_Helena_Avelar.pdf` pp. 257–258 |
| Obert UD | Charles Obert, *Using Dignities in Astrology* | `548808146-Charlie-Obert-Using-Dignities-in-Astrology.txt`; tables checked in `~/Desktop/astrology books/548808146-Charlie-Obert-Using-Dignities-in-Astrology.pdf` pp. 59–60 |
| Frawley HT | John Frawley, *The Horary Textbook* | `498208551-The-Horary-Textbook-by-John-Frawley-Z-lib-org.txt` |
| Houlding Rec | Deborah Houlding, "Reception" (machine-translated copy; quotes Bonatti in Dykes' translation, Ibn Ezra, ʿUmar, Abu Maʿshar) | `925860701-Reception.txt` |
| Crane PG (PGTA) | Joseph Crane, *A Practical Guide to Traditional Astrology* | `662955876-A-Practical-Guide-to-Traditional-Astrology-Joseph-Crane-Z-Library.txt` |
| Valens | Vettius Valens, *Anthology* (Riley trans., 2022 file) | `927722928-Vettius-Valens-The-Anthology-2022.txt` |
| Dorotheus | Dorotheus, *Carmen Astrologicum* (Dykes, ʿUmar al-Tabari version) | `757049812-Carmen-Astrologicum-...txt` |
| Simei | Valerio Simei, "The Truth About Triplicities" | `231410011-The-Truth-About-Triplicities.txt` |
| ED art. | "Essential Dignity" article (Ptolemaic term table, almuten notes) | `59220011-Essentia-Dignity.txt` |
| PÉ Exalt | Le Premier État, "The Phenomenology of Exaltation" | `713504104-5-0-The-Phenomenology-of-Exaltation-...txt` |
| PÉ Trip | Le Premier État, "The Logic of the Triplicity Lords" | `713504146-6-0-The-Logic-of-the-Triplicity-Lords-...txt` |
| Birchfield | Steven Birchfield, "The Triplicities of the Planets" (Bonatti, Ibn Ezra quotations) | `179744190-Trip-Li-Cities.txt` |
| Price | Gary W. Price, *Ancient Astrology in Theory and Practice* (essay fragment; almutens of houses) | `288703818-Ancient-Astrology-in-Theory-and-Practice.txt` |
| George notes | Demetra George, "Elements of Hellenistic Astrology", Lesson 3 (rulerships, decans) | `391637417-h3l3nistic-astrology.txt` |
| Dykes, *Carmen* intro | Benjamin Dykes' introduction to Dorotheus, *Carmen* (printed pages = PDF − 18) | `757049812-Carmen-Astrologicum-...txt` |
| Dykes gloss. | Dykes' glossary (halb, hayyiz) in Dorotheus and *Persian Nativities IV* | `757049812-...txt`; `596162192-...Abu-Ma-Shar...PaddleOCR...txt` |

Not used: `230106165-Ancient-Triplicities-Therese-Hamilton.txt` (argues for the sidereal zodiac — excluded by the
tropical-only rule).
