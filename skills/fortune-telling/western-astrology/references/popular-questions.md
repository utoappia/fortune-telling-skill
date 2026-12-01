# Popular Questions — pop terms mapped to real techniques

> **Use this file when** a user uses a popular or internet term that is not a classical technique: soulmate, twin
> flame, karmic partner, spirit animal, starseed, lucky number/colour/day/gemstone, birthstone, "what's my element",
> Big Three, Venus or Mars return, "my Saturn return is ruining my life", Mercury retrograde, "is my sign the worst",
> manifesting or New Moon intentions, angel numbers, being "born on the cusp", Ophiuchus or the "13th sign", or "my
> horoscope app said…". For each it gives the popular meaning, what the library's books actually offer, the engine
> command, and honest wording. Tropical zodiac; no Vedic/sidereal content (`GUIDE.md`).

## Contents
1. Ground rules and labels
2. Quick index
3. Relationship terms: soulmate, twin flame, karmic partner
4. Identity terms: Big Three, "what's my element", "is my sign the worst", born on the cusp, Ophiuchus / 13th sign
5. Luck and correspondences: lucky day, number, colour, gemstone, birthstone (tables)
6. Cycles people worry about: Saturn return, Mercury retrograde, Venus and Mars returns
7. Practice terms: manifestation and New Moon intentions, "my horoscope app said…"
8. Not astrology: spirit animal, starseed, angel numbers
9. Pitfalls
10. Sources

---

## 1. Ground rules and labels

- **Meet the question, then map it.** Explain the term in one line, then offer the nearest real technique and run it.
  Do not mock the term; do not pretend it is classical.
