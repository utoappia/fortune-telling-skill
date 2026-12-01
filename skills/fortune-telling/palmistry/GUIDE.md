# Palmistry (chirognomy, chiromancy, hasta samudrika) — method guide

> **There is no engine.** Palmistry is read from the person's own hands: from photos they share, or from their answers
> to the questionnaire in §2.4. Nothing here can be computed. The references are in `references/`; paths below are
> relative to this folder.

**Use this file when** someone asks for a palm reading, sends photos of their hands, asks what a line or mark on
their hand means, or asks for hand-based character, career, love, children, money, travel or health indications.

## Contents
1. [What the method is: two traditions](#1-what-the-method-is-two-traditions)
2. [Intake: photos, the questionnaire, what a photo can show](#2-intake)
3. [When to use it, and when not](#3-when-to-use-it-and-when-not)
4. [Reading procedure (the books' order)](#4-reading-procedure)
5. [Request → reference](#5-request--reference)
6. [Defaults where the books disagree](#6-defaults-where-the-books-disagree)
7. [Presenting the reading](#7-presenting-the-reading)
8. [Policy: health, lifespan, death and other sensitive signs](#8-policy)
9. [Pitfalls](#9-pitfalls)
10. [Limits and gaps](#10-limits-and-gaps)
11. [Reference index](#11-reference-index)

---

## 1. What the method is: two traditions

The hand is read in two layers. **Chirognomy** reads the shape (hand type, palm, fingers, thumb, nails, skin, mounts)
for character and constitution; **chiromancy** reads the lines and marks for events, their timing, and their changes
(Dayanand p.9; A-Z PDF 16; Steinbach p.23). All eight books agree that lines change over years with health, will and
circumstance, the main lines least and the minor lines most (Part III p.7–9; Steinbach p.82–83; Mason PDF 15; Sen PDF
16, 58; Dayanand p.14–15; PME PDF 27); fingerprints never change (Dayanand p.15; Part III p.13).

| | **Western** (chirognomy + chiromancy) | **Indian** (hasta samudrika shastra, hasta rekha shastra) |
|---|---|---|
| Lineage | D'Arpentigny (hand types), Desbarrolles, St Germain, Cheiro, Benham, then 20th-c. medical hand literature (Wolff, Berry, Scheimann, Jaquin, Gettings) | Samudrika shastra (signs on the whole body): Brihat Samhita ch. 68, Garuda Purana ch. 65, Agni Purana ch. 242, Vayu Purana ch. 57, Hasta Sanjivani, Samudrika Chintamani, Shiv Samudrik, Samudrik Tilak (Sen PDF 12, 93, 149; Mason PDF 17) |
| Hand types | seven (elementary, square, spatulate, philosophic, conic, psychic, mixed) | Mason: three dosha hands (Vata air, Pitta fire, Kapha water + earth); Sen: the "ten signs of a good hand" |
| Lines | life, head, heart, fate, Sun, Mercury + minor lines | the same creases under other names and meanings: **Pitri (life) = father, Matri/Dhan (head) = mother and wealth, Ayu (heart) = life span** (Sen, Dayanand); fate = Urdhva rekha |
| Marks | star, cross, square, island, triangle, grille, circle, dot, trident, chain | the **samudrika marks**: yav (barley grain), fish, conch, lotus, trident (trisul / kamala), canopy, temple, flag, bow, tree, swastika, Diksha rekha; whorls and loops counted on the ten tips |
| Mounts | seven planetary mounts + two Mars and the plain of Mars | the same mounts with **sthana** names (Jupiter Pitri sthan, Sun Vidya sthan, Mercury Jaya sthan, Venus Bhratru sthan); Mason adds Earth at the centre and Rahu and Ketu houses |
| Which hand | left = inherited, right = made (most) | classical: **a man's right, a woman's left** (Sen PDF 63) |
| Timing | Cheiro's seven-year system; St Germain's and Campbell's compass arcs; Benham; Jennings | Hasta Sanjivani phalanx years (15 per hand); Mason's 60 years per line; the Ayu-line longevity scale |
| Extras | medical hand signs (nails, colour, tremor, simian line) | links to the birth chart (planets, signs on the phalanges, nakshatras on the palm), birth fortnight and month from marks; remedies (gems, metals, mudras) |

How they differ in practice: the Western books read the hand as a portrait of temperament and a graph of health and
career; the Indian books read it also as a **family map** (father, mother, siblings, spouse, children on fixed lines
and places) and as a **sign of fortune** (rare auspicious figures that override weak lines: "when even one or two of
these rare marks are seen, the indications are certain", Sen PDF 81). Three of the four Indian books are in fact
mostly Western in method (Dayanand p.10; PME PDF 4; Sen follows the Western chapter order and adds "the Hindu school"
in each chapter); only Mason is Indian throughout. The two layers are used together here, each attributed:
`references/indian-palmistry.md` holds the Indian-only material.

**The library** (tags used in every file; page conventions in each file's Sources table):

| Tag | Book | Use it for | Weak spots |
|---|---|---|---|
| Cheiro | Cheiro, *The Book of Fate & Fortune* (= *Language of the Hand*, Orient Paperbacks) | hand types, thumb, rules for lines, life line, influence lines, head-line extremes, heart-line start | **only ~50 of 211 pages survive** (a Google Books capture); nothing on fingers, nails, most mounts, fate, Sun, marriage, signs or his dating chapter |
| Part III | A. Writer, *Palmistry — The Lines of the Hand, Part III* (course notes, mostly **Benham**, *Laws of Scientific Hand Reading*) | the fullest line-by-line source: defects and repairs, every line with variants, influence lines, timing hooks | lines only; many figures lost |
| Steinbach | M. Steinbach, *Medical Palmistry* (1975) | the reading order, the dominance method, the ethic, hand types, thumb and fingers, nails and skin, medical signs, Campbell's palmary clock | signs treated as "superstition" yet used; dated views |
| A-Z | "J. Gillman", *A to Z Palmistry* (Indian paperback; Cheiro, St Germain, Benham, Jaquin quoted) | Cheiro's System of Seven (the only surviving copy here), minor lines, marriage, rascettes | derivative, contradictory in places |
| Sen | K. C. Sen, *Hast Samudrika Shastra* (1960) | Indian line names, samudrika marks, Hasta Sanjivani years, Ayu-line scale, family readings, ~40 cases | noisy OCR; fatalistic about women and widowhood |
| Mason | A. Mason, *Vedic Palmistry: Hasta Rekha Shastra* (2017) | dosha hands, gunas, Indian lines and chinha, 60-year scale, palm ↔ birth chart | Sri Lankan oral school; outlier line names |
| Dayanand | Prof. Dayanand, *All the Secrets of Palmistry* | measured norms (palm, fingers, thumb), mounts with sthana names, fingerprints, timing radii, two worked cases | mostly Western; remedies |
| PME | "An Indian Palmist", *Palmistry Made Easy* (c. 1950) | six dating methods side by side, finger-phalanx lines, indexes of signs | second-hand Western; "longer line, longer life" |

Book notes: `../book-notes/palmistry/`.

## 2. Intake

### 2.1 The person and the question
Ask once, briefly, for what is missing:
1. **The question** (a general reading, or one topic: career, love, children, money, health, travel, a line they are
   curious about).
2. **Dominant hand** (the one they write and work with); ambidextrous? (Mason PDF 20: then the hand with the most and
   deepest lines.) This decides which hand is "made" and which "inherited" (§6; `references/disagreements.md` §3).
3. **Age** (needed for timing: the reading places events before or after now) and **sex** (only the Indian rules use it:
   which hand, the Hasta Sanjivani count, marriage and widowhood readings; Sen PDF 63, 85). Do not ask for sex if the
   Western layer alone is wanted.
4. **Things that change a hand without meaning anything**: manual work (hard skin, calluses), injuries, scars,
   surgery, arthritis or swelling, recent illness, nail polish or false nails, a cast or a ring that hides a mark
   (Steinbach p.37, 40–41: check that any oddity is natural, not from disease or injury).
5. **Height** (optional; Dayanand p.40–41 measures hand length against height).

### 2.2 Photos to ask for
Ask for these, in daylight (not artificial light: "redness hides fine lines", A-Z PDF 98), with the camera square to
the palm, the whole hand and the wrist bracelets in the frame, no filters. **Rear camera, not the selfie camera** (a
front camera may mirror the image and swap left and right; check that the thumb is where it should be).

| # | Photo | Shows |
|---|---|---|
| 1 | **Left palm**, flat, fingers together, wrist included | lines, marks, mounts (roughly), finger lengths |
| 2 | **Right palm**, the same | the same; the two hands are compared throughout |
| 3 | Each palm **slightly cupped** (relaxed curl) | lines look deeper; faint lines appear |
| 4 | **Close-ups** of each palm: upper half (heart line, finger mounts, marriage lines) and lower half (life-line end, fate-line start, Moon, bracelets) | small marks: islands, stars, squares, dots, forks, branches |
| 5 | **Backs of both hands**, fingers together | nail shape and colour, knuckles, hair, skin |
| 6 | **Thumbs**: each thumb from the side; thumb stretched as far from the index as it goes (Dayanand p.69); thumb tip bent back with gentle pressure | thumb length, setting, angle, phalanges, stiff or supple joint |
| 7 | **Side view** along the percussion (little-finger edge) of each hand | marriage / affection lines, Moon mount bulge, mount height |
| 8 | Fingers **folded over the palm** (both hands) | long or short fingers against the palm (Steinbach p.52; A-Z PDF 40) |
| 9 | Hand held up **naturally relaxed**, fingers apart as they fall | finger spacing and lean (Dayanand p.61–63; A-Z PDF 40–41) |
| 10 | Optional: **fingertip close-ups** (all ten) | loops, whorls, arches; the Indian counts (Sen PDF 78; Mason PDF 51–53) |

Alternatives: a photocopier or flatbed scan of the palm, or an ink print (PME PDF 171, printer's-ink handprints) show the
lines without glare.

### 2.3 What a photo can and cannot show
Be honest with the person: **photo reading is uncertain**. A crease may be a fold from the pose, glare can erase a
line, and a shadow can make an "island". The books read the hand in the hand: they press lines to see their depth and
which way they grow (A-Z PDF 98; Dayanand p.123, 125), feel texture, consistency and temperature (Steinbach p.39–41),
and compare colour against the back of the hand (Dayanand p.123).

| Feature | From a good photo | Confirm by asking |
|---|---|---|
| Hand shape, palm proportions, finger tips | usually yes | — |
| Finger lengths compared with each other | yes, if the fingers are straight and together | "Does your ring finger reach above or below the top joint crease of your middle finger?" |
| Thumb length, setting, angle | only with photo 6 | stiff or supple; how far it opens |
| Nails: shape, ridges, moons, spots | yes on the back photo | colour only roughly (white balance) |
| Mount height | poorly (needs the side view) | "Is the pad under your index finger raised, flat or hollow?" |
| The three main lines (life, head, heart) | yes, their course, start and end | breaks: "is it really broken, or a fold?" |
| Fate, Sun, Mercury lines | often; faint ones can be missed | "Do you see a vertical line up the middle of your palm?" |
| Minor lines (girdle, Mars line, marriage lines, bracelets) | sometimes | ask them to look with a light from the side |
| Small marks (star, cross, square, island, dot, triangle, grille) | **least reliable**: glare, pores and folds imitate them | always confirm each one before reading it; never read a death or illness sign from an unconfirmed mark |
| Colour of palm and lines | unreliable (light, camera, temperature; Steinbach p.42) | "pinkish, very pale, red or yellowish compared with the back of the hand?" |
| Texture, consistency, temperature, moisture, flexibility | **no** | the questionnaire (§2.4 step 1) |
| Depth of a line, which end is deeper | no | "press and stretch the skin: does the line fade?" (Dayanand p.123, 125) |
| Fingerprint patterns | only with sharp close-ups | ask them to look with a magnifier |

When a feature cannot be seen or confirmed, leave it out of the reading and say so. Read nothing from one hand alone if
the other is unseen, except as a provisional note.

### 2.4 The questionnaire (no photos, or to complete them)
Go step by step; ask a few items at a time; accept "I can't tell". For each line ask **where it starts, where it
ends, and what happens on the way** (breaks, islands, chains, forks, branches up or down, lines crossing it).

1. **Feel of the hand** (Steinbach p.39–42; Dayanand p.38–39; A-Z PDF 37): skin fine and smooth, or coarse and
   rough? Palm when pressed: hard, firm and springy, soft, or flabby? Usually warm, cool, damp or dry? Does the hand
   bend back easily at the knuckles (flexible) or stay stiff?
2. **Shape** (`references/hand-types.md`): palm square or long (Dayanand p.40: palm width normally about 80 % of its
   length, measured from the first bracelet to the base of the middle finger); fingers long or short against the palm
   (fold them down: do the tips reach near the wrist, past the middle of the palm, or only halfway?); fingertips square,
   rounded (conic), pointed, or flaring (spatulate); knuckles knotty or smooth?
3. **Fingers compared** (`references/fingers-and-thumb.md`): index vs ring (which is longer, or equal?); middle finger
   much longer than both, or barely?; little finger tip above, at, or below the top joint crease of the ring finger?
   Any finger crooked, leaning toward another, or set low? Gaps between fingers when held together?
4. **Thumb**: held against the index, does it reach the middle of the index's lowest phalanx (Steinbach p.54–55;
   Dayanand p.64)? Set low (near the wrist) or high? Opens to a right angle or less? Bends back (supple) or stiff? Top
   phalanx longer or shorter than the second? Second phalanx waisted (narrow in the middle) or thick? Tip broad and
   heavy ("clubbed")?
5. **Nails** (`references/nails-and-skin.md`): long or short, broad or narrow, flat, curved or spoon-shaped? Moons
   (pale half-circles) on which fingers? Ridges across or lengthwise? White spots? Colour?
6. **Mounts** (`references/mounts.md`): which pads are raised, flat or hollow — under each finger, the thumb ball
   (Venus), the outer lower palm (Moon), the centre of the palm (plain of Mars)? Which pad is the fullest?
7. **Life line** (the curve round the thumb ball): starts on the index mount, between thumb and index, or inside on
   the lower thumb side? Joined to the head line at the start, and for how long? Sweeps wide into the palm or hugs the
   thumb? Reaches the wrist, or stops — where (one-third, halfway, two-thirds)? Breaks, islands, chains, a fork at the
   end (narrow or wide; one branch toward the outer palm?), branches rising or falling, a sister line inside it?
8. **Head line**: starts joined to the life line, separate (how wide a gap), or inside the life line? Runs straight
   across, slopes gently, or curves down steeply toward the outer wrist? Ends under which finger, or at the edge? Forked
   at the end? Breaks, islands, chains, a double line?
9. **Heart line** (the top crease): where it reaches at the index end (on the index mount, between index and middle,
   under the middle finger, curving up, or straight across to the edge); is it forked there (two or three prongs)? Its
   other end at the edge of the hand under the little finger: high or low? Chained, broken, islanded? Is there a single
   line instead of separate head and heart lines?
10. **Fate line** (vertical up the centre toward the middle finger): present? where it starts (wrist, inside the life
    line, from the life line, from the outer palm, from the centre, from the head line) and where it stops (at the head
    line, the heart line, on the middle-finger mount, turning to the index or ring finger)? breaks and overlaps?
11. **Sun line** (vertical toward the ring finger), **Mercury line** (toward the little finger): present? where they start
    and end; do they touch the life line?
12. **Minor lines** (`references/minor-lines.md`): short horizontal lines on the edge under the little finger (how many,
    how long, how deep, where between the heart line and the finger, forked or drooping?); a curved line above the
    heart line under the middle and ring fingers (girdle of Venus); a line inside and parallel to the life line (Mars
    line); fine lines across the thumb ball; lines on the lower outer palm (travel); the bracelets at the wrist (how
    many, chained, the top one arching up into the palm?).
13. **Marks** (`references/marks-and-signs.md`): any star (three or more short lines crossing at a point), cross,
    square, triangle, island, grille, circle, dot or patch, trident; where exactly (on which line or pad)? For the Indian
    layer: a barley-grain shape (yav) on the thumb's middle joint, fish- or temple-like figures near the wrist, a
    three-pronged heart line on the index mount, whorls or loops on each fingertip (count them).
14. **Both hands**: answer 7–13 for each hand, or say where the other hand differs.

### 2.5 Confirm before reading
Restate what you see ("your head line seems to start joined to the life line and slope gently to below the ring
finger, with a possible island under the middle finger") and let the person correct it. Mark anything unconfirmed as
provisional, and do not build a prediction on it.

## 3. When to use it, and when not

- **Use it** for a character and life reading from the hands; for one line or mark the person asks about; for a topic
  (career, relationships, children, money, travel, health tendencies) read from the hand; to compare the two hands
  ("what was given vs what I made of it"); as a second witness next to a birth chart (`../SKILL.md` "Which methods?"):
  the hand needs no birth time, so it helps when the birth time is unknown (Mason PDF 170: Sri Lankan palmists rely on
  the palm partly because clients' birth data are vague).
- **Not for** a yes/no question about a specific matter now (use horary, 奇門, 梅花 or tarot); not for an exact date
  (the books give age windows only: "no one can fix the day, week or month", PME PDF 159; Dayanand p.128; Steinbach
  p.94); not as a diagnosis of any illness (§8); not on a third person's hands without their consent (photos of someone
  else's hand: ask whether they agreed).
- **Not from one sign.** "No single evil mark is decisive"; a sign is a tendency until it is repeated on other lines and
  in the other hand (Cheiro PDF 118; Steinbach p.21, 46; PME PDF 107).

## 4. Reading procedure

The order follows Steinbach's (p.23, 39; ch.2–6: back of the hand, thumb and fingers, palm and mounts, lines in
general then each line, special signs last), which matches the chapter order of Cheiro, Sen and Dayanand (hand, fingers,
nails, thumb, mounts, lines, marks, timing) and PME's "thumb first" (PME PDF 171). Work both hands at every step.

1. **Hands.** Decide the active (dominant) and passive hand (§6). Note what differs between them as you go: the passive
   hand = what was given, the active = what was made of it (`references/disagreements.md` §3).
2. **Overall hand** (`hand-types.md`): type (the seven types; elemental and dosha variants), size, texture, consistency,
   flexibility, colour; the three worlds (fingers / middle palm / base) and which dominates.
3. **Thumb** (`fingers-and-thumb.md` §6–8): length, setting, angle, phalanges (will, logic), joint, tip.
4. **Fingers** (`fingers-and-thumb.md` §1–5): length against the palm, knots, tips, phalanges, each finger against the
   norms, spacing, lean, setting; fingerprints if seen.
5. **Nails and skin** (`nails-and-skin.md`): type and character; any medical sign is noted, attributed, for §8.
6. **Palm and mounts** (`mounts.md`): which mounts are full, flat, displaced; the dominant mount gives the planetary
   type; balance of hot and cool mounts (Dayanand p.113–114).
7. **Lines in general** (`major-lines.md` §1): how many (few clear lines = calm; a net of fine lines = nervous), depth,
   colour, evenness; the defects-and-repairs grammar.
8. **Each main line** (`major-lines.md`): life, head, heart, then fate, Sun, Mercury: start, course, end, quality,
   defects, branches, lines that cut it, and the other hand.
9. **Minor lines** (`minor-lines.md`): Mars line, girdle, influence and worry lines, affection lines, children and
   sibling lines, travel lines, bracelets, rings, intuition, via lasciva.
10. **Marks** (`marks-and-signs.md`): Western signs by place; then the samudrika marks if the Indian layer is wanted
    (`indian-palmistry.md`).
11. **Timing** (`timing.md`): place each dated feature with the default scale; give windows, and say which scale.
12. **Weigh** (Steinbach p.20–21, the dominance method): list the testimonies for and against each conclusion; the
    larger number wins; a sign counts only if it recurs on other lines or in the other hand (Cheiro PDF 118). Combine:
    a good line is spoiled by a flabby hand, weak thumb or poor head line (Part III p.165, 169); the type of the hand
    sets how far a line's promise goes (Cheiro PDF 125–127: the same rising branch means business on a square hand,
    invention on a spatulate one, speculation on a conic one).
13. **Answer the topic** (`topics.md`): pull the relevant features together.

## 5. Request → reference

| The person asks… | Read |
|---|---|
| "Read my palm" (general) | §4 in full; present by §7 |
| "What does my life line mean? Is a short life line bad?" | `major-lines.md` §2; `disagreements.md` §4; §8 here |
| "What does this cross / star / island mean?" | `marks-and-signs.md`; confirm the mark first (§2.3) |
| "When will I marry / how many marriages?" | `topics.md` §2; `minor-lines.md` §5; `timing.md` §4 |
| "Will I have children? how many?" | `topics.md` §3; `minor-lines.md` §6; `indian-palmistry.md` §6 |
| "Will I be rich / successful? which career?" | `topics.md` §1, §4; fate and Sun lines in `major-lines.md` §5–6 |
| "Will I travel / live abroad?" | `topics.md` §6; `minor-lines.md` §7 |
| "What does my hand say about my health?" | `nails-and-skin.md`; `topics.md` §5; §8 here |
| "What kind of person am I?" | `hand-types.md`, `fingers-and-thumb.md`, `mounts.md`; `topics.md` §7 |
| "What does Indian / Vedic palmistry say? what are the samudrika marks?" | `indian-palmistry.md`; `marks-and-signs.md` §3 |
| "Does my palm match my horoscope?" | `indian-palmistry.md` §8 (Mason); see the limits there |
| "At what age…?" | `timing.md` (default scale and the alternatives) |
| "Which hand should be read?" "Does the heart line start at the little finger?" | `disagreements.md` |
| "Show me a reading the books did" | `worked-cases.md` |

## 6. Defaults where the books disagree

Full list with sources: `references/disagreements.md`. The defaults used everywhere here:

| Item | Default | Main alternative |
|---|---|---|
| Which hand | **dominant (writing) hand = what is made and the present; the other = what was given**; read both, and where they differ the dominant hand decides (Dayanand p.20; Mason PDF 20; Steinbach p.85; Cheiro PDF 118) | Indian classical: a man's right, a woman's left (Sen PDF 63; reported by Dayanand and Mason, used by neither) |
| Heart line: which end is the "start" | describe it by its **ends** (index end, percussion end); the index end's position carries the love-type readings in every book; **time it from the index side** when needed (Cheiro, Benham, A-Z, Sen fig. 11, Jennings) | percussion start, timed from the little-finger edge (Steinbach p.95; Mason PDF 34, 53; Part III p.16) |
| Line names | English names first; Indian names as **Pitri = life, Matri/Dhan = head, Ayu = heart** (Sen, Dayanand, Part III's chart, the Garuda Purana verse) | Mason: Ayu = life line, Hrdaya = heart |
| Life-line length | **not the length of life**; it shows vitality and constitution (Steinbach p.89; Part III p.39–40; Mason PDF 33, 54; Dayanand p.144–145; Sen PDF 87) | "the longer the line, the longer the life" (A-Z PDF 46; PME PDF 111) — reported as the popular view only |
| Age scale | **Cheiro's System of Seven** (A-Z PDF 95–97; Dayanand p.130–132; Sen fig. 11 agrees in its anchors) | Campbell's palmary clock (Steinbach), St Germain's arcs, thread methods (PME), Mason's 60 per line, Hasta Sanjivani phalanx years (Sen) |
| Marriage-line count | lines = strong attachments, not a count of marriages (Benham, Part III p.238–239; Sue Compton p.235–237; Dayanand p.207; Mason PDF 39) | each line a marriage or affair (Cheiro via Uppal; A-Z PDF 101; Sen's Indian count PDF 149) |
| Signs | read a mark only when confirmed and repeated elsewhere; the place decides its meaning | — |

## 7. Presenting the reading

- **Results, not technique** (`../SKILL.md` "Presenting the answer"): "you think before you leap, and you came into
  your own later than most; your working life looks steadiest from your mid-thirties", not "head line joined to the
  life line for an inch, fate line from the Moon crossing the head line at 35". No line, mount, book or page names
  unless the person asks how. They may ask "what does this line mean?": then name the line and explain.
- **Echo what was read**: which hand was taken as dominant, which photos or answers were used, what could not be seen or
  was left out as unconfirmed, and the age scale used for any timing ("ages are approximate windows").
- **Structure** for a general reading: character (hand type, thumb, fingers, mounts) → mind and feelings (head and
  heart lines) → vitality (life line, in the books' own words of energy and constitution) → work and money (fate, Sun,
  Mercury lines) → relationships and family → travel → a few dated windows → what the person can do. Note where the two
  hands differ: "you were born cautious; your right hand shows you have made yourself bolder".
- **Speak kindly but honestly** (A-Z PDF 98; PME PDF 22, 171); never frighten (Dayanand p.13–14); "whatever you tell a
  person will influence his life" (A-Z PDF 12). Lines change; a reading describes tendencies (Part III p.9; Steinbach
  p.19; Cheiro PDF 118: the palmist shows the tendency; whether it is overcome is a matter of will).
- **Traditions that disagree** on something that matters are named plainly: "Western palmistry reads this as a sign
  of caution; the Indian books read it as close ties to your parents".
- **Remedies** (Indian gems, metals, mudras, mantras; Mason PDF 130–156; Dayanand p.224–225, 244–252) are reported as
  the tradition's practice when the person asks, never prescribed or sold (§8).
- End with the short reference-only reminder (`../SKILL.md` "Reading policy").

## 8. Policy

Base: `../SKILL.md` "Reading policy" (all topics are reported from the books, attributed, at the books' confidence).
Palmistry adds one rule, from the books themselves and from the uncertainty of reading a hand at a distance:

- **Health and lifespan signs are recorded, attributed, but never pronounced.** Steinbach's ethic: "never pronounce a
  disease"; recommend a check-up, more urgently for heart disease, diabetes, cancer or insanity; avoid suggestion
  (p.21–22); never calculate a death date ("the only rule to follow is don't", p.94; also p.19, 115); a lay palmist
  diagnosing disease is illegal in the US (p.40). Sen will not predict the length of life (PDF 17, 111); Mason and
  Dayanand reject the life line as a lifespan gauge (Mason PDF 33, 54; Dayanand p.144–145); A-Z warns that "a
  sensitive subject may even die on the predicted date by force of sheer suggestion" (PDF 12).
- So in a reading: say what the tradition associates with a confirmed sign, in the books' words and attributed ("the
  older books read a chained heart line as a weak heart action; Steinbach, a medical palmist, says to have it checked if
  you also notice …"), and phrase health matters as **"see a doctor if …"**. **Never** state that the person has or
  will have a named disease; **never** give an age or date of death, a lifespan in years, or "fatal" verdicts as a
  prediction. If asked directly about lifespan, say what the books say about the method (most refuse to read it; the
  old Indian Ayu-line scale and the bracelet years exist and disagree with each other, `disagreements.md` §4) and that
  no reading of a hand can tell it.
- The references keep every death, illness, accident, infertility and widowhood sign the books give, unsoftened and
  attributed (`.cache/POLICY-NOTE.md`), so that the reader knows what the tradition says and can answer "what does the
  book say this means?" honestly. That answer is a report of the book, not a prediction about the person.
- **Signs that are not used on people at all:** the books' readings of sexual orientation (A-Z PDF 94; Steinbach
  p.95–97; Sen PDF 109–110), "criminal", "murderer's" or "idiot" hands and thumbs, racial and caste generalisations,
  and the physiognomic "marks of a widow" (Sen PDF 152). They are recorded only as period material in
  `disagreements.md` §12. Steinbach himself rejects the "murderer's thumb" as a sign of criminality (p.55–56).
- **Mental health.** The suicide and insanity configurations (Cheiro PDF 144–149; Steinbach p.133–149; Part III
  p.84–87) are never read out to a person. If someone seems at risk, follow `../SKILL.md` (crisis line first).
  Steinbach's own point from his case: depression is treatable; refer (p.133–135).
- **Pregnancy, fertility, children.** Report the hand's "possibility" only, as Dayanand does (p.222–224: lines show
  only the capacity to procreate; childlessness despite them has medical causes in either spouse; read both spouses);
  never tell anyone they cannot have children; a doctor for anything medical.
- **Marriage.** Never tell a young person they will not marry: say only "no sign at present" (Sen PDF 144). Do not
  remark on infidelity or a spouse's death in front of the partner; keep secrets (A-Z PDF 102).
- **Third parties.** Do not read another person's hand photos for private matters (health, fidelity) without their
  consent.
- **Remedies:** reported, never prescribed; no fear-based selling; nothing to be swallowed (Mason mentions bhasma, gem
  ash, PDF 169: never recommend ingesting anything); never stop or replace medical treatment (Dayanand himself: "never
  stop prescribed medicine" for mudras, p.245).

## 9. Pitfalls

- **Reading the photo, not the hand.** Folds, glare and shadows make false breaks, islands and stars (§2.3). Confirm.
- **Left and right swapped.** Selfie cameras mirror; check the thumb's side.
- **One hand only.** Every book reads both; a defect in the passive hand only is weaker or "hereditary, more easily
  overcome" (Steinbach p.90, 98–99).
- **One sign decides.** It does not (Cheiro PDF 118; Steinbach p.21).
- **Heart-line direction.** A rule about the heart line's "start" or "end" means different ends in different books;
  check which end the book means (`disagreements.md` §1).
- **Ayu.** In Sen and Dayanand Ayu rekha is the heart line; in Mason it is the life line. Say which.
- **Mixing scales.** Cheiro's 35 at the head-line crossing of the fate line is not Benham's 30, nor PME's 35-at-a-third;
  pick the default and stay with it (`timing.md`).
- **Cheiro's missing pages.** The library's Cheiro lacks most chapters; for those, A-Z and Part III quote him second-hand.
  Say "Cheiro, as quoted in …".
- **Treating the Western mount names as astrology.** Steinbach: modern writers keep the meanings while denying the astral
  link (p.68). Only Mason (and Cheiro's Sun-sign dates for Venus, PDF 110) ties the hand to a chart.

## 10. Limits and gaps

- **Not computable.** Every feature is judged by eye; two readers will see different things in the same photo.
- **Missing books** (named by the notes agents; to be added to `../book-notes/MISSING-BOOKS.md`):
  - *Western:* the complete Cheiro, *The Language of the Hand* (this library's copy lacks ~150 pages, including his
    dating chapter, printed p.217); W. G. Benham, *The Laws of Scientific Hand Reading* (1900) (here only as course
    notes, without his life-line table); a dermatoglyphics text (ridge patterns, triradii, the atd angle: none of the
    books covers them); Charlotte Wolff (*The Human Hand*, *The Hand in Psychological Diagnosis*); Theodore J. Berry,
    *The Hand as a Mirror of Systemic Disease*; Eugene Scheimann, *A Doctor's Guide to Better Health Through
    Palmistry*; Fred Gettings (*The Book of the Hand*, the elemental types); Comte C. de Saint-Germain, *The Practice
    of Palmistry* (and *Practical Palmistry*, which PME quotes).
  - *Indian:* *Hasta Sanjivani*; *Samudrika Tilaka*; *Samudrika Chintamani*; Varahamihira's *Brihat Samhita* ch. 68;
    the Puranic chapters (Garuda Purana ch. 65, Agni Purana ch. 242, Vayu Purana ch. 57). Sen and Mason quote them;
    nothing is read from them directly.
- **Unrecoverable conventions.** The Hasta Sanjivani month count (Sen could not make it work, PDF 86); Sen's sixteen
  heart-line kinds that give the date and time of birth (not described, PDF 110); Mason's phalanx ↔ chart technique
  ("has not been conveyed to the current generation", PDF 80); the order and sex of children on Mason's Santana rekha
  ("appears lost", PDF 40).
- **Medical signs** are traditional and clinical correspondences from 1940s–70s literature (Steinbach) and older; they
  are not screening tests.

## 11. Reference index

| File | Contents |
|---|---|
| `references/hand-types.md` | Seven types (D'Arpentigny, Cheiro), square subtypes, the three dosha hands and mixes (Mason), the elemental hands, gunas; size, palm proportions, texture, consistency, flexibility, colour, hair; the three worlds; Hindu signs of a good hand |
| `references/fingers-and-thumb.md` | Length, knots, tips, phalanges, each finger (norms and variants), spacing, lean, setting, lines on the phalanges; the thumb (length, setting, angle, phalanges, joint, tips, lines); fingerprints (Western and Indian classes) |
| `references/nails-and-skin.md` | Nail types and character; nail and skin signs attributed (Steinbach, A-Z, Sen, Dayanand), framed as "see a doctor if …"; tremor, temperature, colour; timing by the nail |
| `references/mounts.md` | Western map (seven mounts, two Mars, plain), meanings, excess and deficiency, displacement, combinations, health associations; Indian maps (sthana names, Mason's Earth, Rahu, Ketu, gunas) |
| `references/major-lines.md` | General quality and the defect/repair grammar; life, head, heart, fate, Sun, Mercury lines with every variant and source; simian and Sydney lines |
| `references/minor-lines.md` | Mars line, influence and worry lines, girdle of Venus, affection/marriage lines, children and sibling lines, travel, bracelets, rings of Solomon and Saturn, intuition, via lasciva, opposition lines, family and money lines; quadrangle and triangles |
| `references/marks-and-signs.md` | Western signs (star, cross, square, island, triangle, grille, circle, dot, trident, chain, tassel) by place; the samudrika marks by place |
| `references/timing.md` | Every age scale side by side, the default and how to apply it, a worked dating example, the Hasta Sanjivani count, other timing hooks |
| `references/topics.md` | Career, money, marriage and relationships, children, health, travel, character, family (parents and siblings), inheritance |
| `references/indian-palmistry.md` | The Indian system on its own: names, which hand, eight lines, Hindu line types, family map, Mason's doshas, gunas, phalanx signs, nakshatras, planet ages, remedies (reported) |
| `references/worked-cases.md` | The books' cases step by step (Dayanand, Steinbach, Sen, Cheiro, Velma) and one illustrative reading from questionnaire answers |
| `references/disagreements.md` | Every conflict with a default: heart-line direction, Ayu, which hand, life-line length, scales, health line, marriage lines, children, rascettes, stars, girdle, simian, mounts, and the period material not used |

## Sources

| Tag | Work and places used | Library file (`.cache/text/palmistry/`) |
|---|---|---|
| Cheiro | Cheiro, *The Book of Fate & Fortune* (= *Language of the Hand*): preface, rules for lines PDF 117–121, life line PDF 123–130, head line PDF 144–153, Venus PDF 110 (PDF pages) | `761183131-Chiero-s-palmistry.ocr.txt` |
| Part III | A. Writer, *Palmistry — The Lines of the Hand, Part III* (after Benham): theory p.7–20, both hands p.17, lines throughout (p. = PDF) | `90200709-PALMISTRY-THE-LINES-OF-THE-HAND-PART-III-A-COMPILATION-FOR-STUDENTS.txt` |
| Steinbach | M. Steinbach, *Medical Palmistry* (1975): stance and method p.19–23, 37–46, 52–55, 68, 82–95, 115, 133–135 (printed pages; PDF = +16) | `705066407-Medical-Palmistry-Health-and-Character-in-the-Hand-Steinbach-Marten-Secaucus-N-J-1975-Secaucus-N-J-University-Books-9780821602225.txt` |
| A-Z | "J. Gillman", *A to Z Palmistry*: PDF 12, 16, 37, 40–41, 46, 94–98, 101–102 (PDF pages) | `268020196-A-to-Z-Palmistry.ocr.txt` |
| Sen | K. C. Sen, *Hast Samudrika Shastra* (1960): PDF 12, 16–17, 58, 63, 78, 81, 85–86, 93, 109–111, 144, 149, 152 (PDF pages) | `704056363-Pdfcoffee-com-Hast-Samudrika-Shastrapdf-PDF-Free.ocr.txt` |
| Mason | A. Mason, *Vedic Palmistry: Hasta Rekha Shastra* (2017): PDF 15, 17, 20, 33, 39–40, 51–54, 80, 130–156, 168–170 (PDF pages) | `403689242-Vedic-Palmistry-Hasta-Rekha-Shastra-pdf.txt` |
| Dayanand | Prof. Dayanand, *All the Secrets of Palmistry for Profession and Popularity*: p.9–15, 20, 38–41, 61–69, 113–114, 123–128, 144–145, 207, 222–225, 244–252 (PDF pages) | `847326841-Book-All-the-Secret-of-Palmistry-for-Profession-an-240703-093438.txt` |
| PME | "An Indian Palmist", *Palmistry Made Easy*: PDF 4, 22, 27, 107, 111, 159, 171 (PDF pages) | `451516019-Palmistry-Made-Easy-An-Indian-Palmist-pdf.ocr.txt` |
