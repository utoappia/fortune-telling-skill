# Fixed Stars in Western Astrology

> **Use this file when** a natal or relocated planet, angle, lot or node lies within about 1–2° of a bright
> star's longitude. Also use it for paran work, for a horary/election question involving Regulus, Spica or Algol (Lilly's
> dignity table), or when asked about the Royal or Behenian stars. It gives J2000.0 tropical longitudes **for
> cross-checking**. The lead's engine computes exact positions from a catalog, so **trust the engine over this table** if
> they disagree by more than ~3′.

## Contents
1. [Core rules (how stars are used)](#1-core-rules)
2. [Precession — moving J2000 positions to any date](#2-precession)
3. [Orbs — the schools disagree](#3-orbs)
4. [Interpreting a star contact](#4-interpreting-a-star-contact)
5. [Parans (Brady) and stars far from the ecliptic](#5-parans-and-high-latitude-stars)
6. [The four Royal Stars](#6-the-four-royal-stars)
7. [The fifteen Behenian stars](#7-the-fifteen-behenian-stars)
8. [Planetary natures — what the combinations mean](#8-planetary-natures)
9. [Master table (~60 stars)](#9-master-table)
10. [Pitfalls & ethics](#10-pitfalls--ethics)
11. [Sources](#sources)

---

## 1. Core rules

- **Only the conjunction counts** in the traditional method. Stars don't cast aspects (Avelar & Ribeiro OHS). Some
  modern authors also use oppositions, but treat those as optional and weak.
- **Only important points get a star.** Use the luminaries, the planets, the **ASC and MC** (the most important), and secondarily the Lot of
  Fortune, the nodes, and the rulers of the ASC and MC. Don't list every star near every point (OHS).
- **Select stars by magnitude and closeness to the ecliptic.** First-magnitude stars act most strongly. Second and third
  magnitude still count. Fainter stars are for special uses, e.g. nebulous clusters and the eyes in medical lore (OHS). The
  traditional canon favours stars in or near the zodiacal constellations (OHS).
- **The star's nature is added to the planet's.** If they share a nature, the effect is reinforced. Example (OHS):
  Regulus (Mars–Jupiter) on Mars intensifies the martial, commanding side and adds grandeur. On Venus it simply adds assertiveness and magnanimity to her.
- **The planet's condition still governs the outcome.** OHS example: Nietzsche's Sun on Arcturus promised fame,
  but the Sun is in fall in Libra, so the fame takes on arrogance. A star *colours* and *amplifies*. It doesn't override
  essential dignity, sect and aspects.
- **Lilly's dignity scoring** (Lilly CA, table of fortitudes and debilities). Lilly gives the 1640s positions. The J2000 positions added in the
  library's edition are shown in brackets:

| Contact | Score | Lilly's position (c. 1647) | J2000 |
|---|---|---|---|
| Conjunct **Cor Leonis / Regulus** | **+6** | 24° Leo | 29°50′ Leo |
| Conjunct **Spica** | **+5** | 18° Libra | 23°50′ Libra |
| **Caput Algol** — "in 20 Taurus or within 5°" | **−5** | ~20–21° Taurus | 26°10′ Taurus |

  (The difference of about 5° over ~353 years matches precession, 353 × 50.3″ ≈ 4.9°.) In horary, Lilly also judges
  a querent's stature or appearance from a star on the ASC (e.g., Cor Leonis near the 1st cusp) (Lilly CA).

---

## 2. Precession

- Fixed stars advance in tropical longitude at the general precession rate, **≈ 50.29″ per year (5029″/century)
  ≈ 1° in 71.6 years** (≈ 1°23.8′ per century). Avelar & Ribeiro round this to "1° every 72 years, 50″/yr".
- **Formula** (good to ~1′ over a few centuries, ignoring proper motion):
```
λ(year) ≈ λ_J2000 + (year − 2000.0) × 50.29″
e.g. 2026.0: +26 × 50.29″ = +21.8′   →  Regulus 29°50′ Leo → ≈ 0°12′ Virgo
     1844:   −156 × 50.29″ = −2°10.7′ → Antares 9°46′ Sag → ≈ 7°35′ Sag (OHS gets 7°36′)
```
- **Proper motion** matters for a few nearby, fast stars. **Arcturus** (~2.3″/yr total, mostly in declination) is the
  classic case, and α Centauri (Toliman) is another (~3.7″/yr). For charts more than a few centuries from 2000, use a catalog
  (the engine), not the formula.
- **Sign changes by precession:** a star can leave the sign that matches its constellation. Spica (in Virgo the
  constellation) is in tropical Libra, and Antares (in Scorpius) is in tropical Sagittarius (OHS). **Regulus entered tropical Virgo
  around 2011–2012.** In charts from about 2012 on, it sits in early Virgo, and modern writers make much of this.
- Positions in this file are **tropical, ecliptic of date at J2000.0**, projected along ecliptic latitude (the standard
  "zodiacal longitude" of a star, OHS). They are **not** sidereal.

---

## 3. Orbs

| School | Orb rule | Notes |
|---|---|---|
| **Traditional, by magnitude** (Avelar & Ribeiro OHS) | **1st mag 7°30′, 2nd 5°30′, 3rd 3°30′, 4th 1°30′** (radius, the star's own orb). Fainter stars need ~30′ | Only the **star's** orb counts, never the planet's, because the star belongs to a higher sphere (OHS). OHS adds that a contact at the edge of a large orb is weak, and the closer the better. A 1st-magnitude star dominates fainter ones but doesn't cancel them, especially when the fainter star is closer. |
| **Lilly (horary scoring)** | Partile, or Algol "within 5°" | Lilly CA table. |
| **Modern consensus** (Brady school; most modern software; *Brady is not in the library*) | **≈1° for conjunctions** (some use 1°30′–2° for the luminaries and 1st-magnitude stars on angles) | The brief's working orb. Use it as the default. |
| **Asteroid-style precision** (Adams) | ≤1° | For comparison only. Adams applies it to asteroids, not stars. |

**Agent default:** report contacts **≤ 1°00′** as definite and **1–2°** as "wide, mention only for 1st-magnitude stars
or the angles". Mention the traditional wider orbs only if the user is working in that tradition. **Always state the
orb in arc-minutes.**

---

## 4. Interpreting a star contact

1. **Confirm the contact** (engine longitude, orb ≤ 1°). Also check **ecliptic latitude** for stars far from the ecliptic (§5).
2. **Identify what's touched.** Angle (ASC = body, persona, life direction; MC = career, reputation), luminary
   (vitality and identity, or emotional life and the body), a planet (its significations), or a ruler.
3. **Blend natures.** The star's Ptolemaic nature + the planet's nature + the planet's condition (dignity, sect, house,
   aspects).
4. **Use the keywords** (§9). Prefer the *constructive* phrasing and note the shadow. Malefic stars (Algol, Scheat,
   Deneb Kaitos, Vindemiatrix) describe themes and pressures, not fated disasters.
5. **Look for repetition.** Several stars of the same nature, or a star echoing a natal theme, deserve emphasis. OHS
   combines Nietzsche's Moon–Antares and Sun–Arcturus (both Mars–Jupiter stars) with his angular Mars and Jupiter → a
   repeated promise of renown with a risk of excess.
6. **Fame and "rise and fall" stars** (Regulus, Antares, Aldebaran, Fomalhaut, Castor, Procyon, Altair): a common
   modern reading is "high honours that need integrity to keep". Avoid predicting a fall. Frame it as a condition.

---

## 5. Parans and high-latitude stars

- **The projection problem.** A star's zodiacal longitude is its projection onto the ecliptic. For stars far from the
  ecliptic, the longitude says little about **when** the star actually rises or culminates with a planet. Examples: Sirius
  (β ≈ −39.6°), Arcturus (β ≈ +30.7°), Vega (β ≈ +61.7°), Canopus (β ≈ −75.8°), Polaris (β ≈ +66°), Agena and Toliman
  (β ≈ −44° and −43°). OHS notes that some modern astrologers ignore latitude entirely and use stars far from the ecliptic and
  southern-sky stars, and says their validity "remains to be defined".
- **Parans (Brady method; Brady not in library — general knowledge, flagged).** At the **birth latitude**, compute for
  the birth day the moments when each star and each planet **rises, culminates, sets, anti-culminates**. A star and
  planet are in paran if they are on any of the four angles **at the same moment** (orb commonly ~±1° of RAMC
  ≈ 4 min of time; some use 30′). This uses the star's real RA/Dec, so it works for high-latitude stars.
  - Brady also reads the angle of the *star* in the paran as the life phase it describes (rising → early life,
    culminating → prime, setting → later life, anti-culminating → the legacy at the end of life). *Flagged: from memory, not library-verified.*
  - Brady also uses heliacal rising/setting "star phases" and the star rising or culminating with the Sun on the birth day. Those are outside this file's scope.
- Avelar & Ribeiro give the ancient root of parans: observers knew which stars **rise or culminate together**, used
  them to tell time and weather (Aldebaran rising with the Sun "brings rain and wind"), and some modern authors build a whole star
  mythology on the method (OHS).
- **Computation** is the same as the ACG crossing math in `astrocartography.md` §4. The difference is that here φ is
  **fixed** (the birth latitude) and you look for coincidences over the whole 24-hour day, not just at the birth instant.
- **Agent rule:** for Sirius, Vega, Canopus, Arcturus, Polaris, Agena and Toliman, **prefer parans** over longitude conjunctions. If you
  only have a longitude conjunction, call it "by zodiacal projection".

---

## 6. The Four Royal Stars

Allen (*Star Names*) passes on a Persian tradition, via Flammarion and others, of four "Royal Stars" or "Guardians of
the Heavens", each marking a quarter of the sky about 3000 BCE, near the equinoxes and solstices of that era.

| Star | J2000 | Nature (Ptolemy) | Allen's lore | Modern themes (flag: popular, Brady-derived) |
|---|---|---|---|---|
| **Aldebaran** (α Tau) | 9°47′ ♊ | Mars | A Royal Star of Persia; "eminently fortunate … riches and honour"; marked the **vernal equinox** about 5000 years ago | Integrity is the condition of success; eloquence, courage. Often called the "Watcher of the East". |
| **Regulus** (α Leo) | 29°50′ ♌ | Mars–Jupiter | The Lion's heart; the royal star par excellence | Leadership and honours. The popular warning is that revenge or pettiness costs what has been won. Often called the "Watcher of the North" (summer solstice). |
| **Antares** (α Sco) | 9°46′ ♐ | Mars–Jupiter | One of the four Royal Stars of Persia, about 3000 BCE | Intensity, courage, obsession, the "all or nothing" star. Often called the "Watcher of the West" (autumn equinox). |
| **Fomalhaut** (α PsA) | 3°52′ ♓ | Venus–Mercury | "Hastorang" in Persia; a Royal Star near the **winter solstice**; portends eminence, fortune, power | Idealism and vision; a magical or mystical streak; fame with the danger of corruption (OHS). Often called the "Watcher of the South". |

- **Disagreement:** which Royal Star belongs to which direction or season varies among modern writers, because precession
  over five millennia moves them a full sign or more. Allen himself presents the four-guardian scheme as uncertain lore. Treat
  the "watcher" labels as **[Mod] mythology**, not doctrine.
- The four form a **loose grand cross** in the fixed signs (Campion's *Practical Astrologer* caption: once the "Rulers
  of the Year").

---

## 7. The Fifteen Behenian Stars

Fifteen stars used in **medieval Hermetic magic** (the pseudo-Hermetic *Liber de XV stellis*, transmitted by
Agrippa, *De occulta philosophia* II). Each has a stone, a plant and a sigil for talismans, made when the
star is angular or with the Moon. **[Trad-magic]**. *The Agrippa and Hermes texts are not in the library. The list below is from
general knowledge, partly confirmed by History-of-Astrology 2022, which names "Gienah Corvi" as a Behenian star with
burdock and onyx.*

| # | Star | J2000 | Agrippa nature | Stone | Plant |
|---|---|---|---|---|---|
| 1 | Algol | 26°10′ ♉ | Saturn–Jupiter | diamond | black hellebore |
| 2 | Pleiades (Alcyone) | 0°00′ ♊ | Moon–Mars | crystal | fennel |
| 3 | Aldebaran | 9°47′ ♊ | Mars–Venus | ruby/carbuncle | milk thistle |
| 4 | Capella | 21°51′ ♊ | Jupiter–Saturn | sapphire | horehound |
| 5 | Sirius | 14°05′ ♋ | Venus | beryl | juniper (savin) |
| 6 | Procyon | 25°47′ ♋ | Mercury–Mars | agate | marigold / pennyroyal |
| 7 | Regulus | 29°50′ ♌ | Jupiter–Mars | granite (garnet) | celandine |
| 8 | Alkaid (tail of Ursa Major) | 26°56′ ♍ | Venus–Moon | magnet (lodestone) | chicory |
| 9 | Gienah Corvi / Algorab ("Ala Corvi") | 10°44′ / 13°27′ ♎ | Saturn–Mars | onyx | burdock |
| 10 | Spica | 23°50′ ♎ | Venus–Mercury | emerald | sage |
| 11 | Arcturus | 24°14′ ♎ | Mars–Jupiter | jasper | plantain |
| 12 | Alphecca | 12°18′ ♏ | Venus–Mars | topaz | rosemary |
| 13 | Antares | 9°46′ ♐ | Mars–Jupiter | amethyst / sardonyx | birthwort (aristolochia) |
| 14 | Vega | 15°19′ ♑ | Mercury–Venus | chrysolite | winter savory |
| 15 | Deneb Algedi | 23°33′ ♒ | Saturn–Mercury | chalcedony | marjoram |

- **Disagreement:** the "Wing of the Crow" is identified as **Gienah (γ Crv)** by some writers (History of Astrology 2022)
  and as **Algorab (δ Crv)** by others.
- **Agrippa's natures sometimes differ from Ptolemy's** (e.g., Sirius = Venus in Agrippa but Jupiter–Mars in Ptolemy;
  Spica = Venus–Mercury vs Venus–Mars). In chart **interpretation**, use the Ptolemaic natures in §9. Use Agrippa's only
  in a magical or talismanic context.

---

## 8. Planetary natures

Ptolemy (Tetrabiblos I.9) gives each star a planetary "temperament". Avelar & Ribeiro summarise what the
combinations signify **[Trad]**:

| Nature | Signifies (OHS, condensed) |
|---|---|
| Saturn | Jealousy, greed, labour, struggles, falls, imprisonment, poverty. With benefics → seriousness, sober thought |
| Saturn–Jupiter | Mental gifts, inheritances, sound judgment, magnanimity, some wealth |
| Saturn–Mars | Betrayal, aggression, confrontation, cruelty |
| Saturn–Venus | Envy, slander, loneliness, shameful acts, mediocrity |
| Saturn–Mercury | Studiousness and depth. Badly placed: slander, betrayal, theft |
| Jupiter | Good manners, justice, modesty, faith, honours, riches |
| Jupiter–Mars | Command and conquest, daring, great accomplishments; can be aggressive or obstinate |
| Jupiter–Venus | Beauty, honesty, fidelity, honours and wealth through friends or women |
| Jupiter–Mercury | Teaching, administration, languages, eloquence |
| Mars | Aggression, fights, danger, injury. Well configured: martial honours |
| Mars–Sun | Daring, leadership, trouble with authority; danger by fire |
| Mars–Venus | Unexpected luck and inheritance with benefics; otherwise passion and luxury |
| Mars–Mercury | Quick wit, sharp tongue, notoriety, sometimes dishonour |
| Mars–Moon | Hardship, toil, drink, travel, exile |
| Venus | Beauty, grace, art, sociability |
| Venus–Mercury | Ingenuity, charm, artistic talent |
| Mercury | Intellect, learning, success through trade, books, study |

OHS notes that Sun or Moon natures, and the combinations Saturn–Sun, Saturn–Moon, Jupiter–Sun, Jupiter–Moon, Venus–Moon and Mercury–Moon, **don't
appear in the traditional sources**. They come from 19th–20th-century authors. Modern tables (Robson) also add the outer planets.
OHS deliberately excludes these, and so does this file.

---

## 9. Master table

**Columns:** J2000 tropical longitude (deg°min′ sign) · visual magnitude (modern scale, approx.; OHS's
magnitudes use the *traditional* visibility scale and can differ) · Ptolemaic nature · keywords.
Longitude sources: **OHS table (2000.0)** cross-checked against commonly published modern values. Where they differ by
more than 2′, both are given. **Uncertainty is about ±2′ for most stars.** Keywords: [OHS] = Avelar & Ribeiro. Unmarked = synthesised
traditional and modern consensus (Robson and Brady style, *not in library*, flagged as general knowledge).

| Star | Bayer | J2000 λ | Mag | Nature | Keywords |
|---|---|---|---|---|---|
| Deneb Kaitos (Diphda) | β Cet | 2°35′ ♈ | 2.0 | Saturn | Restraint, inertia, frustration of plans, self-undoing [OHS: Saturn] |
| Algenib | γ Peg | 9°09′ ♈ | 2.8 | Mars–Mercury | Notoriety, but also dishonour and violence [OHS] |
| Alpheratz (Sirrah) | α And | 14°18′ ♈ | 2.1 | Jupiter–Venus | Honour, abundance, independence, love of freedom [OHS] |
| Mirach | β And | 0°24′ ♉ | 2.1 | Venus | Beauty, love, marriage, artistic gifts, receptivity |
| Sheratan | β Ari | 3°58′ ♉ | 2.6 | Mars–Saturn | Injury, defeat, rash beginnings |
| Hamal | α Ari | 7°40′ ♉ | 2.0 | Mars–Saturn | Headstrong independence, impulsive force, brutality if afflicted |
| Menkar | α Cet | 14°19′ ♉ | 2.5 | Saturn | Disgrace, illness, loss; caught up in collective misfortune |
| **Algol** | β Per | **26°10′ ♉** | 2.1 (var.) | Saturn–Jupiter | "Most malefic star". Instability, obstinacy, violence, "losing one's head"; also used in elections for **victory** [OHS]. Modern: intense passion, raw feminine power or rage. **Lilly −5 within 5°** |
| Alcyone (Pleiades) | η Tau | 0°00′ ♊ (29°59′ ♉) | 2.9 | Moon–Mars | Ambition, turbulence, mourning ("something to weep about"), eye trouble (trad.) [OHS: ambition, greed, turbulence] |
| Mirfak | α Per | 2°05′ ♊ | 1.8 | Jupiter–Saturn | The warrior or hero's force; courage |
| **Aldebaran** | α Tau | **9°47′ ♊** | 0.85 | Mars | Royal star. Intelligence, eloquence, integrity, popularity, courage; ferocity or revolt can cost honours [OHS] |
| Rigel | β Ori | 16°50′ ♊ | 0.1 | Jupiter–Saturn | Renown, honour, ingenuity, inventiveness [OHS]; the educator |
| Bellatrix | γ Ori | 20°57′ ♊ | 1.6 | Mars–Mercury | Quick success, military honours, sudden reversal; sharp speech |
| Capella | α Aur | 21°51′ ♊ | 0.1 | Mars–Mercury | Courage, curiosity (sometimes sarcastic), love of novelty; wealth and renown with envy [OHS] |
| El Nath | β Tau | 22°35′ ♊ | 1.65 | Mars | Eminence, fortune, energy, combativeness |
| Alnilam | ε Ori | 23°28′ ♊ | 1.7 | Jupiter–Saturn | Brief public honours; integrity under pressure |
| Polaris | α UMi | 28°34′ ♊ | 2.0 | Saturn–Venus | Orientation, direction, steadfastness; burdens (trad.). **β ≈ +66°: use parans** |
| **Betelgeuse** | α Ori | **28°45′ ♊** | 0.5 (var.) | Mars–Mercury | "One of the most beneficial stars": honour, prosperity, martial success, some instability [OHS] |
| Alhena | γ Gem | 9°06′ ♋ | 1.9 | Mercury–Venus | Artistic gifts, a mission or cause; vulnerability (the "wounded foot" of lore) |
| **Sirius** | α CMa | **14°05′ ♋** | −1.46 | Jupiter–Mars | Great honour, renown, riches, fidelity and devotion; also petulance, boldness, pride [OHS]; "the scorching one". **β ≈ −40°: parans preferred** |
| Canopus | α Car | 14°58′ ♋ | −0.7 | Saturn–Jupiter | Dignity, piety, knowledge, travel; the navigator [OHS]. **β ≈ −76°** |
| Castor | α Gem | 20°14′ ♋ | 1.6 | Mercury | Acute intellect; success in law and publishing that may not last [OHS] |
| **Pollux** | β Gem | **23°13′ ♋** | 1.15 | Mars | Inventive, daring spirit; impatience, even cruelty [OHS]; craft, boxing (lore) |
| Procyon | α CMi | 25°47′ ♋ | 0.4 | Mercury–Mars | Provocative, petulant, proud but tentative [OHS]; sudden rise and fall |
| Praesepe (Beehive) | M44 (Cnc) | 7°20′ ♌ | 3.7 | Mars–Moon | Nebulous: eyesight (trad.), restlessness, fertile but scattered ideas; disgrace if afflicted |
| Asellus Borealis | γ Cnc | 7°32′ ♌ | 4.7 | Mars–Sun | Generosity and courage, risk of violence or accidents; eyes (trad.) [OHS] |
| Asellus Australis | δ Cnc | 8°43′ ♌ | 3.9 | Mars–Sun | As above [OHS] |
| Acubens | α Cnc | 13°38′ ♌ | 4.3 | Saturn–Mercury | Cunning, sheltering, hidden dealings |
| Dubhe | α UMa | 15°12′ ♌ | 1.8 | Mars | Determination, assertion, dominating force (Ptolemy gives the bright Ursa Major stars to Mars) |
| Alphard | α Hya | 27°17′ ♌ | 2.0 | Saturn–Venus | Wisdom and artistic gifts, hindered by passion and excess [OHS]; "poison" (lore) |
| **Regulus** | α Leo | **29°50′ ♌** (≈0°12′ ♍ in 2026) | 1.35 | Mars–Jupiter | Royal star. Honour, magnanimity, desire for power; misuse leads to violence or ruin [OHS]. **Lilly +6** |
| Zosma | δ Leo | 11°19′ ♍ | 2.6 | Saturn–Venus | The outsider or "victim" who sees injustice; egotism or disgrace if afflicted |
| Denebola | β Leo | 21°37′ ♍ | 2.1 | Saturn–Venus | Nobility and good judgement, yet regret, anxiety, going against society [OHS] |
| Alkaid (Benetnasch) | η UMa | 26°56′ ♍ | 1.85 | Mars (Ptolemy, Ursa Major) / Venus–Moon (Agrippa) | Leadership in grave matters, mourning; Behenian |
| Vindemiatrix | ε Vir | 9°56′ ♎ | 2.8 | Saturn–Mercury | Falsity, loss, the "widow-maker" of lore (soften this). Harvest and gathering; careful thought |
| Gienah Corvi | γ Crv | 10°44′ ♎ | 2.6 | Mars–Saturn | Greed, cunning, hot-headed revenge (History of Astrology 2022); Behenian candidate |
| Algorab | δ Crv | 13°27′ ♎ | 2.9 | Mars–Saturn | Malevolence, destructiveness, lies, slander [OHS] |
| **Spica** | α Vir | **23°50′ ♎** | 0.97 | Venus–Mars | "Beneficial star": renown, riches, love of art and science [OHS]; a gift or protection. **Lilly +5** |
| **Arcturus** | α Boo | **24°14′ ♎** | −0.05 | Mars–Jupiter (Ptolemy) | Determination, honour, renown; restlessness and extravagance [OHS]. Pathfinder. **High proper motion; β ≈ +31°** |
| Alphecca (Gemma) | α CrB | 12°18′ ♏ | 2.2 | Venus–Mercury | Brilliance, honour, poetic and artistic talent [OHS] |
| Zuben Elgenubi | α Lib | 15°05′ ♏ | 2.75 | Saturn–Mars [OHS] — **disputed** | Betrayal, poisoning, difficulty forgiving [OHS]; modern: social reform, sacrifice |
| Zuben Eschamali | β Lib | 19°22′ ♏ | 2.6 | Jupiter–Mercury | Good fortune, honour, happiness [OHS] |
| Unukalhai | α Ser | 22°04′ ♏ | 2.6 | Saturn–Mars | Intrigue, jealousy, accidents [OHS] |
| Agena (Hadar) | β Cen | 23°48′ ♏ | 0.6 | Venus–Jupiter | Health, honour, friends, refinement [OHS]. **β ≈ −44°** |
| Toliman (Rigil Kentaurus) | α Cen | 29°29′ ♏ (OHS 29°32′) | −0.3 | Venus–Jupiter | Beneficence, friends, honourable position, refinement [OHS]. **β ≈ −43°; high proper motion** |
| **Antares** | α Sco | **9°46′ ♐** | 1.0 (var.) | Mars–Jupiter | Royal star. Liberty and impatience turning to obstinacy and destructiveness [OHS]; intensity, all-or-nothing |
| Ras Algethi | α Her | 16°09′ ♐ | 3.1 (var.) | Mercury (Ptolemy, Hercules) / Mars–Venus (OHS table) — **disputed** | Strength, ambition |
| Rasalhague | α Oph | 22°27′ ♐ | 2.1 | Saturn–Venus | Healing and serpent wisdom (Ophiuchus); trad. misfortune through excess |
| Lesath | υ Sco | 24°01′ ♐ | 2.7 | Mercury–Mars | Malevolence, envy, a sharp tongue [OHS]; danger from rashness |
| Facies | M22 (Sgr) | 8°18′ ♑ | ~5.1 | Sun–Mars | Eye problems, accidents [OHS]; modern: ruthless focus, the "face" of power |
| Nunki | σ Sgr | 12°23′ ♑ | 2.0 | Jupiter–Mercury | Truthfulness, optimism, religious or educational authority |
| **Vega** (Wega) | α Lyr | **15°19′ ♑** | 0.03 | Venus–Mercury | Benefit, idealism, hope, tinged with sobriety [OHS]; artistic charisma. **β ≈ +62°: parans** |
| Altair | α Aql | 1°47′ ♒ | 0.77 | Mars–Jupiter | Daring, confidence, bravery; sudden but short-lived fortune [OHS] |
| Sadalsuud | β Aqr | 23°24′ ♒ | 2.9 | Saturn–Mercury | "Luck of lucks" (Arabic name); fortune, but trouble through overreach |
| Deneb Algedi | δ Cap | 23°33′ ♒ | 2.85 | Saturn–Jupiter | Ambiguous gifts: success or misfortune; honours won through effort and struggle [OHS]; law and justice |
| Sadalmelik | α Aqr | 3°21′ ♓ (**OHS 3°45′**) | 2.95 | Saturn–Mercury | Persecution or legal trouble (trad.); the "luck of the king" (name) |
| **Fomalhaut** | α PsA | **3°52′ ♓** | 1.16 | Venus–Mercury | Royal star. Great honours, with a constant risk of corruption [OHS]; idealism, magic, vision |
| Deneb Adige | α Cyg | 5°20′ ♓ | 1.25 | Venus–Mercury | Ingenious, lively intellect, ease of learning [OHS] |
| Achernar | α Eri | 15°19′ ♓ | 0.46 | Jupiter | Honours and good fortune; religion, charity [OHS]. **β ≈ −59°** |
| Markab | α Peg | 23°29′ ♓ | 2.5 | Mars–Mercury | Honours and riches; danger from fire, cuts or fevers (trad.) |
| Scheat | β Peg | 29°22′ ♓ | 2.4 | Mars–Mercury | Trad. "extreme misfortune", drowning lore. **Soften to:** sea or water risks, unorthodox thinking, independent mind |

**Flagged longitude disagreements and uncertainties**
- **Sadalmelik:** OHS gives 3°45′ ♓ (2000). Widely published modern tables give ~3°21′ ♓. **Check with the engine.**
- **Toliman:** OHS 29°32′ ♏ vs ~29°29′ ♏ elsewhere. Proper motion makes the epoch matter.
- **Vindemiatrix:** OHS's table is partly illegible (~9°57′ ♎); 9°56′ is used here.
- **Alcyone:** sits on the Taurus–Gemini cusp (29°59′ ♉ / 0°00′ ♊ at 2000), so the sign depends on the exact epoch.
- **Ptolemaic natures:** OHS's narrative calls Arcturus "similar to Mars and Venus", but its own table and Ptolemy say
  Jupiter–Mars. The table is used here. **Zuben Elgenubi:** OHS (Saturn–Mars) vs Ptolemy's statement about the stars at the tips of the
  Claws (Jupiter–Mercury, from general knowledge) vs Robson's Jupiter–Mars/Saturn–Venus. **Disputed.**
- Positions not in the OHS table (Mirfak, Polaris, Dubhe, Alkaid, Alhena, El Nath, Bellatrix, Alnilam, Gienah, Nunki,
  Sheratan, Hamal, Menkar, Mirach) come from **general knowledge** and are ±3′ uncertain.

---

## 10. Pitfalls & ethics

- **Wrong epoch.** Always precess (§2). A 1900 chart with J2000 positions is ~1°24′ off, enough to create or lose a
  contact.
- **Sidereal confusion.** Some star lists are sidereal (Vedic) or use constellation boundaries. **This file is tropical.**
- **High-latitude stars by longitude only.** Sirius, Vega, Arcturus and Canopus are not "on" a planet just because the
  longitudes match (§5).
- **Over-listing.** Five faint stars within 2° add noise. Keep to 1st and 2nd magnitude plus the classic malefics, within ≈1°.
- **Fatalism.** Traditional keywords ("blindness", "beheading", "drowning", "widow-maker", "violent death") are
  **historical lore**. Never tell a client they will be blinded, killed or widowed. Translate them into psychological or
  vocational themes and areas where some care is wise. No medical predictions.
- **Star vs planet hierarchy.** A star intensifies a planet and colours its expression. Essential and accidental dignity still decide
  whether the outcome is fortunate (OHS; Lilly's numeric scores sit *alongside* the other fortitudes, not above them).

---

## Sources

| Shorthand | Work | Local file (`.cache/text/`) |
|---|---|---|
| OHS | Helena Avelar & Luís Ribeiro, *On the Heavenly Spheres* — ch. "Fixed Stars" (natures, orbs by magnitude, star table 1900–2050) | `AR___OceanofPDF.com_On_the_Heavenly_Spheres_-_Helena_Avelar.txt` (also `518684605-Helena-Avelar-Luis-Ribeiro-On-the-Heavenly-Spheres-….txt`) |
| Lilly CA | William Lilly, *Christian Astrology* (1647), table of fortitudes/debilities; Head/Tail of Dragon | `108678613-Christian-Astrology-Vol-1-William-Lilly.txt` |
| Allen | Richard Hinckley Allen, *Star Names: Their Lore and Meaning* (Royal Stars, lore) | `AR___OceanofPDF.com_Star_Names_Their_Lore_n_Meaning_-_Richard_H_Allen.txt` |
| HoA22 | *History of Astrology*, 2nd ed. (2022) — Gienah Corvi as Behenian | `AR___OceanofPDF.com_History_of_Astrology_-_2nd_Edition_2022_-_History_of_Astrology.txt` |
| Campion | Nicholas Campion, *The Practical Astrologer* (Royal Stars as "Rulers of the Year") | `411954320-Nicholas-Campion-The-Practical-Astrologer.txt` |
| Adams | Jessica Adams, *Asteroid Astrology* (1° orb, for comparison only) | `227267658-Asteroid-Astrology-by-Jessica-Adam.txt` |

**Not in library (stated from general knowledge and flagged in the text):** Bernadette Brady, *Brady's Book of Fixed
Stars* (parans, star phases); Vivian Robson, *The Fixed Stars and Constellations in Astrology* (modern keyword
conventions); Ptolemy, *Tetrabiblos* I.9 (natures, cited via OHS); Agrippa, *De occulta philosophia* II (Behenian
stones, plants, natures).