- **Label honestly.** Use one of: **[Book]** (a library author uses this term or technique; cite them), **[Mod]/[Trad]/
  [Evol]** as elsewhere, or **"No classical source; popular usage"** when no library book supports it. Popular-level
  books (Rose, Hall, Boland, Keiko, Woolfolk's correspondences) are cited as what they are.
- **No fear, no selling.** Never suggest buying a stone, colour or ritual to "fix" a placement or a transit.
  Correspondences are described as tradition or lore only (Woolfolk: they "are quoted more for amusement than for
  guidance"; OAB, sign introduction).
- **Third parties.** "Is he my twin flame?" involves another person's chart; follow `synastry.md` §1 and
  `consultation-ethics.md` §1 rule 5 (consent; keep it about the client's patterns).
- **Distress.** "Ruining my life" can be a figure of speech or a crisis signal. If it sounds like crisis, the crisis
  rule overrides astrology (`consultation-ethics.md` §1 rule 6).
- Every reply ends with the reference-only reminder (health → doctor; legal/financial → professional).

## 2. Quick index

| User says | Nearest real technique | Run | Read |
|---|---|---|---|
| Soulmate | Nodal, Vertex, Saturn contacts in synastry | `synastry` | §3.1; `synastry.md` §8.3, §8.7, §8.8 |
| Twin flame | Venus, North Node, Ascendant comparisons (Rose) | `synastry` or `chart` ×2 | §3.2 |
| Karmic partner | South Node, Saturn/Pluto and outer-to-personal contacts | `synastry` | §3.3; `synastry.md` §2 step 6 |
| Big Three | Sun, Moon, Ascendant | `chart` | §4.1; `natal-synthesis.md` §2.3–2.4 |
| What's my element | Element balance, temperament | `chart` (`emphasis`, `temperament`) | §4.2; `natal-synthesis.md` §2.6 |
| Is my sign the worst | — (no ranking exists) | — | §4.3 |
| Born on the cusp | Exact Sun degree | `chart` / `chart --time-unknown` | §4.4 |
| Ophiuchus, 13th sign | Tropical vs constellations (precession) | — | §4.5 |
| Lucky day / time | Planetary days and hours | `hours --date … --lat … --lon …` | §5; `electional.md` §9 |
| Lucky colour, gem, number, birthstone | Planetary and sign correspondences (lore) | `chart` (ruler, strongest planet) | §5 |
| Saturn return | Saturn cycle | `milestones` | §6.1; `transits.md` §7 |
| Mercury retrograde | Stations and shadows | `sky --from now --to … --shadow-bodies mercury` | §6.2 |
| Venus / Mars return | Planetary returns | `return --type venus\|mars --after now` | §6.3; `returns.md` §18.1 |
| New Moon intentions | Lunations; electional Moon | `sky --from … --to …` (lunations), `chart` | §7.1 |
| "My app said…" | Solar-house horoscope vs personal transits | `horoscope --sign X`; `transits`/`forecast` | §7.2 |
| Spirit animal, starseed, angel numbers | Not astrology | — | §8 |

## 3. Relationship terms

### 3.1 Soulmate
- **Popular use:** the one destined partner, or someone who feels instantly familiar.
- **Books:** Stellas gives two senses: a casual one (deep, inexplicable feeling, whether or not returned or
  suitable) and a rarer "specific" one (one soul split in two). She says the rare true soulmate seldom becomes a
  partner, because there is not enough friction for growth; astrological twins likewise rarely pair up (Stellas HBA
  ch.7, pp.183–186). **[Evol]** Hall traces the idea to Plato's *Symposium* and calls the belief that there is only
  one soulmate "the greatest delusion"; she prefers "soul partner". Her contacts: Sun, Moon, Mercury, Venus or
  Neptune on the other's **North or South Node**, or **Venus–Neptune** across the charts, stronger when the contact
  repeats both ways; North Node contacts = karmic purpose, South Node contacts = learning to let go (Hall PLA ch.11,
  pp.126–141). Rose (popular) makes **Saturn** the soulmate planet: a shared Saturn sign marks a comfortable "lesson"
  relationship (Rose WitS Part 1, pp.27–30). Mainstream synastry: the **Vertex** is the "fateful encounter" point
  (Jayne via Hand), Saturn contacts are "the glue and the weight" (`synastry.md` §8.3, §8.7, §8.8).
- **Run:** `astro synastry …` (both birth data sets); read `vertexContacts`, node and Saturn inter-aspects.
- **Say:** "Astrology books don't define a single soulmate. The contacts people describe that way are nodal, Vertex
  and Saturn links, and they show familiarity and lessons, not a guarantee." Burk: there is no "perfect partner"
  in the charts (ARH ch.11). Note that a shared Saturn sign is generational (everyone born within about 2½ years).

### 3.2 Twin flame
- **Popular use:** a "mirror soul", often an intense on-off bond.
- **Books:** only **Rose** (popular) uses the term. Her "third love", the twin flame or "divine love", is the healthy
  relationship that "just fits", reached after the soulmate and karmic loves; she reads it from **Venus**, the
  **North Node** and the **rising sign**, at sign level, and says a partner's Venus sign often repeats a wounding
  parent's Venus/Saturn/South Node/rising/Sun sign until healed (Rose WitS Introduction and Part 3, pp.149ff). No
  traditional or mainstream modern text in the library uses "twin flame".
- **Run:** `synastry` (or `chart` for each person) to compare Venus, North Node and Ascendant signs and contacts.
- **Say:** "Twin flame is a popular term from one self-help strand (Kate Rose in this library), not a classical
  technique. Here is what your Venus, nodes and rising sign show…" Rose's note in the library warns the label can
  feed unhealthy attachment; keep agency with the user.

### 3.3 Karmic relationship / karmic partner
- **Popular use:** a painful, addictive or "fated" bond meant to teach a lesson.
- **Books:** Stellas: karmic indications between two people are a **Sun/Moon conjunction**, or **Saturn or Pluto**
  conjunct, opposite or square the other's **Sun, Moon, Venus or Mars**; the closer, the more intense; "karmic" need
  not mean past lovers (teacher–pupil, parent–child, enemies) (Stellas HBA ch.7, pp.183–186). Arroyo calls the
  outer-planet-to-personal contacts the karmic ones (`synastry.md` §2 step 6; Arroyo AKT ch.VII). **[Evol]** Hall:
  a one-way outer-to-personal contact is a shared issue; one repeated both ways was "created by the two people"
  (Hall PLA ch.11). Rose (popular): South Node lessons; compare the partner's Saturn, South Node, Sun and Venus
  signs with the parents' Saturn and South Node signs (Rose WitS Part 2, pp.63–64).
- **Run:** `synastry`; list Saturn and Pluto hard contacts to personal planets, Sun–Moon conjunctions, South Node
  contacts.
- **Say:** describe the lesson and the pattern, not fate. If the "karmic" bond involves abuse or danger, astrology
  steps aside: safety and professional help first (`synastry.md` §1; Burk ARH "Pluto and Abuse").

## 4. Identity terms

### 4.1 Big Three
- **Popular use:** Sun, Moon and rising sign as the core of a chart.
- **Books:** **[Book]** Herring's "big three technique": interpret the Sun (identity), then the Moon in the Sun's
  context, then the Ascendant, then how they interact, then planets aspecting them (Herring EA ch.12). Davies and the
  Pulp Girls use the term for beginners. Campion: the rising sign "is as important as the Sun sign" (PA ch.5).
- **Run:** `astro chart …` → `points` (sun, moon) and `angles.asc`. Without a birth time there is no rising
  sign and the Moon may be uncertain (`chart --time-unknown`).
- **Say:** give the three in plain words, then one sentence on how they blend. Route deeper reading to
  `natal-synthesis.md` §2.3–2.4.

### 4.2 "What's my element?"
- **Popular use:** the Sun sign's element.
- **Books:** the chart's **element balance** matters more than the Sun's element (`natal-synthesis.md` §2.6);
  traditional **temperament** is a weighted mix (`medical.md`; engine `temperament`). A missing element tends to be
  over-valued and sought in partners (Burk ARH pp.179–180).
- **Run:** `chart` → `emphasis.elements` (counts), `temperament`.
- **Say:** "Your Sun is in a [fire] sign; across your whole chart the strongest element is [earth] (n of 10
  placements)." Note which bodies are counted.

### 4.3 "Is my sign the worst?"
- **Popular use:** memes ranking signs.
- **Books:** none rank signs. Campion: every horoscope "contains the entire zodiac and every single person lives
  out the potential of all 12 signs. No one is solely a product of their Sun sign" (PA ch.3). Kelly: "every person
  is the entire zodiac" (TIYD ch.1). Stellas: "There is no such thing as a doomed chart" (HBA ch.2). Woolfolk: each
  sign is "different and unique" (OAB sign introduction). Traditional dignity (detriment, fall) describes how a
  *planet* fares in a sign, not a person's worth (`dignities.md`; `consultation-ethics.md` §9).
- **Say:** "No sign is the worst in any astrology book I draw on." Then name the sign's strengths and growth edges
  (`signs.md` §6). Label meme rankings: **No classical source; popular usage.**

### 4.4 Born on the cusp
- **Popular use:** born within a few days of a sign change, so "both signs".
- **Books (disagree):** Herring: the sign boundaries are clear; a Sun in the last degree of Capricorn is "still
  solidly a Capricorn"; very few people are truly born on a cusp; feeling "more than one sign" is better explained
  by the rest of the chart (Herring EA ch.17, pp.353–354). Woolfolk: astrologers differ (2, 5 or 10 days); consensus
  about five days either side; cusp-born people feel both, but one sign is stronger, "almost invariably" the Sun's
  actual sign; the ingress date shifts by a day or so between years (OAB "The Decanates and Cusps").
- **Run:** `chart` (exact Sun degree). With no birth time, `chart --time-unknown`; its `timeUnknown` block flags a
  sign change during the birth day. Ask for the time if the Sun changed sign that day.
- **Say:** "Your Sun was at 29°40′ Cancer, so you are a Cancer; Leo themes may show elsewhere in your chart (e.g.
  Mercury or the rising sign)."

### 4.5 Ophiuchus / the "13th sign"
- **Popular use:** news stories saying the signs have shifted and a 13th sign exists.
- **Books:** the **tropical zodiac** is twelve equal 30° signs measured from the equinoxes and solstices; the
  **sidereal** zodiac is roughly aligned with the constellations. Because Earth's axis wobbles over about 26,000
  years (precession), the two drift apart about 1° every 72 years and now differ by about 24° (Brennan HA ch.8,
  pp.217–218; Herring EA ch.2 note 2). The tropical signs share names with constellations but are not the
  constellations. The popular-history magazine notes "13th sign" proposals "since at least the 1970s" and that a
  13th sign would break the equal sharing of elements and modalities; it lists Ophiuchus' element, ruler and
  modality as "uncertain" (History of Astrology 5th ed., pp.58–59). Woolfolk places the constellation Ophiuchus as the
  star picture of Sagittarius' first decanate, inside the twelve-sign scheme (OAB "The Decanates and Cusps").
- **Run:** none needed; `chart` shows the tropical positions this skill uses.
- **Say:** "This skill uses the tropical zodiac, which follows the seasons, not the constellations, so your sign has
  not changed. Ophiuchus is a constellation the Sun passes in front of, not a tropical sign." Do not offer a
  sidereal or Vedic conversion (`GUIDE.md`).

## 5. Luck and correspondences

**What is sourced.** Traditional texts assign colours, stones, metals and weekdays to **planets** (Lilly CA
ch.8–15) and colours to **signs** (Lilly CA ch.15). Popular books add per-sign "lucky" lists. Luck as a chart
factor = **Jupiter** (the greater benefic, `planets.md` §1.1), **Venus** (lesser benefic) and the **Lot of
Fortune** (`lots.md` §3).

**Personal "lucky" planet [synthesis]:** use the chart ruler, or a well-dignified benefic in sect, or Jupiter; then
its day, hour, colour and stones from Table A. Simms' rule supports personalising: if a person's natal Venus is
troubled, a Venus hour may bring laziness rather than romance; pick another planet (Simms PH, chunk 7;
`electional.md` §9.4).

**Table A — Lilly's planetary correspondences** (CA ch.8–14 per planet; ch.15 "The colours of the Planets and
Signs"); weekdays from `electional.md` §9.1.

| Planet | Day | Colours (Lilly) | Stones (Lilly) |
|---|---|---|---|
| Saturn | Saturday | Black; pale, leaden, ash | Sapphire, lapis lazuli, black unpolishable stones |
| Jupiter | Thursday | Red mixed with green; sea-green or blue, purple, ash | Amethyst, sapphire, emerald, hyacinth, topaz, crystal |
| Mars | Tuesday | Red or iron colour; fiery saffron | Adamant (diamond), loadstone, bloodstone, jasper, amethyst |
| Sun | Sunday | Yellow, gold, scarlet; "some say purple" | Hyacinth, chrysolite, adamant, carbuncle |
| Venus | Friday | White or purple; milky sky-blue with brown or a little green | Cornelian, sky-blue sapphire, white and red coral, beryl, chrysolite, lapis lazuli |
| Mercury | Wednesday | Sky colour or bluish; mixed and new colours | Agate (achates), topaz, marcasite, "stones of divers colours" |
| Moon | Monday | Spotted white and mixed colours; pale green, silver | Selenite, crystals, "all soft stones" |

Lilly gives a number only for the Sun in this text ("in numbers the first and fourth"; CA ch.11). No library
source gives a systematic planetary number scheme except Mari's numerology overlay, which the library notes flag as
"not astrology" (Mari PA pp.9–33).

**Table B — per-sign popular lists (they disagree; report as lore).** Woolfolk = lucky day, lucky numbers, "magical
birthstone", special colour (OAB, each sign); King = gems and colour (LSA, each sign's header); Davies = birthstone
(SBA, "Creating your own ritual").

| Sign | Woolfolk: day · numbers · stone · colour | King: gems · colour | Davies: birthstone | Lilly: sign colour (CA ch.15) |
|---|---|---|---|---|
| Aries | Tue · 1, 9 · diamond · red | amethyst, diamond · red | diamond | white mixed with red |
| Taurus | Fri · 6, 4 · emerald · pale blue, mauve | moss-agate, emerald · blue and pink | emerald | white with citrine |
| Gemini | Wed · 5, 9 · agate · yellow | beryl, aquamarine · yellow | pearl | white mixed with red |
| Cancer | Mon · 3, 7 · pearl · sea green, silver | moss-agate, emerald · violet | ruby | green or russet |
| Leo | Sun · 8, 9 · ruby · gold, orange | ruby, diamond · orange | peridot | red or green |
| Virgo | Wed · 5, 3 · sapphire · navy, grey | pink jasper, hyacinth · grey or navy | blue sapphire | black speckled with blue |
| Libra | Fri · 6, 9 · opal · blue, lavender | diamond, opal · indigo | opal | black, dark crimson or tawny |
| Scorpio | Tue · 2, 4 · topaz · crimson, burgundy, maroon | topaz, malachite · deep red | topaz | brown |
| Sagittarius | Thu · 5, 7 · turquoise · purple | carbuncle, turquoise · light blue | blue topaz | yellow or a green sanguine |
| Capricorn | Sat · 2, 8 · garnet · dark green, brown | white onyx, moonstone · green | garnet | black or russet, swart brown |
| Aquarius | Wed · 1, 7 · amethyst · electric blue | sapphire, opal · electric blue | amethyst | sky colour with blue |
| Pisces | Fri · 2, 6 · aquamarine · pale green, turquoise | chrysolite, moonstone · sea green | aquamarine | white glittering |

- Woolfolk's lucky days are mostly the **ruling planet's weekday** (Aries/Scorpio Tuesday = Mars; Leo Sunday);
  Aquarius (Wednesday) and Pisces (Friday) break that pattern.
- Davies' "birthstones" look like the jewellers' **month** list shifted onto signs (Gemini pearl = June, Cancer ruby
  = July); month birthstones themselves are **not** in any astrology text in the library.
- **Run:** `chart` (ruler, dignities, sect) for a personal planet; `hours --date … --lat … --lon …` for today's day
  and hour rulers (`dayRuler`, `hours[].ruler`); `elect` for a real election (`electional.md`).
- **Say:** "Traditionally, [Jupiter] is the planet of good fortune; its day is Thursday and Lilly links it to
  [amethyst, sapphire] and [sea-green, purple]. These are traditional correspondences, not guarantees. The
  practical astrological tool for a good time is choosing the hour or day (an election)." Never imply a purchase
  changes a chart. Talismanic use of mansions and hours (Warnock MM; Picatrix as summarised there) is historical
  magic, described in `electional.md` §10 only as history.

## 6. Cycles people worry about

### 6.1 "My Saturn return is ruining my life"
- **Books:** first return ~28–30, second ~58–59 (`transits.md` §7.1). Forrest: "reality confronts us… demands that we
  grow up", with gifts of "maturity, dignity and self-respect" (`consultation-ethics.md` §9). Hand: bonds and jobs
  chosen against one's nature are often left at 29; resisting what is leaving is "winning the battle and losing the
  war" (Hand Essays ch.8, `transits.md` §7.1a). Arroyo on how hard it will be (`transits.md` §7.1b); Sullivan's
  phases (§7.2). Brennan: sign-based, from Saturn's ingress into its natal sign to final egress (`returns.md` §18.1).
  Couples who married before both returns may find divergence (Greene SNL pp.177–179).
- **Run:** `astro milestones` (dates and 1° windows); `chart` for natal Saturn's house and aspects;
  `transits --bodies saturn` for passes.
- **Say:** name the window and the life area (natal Saturn's house), what it asks (structure, honesty about
  commitments), and that it ends. If the distress sounds serious, crisis rule first.

### 6.2 "Everything is going wrong — Mercury retrograde"
- **Books:** about three or four times a year, ~20% of the time; an optical effect that is "meaningful,
  symbolically" (Boland MRB pp.9–22). Boland calls "all these things going wrong… are due to Mercury" a **myth**: if
  you usually miscommunicate or lose things, "it's not Mercury's fault"; it is a good time to review, revise and
  reconnect. Shadow phases: pre-shadow, retrograde, post-shadow, ~2 weeks each side (Boland MRB pp.11–12;
  `transits.md` §4.7). Erlewine: a reflective "re-" phase (`consultation-ethics.md` §9). Traditional election rules
  do avoid a retrograde Mercury for contracts and messages (`electional.md` §6.2).
- **Run:** `astro sky --from now --to <date> --shadow-bodies mercury` (`retrogradeNow`, stations, shadows);
  `chart` to see which natal house it runs through (Boland MRB Part III).
- **Say:** give the dates, the house it falls in for them, and practical advice (back up, double-check, revisit);
  do not tell them to postpone major life decisions on that alone.

### 6.3 Venus return, Mars return
- **Popular use:** a yearly "love reset" (Venus) or a two-yearly "energy reset" (Mars).
- **Books:** **[Book]** Teal: read a planetary return like a natal chart limited to the planet's affairs; a Venus
  return that repeats the natal rising sign and degree marks a major year for love or money; Venus returns often
  coincide with finalising a divorce (`returns.md` §18.1, Teal IPT ch.7–8). Kent: transiting Venus conjunct natal
  Venus "sets the tone" for the year-long Venus cycle; the Mars return (~2 years) begins a new cycle of effort, and
  the late phase before it is for rest (Kent AT ch.8, ch.16). Venus' position in the solar return repeats every 8 years
  (`returns.md` §18.1).
- **Run:** `astro return --type venus --after now [--at-lat --at-lon]` (or `--type mars`); with
  retrograde loops note which pass you use (`returns.md` §18.1).
- **Say:** the return chart's emphasis (house of Venus/Mars, rising sign, angular planets) as a theme for the cycle.

## 7. Practice terms

### 7.1 Manifestation and New Moon intentions
- **Popular use:** writing wishes at the New (or Full) Moon.
- **Books:** **[Book, popular]** Keiko: write "Power Wishes" within 10 hours of the exact New or Full Moon (ideally
  8), themed by the sign of the lunation; a lunation in one's natal Moon sign is strongest (Keiko PW pp.41–43,
  160ff). Kelly frames astrology as "perspective", not prescription (TIYD preface). Rose adds Moon rituals (WitS).
  The **astrological** parts are mainstream: a New Moon marks beginnings and a Full Moon culmination (Bell TYT ch.17,
  `relationship-timing.md` §5); elections favour a waxing, unafflicted Moon for starts (`electional.md` §4.1). The
  idea that wishing changes outcomes has **no classical source; popular usage**.
