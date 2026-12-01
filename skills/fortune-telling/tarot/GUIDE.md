# Tarot — method guide

> `tarot X …` below runs the tarot engine (`tarot`, see `../SKILL.md`); `tarot help` lists every
> command and flag. The references are in `references/`.

Tarot here is the 78-card Rider-Waite-Smith (RWS) deck read from Waite's 1910 *Pictorial Key* and ten later books in
the author's library, with the Marseille names and numbering as a variant. Paths in this file are relative to this folder
(`tarot/`):
- `engine/py/`: the draw engine (fair shuffle, spreads, number cards, the deck and spread tables): `tarot …`.
- `references/*.md`: card meanings, spreads and method, distilled from the library and cited inside each file.

---

## 1. When to use tarot

**Use it for** a question about a situation, a choice or a relationship ("what do I need to know about…", "how will
this job go", "should I…"), for advice, for reflection on a stage of life, for a card of the day, and for a yes/no
question asked carefully (§3). The books frame it as a mirror and guide that shows the most likely outcome of present
influences, not a fixed fate (Dean p.163; S-B pp.128–129; Pollack via Bookey pp.70–71; Wen via Bookey pp.9–12).

**Don't use it for** a birth chart, a person's lifelong nature or exact dates: those belong to Western astrology,
八字 or 紫微 (`../SKILL.md`). Tarot's own date-based cards (Dean's birth, day and year cards, §4) are numerology on
the trumps; offer them as a light extra, not as a chart. Tarot gives no ranking of days, so it does not feed
`best-time`.

**Alongside other methods:** for an event question ("will I get the job?") tarot can sit next to horary or 奇門; if
they disagree on something that matters, say so plainly (`../SKILL.md`, "Presenting the answer").

## 2. Workflow

1. **Intake** (§3): the question, rephrased; topic; spread; reversals on or off; who draws the cards.
2. **Draw** with the engine, or take the user's own cards as given (§4). Never invent a draw or "pick" cards yourself.
3. **Read** in the order of §5: the whole picture, then position by position, combinations, synthesis, advice.
4. **Answer** (§6): results first, in the user's language, with the reading-policy reminder.

## 3. Intake

1. **The question.** Rephrase it to an open, self-focused one about the asker: "Will he come back?" → "What do I need
   to know about my relationship with him now?"; "Will my business succeed?" → "What helps my business succeed this
   year?" (F-S pp.6–7, 56–58; Wells pp.159, 165–166; Dean p.16; Wen via Bookey pp.105–106). Keep a bare yes/no only
   when the user wants one; then make it precise and time-bound ("…within three months?", F-S pp.66–68). One question
   per spread (Gettings p.8; F-S p.61). If the user gives a time frame, fix it before drawing (Waite p.122).
2. **Topic** (love, work, money, health, family, study, travel, spiritual, general): it decides which book lines you
   use and which reminder you add.
3. **Spread** (`references/spreads.md` §1): `single` for a quick answer or a daily card; `three` for how a situation
   develops; `three-sao` for what to do; `celtic-cross` for a definite question in depth; `seven` for a general reading
   with time spans; `yes-no` for one yes/no question; `horseshoe` for a summary with the coming year; `star` for the
   inner picture; `astrological` for life areas; `year` for the months ahead; `tree-of-life` for spiritual or
   psychological depth; `relationship` for two people. Propose one; don't make the user choose from a list unless they
   want to.
4. **Reversals on or off.** Ask, or follow the user's habit. Default **off** (the engine's default; Gettings,
   Sharman-Burke and Poonam read upright only). With reversals on, see `references/method.md` §5.
5. **Who draws.** The engine draws by default. If the user has a physical deck, let them shuffle and draw and **accept
   their cards as given** (name, position, upright or reversed); pass them to the engine with `--cards` so the output
   carries positions and number cards. Ask only for what is missing. Don't redraw a card they dislike.
6. **Third parties.** Frame a question about someone else around the asker's own experience; no readings of another
   person's private matters (health, fidelity) without their consent (`../SKILL.md`; Wen via Bookey pp.108–110).

## 4. Commands

Engine: **being added; the lead will verify the exact flags.**

