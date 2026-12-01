# The Twelve Signs (Tropical)

**Use this file when** you need what a zodiac sign contributes to a placement: its element, modality, polarity and rulers, the body part it rules, the old classifications (fertile/barren, human/bestial, voice, ascension and so on), modern keywords, Sun/Moon/Ascendant sign keys, decans and faces, critical and anaretic degrees, or where to look up a degree symbol (Sabian, Leinbach).
Signs are **tropical**: 0° Aries is the March equinox point. Full dignity tables (exaltation degrees, triplicity lords, terms, faces scoring, almutens) live in `dignities.md`. Planets are in `planets.md` and houses in `houses.md`.

## Contents
1. Master table: element, modality, polarity, rulers, body
2. How signs work in interpretation (traditional versus modern; sign versus its ruler)
3. Element, modality and polarity in depth (Hellenistic modes of completion; element of the Ascendant)
4. Traditional sign classifications (with source disagreements)
5. Relationships between signs: antiscia, equal ascension, seeing, commanding
6. Sign-by-sign profiles (keywords, Sun, Moon, Ascendant keys)
7. Decans and faces (Chaldean faces and triplicity decans; Avcin, Cornelia Jones, Mason)
8. Critical and anaretic degrees
9. Degree-symbol systems: Sabian symbols and Leinbach (how to look up a degree; polarity pairs, weighting order, Rudhyar's acts/scenes and "cross")
10. Synthesis guidance and pitfalls
11. Sources

---

## 1. Master table

Index s (0 = Aries … 11 = Pisces). Sign = floor(λ / 30). Degree within sign = λ mod 30.

| # | Sign | Element | Modality | Polarity / sect | Domicile ruler: Trad (Mod) | Exalted | Detriment | Fall | Body (melothesia) |
|---|---|---|---|---|---|---|---|---|---|
| 0 | ♈ Aries | Fire (hot, dry; choleric) | Cardinal (movable) | Masculine, diurnal | Mars | Sun | Venus | Saturn | Head, face (Avelar: also ears) |
| 1 | ♉ Taurus | Earth (cold, dry; melancholic) | Fixed | Feminine, nocturnal | Venus | Moon | Mars | — (Mod: Uranus) | Neck, throat |
| 2 | ♊ Gemini | Air (hot, moist; sanguine) | Mutable (common, double-bodied) | Masculine, diurnal | Mercury | — (some medieval: N. Node) | Jupiter | — | Shoulders, arms, hands (Avelar: shoulder blades) |
| 3 | ♋ Cancer | Water (cold, moist; phlegmatic) | Cardinal | Feminine, nocturnal | Moon | Jupiter | Saturn | Mars | Breast, ribs, stomach (Avelar adds spleen) |
| 4 | ♌ Leo | Fire | Fixed | Masculine, diurnal | Sun | — | Saturn (Mod: + Uranus) | — | Heart, back, spine, sides |
| 5 | ♍ Virgo | Earth | Mutable | Feminine, nocturnal | Mercury | Mercury | Jupiter (Mod: + Neptune) | Venus | Belly, intestines, diaphragm |
| 6 | ♎ Libra | Air | Cardinal | Masculine, diurnal | Venus | Saturn | Mars | Sun | Kidneys, loins, lower back, hips (Lilly "reins, loins, haunches"; Avelar adds navel and bladder) |
| 7 | ♏ Scorpio | Water | Fixed | Feminine, nocturnal | Mars (Pluto) | — (Mod: some give Uranus) | Venus | Moon | Genitals, bladder, anus |
| 8 | ♐ Sagittarius | Fire | Mutable | Masculine, diurnal | Jupiter | — | Mercury | — | Hips, thighs (Avelar: buttocks, muscles in general) |
| 9 | ♑ Capricorn | Earth | Cardinal | Feminine, nocturnal | Saturn | Mars | Moon | Jupiter | Knees (Avelar: and black bile) |
| 10 | ♒ Aquarius | Air | Fixed | Masculine, diurnal | Saturn (Uranus) | — | Sun | — | Legs, ankles (Mod: circulation) |
| 11 | ♓ Pisces | Water | Mutable | Feminine, nocturnal | Jupiter (Neptune) | Venus | Mercury | Mercury | Feet |

- **Formulas:** element = s mod 4 (0 Fire, 1 Earth, 2 Air, 3 Water). Modality = s mod 3 (0 Cardinal, 1 Fixed, 2 Mutable). Polarity: even s is masculine and diurnal; odd s is feminine and nocturnal.
- **Exaltation degrees** (Sun 19 Aries, Moon 3 Taurus, Jupiter 15 Cancer, Mercury 15 Virgo, Saturn 21 Libra, Mars 28 Capricorn, Venus 27 Pisces), triplicity lords, terms and faces scoring are in **`dignities.md`**.
- **Modern exaltations of the outer planets** (Uranus in Scorpio, Neptune in Cancer or Leo, Pluto in Aries or Leo and so on) have **no consensus**. Do not present them as standard.
- **Melothesia sources:** Lilly CA (sign "Diseases" entries) and Avelar ("Body Parts") agree on the core head-to-feet order. Use it in medical-descriptive horary (marks, scars), and in natal work only as tendencies. Never as diagnosis.

---

## 2. How signs work in interpretation

- **[Trad] "The planets signify, the signs describe, the houses locate and empower"** (Houlding). A sign is a *field* or *quality* that colours whatever occupies it. An empty sign matters chiefly through its ruler and through the house it governs (Avelar: signs are "like divisions in a board game").
- **[Trad] Sign as domicile:** each sign is a *house of its lord*. A planet in a sign is a guest of that sign's ruler (its dispositor). The dispositor's condition affects the guest (see `dignities.md`).
- **[Mod] Signs as archetypal styles:** the sign gives the *how* (style, motivation, needs) of the planet's *what*. Sun sign = identity and purpose; Moon sign = emotional needs; Ascendant = approach to life and the persona (Banzhaf; Parker; Sasportas).
- **[Mod]** The "natural zodiac" analogy (Aries = 1st house … Pisces = 12th; Dobyns, quoted by Sasportas) is a teaching device. Houlding and Culpeper reject equating signs with houses beyond shared body parts (see `houses.md`).
- **[Trad, Hellenistic] Signs describe how events come to completion.** George: traditional astrology studied outcomes, so gender, modality and element tell you how the planet's events unfold (speed, steadiness, reversals, dependence on others). See §3.2–3.3 and the event column in §4 (George HAC pp.4–8).
- **[Mod] A sign is not its ruler.** A strong Mars is not the same as a heavily tenanted Aries, and Mercury in an earth sign reads nothing like Gemini. Tierney closes each sign chapter with the contrast (Tierney AAZ, OCR spread pages):

| Sign vs ruler | The difference (Tierney) |
|---|---|
| Aries vs Mars | Mars has staying power and knows the danger; Aries is naive and starts more than it finishes |
| Taurus vs Venus | Taurus is the earthy, frugal, sensual Venus, not the refined and expensive one |
| Gemini vs Mercury | Mercury studies, Gemini scans; Gemini is more flexible |
| Cancer vs Moon | The Moon is less fearful and mothers others; Cancer can revert to the needy child; the Moon builds an inner home |
| Leo vs Sun | Leo recruits a loyal crew and enjoys flattery; the Sun prefers solo control |
| Virgo's vs Gemini's Mercury | Focused and selective vs scattered quick fixes |
| Libra vs Venus | Libra enjoys debate and can fight (the Aries pull); Venus avoids conflict. Libra is people-oriented, Taurus object-oriented |
| Scorpio vs Pluto | Pluto really enforces change; fixed Scorpio resists change unless it comes from within |
| Sagittarius vs Jupiter | Jupiter sustains devotion; mutable Sagittarius can renege when trapped |
| Capricorn vs Saturn | Capricorn courts recognition and its "A-list"; Saturn plods on unnoticed, monkish and blue-collar, shying from the limelight |
| Aquarius vs Uranus | Fixed Aquarius can be dogmatic about its ideals; Uranus is erratic and quick to drop a cause |
| Pisces vs Neptune | Pisces is more observant and sees how the pieces fit; Neptunians absorb more and seek miracle fixes |

---

## 3. Element, modality and polarity in depth

### 3.1 Elements (temperaments)

| Element | Qualities / temperament | Trad expression (Avelar) | Mod keywords (Banzhaf, Oken, Parker, Herring) | In excess / lacking (Mod rule of thumb) |
|---|---|---|---|---|
| Fire | Hot + dry; choleric | Radiant, daring, impetuous, dominating | Spirit, enthusiasm, will, inspiration, courage, self-assertion | Excess: impatient, burns out. Lacking: low confidence or drive |
| Earth | Cold + dry; melancholic | Practical, constructive, solid, organised | Matter, realism, sensuality, stability, competence, patience | Excess: rigid, materialistic. Lacking: ungrounded, poor follow-through |
| Air | Hot + moist; sanguine | Fluid, sociable, relational, intellectual, curious | Mind, communication, ideas, objectivity, relationship | Excess: detached, overthinking. Lacking: struggles to articulate or step back |
| Water | Cold + moist; phlegmatic | Emotional, comfort- and security-seeking, changeable | Feeling, empathy, intuition, memory, imagination | Excess: overwhelmed, moody. Lacking: emotional disconnection |

**Counting:** a modern element balance usually counts Sun, Moon, Mercury, Venus, Mars and the Ascendant at double weight, and the outer planets at low or no weight. Traditional **temperament** (Avelar's Addendum) instead combines the Ascendant and its ruler, the Moon and its phase, the Sun's season, and the lord of the nativity into the four humours. Say which method you use.

**Where the element keywords come from.** No Hellenistic author interprets the element (or the wind) of a triplicity; earth = body, water = emotion, air = mind, fire = spirit is recent (George HAC p.7). Schmidt's reconstruction **[Hellenistic, speculative]** maps the triplicities to Greek verb moods:

| Element | Mood (Schmidt) | Events signified by planets there |
|---|---|---|
| Fire | Imperative | Must be seen; commanded into visibility |
| Earth | Indicative | Physically tangible, matters of fact |
| Air | Optative | Wished for; many possibilities, few realised |
| Water | Subjunctive | Contingent on others' actions |

George's worked example: Venus in Gemini (masculine, bicorporeal, air, human) = love events come quickly, change course, are full of hoped-for potential not all realised, and carry beauty (HAC pp.7–8).

**Element of the Ascendant = the core drive** (George AAS p.83): fire rising seeks freedom of action and power over one's own life; air rising, freedom to explore and express ideas and be acknowledged for them; earth rising, material security; water rising, emotional support, bonding and reassurance. When circumstances deny this drive the situation eventually becomes intolerable and the person disengages. George uses it to help choose between candidate Ascendants when the time is uncertain.

**Caveats for element readings** (Tierney AAZ, OCR pp.4, 23): culture mutes elements. Where women are kept from asserting themselves, their fire is muted or projected onto men; censorship and illiteracy stunt air; rationalist, industrial cultures devalue water. Fire has a "loner" streak and struggles with total commitment in relationships; fixed Leo is the loyal exception, as long as it isn't fenced in.

### 3.2 Modalities (modes)

| Mode | Season phase | Behaviour (Avelar) | Object / event / time (Avelar) | Horary use (Frawley) |
|---|---|---|---|---|
| Cardinal / movable (Aries, Cancer, Libra, Capricorn) | Season begins | Initiating, impulsive, quick from idea to action | Light, dynamic objects; events that change quickly; time is short or immediate | Quick action that doesn't last; acute illness |
| Fixed / solid (Taurus, Leo, Scorpio, Aquarius) | Mid-season | Stable, persistent, defensive, stubborn | Heavy, durable things; long-lasting impact; a long wait | Stable, chronic; "he'll fight it out" |
| Mutable / common / double-bodied (Gemini, Virgo, Sagittarius, Pisces) | Season changes | Adaptable, curious, varied, inconsistent | Everyday multi-purpose items; simultaneous or multiple events; medium time | Comes and goes; shows more than one; duality (two jobs, part-time) |

**Mode as event style (SRB p.1, anonymous modern handout):** on the cusp of the house that rules a topic, a cardinal sign = the native goes out and makes the events happen; fixed = events come to the native, outside their control; mutable = slow inner change rather than outward events. Used as a forecasting modifier in `natal-synthesis.md` §2.16; the Edut client-friendly role words for the three modes are in `natal-synthesis.md` §2.6.

**Lilly (CA):** an Ascendant and its lord both in movable signs describe an unstable, unresolved person. Both in fixed signs: firm, "stands to" what was said. Both in common signs: in between.

**Hellenistic "mode of completion"** (George HAC pp.5–6), for outcomes, inceptions and elections:
- **Gender = speed, not quality.** Planets in masculine signs bring their events on faster and conclude them sooner; in feminine signs, slower and longer. Neither is better.
- **Tropical (cardinal) signs split in two:** the **solstitial** signs Cancer and Capricorn bring sudden reversals or a breaking-off before completion; the **equinoctial** signs Aries and Libra bring abrupt endings and beginnings.
- **Solid (fixed):** steady, uniform, lasting. Exception: Taurus is also "incomplete" (§4), so it can be so slow it never finishes.
- **Bicorporeal (mutable):** digressive, with many changes of course before completion.
- **Election rule:** solid signs on the angles = permanence; solstitial signs on the angles = reversals.

### 3.3 Polarity
Masculine/diurnal (fire, air) are expressive and projective. Feminine/nocturnal (earth, water) are receptive, reserved and protective (Avelar). A planet is more comfortable in a sign of its own gender: masculine planets in masculine signs (Avelar). The modern labels positive/negative or yang/yin mean the same thing.

---

## 4. Traditional sign classifications

| Classification | Signs | Source(s) | Use |
|---|---|---|---|
| Bestial / quadrupedal (four-footed) | Aries, Taurus, Leo, Sagittarius, Capricorn | Lilly, Avelar, Frawley | Behaviour "like the beast"; Lilly: a significator here gives the person something of that animal's nature |
| Feral / wild | Leo and the **last** part of Sagittarius | Lilly, Frawley ("second half of Sagittarius"); **Avelar lists Leo only** | Wild, violent reactions |
| Human / humane / courteous | Gemini, Virgo, Libra, Aquarius | Lilly, Frawley ("air signs and Virgo"); **Avelar adds the first half of Sagittarius** | Civil, affable, reasonable behaviour; places where people gather (Lilly, lost objects) |
| Fruitful / fertile | Cancer, Scorpio, Pisces | Lilly, Avelar, Frawley | Children, increase, investments growing (Frawley) |
| Barren | Gemini, Leo, Virgo | Lilly, Avelar, Frawley | Few or no children; Lilly: barren sign on the Ascendant or 5th gives few or no children |
| Moderately fertile / moderately barren | Taurus, Libra, Sagittarius / Aries, Capricorn, Aquarius | Avelar. Lilly lists "few children" as Aries, Taurus, Libra, Sagittarius, Capricorn, Aquarius. Frawley calls the rest "neutral" | Quantity judgements |
| Mute / of slow voice | Cancer, Scorpio, Pisces | Lilly, Avelar, Frawley (agree) | Lilly: worse if Mercury is there afflicted by Saturn (speech impediment) |
| Voiced (variants) | **Frawley:** loud-voiced Gemini, Virgo, Libra; half-voiced Aries, Taurus, Leo, Sagittarius; weak Capricorn, Aquarius. **Avelar:** strong voice Aries, Leo, Sagittarius; middle voice Virgo, Capricorn, Aquarius | **Disagreement**, so cite the author | Oratory and singing; apply to the Ascendant and Mercury (Avelar) |
| Double-bodied / bicorporeal / common | All mutable signs: Gemini, Virgo, Sagittarius, Pisces (Lilly explains the name by the twins and the two fishes) | Lilly, Avelar, Frawley | Duality; "more than one" |
| Maimed | Aries, Taurus, Leo, Pisces | Frawley | Physical description (horary) |
| Commanding / obeying (simple hemisphere version) | Commanding: Aries to Virgo. Obeying: Libra to Pisces | Lilly; Avelar (Ptolemy: days longer than nights) | Which of two significators prevails. Avelar: Mercury in a commanding sign and the Moon in an obeying sign means reason rules emotion. Pairwise versions are in section 5 |
| Tropical / solstitial | Cancer, Capricorn | Standard | Turning points; changes of direction |
| Equinoctial | Aries, Libra | Lilly (Aries "equinoctial") | Balance, equal day and night |
| Northern / southern signs | Aries to Virgo (north declination) / Libra to Pisces | George AATP1 | Astronomical |
| Short ascension ("crooked", oblique) | **Capricorn, Aquarius, Pisces, Aries, Taurus, Gemini** (northern hemisphere) | Lilly; George AATP1; Avelar (aspects chapter) | They rise quickly. Lilly: little more than an hour or less at London |
| Long ascension ("straight", direct) | **Cancer, Leo, Virgo, Libra, Scorpio, Sagittarius** (northern hemisphere) | Lilly; George; Avelar (aspects chapter) | They rise slowly, two hours or more. **Southern hemisphere: reversed** (George) |
| Taste | Bitter: fire. Sweet: air. Salty: water. Sour: earth | Avelar | Foods, remedies, horary description |
| Direction (triplicity) | Fire: east. Earth: south. Air: west. Water: north | Lilly (Aries "of the East", Taurus southern, etc.) | Horary direction of lost things and travel |

**Hellenistic categories with event meanings** (George HAC p.3, summarising the Hellenistic texts). Several lists differ from Lilly's above; cite the author.

| Category | Signs (George) | Events signified | Disagreement |
|---|---|---|---|
| Prolific | Cancer, Scorpio, Pisces | Increase | Same as Lilly's fruitful |
| Barren | **Gemini, Virgo, Sagittarius, Capricorn** (cold or dry) | Prevent increase | Lilly/Avelar/Frawley: **Gemini, Leo, Virgo** |
| Upright (long ascension) | Cancer → Sagittarius | Slow issuance, truthful dealings | — |
| Oblique (short ascension) | Capricorn → Gemini | Quick issuance, "crooked business" | — |
| Incomplete | Taurus, Virgo, Sagittarius, Capricorn (part of their stars lie off the zodiac) | Slow completion or none | Not in Lilly |
| Enigmatic | Sagittarius, Capricorn | Problematic outcome | Not in Lilly |
| Quadrupedal | Aries, Taurus, Leo, Sagittarius | Solidly supported events | Lilly's bestial list adds **Capricorn** |
| Human | Gemini, Virgo, Libra, Aquarius | Lawful, customary events | — |
| "Outrageous" | Aries, Taurus, Leo, Capricorn, Pisces | Events come about violently | Not in Lilly; phrase as "abrupt or forceful", never as a prediction of violence |

**Errors and anomalies to know about:**
- **Avelar p.50** prints "Long Ascension or oblique: Capricorn … Gemini" and "Short Ascension or straight: Cancer … Sagittarius". The *labels are swapped*: oblique/crooked signs are the *short*-ascension ones. Her own aspects chapter ("signs of fast ascension (Capricorn to Gemini)") and Lilly confirm that Capricorn to Gemini rise quickly.
- **Lilly CA** lists the long-ascension signs as "Cancer, Leo, Virgo, Libra, **Aquarius**, Sagittarius". "Aquarius" is a misprint for **Scorpio**: Lilly's own later list (in the judgement chapters, "Signes of direct Ascensions Cancer … Sagittarius") is correct.

**Aspects modified by ascension (Lilly, also Avelar):** in signs of **long** ascension a **square works like a trine** and a **sextile like a square**. In signs of **short** ascension a **square works like a sextile** (Lilly uses this in horary timing and judgement). Avelar records that some practitioners reject this because it mixes reference frames. Use it as minor, secondary testimony only.

---

## 5. Relationships between signs (non-aspect sympathies)

These pairings can **mitigate aversion** (signs 30° or 150° apart, which cannot "see" each other) or **intensify an existing aspect** (George AATP1 ch. 53).

| Relationship | Rule | Pairs | Source and notes |
|---|---|---|---|
| **Antiscia** (equal daylight; "beholding" and "of equal power" in Ptolemy and Lilly) | Mirror across the Cancer–Capricorn (solstice) axis. λ′ = (180° − λ) mod 360. Sign index s′ = (5 − s) mod 12; degree within sign d′ = 30 − d | Gemini–Cancer, Taurus–Leo, Aries–Virgo, Pisces–Libra, Aquarius–Scorpio, Capricorn–Sagittarius | Lilly CA (table); Ptolemy *Tet.* I.15 via George. Acts like a conjunction or a hidden connection |
| **Contra-antiscia** (equal ascension, equal declination of opposite sign) | Mirror across the Aries–Libra axis. λ″ = (360° − λ) mod 360. s″ = (11 − s) mod 12 | Aries–Pisces, Taurus–Aquarius, Gemini–Capricorn, Cancer–Sagittarius, Leo–Scorpio, Virgo–Libra | Lilly (contrantiscion is "of the nature of" a square or opposition). George: these pairs share **ascensional times**, so aversion is mitigated ("reluctant conjunction"). Ptolemy *Tet.* I.14 calls exactly these pairs **commanding/obeying** |
| **Same domicile lord** | — | Aries–Scorpio, Taurus–Libra, Gemini–Virgo, Sagittarius–Pisces, Capricorn–Aquarius (and the Cancer–Leo luminaries) | George AATP1. Mitigates aversion (Aries–Scorpio, Taurus–Libra, Capricorn–Aquarius); intensifies the squares (Gemini–Virgo, Sagittarius–Pisces) |
| **Seeing and perceiving** (whole-sign version) | Signs flanking Cancer or Capricorn at equal sign-distance | Gemini–Leo, Taurus–Virgo, Aries–Libra, Scorpio–Pisces, Sagittarius–Aquarius | George AATP1 (following Paulus). **Differs from the Ptolemy/Lilly antiscia pairs above.** George says these later became the model for antiscia |
| **Commanding and obeying / "hearing"** (whole-sign version) | Signs flanking Aries or Libra at equal sign-distance; the summer-half sign commands | Taurus→Pisces, Gemini→Aquarius, Cancer→Capricorn, Leo→Sagittarius, Virgo→Scorpio, (Aries→Libra) | George AATP1. **Conflicts with Ptolemy *Tet.* I.14**, whose commanding/obeying pairs are the equal-ascension pairs (Taurus–Aquarius etc.), not Taurus–Pisces. George cites Ptolemy while listing the flanking pairs, so be explicit about which scheme you use |

**Agent rule:** use antiscia (degree-based, Lilly) in horary and Renaissance-style work. Use George's sign-based sympathies when doing Hellenistic whole-sign testimony. Mention these only as secondary links.

---

## 6. Sign-by-sign profiles

**Read profiles as stellium portraits.** Tierney writes his sign portraits for people with **several planets** in the sign (especially Sun, Moon, Mercury, Venus or Mars), not for the Sun alone (Tierney AAZ, OCR p.24); the same caution applies to the keywords below. A lone Sun in a sign rarely shows the full portrait.

**Key to sources:** Mod keywords are a synthesis of Banzhaf, Parker, Oken, Herring and Avelar's "character" lines. "Moon (Forrest)" comes from *The Book of the Moon* (goal / need / shadow). "Ascendant (Mason)" gives Mason's mentality keywords and selected appearance cues from *You and Your Ascendant*. Appearance cues are traditional descriptions, modified by planets on the Ascendant and the ruler's condition (Mason). Use them gently and never as assertions about a client's body.

**What the three keys mean, and where authors differ:**
- **Ascendant:** the approach to life, the body and appearance, first reactions, the persona and "how one meets life" (Sasportas; Mason). [Trad] the Ascendant (*horoskopos*) is the native's life and body; "horoscope" in old texts means the rising sign (Avelar).
- **Sun:** identity, purpose, vitality. **Moon:** emotional needs, instinctive responses, the body's rhythms, home and nurturing.
- **Disagreement:** **Parker** notes that the Ascendant was traditionally "the outward you". Because Sun-sign astrology is now so popular, the Sun sign often describes the self people meet first, while the rising sign is "the you known by parents or lovers". **Mason** treats the Sun as the internal influence that plans and the Moon as the external influence through which one acts. Hold these as lenses, not laws.
- **"Born on the cusp"** (Parker): a planet is in one sign or the other, so there is no blend. If both signs feel familiar, look at Mercury and Venus in the neighbouring sign. Compute the exact position with the engine's `chart` command.

### ♈ Aries
- **Core:** initiation, will, courage, the first impulse. "I am".
- **Mod +:** pioneering, direct, energetic, honest, competitive, self-starting. **Mod −:** impatient, rash, combative, self-centred, finishes poorly.
- **Trad (Lilly):** masculine, diurnal, movable, equinoctial, eastern, choleric, bestial, "luxurious, intemperate, violent".
- **Moon (Forrest):** goal is courage and the ability to claim one's rights. Need is victory. Heals through regular adventures that conquer fear. Shadow: rage, insensitivity.
- **Ascendant (Mason):** hasty, impatient, quick-tempered, brash, optimistic. Cues: a mark or scar on the head or face, ruddy complexion, reddish glint to the hair, strong brows, brisk walk "leading with the head". Suited to fast-decision work: emergency services, military, sales.

### ♉ Taurus
- **Core:** stability, sensual embodiment, value, possession. "I have".
- **Mod +:** steady, patient, loyal, practical, sensual, productive. **Mod −:** stubborn, possessive, inert, overindulgent.
- **Trad:** feminine, nocturnal, fixed, southern, melancholic, bestial. Lilly says a significator here makes a person "steadfast and resolved".
- **Moon (Forrest):** goal is grounding, calm and centring. Need is attunement to the inner animal. **Note:** the extracted text of Forrest's Taurus entry has its "Secret" and "Shadow" fields muddled with the Aries entry. The shadow consistent with his scheme is rigidity and boredom.
- **Ascendant (Mason):** cautious, deliberate, stable, dependable. Cues: short thick neck, solid fleshy build, broad shoulders, dimples or a cleft chin, curly hair.

### ♊ Gemini
- **Core:** curiosity, communication, connection, duality. "I think".
- **Mod +:** versatile, witty, articulate, adaptable, sociable. **Mod −:** scattered, superficial, nervous, inconsistent.
- **Trad:** masculine, diurnal, common or double-bodied, human, barren, western, sanguine. Voice: Frawley says loud-voiced.
- **Moon (Forrest):** goal is a wide-open mind and one's own voice. Need is stimulation and novelty. Shadow: distraction, "living from the neck up".
- **Ascendant (Mason):** witty, intelligent, spontaneous, cunning. Cues: tall and slender, long limbs and fingers, quick expressive eyes, restless hands.

### ♋ Cancer
- **Core:** belonging, nurture, protection, memory, home. "I feel".
- **Mod +:** caring, tenacious, intuitive, loyal, imaginative. **Mod −:** moody, clinging, defensive, over-protective, indirect.
- **Trad:** feminine, nocturnal, cardinal (tropical), northern, phlegmatic, fruitful, mute.
- **Moon (Forrest):** goal is healing power, first inward then outward. Need is safety, quiet and home. Shadow: fearful withdrawal, hiding behind care-giving.
- **Ascendant (Mason):** imaginative, hypersensitive, nurturing, insecure. Cues: round face, pale complexion, top-heavy build, a rolling or sideways gait.

### ♌ Leo
- **Core:** self-expression, creativity, heart, dignity. "I will".
- **Mod +:** generous, warm, loyal, creative, confident, dramatic. **Mod −:** proud, vain, domineering, needy of applause.
- **Trad:** masculine, diurnal, fixed, eastern, choleric, bestial, **feral**, barren, commanding. Lilly: "the only house of the Sun".
- **Moon (Forrest):** goal is spontaneous, confident self-expression. Need is appreciation and attention. Shadow: self-importance.
- **Ascendant (Mason):** impulsive, dramatic, temperamental, purposeful, trustworthy. Cues: upright carriage, broad shoulders, upper torso larger than the lower, a full neck, a mane-like hairline that recedes later in life.

### ♍ Virgo
- **Core:** discernment, skill, service, refinement, health. "I analyse".
- **Mod +:** precise, modest, helpful, practical, methodical. **Mod −:** critical, anxious, perfectionist, petty.
- **Trad:** feminine, nocturnal, common, southern, melancholic, human, barren.
- **Moon (Forrest):** goal is perfecting a skilful service. Need is to make something a little better. Shadow: crippling criticism of self and others.
- **Ascendant (Mason):** methodical, discriminating, critical, conservative. Cues: neat small features, long body, slim face, head tilted while listening.

### ♎ Libra
- **Core:** balance, relationship, fairness, beauty. "I balance".
- **Mod +:** diplomatic, gracious, just, artistic, cooperative. **Mod −:** indecisive, people-pleasing, conflict-avoidant, vain.
- **Trad:** masculine, diurnal, cardinal (equinoctial), western, sanguine, human.
- **Moon (Forrest):** goal is serenity and the release of tension. Need is harmony. Shadow: too much compromise, dithering, codependency.
- **Ascendant (Mason):** impartial, just, diplomatic, considerate. Cues: well-balanced features, a dimple or cleft, clear skin, a "cupid's-bow" mouth.

### ♏ Scorpio
- **Core:** depth, intensity, merger, power, transformation. "I desire".
- **Mod +:** penetrating, loyal, resourceful, courageous, emotionally honest. **Mod −:** secretive, jealous, vindictive, controlling.
- **Trad:** feminine, nocturnal, fixed, northern, phlegmatic, fruitful, mute. Ruled by Mars (modern: Pluto).
- **Moon (Forrest):** goal is honest connection with strong emotion. Need is to get to the bottom of things. Shadow: moodiness, isolation, self-absorption.
- **Ascendant (Mason):** penetrating, calculating, forceful, secretive, suspicious. Cues: robust build, a prominent nose, dark piercing eyes, heavy brows.

### ♐ Sagittarius
- **Core:** meaning, exploration, faith, philosophy, freedom. "I see" or "I aim".
- **Mod +:** optimistic, adventurous, frank, generous, philosophical. **Mod −:** tactless, dogmatic, restless, over-promising.
- **Trad:** masculine, diurnal, common, eastern, choleric. The first half is human (Avelar) and the last half bestial or feral (Lilly).
- **Moon (Forrest):** goal is broad experience digested into meaning. Need is to divine life's meaning. Shadow: opinion, dogmatism, irresponsibility.
- **Ascendant (Mason):** honest, frank, outspoken, curious, direct. Cues: tall, long-limbed, a forward lean when talking.

### ♑ Capricorn
- **Core:** structure, ambition, responsibility, mastery over time. "I use".
- **Mod +:** disciplined, reliable, strategic, patient, dry-witted. **Mod −:** rigid, pessimistic, status-driven, cold.
- **Trad:** feminine, nocturnal, cardinal (tropical), southern, melancholic, bestial. Lilly: "the last face of Capricorn" signifies a place among ships.
- **Moon (Forrest):** goal is integrity and great works. Need is achievement and respect. Shadow: time-serving despair, futility.
- **Ascendant (Mason):** cautious, persistent, practical, enduring, ambitious. Cues: thin and bony, angular face, narrow chest, a halting walk.

### ♒ Aquarius
- **Core:** individuality within the collective, ideals, innovation, detachment. "I know".
- **Mod +:** original, humanitarian, independent, inventive, loyal to principle. **Mod −:** contrary, aloof, dogmatic about "freedom", erratic.
- **Trad:** masculine, diurnal, fixed, western, sanguine, human. Ruled by Saturn (modern: Uranus).
- **Moon (Forrest):** goal is individuation outside consensus reality. Need is freedom of thought and action. Shadow: coldness, dissociation.
- **Ascendant (Mason):** stubborn, witty, curious, intellectual. Cues: upright carriage, clear or pale complexion, angular profile.

### ♓ Pisces
- **Core:** compassion, dissolution, imagination, transcendence. "I believe".
- **Mod +:** empathic, artistic, spiritual, adaptable, kind. **Mod −:** escapist, confused, self-sacrificing, easily led.
- **Trad:** feminine, nocturnal, common or double-bodied, northern, phlegmatic, fruitful, mute. Ruled by Jupiter (modern: Neptune).
- **Moon (Forrest):** goal is transparency of ego and surrender to spirit. Need is contact beyond material rationality. Shadow: dissipation, dreaming life away.
- **Ascendant (Mason):** emotional, sensitive, psychic, mediumistic. Cues: dreamy or heavy-lidded eyes, pale complexion, head often down when walking.

**Ascendant method (Mason):** before using an Ascendant description, check in this order. (1) Planets within 5° of the Ascendant. A planet in the 1st acts outwardly; one in the 12th but conjunct the Ascendant acts inwardly and emotionally. (2) Planets aspecting the Ascendant degree (7° orb for the luminaries, 5° for others). (3) Planets in the 1st house. (4) The Ascendant ruler's house (where life pulls the native), sign (motivation) and aspects. (5) The decanate and "dwad" (2½° twelfth-part) rulers. (6) The Sun and Moon by house, sign and aspect.

---

## 7. Decans and faces

There are 36 ten-degree segments: decan index f = floor(λ / 10), from 0 to 35. Decan within sign k = floor(d / 10), from 0 to 2. Two different rulership systems share the name. **Always say which one you mean.**

### 7.1 Chaldean faces [Trad] (Ptolemy, Lilly, Avelar)
Faces cycle through the Chaldean order starting with **Mars at 0° Aries**: ruler = C[f mod 7], where C = [Mars, Sun, Venus, Mercury, Moon, Saturn, Jupiter] (Avelar).

| Sign | 0–10° | 10–20° | 20–30° |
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

- The face is the weakest essential dignity (+1 in Lilly's scoring; see `dignities.md`). Avelar uses faces to refine the behaviour of the Ascendant and Sun.
- The Mars–Sun–Venus run repeats exactly at Scorpio. That is a check that your cycle is correct.

### 7.2 Triplicity decans [Mod] (Cornelia Jones; Avcin; Mason)
Decan k of sign s is "sub-ruled" by the sign (s + 4k) mod 12, which is the same element taken in zodiacal order. Its ruler is that sign's (modern) ruler.

| Sign | 1st decan (0–10°) | 2nd (10–20°) | 3rd (20–30°) |
|---|---|---|---|
| Aries | Aries / Mars | Leo / Sun | Sagittarius / Jupiter |
| Taurus | Taurus / Venus | Virgo / Mercury | Capricorn / Saturn |
| Gemini | Gemini / Mercury | Libra / Venus | Aquarius / Uranus (trad: Saturn) |
| Cancer | Cancer / Moon | Scorpio / Pluto (trad: Mars) | Pisces / Neptune (trad: Jupiter) |
| Leo | Leo / Sun | Sagittarius / Jupiter | Aries / Mars |
| Virgo | Virgo / Mercury | Capricorn / Saturn | Taurus / Venus |
| Libra | Libra / Venus | Aquarius / Uranus (Saturn) | Gemini / Mercury |
| Scorpio | Scorpio / Pluto (Mars) | Pisces / Neptune (Jupiter) | Cancer / Moon |
| Sagittarius | Sagittarius / Jupiter | Aries / Mars | Leo / Sun |
| Capricorn | Capricorn / Saturn | Taurus / Venus | Virgo / Mercury |
| Aquarius | Aquarius / Uranus (Saturn) | Gemini / Mercury | Libra / Venus |
| Pisces | Pisces / Neptune (Jupiter) | Cancer / Moon | Scorpio / Pluto (Mars) |

- **Cornelia Jones:** the decan ruler acts as a sub-ruler or co-ruler and works "similar to the conjunction". It is especially useful for the **progressed Ascendant**: the progressed Ascendant's decan ruler colours that period. Example: progressed Ascendant at 15° Virgo means a Saturn decan, so duty, patience and hard-won achievement.
- **Avcin** (*Astrological Secrets of the Decans*): sign-by-decan character portraits (men and women separately) using the triplicity scheme with modern rulers, keyed to **calendar dates for the Sun**. **Caveats:** (1) her date ranges are approximate. Always use the Sun's actual degree from the engine, because the Sun's ingress date shifts by a day or so between years. (2) Her Cancer 3rd decan text cites "Aquarius" alongside Neptune and Jupiter, which is inconsistent with the triplicity scheme (it should be Pisces); treat it as an error. (3) The book also contains fatalistic mundane material (eclipses "causing" deaths and disasters); do not reuse it.
- **Provenance:** the BPSH compiler notes that the same-element (triplicity) decan scheme matches Indian practice, whereas the Greek faces follow the Chaldean order (§7.1). Use the triplicity decans only as modern Western colour, never for dignity scoring (`dignities.md`). The extra-zodiacal "decanate constellations" in the same compilation are not used here.
- **Mason** uses the decan and dwad (2½° twelfth-part) of the **Ascendant** as "close underlying factors". The dwad of degree d is the sign (s + floor(d / 2.5)) mod 12. Mason warns that a birth-time error of a minute or two can change the dwad.

### 7.3 Which system to use
- Traditional or horary readings: **Chaldean faces**.
- Modern Sun-sign or Ascendant flavour: **triplicity decans** (Jones, Avcin, Mason).
- Egyptian decan images, Picatrix images and lunar mansions are outside this file.

---

## 8. Critical and anaretic degrees

### 8.1 The lunar-mansion "critical degrees" [Mod/Trad hybrid]
These are derived from the 28 lunar mansions: 360° / 28 = 12°51′26″ per mansion, starting at 0° Aries. The boundaries fall at:

| Mode | Exact points (Oken) | As an "ordinal degree" (Hickey; *A Spiritual Approach to Astrology*) | As usually printed (Rushman) |
|---|---|---|---|
| Cardinal | 0°00′, 12°51′, 25°43′ | 1°, 13°, 26° | 0°, 13°, 26° |
| Fixed | 8°34′, 21°26′ | 9°, 21° (Hickey says 9° and 21°) | 8–9°, 21–22° |
| Mutable | 4°17′, 17°09′ | 4°, 17° | 4°, 17° |

- **Why the numbers differ:** 12°51′ lies *in* the 13th degree, so an author counting ordinal degrees writes "13°". Rushman's 0/13/26 mixes the two conventions. Decide by the actual longitude: an orb of about **1°** around the exact points (Oken).
- **Oken** is "not fully convinced" these matter in Western astrology and lists them for research. **Rushman** found natal planets on critical degrees became strong life issues. Hickey adds 15° of fixed signs as karmically strong. **Present them as minor emphasis, never as fate.**

### 8.2 Anaretic and early degrees
- **29° of any sign ("anaretic"):** a sense of culmination, urgency, completion, "too late" (Hampar, elections), "degrees of expiation" (Hickey). Rushman: a natal planet at 29° gets extra focus in its affairs.
- **0° of a sign:** fresh and premature, "too early" (Hampar). Hampar's electional rule is to avoid 0° and 29° on angles or for key planets.
- **Lilly (horary consideration before judgement):** an Ascendant in very early degrees, especially in signs of short ascension, warns that the question may be premature. Late degrees (27°+) mean the matter is already decided. Those strictures are horary-specific (Lilly CA; Frawley), and this skill has no horary file.
- **Hampar's "malefic degrees"** for elections: 24° Taurus, 29° Taurus, 19° Scorpio, which she says signify instability. She gives no rationale, but these are probably fixed-star positions; see `fixed-stars.md`.
- **Avelar Appendix 3** lists other medieval degree qualities: masculine/feminine, light/dark/smoky/void, pitted (*puteal*), azemene and fortunate degrees. These are tables of minor use; consult Avelar before using them.
- **Do not use Lilly's light/dark/smoky/void degrees on people.** Lilly (CA, "Use of the Table" after the table of essential dignities) reads them as complexion and looks (light = fairer, dark = darker or "more deformed") and, for void degrees on the Ascendant or Moon, as weak understanding. That judges appearance, skin colour and intelligence: obsolete and offensive. Mention only as history if asked (also flagged in `horary.md` §16; azemene degrees are in `medical.md` §5).

---

## 9. Degree-symbol systems (Sabian symbols, Leinbach)

### 9.1 What they are
- **Sabian symbols:** 360 images received in 1925 by the clairvoyant Elsie Wheeler, working blind from shuffled cards with Marc Edmund Jones (Rudhyar, *An Astrological Mandala*, preface). Jones published them with interpretations (*The Sabian Symbols in Astrology*, 1953): each has a keyword plus a positive and negative expression. **Rudhyar** reinterpreted them as a 360-phase cyclic process built from five-degree sequences grouped into 15-degree "scenes" (*An Astrological Mandala*). **Lynda Hill** (*360 Degrees of Wisdom*) gives a modern commentary with oracle-style use.
- **Leinbach** (*Degrees of the Zodiac*): a separate, non-Sabian system of degree delineations (character and talent notes per degree), numbered **0–29**.

### 9.2 Numbering rule (important)
- **Sabian (Jones, Rudhyar, Hill): round *up*.** Symbol number = floor(d) + 1, where d is the degree within the sign. So 0°01′–1°00′ Aries is **Aries 1** and 27°15′ Pisces is **Pisces 28**. Jones: measure "from Aries 0°1′ to Aries 1°0′ for Aries 1". Hill: even 27°00′ Pisces reads as Pisces 28. The only edge case is an exact whole degree with 0′: by Jones's rule, d = 5°00′00″ belongs to symbol 5, not 6. Software that shows rounded positions can hide this, so use full precision.
- **Leinbach: do *not* round up.** Her headings run "0 ARIES" to "29 PISCES", so use floor(d) as printed.
- **Hill's tip:** also read the degree before (the karmic or "south node" flavour) and the degree after.
- **Jones's own rule: read each symbol with its polar degree** (the same number in the opposite sign). The pair
  illuminate each other, which is how bleak-looking images balance out: Taurus 5, a widow at an open grave, pairs with
  Scorpio 5, a massive rocky shore (stability). The symbols are meant to be neutral and apply to any point (planet,
  cusp, node, lot, transiting or progressed position) (Jones SS, ch.11).
- **Leinbach** reads the exact degree as printed (1°00′–1°59′ = 1). A Moon in the last few minutes of a degree already
  shows the next degree, and a slow planet progressing into the next degree adds that degree's tone (Leinbach DoZ p.12).
- **Jones's caution:** the symbols are "speculative vignettes", a species of poetry. They are not mechanical predictions.

### 9.3 How to use them in a reading
1. Look up the symbols for the **Ascendant, MC, Sun and Moon** first, then any planet the client asks about or any planet at a station.
   **Leinbach's order** for her degree system: Sun and Ascendant degrees first, then the Moon, then the planets ruling
   the Sun's sign and the Ascendant's sign, then the four angles, then the other cusps (which can tell twins apart). A
   talent needs several degrees agreeing; one degree is never enough. Where her six sources disagreed on a degree,
   treat it as weak and dependent on the rest of the chart (Leinbach DoZ p.11).
2. Read the image as a metaphor for the *quality* of that factor. Combine it with the planet, sign and house meanings; never replace them.
3. Prefer one or two symbols that resonate over a list of ten.
4. For progressions and transits, Jones says the symbol is "in full force" from the crossing of the x°01′ point until the next.
5. **Rudhyar's context for one symbol** (Rudhyar AM, contents and Part One): the 360 degrees form a ritual drama of
   **4 Acts** (Differentiation Aries–Gemini, Stabilization Cancer–Virgo, Group-Integration Libra–Sagittarius,
   Capitalization Capricorn–Pisces), each of **6 Scenes** of 15° (Aries 1–15 Desire, 16–30 Potency; Taurus
   Substantiation / Confirmation; Gemini Discovery / Exteriorization; Cancer Decision / Consolidation; Leo Combustion /
   Release; Virgo Characterization / Education; Libra Transfiguration / Reconstruction; Scorpio Communion / Faith;
   Sagittarius Abstraction / Transference; Capricorn Crystallization / Group-Performance; Aquarius Contribution /
   Management; Pisces Federation / Perpetuation). Each Scene runs three five-degree sequences at three levels:
   **actional (1st–5th degree of the half-sign), emotional-cultural (6th–10th), individual-mental (11th–15th)**. Each
   five-step sequence moves roughly thesis → contrast → result → technique → synthesis. Read a symbol by its step and
   level, together with its neighbours.
6. **Rudhyar's "cross" (WHAT / WHERETO / HOW / WHY)** [Mod, optional]: for a key degree (an oracle-drawn symbol, or
   the Ascendant) also read the degree **+180°** (WHERETO: the outcome to work toward), **+90°** (HOW: how to act; the
   IC of an equal-house chart from that degree) and **+270°** (WHY: the ultimate purpose). In a birth chart this maps to
   Asc, Desc, IC, MC (Rudhyar AM, Part Four).
7. **Other Jones uses [Mod]:** the day's tone from the Sabian degree of the Sun at local sunrise and of the Moon at
   moonrise; the personally significant days come when a transiting or eclipse position falls within **60–90′** of
   a natal planet's degree or its opposite (ch.8, with Truman examples); in horary the **Moon's** symbol is primary (ch.9);
   candidate Asc/MC degrees can be tested against the life during rectification (ch.10).

### 9.4 Where to find the text (do not reproduce the symbols; read them locally)
Text cache: `~/.t3/projects/fortunetellingskills/.cache/text/`. Uppercase sign names unless stated otherwise.

| Source | File | Grep pattern (example: Scorpio 9 Sabian; 8° Scorpio Leinbach) | Notes |
|---|---|---|---|
| Jones, *Sabian Symbols in Astrology* (OCR, best) | `795325782-The-Sabian-symbols-in-astrology-Jones-Marc-Edmund.pdf_by_PaddleOCR-VL-1.5.txt` | `grep -n "^SCORPIO 9 " FILE` | One paragraph per symbol (image, commentary, KEYWORD, positive/negative). 355 of 360 match the line-start pattern. If there is no hit, use `grep -n -i "SCORPIO 9\b"` |
| Jones (plain extraction) | `795325782-The-Sabian-symbols-in-astrology-Jones-Marc-Edmund.txt` | `grep -n -E "^SCORPIO 9[. ]" FILE` | Wrapped lines; read about 20 lines after the hit |
| Rudhyar, *An Astrological Mandala* (OCR) | `301700103-An-Astrological-Mandala-Cycles-of-Transformation-Dane-Rudhyar.pdf_by_PaddleOCR-VL-1.5.txt` | `grep -n "(SCORPIO 9°)" FILE` | Headings read "PHASE 219 (SCORPIO 9°): A DENTIST AT WORK." Phase number = 30·s + n. Read about 15 lines; keyword in caps at the end |
| Lynda Hill, *360 Degrees of Wisdom* | `_OceanofPDF.com_360_degrees_of_wisdom_-_Lynda_Hill.txt` | `grep -n -E "\bScorpio 9\b" FILE` | Title case. The marker sits in the right margin *after* the symbol title, so read about 10 lines before and 60 after. Skip the preface hits (lines < 1000) |
| Leinbach, *Degrees of the Zodiac* | `AR___OceanofPDF.com_Degrees_Of_The_Zodiac_-_Esther_V_Leinbach.txt` (duplicate: `757645459-OceanofPDF-com-Degrees-of-the-Zodiac-Esther-v-Leinbach.txt`) | `grep -n -E "^\s*8 SCORPIO:" FILE` | All 360 headings are "N SIGN:" with N from 0 to 29. Read to the next heading |

Example workflow for a planet at 8°23′ Scorpio: Sabian = **Scorpio 9** (Jones, Rudhyar, Hill); Leinbach = **8 SCORPIO**. Run the greps, read the passages, and paraphrase in one or two sentences.

---

## 10. Synthesis guidance and pitfalls

- **Weighting:** sign alone is weak testimony. In traditional work, what matters most is the planet's dignity in the sign and its dispositor's condition. In modern work, the Sun, Moon and Ascendant signs carry the most weight, then the signs of Mercury, Venus and Mars. Outer-planet signs are generational.
- **Stelliums:** three or more planets in one sign make that sign's themes, and its ruler, a chart signature. The sign's ruler then becomes a key planet.
- **Empty signs** are not "missing" qualities. Look to the sign's ruler and the house it rules.
- **Intercepted signs** (quadrant houses only) are discussed in `houses.md`.
- **Sign versus constellation:** tropical signs are not the visible constellations. They have drifted about 24° apart through precession (Avelar). If a user asks about "13 signs" or Ophiuchus, explain the difference; this skill uses tropical signs only.
- **Southern hemisphere:** the seasonal symbolism (Aries = spring) is inverted, and the long/short ascension classification reverses. Sign meanings are normally kept as they are.
- **Do not stereotype:** physical and character "types" are probabilistic tendencies in old texts. Phrase them as "traditionally associated with …".
- **Ethics:** sign-based body associations are for symbolic description only. Do not diagnose or predict illness.

---

## 11. Sources

| Shorthand | Work | Local file (in `.cache/text/`) |
|---|---|---|
| SRB | "Steps in Forecasting Events" (anonymous, in a Solar Return compilation), p.1 | `257251783-119277629-Solar-Return-Book-pdf.txt` |
| Avelar | Avelar & Ribeiro, *On the Heavenly Spheres* | `518684605-Helena-Avelar-Luis-Ribeiro-On-the-Heavenly-Spheres-a-Treatise-on-Traditional-Astrology.txt`; `AR___OceanofPDF.com_On_the_Heavenly_Spheres_-_Helena_Avelar.txt` |
| Lilly CA | William Lilly, *Christian Astrology* vol. 1 | `108678613-Christian-Astrology-Vol-1-William-Lilly.txt` |
| Frawley | John Frawley, *The Horary Textbook* | `498208551-The-Horary-Textbook-by-John-Frawley-Z-lib-org.txt` |
| George AATP1 | Demetra George, *Ancient Astrology in Theory and Practice* vol. 1 (ch. 53, sign-based sympathies) | `Ancient_astrology_-_demetra_George_Vol_1.txt` |
| Houlding | Deborah Houlding, *The Houses: Temples of the Sky* | `AR___OceanofPDF.com_Houses_-_Deborah_Houlding.txt` |
| Sasportas | Howard Sasportas, *The Twelve Houses* (natural zodiac discussion) | `Howard-Sasportas-The-Houses.txt` |
| Mason | Sophia Mason, *You and Your Ascendant* | `625314868-Book-1998-Sophia-Mason-You-and-Your-Ascendant.txt` |
| Forrest Moon | Steven Forrest, *The Book of the Moon* | `AR___OceanofPDF.com_The_Book_of_the_Moon_-_Steven_Forrest.txt` |
| Parker | Julia & Derek Parker, *Parker's Astrology* (DK 2007) | `510191106-Parker-Julia-Parker-Derek-Astrology-DK-2007.txt` (also `AR___OceanofPDF.com_Parkers_Astrology_-_Julia_Parker.txt`) |
| Banzhaf | Banzhaf & Haebler, *Keywords for Astrology* | `AR___OceanofPDF.com_Keywords_for_Astrology_-_Hajo_Banzhaf_Anna_Haebler.txt` |
| Oken | Alan Oken, *Alan Oken's Complete Astrology* | `AR___OceanofPDF.com_Alan_Okens_Complete_Astrology_-_Alan_Oken.txt` |
| Herring | Amy Herring, *Essential Astrology* | `AR___OceanofPDF.com_Essential_Astrology_-_Amy_Herring.txt` |
| Hickey | Isabel Hickey, *Astrology: A Cosmic Science* | `AR___OceanofPDF.com_Astrology_a_cosmic_science_-_Isabel_M_Hickey.txt` |
| Rushman | Carol Rushman, *The Art of Predictive Astrology* | `AR___OceanofPDF.com_The_Art_of_Predictive_Astrology_Forecasting_Your_Life_Events_-_Carol_Rushman.txt` |
| Hampar | Joann Hampar, *Electional Astrology* | `728496408-Electional-Astrology-The-Art-of-Timing-Joann-Hampar-2005-...txt` |
| Spiritual Approach | *A Spiritual Approach to Astrology* (critical-degree keywords) | `201419935-A-spiritual-approach-to-astrology-pdf.txt` |
| Avcin | Şifa Avcın, *Astrological Secrets of the Decans* | `506976041-Astrological-Secrets-of-the-Decans.txt` |
| C. Jones | Cornelia Jones, "Decans in Astrology – Planetary Rulers" | `73818705-Decans-in-Astrology-by-Cornelia-Jones.txt` |
| Jones SS | Marc Edmund Jones, *The Sabian Symbols in Astrology* | `795325782-The-Sabian-symbols-in-astrology-Jones-Marc-Edmund.pdf_by_PaddleOCR-VL-1.5.txt` |
| Rudhyar AM | Dane Rudhyar, *An Astrological Mandala* | `301700103-An-Astrological-Mandala-Cycles-of-Transformation-Dane-Rudhyar.pdf_by_PaddleOCR-VL-1.5.txt` |
| Hill | Lynda Hill, *360 Degrees of Wisdom* | `_OceanofPDF.com_360_degrees_of_wisdom_-_Lynda_Hill.txt` |
| Leinbach (DoZ) | Esther V. Leinbach, *Degrees of the Zodiac* | `AR___OceanofPDF.com_Degrees_Of_The_Zodiac_-_Esther_V_Leinbach.txt` |
| George HAC | Demetra George, *Elements of Hellenistic Astrology*, Hellenistic Astrology Course 2007, Module I Lesson 3 ("A Hellenistic View of Zodiacal Signs") | `391637417-h3l3nistic-astrology.txt` |
| George AAS | Demetra George, *Astrology and the Authentic Self* (e-book pagination) | `AR___OceanofPDF.com_Astrology_and_the_Authentic_Self_-_Demetra_George.txt` |
| Tierney AAZ | Bil Tierney, *All Around the Zodiac* (tesseract OCR; page = one OCR spread of two printed pages) | `_OceanofPDF.com_All_Around_The_Zodiac_-_Bil_Tierney.ocr.txt` |
| BPSH | Planets in signs and houses compilation (decanate section; Western material only) | `476021999-Book-planets-in-signs-houses.txt` |

**Unusable source:** the file `AR___OceanofPDF.com_Moon_Signs_-_Donna_Cunningham.txt` (and apparently its PDF) actually contains a paranormal romance novel (*Coyote Moon* by Pat Cunningham), not Donna Cunningham's *Moon Signs*. Moon-sign keys above therefore use Forrest instead.