- **Run:** `astro sky --from now --to <date>` (lunations with signs); `chart` for the natal Moon sign and
  for the natal house the lunation falls in (Bell: lunations near natal points matter most).
- **Say:** give the lunation's date, time (user's zone), sign and natal house, and the themes that suits; present
  any ritual as a reflective practice.

### 7.2 "My horoscope app said…"
- **Books:** apps and columns write for the **Sun sign** (or rising sign) using solar houses; Herring: horoscopes in
  this sense are "just one aspect of astrology, and are often a poor representation"; the real horoscope is the
  whole chart (EA introduction). Campion: aspects between transiting planets "are not of personal importance" and
  are the basis of Sun-sign columns; they matter to an individual only when they hit the birth chart (PA ch.13).
  Garg: the Sun-sign column began with R. H. Naylor in the *Sunday Express* in 1930 (Garg HE pp.122–134).
- **Run:** `astro horoscope --sign <sign> --period day|week` to reproduce the generic layer (the engine's
  own note says it is generic); then `transits --from … --to …` or `forecast` for the personal layer.
- **Say:** "Your app's line fits the general sky for [sign]. Here is what the same sky does to *your* chart…" Do not
  disparage the app; explain the difference.

## 8. Not astrology

| Term | What the library has | Say |
|---|---|---|
| **Spirit animal** | Nothing. The signs carry animal names because they were named after "living Creatures" (Lilly CA ch.16); the Chinese zodiac animals are a different system outside this skill | "Spirit animals come from other traditions, not Western astrology. Your sign's emblem is [the Ram]; if you like, I can describe the myth behind it" (Davies SBA). **No classical source; popular usage** |
| **Starseed** | No book in the library uses the term | "That idea doesn't come from astrology texts, so I can't read it from a chart. I can show what your chart says about [your sense of being different: Uranus, Aquarius, 11th/12th house emphasis]" — labelled as a mapping, not a starseed reading. **No classical source; popular usage** |
| **Angel numbers** (11:11, 444) | No astrology source; numerology is a separate practice; the library's one numerology overlay (Mari) is flagged "not astrology" | "Angel numbers belong to numerology, not astrology. If you'd like, I can look at what the sky was doing at the moment you noticed it (a horary-style chart)" — only if the user wants it. **No classical source; popular usage** |

