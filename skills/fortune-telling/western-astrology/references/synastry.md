# Synastry — Comparing Two Birth Charts

> **Use this file when** someone asks how two people relate: romance, marriage, friendship, business, or family.
> It covers each person's natal relationship signatures, how to compute and rank the contacts between two charts (inter-aspects, house overlays, element balance, Lots), how to weigh them, how to time a relationship crisis, and a cookbook of meanings.
> For the single "relationship chart" built from both people (midpoint composite or Davison), see `composite.md`. Vedic compatibility systems (Kuta/Guna matching etc.) are **out of scope**.
> Zodiac: **tropical**. Every claim is tagged with its source; see `## Sources` at the end.

## Contents
1. Ground rules and ethics
2. Workflow: the order of a synastry reading
   - 2.1 Step 1 in detail: natal relationship signatures (Venus, 7th ruler, Descendant and Vertex by sign, missing elements, unaspected planets, "subject alone")
   - 2.2 Step 9 in detail: timing (progressed-to-progressed chart, crisis checklist)
3. Computation: inter-aspects, orbs, direction, applying/separating
4. Which contacts matter most (the weighting hierarchy, incl. sect)
5. Element, modality and polarity comparison
6. Needs-matching: Moon (safety), Venus (validation), Mercury (communication)
7. House overlays (condensed keys)
8. Key contact families (Sun–Moon, Venus–Mars, Saturn by planet, Uranus, Neptune, Pluto, Nodes, Vertex, Chiron by planet, Lilith, angles, 7th-ruler links, Lots)
9. Traditional (Hellenistic/Medieval/Renaissance) indicators
10. Relationship type: friends, lovers, spouses, colleagues
11. Red flags and bonding glue
12. Scoring heuristic (explicitly heuristic)
13. Cookbook of inter-aspect meanings
14. Common pitfalls
15. Source quality notes (including `synastry_database.json`)
16. Sources

---

## 1. Ground rules and ethics

