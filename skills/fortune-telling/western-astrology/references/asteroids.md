# Asteroids: Ceres, Pallas, Vesta, Juno and the Other Named Asteroids

> **Use this file when** a reading includes Ceres, Pallas, Juno or Vesta: by sign, by house, in aspect to a planet, in synastry, or by transit.
> Also use it when one of the asteroids with real book content comes up (Psyche, Eros, asteroid Lilith 1181, Toro, Sappho, Amor, Pandora,
> Icarus, Diana, Hidalgo, Urania, Hygeia, Nemesis, Hera), or when you need to decide whether an asteroid deserves a mention at all.
> Astronomy, the short sign table and the glossary of minor named asteroids stay in `minor-bodies.md` §5. Zodiac: **tropical** only. Every claim is attributed; see `## Sources`.

## Contents
1. [Engine: what is computed and how to ask for it](#1-engine)
2. [How to weigh asteroids (orbs, ranking, when to mention)](#2-how-to-weigh)
3. [Core meanings of the big four](#3-core-meanings)
4. [Ceres](#4-ceres): signs, houses, aspects
5. [Pallas Athene](#5-pallas-athene): signs, houses, aspects
6. [Vesta](#6-vesta): signs, houses, aspects
7. [Juno](#7-juno): signs, houses, aspects, partner images
8. [Asteroid-to-asteroid aspects](#8-asteroid-to-asteroid-aspects)
9. [Synastry](#9-synastry)
10. [Composite and Davison](#10-composite-and-davison)
11. [Transits, progressions, returns](#11-transits-progressions-returns)
12. [Other asteroids with real book content](#12-other-asteroids)
13. [Where the sources disagree](#13-source-disagreements)
14. [Pitfalls](#14-pitfalls)
15. [Sources](#sources)

**Citation key.** G&B = George & Bloch, *Asteroid Goddesses*. It is an unpaged docx, so we cite **3000-character chunks** as printed by
`booktool.py`. ASelf = George, *Astrology and the Authentic Self* (pages). ASTEROIDS = anonymous docx (chunks). Adams = *Asteroid Astrology*
(PDF pages). Hayden = *Hayden's Book of Synastry* (PDF pages).

---

## 1. Engine

| Need | Command (Python engine `engine/py/astro.py`; flags verified with `help`) | Notes |
|---|---|---|
| Natal positions, houses and natal aspects | `chart <birth flags> --asteroids` | Adds Ceres, Pallas, Juno and Vesta to `points` and `aspects`. **Aspects use the planetary orb set** (8° conj/opp, 10° with a luminary). That is much wider than any asteroid source (§2.1), so filter by hand |
| Raw longitude, speed, retrograde, declination at any moment | `positions --at DATE --bodies ceres,pallas,juno,vesta` | Use it for a partner's asteroids or a progressed date |
| Transiting asteroids hitting natal points | `transits <birth flags> --from D --to D --bodies ceres,pallas,juno,vesta` | Natal **targets** are the planets, Chiron, the node, ASC and MC only |
| Transits **to** natal asteroids | Not a target in `transits`. Take the natal asteroid longitude from `chart --asteroids`, then scan `ephemeris --from D --to D --bodies jupiter,saturn,… [--step 1]` | Daily longitudes. Read the exact hits from those |
| Two charts with asteroids | `wheel <A flags> <b- flags> --asteroids --cross-aspects [--cross-orb 3] --out FILE.svg` | Inter-chart lines include the asteroids. The JSON summary gives only a count. **`synastry` and `composite` ignore `--asteroids`** (checked), so for a written list compare two `chart --asteroids` outputs |
| Davison chart | `davison … --asteroids` | Does include the four |
| Asteroid return | `return --type ceres\|pallas\|juno\|vesta --asteroids (--year Y \| --after D)` | Computable, but no library source interprets asteroid returns (§11) |
| Progressed asteroids | `progress` does **not** include them. Get them with `positions --at <birth + age-in-days>` | No source gives rules for progressed asteroids beyond Ceres (§11) |
| Eris | `--extra eris` | See `minor-bodies.md` §6 |
| Hygeia, Psyche, Eros, Lilith 1181, Sappho, Amor, Toro and the rest | **Not computed.** Ask the user for positions from an asteroid-capable site (both Adams p.4 and ASTEROIDS chunk 1 send readers to astro.com's "additional objects" box by asteroid number) | Never estimate their positions |

---

## 2. How to weigh

### 2.1 Orbs, by source

| Source | Orb practice |
|---|---|
| **George ASelf pp.174–175** (big four only) | **Conjunct an angle, conjunct or opposite a luminary, or conjunct the ASC ruler:** up to 10°, or ≤5° if the aspect crosses a sign boundary. **Square a luminary; conjunct or opposite an inner planet, the Nodes or an outer planet:** ≤5°. **Completing a T-square or grand trine; trine or sextile a luminary or the ASC ruler:** ≤4°. Use smaller orbs for minor asteroids |
| ASTEROIDS chunks 1–4 | Ceres (a dwarf planet): your normal natal orbs. Pallas, Juno, Hygeia: major aspects including the **quincunx**, 1–2° (Vesta: majors, 1–2°, quincunx not listed). Minor named asteroids: 1–2°, some entries 1° (Sappho chunk 14, Psyche chunk 62) |
| Adams p.24 | **≤1°** ("sacred geometry is precise"); same-degree patterns are shown exact |
| George LN (dark-goddess asteroids; `minor-bodies.md` §1) | 1–3° |
| G&B | No orb rule. Reads **harmonious vs stressful** aspects (below) |
| **Agent default** | Big four: George ASelf's tiers for natal work. Minor named asteroids: ≤1–2°, conjunction and opposition first. Transits **by** an asteroid: ≤1° (they move fast; ASelf p.111). The engine's chart orbs are wider than all of these, so drop anything outside the tier |

### 2.2 Ranking prominence (George ASelf pp.174–175)
1. **High:** conjunct or opposite the Sun or Moon; conjunct the ASC ruler; conjunct an angle (ASC and MC count more than DSC and IC).
   The asteroid adds its story to that planet or point.
2. **Moderately high:** square a luminary, or conjunct or opposite Mercury, Venus or Mars. **Moderate:** conjunct the Nodes.
   **Moderately low:** conjunct or opposite an outer planet.
3. **Low:** completes a T-square or grand trine; trine or sextile a luminary or the ASC ruler. An angular house (1st, 10th) gives a
   stray asteroid some weight.
4. **Nil:** no link to anything important. Skip it in a normal-length reading. **Exception:** an outer-planet transit to the asteroid
   activates its theme for as long as the transit lasts.

Then **combine** the asteroid with the planet or angle it contacts. Next modify it by sign and house, then by its other aspects (ASelf p.175).
George adds that in a mythic reading the **story** of the goddess often lands harder than keyword synthesis by sign or house (ASelf pp.167, 175).

### 2.3 Fitting asteroids into the reading
- **Planets first.** Asteroids refine a reading and never override the planets (`minor-bodies.md` §1, §8). Mention one only if it is
  High or Moderately high (§2.2), repeats a theme the planets already show, or the question is its topic: Juno for commitment, Ceres for
  parenting, food or grief, Pallas for study, strategy or the father, Vesta for vocation, devotion or celibacy.
- **Topic routing:** relationship → Venus for attraction plus Juno for what sustains commitment (ASelf p.196; §9.2). Vocation → asteroids
  on the MC or on the rulers of the 2nd, 6th and 10th houses (ASelf p.204).
- **Mythic clusters (ASelf p.178):** when Ceres is prominent, also check Demeter, Proserpina/Persephone and Pluto. Related deities
  that are all prominent or tightly linked strengthen the theme.
- **Personal-name asteroids** (e.g. a partner's name on Venus): George reports striking cases (ASelf pp.176–177). They need a full
  asteroid list that the engine cannot produce, so mention them only if the user supplies positions.
- **G&B's integration note** (chunks 44, 71, 96, 121): with stressful aspects, once the competing needs are integrated, the person "no longer needs
  stress to learn balance". Present stressful contacts as **tasks**, not fates.
- **Presentation:** follow the skill's results-first style. Give the theme, not the asteroid lore, unless asked how or why.

---

## 3. Core meanings

| | **Ceres** ⚳ (1) | **Pallas Athene** ⚴ (2) | **Vesta** ⚶ (4) | **Juno** ⚵ (3) |
|---|---|---|---|---|
| Myth core | Grain mother who loses Persephone to Pluto, grieves, withholds the harvest, wins a seasonal return (G&B ch.4–5, chunk 43) | Born armoured from Jupiter's head; wisdom, war strategy and justice; denies her mother Metis (G&B ch.6–7, chunks 58, 71) | Hearth-fire keeper; vestal priestesses; "virgin" once meant *whole in herself* (G&B ch.8–9, chunks 85, 96) | Queen and wife of Jupiter; betrayed, jealous, leaves and returns (G&B ch.10–11, chunks 108, 121) |
| Principle (G&B) | Unconditional love; nurture | Creative intelligence; perception | Focus and commitment; self-integration | Relatedness; committed partnership |
| Mandala angle (G&B chunks 23–26) | IC: roots, family | MC: visible achievement | ASC: self-containment | DSC: the other |
| Rulerships (G&B) | Cancer; Taurus–Scorpio; Virgo | Libra, Leo, Aquarius | Virgo, Scorpio | Libra, Scorpio |
| Pathology (G&B "in the horoscope" intros) | Repeated loss from grasping and over-attachment (chunk 43) | Fear of success, from the split between mind and femininity (chunk 71) | Alienation in intimacy, from thwarted instincts (chunk 96) | Jealousy and discontent in an unequal bond (chunk 121) |
| Its "cycle" (crisis that teaches; chunks 24–26) | Loss and return; sharing and letting go bring reunion | Life structures torn down and rebuilt; the mind's eye seeds form | Retreat to renew the "virgin" self | Union and separation; forgiveness and fair play deepen bonds |
| Rulership lists (G&B) | Procreation timing; parent–child (incl. step, foster, adoptive); childcare and education; family and clan; nursing, social work, hospice; agriculture, gardening, ecology; food trades and food complexes; animals; labour and productivity (chunk 44) | Intelligence and perception; design and crafts; healing (Pallas in her aspect as Hygeia); politics, law, justice, minority defence, martial arts; professional excellence and sexism at work (chunks 71–72) | Personal routines and integration; sexuality and sexual complexes; devotion, vows, ritual, retreat; scholars and keepers of teachings; work as a calling; brother- and sisterhoods; tradition, security, contracts, locks and keys (chunks 96–97) | All one-to-one partnerships; courtship-to-divorce rites; etiquette and hospitality; adornment; performing arts; women's rights; the powerless (abused, minorities, disabled); weather and air (chunks 121–122) |
| George ASelf (2008) gloss | Bonding through food as love; loss and return; parents' over-protectiveness; hospice and earth care (pp.167–169) | Father's daughter; career vs relationship split; healing and immune shield (Hygeia); androgyny (pp.169–171) | Sacred sexuality; relationship with oneself; inner work fuelling a vocation (pp.172–174) | Urge to build a future with an equal; rage at betrayal; co-dependency; redefining marriage (pp.171–172) |

Health-related rulerships (Ceres: gynaecology, menstrual milestones, food disorders; Vesta: fertility and potency; Pallas: perception and
learning difficulties, healing methods) are **themes only**. Never diagnose. For health questions and any remedies see `medical.md`.

---

## 4. Ceres

**Frame (G&B chunk 44):** Ceres covers self-worth, parents and children, attachment, dependency, loss, rejection, grief, sharing, work and
productivity. **Sign** = the style of giving and needing nurture, and what makes one feel unconditionally accepted. **House** = where nurture
is most needed and given, and where self-love or self-rejection gets learned. **Aspects** = how nurturing fits with the rest of the psyche.

### 4.1 Ceres in the signs (G&B chunks 45–48)

| Sign | Feels loved / nurtures through | Imbalance |
|---|---|---|
| Aries | Being granted independence; nurtures others' self-reliance | Feeling dominated, or pushed to autonomy too early |
| Taurus | Touch, holding, physical stability; provides tangibly; self-worth from providing for oneself | Over-identifying with possessions; hoarding from fear of lack |
| Gemini | Being talked to, taught, listened to; nurtures by sharing knowledge | Feeling mentally inadequate; learning blocks; impressing or manipulating with words |
| Cancer | Bonding with the mother, being fed, feeling loved; excels at physical and emotional care | Deprived or smothered as a child, leading to neediness and dependency |
| Leo | Pride, confidence, encouragement of creativity; helps others express themselves | Can't create something to be proud of, so rejects oneself |
| Virgo | Service, competence, mastering a skill; teaches excellence | Constant criticism in childhood, then perfectionism and fault-finding |
| Libra | Cooperation, harmony, fair relating; teaches good conduct between equals | So other-directed that acceptance outranks self-determination |
| Scorpio | Deep, intimate bonding; acts as a catalyst who transforms or heals others | Isolation turning into jealousy, envy, revenge |
| Sagittarius | Freedom to explore; gives others a philosophy or meaning | Feeling life is meaningless; aimless wandering |
| Capricorn | Achievement, responsibility, practical tools for success | Love equated with performance; achieving to gain recognition |
| Aquarius | Respect for individuality; accepting others' eccentricity | Given freedom without limits ("rebel without a cause") |
| Pisces | Compassion, union with something greater; relieves suffering | Too little reassurance in childhood, leading to helplessness and a victim–martyr pattern |

### 4.2 Ceres in the houses (G&B chunks 48–50)

| House | Key |
|---|---|
| 1st | Comes across as nurturing and concerned; identifies as parent or provider; must also nurture oneself |
| 2nd | Nurtures by providing food, shelter, money; possessive attachment to loved ones or things; pampers oneself by buying |
| 3rd | Nurtures by teaching and feeding ideas; builds networks linking friends |
| 4th | Idealised mother and home; the parent role is the chart's foundation. Near the IC the loss-and-return or rejection-and-acceptance myth is the psychological bedrock |
| 5th | Nurture issues lived through children or creative work; fed by play and by risk |
| 6th | Meets needs by keeping the family running; service in nutrition and health; a working parent or work ethic |
| 7th | Needs to nurture or be nurtured by the mate; parent as model for partnership; may stay in a dependent tie to the partner |
| 8th | Nurture through intense experiences and deep emotional bonds; sexuality part of giving and receiving care; hospice work |
| 9th | Nurtures through knowledge, truth, travel; philosophies about basic human needs, or worship of a mother goddess |
| 10th | Cares for others through career (child services, health, food business). Love may have been **conditional on achievement**, so must learn to love oneself for being, not doing |
| 11th | Nurture extended to groups (co-ops, support groups, communes); humanitarian visions; mothering through friends |
| 12th | Karmic themes in parenting; loss, illness, rejection, or estrangement from parents or children. **Grief eases by helping others in pain**; capacity for universal compassion |

### 4.3 Ceres aspects to the planets (G&B chunks 50–57)
G&B give only two columns: *harmonious* (easy blending) and *stressful* (conflict between the need to nurture and the other planet's need).

| Pair | Harmonious | Stressful | Resolution (G&B) |
|---|---|---|---|
| Ceres–Sun | Identity as nurturer; serves family or humanity; productive and fruitful; sometimes work with the dying | Being oneself vs caring for others; self-sacrifice or denied intimacy; smothering, separation, low self-image, recurring depression or rejection | Build self-worth so support can flow both ways; counselling helps |
| Ceres–Moon | Needs to be needed; gives selflessly | Own needs vs family's; separation anxiety, fear of rejection, isolation | Mutually supportive emotional bonds |
| Ceres–Mercury | Feels loved when understood; rapport with children, animals, plants | Can't voice needs; expects others to guess, then angry | Learn to state needs and to listen |
| Ceres–Venus | Sensual tenderness; nurturing surroundings; very fertile, physically and artistically | Intimacy vs family; feeling unattractive; projecting a parent onto the partner. With hard Ceres to both Moon and Venus, **food complexes** (Saturn added: restriction; Jupiter added: food as love) | Balance parent/child roles with partnership between equals; therapy |
| Ceres–Mars | Energetic carer and defender; may be the single or primary parent | Autonomy thwarted by a dominating parent, leading to feeling inadequate. With Saturn or Pluto involved, harsh discipline received or given; over-caretaking | Balance will with nurturing; replace fear with confidence |
| Ceres–Jupiter | Generous nurture through teaching, religion, travel; large-scale food or service provision | Smothering, over-identifying with the parent role; can't say no; overeating | Balance personal and social nurturing (e.g., hunger work) |
| Ceres–Saturn | Stable, lasting care; traditional family values; strong support systems | Love withheld, made conditional or absent; harsh discipline; or over-responsible parents; burdened by care of children or elders | Become one's own parent; care for the inner child |
| Ceres–Uranus | Original approaches to care and family; children's individuality; rapport across cultures | Erratic nurture, "broken home"; freedom vs closeness; distrust of one's intuition | Integrate independence with care for loved ones |
| Ceres–Neptune | Selfless giving, psychic empathy, healer-helper; acting or art | Idealising loved ones, then disappointment; playing victim for care; escapism (drugs, alcohol, withdrawal) | Nourishment from spiritual unity; serve without self-sacrifice |
| Ceres–Pluto | Shares one's children and creations; guides others through life–death passages; parenthood transforms values | Crises of loss or separation; deep grief; power struggles from possessiveness | Letting go brings return; every loss is followed by renewal |

**Ceres–Pluto, special case** (G&B chunks 16, 39): this pair marks lifelong lessons in **sharing children**, including custody battles, with Ceres
transits timing them. G&B's advice is to share, like Ceres and Pluto. Never predict custody loss or abduction. Offer it as a pattern to work with.

---

## 5. Pallas Athene

**Frame (G&B chunk 71):** Pallas covers learning, creativity, the arts, politics, healing, alienation from relationships, competition, and
the fear of success. **Sign** = one of twelve styles of perception. **House** = where the creative mind works and where fear of success may block it.
**Father complexes:** Pallas is the significator of the paternal imprint (MC) for both sexes, with two poles, the *puella* and the *armoured
Amazon* (G&B chunk 67; detail in `minor-bodies.md` §5.2). **"Won the battle, lost the war":** many people, women especially, fear being punished
for winning; the opposite extreme is victory at any cost (G&B chunk 68).

### 5.1 Pallas in the signs (G&B chunks 72–76; each sign has perception, healing, art, politics and wisdom)

| Sign | Perceives by… | Healing | Art | Politics | Wisdom of… |
|---|---|---|---|---|---|
| Aries | Seeing how to get things going | Activating vital force (homeopathy, acupuncture) | The body as instrument; kinetic art | Militant fighter for beliefs | Sudden inspiration |
| Taurus | The physical senses | Nature cures, laying on of hands | Colour, form, texture, music, landscape | Land and ecology | Common sense, folk remedies |
| Gemini | Words | Affirmations, speech therapy, talk analysis | Writer, poet, storyteller | Orator, debater, political writer | Knowing; paradox |
| Cancer | Feeling one's way | Healing environments (warmth, food, safety) | Home arts, hosting | Defender of home, country, the dependent | Empathy |
| Leo | How to stamp one's vision on the world | Art, drama, play and dance therapy | Drama, performance, romance as art | Charismatic front person | The creative impulse |
| Virgo | Analysis; the essence beneath clutter | Diet, herbs, yoga, purification | Detailed craft (pottery, sewing, programming) | High standards | Discrimination |
| Libra | Reconciling opposites; spatial balance | Polarity, yin–yang, couples and conflict work | Design, graphics, fashion | Justice, mediation, diplomacy | Balance |
| Scorpio | Seeing beneath the surface | Root causes; depth psychology, regression, sexual therapy | Symbolic and tantric art | Fearless strategist; espionage | Insight |
| Sagittarius | The big picture | Mental imagery; shaman or guru | Art of universal principles or ethnic culture | Truth and ideology; adviser to rulers; crusader | Unification |
| Capricorn | Structure | Skeleton and posture (chiropractic, deep tissue, dentistry) | Architecture, drafting, sculpture; timing | Law and order; drive for authority | Order and sequence |
| Aquarius | Future possibilities | Colour, sound, crystals, vibration | The new: futurist and radical art | Revolutionary, grassroots humanitarian | The future |
| Pisces | Merging with what is perceived | Psychic or faith healing, imagery, dreams | Film, photography, ethereal music | Nonviolent resistance; enlightened warrior or martyr | Compassion |

### 5.2 Pallas in the houses (G&B chunks 76–78)

| House | Key |
|---|---|
| 1st | Identifies with intelligence, power, creativity; androgynous style; defies gender stereotypes |
| 2nd | Practical sense; creative skill in acquiring resources; manifesting by visualisation |
| 3rd | Strong intuition; creates with words; reforms education; environmental activism; thirst for knowledge |
| 4th | Psychic or empathic; wisdom from the subconscious; gift for home and holiday atmospheres |
| 5th | Original ideas. Reproductive energy diverted into creative work, or passion given up for friendship |
| 6th | Perfects systems at work; mental healing of the body; workers' rights |
| 7th | Mediator, counsellor. May feel **relationship and creativity conflict**; often happier in impersonal than intimate relationships |
| 8th | Psychic and oracular; skill with joint finances; sexual energy sublimated into creativity or transformation |
| 9th | Ideas become political, philosophical or social causes; reform through education; legal involvement |
| 10th | Destiny of professional achievement and recognition. In women, success may cost the denial of femininity unless emotions are integrated |
| 11th | New social visions; works through groups and organisations; advocate or spokesperson for change |
| 12th | Mind linked to the collective unconscious; spiritual mastery; karma around the use of the mind; using the mind in service. Don't voice G&B's "mental limitation" line as a prediction |

### 5.3 Pallas aspects to the planets (G&B chunks 78–84)

| Pair | Harmonious | Stressful | Resolution (G&B) |
|---|---|---|---|
| Pallas–Sun | Character, intelligence, courage; creates through art, politics or healing; at ease across sex roles | Fear of one's own power, so creative blocks; difficulty with father; confusion over sexual identity | Make creative aims part of the life purpose |
| Pallas–Moon | Intuitive, fertile mind; psychic; defends minorities | Mind vs feelings; achievement vs emotional needs; alienation from mother; powerlessness from lack of education | A feminine intelligence that joins head and heart |
| Pallas–Mercury | Strong creative intellect; media and word skills; mediation, negotiation | Blocks in reasoning and expression; learning or perceptual problems (never diagnose) | Align rational and creative-intuitive faculties |
| Pallas–Venus | Sexual energy channelled into art; femininity integrated with achievement; advocate for women's equality | Intimacy vs creative achievement (one sacrificed); confusion about feminine identity | Balance active creating with receptivity |
| Pallas–Mars | Strategic skill and confidence; fights for ideas and wins | Can't realise ideas; frustration compensated by militancy; too little or too much masculine expression | Align thought with will; courage used appropriately |
| Pallas–Jupiter | Exceptional, far-seeing intelligence; law, philosophy, education; fights for justice | Ambition vs ethics; inflated achievement needs from the father's expectations; conceptual blocks | Give the mind a wide social scope |
| Pallas–Saturn | Concentration; ideas made concrete; campaigns against unjust laws | Pragmatism vs artistic freedom; parental pressure, so low creative confidence | Use structure to support creativity |
| Pallas–Uranus | Original, intuitive mind in science and technology; reform; befriends all types | Erratic thinking, overloaded nerves; excessive rebellion | Channel the mind into intuition and transpersonal thought |
| Pallas–Neptune | Telepathy; healing with colour and music; film, photography, fine arts; faith | Can't tell real from unreal; delusion; open to negative influence; blind faith | A realistic perception of subtle dimensions |
| Pallas–Pluto | Ideas that transform others; regenerative healing; inventive; deep change in gender roles | Deep blocks in sexual identity and creativity; obsessive fixations | Replace negative thinking with faith and hope |

---

## 6. Vesta

**Frame (G&B chunk 96):** Vesta covers personal integration, work, devotion, commitment, sacrifice, alienation from relationships, and sexual
complexes based on denial or fear of intimacy. **Sign** = the style of focus, what has to be excluded to achieve it, and how sexual energy is
handled (expressed, sublimated or repressed). **House** = where one dedicates oneself and where limits are met. G&B on the cost of focus (chunk 94): alienation, sacrifices of family or
relationships, and in extremes the martyr who makes others guilty.

### 6.1 Vesta in the signs (G&B chunks 97–100)

| Sign | Focus and work style | Alienation risk | Sexuality key |
|---|---|---|---|
| Aries | Self-motivated; works alone on own ideas; marked personal achievement | So self-centred no one else fits | Must stay one's own person, which can prevent ongoing relationships |
| Taurus | Grounded, persistent, tangible results | Rigidity | Organic and instinctual; frustration builds physical tension |
| Gemini | Words, information, networking | Over-intellectualising | Needs mental exchange; can use words to keep distance |
| Cancer | Activated by being needed; family and dependants | Withdrawal from harshness, real or imagined | Needs to feel cherished; neediness can drain the bond |
| Leo | Needs creative free rein and pride in work | Burning others out; arrogance | Romance and admiration arouse; may sublimate all into creative work |
| Virgo | Strongest work focus; perfectionism; very productive | Workaholism, criticism | Sex as service or duty; fixation on the partner's flaws |
| Libra | Prefers working with others | Competitiveness | Needs equality and reciprocity; may give up own desires |
| Scorpio | Intense, thorough commitment; great concentration | — | Sex as a peak experience regardless of taboo, or guilt and repression |
| Sagittarius | Works for a cause or ideal | Imposing one's vision | Adventure and truth arouse; dishonesty undermines trust; sublimation into causes |
| Capricorn | Structured, ambitious, administrative | Rigid rule-keeping | Needs commitment and honour; fears intimacy that brings judgement or loss of control |
| Aquarius | Humanitarian, social, political motives; freedom | Neglect of loved ones; rebellion against authority | Aroused by the unusual; non-possessive sex with friends |
| Pisces | Serving others | Trouble keeping a focus or a commitment; martyrdom | Healing through sex, or sublimation into spirituality |

### 6.2 Vesta in the houses (G&B chunks 100–102)

| House | Key |
|---|---|
| 1st | Primary relationship with oneself; own goals may exclude long-term partnership; great perseverance |
| 2nd | Dedicated to earning and supporting self and others; limits in money or comfort teach how to manifest |
| 3rd | Dedicated to learning and sharing ideas; limits in communication; possible intellectual inferiority feelings |
| 4th | Dedicated to family; early household duties continue as obligations; freedom curtailed by family |
| 5th | Dedicated to children or art. Risk of alienation from romance and pleasure, or creative block; a limelight career |
| 6th | Work and efficiency; health limits lead to self-healing through diet and exercise; perfectionism. Vesta is strongly marked here |
| 7th | Works on relationships but wants self-sufficiency, so compromise is hard; may become obsessed with the primary relationship |
| 8th | Psychic or occult, or depth with others; hard to find a matching sexual intensity; lessons in shared money and letting go |
| 9th | Seeking and teaching truth; risk of fanaticism; gives ideals material form |
| 10th | Dedicated to career; near the MC a spiritual destiny; great discipline. Over-critical self-judgement blocks the vocation |
| 11th | Dedicated to groups and collectives; limits in friendship teach the value of others; needs a defined ideal |
| 12th | Selfless service and spiritual pursuit; need for retreat; fear of exposure or mistakes; unconscious sexual fears, balanced by faith and realism |

### 6.3 Vesta aspects to the planets (G&B chunks 102–108)

| Pair | Harmonious | Stressful | Resolution (G&B) |
|---|---|---|---|
| Vesta–Sun | Self-identified and integrated; serious commitment; own sexual values; avoids possessive ties | Work vs life purpose, so no fulfilling career; fear of intimacy and commitment; aimlessness, self-absorption | Find a purpose and align energies to it |
| Vesta–Moon | Fertile mind and body; devoted to family; open, sympathetic attitude to sex | Alienated from own feelings; fear of intimacy and family ties; possible performance or fertility worries (never predict); over-introspection | Shed imposed sexual morality; release judgement; therapy |
| Vesta–Mercury | Focused, powerful mind; drive to teach or transmit; research, media | Over-precise or vague speech; poor concentration; sexual problems from poor communication | Clarify aims; drop mental baggage |
| Vesta–Venus | Femininity integrated with selfhood; devotion to sexuality; or sublimation into art or a spiritual path | Independence and work vs relationship, leading to withdrawal or puritanism, or the opposite: promiscuity | Bring independence into intimacy; a self-chosen sexual code |
| Vesta–Mars | Autonomy kept within intimacy; sexual skill; energy sublimated into a cause (spiritual warrior) | Restricted masculine expression, from impotence fears to alienation; poor follow-through; overcompensating aggression | Align drive with a clear purpose |
| Vesta–Jupiter | Dedicated to truth and knowledge; synthesis of big issues; sublimation into politics, teaching, ministry | "Only my philosophy is true" (fundamentalism); over-promising; exaggerated sexual fears or emphasis on sexual power | Widen the focus; faith and optimism |
| Vesta–Saturn | Discipline, hard work, goals actualised; devotion to duty | Avoids commitment, or crushed by responsibility; harsh perfectionism; workaholism; sexual fears | Balance duty with enjoyment |
| Vesta–Uranus | Focus on innovative, scientific or occult ideas; dedication to new visions; non-possessive relating | Focus vs change; rebellion against obligation; erratic commitments | Commit to constructive reform |
| Vesta–Neptune | Universal compassion; long spiritual or artistic commitment; mystical union through sex | Diffuse focus; misplaced self-sacrifice; disillusion with sex or spirit; escape from work | Use focus to deal with physical reality |
| Vesta–Pluto | Sense of destiny; penetrates hidden realms; transmutes sexuality for healing; power in service of ideals | Personal vs transpersonal power; blocked or destructive power; compulsions, fear of death, paranoia; isolation | Turn power into constructive social change |

**Vesta and timing (G&B chunks 92–93):** transits to and from Vesta mark times to **withdraw, purify and regenerate**, often after over-involvement
with people. Many Vesta transits coincide with **relationship separations**, as the self is rebuilt before the next cycle of relating.

---

## 7. Juno

**Frame (G&B chunk 121):** Juno covers compatibility, receptivity, mutual sharing, trust, jealousy, possessiveness and power struggles. **Sign** = the
style of relating and intimacy needs, plus the "neurotic" pattern when they are denied. **House** = where relationship lessons arrive. **Juno's sign
and house also describe the qualities sought in an ideal mate.** Juno is not only marriage: it includes business, friendship and any one-to-one
bond (chunk 121).

### 7.1 Juno in the signs (G&B chunks 122–124)

| Sign | Needs in partnership | When denied (in oneself, or attracted in a partner) |
|---|---|---|
| Aries | Independence, freedom | Temper outbursts; suppressed identity; projecting power onto a domineering partner |
| Taurus | Stability, reliability, sensual presence | Nagging, money complaints, possessiveness from fear of abandonment or poverty |
| Gemini | Talk, shared plans, variety | Nervous tension, imagined dialogues; may want more than one mate |
| Cancer | Emotional closeness, shared food, home life | Moodiness, withdrawal, clinging |
| Leo | Admiration, ongoing romance, pride in the partner | Selfishness, attention-seeking when ignored |
| Virgo | Perfecting the relationship; adjusting daily habits together | Critical, fault-finding, compulsive |
| Libra | Equality, consultation, fair give-and-take | Uncooperative, competitive, open combat |
| Scorpio | Emotional and sexual intensity; deep bonding | Control, demands for exclusivity, jealousy, manipulation, sexual withdrawal |
| Sagittarius | Shared beliefs and vision of the future | Dogmatism, fanaticism, inflated expectations |
| Capricorn | Long-term, preferably legal commitment; respect | Controlling, demanding obedience, emotional withdrawal |
| Aquarius | A life apart; experimental forms (open marriage, role reversal) | Non-committal, unreliable when freedom is denied |
| Pisces | Ideal, reverent, spiritual union | Disillusion, escapism, martyrdom, victimhood |

### 7.2 Juno in the houses (G&B chunks 124–126): where the key relationship interactions happen

| House | Key |
|---|---|
| 1st | Identity bound up with being a partner; more oneself with a partner's support; must learn to approach and initiate |
| 2nd | Values the material security the bond brings; mutual provision is part of compatibility; lessons around possessions |
| 3rd | Needs verbal and mental exchange; the partner mirrors one's self-understanding; lessons in daily communication and networks |
| 4th | A secure bond as the base of life; "mate as nurturer"; lessons with family and at home |
| 5th | The bond inspires creativity; partnership may centre on parenting; lessons with children, lovers, creative projects |
| 6th | Working well together; running daily life; lessons with employers, co-workers, health or service |
| 7th | Primary emphasis on marriage and partnerships; lifelong one-to-one bonds |
| 8th | Intense peak experiences; partners transform each other; lessons around joint money, trust, power, sex |
| 9th | Meaning through relationship; may "marry" a teacher or a quest; lessons through ideas or foreign contacts |
| 10th | "Marries" the career; a public-model relationship (political spouse); partnership as a route to status |
| 11th | Needs friendship within the bond and a shared social circle; reforms old relationship forms |
| 12th | Destined or karmic-feeling bonds; may serve an ill or disabled partner, or need to release a "victim" partner; possible loss of a partner (never predict); ecstatic union when ideals are shared |

### 7.3 Juno aspects to the planets (G&B chunks 126–132)
Juno is the one goddess for which G&B add a **partner-image** column: the type one is drawn to, and what that type becomes "if the projection is overdone".
Use it in partner-description questions alongside `partner-description.md`.

| Pair | Harmonious | Stressful | Drawn to → if overdone |
|---|---|---|---|
| Juno–Sun | Gift for harmony and intimacy; supports partner's individuality | Individuality vs relatedness; stifled self or blocked partnering; jealousy, mistrust, power struggles | Solar, magnetic types → egocentric, grandiose, childish |
| Juno–Moon | Empathy; nurturing, understanding partner; counsellors, performers | Own vs partner's emotional needs; projection; possessiveness, jealousy, dependency; tears or tantrums used to control | Sympathetic, feeling types → moody, dependent, smothering |
| Juno–Mercury | Clear, intimate communication; teachers, counsellors, sales | Arguments, mind games; words used to manipulate | Mental types → rationalising, detached, cold |
| Juno–Venus | Love and beauty in the bond; artistic partnerships | Love vs living together; frustrated romance; jealousy, fear of betrayal, rivalry | Artistic, sensual types → over-accommodating, self-indulgent, superficial |
| Juno–Mars | Passion, protectiveness, a productive couple | Domination vs subjugation; anger, insensitivity; proving masculinity | Assertive, energetic types → violent, self-centred, abusive (safety, not prediction) |
| Juno–Jupiter | Meeting of minds on every level; partnership in a shared philosophy, education or faith | Ideal vs reality of the bond; resentment, despair; over-emphasis on relationship | Philosophical, adventurous types → arrogant, self-righteous, extravagant |
| Juno–Saturn | Loyalty, longevity; lasting structures; business partnership | Fear of commitment; staying out of duty or for security, then feeling oppressed | Older, responsible, parental types (or cast in that role) → authoritarian, cold, purely parent or child |
| Juno–Uranus | New relationship forms; freedom and excitement | Freedom vs bond; erratic commitment, repeated separations; discomfort with traditional roles | Unconventional types → erratic, irresponsible |
| Juno–Neptune | Telepathic rapport; spiritual or mystical union; shared art or cause | Ideal vs real, then disillusion; deception, self-sacrifice, victimisation | Mystical, poetic types → deluded, chronically ill, deceitful |
| Juno–Pluto | Transformation through partnership; regeneration; powerful joint work | Compulsive power struggles; lingering resentment; intense jealousy, prolonged attachment | Intense, secretive, powerful types → dictatorial, destructive |

G&B's resolutions run along one line: equality, honesty and mutual support; inner security alongside the bond; listening without judgement;
self-worth not dependent on others; cooperation over competition; an agreed moral code; realistic steps; freedom within commitment; seeking the
infinite in spirit, not in a person; turning power into trust and forgiveness (chunks 127–132).

---

## 8. Asteroid-to-asteroid aspects

G&B treat each pair once, under the first asteroid's chapter.

| Pair (G&B chunk) | Harmonious | Stressful |
|---|---|---|
| Ceres–Juno (53) | Nurturing, egalitarian partnership that accepts the union's "children" (physical or creative); partner as main recipient of care, or parenting as the bond's focus | Disputes over child-rearing, worse with stepchildren; partner role vs parent role; dissatisfaction with one's marital role. Resolve with new role models |
| Ceres–Vesta (53–54) | Devotion to family; nurture through work or spiritual practice; life dedicated to serving | Alienation from parenting; family demands vs solitude or work absorption. Resolve by balancing self and obligations |
| Ceres–Pallas (54) | Procreative energy turned into mind, art, politics; positive tie to the nurturer; education valued | Mother rejected, father over-identified; cut off from feminine roots; mind sacrificed to family expectations |
| Pallas–Vesta (81) | Inspired by an idea or cause; sublimation into art, politics, spirit; healing talent | Blocked intellect; creative absorption leads to social and sexual isolation; political fanaticism |
| Pallas–Juno (81) | Creative work with partners; supports the partner's creativity; inner male–female balance | Creativity vs relationship; a partner who limits one's mind; father complexes carried into adult bonds |
| Vesta–Juno (105) | Serious commitment; purifying the partnership; sexually fulfilled, spiritual bond | Self vs relationship; isolation within the bond, self-sacrifice or obsession; sexual control |

Asteroid aspects to **Chiron, the Nodes or the angles** are not delineated in G&B (only examples, e.g. Ceres on the MC). Use §2.2 for weight
and blend the meanings.

---

## 9. Synastry

### 9.1 What the sources say
- **Juno is the asteroid for synastry.** G&B call Juno a primary indicator of compatibility and karmic connection in synastry. They say using
  it simplifies chart comparison beyond the classic Venus, Mars, Sun, Moon and 5th/7th/8th-cusp rulers (G&B chunk 114).
  Juno's sign and house describe the partner one seeks (chunk 121). Juno's aspects describe the type one attracts (§7.3).
- **Venus vs Juno (ASelf p.196):** Venus = attraction, Juno = what sustains commitment. If they are in incompatible signs, what attracts may not
  be livable every day (George's example: Venus in Sagittarius drawn to the free-spirited traveller, Juno in Cancer wanting the partner home
  for dinner). A prominent Juno makes relationship a central life theme (p.197). Also in `synastry.md` §2.1.
- **G&B give no Ceres, Pallas or Vesta synastry rules.** For those, use the natal meanings applied across charts (below) and label it as an
  extrapolation.
- **ASTEROIDS doc** gives no synastry method. It notes, for example, that tight natal Juno aspects tie into the family's previous generation (chunk 3).
- **Adams (pp.6, 24–25):** cross-chart **same-degree** links (0° orb, any sign) between people and events, e.g. Wilde's Cupid and Venus on the
  degrees of his lover's Minerva, Sun and Cupid. This is her "sacred geometry". It ignores sign and aspect, so **do not report it as an aspect**.

### 9.2 Procedure (agent default built from the above)
1. Do the planetary synastry first (`synastry.md`). Asteroids refine it.
2. Compute both charts with `chart --asteroids`, or the biwheel (§1). Keep cross-contacts within ≤2–3°, conjunction and opposition first
   (`minor-bodies.md` §1 default). Wider orbs belong to natal George tiers, not synastry.
3. Weigh most heavily: **one person's Juno on the other's Sun, Moon, Venus, ASC or DSC**; the two Junos in contact; and Venus–Juno across charts. These follow from G&B and ASelf's Juno logic.
4. Read cross-contacts in **natal terms**. A's asteroid principle is activated by B's planet, and the partner tends to carry or trigger that
   function. Ceres = care, food, parenting, grief. Pallas = mind, strategy, mentoring, the father image. Vesta = focus, work, retreat, sexual reserve.
   Juno = commitment, equality, jealousy. Use §4–§7 harmonious and stressful wording as a guide, and label it as an extrapolation from natal delineations.
5. Use Hayden (§9.3) only as a labelled counterpoint.

### 9.3 Hayden's statistical system (Hayden pp.98–99, 164–166, 184–186) [idiosyncratic; label it]
Hayden builds meanings from 430 mostly personally known charts in his own 36-harmonic system (see `synastry.md` §15). His keywords
(Table 16-3) are: **Ceres** = where you take care of others. **Vesta** = your focus backed by action. **Pallas** = your intellectual contribution
to the greater good. **Juno** = formally committed relationships *in the eyes of the world*, as opposed to **Hera (103)** = who you actually
bond with. Overlays:

| Overlay | "Your X in their house" (how you see them) | "Their X in your house" (how you see them) |
|---|---|---|
| Ceres | They are (endearingly) pushy about that house and resist any attempt to dominate them there | Strong joint creative potential in that house. This was his **best-performing blind sample**; the house names the role they fill (e.g. 2nd = great company, 4th = "almost-family", 6th = daily-life partner, 10th = co-authority, 12th = co-creators who draw audiences) |
| Vesta | They use that house on you but are closed to your influence there ("read-only") | They tend to fumble or feel nervous showing that side to you |
| Pallas | They turn that house into social impact, one person at a time | Their work in that area seems compellingly skilled to you, almost their "social duty" |
| Juno | You bring out their fighting spirit there | They reveal their deepest side through that house. Its counterpart is combative because the Juno person demands equal disclosure |

Hayden's pair entries (Sun–Ceres … Juno–Juno, pp.243–566) are read through his **angle families**, not the standard aspects. Do not mix them
into a standard grid (`synastry.md` §14.10).

### 9.4 Other asteroids in synastry (G&B ch.12, chunks 134–142)

| Contact | Meaning |
|---|---|
| Psyche | Intuitive knowing between two people, or its total absence. **Psyche–Eros** = potential soul-mate union |
| Eros | Sexual compatibility and passion returned |
| Lilith (1181) | Must learn negotiation; possible sexual fear, rejection, anger, suspicion |
| Toro | Where power struggles and confrontations arise |
| Sappho | Sensual attraction or repulsion |
| Amor | A caring bond, deep affection. **Eros–Amor** = desire turned into platonic love or friendship |
| Pandora | Where one stirs the other up and puts them through changes |
| Icarus | Supports or represses the other's individuality |
| Diana | Sister-sister or brother-sister camaraderie |
| Hidalgo | Protection or domination |
| Urania | A shared source of inspiration (music, astrology, symbol systems) |

---

## 10. Composite and Davison

**No library source delineates asteroids in a composite or Davison chart.** G&B, ASTEROIDS and Adams don't cover it. Hayden mentions composite asteroids only
in passing, inside his own harmonic system (e.g. a natal planet "with an out" on the composite Pallas, p.866). The engine's `composite`
omits asteroids, and `davison --asteroids` includes them. If a user insists, say there is no source, give the natal principle as a theme only,
and route the reading through `composite.md`.

---

## 11. Transits, progressions, returns

### 11.1 What the sources cover

| Body | Timing claims | Source |
|---|---|---|
| Ceres | Transits and progressions time pregnancy, childbirth, nursing, and difficulties in conception or birth (chunk 33). Transits mark **grief** over losing anyone or anything bonded to, from a person or job to a habit (chunk 38), and confronting fear of loss (chunk 39). Ceres–Pluto activated by transit or progression = losing or sharing children; custody timing (chunks 16, 39) | G&B |
| Pallas | "Aspects to Pallas" by transit = encouragement to express talent, especially creative or academic; a verbal or written phase more than a physical one | ASTEROIDS chunk 2 |
| Vesta | Transits to and from Vesta = withdraw, purify, renew; often **relationship separations** (G&B chunks 92–93). Focus on home and family, sacrificial or protective; tension in close ties (ASTEROIDS chunk 3) | G&B; ASTEROIDS |
| Juno | Juno transits time the **start of relationships** and periods of **crisis and separation**, plus courtship, engagement, marriage, anniversaries, divorce (G&B chunk 114). ASTEROIDS chunks 3–4: Juno matters *more* in transit than natally. Venus, Mars or Jupiter contacts = good periods for relationships or childbirth (also career and money). Moon, Mars or Saturn = harder work or loss. Neptune = confusing but intuitive | G&B; ASTEROIDS |
| Hygeia | Transits from or to Hygeia put health in focus; good for starting diet, exercise and work regimes; watch over-extension | ASTEROIDS chunk 4 |
| Eros | Eros by transit times sexual activity | G&B chunk 134 |
| Cupid 763, Minerva 93, Bacchus 2063 | By transit: where passions suddenly begin / where solutions come / where pleasure visits | Adams pp.6, 12, 18 |
| Psyche | Transits can turn obsessive or one-sided; affairs; open to love; Node contacts feel "fated" | ASTEROIDS chunk 63 |

### 11.2 How to weigh asteroid timing (George ASelf pp.111–112, 175)
- Transits **by** an asteroid are short: about 4 months per sign. Like Mercury, Venus and Mars, they rank **low** in a year-ahead reading. They
  are worth mentioning only when the asteroid **stations** on a natal planet or angle, when the user asks about a specific month, or when a
  time-lord rule makes the body relevant.
- Transits **to** a natal asteroid by outer planets are more personal and intense. They activate the asteroid for the transit's duration
  (§2.2, Nil tier exception). Use George's 5° "wake-up" orb for outer-planet transits (ASelf p.112; `transits.md`).
- Hard aspects (conjunction, square, opposition) act more externally than soft ones (ASelf p.112).
- Present all of these as themes or windows. **Never time a pregnancy, birth, divorce or death from an asteroid transit.** G&B's pregnancy
  timing is lore, not advice (`minor-bodies.md` §8). For fertility and children questions route through `children-timing.md`. For
  relationship timing, Juno is a supporting witness to the methods in `relationship-timing.md`, never the lead.

### 11.3 Not covered by the books
- **Progressed asteroids:** only G&B's one line on Ceres (chunk 33). No orbs or rules for the others.
- **Asteroid returns** (`return --type juno …`): no source. Don't interpret them.
- **Solar-arc or directed asteroids:** no source.

---

## 12. Other asteroids

Use these only when the user supplies positions (§1) or asks. **Never infer sexual orientation** from Eros, Sappho or Psyche (G&B themselves
call Eros and Sappho possible "indicators of sexual preference"; ASTEROIDS found no Sappho pattern in gay celebrities' charts, chunk 14). For the short glossary of the remaining Roman-named asteroids (Adams)
and dark-goddess asteroids (George LN), see `minor-bodies.md` §5.4. It is not repeated here.

### 12.1 G&B's "octave transformers" (ch.12, chunks 133–142)
G&B present these asteroids as bridges from a personal planet to its higher octave (Mercury→Uranus, Venus→Neptune, Mars→Pluto, and Mars→Jupiter for the protector pair).
Aspects **tie the asteroid's principle to the contacted planet**, e.g. Psyche–Uranus = precognition, Eros–Ceres = a passion for food,
Hidalgo–Ceres = defending abused children.

| Asteroid | Principle | Prominent | Stressful placement | By element / example aspects |
|---|---|---|---|---|
| **Psyche (16)** (higher Venus) | Psychic attunement and soul-bond with another | Sensitive to others' minds and feelings; may decline shallow ties, so many admirers but alone | Insensitivity; blocked psychic sense; can't enter relationships | Air = telepathy; water = empathy; fire = directing energy fields; earth = manifestation. Psyche–Chiron = psychic healing; Psyche–Ceres = rapport with children or plants |
| **Eros (433)** (higher Mars) | Passionate desire; "whatever turns you on"; vital force | Needs to keep re-creating the feeling of falling in love | Potency problems, frustrated passion, depleted vitality, obsessive love | Turned on by the contacted planet (Eros–Saturn = excited by work) |
| **Lilith (1181)** (Mars→Pluto) | Repressed anger; conflict resolution | Independence; refusal to submit; the capacity to resolve | Feminine cast as evil; power issues block agreement. G&B mention abuse themes with Toro or Saturn: **never predict** | Lilith–Ceres = family conflicts; –Jupiter = religious; –Venus = love and sex |
| **Toro (1685)** (Mars→Pluto) | Raw strength; meeting violence from without or within | Channelling inner power is a lifelong theme; vitality | Destructive outbursts, or when projected, fear and victimisation | Intensifies the contacted planet (Mercury = forceful speech, Moon = emotional power) |
| **Sappho (80)** (Venus→Neptune) | Romantic and artistic sensitivity | Aesthetic refinement; poetry; strong same-sex bonds that may or may not be sexual | Difficulty understanding or expressing love and sexuality | — |
| **Amor (1221)** (Venus→Neptune) | Unconditional loving kindness (exalted in Pisces, esoterically) | Kindness, goodwill, selfless service | Hard to express compassion | Amor–Jupiter = love of learning; Amor–Venus = love of beauty |
| **Pandora (55)** (Mercury→Uranus) | Curiosity that starts change | Innovation, discovery, controversy; restless and rebellious | Meddler, or resists all change ("don't rock the boat") | — |
| **Icarus (1566)** (Mercury→Uranus) | Liberation and risk-taking | Freedom, speed sports, meditation; tests limits | Recklessness, overreach, or fear of flying into the unknown | Icarus–Mercury = free speech; –Jupiter = religious freedom |
| **Diana (78)** (Mars→Jupiter) | Survival and self-protection; wild nature | Private, independent, protective of the vulnerable | Wish to stay forever young; fear of intimacy | Diana–Ceres protects children; –Neptune protects faith |
| **Hidalgo (944)** (Mars→Jupiter) | Fighting for beliefs; defending the oppressed | Political causes; affinity with Latin America | Conflict with authority, fanaticism, defiance | Hidalgo–Venus protects loved ones |
| **Urania (30)** | Inspired knowledge | Astrology, astronomy, music theory, mathematics | Learning blocks; intuition shut off | Urania–Neptune = inspired music or devotion |

Asteroid numbers are from standard catalogues. G&B give names only; ASTEROIDS gives numbers for Psyche 16 and Sappho 80. Always state the number,
because 1181 Lilith is not Black Moon Lilith (`minor-bodies.md` §4.1).

### 12.2 Hygeia (10), Nemesis (128), Hera (103): popular sources
| Asteroid | ASTEROIDS doc (chunks 4–6, 52–53) | Other sources |
|---|---|---|
| **Hygeia** | Approach to health, cleanliness and hygiene; **perfection-seeking**. The compiler found it angular in 11 of 16 celebrity charts. Also a point of ambitious focus. Health-practice tips exist: see `medical.md`, not listed here | Adams p.17: **protection and prevention** of any kind, "your insurance policy", where you anticipate risks. G&B chunk 72 and ASelf p.170: Hygeia is an epithet of **Pallas** as healer |
| **Nemesis** | The shadow: patterns that tear one down; blame placed on others or absorbed wholly (martyr); credit and praise given or withheld; envy. Natal call to own one's flaws. Transits bring "nemesis"-type people or patterns | — |
| **Hera** | Dissatisfying union one won't leave; deep jealousy and revenge; unwanted responsibility. The doc is very negative: soften it | Hayden p.99: **who you actually bond with** (vs Juno = the formal commitment) |

### 12.3 Adams's school (*Asteroid Astrology*)
Pop/modern, synchronicity-based, built on a **Roman "family tree"** of 34 chart factors with equal male and female bodies (Adams p.2). She uses
**Minerva (93) in place of Pallas** (p.2, 12), **≤1° orbs** (p.24), and reads asteroid signs as **life areas** (p.5): Aries = image and reputation;
Taurus = money, property; Gemini = media and communication; Cancer = home, family, roots; Leo = heirs, sex life; Virgo = work and health;
Libra = partners and open enemies; Scorpio = joint finances; Sagittarius = travel, publishing, education, beliefs; Capricorn = status and career;
Aquarius = groups and networks; Pisces = mysteries, ESP, "boundary-free living". It covers about 19 Roman-named asteroids, each with myth, one-line meaning,
discovery-year "synchronicity" and a celebrity chart. The glossary is in `minor-bodies.md` §5.4. Her big-four keys are in §13.

---

## 13. Source disagreements

| Topic | Position A | Position B | Position C | Use |
|---|---|---|---|---|
| **Juno** | G&B: relatedness, equality, power balance in any one-to-one bond (chunk 121) | Adams p.9: comfort, security and prestige at the cost of freedom; where you commit for security | ASTEROIDS chunk 3: feminine roles (bride, wife, mother); your financial role in the couple; more important by transit | G&B default; Adams as a "what you trade for security" nuance |
| **Vesta** | G&B: focus, devotion, sexual integrity (chunk 96) | Adams p.19: gender politics, women competing around one male authority, love triangles | ASTEROIDS chunk 2: sacrifice, protectiveness, privacy | G&B default. Flag Adams as idiosyncratic |
| **Ceres** | G&B: unconditional love and nurture; loss and return | Adams p.22: control and power that must be shared regularly; "passion and fair entitlement" | ASTEROIDS chunk 1: practical provision; career, management, staying power. Hayden: where you take care of others | Blend: G&B core, the others as facets |
| **Pallas** | G&B: creative intelligence, father complexes | Adams: replaces Pallas with Minerva 93 | — | State which body is meant |
| **Rulerships** | G&B: Ceres Cancer/Taurus–Scorpio/Virgo; Pallas Libra/Leo/Aquarius; Vesta Virgo/Scorpio; Juno Libra/Scorpio | CompCh blog chunk 26: elements: Ceres earth, Vesta fire, Pallas air, Juno water | — | G&B default; elements as a labelled variant (`minor-bodies.md` §5.2) |
| **Orbs** | George ASelf: up to 10° for big-four conjunctions with luminaries or angles | ASTEROIDS: 1–2° (Ceres normal) | Adams: ≤1° | Tiered (§2.1) |
| **Hygeia** | ASTEROIDS: health, hygiene, perfectionism | Adams: prevention and protection in any field | G&B and ASelf: an epithet of Pallas the healer | Give the narrower meaning that fits the question |
| **Asteroid Lilith 1181** | G&B: repressed anger, negotiation, conflict resolution | ASTEROIDS chunks 20–21: merges it with Black Moon Lilith | — | Keep them separate (`minor-bodies.md` §4.1) |
| **Psyche** | G&B: psychic attunement, soul-mate | Adams p.7: the soul; what is easy to love; psychics | ASTEROIDS chunk 62: love at first sight, devotion, resistance from family; transits obsessive | G&B default |
| **Juno overlay** | Mainstream (G&B, ASelf): Juno contacts support commitment | Hayden p.165: your Juno in their house brings out *their* fighting spirit | — | Hayden only as a labelled counterpoint |

---

## 14. Pitfalls

1. **Asteroid clutter.** Four asteroids is the default. Add others only on request or when they are tight to a luminary, angle or ASC ruler
   (`minor-bodies.md` §8). Without a ranking (§2.2), everything looks significant.
2. **Engine orbs.** `chart --asteroids` reports asteroid aspects at planetary orbs. Re-filter them with §2.1 before quoting anything.
3. **Silent omissions.** `synastry`, `composite`, `progress` and natal-target `transits` do not include asteroids. Say so instead of implying
   there are no contacts (§1).
4. **Diagnosis by asteroid.** G&B's rulership lists include eating disorders, sterility, impotence, learning disability and abuse. These are
   **themes for reflection**, never diagnoses or predictions. Add the standard reference-only and see-a-doctor reminder for any health,
   fertility or death-adjacent topic (reading policy), and route to `medical.md`, `children-timing.md` or `longevity.md`.
5. **Gendered framing.** G&B (1986) and ASelf write "the feminine" and assume heterosexual marriage in places. Apply each asteroid's function
   to anyone, and **never infer orientation**.
6. **Trauma keys from pop sources.** Don't relay ASTEROIDS-doc keywords such as "infertile", "maternal loss", "abuse" or "stalker types" as forecasts
   (`minor-bodies.md` §5.4 exclusions).
7. **Name and number clashes.** Pallas 2 vs Minerva 93; Juno 3 vs Hera 103; Ceres 1 vs Demeter 1108; Lilith 1181 vs Black Moon Lilith;
   Cupido 763 vs the Uranian Cupido. Always give the number.
8. **Same-degree "sacred geometry"** (Adams) is not an aspect. Don't report a same-degree link in different signs as a contact.
9. **Inventing coverage.** There are no book rules for composite asteroids, asteroid returns or progressed Pallas, Juno or Vesta (§10, §11.3).
   Say so.

---

## Sources

| Shorthand | Work | Local file (`.cache/text/`) |
|---|---|---|
| G&B | Demetra George with Douglas Bloch, *Asteroid Goddesses: The Mythology, Psychology and Astrology of the Re-emerging Feminine* (ACS 1986; Ibis 2nd ed. 2003). Cited by 3000-char chunk: ch.3 mandala 17–27; ch.4–5 Ceres 28–57; ch.6–7 Pallas 57–84; ch.8–9 Vesta 84–108; ch.10–11 Juno 108–132; ch.12 minor asteroids 133–142 | `asteroid-goddesses-the-mythology-psychology-and-astrology-of-the-re-emerging-feminine-70.txt` |
| ASelf | Demetra George, *Astrology and the Authentic Self* (Ibis 2008): ch.6 timing pp.111–112; ch.9 mythic asteroids pp.165–180 (significance ranking pp.174–175); ch.11 Venus vs Juno pp.196–197; vocation p.204 | `AR___OceanofPDF.com_Astrology_and_the_Authentic_Self_-_Demetra_George.txt` |
| Adams | Jessica Adams, *Asteroid Astrology* (illustrated booklet; PDF pages) | `227267658-Asteroid-Astrology-by-Jessica-Adam.txt` |
| ASTEROIDS | *ASTEROIDS* (anonymous web compilation, docx; chunks): big four + Hygeia 1–4, Nemesis 5–6, Sappho 14, Lilith 20–21, Proserpina and Hera 51–53, Psyche 62–63 | `543907175-ASTEROIDS.txt` |
| Hayden | Ajani Abdul-Khaliq, *Hayden's Book of Synastry* (2017): Table 16-3 pp.98–99; overlays pp.164–166, 184–186; pairs pp.243–566; composites ch.21 | `406773757-Hayden-s-Book-of-Synastry-…-pdf.txt` |
| CompCh | "Composite Charts" blog compilation (asteroid element scheme, chunk 26) | `381207139-Composite-Charts.txt` |
| George LN | Demetra George, *Las Lunas Negras* (orbs for dark-goddess asteroids; via `minor-bodies.md` §1) | `462514932-Demetra-George-Las-lunas-negras-pdf.txt` |

**Checked, not used:** Trivelas, *The Astrology Guide* pp.332–337 (short glosses that follow G&B). The Composite-Charts blog beyond its element
scheme (course advertisement).