## 9. Pitfalls

- **Inventing a technique** to fit the term ("your twin flame point is…"). Map to a named technique and cite it.
- **Treating popular authors as tradition.** Rose, Hall, Keiko, Woolfolk's correspondences and Davies are popular
  sources: cite them as such.
- **Selling remedies.** No stones, colours or rituals as fixes for Saturn, retrogrades or "bad" signs.
- **Converting to sidereal** for Ophiuchus questions; this skill is tropical only.
- **Ranking signs** or calling any placement doomed (Stellas; `consultation-ethics.md` §9).
- **Blaming transits for behaviour** (Boland: "it's not Mercury's fault").
- **Fating a relationship** through "soulmate" or "karmic" language; Burk: no chart shows the perfect partner or how
  long a bond lasts (`synastry.md` §1).
- **Reading another person's chart** for twin-flame or karmic questions without consent.

## 10. Sources

| Shorthand | Work (sections used) | Local file (`.cache/text/`) |
|---|---|---|
| Lilly CA | William Lilly, *Christian Astrology* (1647), Book I ch.8–14 (planets: colours, stones, days), ch.15 ("The colours of the Planets and Signs"), ch.16 (signs named after living creatures) | `108678613-Christian-Astrology-Vol-1-William-Lilly.txt` |
| Woolfolk OAB | Joanna Martine Woolfolk, *The Only Astrology Book You'll Ever Need*: sign introduction (correspondences "for amusement"), sign fact boxes, "The Decanates and Cusps" | `Woolfolk, Joanna Martine - The Only Astrology Book You'll Ever Need.txt` |
| King LSA | Teri King, *Love, Sex and Astrology*, sign headers (gems, colour, metal) | `AR___OceanofPDF.com_Love_sex_and_astrology_-_Teri_king.txt` |
| Davies SBA | Alison Davies, *The Stories Behind Astrology*: "Creating your own ritual" (crystals, birthstones), big three | `AR___OceanofPDF.com_The_Stories_Behind_Astrology_-_Alison_Davies.txt` |
| Stellas HBA | Constance Stellas, *How to Be an Astrologer*, ch.2 (aspects; "no such thing as a doomed chart"), ch.7 "Soul mates" and karmic indications (pp.183–186) | `AR___OceanofPDF.com_How_to_Be_an_Astrologer_-_Constance_Stellas.txt` |
| Hall PLA | Judy Hall, *Past Life Astrology*, ch.11 "Past lives and relationships" (pp.126–141) [Evol, popular] | `AR___OceanofPDF.com_Past_Life_Astrology_-_Judy_Hall.txt` |
| Rose WitS | Kate Rose, *Written in the Stars: The Astrology of Soulmates, Karmic Relationships, and Twin Flames* (2022) [popular] | `AR___OceanofPDF.com_Written_in_the_Stars_The_Astrology_-_Kate_Rose.txt` |
| Herring EA | Amy Herring, *Essential Astrology*: introduction (horoscopes), ch.2 note 2 (precession), ch.12 (big three), ch.17 (cusps, pp.353–354) | `AR___OceanofPDF.com_Essential_Astrology_-_Amy_Herring.txt` |
| Brennan HA | Chris Brennan, *Hellenistic Astrology*, ch.8 (tropical, sidereal, precession; printed pp.217–218) | `AR___OceanofPDF.com_Hellenistic_Astrology_-_Chris_Brennan.txt` |
| HoA 5th | *History of Astrology*, 5th ed. (All About History, 2025), "The Serpent Bearer" (pp.58–59) [popular] | `_OceanofPDF.com_All_About_History_-_History_of_Astrology_5th_Edition_2025_-_All_About_History.ocr.txt` |
| Campion PA | Nicholas Campion, *The Practical Astrologer*, ch.3 (whole zodiac in every chart), ch.5 (rising sign), ch.13 (Sun-sign columns) | `411954320-Nicholas-Campion-The-Practical-Astrologer.txt` |
| Garg HE | Garima Garg, *Heavens and Earth*, Sun-sign column history (pp.122–134) | `AR___OceanofPDF.com_Heavens_and_Earth_-_Garima_Garg.txt` |
| Boland MRB | Yasmin Boland, *The Mercury Retrograde Book*, introduction "Myth or Fact?" (pp.9–22) | `AR___OceanofPDF.com_The_Mercury_Retrograde_Book_-_Yasmin_Boland.txt` |
| Keiko PW | Keiko, *Power Wish* (pp.41–43, 160ff) [popular, manifestation] | `AR___OceanofPDF.com_Power_Wish_-_Keiko.txt` |
| Kelly TIYD | Aliza Kelly, *This Is Your Destiny*, preface, ch.1 [popular] | `AR___OceanofPDF.com_This_Is_Your_Destiny_-_Aliza_Kelly.txt` |
| Teal IPT | Celeste Teal, *Identifying Planetary Triggers*, ch.7–8 (Venus, Mars returns) | `AR___OceanofPDF.com_Identifying_Planetary_Triggers_-_Celeste_Teal.txt` |
| Kent AT | April Elliott Kent, *Astrological Transits*, ch.8 (Venus to Venus), ch.16 (Mars cycle) | `AR___OceanofPDF.com_Astrological_Transits__The_Beginners_Guid_-_April_Elliott_Kent.txt` |
| Simms PH | Planetary hours article (Maria Kay Simms attribution) + web compilation | `753818583-planetary-hours-Copy.txt` |
| Mari PA | Silva Mari, *Predictive Astrology* (numerology overlay, pp.9–33; flagged) | `732744787-Predictive-Astrology-Unlock-Ancient-Secrets-Surrounding-Numbers-Divination-and-Astrology-Silva-Mari.txt` |
| Others via links | Burk ARH, Arroyo AKT, Hand Essays, Greene SNL, Forrest CS, Sullivan SiT, Bell TYT, Warnock MM | `synastry.md`, `transits.md`, `consultation-ethics.md`, `relationship-timing.md`, `electional.md` |

**Gaps:** no library source for starseeds, spirit animals, angel numbers or month birthstones; "twin flame" appears
only in Kate Rose; Agrippa and the *Picatrix* are not in the library (Picatrix only as summarised by Warnock); no
systematic planetary number scheme beyond one Lilly line and Mari's numerology.