| Command | What it does |
|---|---|
| `tarot draw --spread <id> [--reversals] [--seed N] [--cards "…"]` | Fair shuffle and draw for a spread, or lay out the user's own cards with `--cards` in position order (e.g. `"the tower, 3 of cups R, queen of swords"`; R / rev / reversed after a name). `--seed` repeats a draw. Output: each position with its name and meaning, the card, orientation, Waite's keywords, and a summary (counts of majors, suits, ranks, reversals; majority and three-/four-of-a-kind flags; the quintessence, `method.md` §7.3). `yes-no` adds a `yesNo` field |
| `tarot spreads` | The spread ids with their positions (`references/spreads.md`) |
| `tarot card <name>` | One card's data: RWS and Marseille names, number, element, astrology, Hebrew letter, keywords |
| `tarot birth --date YYYY-MM-DD` | Dean's birth cards, single-digit and pairs methods (`method.md` §7.5) |
| `tarot day --date YYYY-MM-DD` | Dean's day card from the date's digits (`method.md` §7.4); draw one advice card beside it |
| `tarot year --date YYYY-MM-DD --year N` | Dean's tarotscope year cards for the year of life that starts on the birthday in N (`method.md` §7.6) |

Further flags seen in the engine's help (the lead confirms them): `--deck rws|marseille`, `--question "…"`,
`--significator <card>`, `--court-numbers auto|none|count` (quintessence), `--reversal-rate R`, `spread <id>` (one
spread), and `year … --age N` (Dean's age column).

Spread ids: `single`, `three`, `three-sao`, `celtic-cross`, `horseshoe`, `seven`, `yes-no`, `star`, `astrological`,
`year`, `tree-of-life`, `relationship`. Waite's 42-card and 35-card methods have no id; lay them by hand from
`references/spreads.md` §14–15.

## 5. Reading workflow

Work it out in technical terms; tell the user only the results (§6).

1. **Overall picture first** (Waite p.122; F-S p.14; Gettings p.133):
   - **Majority rules:** how many trumps (more than half = big, lasting forces, or a spiritual turn; F-S p.20, Poonam
     p.8, Wen via Bookey pp.80–82); which suit dominates (Dean p.115; Wen via Bookey p.252); repeated numbers and ranks
     (F-S's three-or-more rules, Waite's recurrence table; `method.md` §6); how many court cards.
   - **Quintessence:** the trump the card total reduces to, as the theme or advice of the reading (Dean pp.219–222;
     the engine computes it).
2. **Position by position:** each card through its position's meaning (`references/spreads.md`), its meaning in the
   books (`major-arcana.md`, `minor-arcana.md`, `court-cards.md`), orientation if reversals are on, and the topic.
   Adapt every meaning to the asker's situation and stage of life (Waite p.122; S-B p.128). For a court card decide
   person, side of the asker, or event (`court-cards.md` §2).
3. **Combinations:** the books' named pairs and groups (F-S's table, Waite's in-text pairings; `method.md` §10); cards
   that face each other or away (Gettings pp.14–15).
4. **Synthesis:** one story that holds the cards together (Pollack via Bookey p.87; S-B p.141). Where cards conflict,
   the trumps weigh more than the small cards (Waite p.123), and the outcome position more than the others (Waite
   p.119). Timing, if asked: the position spans and the suit rule (`method.md` §8).
5. **Advice:** what the asker can do, from the action, outcome and advice positions and the quintessence; a hard
   picture also shows "ways of action" to meet it (Gettings pp.130–131); never tell them what they must do (F-S p.8;
   S-B p.129).

**Which book first.** For the meaning of a card, lead with the common core (the *Up / Rev* line in each card entry),
colour it with the books that fit the question (Fenton-Smith and Dean for practical life; Sharman-Burke and Pollack for
inner and psychological readings; Waite for the traditional sense), and use Poonam's topic lines and YES/NO labels only
as one author's view.

## 6. Presenting the reading

- **Results first** (`../SKILL.md`, "Presenting the answer", mandatory): what the reading says about the question,
  what to expect, and what the person can do. Name the cards briefly ("the Tower in the outcome") if the user drew
  them or wants them; don't recite book citations, position numbers or card counts unless the user asks how you got
  there.
- **Shape:** a one-sentence answer → the story of the cards → advice → timing as a window if asked → a short closing.
- **Tendencies, not verdicts:** the outcome is the most likely one as things stand (Dean pp.163, 195; Pollack via
  Bookey p.168 "a trend, not a guarantee"). Give timing as a window and say it can change (Dean p.163).
- **Reading policy** (`../SKILL.md`, mandatory): every topic is answered from the cards and books at the books'
  confidence, and every reply ends with a short reference-only reminder.
  - **Death:** in these books Death is rarely a physical death (S-B pp.71–72 never; Noir p.40 "doesn't only symbolize
    actual death"; Waite p.86 the Ten of Swords "not especially a card of violent death"). Use **Fenton-Smith's rule**:
    a physical death is suggested only by **at least four** of Death, the Tower, Judgement, and the Ten, Six, Four or
    Three of Swords (p.77). Below that, read an ending or change.
  - **Health, illness, pregnancy, mental health:** report what the cards and books say (F-S's body correspondences,
    his pregnancy combination, Poonam's lines as hers), and add: consult a doctor. F-S himself tells clients to confirm
    anything about health with a qualified practitioner (p.57). Never advise delaying, stopping or replacing treatment;
    leave out the books' remedy and alternative-medicine lines (`method.md` §15).
  - **Legal and financial:** report the reading (F-S's legal and money combinations, Justice, Judgement); suggest a
    lawyer or financial adviser; F-S calls a reading on shares "only a broad indication" (p.214).
  - **Someone at risk:** the crisis rule in `../SKILL.md` comes first.
- **Hard cards:** don't soften what the cards say (Gettings pp.130–131), but give the constructive side the books give
  (Wen's reframes via Bookey pp.83–87, `method.md` §12) and what the person can do.
- **Language:** reply in the user's language; translate card names naturally (塔 for the Tower, 聖杯三 for the Three
  of Cups). The RWS names stay the reference.

## 7. Conventions chosen where the books disagree

| Point | Default | Alternatives (say so when it changes the answer) |
|---|---|---|
| Deck, numbering | RWS: Strength VIII, Justice XI | Marseille: Justice VIII, Strength XI, Juggler, Popess, Pope, House of God (Gettings; S-B) |
| Reversals | off; when on, the card's reversed keywords with Wen's WIND facets and Fenton-Smith's previous-card lesson as advice | Waite's mixed reversals; Wells' list; no reversals (Gettings, S-B) |
| Celtic Cross | Waite 1910 order and wording | Pollack's order (via Bookey), Dean's two layouts, S-B's, Gettings' majors-only horoscope cross |
| Timing by suit | Dean: Cups days, Wands weeks, Swords months, Pentacles years | Poonam: Swords days, Wands weeks, Cups months, Pentacles a year or more |
| Court ages | later convention: Pages young, Knights 20–30, Kings mature (F-S, Wells) | Waite's printed significator rule: Knight = man 40+, King = younger (p.118) |
| Court appearance | temperament, not colouring (Dean p.148; Wen) | Waite's fair-to-dark suit scheme (p.118), which his own card texts contradict |
| Court elements | Dean's Golden Dawn table: Page Earth, Knight Air, Queen Water, King Fire | Knight Fire / King Air; F-S's Page Air, Knight Fire, Queen Water, King Earth |
| Repeated numbers | F-S's three-or-more themes | Waite's 2/3/4 table; Regardie's 3/4 table via Dean |
| Yes/no | F-S: reversed answer or outcome card = no | Poonam's per-card labels as a second opinion |
| Day and birth cards | add every digit of the date (Dean's single-digit method) | Tarot School pairs method (Dean p.242) |
| Year cards | Dean's tarotscope by year of life (k = 1 from birth) | reading her "YOUR AGE" column as the age reached (one year later) |

## 8. Reference index

| File | Contents |
|---|---|
| `references/major-arcana.md` | The 22 trumps: RWS and Marseille names, the 8/11 swap, correspondence table (signs, planets, Hebrew letters, number groups, dates), structure of the trumps, each card upright and reversed by book, disagreements |
| `references/minor-arcana.md` | The four suits (elements, domains, timing units, seasons), the numbers Ace–Ten across the books, the 40 pips upright and reversed by book, gaps (no decans, no elemental dignities) |
| `references/court-cards.md` | Ranks; person, aspect or event; ages (Waite's Knight/King reversal), appearance, gender, occupations; elements and signs by scheme; reversed courts; the 16 cards by book |
| `references/spreads.md` | Every spread id with positions and source: `single`, `three`, `three-sao`, `celtic-cross` (Waite 1910 and variants), `horseshoe`, `seven`, `yes-no`, `star`, `astrological`, `year`, `tree-of-life`, `relationship`; Waite's 42- and 35-card methods; other layouts |
| `references/method.md` | Question wording, shuffling and cutting (Wen's First Operation), significators, reversals by school, majority and number rules, Dean's number algorithms (reduction, quintessence, day, birth and year cards), timing, yes/no, combinations, synthesis, hard cards and sensitive topics, ethics, history, gaps and exclusions |

**Going back to the books.** The references cite their books by author and page; the books themselves are not part of
this skill. Paraphrase; only Waite (1910, public domain) may be quoted at length.

## 9. Pitfalls

- **Numbering:** Strength and Justice swap between RWS and Marseille; identify cards by name. Waite's Fool sits between
  XX and XXI but is "an unnumbered card" (p.49).
- **Celtic Cross positions differ by book:** Waite's 3 is the crown (aim) and 4 the foundation; Pollack's 3 is the
  basis and 5 the possible outcome. Map by meaning.
- **Waite's divinatory list is not his conviction:** he calls it "the story of a prolonged impertinence" (p.111), and
  some upright meanings run against modern ones (the Star "loss, theft"; the Hermit "treason"). Use it as the old
  layer, attributed.
- **Pollack and Wen are Bookey summaries:** say "via a summary"; never quote them as the authors' words.
- **Poonam's lines are one author's:** promissory health and money claims ("new treatment will work", "like a lottery
  card") are hers and need the reminder; her alternative-medicine suggestions are left out.
- **No elemental dignities, no Golden Dawn decans** in the library: don't improvise them.
- **Don't redraw** because a card looks bad, and don't read the same question again and again (Wen via Bookey
  pp.90–93); offer a broader follow-up question instead (F-S, after a "no").
- **Excluded practices:** spells, rituals, crystals and gemstones, mantras, chakra and "psychic protection" routines
  from Noir, Ashplant and Poonam are never suggested as fixes (`method.md` §15).

---

## Sources

| Tag | Book | Library file (`.cache/text/tarot/`) |
|---|---|---|
| Waite | A. E. Waite, *The Pictorial Key to the Tarot* (1910), public domain | `1056003330-The-Pictorial-Key-to-the-Tarot-a-e-Waite-1792.txt` |
| F-S | Paul Fenton-Smith, *Mastering the Tarot: A guide to advanced Tarot reading and practice* (2000) | `38778863-Mastering-the-Tarot.md.txt` |
| S-B | Juliet Sharman-Burke, *Mastering the Tarot: An Advanced Personal Teaching Guide* (2000) | `894172572-Mastering-the-Tarot-an-Advanced-Personal-Teaching-Guide-…-St-Martin-s.txt` |
| Dean | Liz Dean, *Tarot by Numbers* (2022) | `874296975-Tarot-by-Numbers-by-Liz-Dean.txt` |
| Gettings | Fred Gettings, *Tarot: How to Read the Future* (1993; 1973) | `889993020-Tarot-How-to-Read-the-Future-Gettings-Fred-…-7fca820d7b59fd409eb0680d297316e.md.txt` |
| Noir | Fortuna Noir, *Tarot Magic* (2024) | `879373105-Tarot-Magic-by-Fortuna-Noir.txt` |
| Poonam | Dr. Poonam, *Accurate Tarot Solutions* (2023) | `915644282-Accurate-Tarot-Solutions.txt` |
| Wells | Karen E. Wells, *The Complete Guide To Mastering Tarot Cards Diploma Course* (2019) | `900519022-The-Complete-Guide-to-Mastering-Tarot-Cards-Diploma-Course-…-for-Yours.txt` |
| Ashplant | Trudy J. Ashplant, *Tarot Advanced Handbook* (2014) | `885125726-TAROT-Advanced-Handbook.txt` |
| Pollack | Rachel Pollack, *Seventy-Eight Degrees of Wisdom*, via the Bookey summary | `902521110-Seventy-Eight-Degrees-of-Wisdom-PDF.txt` |
| Wen | Benebell Wen, *Holistic Tarot*, via the Bookey summary | `890851523-Holistic-Tarot-PDF.md.txt` |
