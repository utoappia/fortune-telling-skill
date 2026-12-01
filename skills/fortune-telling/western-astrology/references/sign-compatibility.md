# Sign Compatibility — "Are Leo and Scorpio compatible?"

> **Use this file when** someone asks about compatibility and knows only **Sun signs** ("I'm a Leo, he's a
> Scorpio"), or a few signs (Moon, Venus, Mars, rising) without full birth data. It gives the sign-to-sign relationship
> by distance, what the library's books say about each, a 12×12 lookup, the known disagreements, and a short script.
> **Always** pair the answer with the framing rule in §1 and offer the full route (`synastry.md`) when birth data is
> available. Tropical zodiac only. Vedic matching systems are out of scope (`synastry.md` header).

## Contents
1. The framing rule: Sun-sign matching is shallow
2. How to answer (script)
3. The seven sign relationships, by distance
4. Elements, modalities and traditional sign sympathies
5. 12×12 lookup grid (relationship type + Woolfolk's verdict)
6. Worked example: Leo and Scorpio
7. When more signs are known (Moon, Venus, Mars, rising)
8. The full route
9. Pitfalls
10. Sources

---

## 1. The framing rule: Sun-sign matching is shallow

Every source in the library that discusses Sun-sign compatibility says it is a partial picture. Say so in every
answer, in one plain sentence, before or after the sign lore.

| Source | What it says |
|---|---|
| **Burk** | The most common "myth of compatibility" is comparing Sun signs ("If you're a Leo, you should be looking for Libra or Aries partners… stay away from Scorpios and Aquarians"); it is "exactly as useful and as accurate as evaluating compatibility based on hair color". The Sun matters, but it is "neither the most important nor the most significant element". No chart shows how long a relationship will last (Burk ARH ch.11, printed pp.192–193) |
| **Campion** | At its simplest, Sun-sign comparison "offers remarkably deep insights into the mysterious sources of attraction", but "an emphasis on compatibility of Sun signs often conceals the full picture as most lasting partnerships… are based on a variety of inter-chart aspects"; his own example couple has Suns in a weak combination yet close Sun, Moon and angle conjunctions (Campion PA ch.14) |
| **Stellas** | Sun-sign columns and beginner books "reduce a subtle and complex set of factors to 'Aries doesn't get along with Taurus'"; compare the Sun, Moon, Mercury, Venus and Mars instead (Stellas HBA ch.6, pp.154–177) |
| **Woolfolk** (who prints all 144 pairings) | The pairings are "painted in broad strokes, and should not seriously affect a decision about whom to make love with, whom to marry, or even whom to have dinner with"; "you can never judge a person entirely on his or her Sun sign" (Woolfolk OAB "The Sun Signs in Love", pp.71–144) |
| **Edington** | "There are not any 'good' or 'bad' pairings"; a combination advised against in many books "may actually work because of Venus and Mars connections" (Edington CGA ch.12) |
| **Arroyo** (via Burk) | Compares the **Sun, Moon and Ascendant** together by element, not the Sun alone (Burk ARH ch.11) |

Also remember Burk's broader point: hard contacts often give a relationship staying power, and "trines are lazy"
(`synastry.md` §1, §14).

## 2. How to answer (script)

1. **Answer the question asked, briefly.** Name the relationship between the two signs (§3: e.g. "Leo and Scorpio
   are square: both fixed signs, fire and water"). Give what the books say, attributed, including any disagreement
   (§5–§6). Two to five sentences.
2. **Frame it.** "Sun signs describe one layer of each person; books from Burk to Campion agree that real
   compatibility shows in the whole charts."
3. **Offer the next layer.** "If you know your Moon, Venus, Mars or rising signs (or birth dates), I can compare
   those" (§7). With birth dates only, run `astro chart --date … --time-unknown --tz … --lat … --lon …` for
   each person to get their Moon, Venus and Mars signs (check `timeUnknown` for a Moon that changes sign that day).
4. **Offer the full route.** "With birth dates, times and places for both of you (and the other person's
   agreement), I can do a full synastry reading" (§8).
5. **Never** give a pass/fail verdict, a percentage score, or advice to leave or stay. End with the reference-only
   reminder.

> Example: "Leo and Scorpio are square to each other — both fixed signs, one fire and one water — and the popular
> books disagree about them: Woolfolk and Teri King see a passionate but stormy match, while Edington says it
> 'often works well even though it's very intense'. Sun signs are only one layer, though; Burk compares judging by
> Sun sign to judging by hair colour. If you know your Moon or Venus signs I can compare those, and with birth
> details for both of you I can do a full chart comparison. (For reflection only — it can't decide a relationship
> for you.)"

## 3. The seven sign relationships, by distance

Count signs from one to the other (Aries = 1 … Pisces = 12). Distance 0 = same sign; 1 or 11 = adjacent; 2 or 10 =
sextile; 3 or 9 = square; 4 or 8 = trine; 5 or 7 = quincunx; 6 = opposite. Sign-level "aspects" are whole-sign
relationships, not exact aspects (Herring EA pp.362–363: whole-sign aspects are background agreement or tension;
Stellas HBA ch.2).

| Relation | Shared | Burk / Arroyo (ARH ch.11) | Campion (PA ch.14) | Stellas (HBA ch.2, ch.6) |
|---|---|---|---|---|
| **Same sign** (☌) | everything | Neutral. Common ground, but no "recharge": both need the same fuel; "faced with ourselves" | Immediate rapport and mutual admiration, **but** "not an indication of a long-term relationship": no stimulation or balance; weaknesses emphasised | — |
| **Adjacent** (⚺, semi-sextile) | nothing | Weak "but potentially positive" (one sign evolves into the next); his table lists it under **least compatible** | **Often very close**: "each provides something the other needs", with mutual fascination — or "complete antipathy" | — |
| **Sextile** (⚹, two apart) | polarity (Fire–Air or Earth–Water) | Most compatible group, after trines: pleasant, less energising | "Good friendships", but differences "may work against long-term relationships"; alternate signs = easy, friendly, mild disagreements, less long-term commitment | Compatible elements; a milder aspect |
| **Square** (□, three apart) | modality | Friction: "exciting and draining"; too many without harmonious links leads to burnout | "Extremely stimulating", good for deep friendship, but different attitudes "bring disagreement in close partnerships" | Same mode, incompatible elements: "they speak a different language"; uncomfortable but powerful ("fire produces steam") |
| **Trine** (△, four apart) | element | **Best**: the two "recharge" each other | **"Most favoured of all"**: enough similarity for understanding, enough difference for interest; "the best combination for compatibility in friendships and close partnerships of all kinds" | Most flowing; too many can make people complacent |
| **Quincunx** (⚻, five apart) | nothing | **Least compatible**: no common ground by element, mode or polarity | "Similar to adjacent signs" | — |
| **Opposite** (☍) | modality and polarity | Neutral/balancing: projection; "opposites attract"; easy or stressful depending on the people | **Often very close** and deeply attracted, each balancing the other; in long relationships attraction "often gives way to irritation" | "Opposites attract"; complementary elements, a seesaw |

**The documented disagreement** (also flagged in `synastry.md` §5.1): Campion rates **adjacent and opposite** Suns
as often very close and **same-sign** Suns as rarely long-term; Burk treats same sign and opposition as neutral and
puts adjacent signs with the least compatible. Both agree that trines are best and that the Sun alone is shallow.
Woolfolk's 144 pairings side with Burk on adjacent signs (§5).

## 4. Elements, modalities and traditional sign sympathies

- **Element pairs** (Fire–Fire, Fire–Earth … Water–Water: gifts and risks) are tabulated in `synastry.md` §5.2
  (Campion PA; SYNASTRY.docx; Tierney AAZ). Use that table for the *flavour* of a pair; do not repeat it here.
- **Day and night groups** (Edington CGA ch.12): fire and air ("day energies") understand each other: lively,
  sociable, adventurous, with practicality and emotional connection as the roadblocks; earth and water ("night
  energies") are "more compatible in general": stable, productive, bonded, with too little excitement as the
  roadblock. This is Burk's same-polarity rule (sextiles and trines) in other words.
- **Modality pairs** (cardinal + cardinal both lead; fixed + fixed loyal but deadlocked; mutable + mutable adaptable
  but drifting) are general practice with no local source tabulating them (`synastry.md` §5.3). Squares and
  oppositions are always same-modality pairs (Stellas HBA ch.2; Campion PA ch.8).
- **Traditional sympathies between signs that are otherwise "averse"** [Trad] (`signs.md` §5): antiscia (e.g.
  Gemini–Cancer, Taurus–Leo), contra-antiscia / equal ascension (e.g. **Leo–Scorpio**, Aries–Pisces, Virgo–Libra),
  and signs sharing a ruler (Aries–Scorpio, Taurus–Libra, Capricorn–Aquarius). These mitigate the "no relationship"
  of adjacent and quincunx signs (George AATP1 ch.53). Ancient authors used them for planets, not Sun-sign
  compatibility; the one ancient relationship rule built on them is the **Lot of Eros** in signs of equal ascension
  (Greenbaum, `synastry.md` §9), which needs birth times. Mention as a secondary link only.

## 5. 12×12 lookup grid

Each cell gives the **relationship** (☌ same, ⚺ adjacent, ⚹ sextile, □ square, △ trine, ⚻ quincunx, ☍ opposite) and
**Woolfolk's verdict** on the pair, written in the row sign's chapter ("Aries and Taurus" is in the Aries chapter).
**The +/±/− coding is this file's summary of her closing sentence** [synthesis], not her notation: + = she is
clearly favourable ("the signals are definitely go", "a grand mating"); ± = mixed or conditional ("marvelous affair;
poor marriage", "grand lovers and interesting rivals"); − = unfavourable ("they end up making war, not love").
Woolfolk writes in a 1980s heterosexual, sometimes explicit register; paraphrase, and do not quote her sex lines.

| Row writes about → | Ari | Tau | Gem | Can | Leo | Vir | Lib | Sco | Sag | Cap | Aqu | Pis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Ari** | ☌± | ⚺± | ⚹+ | □− | △+ | ⚻− | ☍± | ⚻− | △+ | □± | ⚹+ | ⚺+ |
| **Tau** | ⚺± | ☌± | ⚺− | ⚹+ | □− | △+ | ⚻− | ☍− | ⚻± | △+ | □− | ⚹+ |
| **Gem** | ⚹+ | ⚺− | ☌± | ⚺− | ⚹+ | □− | △+ | ⚻− | ☍− | ⚻± | △+ | □− |
| **Can** | □− | ⚹+ | ⚺− | ☌− | ⚺+ | ⚹+ | □− | △+ | ⚻− | ☍− | ⚻− | △+ |
| **Leo** | △+ | □− | ⚹± | ⚺± | ☌± | ⚺− | ⚹+ | □− | △+ | ⚻− | ☍− | ⚻− |
| **Vir** | ⚻− | △+ | □− | ⚹+ | ⚺− | ☌+ | ⚺− | ⚹+ | □− | △+ | ⚻− | ☍− |
| **Lib** | ☍± | ⚻− | △+ | □− | ⚹+ | ⚺− | ☌± | ⚺− | ⚹+ | □− | △+ | ⚻− |
| **Sco** | ⚻− | ☍− | ⚻− | △+ | □− | ⚹+ | ⚺− | ☌− | ⚺− | ⚹+ | □− | △+ |
| **Sag** | △+ | ⚻− | ☍− | ⚻− | △+ | □− | ⚹+ | ⚺− | ☌− | ⚺− | ⚹+ | □− |
| **Cap** | □− | △+ | ⚻− | ☍− | ⚻− | △+ | □− | ⚹+ | ⚺− | ☌± | ⚺− | ⚹+ |
| **Aqu** | ⚹+ | □− | △+ | ⚻− | ☍− | ⚻− | △± | □− | ⚹+ | ⚺− | ☌+ | ⚺− |
| **Pis** | ⚺+ | ⚹+ | □− | △+ | ⚻− | ☍− | ⚻± | △+ | □− | ⚹+ | ⚺− | ☌− |

**What the grid shows** (tally of the 144 cells, this file's count): trines 23 favourable of 24; **sextiles 23 of
24 favourable** (as good as trines); squares 23 of 24 unfavourable; quincunxes 21 unfavourable, 3 mixed; adjacent
signs 18 unfavourable, 3 mixed, 3 favourable; opposites 10 unfavourable, 2 mixed (Aries–Libra); same sign mostly
mixed. So Woolfolk's prose follows the element/polarity logic of Burk and Arroyo closely, and **does not** support
Campion's warmth toward adjacent and opposite Suns. Seven pairs read differently from the two sides (e.g. Aries
writes Aries–Capricorn as better "for the long haul than the short", Capricorn writes it as "better suited to an
arena"); give both when asked.

**Other per-pair sources in the library:**
- **Teri King**, *Love, Sex and Astrology*: a partnership profile for every pairing, written separately for a woman
  of each sign with a man of each sign, plus per-sign "tables of attractions" (sex, love, marriage, business,
  friendship). The tables' symbols are unreadable in the OCR text; use only the prose, attributed, and note the
  dated gender roles (King LSA, each sign chapter).
- **Edington**, *The Complete Guide to Astrology* ch.12: one or two sentences per pairing, all framed as workable
  with effort.
- **Wells**, *It's All About Astrology*: **Moon-sign** pairings per sign (e.g. an Aries Moon pairs best with air
  Moons, least with water Moons, "explosive" with fire Moons; earth Moons depend on Venus and Mars) (Wells IAAA,
  Aries chapter, Moon section). Use in §7, not for Suns.
- Burk ARH Table 6 lists each sign's trine, sextile, opposite, square, adjacent and quincunx signs — the same
  relationships as the grid's symbols (Burk ARH ch.11).
- **Not in the library:** Linda Goodman's *Sun Signs* / *Love Signs*. Do not quote her from memory.

## 6. Worked example: Leo and Scorpio

| Source | Says |
|---|---|
| Relationship | Square (□): both **fixed**, fire and water; no shared element or polarity |
| Burk / Arroyo | Square = friction, "exciting and draining" (ARH ch.11) |
| Campion | Square: stimulating, good for friendship, disagreement in close partnership (PA ch.14) |
| Stellas | Fixed square: "great energy" with challenges around power (HBA ch.2) |
| Woolfolk | Leo chapter: immediate fascination, but Scorpio's jealousy and possessiveness and Leo's need for an audience clash; "Sex isn't everything." Scorpio chapter: both "on a very short fuse" (OAB pp.71–144) |
| Teri King | Leo woman with Scorpio man: "A very stormy relationship"; Scorpio woman with Leo man: both want to lead, "lengthy relationships with this combination of characters are uncommon" (King LSA pp.73, 129–130) |
| Edington | "Two stubborn and powerful signs who both enjoy a good dramatic fight and are both loyal. Surprisingly, this often works well even though it's very intense"; Scorpio side: passionate and dramatic, hard to talk without clashing, but both enjoy the intensity (CGA ch.12) |
| Traditional sympathy | Leo and Scorpio are **contra-antiscial** (equal ascension); George reads such pairs as a mitigated, "reluctant" connection (`signs.md` §5) |
| Reading | The books agree on **intensity and power struggles**; they **disagree on staying power** (King and Woolfolk doubtful, Edington positive). Burk's rule: hard contacts can be what holds a couple together. Offer Moon/Venus comparison and full synastry. |

## 7. When more signs are known

Ask for whatever the user knows; with birth dates only, the engine gives Venus, Mars, Mercury and (usually) the Moon
signs (`chart --time-unknown`; the rising sign needs a birth time).

1. **Arroyo/Burk element check across the "big" points.** Compare the signs of **Sun, Moon and Ascendant** (Burk adds
   **Venus** and the **Vertex**) between the two people. Any same-element link (different signs) recharges; same
   polarity is pleasant; squares excite and drain; quincunxes have nothing in common. The links need not be Sun to
   Sun (`synastry.md` §5.1; Burk ARH ch.11).
2. **Needs-matching** (Burk): Moon element = how each needs to feel safe; Venus element = how each needs to feel
   valued. A shared element between any Moon and any Venus across the two people means those needs are met naturally
   (`synastry.md` §6).
3. **Stellas' worksheet:** list the elements of Sun, Moon, Mercury, Venus and Mars for each person side by side;
   compatible elements across a row show sympathy in that department; Suns in harmony but Moons not = similar
   personalities, different emotional needs. Mercury in the same element = "the same language"; Mercury in fire vs
   earth is "possibly the toughest" combination; Mercury in air vs water is easier than it looks (Stellas HBA ch.6).
   Mars in incompatible elements: fights resolve only if each honours the other's way (fire forgets quickly, water
   holds on, air argues and moves on, earth gets practical) (Stellas HBA ch.6).
4. **Moon in the partner's Sun sign** = "a wonderful augury", "a deep understanding of the other" (Woolfolk OAB,
   synastry chapter; her Moon chapter states it as a woman's Moon in a man's Sun sign — apply it either way).
5. **[Trad] Dorotheus' sign-level rules** (Carmen II.5, 13–16, p.131): partners suit each other when one person's
   **Venus is in the sign of the other's Moon and vice versa** (stronger if their Moons trine), or when one person's
   Sun or Moon is in the other's **rising or Midheaven sign** (needs birth times). Ptolemy (via Houlding): the lights
   of the two charts in trine or sextile (`synastry.md` §9).
6. **Mars and Venus signs** for attraction and desire (Wells IAAA introduction: romantic and sexual compatibility can
   differ; Edington CGA ch.12).
7. **Rising signs** (with times): Descendant-sign attraction patterns in `synastry.md` §2.1 (Burk ARH pp.168–175).

Report each link with its source; do not add them into a score (`synastry.md` §12.2).

## 8. The full route

With dates, times and places for both people (and the other person's agreement, `consultation-ethics.md` §1 rule
5): `astro synastry --date … --time … --tz … --lat … --lon … --b-date … --b-time … --b-tz … --b-lat …
--b-lon …` (outputs `interAspects`, `overlays`, `balance` = element and modality counts per person, `sunMoon`,
`vertexContacts`, `tallies`; the engine deliberately gives no single compatibility score). Then follow
`synastry.md` §2 (workflow) and optionally `composite.md`. For "what kind of partner suits me" with only one chart,
use `partner-description.md`; for "when", `relationship-timing.md`.

## 9. Pitfalls

- **A Sun-sign verdict presented as compatibility.** Always add the §1 framing and offer §7–§8.
- **Pass/fail or percentages.** No source supports them (Burk; `synastry.md` §12).
- **Treating squares as doom or trines as destiny.** Burk: long-term couples almost always share a hard Saturn
  contact; easy-only charts can bore people (`synastry.md` §1).
- **Forgetting cusps.** Someone born near a sign change may not be the sign they think; check with `chart`
  (`popular-questions.md`, "born on the cusp").
- **Quoting Woolfolk or King's gender scripts** ("a strong masculine type is needed") as advice. Keep the trait
  contrast, drop the gender roles; apply to any couple.
- **Unreadable sources:** Teri King's attraction tables are OCR-garbled; do not reconstruct them.
- **Quoting books not in the library** (e.g. Linda Goodman) from memory.
- **Third-party detail:** keep comments about the other person's sign general; no claims about what they feel or
  will do (`synastry.md` §1).

## 10. Sources

| Shorthand | Work (sections used) | Local file (`.cache/text/`) |
|---|---|---|
| Burk ARH | Kevin B. Burk, *Astrological Relationship Handbook* (2006), ch.11 "Evaluating Compatibility": the myth of compatibility, Arroyo's elemental method, Tables 5–6 (printed pp.192–196); Asc/Dsc pp.168–175 (PDF) | `469771786-Astrological-Relationship-Handbook-Kevin-B-Burk-2006-Serendipity-Press-compressed.txt` |
| Campion PA | Nicholas Campion, *The Practical Astrologer* (1987), ch.8 (aspects and the sign relationships behind them), ch.14 "Relationships and the Comparison of Charts" (Sun-sign combinations table) | `411954320-Nicholas-Campion-The-Practical-Astrologer.txt` |
| Stellas HBA | Constance Stellas, *How to Be an Astrologer*, ch.2 (aspects by sign), ch.6 "Assessing Compatibility Between Charts" (PDF pp.154–177) | `AR___OceanofPDF.com_How_to_Be_an_Astrologer_-_Constance_Stellas.txt` |
| Woolfolk OAB | Joanna Martine Woolfolk, *The Only Astrology Book You'll Ever Need* (rev. ed.), "The Sun Signs in Love" (book pp.71–144; "Amorous Combinations" for all 144 pairs), Moon-sign and synastry chapters | `Woolfolk, Joanna Martine - The Only Astrology Book You'll Ever Need.txt` |
| King LSA | Teri King, *Love, Sex and Astrology* (c.1970s), sign chapters (Leo–Scorpio pp.73, 129–130) | `AR___OceanofPDF.com_Love_sex_and_astrology_-_Teri_king.txt` |
| Edington CGA | Louise Edington, *The Complete Guide to Astrology*, ch.12 "Love According to the Zodiac" (PDF pp.141–161) | `The Complete Guide to Astrology Understanding Yourself, Your Signs, and Your Birth Chart.txt` |
| Wells IAAA | Nicole Wells, *It's All About Astrology*: introduction; Moon-sign compatibility in each sign chapter | `AR___OceanofPDF.com_Its_All_About_Astrology_-_Nicole_Wells.txt` |
| Herring EA | Amy Herring, *Essential Astrology*, ch.18 tips (whole-sign aspects, pp.362–363) | `AR___OceanofPDF.com_Essential_Astrology_-_Amy_Herring.txt` |
| Dorotheus II.5 | Dorotheus, *Carmen Astrologicum*, tr. Dykes, II.5, 13–16 "[Synastry]" (p.131) | `757049812-Carmen-Astrologicum-The-Umar-Al-Tabari-Translation-Dorotheus-Of-Sidon-Umar-Al-Tabari-Z-Library.txt` |
| George AATP1 | Demetra George, *Ancient Astrology* vol. I, ch.53 (sign sympathies) | via `signs.md` §5 |
| Others via links | Arroyo AKT, SYNASTRY.docx, Tierney AAZ, Greenbaum Eros, Houlding Rec | `synastry.md` §5, §9 |

**Gaps:** no Linda Goodman, Liz Greene *Star Signs for Lovers*, or other dedicated Sun-sign love book beyond Woolfolk,
King and Edington. Teri King's attraction tables are unreadable. No library source tabulates modality pairs.
