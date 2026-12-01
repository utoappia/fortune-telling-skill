# Planets: Sun to Pluto

**Use this file when** you need what a planet *is* before you delineate it by sign, house or aspect: its traditional nature (temperament, benefic/malefic, sect, joy), its natural significations (people, body, professions, colours, metals), its modern psychological meaning, how fast it moves and when it stations, how to read retrograde and stationary planets, and whether it is oriental or occidental.
Dignity tables (domicile, exaltation, triplicity, terms, faces, scoring), combustion and cazimi orbs, and detailed sect, hayz, speed and phase scoring are in `dignities.md` (§§10–14). This file gives the interpretive background. Chiron, the lunar nodes, Lilith, asteroids and other minor bodies are in `minor-bodies.md`. Signs are in `signs.md` and houses in `houses.md`.

## Contents
1. Quick reference tables (nature, sect, joy, speed)
2. How to read a planet: the layered method
3. The seven traditional planets, one by one
4. The modern (outer) planets: Uranus, Neptune, Pluto
5. Rulerships at a glance: people, body, professions, colours, metals
6. Speed, stations and retrogradation (astronomy and numbers)
7. Interpreting retrograde and stationary planets (Trad, Inglis, Rudhyar & Rael, Schulman)
8. Planetary phase: oriental and occidental, morning and evening star, graded phase strength, lunar phase archetypes
9. Planetary periods and the ages of man (Ptolemy; Moore's modern variant)
10. Synthesis guidance and common pitfalls
11. Sources

---

## 1. Quick reference tables

### 1.1 Nature, sect, gender, benefic/malefic, joy [Trad]

| Planet | Temperament (primary qualities) | Benefic/malefic | Gender | Sect | Joy (house) | Notes |
|---|---|---|---|---|---|---|
| ☉ Sun | Hot and dry, but moderate (Avelar, Lilly) | Benefic by nature, harmful by conjunction (combustion) (Avelar) | Masculine | Diurnal; leads the day sect | 9th | Lilly: "equivalent to a fortune if well dignified" |
| ☽ Moon | Cold and moist (Lilly, Avelar); Ptolemy treats her as chiefly moist, slightly warming | Variable: more benefic when waxing, more malefic when waning (Avelar) | Feminine | Nocturnal; leads the night sect | 3rd | Her phase changes her temperament (see 8.4) |
| ☿ Mercury | Variable. Lilly: "of his own nature cold and dry". Some authors: dry when isolated (Avelar) | Takes on the nature of what it joins (benefic with benefics, malefic with malefics) | Neutral. Masculine as a morning star, feminine as an evening star (Ptolemy via Brennan HA) | Common to both. Diurnal when rising before the Sun, nocturnal when rising after it (standard Hellenistic rule) | 1st | The "messenger" that mixes significations |
| ♀ Venus | Lilly: "temperately cold and moist". Ptolemy and Avelar: moderately hot and moist (flagged by Avelar as a split among authors) | Lesser benefic | Feminine | Nocturnal | 5th | Disagreement: Lilly cold/moist, Ptolemy warm/moist |
| ♂ Mars | Excessively hot and dry (choleric) | Lesser malefic | Masculine (Ptolemy); see the sect conflict noted below | Nocturnal (its heat is tempered by the night) | 6th | Brennan HA notes masculine gender sits awkwardly with nocturnal sect |
| ♃ Jupiter | Temperately hot and moist (sanguine) | Greater benefic | Masculine | Diurnal | 11th | The temperate mediator between Saturn and Mars |
| ♄ Saturn | Excessively cold and dry (melancholic) | Greater malefic | Masculine | Diurnal (its cold is tempered by the day) | 12th | Slowest visible planet: time, old age, endings |

Notes and disagreements:
- **Why the malefics take these sects:** Saturn (cold) is placed in the day sect and Mars (hot) in the night sect so that each is *moderated*. The benefics are placed in the sect that *matches* their nature (Avelar; Brennan HA).
- **Greater versus lesser:** the slower planet in each pair is the "greater" one, because its effects last longer (Avelar).
- **Gender versus sect for Mars:** Ptolemy calls Mars masculine. Sect logic (nocturnal planets rejoice in feminine signs and as evening stars) suggests otherwise. Brennan HA thinks the gender list may come from the gods' names and predate the sect doctrine.
- **Joys:** the scheme above is the standard one (Paulus, Firmicus, Rhetorius, Olympiodorus). Manilius alone puts Venus's joy in the 10th and Saturn's in the 4th. Houlding defends that variant; Schmidt and Brennan treat it as aberrant (Brennan HA fn.). Use the standard scheme unless the user is explicitly following Manilius. Joys *by sign* are a different concept and are covered in `dignities.md`.

### 1.2 Sect quick test (computation)
1. **Day or night chart:** the Sun is above the horizon. Using ecliptic house position, Sun in houses 7–12 means a day chart. For precision, use the Sun's altitude: greater than 0° means day. Compute with the engine's `chart` command.
2. **Sect light:** Sun in a day chart, Moon in a night chart.
3. **Planets of the sect in favour:** in a day chart, the Sun, Jupiter and Saturn. In a night chart, the Moon, Venus and Mars. Mercury belongs to the day sect if it rises before the Sun (oriental) and to the night sect if it rises after the Sun (occidental). Many medieval authors instead use Mercury's hemisphere or the planets it aspects.
4. **Benefic of sect / malefic of sect:** day chart: Jupiter is the benefic of sect and Saturn the malefic of sect (tempered). Night chart: Venus and Mars. The malefic *contrary* to sect (Mars by day, Saturn by night) is the most problematic planet (Brennan, "Sect in Astrology"; George AATP1).
5. **Being "in sect"** in the stronger sense (hayz, which also needs a matching hemisphere and sign gender) is covered in `dignities.md`.

### 1.3 Speed and cycle summary (geocentric, approximate)

| Body | Mean daily motion | Typical range or maximum per day | Zodiac cycle | Time per sign | Retrograde |
|---|---|---|---|---|---|
| Moon | 13°10′36″ | about 11°40′ to 15°24′ (Avelar: 11°41′–15°23′; Lilly's maximum of 15°02′ is slightly low) | 27.3 d (sidereal); 29.5 d synodic | ~2.5 d | Never |
| Sun | 0°59′08″ | 0°57′10″ to 1°01′10″ (Avelar) | 1 yr | ~30.4 d | Never |
| Mercury | 0°59′08″ (mean = Sun's) | up to about 2°10′ (Avelar). **Lilly's "never more than 1°40′" is too low.** | ~1 yr | 14–30+ d (varies widely) | ~3× a year, ~21–24 d each |
| Venus | 0°59′08″ | up to about 1°16′ | ~1 yr | ~4–5 wk; up to ~4 months when it stations in a sign | every ~19 months (583.9 d), ~40–43 d |
| Mars | 0°31′27″ | up to about 0°47′ | ~1.9 yr (686 d sidereal) | ~6–7 wk, up to ~7 months when retrograde | every ~26 months (779.9 d), ~60–82 d |
| Jupiter | 0°04′59″ | up to about 0°14′ | 11.86 yr | ~1 yr | yearly (399 d), ~120 d |
| Saturn | 0°02′01″ | up to about 0°07′–0°08′ | 29.46 yr | ~2.5 yr | yearly (378 d), ~138–140 d |
| Uranus | ~0°00′42″ | up to ~0°04′ | 84 yr | ~7 yr | yearly (369.7 d), ~150–155 d |
| Neptune | ~0°00′22″ | up to ~0°02′30″ | ~165 yr | ~14 yr | yearly (367.5 d), ~158 d |
| Pluto | ~0°00′14″ (mean; highly eccentric orbit) | up to ~0°02′30″ | ~248 yr | ~12–31 yr (fastest in Scorpio/Sagittarius, slowest in Taurus) | yearly (366.7 d), ~160 d |

Sources: Lilly CA; Avelar (mean motions and maxima); Erlewine (synodic periods, days retrograde). The outer-planet speed figures are standard ephemeris values; check them against the engine. **Fast versus slow:** a planet moving faster than its mean motion is "swift" and acts more quickly and effectively; slower than mean is "slow", more protracted, and counted as a minor debility (Avelar; Lilly). Some authors also call a planet weak simply because it is slow, by analogy with Saturn (Avelar fn.).

---

## 2. How to read a planet: the layered method

Build every planetary delineation in this order. Each layer modifies the one before it.

1. **Essential nature** (this file): what the planet always signifies (Saturn = limits, time, separation; Venus = attraction, pleasure, harmony).
2. **Natal role:** sect status (of the sect or contrary to it), which houses it rules (by domicile lord), and any lots it rules. A planet's *rulerships* often say more about *what* it delivers than its natural meaning does. Example: Jupiter ruling the 8th in a night chart brings 8th-house topics, delivered in a Jupiterian way.
3. **Condition:** sign and dignity (`dignities.md`), house angularity (`houses.md`), speed and direction (section 6), solar phase (section 8), aspects (benefic or malefic testimony).
4. **Modern overlay [Mod]:** the psychological function (Venus = what I value and how I relate; Saturn = where I feel inadequate, defend myself, and eventually build mastery: Greene, *Saturn*).
5. **Synthesis:** a well-placed malefic tends to produce good results with friction. A badly placed benefic tends to promise more than it delivers (Avelar: "it all depends upon context").

**One-word modern keywords (Parker, DK):** Mercury: communication. Venus: harmony, unison. Mars: physical energy, sex drive. Jupiter: expansion, optimism. Saturn: limitation, self-control. Uranus: change (disruptive or sudden). Neptune: confusion, cloudiness, and also inspiration. Pluto: elimination. Use them as a starting point only.

Avelar's caution: benefic and malefic are *functional* terms from an agricultural model (heat plus moisture = growth; cold or dry excess = sterility), not moral judgements. In a reading, describe what a malefic does (cuts, delays, separates, tests) instead of announcing "bad luck". Excess of anything becomes malefic; moisture plus heat can rot.

---

## 3. The seven traditional planets

The format for each planet: traditional core, then dignified versus debilitated expression, then natural significations (Valens via Brennan HA, Lilly, Avelar), then modern psychological meaning, then a delineation hint.

### ☉ Sun
- **[Trad] Core:** light, vitality, the "giver of life", spirit or mind, authority, kingship, honour, fame, the father (Valens: kingship, authority, mind, intelligence, height of fortune, public affairs, father, master, notable figures). Moderate fire that illuminates, as opposed to Mars's fire that destroys (Avelar).
- **Dignified:** faithful, keeps promises, prudent judgement, majesty, generosity, wants honour and spends it freely (Lilly).
- **Debilitated:** arrogant, proud, domineering, restless, wasteful, entitled; "false nobility" (Lilly; Avelar).
- **Body (Trad):** heart, back, vital spirit, right eye of a man and left eye of a woman (Lilly). Valens: head, right eye, heart, life-breath, nerves.
- **People:** kings, rulers, magistrates, high officials, father figures. **Professions:** government, administration, leadership roles, goldsmiths (Avelar; Lilly).
- **[Mod] Psychological:** the conscious self, the sense of identity and purpose, the hero's journey (Greene and Sasportas); creative self-expression; what one wants to *become*. Evolutionary writers read the Sun as the core vitality one must feed.
- **Delineation hint:** in modern work the Sun's sign is the "Sun-sign" identity. In traditional work, judge the Sun's *condition* (sect light in day charts) for vitality, honour and the father.

### ☽ Moon
- **[Trad] Core:** the body and physical life, matter, growth and decay, change and fluctuation, the mother, women in general, the populace, the public (Avelar). Valens adds: the body, mother, conception, appearance, lawful marriage, nurse, the queen, mistress of the house, fortune, city, crowds, gains and expenditures, home, boats and travel.
- **Dignified:** gentle, likes novelty and change, adaptable, can learn any task; lives in the present (Avelar; Lilly).
- **Debilitated:** drifting, idle, inconstant, timid; in extreme cases a vagrant or drunkard (Lilly; Avelar).
- **Body:** stomach, breasts, womb, bodily fluids, brain (Lilly), left eye of a man and right eye of a woman. Valens: left eye, stomach, breasts, spleen, marrow.
- **People and professions:** sailors, fishers, travellers, carriers, midwives, nurses, housekeepers, brewers and sellers of drink (Avelar).
- **[Mod]:** emotional needs, instinctive responses, the habitual "comfort zone", early nurturing and the mother-imago, the body's rhythms (Forrest *Book of the Moon*: the Moon describes what one must do to be happy and healthy). [Evol] (Forrest): evolutionary goal, mood, reigning need, shadow (see `signs.md` 6.3).
- **Delineation hint:** in night charts the Moon is the sect light. Always note her phase (waxing or waning; section 8.4), her speed (a slow Moon is "like a retrograde planet" according to Lilly), and what she applies to next.
- **Natal void-of-course Moon [Mod, single source]:** one modern compilation reads it as sensitive, vulnerable, often intelligent, with "a spark of greatness" but unsettling to others (BPSH ch.31). The same text's advice about alcohol and drugs and its "eccentric or absent mother" claim are anecdotal: at most, raise them as a gentle question, never as a statement. VOC rules for horary and elections are in `horary.md` and `electional.md`.

### ☿ Mercury
- **[Trad] Core:** mind, speech, writing, number, commerce, exchange, travel, contracts, cunning, youth (Avelar; Lilly). Neutral: "with the good he is good, with the evil planets ill" (Lilly).
- **Dignified:** subtle, politic, eloquent, a disputant, curious about all learning, learns without a teacher (Lilly).
- **Debilitated:** a babbler or liar, tricky, an easily fooled know-it-all, mocking, scattered (Avelar; Lilly).
- **Body:** brain, nerves, tongue, hands and arms (Lilly lists "the animal spirit"); speech organs.
- **People and professions:** writers, philosophers, mathematicians, astrologers, merchants, secretaries, clerks, orators, ambassadors, teachers, printers, accountants, lawyers, messengers, and also thieves and swindlers (Avelar).
- **[Mod]:** the cognitive function: how one learns, perceives, speaks and connects (Sasportas, *Inner Planets*: Mercury as trickster, thief, magician and psychopomp, the go-between of conscious and unconscious).
- **[Mod] Rudhyar's phase types:** **Promethean** Mercury rises before the Sun (oriental or morning star): forward-looking, intuitive, eager for new data. **Epimethean** Mercury rises after the Sun (occidental or evening star): reflective, relies on precedent, analytical (Rudhyar & Rael, *Astrological Aspects*).
- **Delineation hint:** Mercury is never more than about 28° from the Sun, so Sun–Mercury aspects are limited to conjunction or none. Read Mercury mostly through its sign, phase and aspects.

### ♀ Venus
- **[Trad] Core:** love, desire, beauty, pleasure, adornment, music and the arts, friendship, harmony, marriage, women, fertility (Avelar). Valens (via Brennan) also gives her desire, love, mother, nurse and priestesshood.
- **Dignified:** peaceable, pleasant, cheerful, tidy, artistic (especially music), not quarrelsome; may avoid hard work and disputes (Lilly; Avelar).
- **Debilitated:** lazy, extravagant, licentious, vain, jealous, unfaithful, in bad company (Avelar).
- **Body:** throat, kidneys (Lilly: "reins"), womb and genitals, breasts, skin and complexion; Lilly's Venus diseases centre on the generative organs and kidneys.
- **People and professions:** musicians, singers, players, painters, jewellers, embroiderers, dressmakers, decorators, designers, perfumers, all beauty trades (Avelar).
- **[Mod]:** values and self-worth, what one finds attractive, capacity for relationship and pleasure, the "law of desire" (Sasportas, *Inner Planets*); the archetype of the feminine in Liz Greene's mythological reading (Aphrodite as "the Great Harlot", meaning her unashamed sensuality).
- **Delineation hint:** in a night chart Venus is the benefic of sect and gives more reliably. In a day chart her gifts are more ambivalent. Morning-star Venus (oriental) is traditionally more active and masculine; evening-star Venus is in her more natural feminine role (Avelar).

### ♂ Mars
- **[Trad] Core:** heat, cutting, separation, war, courage, competition, fire, iron, injuries, fevers, accidents, quarrels (Avelar; Lilly).
- **Dignified:** invincible in war, bold, confident, will not submit to anyone, risks himself, announces his actions (Lilly; Avelar).
- **Debilitated:** a braggart or bully, quarrelsome, rash, cruel, treacherous, thievish (Lilly).
- **Body:** gall bladder (choler), genitals, muscles, blood heat, fevers, burns and wounds; Lilly also gives the left ear.
- **People and professions:** soldiers and officers, police, surgeons, physicians, chemists, smiths and metalworkers, butchers, barbers, cooks and bakers, firefighters, athletes; in the negative, tyrants, executioners and thieves (Avelar; Lilly).
- **[Mod]:** drive, assertion, desire-as-pursuit, anger, sexual initiative, boundaries. Sasportas calls Mars "the henchman of the Sun": Mars is the energy that carries out the Sun's purposes. Read Mars with the Sun.
- **Delineation hint:** Mars contrary to sect (in a day chart) is the most difficult planet in the chart. Look at what it rules and where it is: those are the areas of conflict, cutting and accident. In a night chart Mars is the tempered malefic of sect.

### ♃ Jupiter
- **[Trad] Core:** growth, abundance, justice, law, religion, faith, generosity, honour, good fortune, friendship with the powerful (Avelar). Valens: begetting children, desire, love, alliances, knowledge, friendship with great men, gifts, profits, justice, governments.
- **Dignified:** magnanimous, faithful, modest, honourable, religious, charitable, just (Lilly).
- **Debilitated:** wasteful, hypocritical in religion, pompous, boasts of knowledge or status it lacks, careless (Avelar; Lilly).
- **Body:** liver, lungs, ribs, blood (Lilly's Jupiter diseases: liver, pleurisy, blood corruption).
- **People and professions:** judges, senators, lawyers, clergy and bishops, university people and students, councillors, cloth merchants (Lilly; Avelar).
- **[Mod]:** meaning, faith, optimism, expansion, the search for understanding, excess (Banzhaf: trust in life; Greene).
- **Delineation hint:** in a day chart Jupiter is the benefic of sect and the most reliable giver. Jupiter's sign position colours what *grows* in a life. A badly placed Jupiter can signify excess or misplaced trust instead of nothing at all.

### ♄ Saturn
- **[Trad] Core:** cold, limitation, time, old age, structure, endurance, isolation, loss, delays, the earth (agriculture, mining, building), death and endings (Avelar). Valens: pettiness, anxiety, solitude, deceit, depressions, obstacles, long punishments, imprisonment, sorrow, orphanhood; but also farmers, great reputation and notable rank, administering others' property.
- **Dignified:** profound, serious, reserved, patient, prudent, strategic, thrifty (Lilly; Avelar).
- **Debilitated:** envious, covetous, mistrustful, fearful, sordid, stubborn, malicious, never contented (Lilly).
- **Body:** spleen (Lilly), bones, teeth, skin, joints, chronic and cold diseases. Valens: legs, knees, tendons, bladder, kidneys and the hidden inner parts.
- **People and professions:** farmers, miners, builders, masons, potters, plumbers, sanitation workers, gravediggers, monks and recluses, the elderly, people of low status or in servitude (Avelar).
- **[Mod]:** Greene's reframing: Saturn is a *psychic process* by which pain, restriction and discipline can become means to greater consciousness. It marks where one feels inadequate, overcompensates, and can eventually achieve mastery. It is a teacher and initiator, not only the "old devil" (Greene, *Saturn*). Also: responsibility, boundaries, maturity, authority figures, fear.
- **Delineation hint:** a day-chart Saturn of sect is constructive though hard. A night-chart Saturn contrary to sect brings more privation. Saturn's house shows where effort is required and where results come late but last.

---

## 4. The modern planets [Mod/Evol]

Traditional astrology does not use Uranus, Neptune and Pluto as rulers or time lords. Avelar's Appendix 2 discusses them as optional additions. Modern practice assigns them as co-rulers (Uranus of Aquarius, Neptune of Pisces, Pluto of Scorpio). Because they move slowly, their **sign is generational**. Personalise them through **house, aspects to personal planets and angles, and rulership of angular cusps**.

| Planet | Discovered | Core principle | Psychological expression | Body (modern) | Representatives (Banzhaf) |
|---|---|---|---|---|---|
| ♅ Uranus | 1781 | Awakening, liberation, sudden change, individuation, originality | The urge to be free and different, flashes of insight, rebellion, nervous tension, discontinuity (Banzhaf: "the great liberator") | Nervous system, rhythm, discharge of tension | Inventors, technicians, pilots, revolutionaries, astrologers, eccentrics |
| ♆ Neptune | 1846 | Dissolution of boundaries, transcendence, imagination, longing | Idealisation, compassion, spiritual yearning, illusion, deception, escapism (Banzhaf: "cosmic antennae") | Pineal gland (Banzhaf); immune and diffuse conditions in modern medical astrology | Artists, musicians, mystics, healers, nurses, and also addicts and swindlers |
| ♇ Pluto | 1930 | Deep transformation, power, death and rebirth, the hidden | Compulsion, power and powerlessness, taboo, regeneration, crisis that renews (Banzhaf: "black gold of the alchemist") | Sexual organs, regenerative ability | Analysts, researchers, surgeons, and also dictators and demagogues |

- **Greene (*The Outer Planets and their Cycles*):** the outer planets express collective currents. An individual "carries" them for the generation, especially when they are angular or aspect the luminaries.
- **[Evol] (Jeff Green; Schulman):** Pluto marks the soul's evolutionary intention (see the Pluto and nodes material in `minor-bodies.md`).
- **Pitfall:** never build a personal reading on an outer planet's *sign* alone. Pluto in Libra is shared by everyone born over roughly a decade.

---

## 5. Rulerships at a glance [Trad]

Colours, places and minerals are used mainly in horary (descriptions of objects, places and people) and in electional and talismanic work (Avelar).

| Planet | Colours (Avelar; Lilly) | Metal | Stones (sample) | Places | Taste | Physical type (Avelar; for descriptions) |
|---|---|---|---|---|---|---|
| Saturn | Black, leaden grey, dark green, black mixed with yellow | Lead | Sapphire, onyx, jet, dark stones | Deserts, caves, ruins, graveyards, mines, wells, dirty places | Sour, bitter, astringent | Lean, slightly stooped, pale, dark hair and eyes |
| Jupiter | Sea-green or blue, purple, ash, yellowish white; "solemn" colours | Tin | Amethyst, sapphire, emerald, marble | Churches, courts, clean orderly places | Sweet, pleasant | Upright, oval full face, ruddy, light eyes |
| Mars | Red, fiery yellow, saffron | Iron | Haematite, jasper, bloodstone | Forges, furnaces, kitchens, slaughterhouses | Bitter, sharp, hot | Strong, medium height, reddish complexion, sharp eyes |
| Sun | Gold, yellow, orange, scarlet, purple | Gold | Ruby, carbuncle, diamond, chrysolite | Palaces, courts, theatres, grand halls | Pungent but pleasant | Large, strong, ruddy, big eyes, tends to bald |
| Venus | White, pastel and milky colours; some authors give green | Copper, brass | Coral, beryl, lapis, chrysolite | Gardens, fountains, bedchambers, dance and pleasure venues | Sweet, rich, delicious | Medium height, fair skin, beautiful dark eyes, abundant hair |
| Mercury | Mixed or variegated colours, bluish grey | Quicksilver (mercury) | Topaz, multicoloured stones | Markets, shops, schools, libraries, public spaces | Mixed, subtle | Tall, slim, long arms and hands, thin lips and nose |
| Moon | White, silver, pale green, light blue | Silver | Moonstone, selenite, crystal, pearls | Rivers, lakes, ports, springs, baths, roads | Salty, bland | Full figure, round face, pale, short fleshy hands |

House cosignificators (Lilly assigns Saturn, Jupiter, Mars, Sun, Venus, Mercury and Moon to houses 1–7 in Chaldean order, then repeats from the 8th) are in `houses.md`.

---

## 6. Speed, stations and retrogradation

### 6.1 Why planets go retrograde
Retrogradation is a geocentric appearance. The planet never reverses in its orbit (Avelar; Erlewine; Inglis).
- **Superior planets** (Mars to Pluto) go retrograde around their **opposition** to the Sun, when Earth overtakes them. The retrograde midpoint is about the opposition, when the planet is closest and brightest.
- **Inferior planets** (Mercury, Venus) go retrograde around their **inferior conjunction** with the Sun, when they pass between Earth and Sun. Their retrograde midpoint falls at the Sun–planet conjunction ("cazimi" or combust retrograde).
- **The Sun and Moon** are never retrograde. Lilly: when the Moon moves less than her mean motion of 13°10′ a day she is "equivalent to a retrograde planet".

### 6.2 The retrograde loop (Erlewine's four phases, superior planets)
Erlewine compares the geocentric position (what the chart shows) with the heliocentric position (where the planet "really" is in its orbit):
1. **Direct, ahead of helio ("future"):** after the Sun–planet conjunction. Fresh, never-covered degrees; the first pass.
2. **Retrograde, still ahead ("back from the future"):** after the first station. The second pass over the same degrees; strategy replaces innocence.
3. **Retrograde, behind helio ("into the past"):** after the opposition. Conservative, nostalgic, digging into history.
4. **Direct, behind helio ("out of the past"):** after the second station. The third pass; uses the past to build the present.

The geocentric degree of the first station is about where the helio position will be at the second station, and vice versa (Erlewine).
- **"Burn rate"** (Erlewine) = |geo − helio| ÷ that planet's average maximum geo–helio separation. 15% or less is low: "what you see is what you get", clear functioning. Above roughly 60% is very high: much lifelong change around that planet. This is Erlewine's personal technique; label it as such. Computing it needs a heliocentric position. Do not compute it unless the engine provides heliocentric longitudes.

### 6.3 Retrograde frequency and duration

| Planet | Synodic period | Days retrograde per cycle | % of time retrograde: Erlewine | % of time retrograde: Inglis | Station length (Inglis; Lilly) |
|---|---|---|---|---|---|
| Mercury | 115.88 d | ~24 (Erlewine, Lilly, Inglis); 20–24 is typical | 21% | 19.76% | ~1 d each station (Lilly: 1 d) |
| Venus | 583.92 d | ~40–42 (Lilly 42) | 7% | 7.22% | ~2 d each (Lilly: 2 d) |
| Mars | 779.94 d | ~80 (Lilly, Inglis), ~82 (Erlewine); actual range ~58–81 | 10.5% | 9.33% | 2–3 d (Lilly: 2 d before direction, 1 d after) |
| Jupiter | 398.99 d | ~120–121 | 30.32% | 30.24% | ~5 d (Lilly: 5 d first station, 4 d second) |
| Saturn | 378.09 d | ~138–140 | 36.49% | 36.39% | ~5 d each (Lilly: 5 and 5) |
| Uranus | 369.66 d | ~150 | 40.57% | 41.06% | ~9 d (Inglis) |
| Neptune | 367.49 d | ~158–159 | 43.26% | 43.12% | ~10 d (Inglis) |
| Pluto | 366.73 d | ~160–163 | 44.44% | 44.12% | ~7 d (Inglis) |

**Disagreement flag:** Erlewine's percentages for Mercury (21%) and Mars (10.5%) are higher than Inglis's (19.76%, 9.33%). The actual numbers depend on how a "station" is cut off and on orbital eccentricity, so treat all of these as approximate. Lilly's "station" day counts are naked-eye conventions. In practice, treat a planet as **stationary** while its daily motion is a small fraction of its mean. A practical rule of thumb (not sourced): within about 10% of mean motion, or within the day counts above of the exact station.

### 6.4 Detecting motion in the engine output
- If the longitude decreases from one day to the next, the planet is retrograde (Lilly; Inglis). Speed below 0 means retrograde.
- **Station retrograde (SR)** = the first station, where speed crosses from positive to zero. **Station direct (SD)** = the second station.
- Use the engine's speed output from the `chart` command. If speed is not printed, compute positions 24 h apart.

---

## 7. Interpreting retrograde and stationary planets

### 7.1 Traditional view [Trad]
- **Retrogradation is an accidental debility** (Avelar; Lilly). The planet's expression is "challenged": discontinuous, given to sudden reversals, delays, cancellations, things that return or are undone (Avelar).
- **The first station** (about to turn retrograde) is **more debilitated** than the second station (about to turn direct), because after the second station normal motion resumes (Avelar). In horary, a significator at its second station shows recovery or return (Lilly: a fugitive's significator stationary "shall not remove until he be taken"; significators "in their 2nd station" show swift return).
- **Llewellyn George (quoted by Inglis)**, a 20th-century traditionalist: retrograde benefics are weakened, retrograde malefics are worsened, and aspects to retrograde planets "fall short".
- **Alan Leo (quoted by Inglis):** doubtful that retrogradation means misfortune; "not proved".
- **Hellenistic nuance:** superior planets are retrograde when opposite the Sun, which is also their brightest and closest. Some later authors and modern observers read this as intensified, not weakened. Inglis cites Mondal for this view (an Indian-magazine source, mentioned here only as an astronomical argument).

### 7.2 Modern psychological view [Mod]
**Robert Shanks (quoted by Inglis) and Inglis:** a retrograde planet is like a child told to "come back later". Its function is intense but its outward action is delayed or indirect. It is more subjective, intuitive and internal. It shows *why* one acts more than *how*, and often succeeds "when everything else fails". Planet notes:
- **☿ R:** thinks in symbols and insights more than facts and figures. Can seem slow but is profound in abstract or psychological domains. Talks to self. Better at natal analysis than prediction (Shanks via Inglis). Schulman: the mind re-processes the past and learns by repetition.
- **♀ R:** enjoys things others don't. Unconventional in love and social codes. Exposes sham, blunt where tact is expected. Idealised images of love meet a different reality. Narcissistic undertone; surprised when asked to give (Shanks via Inglis). Schulman: less an actor in life than a *reactor* to it.
- **♂ R:** Schulman: sublimates, delays or turns inward the fulfilment of physical desire until the spirit's needs are met. Anger and drive turned inward or applied in bursts.
- **♃ R:** Schulman: an incorruptible insistence on inner truth. Idealism over practicality. A spiritual journey; distaste for the mundane.
- **♄ R:** Schulman: serious about completing what was left unfinished. Goes back to fill gaps. Saturn becomes conscience and inner authority. Cautious and frugal.
- **♅ R:** Schulman: the urge for freedom is taken as a personal crusade *for others*, not only for the self.
- **♆ R:** Schulman: a direct line to soul-level perception. "In this world but not of it". Hard for others to understand.
- **♇ R:** Schulman: since Pluto is retrograde nearly half the time, much of humanity has it. The native turns transformation inward instead of trying to reform the world.
- **Do not use: Kraner on retrograde Venus and Mars.** Inglis ch.4 (printed pp.32–38) reproduces R. F. Kraner (*Horoscope*, Jan. 1960): retrograde Mars in a woman's chart or retrograde Venus in a man's chart supposedly brings frigidity, sexual "deviation", marital breakdown, even crime. Inglis only softens it by requiring three conditions together (natal R, still R by progression, and that point inside the "point of concentration" of a retrograde transiting planet). The claims are gendered, pathologising and anecdotal. Never repeat them in a reading. If a user quotes them, say they are an outdated, untested claim.

### 7.2a Process view [Mod] (Rudhyar & Rael, *Astrological Aspects*, pp.146–172)
- Retrogradation always **brackets a change of hemicycle** in the planet–Sun cycle: around the inferior conjunction for Mercury and Venus, and around the opposition for Mars to Pluto. Any superior planet near opposition to the Sun is retrograde. Rudhyar & Rael read it as a time of **reorientation** ("repolarisation"), neither simply weak nor simply strong.
- **♀ R:** a lifelong challenge to transform one's sense of value. Near the inferior conjunction, Venus functions are intense but turned inward, "like a shop temporarily closed for inventory" (p.164).
- **♂ R:** the capacity to act checks back with values (Venus) and social rules (Jupiter, Saturn) before moving. Sexuality, aggression or ambition come up for re-evaluation (p.169).
- **♃ R:** difficulty joining traditional social or religious forms in the expected way. The challenge is to find a new level of social participation and faith (pp.169–170).
- **♄ R:** the person cannot rely on father, society or inherited assumptions for self-definition and must build stability from within. The father is often absent physically or psychologically, which can lead to an idealised or distorted father-image or a search for substitutes (mentor, partner, guru). Social standing has to be self-made, especially if Saturn is retrograde *after* its opposition to the Sun (pp.170–172). This parallels Tyl's Saturn-retrograde father question (`planets-in-signs.md` §9). Ask about it; don't assert it.
- **Uranus–Pluto R:** Rudhyar & Rael decline to give these natal meaning (p.172). That is consistent with §7.4 rule 1.
- **Method:** for a natal retrograde or a key aspect, look back to the **prenatal conjunction** of that planet with the Sun (sign and degree) to see the impulse that is being worked out (p.170).

### 7.3 Evolutionary or karmic view [Evol] (Schulman, *Retrogrades and Reincarnation*)
- **The threefold retrograde process:** (I) jumping ahead and trying to live the future now; (II) living it out with déjà-vu, a "cross-vibration" of past and future; (III) mentally repeating the anticipation of a future already lived, out of sync with the world. Phase III is the familiar "lingering in the past" quality.
- The sign and house determine **which phase is comfortable**. Example: Mars R in the 12th prefers phase II; Venus R in the 10th prefers phase III. **Reading rule (PDF pp.11–13):** the native lives longest in the phase that suits the sign or house, so that phase looks like their character. The phase that fits worst is shorter, but it is where the **complaints** come from. Example: Venus R in the 5th is most comfortable in phase I. A confident creative front hides self-consciousness, the native rejects others before they can reject them, and the karmic lesson is contentment (PDF p.72).
- **Lookup:** Schulman gives a delineation for each retrograde planet by sign and by house (PDF pages: Mercury signs 30–40 and houses 41–52; Venus houses 68–78; Mars houses 92–100; Jupiter houses 114–124; Saturn houses 137–146; Uranus 157–166; Neptune 172–180; Pluto to 198). Paraphrase them and filter as you go. Some entries make harmful claims that must not be repeated (e.g. Saturn R in the 8th and "unpleasant sexual experiences" in childhood, PDF p.143).
- Schulman reads retrogrades as karmic carry-overs: the person keeps re-staging unfinished past-life situations in that planet's domain. Present this as one school's view, not as fact.

### 7.4 Practical rules for the agent
1. **Inner planets matter most.** Mercury, Venus and Mars retrogrades are relatively uncommon and therefore distinctive. Outer-planet retrogrades are so common (40–44%) that they carry little individual weight. Mention them only if the planet is angular or tightly aspects a luminary or angle.
2. **Stations outrank retrogrades.** A natal planet within a day or two of its station (Mercury, Venus, Mars) or within about a week (outer planets) is *stationary*. It is emphasised, slow, concentrated and "stuck on" its degree. Llewellyn George (quoted by Inglis) says a planet stationary on a radical or progressed planet's place acts very strongly. Stationary-direct is generally constructive; stationary-retrograde is more internalised or debilitated (Avelar).
3. **Do not frighten clients about transiting Mercury retrograde.** Frame it as a period for review, revision, re-contact and double-checking. Avoid absolute "don't sign" advice; mention common-sense precautions. Inglis (ch.2, printed pp.7–9) gives a plain-language frame for any retrograde transit. The **zone between the station-retrograde degree and the degree the planet retreats to** (e.g. Saturn 3°–10° Cancer, Nov 1975–Mar 1976) is active as a whole. The first direct pass starts the trend. The retrograde pass feels like losing ground, but it is for finishing old business, not a failure. The final direct pass brings the climax. Only the planet's last departure from a degree ends its influence there. The triple-pass technique is in `transits.md` §4.3, and the pre-/post-shadow definition (station degrees, Mercury's ~2-week shadows) in `transits.md` §4.7.
4. **Progressions:** a planet that turns retrograde or direct by secondary progression marks a multi-year change in that function. Inglis ch. 5 discusses it; full technique in `progressions.md`.
5. **Combine schools carefully.** Traditional: a debility (an outcome issue). Modern: internalisation (a style issue). Evolutionary: unfinished business (a meaning issue). Say which lens you are using.

---

## 8. Planetary phase: oriental and occidental

### 8.1 Definitions and computation [Trad]
- **Oriental** = the planet rises before the Sun (it is visible in the east at dawn as a "morning star"). **Occidental** = it rises after the Sun (visible in the west after sunset as an "evening star") (Avelar).
- **Algorithm (zodiacal phase):** let d = (λSun − λplanet) mod 360°. If 0° < d < 180°, the planet is **oriental** (it is behind the Sun in zodiacal order, so it rises first). If 180° < d < 360°, it is **occidental**. d = 0° is conjunction; d = 180° is opposition (superior planets only).
- **Visual shortcut (Avelar):** rotate the chart so the Sun sits on the Ascendant. Planets above that imaginary horizon are oriental; planets below are occidental. Use the Sun's position, not the houses.
- **Do not confuse** this with **orientality *in mundo*** (quadrants), where planets in houses 10–12 and 4–6 are "oriental" and those in houses 7–9 and 1–3 are "occidental". That concept is used in other contexts and is unrelated to the Sun (Avelar).
- **Quarter-based variant (Crane PGTA, printed p.103):** some authors divide the solar cycle into four quarters, as with the Moon's phases. 0–90° from the Sun is oriental, 90–180° occidental, 180–270° oriental and 270–360° occidental. Crane uses this with temperament. He also gives a diurnal version (planets above the eastern horizon at sunrise or sunset are oriental), which he thinks is closer to ancient practice but which depends on latitude. The traditional authors were not consistent with these terms. Say which definition you are using.

### 8.2 Which phase strengthens which planet [Trad]
- **Superior and masculine planets (Saturn, Jupiter, Mars)** are strengthened when **oriental** (rising before the Sun, the Sun's "spear-bearers").
- **Inferior and feminine planets (Venus, Mercury as a lesser case, Moon)** are strengthened when **occidental** (Avelar). Mercury is masculine when oriental and feminine when occidental.
- **Expression (Avelar):** oriental = more direct, outward and assertive (masculine); occidental = more discreet, contemplative and withdrawing (feminine). Add this as a nuance, never as a stand-alone delineation.
- **Ptolemy's four-phase temperament cycle** (summarised here from *Tetrabiblos* I.8 as standard doctrine; Avelar gives per-planet variants): from morning rising to the first station, more **moist**; first station to opposition (evening rising), more **hot**; opposition to second station, more **dry**; second station to setting, more **cold**. Avelar's per-planet notes (for example, "Saturn colder when oriental, drier when occidental") are not fully consistent with this. If you need it, say "Ptolemy's scheme".

### 8.3 Solar phase stages (for all planets)
Order of events for a **superior planet**: conjunction with the Sun (invisible, combust) → heliacal rising as a morning star (oriental, fast, direct) → **first station** (Sun roughly trine and approaching) → retrograde → **opposition** (acronychal rising, retrograde midpoint, brightest) → **second station** → direct → heliacal setting as an evening star (occidental) → conjunction.
For **Mercury and Venus**: inferior conjunction (retrograde midpoint) → morning star (oriental), greatest western elongation (Mercury about 18–28°, Venus about 45–47°) → superior conjunction (direct, fast, "full" phase) → evening star (occidental) → greatest eastern elongation → station retrograde → inferior conjunction.
- Combustion, under the beams and cazimi (orbs and scoring) are in `dignities.md`. Avelar gives cazimi as within 17′ of the Sun's centre and says it strengthens the planet, though it only amplifies what is already there.

### 8.3a Graded phase strength [Trad] (Crane PGTA, printed pp.97, 104–106, citing Bonatti and al-Biruni)
§8.2 treats oriental and occidental as a simple either/or. The medieval authors grade the cycle:

| Superior planet (Bonatti) | Condition |
|---|---|
| Emerging from the beams, ~30° from the Sun | **Strong**, "recovered from sickness" |
| ~60° from the Sun (slowing) | "Oriental, going toward debility" |
| ~90° | "Oriental and weak" |
| First station → opposition | "Oriental retrograde" |
| Opposition → second station | "Occidental retrograde" |
| Direct station | Stronger again |
| ~60° on the far side (speeding up) | **Much stronger** |
| Sun within ~30° | "Occidental, going toward debility" |
| Heliacal setting, ~17° | Debilitated (under the beams) |

- **Mercury and Venus (Bonatti):** strongest as **direct evening stars** after heliacal rising in the west. Rising in the morning while still retrograde = "oriental and weak". Direct morning star out to greatest elongation = "oriental and strong". **Retrograde evening star going into the beams = "most debilitated".**
- **Al-Biruni's 30°/90° rule:** a planet is *strongly* oriental only from heliacal rising to 30° from the Sun. For a superior planet, orientality "ceases" at 90°. It becomes occidental only at 90° on the far side, after the direct station, and is *strongly* occidental only within the last 30° before it sets. Between those zones Paulus and al-Biruni call the planet neither oriental nor occidental (just retrograde, or under the beams). Paulus puts the boundary at 120°, which is roughly where the superior planets station.
- **Al-Biruni's station metaphors (superior planets):** at the first station the planet is "strangled, hopeless". In the first half of the retrograde it is sluggish and depressed. After the opposition there is "hope of succour". The second station brings "delivery at hand". Moving direct again means prosperity and power. These are useful plain-language images for a natal or transiting station.
- **Interpretive shortcut (Crane):** read a heliacally rising planet **as if it were in the 1st or 10th house**, a heliacally setting one as if moving toward the 12th, and one under the beams as if in the 12th. Mercury is an exception because it is so often under the beams. Heliacal rising **can compensate for detriment**: Bonatti's "warrior returning victorious", al-Biruni's "recovering from illness". Phasis and scoring are in `dignities.md` §§13–14.

### 8.4 The Moon's phase [Trad]
- **Waxing** (New → Full): the Moon is *occidental* to the Sun, hotter, more dynamic, increasing in light (generally more favourable). **Waning** (Full → New): *oriental*, colder, more withdrawn (Avelar).
- **Quarter temperaments (Avelar):** 1st quarter sanguine (hot/moist); 2nd choleric (hot/dry); 3rd melancholic (cold/dry); 4th phlegmatic (cold/moist). Combine with the Moon's sign. Example: a Taurus Moon in the choleric quarter seeks security actively; in the phlegmatic quarter it waits for it.
- **The Moon's phases as the Triple Goddess [Mod/mythic] (Hand, *Essays on Astrology* ch.1, pp.13–18, after Graves):** this is an archetype layer, distinct from Rudhyar's eight personality types.
  - **First quarter = the maiden** (Artemis, Persephone): the feminine aware of being distinct from the masculine and following its own nature.
  - **Full Moon = the mother**: fertility, and full polarity with the Sun. Hand argues the full Moon is read as "difficult" only because the feminine is culturally repressed.
  - **Last quarter = the crone or wise woman** (Hecate, Persephone in Hades): she guards the doorway to inner knowledge, which Hand links to the 4th house.
  - **New Moon = undifferentiated union** (the androgyne): the polarity is dissolved so it can be reformulated (eclipse imagery).
  - Use it to colour a natal phase reading. It is not a rule.
- Rudhyar's eight lunation phases and the progressed lunation cycle are covered in `progressions.md`.

---

## 9. Planetary periods and the ages of man [Trad]

**Planetary years** (used for timing durations; Avelar, Lilly):

| Planet | Lesser | Middle | Greater | Notes |
|---|---|---|---|---|
| Saturn | 30 | 43.5 | 57 | Lilly's "greatest years": 465 |
| Jupiter | 12 | 45.5 (Lilly 45) | 79 | Lilly: 428 |
| Mars | 15 | 40.5 (Lilly 40) | 66 | Lilly: 264 |
| Sun | 19 | 69.5 (Lilly 69) | 120 | Lilly: 1460 |
| Venus | 8 | 45 | 82 | Lilly: 151; Avelar's extraction reads 1151 |
| Mercury | 20 | 48 | 76 | Lilly: 450; Avelar's extraction reads 461 (others give 480) |
| Moon | 25 | 66.5 | 108 | Lilly: 321; Avelar's extraction reads 520 |

Lesser years come from synodic or zodiacal cycles. Greater years are the sum of the planet's Egyptian terms (the Sun's and Moon's are symbolic). Middle years are the average of lesser and greater (Avelar). The lesser, middle and greater values agree across sources. The **"greatest" or "maximum" years disagree** between Lilly and Avelar, and Avelar's table is garbled in the text extraction. Do not use maximum years without stating the source. Lilly also gives Venus rulership of youth from 14 to 28, against the Ptolemaic 14–22.

**Ages of man** (Ptolemy, via Avelar and Lilly): Moon 0–4 (infancy); Mercury 4–14 (schooling); Venus 14–22 (adolescence); Sun 22–41 (youth and establishing oneself); Mars 41–56 (maturity, strength); Jupiter 56–68 (the pinnacle of life, honours); Saturn 68 onward (old age).

**Modern seven-year planetary ages [Mod]** (Moore & Douglas, *Astrology: The Divine Science*, pp.6–10). This is a different scheme. Don't mix it with Ptolemy's or with traditional time-lord systems:

| Ages | Planet | Stage (Moore) |
|---|---|---|
| 0–7 | Moon | Response: receptive, dependent on the mother |
| 7–14 | Mercury | Adjustment: schooling, language |
| 14–21 | Venus | Evaluation: taste, first loves, social fit |
| 21–28 | **Earth** | Self-confrontation: establishing oneself. It ends in a late-20s crisis (Saturn return, end of the first progressed-Moon cycle) |
| 28–35 | Mars | Accomplishment: strenuous initiative |
| 35–42 | Jupiter | Purposefulness: the prime of life, a reworked philosophy |
| 42–49 | Saturn | Establishment: ego structure complete, either solid achievement or a rut |
| 49–56 | Uranus | Transformation: a possible "second flowering", ending in a second crisis around 56 |
| 56–63 | Neptune | Transcendence: letting go, spiritual values |
| 63–70 | Pluto | Recapitulation: summing up |
| 70+ | All | No more stages; all planetary qualities are available |

**Months of gestation** (Chaldean order, Avelar): Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon, Saturn, Jupiter (months 1–9).

Firdaria, profections and other time-lord systems are in `time-lords.md`.

---

## 10. Synthesis guidance and common pitfalls

**How to weigh a planet (a quick checklist):**
1. **Sect:** of the sect or contrary to it? This shapes how benefic or malefic the planet is in this chart.
2. **Essential dignity:** domicile, exaltation, triplicity, term or face versus detriment or fall (`dignities.md`).
3. **Angularity:** angular is strongest, succedent is middle, cadent is weak (`houses.md`). This often outweighs dignity for *prominence* (Avelar: angularity is "the most determining factor" for power of expression).
4. **Solar phase:** combust, under the beams, cazimi, oriental or occidental, morning or evening star.
5. **Motion:** swift, slow, stationary or retrograde.
6. **Aspects:** to benefics and malefics, to the luminaries, to its own dispositor. Applying or separating.
7. **Rulership:** which houses and lots it rules, which says what it delivers.
8. **Modern overlay:** the psychological function, and the outer-planet contacts to it.

**Pitfalls**
- **Treating the outer planets as rulers in traditional work.** If the user asks for a traditional reading, use the seven planets only and mention outer-planet contacts separately.
- **Reading "malefic" as doom.** Avelar: the destruction of a disease is a "favourable" malefic. Describe the mechanism, not a verdict.
- **Ignoring sect.** A day-chart Saturn and a night-chart Saturn are not the same planet in practice.
- **Over-reading retrogrades.** Outer planets are retrograde 40–44% of the time. Inner-planet retrogrades and *stations* deserve the attention.
- **Mixing temperament sources without saying so.** Venus is hot/moist in Ptolemy and Avelar but cold/moist in Lilly; Mercury is cold/dry in Lilly but variable in Avelar. State which author you follow when you score temperament.
- **Speed tables:** Lilly's maximum Mercury speed of 1°40′ and his Moon maximum of 15°02′ understate actual ephemeris values. Trust the engine.
- **Ethics:** traditional significations include death, illness, imprisonment and "violent death" (Valens, Lilly). Do not deliver these as predictions. Translate them into themes and areas needing care, and never give medical, legal or financial directives.

---

## 11. Sources

| Shorthand | Work | Local file (in `.cache/text/` unless noted) |
|---|---|---|
| Avelar | Helena Avelar & Luís Ribeiro, *On the Heavenly Spheres* | `518684605-Helena-Avelar-Luis-Ribeiro-On-the-Heavenly-Spheres-a-Treatise-on-Traditional-Astrology.txt` (best OCR); also `AR___OceanofPDF.com_On_the_Heavenly_Spheres_-_Helena_Avelar.txt` |
| Lilly CA | William Lilly, *Christian Astrology* vol. 1 | `108678613-Christian-Astrology-Vol-1-William-Lilly.txt` |
| Brennan HA | Chris Brennan, *Hellenistic Astrology* (includes his translation of Valens *Anthology* I.1 on planetary significations) | `AR___OceanofPDF.com_Hellenistic_Astrology_-_Chris_Brennan.txt` |
| Brennan Sect | Chris Brennan, *Sect in Astrology* | `900257692-Sect-in-Astrology-Chris-Brennan-Adriana.txt` |
| George AATP1 | Demetra George, *Ancient Astrology in Theory and Practice* vol. 1 | `Ancient_astrology_-_demetra_George_Vol_1.txt` |
| Erlewine | Michael Erlewine, *Burn Rate: Retrogrades in Astrology* | `Retrogrades-in-astrology_Michael-Erlewine.txt` |
| Inglis | Grace Inglis, *Retrograde Planets* (Western chapters only; Vedic chapters 6–7 and 10 ignored; printed page = PDF page − 9) | `Grace-Inglis-Retrograde-Planets.txt` |
| Schulman | Martin Schulman, *Karmic Astrology II: Retrogrades and Reincarnation* (pages cited as PDF pages; printed ≈ PDF + 6–7) | `AR___OceanofPDF.com_Retrogrades_and_Reincarnation_-_Martin_Schulman.txt` |
| Greene & Sasportas | Liz Greene & Howard Sasportas, *The Inner Planets* | `AR___OceanofPDF.com_The_Inner_Planets_-_Liz_Greene_n_Howard_Sasportas.txt` |
| Greene Saturn | Liz Greene, *Saturn: A New Look at an Old Devil* | `488023677-Liz-Greene-Robert-Hand-Saturn-A-New-Look-at-an-Old-Devil-Weiser-Books-2011-pdf.txt` |
| Greene Outer | Liz Greene, *The Outer Planets and their Cycles* | `570355823-Liz-Greene-The-Outer-Planets-and-Their-Cycles-the-Astrology-of-the-Collective-Crcs-Pubns-1996.txt` |
| Crane PGTA | Joseph Crane, *A Practical Guide to Traditional Astrology* (1997): heliacal phases, Bonatti's and al-Biruni's graded orientality (cite printed pages; PDF page = printed + 9) | `662955876-A-Practical-Guide-to-Traditional-Astrology-Joseph-Crane-Z-Library.txt` |
| Hand Essays | Robert Hand, *Essays on Astrology* (1982), ch.1 "The Moon, the Four Phases of the Feminine" | `863946927-Robert-Hand-Essays-on-Astrology-Schiffer-1982.txt` |
| Moore & Douglas | Marcia Moore & Mark Douglas, *Astrology: The Divine Science* (1971), "The Planetary Ages" | `AR___OceanofPDF.com_Astrology_The_Divine_Science_-_Marcia_Moore.txt` |
| BPSH | "Book: planets in signs & houses" (anonymous docx compilation; Western section only) | `476021999-Book-planets-in-signs-houses.txt` |
| Banzhaf | Hajo Banzhaf & Anna Haebler, *Keywords for Astrology* | `AR___OceanofPDF.com_Keywords_for_Astrology_-_Hajo_Banzhaf_Anna_Haebler.txt` |
| Rudhyar & Rael | Dane Rudhyar & Leyla Rael, *Astrological Aspects: A Process-Oriented Approach* | `633437269-Dane-Rudhyar-Leyla-Rael-Astrological-Aspects-...pdf.txt` |
| Forrest Moon | Steven Forrest, *The Book of the Moon* | `AR___OceanofPDF.com_The_Book_of_the_Moon_-_Steven_Forrest.txt` |
| Ptolemy | *Tetrabiblos* (cited via Avelar, Brennan, George; no local copy) | — |
| Valens | *Anthology* (cited via Brennan HA's translation of Book I.1) | `927722928-Vettius-Valens-The-Anthology-2022.txt` |

Original PDFs are in `~/Desktop/astrology books/` and `.../additional_resources/`.