- **Astrology cannot decide whether a couple is "compatible" or how long they will last.** Burk calls the idea of judging compatibility from a chart a myth. He says no chart shows how long a relationship will last, and that couples last as long as they are learning from each other at the same pace (Burk ARH ch.11). Hayden (HBS ch.16–17) says the same: every angle has an "up", "middle" and "down" form, so success or failure cannot be read from it. Campion (PA ch.14) adds that synastry can show how strong and what kind of attraction there is, but not whether the two people will *like* each other.
- **What synastry *can* do:** show where the attraction comes from, the main themes and friction points, which needs are met easily and which take work, and which partner tends to activate which issue in the other (Burk ARH; Arroyo AKT).
- **Read each natal chart first.** Someone who has not resolved their own relationship issues brings them into every pairing, however good the synastry (SYNASTRY.docx; Hand PiC step 1; Burk ARH).
- **Hard aspects are not verdicts.** Long-lasting marriages almost always contain at least one hard contact from one partner's Saturn to the other's personal planets (Burk ARH ch.11; Arroyo AKT). A chart with only trines can bore people who are used to tension (Burk).
- **Abuse and trauma.** Pluto, Saturn or Lilith contacts never show that abuse happened or will happen. Burk calls it unethical to raise abuse with a client: the client opens that subject and sets its limits, and you refer them to a licensed therapist (Burk ARH "Pluto and Abuse"). If a client describes danger, put their safety and professional help ahead of any astrological reading.
- **No fatalism.** Do not predict divorce, infidelity, or "the one" on your own authority. Traditional texts do make such claims (e.g. Lilly's horary rules for which spouse dies first, `longevity.md` §8.3); when asked, report them attributed and at the author's confidence, with the partner's consent for health or death questions.
- **Consent.** Comparing a chart with someone who is not present (an ex, a crush) is common. Keep the reading about the client's own patterns, and avoid confident statements about what the other person feels or intends (Campion PA; Burk ARH).

---

## 2. Workflow (recommended order)

Synthesized from Burk ARH ch.11 (Parts 1–6), Hand PiC ch.2 step 1, Arroyo AKT, SYNASTRY.docx and Campion PA ch.14.

| Step | Do | Why |
|---|---|---|
| 0 | **Check data quality.** Is each birth time known? If not, drop houses, angles, the Vertex and the Part of Fortune for that person, and treat the Moon's position as uncertain by about ±7° (half its daily motion). | Overlays and angle contacts are worthless without reliable times. |
| 1 | **Read each natal chart for relationships:** Moon (needs), Venus (what is valued), Mars (desire), the 5th/7th/11th houses and their rulers, the Descendant and Vertex, natal aspects to Moon and Venus, and the parent images (Sun and Moon). Details: §2.1. | Partners bring their own patterns into the relationship (Burk; SYNASTRY.docx; Hand). |
| 2 | **Element comparison** of Sun, Moon and Ascendant (plus Venus and Vertex). | Shows the overall energetic fit (Arroyo via Burk). |
| 3 | **Needs-matching:** Moon to Moon, Venus to Venus, and cross Moon↔Venus by element; Mercury to Mercury. | Shows whether safety and validation needs are met easily (Burk). |
| 4 | **Inter-aspect grid.** List every contact within orb and sort it into a tier (§4). | Core of synastry. |
| 5 | **Flag the "multipliers":** double aspects (the same pair contacted both ways), reinforced natal aspects, and contacts to a natal T-square or other major configuration. | These become the dominant themes (Burk; Arroyo; Campion). |
| 6 | **Outer-to-personal ("karmic") contacts,** especially to Moon, Venus and the Ascendant. | Shows where the deep lessons and difficulties lie (Arroyo AKT; Burk). |
| 7 | **House overlays,** read both ways. | Shows where in life each person feels the contacts (Campion; Hayden). Burk reads these last and rates them low. |
| 8 | **Sensitive points:** Nodes, Vertex, Chiron, Lilith, Lots (§8.13). Use only tight conjunctions and oppositions (Vertex: squares too, §8.8). | These add flavour; they never carry a reading alone (BML-Syn; CompCh). |
| 9 | **Current timing:** transits and progressions to both charts, the progressed-to-progressed contacts, and transits over the synastry contacts themselves (§2.2). | Explains why the relationship is happening *now* (SYNASTRY.docx; Greene CiL). |
| 10 | **Synthesize:** what draws them together, what each needs, what repeats, and practical advice. Optionally add the composite chart (`composite.md`). | "The more times an issue comes up, the more central it is" (Burk). |

### 2.1 Step 1 in detail: natal relationship signatures
Read these in **each** chart before comparing. Present them as tendencies, never as verdicts.

**Significators (George AAS pp.195–197):**
- **Venus [Trad]:** dignified, well placed, unafflicted, direct and out of the beams suggests ease in relating; in detriment or fall, afflicted by malefics, retrograde or under the beams suggests difficulty starting or keeping beneficial relationships. Venus is only a general indicator unless she also rules the 7th.
- **7th ruler's house = what the person seeks from partnership** [Trad/Mod]: in the 4th a home; in the 5th children; in the 2nd financial security; in the 11th a best friend. Its condition shows the capacity to get that need met.
- **Descendant element = partner needs** [Mod]: Fire needs freedom and power; Air communication and relating; Earth physical and material security; Water emotional safety and presence.
- **Venus vs Juno** [Mod]: Venus = what attracts, Juno = what sustains commitment. In incompatible signs, what attracts may not be livable day to day (George's example: Venus in Sagittarius wants the free-spirited traveller; Juno in Cancer wants them home for dinner).

**Ascendant/Descendant axis (Burk ARH pp.168–175, PDF pages).** The Descendant sign describes the partners one consciously attracts. The more one-sidedly a person lives the rising sign, the more extreme the Descendant-sign partners they attract; the lesson is to integrate the opposite sign.

| Axis | Rising sign over-used → partner who… | Lesson |
|---|---|---|
| Aries / Libra | Aries rising attracts Libra partners who give in; Libra rising attracts controlling Aries partners | Aries: take others into account. Libra: assert own needs |
| Taurus / Scorpio | Taurus rising attracts Scorpio partners who force change through crises; Scorpio rising attracts stubborn Taurus partners who refuse the drama | Accept change (Taurus) or stability (Scorpio) |
| Gemini / Sagittarius | Gemini attracts big-picture Sagittarians; Sagittarius attracts detail-minded Geminis | Integrate lower (detail) and higher (meaning) mind |
| Cancer / Capricorn | Cancer attracts either a caretaker or an over-self-reliant Capricorn; Capricorn attracts the helpless or the openly nurturing | Boundaries and personal responsibility; Capricorn learns to accept help |
| Leo / Aquarius | Leo attracts an Aquarian "audience" who eventually teaches boundaries; Aquarius attracts Leos who demand attention | Individual vs equal love |
| Virgo / Pisces | Virgo rising attracts boundary-less Piscean partners; Pisces rising lets Virgo partners carry the practical load, which cuts off the spiritual link Pisces needs | Bring spirit into matter and matter into spirit |

**Vertex by sign = unconscious partner "wants" (Burk ARH pp.176–179, PDF).** Burk treats the Vertex as an unconscious Descendant. Aries: impulsive, self-directed partners who take control. Taurus: grounded, sensual, predictable, affectionate through touch and gifts. Gemini: quick, social, curious. Cancer: deep nurturing bonds, as caretaker or cared-for ("mothering can quickly become smothering"). Leo: warm and generous but attention-demanding. Virgo: precise, analytical, service-minded, ambivalent about emotion. Libra: harmonious surface, uneasy with deep emotion. Scorpio: total soul-merging intensity. Sagittarius: freedom, honesty, adventure. Capricorn: a partner who will be "the adult", even a parent figure. Aquarius: idealistic, freedom-first. Pisces: compassionate and healing, with poor boundaries. Needs an accurate birth time.

**Missing elements (Burk ARH pp.179–180, PDF):** an element or modality that is weak or absent natally is over-valued and sought in partners ("we always place a higher value on the things that we believe we lack"). Pair this with the complementarity check in §5.3. Burk also flags planets in the natal 7th and 8th as likely to be projected onto partners (Saturn in the 7th attracts Saturnine partners who carry the responsibility).

**Unaspected planets:**
- Greene OP pp.154–155: a person with an **unaspected planet** (especially an outer one) tends to attract partners who embody that planet or whose placements trigger it ("messages in bottles" dropped from the basement window). Relationships that are "outer-planet prone" (outer planets tied to Venus or the 7th) feel fated, compulsive and unusual; they do **not** necessarily mean multiple marriages.
- Hamaker-Zondag (HZ Asp printed p.64): when another person's planets **aspect the native's unaspected planet**, that planet finds expression through the other, and a strong bond forms that neither can explain. It is also a sensitive spot: **hard** aspects from the partner to it can leave the native feeling exposed, which strains the relationship.
- Parker PA p.166 (PDF), **"the subject alone"**: an Aquarius emphasis (Sun, Moon, Ascendant or a stellium); a strong, heavily aspected Uranus (especially by Venus or Saturn); **unaspected Venus, especially in the 7th** (wants a relationship, often desperately, but struggles to start or sustain one); unaspected Uranus (a necessary independence); unaspected Saturn, especially in the 12th (a need for solitude). Parker: stay within your competence and suggest therapy if the person is unhappy.

### 2.2 Step 9 in detail: timing
**Progressed-to-progressed ("combined progressed") chart (Parker PA pp.158, 164–165, PDF).** Put both partners' *progressed* angles and planets on one wheel and read the cross-aspects with an orb of **≤1°** (at 5° the contact may be years off or past). Ignore joint aspects among Jupiter, Saturn, Uranus, Neptune and Pluto, which are already in the natal comparison. This shows the relationship's **current state**, not the personalities. Parker's divorce case: her progressed Mars conjunct his progressed Sun was the "flashpoint", while her progressed MC was changing sign. Transits can be added as an outer ring, but Parker reminds that transits are normally read to natal positions.

**"Is this the end or a phase?" checklist (Parker PA p.164, PDF).** Establish the practical reasons first (an affair, a worn-out bond, irritation, preoccupation with work or children), then look for:
1. A **Saturn return** in either partner, most often the first ("married too young"); a genuine change of feeling is possible, so reassess the full charts.
2. The **progressed Sun, Ascendant or MC changing sign:** important change and psychological development.
3. The **Uranus half-return (~age 40):** uncharacteristic behaviour; it often passes.
4. Hard **Uranus, Neptune or Pluto transits** to the Ascendant, Sun, Moon or Venus (sometimes Mars, Saturn): tension that often settles when the transit ends.
5. Heavy **Saturn transits** to the Sun, Moon or Ascendant: exhaustion and low mood (suggest medical advice or counselling where appropriate).
6. **Progressed Venus to Jupiter:** a spending spree (Parker asks whether it is revenge for the partner's coolness).
Parker advises suggesting professional counselling when it would help.

**Saturn returns and marriage (Greene SNL pp.177–179).** Couples who marry **before** both partners' first Saturn return gamble that they will grow in the same direction; the return often reveals divergence, and avoiding the discovery does not help. A child born during a parent's Saturn return has natal Saturn on the parent's Saturn and is bound up with that crisis.

**Transits over the synastry contacts** (Greene CiL): see §8.9 and `composite.md` §15.

---

## 3. Computation

### 3.1 Inter-aspects
Inputs: ecliptic longitudes λ for each body or point of person A and person B (tropical, geocentric). Compute both charts with the engine's chart command.

```
for each point a in A, each point b in B:
    d   = |λa − λb| mod 360 ;  if d > 180: d = 360 − d     # separation, 0..180
    for each aspect angle θ in {0, 60, 90, 120, 180, (150, 45, 135, 30)}:
        orb = |d − θ|
        if orb ≤ allowed_orb(a, b, θ): record (a, b, θ, orb)
```
- **Out-of-sign ("dissociate") aspects:** if two points are within orb but their signs do not match the aspect, mark the contact "dissociate". Example: 28° Aries and 1° Leo are 93° apart, a square by degree, but Aries and Leo are trine signs. It still counts, but it is diluted. SYNASTRY.docx makes the reverse point: two Suns at 15° Aquarius and 28° Libra share an element but form no aspect, so "the beneficial effect is reduced". Sign harmony and aspect harmony are separate layers.
- **Applying or separating** has no literal meaning between two fixed natal charts. Burk's grid still lists "A/S" by treating one chart as moving. Do **not** use it for scoring. In synastry, application and separation only matter for transits and progressions to the contact.
- **Antiscia/contra-antiscia** across charts: some traditional practitioners use them, but none of the local synastry sources do. Optional and low weight.

### 3.2 Orbs: no consensus, so use tiers

| Source | Orb stance |
|---|---|
| SYNASTRY.docx | 2–3° for conjunction, sextile, square, trine and opposition; 1–2° more when a luminary is involved. Tighter means more effective. |
| Campion PA ch.14 | "No consensus." Widest for Sun, Moon, Ascendant and MC; narrowest for outer-to-outer. Conjunctions count more than sextiles. (His orb table is an image the OCR could not read, so the numbers could not be verified.) |
| Arroyo AKT | Focus on the contacts closest to exact. Conjunction strongest. Arroyo argues generally for small orbs. |
| Burk ARH | Semisquare and sesquiquadrate only "with very small orbs". |
| Hayden HBS | Uses a 36-harmonic system; his "conjunct" window runs to about 9.5°. This is idiosyncratic and not suitable as a default. |
| Parker PA p.157 (PDF) | ≤5° for all major aspects; ≤2° for quincunx and semisquare; ignore semi-sextile and sesquiquadrate. "Most oppositions give rapport" across charts (understanding and good feedback, not necessarily agreement); confusing pairs such as Sun ☍ Neptune are the exception (p.158). |
| Greene OP pp.159–160 | **Wide-orb pole.** Natal-size orbs across charts: an 8° conjunction "definitely produces a reaction". Exact contacts are felt at first meeting; **wider orbs become operative the longer and closer the relationship** (living together, family) and stay latent in circumscribed contacts (colleagues seen fortnightly). Sun, Moon and Saturn deserve the widest orbs. Minor aspects (semisquare, semi-sextile, sesquiquadrate) operate in relationships too. |
| Greene CiL ch. on orbs (chunk 138) | 10° for conjunction, square and opposition; 6° sextile; 2° for minor aspects (quincunx, sesquiquadrate). Counts out-of-sign aspects. Tight orbs are compulsive and felt from the start; contacts near 10° may go unnoticed until the couple is deeply involved. Same orbs in composites. |
| Greene SNL p.156 | **Saturn exception:** wider orbs than usual work for Saturn; "even a ten-degree orb between the Sun and Saturn" becomes apparent in time. Exact Saturn contacts feel fated. |

**Recommended default (synthesis; a convention, not a rule from any one source):**

| Contact | Strong (tier A) | Normal (tier B) | Max (tier C, mention only) |
|---|---|---|---|
| Sun/Moon ↔ Sun/Moon/Asc/MC (☌☍□△) | ≤2° | ≤5° | 7° |
| Other personal-to-personal (☌☍□△) | ≤2° | ≤4° | 6° |
| Sextiles (any personal) | ≤1.5° | ≤3° | 4° |
| Outer planet (Saturn to Pluto) → personal point | ≤1.5° | ≤3° | 4° |
| Quincunx, semisquare, sesquiquadrate | ≤1° | ≤2° | — |
| Nodes, Vertex, Chiron, Lilith, Part of Fortune (☌☍ only by default) | ≤1° | ≤2–3° | — |
| Outer ↔ outer | ignore unless it reinforces a natal aspect (Burk) | | |

Angles need a reliable birth time. A 4-minute error moves the Ascendant about 1° (more at high latitudes).

**Adjusting the default (from the Greene/Parker views above):**
- **Tight = early and compulsive; wide = emerges with intimacy.** For long, close relationships (spouses, cohabitants, parent–child) treat tier C contacts as live, especially for Sun, Moon and Saturn (Greene OP; Greene CiL; Greene SNL). For casual or short contacts, stick to tiers A–B.
- **Saturn contacts** to Sun, Moon, Venus or Mars: extend each tier by about 2° in close relationships (Greene SNL p.156). This is a convention built on Greene's observation.
- Parker's 5° cap and Greene's 8–10° are the outer bounds of the author views; nobody in the library supports wider.

### 3.3 Direction ("who does what to whom")
- Write contacts as **"A's Saturn → B's Moon"**. The faster or more personal point is the one being *received*.
- **Outer-to-personal contacts flow one way:** the inner-planet person feels it most. The outer-planet person is often unaware of the effect and is mostly mirroring the other's projections (Burk ARH, after Arroyo). In practice both people have some of these "karmic" contacts, each working on a different lesson (Burk).
- **Points such as the Ascendant, Nodes and Part of Fortune receive aspects but do not make them in a natal chart.** In synastry the point-holder feels the planet clearly and the planet-holder feels it faintly (Burk ARH).
- **House overlays:** "A's Venus in B's 7th" means the **house person (B)** experiences A's Venus in 7th-house matters. Hayden (HBS ch.17–18) warns that which way the influence runs can flip in practice (my Mars in your 3rd may make *me* seem aggressive to you), so read overlays as shared situations, not one-way causes.

### 3.4 Data model the agent should build
```
contacts: [{from:'A.Saturn', to:'B.Moon', aspect:'square', orb:1.2, tier:'A',
            class:'karmic', double:false, reinforces_natal:'B: Moon□Saturn', dissociate:false}]
overlays: [{planet:'A.Sun', in:'B.house7'}, ...]
elements: {A:{Sun:'Fire',Moon:'Water',Asc:'Air',Venus:..,Vertex:..}, B:{...}}
```

---

## 4. Which contacts matter most (the weighting hierarchy)

Campion's five categories (PA ch.14), merged with Burk's three grid zones (ARH ch.11) and Arroyo's emphasis (AKT):

| Rank | Category | Typical meaning | Source |
|---|---|---|---|
| 1 | **Sun, Moon, Ascendant, MC ↔ Sun, Moon, Ascendant, MC** | Exceptionally important. Sun–Moon conjunction is perhaps the strongest single tie; a Sun or Moon on the other's Ascendant or Descendant often marks a lasting bond. | Campion; SYNASTRY.docx |
| 2 | **Venus–Mars, Venus–Venus, Mars–Mars**; Moon–Venus | Sexual and affectional attraction. Burk calls these the most reliable sexual indicator: any aspect counts, and the harder the aspect, the more heat. | Burk; Campion |
| 3 | **Personal ↔ personal** (Sun through Jupiter, plus angles, Nodes, Part of Fortune) — "inter-personal connections" | Personality-level rapport. A balance of easy and hard aspects is ideal. | Burk; Campion cat. 2–3 |
| 4 | **Saturn, Chiron, Uranus, Neptune, Pluto → personal points** — "karmic connections" | Deeper lessons, projection, staying power or trouble. Critical when they touch Moon or Venus. | Arroyo AKT; Burk |
| 5 | **Outer ↔ outer** — "generational" | Background noise. Matters only when it reinforces a natal aspect, or between people of very different ages. | Burk; Campion cat. 4–5 |

**Multipliers:**
- **Double aspects** ("double whammies"): the same planet pair contacts both ways (A's Uranus ☍ B's Sun **and** B's Uranus □ A's Sun). The theme becomes dominant. Arroyo's case had three doubles (Venus–Neptune, Saturn–Venus, Uranus–Sun) and the couple divorced after two years (Arroyo AKT; Burk ARH).
- **Reinforced natal aspects:** if B has natal Moon □ Uranus and A's Uranus aspects B's Moon, B's existing issue is triggered and becomes central to the relationship (Burk ARH; Arroyo AKT).
- **Activating a natal configuration:** if one person's planet or angle completes or hits the other's T-square, grand cross or tightest square, the relationship becomes about that issue (Campion PA; Arroyo AKT). A soft aspect from a partner's Venus to one arm of your hard natal square can be soothing and helping (Arroyo).
- **Cross-chart Yods (Tierney DAA printed pp.150–152) [Mod]:** a partner's planet on one's Yod **apex** or **reaction point** (the point opposite the apex) ties that person to the native's turning points, for good or ill. A partner's planet that itself **becomes the apex** of one's natal sextile (quincunx to both ends) is Tierney's "Composite Yod": a chance encounter that changes both lives' direction. His examples are dramatic case studies, not norms; read it as "a relationship that redirects", never as danger. (Yod basics: `aspects.md` §5.3.)
- **Repetition:** themes shown by two or more contacts involving the same outer planet are the relationship's main storyline (Arroyo AKT).
- **Mutual house overlays** (each person's planet in the same house of the other) intensify that house theme. This is general practice and mild.

**Sect weighting [Trad] (Brennan Sect transcript 2:48–2:51).** Identify each partner's most positive planet (the benefic of the sect) and most difficult planet (the malefic contrary to sect: Mars by day, Saturn by night). Then:
- **Sect benefics in contact** are strongly binding. Brennan's example: two night charts with Venus in Cancer within a few degrees in both 7th houses; the couple stayed married 64 years.
- **Both partners' contrary-to-sect malefics in contact** (e.g. Mars ☍ Mars in two day charts) is volatile: every transit or lunation that hits one Mars hits both (the Moon does so at least four times a month), and a Saturn station on one Mars opposes the other. The same contact in two night charts, where Mars is less difficult, is more workable and may find an outlet in shared physical activity.
- Treat this as a multiplier on the contact (raise or lower M in §12.1), not as an independent verdict.

---

## 5. Element, modality and polarity comparison

### 5.1 Arroyo/Burk elemental method (primary)
Compare the **signs** of Sun, Moon and Ascendant across the two charts; Burk adds **Venus and the Vertex**. You do not need same-planet links (Sun to Sun); any link between these points counts (Burk ARH ch.11 citing Arroyo).

| Sign relation between a point of A and a point of B | Effect (Burk/Arroyo) |
|---|---|
| Same element, different sign (trine signs) | **Best.** The two "recharge" each other and share enjoyable common ground. |
| Same polarity, compatible element (sextile signs: Fire–Air, Earth–Water) | Pleasant, less energizing. |
| Opposite signs | Balancing; projection and transference; "opposites attract". Can be easy or stressful. |
| Same sign | Common ground, but no recharge: both need the same fuel. A mirror ("faced with ourselves"). |
| Square signs (same modality) | Exciting and draining; too many without harmonious links leads to burnout. |
| Adjacent signs (semi-sextile) | Weak, potentially positive (one sign evolves into the next). |
| Quincunx signs (5 apart) | **Least compatible.** Nothing in common by element, modality or polarity. |

**Disagreement:** Campion (PA) says Sun signs in adjacent *and* opposite signs often make very close relationships, and that same-sign Suns rarely make long-term partners (no stimulation, shared weaknesses). Burk treats same sign as neutral and adjacent as weak. Burk, Arroyo and Campion all agree that **Sun-sign compatibility alone is shallow**. Burk compares it to judging by hair colour. For Sun-sign-only questions, the full 12×12 sign-pair lookup and an answer script are in `sign-compatibility.md`.

### 5.2 Element-pair flavour (use for predominant element of each chart, not only Sun)
Condensed from SYNASTRY.docx and Campion PA (they largely agree):

| Pair | Gift | Risk |
|---|---|---|
| Fire–Fire | Mutual stimulation, warmth, adventure | Aggression; neither will compromise (Campion). Tierney: fire has a "loner" streak and settles slowly into structured, fully committed relationships; Leo (fixed) is the loyal exception if not over-restricted (Tierney AAZ printed pp.20–21) |
| Fire–Earth | Fire's enthusiasm and earth's common sense; security plus change | Earth resents impulsiveness, fire resents inertia |
| Fire–Air | Air feeds fire; lively ideas, quick reconciliations | Neglect of feelings and practical matters |
| Fire–Water | Strong emotions on both sides | Fire "evaporates" water; bluntness wounds; mutual bafflement. Works better as friendship (Campion) |
| Earth–Earth | Practical shared outlook, durability | Routine, flatness, lack of inspiration |
| Earth–Air | Theory meets practice; mutual usefulness | Lacks emotional depth; air must "come down to earth" |
| Earth–Water | Contain and nourish; deep, lasting friendships | Earth's impatience with water's muddle; water bored by order |
| Air–Air | Meeting of minds, much talk | No "ballast"; feelings ignored; each does their own thing |
| Air–Water | Intellect meets intuition; imaginative | Air mocks sensitivity; water sinks into sentimentality |
| Water–Water | Deep mutual understanding, protective | Hypersensitivity, moods, nostalgia, wallowing |

### 5.3 Modality and polarity balance (general practice; lightly sourced)
- Count each chart's planets (Sun through Saturn, plus the Ascendant) by **cardinal, fixed and mutable**, and by **element**. Look for **complementarity**: one person's missing element or modality supplied by the other. Burk (synthesis step) asks whether the charts "fill in the blanks for each other… providing missing energy". The natal side of this is in §2.1: what a person lacks, they over-value in partners (Burk ARH pp.179–180, PDF).
- **Cardinal + cardinal:** both want to lead; clashes over who initiates. **Fixed + fixed:** loyal but deadlocked. **Mutable + mutable:** adaptable but drifting. Mixed modalities usually divide the roles well. *(This is general practice; no local source tabulates it.)*
- **Polarity (masculine/feminine signs):** same polarity eases communication (Fire–Air, Earth–Water "can communicate" — Burk ARH).
- **Hemisphere/temperament** comparisons appear in Burk's natal chapters but not in his synastry method; treat them as optional.

---

## 6. Needs-matching (Burk's core method)

Burk reduces relationship success to whether partners meet each other's **Safety Needs (Moon)** and **Validation Needs (Venus)** (ARH ch.4–6, 11).

1. **Find each person's "languages".** The Moon's element is how they need to feel *safe*; Venus's element is how they need to feel *valued*.
2. **Same element** between any Moon and any Venus across the charts means needs are met naturally. Cross links count too: if A's Moon (safety) and B's Venus (validation) are both Water, B naturally meets A's safety needs and A naturally meets B's validation needs. Fire and Air understand each other; so do Earth and Water.
3. **No shared language** is a fundamental obstacle, but not a fatal one: each partner must learn to "speak" the other's. Flowing aspects from one person's Sun, Moon, Mercury or Venus to the other's Moon or Venus compensate (Burk).
4. **Check each natal chart for outer-planet aspects to Moon or Venus first.** If Saturn, Uranus, Neptune or Pluto aspects someone's natal Moon or Venus, that person may struggle to feel safe or valued with *anyone*. A partner whose same outer planet contacts that Moon or Venus will **reinforce** the pattern (Burk ARH "Checklists from Hell": Saturn means emotional unavailability, Uranus means expecting rejection or abandonment, Neptune means poor boundaries and hopeless romanticism, Pluto means power, control and manipulation).
5. **Mercury–Mercury (communication).** Compatible signs, or a conjunction, trine, sextile or even opposition, mean easy understanding. A square means friction that can stimulate. A quincunx between the Mercuries is the one contact that "automatically presents challenges": they barely understand each other. Look for a Mercury aspect to other planets as an "escape valve" (Burk ARH ch.11).

---

## 7. House overlays (condensed keys)

**Weight:** secondary. Burk "rarely spends much time" on overlays and treats them as only *where* aspects play out. Campion and Arroyo use them more; Campion notes A's Sun in B's 7th as a classic marriage contact even when the Suns and Moons make no aspects. Overlays need the **house person's** birth time.

### 7.1 Method
- Place A's planets in B's houses **and** B's in A's. Use the house system you use natally. Planets within about 2° of the next cusp can be read as being in that next house (general practice).
- **Ignore outer-planet overlays between same-age people:** their Uranus, Neptune and Pluto sit in the same signs, so the overlay mostly mirrors the house person's own natal outer planets. They become significant when there is a real age gap (SYNASTRY.docx; Arroyo AKT on the "generation gap").
- **Planets on the other's Ascendant:** Sun, Moon, Mercury, Venus and Jupiter there are easy. Mars, Saturn, Uranus, Neptune, Pluto and Chiron there are harder to live with (SYNASTRY.docx).

### 7.2 What each visiting planet does (in the house person's life)

| Visiting planet | Generic key (SYNASTRY.docx unless noted) |
|---|---|
| Sun | Lights up that area; makes the house person aware of it; draws the house person's attachment to the visitor's way of being there (Hayden). |
| Moon | Sensitizes; creates emotional needs and familiarity in that area. |
| Mercury | Brings talk, movement, ideas and advice. Hayden: the visitor may "correct" an area the house person feels already handled, causing irritation. |
| Venus | Pleasure, affection and appreciation of that area. Hayden (idiosyncratic): the visitor shows unexpected intensity there. |
| Mars | Activates and energizes; also the zone of contests for control and of protectiveness or possessiveness (Hayden). |
| Jupiter | Where the visitor helps the house person grow, e.g. in the 10th, career growth. Hayden (contrarian, statistical claim) finds Jupiter overlays often overbearing. Flag this as a minority view. |
| Saturn | Where the visitor becomes a teacher or authority, and also where the house person feels inhibited; can stabilize over time (Hayden). Arroyo: someone's planets in your 10th feel Saturn-like (awe, respect, owing). |
| Uranus | Surprise, novelty, disruption, liberation. |
| Neptune | Idealization, spiritualization, fog; Arroyo: planets in your 12th bring a feeling of obligation to the visitor. |
| Pluto | Radical transformation, intensity, power and control issues (see 7.4). |
| Chiron | Wounding and healing in that area. |
| Nodes | Destiny feel; a sense that "this was meant to happen" in that area (Nodes-Syn; CompCh). |

### 7.3 House themes in synastry (who is affected and how)
Table 18-1 from Hayden HBS, merged with the standard meanings:

| House of B | Area B experiences through A's planet |
|---|---|
| 1 | Instinctive personality, physical presence, sexuality, self-image. Strong, immediate effect. |
| 2 | Body comfort in each other's company, values, money, self-worth. |
| 3 | Everyday talk, thinking habits, siblings and neighbours, short trips. |
| 4 | Home, family, emotional security, roots; feels "like family". |
| 5 | Romance, play, creativity, children, fun. A classic **lover** overlay (Burk: the 5th is the house of love affairs). |
| 6 | Daily routines, work, service, health habits; can feel like duty or criticism. |
| 7 | One-to-one partnership, commitment, contracts; also open rivalry. A classic **spouse/partner** overlay (Campion: Sun in 7th). |
| 8 | Intimacy, sex, shared resources, power, crisis and transformation. |
| 9 | Beliefs, travel, higher learning; teacher/student. |
| 10 | Career, status, reputation, public image; authority. |
| 11 | Friendship, groups, shared ideals. A classic **friend** overlay. |
| 12 | Hidden, unconscious, secret or "karmic" material. SYNASTRY.docx lists the other's planets in your 12th as a karmic indicator. Dorotheus (CA V, marriage): if one partner's **Moon falls in the other's 12th** ("house of suffering"), the Moon person tends to dominate. |

### 7.4 Sample detailed overlays from the local files
**Mercury overlays (SynMerc):** 1st: the house person becomes talkative and jittery. 2nd: steady "money-smart" talk, good business pair. 3rd: banter, inside jokes, the best communication overlay. 4th: hit or miss, either soothing or anxious over-analysis of feelings. 5th: playful, romantic, creative talk. 6th: helpful, sometimes unsolicited advice on routines. 7th: the visitor occupies the house person's thoughts. 8th: heavy, probing, about taboos; "partners in crime"; secrets. 9th: teacher/student; detail meets the big picture. 10th: ideas for career and image; boss–assistant. 11th: best-friend talk, humour. 12th: the visitor feels unheard; the house person may withdraw or "ghost"; deep subconscious imprint if both work at it.

**Pluto overlays (SynPluto):** 1st: strong attraction, sometimes fear, attempts to control the house person's self-presentation; can also empower. 2nd: possessive about money and possessions, or helps build worth. 3rd: tries to change the house person's mind; deep talks. 4th: control of the home; strong family bond. 5th: passionate affair; may pull the house person into risky pleasures. 6th: invasive interest in routines, diet and work. 7th: felt by both; power struggles or a formidable team. 8th: wants total disclosure; intense sexuality. 9th: mentor or "guru", controls beliefs. 10th: makes or breaks the house person's career and image. 11th: controls the friend circle, or opens doors to powerful people. 12th: wants to know the house person's hidden self; mind games, or deep understanding.
These two web files are informal, popular-level sources. Use them as colour, not as authority.

---

## 8. Key contact families

### 8.1 Sun–Moon
- **The classic compatibility contact**, especially the conjunction (SYNASTRY.docx). Campion calls the Sun–Moon conjunction "perhaps the strongest aspect between any two charts". He says it is especially strong with the man's Sun and the woman's Moon; that gendered framing is traditional, and you should apply the contact regardless of gender.
- **The opposition also attracts** strongly. It is one of Arroyo's exceptions: in synastry, Moon ☍ Moon, Sun ☍ Moon, Venus ☍ Moon and Venus ☍ Sun often show strong attraction and a sense of completion rather than conflict (Arroyo AKT).
- Hard aspects "do not necessarily indicate failure" (SYNASTRY.docx).
- Traditional root: the **luminaries in harmonious configuration** between the charts (Ptolemy Tetrabiblos IV.5, known locally only through a secondary quotation; see §9). Dorotheus has related rules (§9).
- Parker (PA p.158, PDF): oppositions between charts very often give rapport and good feedback, though not necessarily agreement.

### 8.2 Venus–Mars (and Venus–Venus, Mars–Mars)
- **The most reliable sexual-attraction indicator.** It works in any combination (Venus–Mars, Venus–Venus, Mars–Mars), and the harder the aspect, the more heat (Burk ARH). Hayden: the Mars person is "turned on" by the Venus person when the contact is active. He also found the attraction **two-faced**: lust or anger depending on how each person handles it (HBS ch.17, 19).
- Oppositions between personal planets are among the best signs of physical attraction, with sexual tension when Mars is involved (Burk).
- Venus–Venus shows affection or antipathy; Mars–Mars shows harmony or antagonism in joint activity (Campion cat. 3).

### 8.3 Saturn contacts ("the glue and the weight")
- **Nearly every lasting marriage has at least one** Saturn hard aspect to the other's Sun, Moon, Venus or Ascendant (Arroyo AKT; Burk ARH). Relationships with no Saturn-to-personal contacts "don't seem to last very long" (Burk).
- **Keywords: security, respect, authority, responsibility** (Arroyo AKT).
- **Typical arc** (Arroyo AKT):
  1. At first meeting the personal-planet person feels **wary**, even fearful, and may avoid the relationship.
  2. Once committed, both feel deep **security and familiarity**, as if they had known each other before.
  3. Over time the Saturn person, threatened by the partner's growth, **demands sameness**, criticizes, or uses authority defensively. Security turns into burden.
- There is often a felt **debt or duty** on both sides; the planet person usually feels more obligated (Arroyo).
- **Remedy (Arroyo):** the Saturn person turns the discipline inward and stops imposing it; the other person stops provoking the Saturn person's anxieties needlessly and takes in what is wise in the criticism.
- **Saturn–MC conjunction** is a common lasting-partnership signature. Uranus contacts counterbalance Saturn by adding spontaneity (Campion PA).
- Saturn is easier in **friendships**, where people have space, than in marriage, where exclusivity breeds dependency (Arroyo).
- SYNASTRY.docx: Sun–Saturn gives continuity and durability. Badly aspected, couples stay together "for fear of change or of being alone". Venus–Saturn: loyalty, but Venus supplies most of the affection; with hard aspects Saturn denies Venus her pleasures, and the opposition may block or pain the relationship. Moon–Saturn: a test, a feeling of heavy duty; Saturn should be gentler and the Moon more appreciative. Saturn–Saturn well aspected: mutual respect for responsibility, a stabilizer; hard aspects test security and inferiority feelings.

**Greene's psychological model [Mod] (Greene SNL ch. 6, "Saturn in synastry", pp.151–195):**
- **Frequency:** Saturn cross-aspects turn up consistently between people who become entangled in each other's lives (p.151). Greene finds Sun–Saturn **more common than the proverbial Sun–Moon or Venus–Mars** exchanges (p.156) and suggests we "might look for Sun–Saturn contacts as the chief indication of an enduring relationship" (p.158). This strengthens the Arroyo/Burk rule above.
- **Mechanism: mutual shadow projection.** Saturn marks a person's point of greatest vulnerability. The other person's planet displays openly what the Saturn person hides, so the first reaction is fear, irrational dislike, or compulsive fascination that is often called love (pp.152–154). The "fated" or "karmic" feel of exact contacts is this projection at work (p.156).
- **Reversal pattern (p.154):** a couple starts with one obviously dominant partner and a few years later the roles have reversed. The Saturn person tries to build *through* the partner what they fear to build in themselves and comes close to "castrating" the function of the contacted planet; the attacked quality then reappears elsewhere, because it belongs to the Saturn person's own shadow.
- **Remedy:** both commit to honesty about what is being projected; the Saturn person carries most of the responsibility for understanding their own fear (pp.155, 158, 178).

| Contact (Greene SNL) | Core dynamic | Watch for |
|---|---|---|
| **Sun–Saturn** (pp.155–158) | Powerful and binding; mutual dependency that survives much buffeting. Saturn grudgingly admires what the Sun expresses freely; Saturn can give the Sun structure and direction. Not inherently negative, even the square and opposition. | Saturn lives their unlived ambitions through the Sun and is blind to the Sun's own goals. **Parent's Saturn on a child's Sun:** the child is rarely allowed to be themself. Greene's gendered variants (her Saturn/his Sun: she pushes him down a path he did not choose while appearing submissive; his Saturn/her Sun: he stifles her for fear she will outshine him): apply the dynamic to whoever holds each planet. |
| **Mars–Saturn** (pp.158–161) | Intense, almost feverish sexual attraction before commitment: Mars displays openly the qualities of Saturn's sign that Saturn cannot express ("like a bird before a snake"). | The traditional reputation: coldness, and sometimes violence, afterwards. Conflict disguised as money, in-law or chore disputes. If Mars leaves abruptly, Saturn's resentment deepens. Pressure point, never a forecast (§1). |
| **Venus–Saturn** (pp.165–168) | A non-physical "adoration" bond, unlike Mars–Saturn; loyalty. | Jealousy (also in friendships and parent–child pairs). Control through **money**: tight-fistedness, or binding Venus by controlling her material security. Financial obligations can hold a couple together "long after the affection has ceased". |
| **Moon–Saturn** (pp.168–172) | Occurs **frequently in enduring relationships**; great mutual emotional need. Cancer and Capricorn rule the IC–MC axis, so the contact strongly colours home and domestic life (p.172). | Saturn's cool, critical exterior hurts the Moon; unsolicited advice and resentment when it is ignored; nagging over personal habits at home. A parent's Saturn on a child's Moon: criticism the child cannot see as need. |
| **Jupiter–Saturn** (pp.172–176) | Teacher and student whose roles alternate: each holds the half of knowledge the other lacks (faith vs experience). Rarely destructive. | Saturn dampens Jupiter's enthusiasm and asks for guarantees; Jupiter finds Saturn a pessimistic bore. Sometimes shows as religious or financial differences. |
| **Saturn–Saturn** (pp.176–179) | Conjunction: same age, or about 29½ years apart (parent and child). | Each activates the other's insecurities; the squares and oppositions (about 7 and 14 years apart) bring more open friction. Marriage before both first returns: see §2.2. |
| **Saturn–Uranus/Neptune/Pluto** (Greene OP pp.158–159; Greene SNL pp.181–195) | Saturn becomes conservative and critical around the other's outer planet, even in otherwise liberal people; the outer-planet person becomes more Uranian, Neptunian or Plutonian under the pressure. Greene: the Saturn person's own fears "set the ball rolling". | **Neptune:** the Neptunian seems exclusively devoted but is equally genuine with others; Saturn, the most vulnerable, feels betrayed and disillusioned (SNL pp.189–190). **Pluto:** an immediate, often unspoken battle of wills; Saturn asserts control, Pluto waits and "in the end always wins"; often ends a phase of life for the Saturn person (SNL p.194). |

### 8.4 Uranus contacts
- Arroyo (AKT): an **on–off rhythm**. Fast, exciting starts (sometimes marriage within weeks), then boredom when routine sets in, then attempts to restore excitement through separations or "freedom". These are relationships "always on the verge of breaking up but never quite ending". They can last if both accept periodic space and an unconventional form. Trying to restrain the Uranus person makes things worse.
- Burk: Uranus to the Moon or Venus means expecting rejection or abandonment and assuming the partner is unreliable.
- Venus–Uranus: frequent between spouses but not a durability factor. Stimulating sex. The Uranus person often falls in love first and loses interest first. The conjunction is "irresistible"; hard aspects mean sudden breaks (SYNASTRY.docx).

### 8.5 Neptune contacts
- Arroyo (AKT): **conjunctions with Neptune mostly act like soft aspects** in synastry, bringing compassion, telepathic attunement and idealization, and a feeling of owing the other something. The exception is **Mars–Neptune**, which is often problematic. **Squares and oppositions** produce confusion, the Neptune person evading or escaping, ambiguity, and sometimes deception. Neptune ☐ Sun is especially frustrating for the Sun person, who gets no direct response.
- Venus–Neptune: purity of feeling, a search for the ideal, great tenderness; they "must keep their feet on the ground". Hard aspects mean emotional misunderstanding (SYNASTRY.docx).
- Burk: Neptune to the Moon or Venus means poor boundaries and hopeless romanticism.
- Saturn–Neptune across charts (betrayal felt by the Saturn person): see the Greene table in §8.3.

### 8.6 Pluto contacts
- Power, control, manipulation, possessiveness, and also profound transformation. Pluto tends to extremes, and the "negative" can flip to "positive" (Arroyo AKT; Burk).
- Moon–Pluto: absorption, manipulation, emotional blackmail. The Pluto person can smother and induce guilt, especially with the conjunction or hard aspects (SYNASTRY.docx).
- Venus–Pluto: compulsive attachment, fascination, great sexual attraction; with soft aspects a sense of an unquestioned deep bond (SYNASTRY.docx).
- Saturn–Pluto across charts: a silent battle of wills that Pluto tends to win (Greene SNL p.194; §8.3 table).
- See the Pluto overlays in §7.4. Never infer abuse (§1).

### 8.7 Nodal contacts
- **Classic "fated" or "familiar" contacts**, especially planets conjunct the other's Nodes (SYNASTRY.docx lists them as a karmic indicator; Nodes-Syn; CompCh).
- **South Node contacts** feel easy, familiar and comfortable "like the Descendant". You are accepted as you already are. The risk is ruts, boredom, being manipulated, or bringing out each other's lesser traits (CompCh).
- **North Node contacts** inspire and draw you forward, but can irritate or fascinate with a Pluto-like attraction and repulsion (CompCh).
- **Campion:** the other's Sun, Moon or Ascendant on your North Node marks someone through whom you meet your lessons.
- **Moon ☌ South Node:** instant comfort and familiarity, often mother–child undertones; may hold back growth; can feel like parenting your partner (MoonSN).
- **Planet-by-planet (Nodes-Syn, informal):**
  - Sun: recognition; danger of losing identity in each other.
  - Moon: strongly felt bond. With the North Node, emotional guidance; with the South Node, enabling and possessiveness.
  - Mercury: mutual learning, or an echo chamber.
  - Venus: past-lover feel. North Node: growing together. South Node: may be a bond to release.
  - Mars: magnetic. South Node: an "old war" to resolve.
  - Jupiter: shared faith, "luck".
  - Saturn: maturation. On the South Node (SN-Syn): heavy, serious and dutiful; called both "unbreakable" (hard to separate) and "separative" (barriers stop it from getting off the ground). The author cites Taylor and Burton, who married each other twice.
  - Uranus: liberation or disruption.
  - Neptune: healing, or old guilt.
  - Pluto: empowerment, or attachment to old ways.
- **Venus ☌ the other's South Node** (Spiller as quoted in NN-forum; SN-Syn): instant recognition and strong attraction; the Venus person tends to over-give or "repay" the Node person, overlooks their flaws, and lets self-worth erode. Remedy: express Venus independently.
- **Ascendant–Node contacts** (NN-forum, informal): the North Node on the other's Ascendant reads as a bond "rooted in the future"; the South Node on the Ascendant (North Node on the Descendant) as one "rooted in the past".
- **Balance test (NN-forum; SN-Syn) [Mod, web]:** South-Node contacts alone give familiarity but nothing to "pull it forward". Before reading a SN-heavy synastry as lasting, check whether any planet also contacts the other's North Node. SN bonds tend to last when NN contacts balance them (comfort plus growth), or when the Node person is **"South-Node-oriented"** (has a natal planet on their own SN, e.g. the author's Beckham example): they find the other's planet on their SN especially comfortable.
- **Who feels drained? (disputed):** most texts say the Node person feels held back by the planet person; SN-Syn often sees the **planet person** giving and depleted. Say both are reported.
- **Node axis to node axis (Standley NSN pp.13–14, 46; popular level, unverified):** reversed nodes (A's NN in B's SN sign and vice versa) = mutual compensation, generally helpful. Nodes square each other = brings out each other's best and worst. Same nodal signs (people born about the same time, or about 18.6 years apart) = the same recurring life themes, which can magnify shared SN habits unless both aim at the NN. **Do not adopt** Standley's sign-only claims that one person's Sun in the other's SN sign is a "drain" to be avoided, or her health claims.
- **Vertex vs Nodes (CompCh):** Vertex contacts answer "who am I": sudden, Uranian, they arrive, alter the core, and often leave. Nodal contacts work on behavioural comfort zones and how we process experience. The South Node's unconscious filter is usually first noticed around the **first nodal return (~age 19)**.
- No guarantee of longevity; nodal contacts are common (CompCh). Use ≤2° and conjunctions/oppositions by default.

### 8.8 Vertex contacts
- The Vertex is the "fateful encounter" point (Jayne; Hand PiC). Vertex contacts are rarer than nodal ones and arrive "out of the blue" as an event or person who changes your course. They are often short-lived and lesson-based (CompCh).
- Burk uses the Descendant (conscious relationship wants) and the **Vertex (unconscious wants)**; a partner's planets on your Vertex fit your unconscious "wants" (ARH ch.7). Vertex-by-sign keys: §2.1.
- **Which contacts count (CompCh chunks 20–21):** conjunctions to **either end** of the axis are the most strongly felt. The other's planet on your **anti-Vertex** often brings commitment and sacrifice beyond the call of duty, given willingly. **Squares to the Vertex axis** also count: Venus or Jupiter there can make you feel loved or understood for the first time; an outer planet can bring a painful "shock of removal" that clears your path; Mars can teach unexpected lessons about sexuality. Vertex-based relationships are usually short, lesson-based ties.
- **Low-latitude caveat (Hand Essays p.135):** for births in the tropics (roughly within 23½° of the equator) the Vertex definitions break down: it can fall in the east and oscillate around 0° Aries. Give Vertex contacts little weight there (`houses.md` §10.4).
- Calculation: the Vertex is the western intersection of the ecliptic and the prime vertical. It equals the "Ascendant" computed for the IC used as if it were an MC, at the **co-latitude** (90° − φ) (Hand PiC ch.1). Requires an accurate birth time.

For "soulmate", "twin flame" and "karmic partner" questions, see `popular-questions.md` §3.

### 8.9 Chiron contacts
- Chiron–Venus is said to be "one of the most common aspects in married couples" (Chiron-Syn, informal web source, unverified claim). It brings healing themes, a fated feel, and pain that is hard to walk away from. Hard aspects show the wounding side more.
- **Greene (CiL):** treat the two planets as two gods "locked in a room" for the length of the relationship, and sometimes longer. Your planet on someone's Chiron triggers *their* wound; their complexity, defensiveness and wisdom also activate something new in you. Moon–Chiron can produce unexplained crying and raw vulnerability. Venus–Chiron touches self-worth experienced as lovability. The Chiron person may stir envy or the feeling of never being enough.
- **Greene (CiL):** transits over a synastry contact, especially by the same planet (e.g. transiting Chiron over a Chiron contact), often mark when its meaning shows up in outer events.
- **Blaschke (lecture report) [Evol]:** reads Chiron in synastry and composite as **the goal of the partnership**; a single second-hand source, so a hypothesis only (`minor-bodies.md` §2.6; `composite.md` §13).
- **Envy** is the recurring Chiron theme across charts: the Chiron person may idealize and envy what the other planet expresses easily (Greene CiL, chunks 59–60, 77).

| Contact (Greene CiL, chunk refs) | Dynamic |
|---|---|
| Sun–Chiron (57–64) | The Chiron contact demands that the Sun person claim their individuality; an under-expressed Sun (12th house, undeveloped element) is "dragged kicking and screaming into the light". Chiron may mentor, but envy can make it controlling; the Sun may react with hurt pride. |
| Moon–Chiron (47+) | Raw vulnerability; unexplained tears (see above). |
| Mercury–Chiron (73–75) | The Chiron person often feels slow, tongue-tied or "unintelligent" beside the fluent Mercury person and may attack verbally or assume Mercury means to belittle. At best "a historian and a journalist" who teach each other depth and fluency. |
| Venus–Chiron (75–79) | Self-worth experienced as lovability; wounds around appearance and early rejection. Venus' charm arouses desire, envy and insecurity in Chiron. |
| Mars–Chiron (81–85) | Chiron's defensive inaccessibility is an aphrodisiac challenge to Mars; Chiron feels Mars as pushy or invasive and evades. **Safety flag:** if the Mars person has a frustrated natal Mars (hard Mars–Saturn, Mars–Pluto or Mars–Chiron) plus a history of childhood abuse, Chiron's rejection can trigger old rage or violence. Raise this only as a pressure point and follow §1. |
| Jupiter–Chiron (85–88) | Jupiter lightens Chiron with meaning and optimism; both may also take Jupiter's escape routes (drink, drugs, avoiding commitment). |
| Saturn–Chiron (70–73) | "Not as negative as we might expect": outsiders bonding through shared loneliness and grievance; dependency that runs both ways (Edward VIII and Wallis Simpson). |
| Chiron–outer planets (109–115) | Powerful attraction and powerful fear; the outer planet responds impersonally. |

### 8.10 Black Moon Lilith contacts
- **Use mean Lilith** (the mean lunar apogee) when birth times are uncertain; start with one Lilith only. There are three "Liliths": the mean or true lunar apogee, the hypothetical "Dark Moon", and asteroid 1181 (BML-Syn).
- Meanings: sexual power, obsession, anger at rejection, forbidden or "can't-tame" attraction. Hard contacts to personal planets mean irresistible, obsessive pull. Soft contacts add "magic" or fantasy (BML-Syn; BML-docx).
- **Not a commitment or stability indicator.** Many good synastries have no Lilith contacts, and a Lilith conjunction alone cannot bind two people (BML-Syn).
- Gendered claims in these sources ("his Lilith = the woman he fears and desires") are speculative pop-astrology. Report them as such if at all.
- The forum-style testimonials inside the BML docx are anecdotes, not evidence.

### 8.11 Angle contacts (Ascendant, Descendant, MC; Ascendant rulers)
- A **Sun or Moon conjunct the other's Ascendant or Descendant** often signals a lasting relationship (Campion PA). Stellas (HBA p.162): one person's Sun or Moon in the other's **7th house** is a good indicator of a long-lasting relationship, and personal planets in harmonious aspect to each other's Ascendant show a similar outlook.
- **A luminary of one in the other's Ascendant or MC** is "suitable" (Dorotheus CA II.5).
- **Angles in nearly every important tie (Arroyo AKT pp.373–376, printed; citing Lois Sargent):** close or important relationships almost always have a tight aspect to one of the four angles. Sargent: Sun, Moon, Venus or Mars in the other's **Ascendant or Descendant sign** is a testimony of strong attraction, and an attraction rarely becomes marriage unless one chart's Asc or Desc is so involved (she says "never… unless"; treat that as her opinion). Aspects to my Ascendant encourage my spontaneity and authenticity; aspects to my Descendant mark affinity.
- **Aspects to my MC (Arroyo AKT pp.375–376, printed):** the other person plays a Saturn-like, formative role: either helping me realise my achievements or dominating and inhibiting my ambitions. A conjunction usually brings respect or admiration that can slide into giving the other too much power. This appears between lovers, spouses and close friends, not only bosses or parents. Example: their Sun on my MC encourages my ambitions but may want to keep me "under the wing", parent-like.
- **Ascendant rulers in close aspect (Arroyo AKT p.376, printed):** rarer than sign contacts and a sign of an unusually intense, important (often "karmic") relationship. Soft aspects give a more harmonious mode; hard ones some built-in frustration, even in long-lasting relationships.
- Personal planets on the other's Descendant fit the conscious "partner image" (Burk ARH ch.7). Venus on someone's Ascendant gives instant attraction, but the Ascendant is a "mask", so it says little about durability (BML-docx forum, low weight).
- Outer and malefic planets on the Ascendant are harder to live with (SYNASTRY.docx).

### 8.12 7th-house ruler links (adapted from traditional significator logic)
These rules extrapolate from horary marriage rules (Lilly CA) and natal 7th-house doctrine (George AATP2). No local source states them for chart comparison, so treat them as **suggestive**.
- A's **7th ruler conjunct or in good aspect** to B's Ascendant, Sun, Moon or Ascendant ruler means B "fits" A's partner image.
- A's **7th ruler in the same sign** as B's luminary or Ascendant ruler, or the two Ascendant rulers in **mutual reception**, means mutual welcome.
- A's 7th-house **cusp sign** = B's Sun, Moon or Ascendant sign is a mild partner-image fit (Burk's Descendant-sign "conscious wants" logic).

### 8.13 Lots in synastry
Compute the lots with `lots.md` formulas for each person (needs reliable birth times).
- **Obert (LFS pp.37, 142–146) [Mod, exploratory]:** in strong relationships (spouses, working partners, close friends, even enemies) the two charts "consistently" activate each other's **Lots of Fortune and Spirit and their midpoint axes**. The midpoint axis is the shared midpoint of the lot's construction; for day Fortune it is the Asc/Moon midpoint = Fortune/Sun midpoint, read on the 90° dial. Obert questions the closeness of a relationship that shows no such links. His own marriage: his Spirit exactly on his wife's Sun, hers about 6° from his Sun; both Spirit axes at 23–26° Aries/Libra; her Fortune and Taurus stellium filling the empty fixed arm of his fixed cross. He shows similar links for Lennon, McCartney, Ono, Linda McCartney and Chapman. Check each partner's luminaries, angles and personal planets against the other's Fortune, Spirit and lot axes (conjunction and hard aspects, ≤2°).
- **Goldsmith (PoF pp.13, 50):** a partner's **Sun or Moon on your Part of Fortune** "lights up" what makes you happy; she reports it among her closest friends. Practitioner anecdote, low weight. Schulman (JPF p.84) generalises: people react strongly to anyone whose planets touch their Fortune (aspect keys in `lots.md` §8c).
- **Lot of Eros [Trad]:** two charts are sympathetic when each has its Lot of Eros in one of a pair of **signs of equal ascension** (Dorotheus via Hephaestio, in Greenbaum Eros p.7). See §9 for the sign pairs; use the Eros formula chosen in `lots.md`.
- **Lots of Spirit in the same sign** = harmony (Dorotheus CA II.5; §9).

---

## 9. Traditional (Hellenistic / Medieval / Renaissance) indicators [Trad]

Classical authors judged marriage mainly from **each native's own chart**: Venus, the 7th house and its ruler, the Lot of Marriage, and the Sun for women and Moon for men (George AATP2 ch.70). Comparing two charts was secondary, but there are explicit rules:

**Dorotheus, Carmen II.5 "[Synastry]" (Dykes tr. from al-Tabari):**
1. Each person's Ascendant is in the same angle ("one and the same stake"). *The wording is ambiguous: it may mean the same rising sign, or angular signs.*
2. One or both luminaries of one person fall in the other's Ascendant or Midheaven.
3. **Venus–Moon exchange:** A's Venus sits where B's Moon is and B's Moon sits where A's Venus is. This is especially strong if the two Moons are in trine.
4. If an **infortune** occupies the sign that one person's luminary "scrutinizes" in the other's chart, expect harm and little harmony. If a **fortune** is there, or the benefics of both charts are angular, or their **Lots of Spirit** fall in the same sign, expect harmony. *Dykes notes the meaning is unclear; Sahl's version says a Sun of one on the "fortune" of the other is good.*

**Dorotheus, Carmen V (marriage elections), comparison notes:**
- A **benefic in the same sign** in both nativities shows mutual love. For two men or two women it shows "fraternity, affection and harmony".
- **Domination:** if B's Moon falls in A's 12th ("house of suffering"), B tends to overpower A.

**Lilly CA (horary, Bk II "Of Marriage"):** these rules are for horary questions, not chart comparison. They are useful as analogies:
- Agreement after marriage: the significators (lords of the 1st and 7th) in trine or sextile; the Moon well aspected to her dispositor.
- Discord: those lords in square or opposition; Sun–Moon square or opposition means "contention, separation and discords".
- "Who shall be master": the heavier, angular, or better-dignified significator.
- Lilly's *Christian Astrology* Book III has a chapter "Of the mutual love and concord betwixt man and wife" (nativity). It appears only in the table of contents of the local text and **could not be checked**.

**Ptolemy, Tetrabiblos IV.5:** George (AATP2) confirms Ptolemy wrote "a lengthy chapter on synastry". The Tetrabiblos itself is not in the local library, but Houlding (Rec p.14, a machine back-translated copy) quotes the Robbins translation: marriages are most enduring when the lights of both nativities are in **trine or sextile**, "particularly by exchange". The meaning of "exchange" is disputed:
- Bouché-Leclercq read it as mutual reception; Robbins rejects that, since the Sun's and Moon's signs (Leo, Cancer) are adjacent and cannot aspect.
- Schmidt (Project Hindsight) translates "alternation" and reads it as **the Sun of one at the degree of the Moon of the other, and vice versa** (a double Sun–Moon exchange).
Default: score a Sun–Moon trine or sextile across charts as glue (§11), and a double Sun–Moon exchange as an especially strong testimony.

**Lot of Eros (Dorotheus, via Hephaestio and the Liber Hermetis; Greenbaum Eros p.7):**
- **Synastry:** two people are sympathetic when each chart has its Lot of Eros in one of a pair of **signs of equal ascension** (signs equidistant from the Aries–Libra axis, i.e. contra-antiscial pairs): Aries/Pisces, Taurus/Aquarius, Gemini/Capricorn, Cancer/Sagittarius, Leo/Scorpio, Virgo/Libra. Greenbaum gives no worked example; the Eros formula itself varies by author (see `lots.md`).
- **Natal, about the parents:** the native's parents "mutually appreciate" each other if the Lot of Eros is configured with the Sun and Moon, especially by trine or sextile.

**Valens' Lot of Marriage** (natal capacity, not synastry): day = Asc + Venus − Jupiter (the arc from Jupiter to Venus, projected from the Ascendant); night reversed (George AATP2 citing Valens II.38). Use it in natal assessment only.

*Reading traditional rules today:* Dorotheus's synastry rules overlap strongly with modern practice (luminary–angle and Venus–Moon contacts). Treat them as **confirming testimonies** in a modern reading, not as stand-alone verdicts.

---

## 10. Relationship type: friends, lovers, spouses, colleagues

**Natal capacity (Burk ARH ch.9):**
- The **5th house** is love affairs and dating. The **7th** is contractual or committed partnership, including living together (Burk citing Lehman). The **11th** is platonic friendship.
- Judge the three **rulers**: their strength shows which kind of relationship comes most easily.
- Connections between the rulers (aspect, placement in each other's houses, reception) show whether relationships can move between categories. Hard squares and quincunxes block. With no connections, "friends stay friends, lovers stay lovers".

**Synastry signatures (synthesis):**

| Type | Look for | Sources |
|---|---|---|
| Romantic/sexual | Venus–Mars, Mars–Mars or Venus–Venus contacts; personal-planet oppositions; overlays in the 5th or 8th; Lilith hard contacts (heat, not glue) | Burk; Campion; BML-Syn |
| Committed partnership/marriage | Saturn to personal points; Sun or Moon on the Ascendant or Descendant; Sun in the other's 7th; Sun–Moon conjunction; Moon–Venus exchange; 7th-ruler links | Arroyo; Campion; Dorotheus; Burk |
| Friendship | Personal-planet soft aspects; 11th and 3rd overlays; Mercury–Mercury harmony; Saturn easier here | Campion; Arroyo; Hand PiC (11th) |
| Family-like/nurturing | Moon contacts; 4th overlays; Moon ☌ South Node ("parenting") | MoonSN; SYNASTRY.docx |
| Work/professional | 6th, 10th and 2nd overlays; Saturn–MC; Mars–Saturn sextile/trine for exacting work; Mercury links | Campion; Hand PiC |
| Mentor/student | 9th overlays; Jupiter or Saturn to Mercury or Sun; Saturn and 10th (awe) | SynMerc; Arroyo |
| One-sided fixation | One person's planets heavily on the other's points with little in return; Lilith or Neptune hard contacts; Vertex contacts | CompCh; BML-Syn |

**Non-romantic pointers:**
- **Parent–child (Stellas HBA pp.163–164):** compare elements to see what atmosphere the child needs: water children need much physical reassurance; air children need to be talked and read to; fire children need room to run and someone to mirror their enthusiasm; earth children need time to build and make, and nearly as many cuddles as water. Read the child's **Mercury and Moon** for how they learn. Up to about age 7, children often show their Moon sign more than their Sun sign. Saturn–parent contacts: a parent's Saturn on a child's Sun or Moon can mean living through the child or habitual criticism (Greene SNL, §8.3); Saturn–Saturn conjunctions at ~29½ years mark a child born during the parent's Saturn return (§2.2).
- **Boss and co-workers (Stellas HBA pp.164–166):** without a birth time, use a **solar chart** (Sun on the Ascendant, equal houses). The boss's **Mars, Saturn and Pluto** show how they wield authority and what standards they expect. The boss's benefics in your 10th = a career-supportive relationship; malefics there = abrasive (either spurring you on or merely aggravating). Contacts falling mostly in your 6th = a plain employer–employee relationship with little mentoring. Arroyo's MC rule (§8.11) applies too.
- **Friendship (Stellas HBA pp.162–163), natal:** several personal planets in the 11th make friends important lifelong; Mars or Uranus in the 11th = quarrels and separations, or friendly sparring; Jupiter in the 11th = influential friends.
- **Family-pattern prompt (Rose WitS pp.63–64, 149; pop-level, unverified):** check whether a partner's Saturn, South Node, Sun or Venus sign repeats a parent's Saturn, South Node, Venus, rising or Sun sign. Rose reads a repeat as the relationship replaying a childhood lesson for whoever carries the match. Use it only as a consultation question about repeating family patterns. Same-Saturn-sign pairs are simply people born within about 2½ years of each other.

---

## 11. Red flags and bonding glue

Do not use these as verdicts. Present them as "pressure points" and "anchors".

| Bonding glue (stabilizers) | Why |
|---|---|
| Sun–Moon conjunction, trine, sextile or opposition; Moon–Moon harmony | Core emotional recognition (Campion; SYNASTRY.docx; Arroyo) |
| Saturn to the other's Sun, Moon, Venus or Ascendant (any major aspect, within orb) | Commitment, duty, durability (Arroyo; Burk; Campion) |
| Shared Moon/Venus elements ("same language") | Needs met without effort (Burk) |
| Sun or Moon on the other's Ascendant or Descendant; Sun in the other's 7th | Long-lasting signature (Campion) |
| Venus–Jupiter, Moon–Venus, Sun–Venus soft contacts | Goodwill, generosity, affection; Sun–Jupiter leaves "positive memories" even after a split (SunJup) |
| Several elemental "recharging" links among Sun, Moon, Ascendant, Venus and Vertex | Energy renewed rather than drained (Burk/Arroyo) |
| A balance of easy and hard personal contacts | Comfort plus spark (Burk) |
| Sun–Saturn or Moon–Saturn of any aspect (wide orbs in close ties) | Greene: the most frequent contacts in enduring relationships (Greene SNL pp.156–158, 171) |
| Sect benefics in contact (e.g. both night-chart Venuses conjunct) | Strongly binding (Brennan Sect) |
| Each person's luminaries or angles on the other's Fortune, Spirit or lot axes | Obert: consistently present in close relationships (Obert LFS) |
| Angle contacts; Asc rulers in close aspect | Almost every important tie has one (Arroyo citing Sargent) |
| South-Node contacts balanced by North-Node contacts | Familiarity plus growth (SN-Syn; NN-forum) |

| Red flags (pressure points) | Typical expression |
|---|---|
| Outer planet hard aspects to Moon/Venus that **reinforce** the same natal aspect | The core wound is replayed (Burk) |
| **Double** outer-planet whammies (Arroyo) | The dominant theme can overwhelm |
| Many quincunxes between personal planets; Mercury quincunx Mercury | Chronic misunderstanding, energy drain (Burk) |
| Moon–Mars conjunction or hard aspect | Hurt feelings for the Moon person (SYNASTRY.docx) |
| Moon–Pluto, Venus–Pluto hard aspects | Possessiveness, manipulation, emotional blackmail (SYNASTRY.docx; Burk) |
| Neptune square/opposite Sun, Moon, Venus or Mars | Confusion, evasion, deception, disillusionment (Arroyo) |
| Uranus hard aspects to Moon or Venus, especially repeated | Instability, fear of abandonment, on–off pattern (Arroyo; Burk) |
| Saturn opposite Venus or Moon with no softening contacts | Coldness, denial of affection (SYNASTRY.docx; Arroyo) |
| No elemental or needs links **plus** many squares | Burnout (Burk) |
| Only trines, for people who live on tension | Boredom (Burk) |
| Mars–Saturn across charts, especially hard | Passion before commitment, coldness after; conflicts disguised as money, in-law or chore disputes (Greene SNL) |
| Mars–Chiron where the Mars person has a frustrated natal Mars plus a history of abuse | Rejection can trigger old rage (Greene CiL). Safety first (§1) |
| Both partners' contrary-to-sect malefics conjunct or opposed | Volatile; transits hit both at once (Brennan Sect) |
| Saturn–Neptune or Saturn–Pluto across charts | Betrayal and disillusion; a battle of wills (Greene SNL) |
| South-Node contacts with no North-Node contacts | Comfort with nothing pulling the bond forward (NN-forum) |

**Golden rule:** a red flag balanced by strong glue describes **work**, not doom (Arroyo: hard contacts plus a basic harmony shown by a few flowing personal contacts provide the stimulation needed for growth).

---

## 12. Scoring heuristic (explicitly heuristic)

> **Honesty notice:** No source validates any numerical compatibility score. Burk calls harmonious-aspect counting "without merit" for predicting success. Use this only to **rank and organize** contacts for the narrative, never to give a client a "compatibility %". If you show a number at all, call it a "contact-density summary".

### 12.1 Per-contact weight
```
w = P(a) × P(b) × A(θ) × O(orb) × M
P (point weight): Sun, Moon, Asc = 3; Venus, Mars, Desc, MC = 2.5; Mercury = 2;
                  Jupiter, Saturn = 2; Vertex, Node = 1.5; Uranus, Neptune, Pluto, Chiron = 1.5;
                  Lilith, Part of Fortune = 1
                  (outer↔outer: P product × 0.2)
A (aspect strength): ☌ 1.0, ☍ 0.9, □ 0.8, △ 0.7, ✶ 0.5, ⚻ 0.5, ∠/⚼ 0.3
O (orb decay): O = 1 − (orb / max_orb)^1.5      # 1 at exact, 0 at the edge of the tier C limit
M (multipliers): double aspect × 1.5; reinforces a natal aspect × 1.5; hits a natal T-square/major config × 1.3
```

### 12.2 Sort each contact into four separate tallies (never net them into one number)

| Tally | What feeds it |
|---|---|
| **Chemistry** | Venus/Mars/Pluto/Lilith/Uranus contacts to personal points, any aspect; personal-planet oppositions; 1st/5th/8th overlays (overlay weight 0.5) |
| **Ease** | Trines and sextiles between personal points; Neptune conjunctions and Jupiter/Venus contacts; shared Moon/Venus elements (+2 each); elemental recharging links (+1 each) |
| **Glue/commitment** | Saturn → personal points (any major aspect); luminary–angle conjunctions; Sun–Moon contacts; 7th overlays (0.5); Venus–Moon exchange (+2); 7th-ruler links (+1) |
| **Friction** | Squares and quincunxes between personal points; hard outer-planet contacts to Moon/Venus; Mercury ⚻ Mercury (+2); reinforced wounds (already multiplied) |

### 12.3 Interpreting the profile (not a pass/fail)
- **High chemistry, low glue:** an intense affair; durability depends on choices.
- **High glue, high friction:** a serious, demanding bond (the typical long marriage, per Arroyo/Burk).
- **High ease, low chemistry:** friendship or a companionate partnership; may bore tension-loving natives.
- **High friction, low ease, low glue:** a short or stormy connection unless both actively work on it.
- Always qualify the profile with each natal chart's needs (§6) and the stated relationship type (§10).

---

## 13. Cookbook of inter-aspect meanings

Format: **soft** = trine or sextile (conjunction usually here unless noted). **Hard** = square or opposition (conjunction sometimes here). "X person" means the owner of that planet. These are condensed from SYNASTRY.docx, Campion PA (inter-chart table), Burk ARH, Arroyo AKT, Hayden HBS and SunJup, with generic modern practice filling gaps (tagged [gen]). Always modulate by sign, house and natal condition.

### Sun pairs

| Pair | Soft / conjunction | Hard | Notes |
|---|---|---|---|
| Sun–Sun | Goals harmonize, mutual respect | Square: ego and life-direction clashes; opposition attracts strongly and can be happy if each Sun is well aspected natally (SYNASTRY.docx) | It must be a real aspect, not just a shared element (SYNASTRY.docx) |
| Sun–Moon | Deep recognition, "coming home"; Sun leads, Moon supports | Friction between will and needs, though not necessarily failure; the opposition is a strong attraction (Arroyo) | Rank 1 contact |
| Sun–Mercury | Mental affinity; Mercury understands Sun's aims | Misunderstanding, nagging critique (SYNASTRY.docx) | |
| Sun–Venus | Affection, admiration, ease, aesthetic sharing | Indulgence, vanity clashes; the opposition still attracts (Arroyo) | |
| Sun–Mars | Mars energizes and initiates Sun | Mars irritates and provokes; competition (SYNASTRY.docx) | Sexual and competitive charge |
| Sun–Jupiter | Mutual encouragement, generosity, "lucky for each other"; good memories even after a split (SunJup) | Over-optimism, excess, patronizing | |
| Sun–Saturn | Structure, loyalty, durability (SYNASTRY.docx); binding mutual dependency (Greene SNL) | Saturn restricts and criticizes; Sun feels judged; staying together out of fear (SYNASTRY.docx); Arroyo's security/authority arc; Saturn living through the Sun (Greene SNL) | Key glue; Greene's candidate for the chief sign of an enduring tie (§8.3) |
| Sun–Uranus | Excitement, freedom, innovation | Erratic, sudden separations; Sun can't count on Uranus (Arroyo) | |
| Sun–Neptune | Idealization, spiritual or creative bond; the conjunction can be "mystical" (Arroyo) | Evasion, no straight answers, disillusion; the square is the most frustrating (Arroyo) | |
| Sun–Pluto | Empowerment, transformation | Power struggles, control of identity | |

### Moon pairs

| Pair | Soft / conjunction | Hard | Notes |
|---|---|---|---|
| Moon–Moon | Emotional rhythm in sync; "fundamental for living together" (SYNASTRY.docx) | Different emotional habits; the opposition can still attract and complete (Arroyo) | Even without an exact aspect, similar elements matter (SYNASTRY.docx) |
| Moon–Mercury | Talk about feelings flows | Feelings vs logic; Mercury dismisses feelings [gen] | |
| Moon–Venus | Tenderness, affection, domestic harmony | Mild; differing tastes; the opposition is still attractive (Arroyo) | Dorotheus Venus–Moon exchange (§9) |
| Moon–Mars | Arousal, protectiveness | The conjunction or hard aspects risk hurt feelings for the Moon person (SYNASTRY.docx); temper | |
| Moon–Jupiter | Generosity, emotional buoyancy, nurturing | Over-indulgence, smothering optimism | |
| Moon–Saturn | Steady loyalty, reliable care; frequent in enduring relationships (Greene SNL) | Coldness; the Moon feels burdened, criticized or unloved; Saturn feels responsible (SYNASTRY.docx; Burk); nagging over domestic habits (Greene SNL) | Glue with weight; colours home life (§8.3) |
| Moon–Uranus | Stimulation, freedom | Instability; the Moon person expects abandonment (Burk; Arroyo) | |
| Moon–Neptune | Empathy, psychic attunement | Confusion, rescuing, boundary loss (Burk) | |
| Moon–Pluto | Deep bonding | Possessiveness, emotional blackmail, guilt (SYNASTRY.docx) | |

### Mercury pairs

| Pair | Soft / conjunction | Hard | Notes |
|---|---|---|---|
| Mercury–Mercury | Easy understanding; shared reality (Burk) | Square: stimulating friction; quincunx: "next to impossible" mutual understanding (Burk) | |
| Mercury–Venus | Pleasant talk, compliments, shared taste | Superficial or flattering talk [gen] | |
| Mercury–Mars | Lively debate, decisiveness | Arguments, sharp tongue | Hayden: "how the other commands you" |
| Mercury–Jupiter | Broadening ideas, teaching | Exaggeration, preaching | |
| Mercury–Saturn | Serious, structured thinking; Saturn disciplines Mercury | Mercury feels criticized and doubts its own intelligence; strain on the nerves (Arroyo's worked example) | |
| Mercury–Uranus | Brilliant, surprising ideas | Nervous, erratic, interrupting | |
| Mercury–Neptune | Imagination, intuition | The Neptune person loses focus near Mercury; misunderstandings (Arroyo's anecdote) | |
| Mercury–Pluto | Probing, penetrating talk | Mind-control, interrogation | |

### Venus pairs

| Pair | Soft / conjunction | Hard | Notes |
|---|---|---|---|
| Venus–Venus | Shared tastes, mutual affection (Campion) | Differing values or tastes; antipathy | |
| Venus–Mars | Natural attraction, "made for each other" (Hayden, conjunction) | More heat, more friction: passion and anger (Burk; Hayden) | Rank 2 |
| Venus–Jupiter | Generosity, fun, indulgence | Overspending (Burk's reinforcement example) | |
| Venus–Saturn | Loyalty, faithfulness; Venus gives more (SYNASTRY.docx); non-physical "adoration" (Greene SNL) | Denial of pleasure; the opposition may block the relationship or pain Venus most (SYNASTRY.docx); jealousy; control through money (Greene SNL) | Money ties can outlast affection (§8.3) |
| Venus–Uranus | Exciting, unconventional love | Sudden breaks; Uranus falls in and out of love (SYNASTRY.docx) | |
| Venus–Neptune | Romantic idealism, tenderness | Illusion, disillusion (SYNASTRY.docx) | Arroyo's double Venus–Neptune case |
| Venus–Pluto | Profound bond, magnetism | Obsession, jealousy, compulsion (SYNASTRY.docx) | |

### Mars and slower pairs

| Pair | Soft / conjunction | Hard | Notes |
|---|---|---|---|
| Mars–Mars | Harmony in joint activities (Campion) | Antagonism, rivalry (Campion) | |
| Mars–Jupiter | Shared adventures, enthusiasm | Recklessness | |
| Mars–Saturn | Disciplined joint effort | Frustration; Saturn blocks Mars; resentment; feverish attraction then coldness (Greene SNL) | Hayden includes it with "malefic" pairs; red flag (§11) |
| Mars–Uranus | Excitement, innovation | Volatility, accidents of temper | |
| Mars–Neptune | Inspired action, spiritual or creative sex | The one problematic Neptune conjunction (Arroyo); deceit, undermining | |
| Mars–Pluto | Formidable team | Power and sexual struggles, coercion | |
| Jupiter–Saturn | Practical growth; teacher and student who swap roles (Greene SNL) | Expansion vs restriction; Saturn wants guarantees, Jupiter finds Saturn a bore (Greene SNL) | Rarely destructive (Greene) |
| Saturn–Saturn | Mutual respect, shared responsibility; "siblings in adversity" (SYNASTRY.docx) | Tests security and inferiority feelings; mutual scapegoating, more open friction in the squares and oppositions (Greene SNL) | Saturn returns: people born about 29 years apart (§2.2) |
| Saturn–Uranus/Neptune/Pluto | Structure for the outer planet's vision | Saturn turns critical and controlling; the outer-planet person rebels, evades or fights back (Greene OP; Greene SNL) | Not generational: Saturn moves fast enough to personalize it (§8.3) |
| Outer–outer | Generational; ignore unless reinforcing natal contacts (Burk; Campion) | | |

### Planets to angles

| Contact | Meaning |
|---|---|
| Sun/Moon ☌ Asc or Desc | Strong, often lasting bond; immediate recognition (Campion; Dorotheus) |
| Venus ☌ Asc | Physical attraction, liking at first sight |
| Mars ☌ Asc | Energizing or confrontational; sexual charge |
| Saturn ☌ Asc | Serious, responsible, sometimes inhibiting; authority |
| Planets ☌ MC | Influence on career and reputation; the planet person plays a Saturn-like formative role, helping or dominating my ambitions (Arroyo, §8.11); Saturn ☌ MC is a classic lasting-partnership contact (Campion); Moon ☌ MC: close, lasting tie in which one partner takes a maternal role (Campion's table; the OCR glyphs are garbled, so the planet attribution is probable, not certain) |
| Planets ☌ IC | Home, family, foundations; Moon ☌ IC: a firm emotional foundation (Campion's table, same OCR caveat) |

---

## 14. Common pitfalls
1. **Sun-sign matching as the verdict.** It is shallow (Burk; Campion).
2. **Counting trines as "good".** Easy contacts can bore people who are used to tension, and the hard contacts often hold relationships together (Burk; Arroyo).
3. **Reading outer-to-outer contacts between contemporaries.** They are generational noise.
4. **Over-reading overlays with uncertain birth times,** or reading outer-planet overlays between same-age people.
5. **Treating the Nodes, Vertex, Chiron or Lilith as decisive.** They are seasoning, and their contacts are common.
6. **Ignoring the natal charts.** Everything is filtered through each person's own needs and wounds (Hand; Burk; SYNASTRY.docx).
7. **Projection on the other person.** The outer-planet person is often unaware of their effect (Burk). Do not tell a client what the absent partner "really" thinks.
8. **Prediction creep.** "You will marry", "this will end": neither astrology nor these sources support it.
9. **Gendered rules** (Sun = husband, Moon = wife; "his Lilith"). These are traditional or pop conventions. Apply the planetary functions to whoever owns them, and say so when a source assumes gender.
10. **Mixing harmonic systems.** Hayden's 36 harmonic angle families use different names and windows; do not mix them into the standard aspect grid.

---

## 15. Source quality notes
- **`synastry_database.json`** (450 entries: 270 aspects, 120 overlays, 60 composite). It was **checked and not used**. It is AI-style templated text with no source attribution. It has visible errors: duplicated phrases ("Transcendent friction — Transcendent friction…"), nonsensical role reversals (Neptune–Pluto square: "the Pluto person experiences the Neptune person as dominating"), and generic "lasting bonds where both feel at ease" filler for Saturn–Pluto trine. It also gives every overlay the same "harmonious" tag. Do not quote it.
- **Hayden HBS** is a statistical-claims book built on 430 mostly personally known charts and a 36-harmonic angle system with asteroids (Hera, Eros, Bacchus). The author admits the sample is biased. Several findings contradict the mainstream (e.g. Jupiter overlays as overbearing). Use it for *nuance and counterpoint*, not as a baseline.
- **Burk ARH** is a practical modern counselling method (needs-based) and the strongest procedural source here. It is sceptical of composite and Davison charts.
- **Arroyo AKT** (Spanish edition of *Astrology, Karma & Transformation*) is the primary source for outer-planet ("karmic") inter-aspects.
- **Campion PA** gives a clear five-tier weighting; his orb table is an unreadable image in the OCR text.
- **SYNASTRY.docx** is a machine-translated (Spanish-origin) teaching handout with a sensible procedure and orbs. Its English is garbled in places.
- **Web/forum documents** (SynMerc, SynPluto, Nodes-Syn, Chiron-Syn, BML-docx, BML-Syn, MoonSN, SunJup) are popular-level. Their claims (e.g. "Chiron–Venus means you'll likely marry") are **unverified**.
- **Minor sources checked:** Teri King (*Love, Sex and Astrology*) is Sun-sign partnership profiles only. Phyllis Vega (*Erotic Astrology*) covers natal Sun/Mars and Moon/Venus combinations, not two-chart comparison. Richard Rudd's *Love* is a Gene Keys "Venus Sequence" text, not chart synastry, and was not used.
- **Lilly CA** marriage material is horary. **Ptolemy** Tetrabiblos IV.5 is not in the library; its marriage rule is known only through Houlding's quotation (Rec p.14, machine back-translated text). **Abu Ma'shar** (Persian Nativities IV, Dykes) has no chart-comparison rules beyond a glossary definition.
- **Greene SNL** (Saturn ch. 6) is the deepest single treatment of Saturn contacts. It is from 1976 and uses gendered framings (Sun = man's ego, woman's animus); keep the dynamics and drop the gender assumptions (§14.9).
- **Parker PA** (AR copy, pages cited as PDF pages; printed page ≈ PDF − 4) is a mainstream textbook; its orbs and crisis checklist are practical, not research-based.
- **Standley NSN**, **Rose WitS**, **NN-forum** and **SN-Syn** are popular-level. Their node and family-pattern claims are unverified; several (Standley's sign-only "drain", health claims; Rose's "never been wrong") were deliberately not adopted.
- **Obert LFS** is an exploratory study built largely on the author's own and celebrity charts; treat lot links as a promising check, not a rule.

---

## Sources

| Tag | Work | Local file (in `.cache/text/` unless noted) |
|---|---|---|
| Burk ARH | Kevin B. Burk, *Astrological Relationship Handbook* (Serendipity Press 2006) | `469771786-Astrological-Relationship-Handbook-Kevin-B-Burk-2006-Serendipity-Press(-compressed).txt` |
| Hayden HBS | *Hayden's Book of Synastry* (OCR) | `406773757-Hayden-s-Book-of-Synastry-…pdf_by_PaddleOCR-VL-1.5.txt` |
| Arroyo AKT | Stephen Arroyo, *Astrología, karma y transformación* (Spanish ed. of *Astrology, Karma & Transformation*), ch. on chart comparison | `477678638-Astrologia-karma-y-transformacion-Stephen-Arroyo.txt` |
| Campion PA | Nicholas Campion, *The Practical Astrologer*, ch.14 "Relationships and the Comparison of Charts" | `411954320-Nicholas-Campion-The-Practical-Astrologer.txt` |
| SYNASTRY.docx | Anonymous synastry handout | `746313037-SYNASTRY.txt` (orig. `astrology books/746313037-SYNASTRY.docx`) |
| Hand PiC | Robert Hand, *Planets in Composite* (1975) | `843287714-Planets-in-Composite-…pdf_by_PaddleOCR-VL-1.5.txt` |
| Greene CiL | Liz Greene, *Chiron in Love* | `713943437-Chiron-in-Love-…-Liz-Greene-Z-Library.txt` |
| CompCh | Anonymous blog series "Composite Charts" incl. "Soul Points in Synastry: Vertex vs Nodes" | `381207139-Composite-Charts.txt` |
| Dorotheus CA | Dorotheus of Sidon, *Carmen Astrologicum*, tr. B. Dykes (al-Tabari version), II.5, V | `757049812-Carmen-Astrologicum-The-Umar-Al-Tabari-Translation-…txt` |
| Lilly CA | William Lilly, *Christian Astrology* Bk II "Of Marriage" | `108678613-Christian-Astrology-Vol-1-William-Lilly.txt` |
| George AATP2 | Demetra George, *Ancient Astrology in Theory and Practice* vol. II, ch.70 (7th house) | `766087434-Ancient-Astrology-in-Theory-and-Practice-…Volume-II-….txt` |
| Nodes-Syn | "Nodes in Synastry" (web) | `423199486-Nodes-in-Synastry-astrology.txt` |
| Chiron-Syn | "Chiron in Synastry" (web) | `423199753-Chiron-in-Synastry-astrology.txt` |
| BML-docx | "Black Moon Lilith in Synastry" (docx; incl. forum excerpts) | `403463809-BLACK-MOON-LILITH-IN-SYNASTRY-docx.txt` |
| BML-Syn | "Black Moon Lilith in Synastry" (article) | `459001707-Black-Moon-Lilith-in-Synastry.txt` |
| MoonSN | advanced-astrology.com, "Moon Conjunct South Node Synastry and Natal" | `566185089-Advanced-Astrology-com-Moon-Conjunct-South-Node-….txt` |
| SunJup | "Synastry: Sun sextile Jupiter" | `408988784-Synastry-Sun-sextile-Jupiter.txt` |
| SynMerc / SynPluto | "Synastry Mercury / Pluto House Overlay" (web) | `423195183-…Mercury-House-Overlay….txt`, `423195520-…Pluto-House-Overlay….txt` |
| Greene SNL | Liz Greene, *Saturn: A New Look at an Old Devil* (Weiser 2011 reissue), ch. "Saturn in synastry" (PDF pages of the OCR text; printed ≈ PDF − 3) | `488023677-Liz-Greene-Robert-Hand-Saturn-A-New-Look-at-an-Old-Devil-…pdf.ocr.txt` |
| Greene OP | Liz Greene, *The Outer Planets and Their Cycles* (CRCS 1996), Lecture Six (book pages; PDF ≈ +8) | `570355823-Liz-Greene-The-Outer-Planets-and-Their-Cycles-….txt` |
| Parker PA | Julia & Derek Parker, *Parker's Astrology* (earlier DK ed.), "Chart Comparison", "Breakdown in Relationships", "The Subject Alone" (PDF pages) | `AR___OceanofPDF.com_Parkers_Astrology_-_Julia_Parker.txt` |
| George AAS | Demetra George, *Astrology and the Authentic Self* (2008), relationship chapter | `AR___OceanofPDF.com_Astrology_and_the_Authentic_Self_-_Demetra_George.txt` |
| Brennan Sect | Chris Brennan, "Sect in Astrology" lecture transcript (timestamps) | `900257692-Sect-in-Astrology-Chris-Brennan-Adriana.txt` |
| Obert LFS | Charles Obert, *The Lots of Fortune and Spirit: An Exploratory Study*, "Lots and Synastry", "Synastry – Charlie and Cindy" | `519065807-The-Lots-of-Fortune-and-Spirit-by-Charles-Obert.txt` |
| Goldsmith PoF | Barbara Goldsmith, *Where Is Your Part of Fortune?* | `673979051-Where-is-Your-Part-of-Fortune-Barbara-Goldsmith-….txt` |
| Greenbaum Eros | Dorian Greenbaum, "From Love to Desire: The Lot of Eros in Hellenistic Astrology" | `683082245-Lot-of-Eros-Greenbaum.pdf_by_PaddleOCR-VL-1.5.txt` |
| HZ Asp | Karen Hamaker-Zondag, *Aspects and Personality* (1990; printed page ≈ PDF − 3) | `522743162-Aspects-Book-Karen-Hamaker-Zondag-1990-Aspects-A.txt` |
| Tierney DAA | Bil Tierney, *Dynamics of Aspect Analysis*, ch.8 "The Yod" (printed page ≈ PDF − 3) | `805732331-Bil-Tierney-Dynamics-of-Aspect-Analysis.txt` |
| Tierney AAZ | Bil Tierney, *All Around the Zodiac* (tesseract OCR; one OCR page = two printed pages) | `_OceanofPDF.com_All_Around_The_Zodiac_-_Bil_Tierney.ocr.txt` |
| Hand Essays | Robert Hand, *Essays on Astrology* (1982), ch.12 (Vertex in tropical latitudes) | `863946927-Robert-Hand-Essays-on-Astrology-Schiffer-1982.txt` |
| Schulman JPF | Martin Schulman, *Karmic Astrology III: Joy and the Part of Fortune* | `AR___OceanofPDF.com_Joy_and_the_Part_of_Fortune_-_Martin_Schulman.txt` |
| Blaschke | Linda Anderson, report of Robert Blaschke's lecture "The Chiron Transit Cycle" | `322122696-Blaschke-Chiron-Cycle.txt` |
| Houlding Rec | Deborah Houlding, "Reception" (machine back-translated copy) | `925860701-Reception.txt` |
| Stellas HBA | Constance Stellas, *How to Be an Astrologer*, synastry chapter | `AR___OceanofPDF.com_How_to_Be_an_Astrologer_-_Constance_Stellas.txt` |
| Standley NSN | Loretta Standley, *Understanding and Using the North and South Node in Your Natal Chart* (popular) | `753964455-Understanding-Using-Your-North-South-Node.txt` |
| Rose WitS | Kate Rose, *Written in the Stars* (popular) | `AR___OceanofPDF.com_Written_in_the_Stars_The_Astrology_-_Kate_Rose.txt` |
| NN-forum | "North Node" forum/web compilation (quotes Jan Spiller) | `153755718-North-Node.txt` |
| SN-Syn | astrologyanonymous, "The South Node in Synastry" (blog) | `512851288-The-South-Node-In.txt` |
| (checked, not used) | `synastry_database.json`; Teri King *Love, Sex and Astrology*; Phyllis Vega *Erotic Astrology*; Richard Rudd *Love* | `astrology books/synastry_database.json`; `AR___OceanofPDF.com_Love_sex_and_astrology_-_Teri_king.txt`; `AR___OceanofPDF.com_Erotic_Astrology_-_Phyllis_Vega.txt`; `AR___OceanofPDF.com_Love_-_Richard_Rudd.txt` |
