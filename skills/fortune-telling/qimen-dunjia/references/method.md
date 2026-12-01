# Qi Men Dun Jia — Reading Method (占斷)

> **Use this file when** you have a 時家奇門 chart from the engine's `qimen` command and must answer a concrete
> question ("Will I get the job?", "Which direction should I look for my keys?", "When will the deal close?").
> It covers when to cast, choosing 用神 (significators), strength (旺衰), the four "harms" (空亡/入墓/擊刑/門迫),
> 值符/值使, 主客 (host/guest), timing (應期), direction choice, a step-by-step checklist, a worked book example,
> and how 陰盤 (Daoist "yin-plate") practice reads differently from classical 陽盤.
> Topic recipes are in `topics.md`; choosing good hours and directions is in `timing-selection.md`; symbol
> meanings in `symbols.md`; 格局/十干克應 definitions in `patterns.md`; chart construction in `paipan-rules.md`;
> birth-time (終身) charts, 行年 and yearly (年運) charts in `life-and-annual.md`.

## Contents
1. Ground rules and scope
2. When and how to cast (起局), incl. remote questions and asking for someone else
3. The 用神 system — who and what each symbol stands for
4. Reading one palace "vertically" (竖看): 天時·地利·人和·神助
5. Strength: 旺相休囚死 for 門/宮/干, and the special 九星 rule
6. Gate–palace relations (門迫, 門制, 和, 義) and 入墓 of gates
7. The four harms and other modifiers: 空亡, 馬星, 入墓, 擊刑, 伏吟/反吟, 庚
8. 值符 and 值使
9. Reading "horizontally" (横看): palace-to-palace 生克
10. Inner/outer plate: distance and speed (內外盤)
11. 主客 — host and guest
12. 應期 — timing rules
13. Direction (方位) for action
14. Step-by-step judgment checklist
15. Worked example (張志春 神奇之門)
16. 陰盤 vs 陽盤 reading (incl. 李聖湘's 平台宮 procedure)
17. Variant and disagreement register
18. Pitfalls and why readings miss
19. 法竅 飛盤 and 年/月/日家 boards
20. Sources

---

## 1. Ground rules and scope

- **Root principle.** Every judgment reduces to 陰陽五行 生克制化 between the symbols that stand for the asker,
  the matter, and the other parties — the same logic as 六爻 or 四柱 (張志春 神奇之門; 唐頤 吉凶占斷).
- **Many symbols, one question.** All ~64 symbols (10 干, 8 門, 9 星, 8 神, 9 宮/8 卦, 12 支) can serve as 用神,
  each is polysemous (開門 = job / employer / shop counter / judge, depending on topic), and a matter usually has
  several 用神 at once. When most layers agree, confidence is higher; when they conflict, say so (張志春 開悟之門).
- **Hierarchy by domain** (張志春; 李聖湘 陰盤; 唐頤 吉凶占斷): weather/heaven questions → read 九星 first;
  human affairs → 八門 first; land/place/direction → 九宮 first; relatives → 年月日時 干 first.
  The canon puts it as: 天盤 = 九星 (heaven), 人盤 = 八門 (people), 地盤 = 九宮 (earth); "big matters look at the
  stars", travel/avoidance looks at the gates, building/burial/moving looks at the palaces (秘笈, via 張志春).
- **Relativity of 吉凶.** 張志春 devotes a section to warning that beginners over-weight 凶格 (there are far more
  named bad patterns than good), that most outcomes are mixed, and that human effort (盡人事) can turn results.
  唐頤 吉凶占斷 closes its topic chapter saying 奇門 is "only a reference" and real decisions follow real
  circumstances. Carry this tone into every reading.
- **Grave topics are read like any other** (skill reading policy, `../../SKILL.md`). Illness outcomes, pregnancy,
  lifespan, death timing, sentencing and detention have their own classical recipes (`topics.md` §4, §6.3;
  `life-and-annual.md`). Use them, name the book and rule, keep the book's confidence, and end with the
  reference-only reminder (plus "see a doctor" / "see a lawyer"). Never advise delaying or refusing treatment.
- **Reliability.** The board is deterministic; interpretation is not. Compose readings from traceable signals
  ("值使 杜門 is in a void palace") rather than a single verdict score (user's `docs/interpretation.md`).

## 2. When and how to cast (起局)

### 2.1 Which moment
| Situation | Cast for | 用神 anchor | Source |
|---|---|---|---|
| Ordinary question, asked in person or by phone/message | the moment the question is put to you (問事時間 / 接電話時間) | 日干 = asker, 時干 = matter | 張志春 (dozens of cases "按打電話時間起局") |
| You read a news item and want to forecast it | the moment you read/watch it | 用神 by topic (e.g. 開門 + candidates' 年命) | 張志春 開悟 (US-election, Olympic bids) |
| A missing person / theft / incident with a known time | the **event** time (走失時間, 案發時間), optionally also the asking time | event chart: 日干 = the missing person/victim | 張志春 神奇之門 ch.8; 開悟 (cast both, compare) |
| A scheduled event (match kick-off, launch) | the scheduled start; for an event lasting several 時辰, the hour in which it is **decided/ends** | 主客 + topic 用神 | 張志春 神奇之門 (satellite launch); 開悟 p.434 (football) |
| Choosing a future time | each candidate hour | see `timing-selection.md` | 張志春; 唐頤 趨吉避凶 |
| A birth-time / whole-life or year-ahead question | the birth moment, or the start of the year | 日干 + 年命 | `life-and-annual.md` |

- **Events spanning several 時辰** (matches, ceremonies, long meetings). 張志春 (開悟 p.434–435) corrects a student who
  cast only the 20:30 kick-off chart (全局伏吟 → "draw"): a 90-minute match ending near 22:00 is decided in the 亥
  hour, and the 乙亥-hour chart (九星反吟 favouring the guest, the host's palace 休囚 wood 克ed by strong metal)
  matched the 0:3 result. Cast the decisive or closing hour as well as the start, and say which you read.

- **Local clock time.** 張志春 (開悟 p.408) insists on *local* time, not Beijing time, and reports students abroad
  casting in local time. 李羽宸 (p.175) casts in the asker's local time with no conversion. Neither book discusses
  true-solar-time correction; follow the engine's configured convention and state it. Remote askers, messages and
  other time zones: §2.4.
- **局 near 節氣 boundaries.** A mis-set 局 silently ruins a reading: 張志春 (開悟, 錯例) shows a student's
  "failed" 應期 was cast as 陽遁6局 the day after 夏至 when 拆補 required 陰遁6局. When a question falls within
  ~2 days of a 節氣, report the 局 method (拆補 / 置閏) the engine used.
- **子時.** 23:00–01:00 straddles the day change; the engine defaults to 早子時 (day changes at 23:00). Mention it
  when relevant.

### 2.2 Several people, one hour (方位 / 年命 / 報數)
The same 時辰 gives the same board to everyone, so modern schools add a personal locator:
- **Seat direction (方位取用).** The palace in the direction where the asker sits. 張志春's job example (§15) reads
  the student from the 巽4 seat he occupied at dinner. **Two frames disagree** — name the one you use:
  - *張志春 compass frame* (開悟 p.406): outdoors, the asker's compass direction from the practitioner; indoors, the
    room is its own 太極 with its centre as 中5; at a round table, the table centre. The asker's palace is the
    compass sector they occupy, **whatever way they face**; standing in the middle of the room = 中5.
  - *陰盤 relative frame* (道家陰盤 子辰; 李聖湘 陰盤): the practitioner's facing = south (離), back = north,
    left = east, right = west, corners accordingly.
- **年命.** The birth-year stem (天盤) or birth-year branch palace (§3.3).
- **報數 (number given by the asker).** 1–9 → that palace; larger numbers → remainder mod 9 (道家陰盤; 李聖湘).
  Remainder 0 is not specified in either book — treat as 9 (離) and say it is an assumption. A list of named
  people can be numbered 1, 2, 3… to assign palaces. These are 陰盤-school devices, not classical.
- **Omen count (臨機變用, 經典版 卷二十一 p.78).** The classical antecedent: a count of things seen or heard (strokes,
  sounds, people, birds) maps to hours from 子 — 1 = 子, 2 = 丑 … — under the day's 五子遁 (甲己 days start 甲子); past
  12, run through the later 子 hours (丙子, 戊子, 庚子, 壬子), then the 丑 hours, and so on. Take one omen only; if it
  misses, do not take another ("the mind was not settled").
- **Modern 陰盤 locators (李聖湘 pp.129–132).** 日時奇門: 日支 palace = the asker, 時辰 palace = the "platform" (§16.1);
  clock hands: the hour hand's palace = the asker, the minute hand's palace = the platform; the asker's seat palace =
  用神 and the palace of the asking time = platform; for a photo or chat image, the time palace is the 用神 and the
  image's objects/colours are "pulled into" it as symbols. Modern school practice; label it as such.
- **Body marks and clothing (李聖湘 pp.289–292).** A mole, scar, birthmark or growth is read in the palace of its face
  or body zone (艮 scars → injuries, accidents, lawsuits, prison; scars point to injury, surgery and prison, and other
  marks to romance, gossip and "附體"). New spots act like the 馬星 (recent events). Clothing: top = 天盤, bottom = 地盤,
  shoes = 引干; a one-piece outfit = 伏吟 (long, slow, chronic). It is one teacher's free association, so label it.
- **One chart, several askers or questions** (張志春 開悟 pp.435–440). 「物物一太極」: within one hour each question is
  its own 太極. The same board stands for the world, a country, a work unit, a family, a body or a car, depending on
  what was asked. In one evening 張 read a single 亥-hour chart for three callers from three provinces: a job
  transfer, a son-in-law's car-accident injuries, and a school-leaver's university choice. He separated them by each
  subject's **年命** and the topic 用神, and all three were confirmed. 李聖湘 (一局多斷, p.200) compares each person's 用神
  palace with the time palace. The same asker with several questions → one board, each question read with its own
  用神. [陰] two people's 用神 in one palace → the later one turns palace (人壓人); a person and the matter in one
  palace → the matter turns (人壓事) (李羽宸 p.142; §16).

### 2.3 Don't
- Don't recast the same question repeatedly to get a better answer (agent policy; the books' practitioners cast once
  for the asking moment, occasionally a second chart for the event time as a cross-check).
- Don't mix hour-pillar 空亡 with day/month/year 空亡 in a 時家 reading unless deliberately (李聖湘: "use only
  時空亡 or it becomes chaos"; 法竅: 時家 weights the 時旬空; 張志春: mainly 時空, occasionally 日空). What each void
  means when you do look is in §7.1.
- Don't "guess why they came" (測來意) unasked. 張志春 (開悟 p.374–375) refuses it as mystification: the asker must
  state the question, as a patient tells the doctor where it hurts; "accuracy is relative, error is absolute"
  (神奇之門 p.428). Ask for the question (and, with 陰盤 practice, the relevant facts) before reading.

### 2.4 Remote questions — by phone, letter, message, from another time zone
**Which moment.** The books cast for the moment the question reaches the practitioner, not for when the
practitioner gets round to it:
- **Phone:** 「按打電話時間起局」/「按接電話時間起局」, the standard line in dozens of 張志春's cases (神奇 pp.182, 186,
  191, 232, 292; 開悟 pp.182, 203, 261). He often asked the caller to ring back in 10–15 minutes while he read
  (神奇 p.191; 開悟 p.296). Busy with a guest, he read the chart later but still cast it **for the time of the call**
  (神奇 p.234).
- **Letter:** the time written on the letter (落款時間, 開悟 p.298), or a question time the asker names (「注明問測時間」:
  開悟 p.410). 張 also cast a letter by its writing time (開悟 p.254).
- **Chat, e-mail, apps** *(synthesis, by analogy with the letter)*: use the timestamp of the message that first puts
  the concrete question (§2.1). If the question is only made concrete in a later message, use that message. A reply
  read hours later doesn't move the moment.

**Which time zone and place.**
- 張志春 (開悟 p.408): cast in **local time**, never Beijing time for everyone, because 奇門 rests on the unity of
  time and place (時空統一). His students in Japan, the USA, the Netherlands and France cast in local time with good
  results. He leaves the southern hemisphere as "another question". His remote cases all fall inside one time zone, so
  he never says whose local time wins when asker and reader are in different zones.
- 李羽宸 (p.175): the chart time "is entirely the practitioner's", wherever they are; **no time-difference
  conversion**; cast directly with **the asker's local time**. His remote-asking chapter (pp.187–200) covers phone
  and LINE.
- **Default for this skill:** the moment the question was sent, in the **asker's** time zone (`--tz`; with
  `--true-solar`, the asker's `--lon`). The agent has no place of its own, so the asker's place is the only meaningful
  one. That follows 李羽宸 directly and extends 張's local-time rule *(synthesis)*. State it ("cast for 14:05 your
  time, Toronto"). If the asker won't give a location, ask once. Then use the zone they give, and say the 時辰 or even
  the date could differ elsewhere.
- **Southern hemisphere:** the engine casts the same way (the 遁 follows the 節氣 of the sun's longitude). 張 left
  the question open; say so if the user asks.

**用神 for a remote asker.**
- Classical (張志春): no change. 日干 = the asker, 時干 = the matter, plus the 年命 (all his phone cases).
- [陰] 李羽宸 pp.187–200: 日干 = the practitioner, 月干 = the remote asker, polarity-adjusted (§3.4). 道家陰盤
  likewise centres on 月干 for remote askers (遠測, p.24), or uses the asker's **年命** for calls and letters (p.26).
  Use these only when the user asks for the 陰盤 school. The agent has no stems of its own, so the 日干-as-practitioner
  frame has no clear meaning here *(synthesis)*.
- Seat direction (§2.2) needs the asker present; remote askers use 年命 or 報數 (道家陰盤 p.26).

### 2.5 Asking for someone else (代占)
- **用神.** The subject takes the kinship stem: 時干 for a child or junior, 月干 for a peer or sibling, 年干 for a
  parent or elder (§3.1). Add the **subject's own 年命**, which 張志春 treats as the most direct marker. The topic
  用神 stay the same: 開門 for the subject's job, 天輔/丁/景門 for their exam (張志春 神奇 ch.4, ch.8; 開悟 pp.228,
  438–439). 海天 (p.153): when another person asks about a candidate, the 時干 can stand for the subject, but weigh
  the subject's 年命 first ("the most direct statement of the person").
- **Second-hand asking.** A friend asking for a colleague's son was read by the son's 年命 (開悟 pp.438–439). But
  accuracy is high only when the asker is the person concerned, a close relative, or someone closely involved. It is
  low for idle or unconnected askers (張志春 神奇 p.429; `topics.md` §0.3).
- **[陰] same palace.** If the subject's 用神 falls in the asker's palace, the later one "turns palace" (人壓人):
  **深挖** if the person is present, **飄移** if absent (李羽宸 pp.142, 184–185; mappings in §16).
- **Consent.** Health, fidelity, lifespan or criminal matters of an adult third party need that person's consent
  (`topics.md` §16 rule 4). Parents asking about their children and carers asking about a patient are the books'
  normal case. A proxy question about a partner, crush or ex is read on the asker's side (`topics.md` §3.3). Don't
  let "asking for a friend" get around consent. Ask whether the person knows, and whether it is their question.

## 3. The 用神 system

### 3.1 The four pillar stems (always mark these first)
Locate each stem on the **天盤** (heaven plate) and note its palace (張志春 開悟: "first mark the heaven-plate
年·月·日·時干"; 李羽宸 likewise reads the 天盤 stem).

| Stem | Classical/modern role | Family role (張志春) |
|---|---|---|
| 年干 | top leadership, the state, the institution/school admitting you | parents / elders |
| 月干 | colleagues, peers, competitors in the same trade | siblings, same-generation friends |
| 日干 | **the asker** (求測人) | self |
| 時干 | **the matter asked** (所測之事); also subordinates, the public, customers | children, juniors |

- **甲 never appears on the plate** — it hides under its 旬首儀. If a pillar stem is 甲, use the 儀 of that
  pillar's own 旬: 甲子→戊, 甲戌→己, 甲申→庚, 甲午→辛, 甲辰→壬, 甲寅→癸 (張志春: "日干甲戌己落9宮";
  開悟: 甲申時 "遁在庚下").
- **The 時干 is the "vanguard" (先鋒)** — what the asker is about to move toward, the next step, the product,
  market, partner (道家陰盤). The day stem's palace is the asker's present situation and condition.
- When asking **for someone else** (問測時間 chart): parent asks about child → 時干; about a peer/sibling → 月干;
  about an elder → 年干; always add the subject's own 年命 if known (張志春 神奇之門 ch.8, ch.4).
- A pillar stem may share a palace with another 用神 ("人事同宮"); classical readers treat this as close
  connection (e.g. 日時同宮 in lost-item questions = not really lost, 張志春). 陰盤 readers instead "turn the
  palace" (§16).

### 3.2 Topic 用神 (summary — full tables in `topics.md`)
| Matter | Key 用神 (陽盤 consensus) |
|---|---|
| Job, office, employer, shop | 開門 (civil), 杜門 (military/police/technical); 值符 = direct boss; 年干 = top boss |
| Money, profit, house | 生門 (profit, house), 甲子戊 (capital), 死門 (land) |
| Marriage | 乙 (woman), 庚 (man), 六合 (matchmaker); 丙/丁 = third parties |
| Exams, documents | 丁 (essay/notice), 景門 (paper, documents, filing), 天輔 (exam office), 值符 (chief examiner) |
| Illness | 天芮 (the illness), 天心 / 乙 (doctor/medicine), 生門/死門 (live/die), patient = 日干/年命 or kin stem; 張: also 時干, 傷/死門, 白虎/玄武 |
| Pregnancy, birth | 坤 = delivery room, 天芮 = mother, 天盤 star (or gate) on 坤 = the foetus |
| Lifespan | 天冲 (men; 秘笈: 天柱 for women) counted to 死門, ten years per palace |
| Sentence, detention | 甲午辛 = the accused, 開門 = judge, 壬 天牢 / 癸 天網 / 辛 天獄 |
| Lawsuit | 值符 (plaintiff), 天乙 (defendant — see disagreement §17), 開門 (judge), 驚門 (lawyer), 六合 (evidence) |
| Travel | 日干 + destination palace; 景門 road, 傷門 vehicle, 休門 water route, 開門 aircraft, 九天 air route |
| Theft / hiding | 玄武 (petty thief), 天蓬 (major criminal), 杜門 (hiding place), 六合 (direction of flight) |
| News, messages | 景門, 朱雀 |
| Weather | 九星 (天英 sun, 天蓬/天柱 rain), 八神 |

### 3.3 年命 (the native's birth-year stem)
- 張志春, citing the 四庫 text 遁甲演義: the art "is not refined" unless the birth year is consulted; even with a
  good gate, if the 年命 palace is imprisoned/killed/clashed and carries a bad star, the plan is not fine.
  Use it as a second "self" beside the 日干, especially for big matters, for third parties, and when the asker is
  not present (張志春; 李羽宸; 李聖湘).
- Locate the birth-year **干** on the 天盤 (甲 years → their 旬首儀). 陰盤 books also use the birth-year **支**
  palace (李羽宸: 乙巳年命 → 巽, 戊戌 → 乾, 癸酉 → 兌).
- **甲 years:** the 年命 symbol is the 旬首儀, but keep the branch. 甲辰 and 壬子 natives are both 壬; with 壬 in 巽4,
  the 壬子 native is only 入墓, the 甲辰 native is 入墓 **and** 辰辰自刑 (擊刑) (張志春 開悟 p.404–405). Check 擊刑/墓
  with the birth branch, not just the stem.
- 年命 also lets you compare candidates in contests (張志春 開悟: elections, Olympic bids).
- **年命 = 本命 + 行年.** Classically 年命 has two parts (全書 遁甲神機賦 p.21–22; 張志春 開悟 p.115): 本命 = the
  birth-year 干支; 行年 = a 干支 that advances one step per year of (虛歲) age. 全書: 「不推本命行年，未見精妙」 — a
  good gate is spoiled if the 年命 palace is 囚死/刑克 under a bad star; the palace relation is judged by 納音.
  Two counting rules (both 男順女逆, 1 歲 = the start):

  | Rule | Male, age 1 | Female, age 1 |
  |---|---|---|
  | Fixed (全書 「男順寅，女逆申，皆起五虎」; 張 method 1) | 丙寅, forward (2 = 丁卯 …) | 壬申, backward (2 = 辛未 …) |
  | By birth 旬 (張 method 2) | 甲子旬 丙寅 · 甲戌旬 丙子 · 甲申旬 丙戌 · 甲午旬 丙申 · 甲辰旬 丙午 · 甲寅旬 丙辰 | 甲子旬 壬申 · 甲戌旬 壬午 · 甲申旬 壬辰 · 甲午旬 壬寅 · 甲辰旬 壬子 · 甲寅旬 壬戌 |

  Count to the current 虛歲, locate the 行年 stem on the 天盤 (甲 → 旬首儀) and/or its branch palace. 張志春 himself
  uses only the 本命 stem and calls 行年 optional (too laborious for little gain); treat 行年 as a secondary marker,
  mainly for year-scale questions (`life-and-annual.md`). The engine computes both with `--birth-year Y --sex m|f`
  (`nianMing`: 干支, 天盤 symbol, `heavenPalaces`, `branchPalace`; 虛歲 from the chart's 立春 year; give the year of
  the birth year pillar). `qimen-select --birth DATE --sex m|f` (or `--birth-year Y --sex`) scores the 日干, 年命 and
  the 全書 行年 on every candidate board (`timing-selection.md` §6).

### 3.4 Gender/kinship systems (陰盤 school)
The 陰盤 manuals derive relatives from stem polarity: a pillar stem's polarity gives the relative's sex (陽 = male,
陰 = female); the parent's spouse is its 合干 (e.g. 年干 戊 = father → mother = 癸); same-generation and
junior relatives of the other sex take the same-element stem of the other polarity (月干 辛 = sister → brother 庚;
時干 丁 = daughter → son 丙); one's spouse/lover = the 日干's 合干 (日干 壬 → 丁) (李羽宸; 道家陰盤; 李聖湘).
**Remote asking (李羽宸 pp.187–200)** — by phone or message, the practitioner's own stems become the frame:
- 日干 = the **practitioner**; 月干 = the remote **asker**, polarity-adjusted against the practitioner: asker of the
  *same* sex as the practitioner → the asker is the same-element stem with the 日干's polarity; *opposite* sex → the
  opposite polarity (日干 壬: 月干 乙 → 甲 for a same-sex asker, stays 乙 for an opposite-sex one).
- Parents: 年干 = father if the practitioner is male, mother if female; the other parent = its 合干.
- Siblings: 翻宮 from the asker's palace (take its 地盤 stem, find that stem on the 天盤), at most three hops.
- Spouse/lover: the 合干 of the adjusted asker stem. Children/juniors: 時干, sex-adjusted the same way.
School-specific; say so if you use it. In-person asking keeps 日干 = the asker regardless of sex.

**Where is 甲 in 甲己合?** 甲 never shows, so 己's partner is the palace of the (八神) 值符, under which 甲 hides
(小值符隨大值符). If the 日干 is 己, the 值符 palace stands for the spouse (張志春 開悟 p.406).

## 4. Reading one palace vertically (竖看)

A palace holds four layers; read them as four "conditions for success" (張志春 開悟):

| Layer | Factor | Meaning | How to rate |
|---|---|---|---|
| 九星 (天盤) | 天時 | the "climate", big trends, policy | 九星 旺衰 rule (§5.2) + 吉/凶 star |
| 天干 & 宮 | 地利 | footing, resources, position | stem's 十二長生 at the palace branches (§5.3); stem 克應 with the 地盤 stem |
| 八門 | 人和 | people, conduct, the act itself | 門 旺衰 + 門宮 relation (§6) |
| 八神 | 神助 | hidden help/hindrance | 吉神 (值符 太陰 六合 九地 九天) vs 凶神 (螣蛇 白虎 玄武; 勾陳/朱雀 in 九神 boards) |

- Also read the **天盤 stem over 地盤 stem** (十干克應; the 格 named in the pattern files): the 天盤 stem is
  the guest/visible side, the 地盤 stem the host/inner side (張志春 開悟; §11).
- Example from 開悟 (李月珍 case): 日干 庚 in 坤2 = 冠帶/臨官 (has 地利); with 天英 whose palace makes it 旺
  (has 天時); on 死門 伏吟 (lacks 人和 — matching the quarrel she had); under 六合 (has a partner's help).
- **Classical priority** (秘笈 via 張志春): "star 克 gate is good, gate 克 star is bad" for heaven-level
  judgment; for travel, gate–palace relations dominate (the same passage's gate–palace valuation is a variant, §17).
- **Beginning, middle, end (始·中·末).** 「奇神應物之初，星應事之中，門應事之末」 (經典版 卷七 p.25 = 秘笈 p.25; 法竅
  p.84 quoting 奇門大全 as 應時): the stem/奇 shows how the matter starts, the star its middle course, the gate its
  outcome. Variants: 海天 (遁神 p.116) calls the usual mapping coarse (星 = far/start, 門 = the present, 地盤 = the
  end) and proposes reading the stem one step **before** the 時干 (find its palace) as how the matter began and the
  stem one step **after** as how it will end; the same with the 日干 for the person's earlier and later state. One
  author's method — an alternative to 陰盤 翻宮 (§16).
- **Two stars in the lodging palace** (轉盤, 天禽 with 天芮): if 天禽 (or its stem) is the 值符 or the 用神, its stem
  pair is primary and 天芮's is supporting; the reverse when 天芮 is (張志春 開悟 p.408).
- **Describing people and objects (克應 by the hour's ruling star).** One star rules the hour (得令) and dominates the
  palace reading. With good 格, auspicious stars and 門宮相生, people involved are capable, decent, prominent and
  objects new, fine, valuable; with bad 格, 門宮相克 and 干支冲犯, people are ordinary or unreliable and objects old,
  broken or useless (奇門一得 via 法竅 p.89; 法竅 p.85: 生 = fresh, bright, flourishing; 克 = worn, broken, faded).
- **Palace as "platform" (道家陰盤 p.19).** The palace limits what happens on it: 坎 = sinking, hard to get out;
  艮 = obstruction, stalling; 震 = sudden, rising momentum; 巽 = wavering, on the move; 離 = looks good, ends weakly;
  坤 = many entanglements, slow (also land/property); 兌 = quarrels, petty people, trouble "through the mouth";
  乾 = commanding position, poised to act. A situational layer to add to the palace 類象 in `symbols.md`.
- **陰盤 single-palace scheme (李聖湘 p.125).** Force ranking 神 > 星 > 門 > 天/地盤 stems; deities and stars carry
  no 四害 themselves — in a palace with 四害 the deity turns negative, without 四害 it is the strongest help. Layers:
  天盤 = surface, present state; 地盤 = substance, future, inner motive; 星 = nature of the matter; 門 = outcome;
  隱干 = route, means, hidden cause, "what they are really thinking". Use with 陰盤 boards only (§16).

## 5. Strength (旺衰)

### 5.1 Gates, palaces, stems vs the month (月令) — standard 五行 rule
Month branch → ruling element: 寅卯 木 · 巳午 火 · 申酉 金 · 亥子 水 · 辰戌丑未 土.
Rule: same as month = 旺; month generates it = 相; it generates the month = 休; it 克s the month = 囚;
month 克s it = 死 (張志春 on 八門; 李羽宸 on 八門 "同我為旺、生我為相、我生為休、我克為囚、克我為死").

| Month element | 旺 | 相 | 休 | 囚 | 死 |
|---|---|---|---|---|---|
| 木 (寅卯) | 木 | 火 | 水 | 金 | 土 |
| 火 (巳午) | 火 | 土 | 木 | 水 | 金 |
| 土 (辰戌丑未) | 土 | 金 | 火 | 木 | 水 |
| 金 (申酉) | 金 | 水 | 土 | 火 | 木 |
| 水 (亥子) | 水 | 木 | 金 | 土 | 火 |

Elements: gates 休 水 · 生 土 · 傷 木 · 杜 木 · 景 火 · 死 土 · 驚 金 · 開 金. Palaces 坎1 水 · 坤2 土 ·
震3 木 · 巽4 木 · 中5 土 · 乾6 金 · 兌7 金 · 艮8 土 · 離9 火.

- **Gates also have a palace dimension** (李羽宸): same rule applied to the palace element. 李羽宸's tactic:
  palace strong but month weak → wait for a better time; month strong but palace weak → pick a better direction.
- **八節 variant** (唐頤 轉運換命, 古今圖書集成 text): each gate is 旺 in the 45-day 八節 period of its home
  trigram — 生 立春, 傷 春分, 杜 立夏, 景 夏至, 死 立秋, 驚 秋分, 開 立冬, 休 冬至.
- **Effect of strength** (張志春; 唐頤 吉凶占斷): a good gate that is 旺相 and 得地 is "truly good"; a bad gate
  that is 休囚 "cannot do its harm"; strength amplifies whatever the symbol is. 生門 at 艮/坤/離 in spring or the
  four 土 months = 得時得地; 生門 at 震/巽 or in autumn/winter loses its goodness.

### 5.2 The nine stars — a different rule (旺相休囚廢)
The 烟波釣叟歌 line "與我同行即為相，我生之月誠為旺，廢於父母休於財，囚於鬼" gives stars their own scale,
because stars matter by what they *do to* the palace/season (張志春 神奇之門; 唐頤 吉凶占斷 and 轉運換命;
李羽宸 — four books agree):

**star generates the month = 旺; same element = 相; month generates the star = 廢; star 克s the month = 休;
month 克s the star = 囚.** (No "死" for stars — they are only "useless", 廢.)

| Star (element) | 旺 | 相 | 休 | 囚 | 廢 |
|---|---|---|---|---|---|
| 天蓬 (水) | 寅卯 | 亥子 | 巳午 | 辰戌丑未 | 申酉 |
| 天冲, 天輔 (木) | 巳午 | 寅卯 | 辰戌丑未 | 申酉 | 亥子 |
| 天英 (火) | 辰戌丑未 | 巳午 | 申酉 | 亥子 | 寅卯 |
| 天芮, 天禽, 天任 (土) | 申酉 | 辰戌丑未 | 亥子 | 寅卯 | 巳午 |
| 天心, 天柱 (金) | 亥子 | 申酉 | 寅卯 | 巳午 | 辰戌丑未 |

- Apply the same rule against the **palace** element as well. 張志春 (開悟) says star strength is "mainly by
  palace" (天英 at 坤2 = 我生之宮 = most 旺 despite a 卯 month); 李羽宸: long-term matters weight the palace,
  short-term matters weight the month.
- Classic illustration (三 books): 天芮 (illness star) at 乾/兌 in autumn = 旺 (strongest, "hard to treat"); at
  震/巽 = 囚 ("recovers without medicine"); at 坎 = 休 (lingering but treatable). The full illness playbook (生/死門,
  void, 入墓, kin) is `topics.md` §4.
- ⚠ **Engine check:** if the engine's per-palace judgment rates stars with the ordinary 旺相休囚死 rule (the user's
  earlier app did), re-rate stars with this table; gates and palaces keep the ordinary rule.

### 5.3 Stems — 十二長生 at the palace branches
Stem strength = its 十二長生 stage at the palace's branch(es), checked against the month (張志春; 李羽宸;
李聖湘). Palace branches: 坎 子 · 艮 丑寅 · 震 卯 · 巽 辰巳 · 離 午 · 坤 未申 · 兌 酉 · 乾 戌亥.

| Stem | 長生 at, direction | 臨官 | 帝旺 | 墓 |
|---|---|---|---|---|
| 甲 | 亥, forward | 寅 | 卯 | 未 |
| 乙 | 午, backward | 卯 | 寅 | 戌 |
| 丙, 戊 | 寅, forward | 巳 | 午 | 戌 |
| 丁, 己 | 酉, backward | 午 | 巳 | 丑 |
| 庚 | 巳, forward | 申 | 酉 | 丑 |
| 辛 | 子, backward | 酉 | 申 | 辰 |
| 壬 | 申, forward | 亥 | 子 | 辰 |
| 癸 | 卯, backward | 子 | 亥 | 未 |

Stages in order: 長生 沐浴 冠帶 臨官 帝旺 衰 病 死 墓 絕 胎 養. 長生/冠帶/臨官/帝旺 = strong; 死/墓/絕 = weak.

Classical source: 法竅 論十干加伏 (p.41) grades every stem by its stage at the branch of the palace it reaches —
陽三局 丁卯時: 乙 at 坤 休, 丙 at 坎 囚, 丁 at 離 臨官, 甲 at 震 帝旺, 辛 at 乾 敗; and 「星門衰旺，準乎時令；十干之衰旺，
存乎方位」 (p.86): stars and gates by the season, stems by the palace.

### 5.4 Other strength layers (school-specific)
- **八神 strength (李羽宸 p.151, 陰盤).** A deity takes the strength of the star in its palace, by the star rule
  (§5.2) against month and palace — 白虎 with 天英 in 坤: 旺 in 辰戌丑未 months and in 坤/艮.
- **Palace strength by month (李羽宸 p.152).** He grades the palace itself with 生我 = 旺, 比和 = 相, 洩我 = 休,
  我克 = 囚, 克我 = 死 (in 季 months 坤/艮 相, 乾/兌 旺) — note this differs from the §5.1 table (same = 旺,
  generated = 相) that he uses for gates. State which scale you apply.
- **用神 polarity (海天 遁神 p.117–118).** Neutral 用神 (天輔 for exams, 開門 for jobs) want strength and suffer when
  克ed. "Loaded" 用神 work the other way: 天芮/天禽 as an illness, 庚 as an obstacle — the stronger, the worse;
  restrained, the better. 海天 lets stars and palaces carry the 生克; 八神 (and usually 八門) give information but do
  not take part in 生克 — his system, not the classical one.

### 5.5 How strength modifies 生 and 克 (法竅 p.85, 88–89)
| Situation | Reading |
|---|---|
| I am 克ed while 旺 | worry without real harm ("當憂不憂") |
| I am 克ed while 衰/墓 | serious; hold back and defend (固守) |
| I am 旺 but 克ed | good fortune gradually fading |
| I am 生ed while 衰/墓 | good things come gradually; small grows into large |
| I 生 others while 衰/墓 | drain, losses, effort without result |
| I 生 others while 旺 | things come unasked; ventures grow |
| I 克 others while 旺 / 衰墓 | I win / controlling others brings worry |
| 比和 | plans go smoothly |

The attacker's strength matters as much: a 衰/墓 attacker's 克 does no harm (§9). 奇門統宗 (via 法竅 p.85):
「吉神生我吉愈吉，凶神生我不全凶，吉神克我不為吉，凶神克我禍不輕」 — the symbol's own quality grades the relation.
法竅 also: 「大凶無氣化為吉，小凶無氣亦同之」 — a bad star without 氣 is minor; a good star without 氣 is not very good.

## 6. Gate–palace relations

| Relation | 張志春 label | 唐頤 趨吉避凶 label | Effect |
|---|---|---|---|
| gate 克 palace | 門迫 (迫) | 制 | bad: "a good gate that 迫s cannot succeed; a bad gate that 迫s is worse" (烟波, via 張志春) |
| palace 克 gate | 制 / 受制 | 害 | a good gate is weakened; a bad gate "cannot rise" (李羽宸) |
| gate generates palace | 和 | 義 | good (門宮和義 吉格, 張志春) — the user's earlier code called it 洩氣 (draining); books treat it as favourable |
| palace generates gate | 義 | 和 | good |
| same element | 比和 | — | stable |

⚠ The labels 和/義/制 are **swapped between authors**; always reason from the element relation, never the label.

門迫 positions: 開/驚 at 震3, 巽4; 休 at 離9; 生/死 at 坎1; 傷/杜 at 坤2, 艮8; 景 at 乾6, 兌7
(張志春; 唐頤 轉運換命; 陰盤 books).

Gate 入墓 palaces (張志春 per gate): 開 at 艮8; 休 at 巽4; 生 at 巽4; 傷 at 坤2; 杜 at 坤2; 景 at 乾6; 死 at 巽4.

## 7. The four harms and other modifiers

### 7.1 空亡 (void) — 旬空 of the hour pillar
旬 → void branches: 甲子 戌亥 · 甲戌 申酉 · 甲申 午未 · 甲午 辰巳 · 甲辰 寅卯 · 甲寅 子丑. Mark the palaces
holding those branches.
- **Meaning:** "the hidden key lies in the void" (張志春 開悟): something was real and is now empty, or will
  become real when filled/clashed, or will come to nothing. 法竅: good things meeting void do not happen, bad
  things meeting void do not happen either. 道家陰盤: user's palace void = absent, changing, no evidence, words not
  matching heart; a void palace neither suffers nor inflicts 克. 李羽宸: only ~20% of the palace's force remains;
  the void palace acts like a mirror — read the opposite palace for what is reflected (李聖湘 same).
- **Corner palaces 「同宮兩支」** (艮 丑寅 · 巽 辰巳 · 坤 未申 · 乾 戌亥): whenever a single branch is needed (void,
  墓, 刑, 應期), take the branch whose polarity matches the stem there — 陽干 → 寅/辰/申/戌, 陰干 → 丑/巳/未/亥
  (法竅 論同宮兩支 p.91, quoting 「陽與陽比，陰與陰比」; 李聖湘 陰盤 uses it for voids).
- **Kinds of void** (法竅 論空亡 p.51): 日旬空, 時旬空 and 十干截路空亡 (travel fears 截路 most); the day 奇 (乙)
  weighs the day void, the hour 奇 the hour void. 法竅 gives no 截路 table here — do not compute it without a sourced
  table. Good matters meeting void do not come about; nor do bad ones.
- **Which void means what** (海天 遁神 p.72; he himself reads only the hour void in his cases): the **hour** void
  empties the matter asked; the **day** void touches the asker personally (體). In a question about one's own illness
  the hour void reads "medicine doesn't take, hard to cure" (or "not serious, needless worry"), the day void "the
  person is already failing, medicine is useless, the body too weak" (or, with good signs, "better in a few days");
  **year/month** voids bear on long-range trends.
- **Counter-position on 轉宮** (海天 p.116–117): void = loss of strength, not loss of the image, so he does not
  "turn" a void palace to its 先天 palace (the 陰盤 「80% of the information moves to 兌」 rule, §16). 轉宮 is
  school-specific.
- 空亡 is also a **timing key** (§12): 填實 (the void branch's own day/month arrives) or 冲實 (its clash arrives).

### 7.2 馬星 (post-horse) — by the hour branch
申子辰 → 寅 (艮8) · 寅午戌 → 申 (坤2) · 巳酉丑 → 亥 (乾6) · 亥卯未 → 巳 (巽4) (張志春 開悟; 李羽宸).
"天機泄於動處": the horse palace shows what is moving or about to move; 用神 on the horse = travel, change,
speed; a horse being clashed or coming into season is a timing marker (張志春). 陰盤: the horse palace is
"what is happening now or imminently" and the first place to act on (李羽宸).

### 7.3 入墓 (entering the tomb) — stems on the 天盤 sitting in their 墓 palace
| Stem | 墓 branch → palace | Source notes |
|---|---|---|
| 乙 | 未 → 坤2 **or** 戌 → 乾6 | 全書 烟波 "六乙來臨二"; 李羽宸's verse "乙奇來臨六"; 張志春/唐頤 accept both |
| 丙, 戊 | 戌 → 乾6 | all |
| 丁, 己 | 丑 → 艮8 | 法竅; 張志春; 陰盤 books (李羽宸's verse "丁奇臨八"; the 全書 verse names only 乙→二, 丙→六). ⚠ 唐頤 趨吉避凶 (古今圖書集成 hour tables) instead marks 丁 入墓 at **乾6** (火墓戌, the 五行/三合 tomb) in ~56 charts, and 乙 at 坤2 (木墓未) |
| 庚 | 丑 → 艮8 | 陰盤 books |
| 辛, 壬 | 辰 → 巽4 | 陰盤 books (壬 also classical) |
| 癸, 甲(值符) | 未 → 坤2 | all |

- **Meaning:** hidden, stored away, power unused; 法竅: "最凶者莫如三奇入墓" — a 奇 in its tomb is useless
  even with a good gate. 陰盤: about 20% force remains; two tombed stems in one palace ≈ 4%.
- **By plate and side (三盤入墓, 法竅 p.51):** a 地盤 奇 entombed → the **host** side is muddled and hesitant ("wants
  and doesn't want", back and forth); a 天盤 奇 entombed → the **guest** side meets setbacks ("meets but isn't
  received"); 儀 likewise. If the tomb palace is generated by the day/hour, do not read it as bad.
- **時干入墓 (hour-stem tomb):** hours whose branch is the stem's tomb — 丙戌, 戊戌, 丁丑, 己丑, 壬辰, 癸未
  (唐頤 轉運換命; 張志春) — and, on the board, the 天盤 hour stem landing in its tomb palace (張志春; 法竅 論三墓
  p.91 calls this 宮墓, e.g. 戊子 hour with the 值符 at 乾 = 戌). Used mainly for time selection.
- **墓開 (the tomb is opened)** (法竅 p.51): 丙戌 hour at 巽; 丁丑 or 己丑 at 坤; 壬辰 at 乾; 癸未 at 艮; any 天盤 儀
  in 擊刑; or 丙戌 meeting a 辰 month/day/hour. But when **my own** star/gate is 克ed and entombed, an open tomb
  does not rescue it.
- **入墓 vs 入庫** (張志春 開悟 p.151): any hour stem in its tomb palace counts, not only the six hours. Weak
  (休囚) → 入墓: serious, the matter fails. Strong (旺相) → 入庫: stuck for now, succeeds once the tomb is clashed
  open (timing: the clash, §12.3).

### 7.4 六儀擊刑 (punishment)
天盤 六甲/儀 landing where its hidden branch is punished by the palace branch:
戊(甲子)→震3 子卯 · 己(甲戌)→坤2 戌未 · 庚(甲申)→艮8 申寅 · 辛(甲午)→離9 午自刑 · 壬(甲辰)→巽4 辰自刑 ·
癸(甲寅)→巽4 寅巳 (張志春; 唐頤; 法竅; 陰盤 books).
- Classical texts phrase it as the **值符** (the hour's 旬首儀) on the 天盤 reaching that palace (法竅; 唐頤;
  張志春); 陰盤 books apply it to any of the six 儀. A fixed 地盤 儀 in its 刑 palace is not treated as 擊刑 by
  the worked chart books (e.g. 唐頤 陰遁九局 only flags the hours where the 天盤 儀 arrives).
- Meaning: friction, obstruction, injury, legal trouble; 陰盤: ~50% force lost.
- **VARIANT — extended 擊刑 (張志春 開悟 p.150–151, offered as a hypothesis "to test in practice"):** (a) stem-pair
  刑 between plates: 天盤 辛 over 地盤 辛 (午午), 壬 over 壬 (辰辰), 庚 over 癸 (申寅); (b) the asker's **day
  branch** against the 地盤 branch of the palace the 日干 sits in — 丁丑 day, 丁 in 坤 → 丑未; 丙寅 in 巽 → 寅巳;
  戊戌 in 艮 → 戌丑; 丁酉 in 兌 → 酉酉; 己亥 in 乾 → 亥亥. Mention as untested; never let it decide a reading alone.

### 7.5 伏吟 / 反吟
- **伏吟** (stars/gates in their home palaces; all 六甲 hours): slow, stuck, local, internal; favours the host
  (staying put), collecting debts; bad for initiatives (張志春; 李聖湘). Exception: 天顯/天輔時 (see
  `timing-selection.md`).
- **反吟** (opposite palace): fast, repeated reversals, outcome decided quickly; favours the guest (the one who
  moves); in travel "go and come back"; for a missing person/lost item it favours return/recovery
  (張志春; 李聖湘). 門反吟 is worse than 星反吟; a 奇 or good gate mitigates.

### 7.6 庚 — the obstructor
In 遁甲 the commander 甲 fears 庚 (metal cuts wood); most bad 格 involve 庚 (張志春; 唐頤). But 庚 *blocks*,
so for catching, stopping, retrieving (police cases, runaways, lost goods) a 庚格 is the timing signal and can be
"good" (張志春 開悟). 法竅 adds that 庚 with a good gate and strength can be used.

### 7.7 Hour against day: 時干克日支
Besides 五不遇時 (hour stem 克 day stem, `patterns.md`), 法竅 (論日干時支 p.51) flags the hour **stem** 克ing the day
**branch** — 「賤犯貴，幼犯長」, worst on 甲 days. Weigh strength: day strong / hour weak → harmless; hour strong /
day weak → serious. Its summary line: 「時克日干必遭殃，日克時干必有傷」. The engine lists it in `globalPatterns`
(「時干克日支 …」, with 「甲日尤甚」 on 甲 days; strength is left to you) and `qimen-select --factors shike` scores it −1.

### 7.8 寄宮 — the lodged position is "not a true seat"
「凡遇寄宮，終非正位，雖得奇，亦不宜用事」 (全書 p.62–63); 「凡直使在五宮之時，主客勝負難分，是謂凶也，故曰避五」
(符應經 in 全書 p.78). When the 值使 or the 奇 you want to use reaches the board only by lodging from 中5, the
classical texts discount it — say so, and prefer another palace for action. 法竅's version of 避五 on its flying
board is in §19. On the 轉盤 the engine adds 「值使寄宮 …」 to `globalPatterns` when the 值使 count reaches 中5
(`qimen-select --factors jigong` scores it −1); a lodged 奇 (`extraHeavenStem`) is not flagged — check it yourself.

## 8. 值符 and 值使

- **值符** = 天乙之神, leader of the 八神 and of the plate; "all evils dissolve where it arrives" (張志春);
  in human terms the direct superior, sponsor, authority, bank, plaintiff, the "host's" commander. In timing it is
  the **主** marker and acts first ("符應主先", 法竅).
- **值使** = the executing gate, the project, the "事"; acts after 值符 in timing. Its palace number and the
  stem it carries are common 應期 counters (張志春).
- **天乙**: 張志春 defines it as the star originally under the 值符 on the 地盤 (the star whose home palace the 值符
  lands on); several 秘笈 entries gloss 天乙 as the 值使. Pick one, say which (see §17).
- A bad gate carried with the 值符 is softened ("riding 值符, myriad troubles dissolve" — 張志春's §15 example).
- **陽神 (經典版/秘笈 p.25):** 「有陽無陽，德祿在門；無陽半吉，有陽欣欣」 — when the flying 值使 gate happens to carry
  the 丁 of its 旬 (甲子旬 → 丁卯, 甲戌旬 → 丁丑 …), it has added help. A minor named 吉 signal.
- **飛干 (hidden stem in the gate; 經典版 卷七 p.26 = 秘笈 p.26):** counting from the 旬首 to the hour, a stem rides
  hidden inside the 值使 gate ("not shown on either plate"). 庚 flying in → looks fine, troubled underneath; a 奇
  flying in → looks bad, hidden gains. The passage itself says 「古今來無一識之者」 and its counting sentence is
  ambiguous; 法竅 論暗干 quotes the same 傳 and makes it explicit (§19: each gate carries the 地盤 stem of its home
  palace). The engine outputs that reading with `--hidden-stems` (`hiddenStem` on each gated palace and on `zhiShi`).
  For the 值使 it is always the 旬首儀, so only the 甲申旬 (暗庚) matters there. 陰盤 隱干 (§16) is a different rule.
- **急則從神:** in an emergency with no time to choose, move toward the 天盤 值符 palace or the 地盤 值符
  (旬首儀) palace (烟波; 張志春; 唐頤) — see `timing-selection.md`.

## 9. Reading horizontally (横看)

- Compare **palaces by their 地盤 palace element** (not the symbol's own element): "日干 克 時干" means the day
  stem's palace element 克s the hour stem's palace element; the stem's, star's or gate's own element is set aside
  for this comparison (張志春 開悟 p.122; 唐頤 吉凶占斷).
- Typical comparisons: 日干 vs 時干 (asker vs matter); 日干/年命 vs topic 用神 (開門, 生門, 乙/庚 …); each
  party vs third parties (年干 = leadership, 月干 = peers, 時干 = juniors).
- Directional logic: **X palace generates Y palace** → X supports/gives to Y; **X 克 Y** → X controls, attacks,
  or obtains Y. Whether that is good depends on who is who: in a purchase, 時干 (goods) 生 日干 (buyer) favours the
  buyer; in a job, 開門 生 日干 means the post comes to you; 日干 克 開門 means you can win it through effort
  (張志春).
- Same-palace placements (同宮) mean close entanglement — for lost items "not really lost" (日時同宮); in
  marriage, intimacy; in a void palace, separation (李羽宸).
- Weight interactions by strength: a 休囚 attacker "cannot 克" a 旺 target (張志春: 寅月 死門 土 is 死, so its
  克 is ineffective).

## 10. Inner/outer plate (內外盤): distance and speed

| 遁 | 內 (near, fast, local, inside) | 外 (far, slow, outside) |
|---|---|---|
| 陽遁 | 1, 8, 3, 4 | 9, 2, 7, 6 |
| 陰遁 | 9, 2, 7, 6 | 1, 8, 3, 4 |

- 日干 and 時干 both inner → near/fast; both outer → far/slow; one in, one out → also slow/far (張志春).
- 伏吟 → near in space but slow in time; 反吟 → far in space but fast in time (張志春 開悟).
- For lost items: both inner = at home/nearby; 日 inner, 時 outer = lost outside; etc. (張志春).
- Center 5 lodges per the engine (坤2 in the default 轉盤 board); use the lodging palace's side.

## 11. 主客 (host and guest)

Who is host/guest (張志春; 唐頤 吉凶占斷):
- the still / later mover / defender / nearer / insider = **主**; the mover / first mover / attacker / farther /
  outsider = **客**;
- 天盤 (moves each hour) = 客; 地盤 (fixed for the 局) = 主; 天盤 stem = guest, 地盤 stem = host.

Which side is favoured:
| Indicator | Favours |
|---|---|
| 五陽時 (hour stem 甲乙丙丁戊) | 客 — act first, travel, seek money, take office, move, marry (張志春; 法竅; 唐頤) |
| 五陰時 (己庚辛壬癸) | 主 — wait, defend, respond |
| 伏吟 | 主 ; 反吟 | 客 |
| star 生 palace / palace 克 star | 主 |
| palace 生 star / star 克 palace | 客 |
| 天盤 stem 克 地盤 stem (e.g. 辛+乙 虎猖狂, 癸+丁 蛇夭矫) | 客 (張志春); see §17 for 唐頤's contrary sentence |
| 地盤 stem 克 天盤 stem (乙+辛 龍逃走, 丁+癸 雀投江) | 主 |

Quality of the relation, from the host's standpoint (奇門一得, via 張志春): heaven plate generating the earth
plate = best (help from above, few obstacles); earth generating heaven = second best (effortful, slow, costly);
heaven 克 earth = trouble, self-defeat; earth 克 heaven = forceful but little lasting gain — good for status
contests, lawsuits and defence. Always cross-check with the season's 旺衰 of the two sides (主客歌).

Use: "利主則做主，利客則做客" — tell the asker whether to make the first move or wait (張志春 開悟 examples:
sue first vs let the other side come to you).

**Visits — who is which star** (經典版 卷七 p.25 = 秘笈 p.25; 法竅 p.84 quoting 奇門大全): if I go to them, I am 客 →
the 天盤 star of the palace is me, the 地盤 star them; if they come to me, reverse it. Then 他生我 → I gain;
我生他 → they gain; 他克我 → I lose; 我克他 → they lose; 比和 → no loss either way. The texts add a day-polarity
rule but **disagree**: 經典版/秘笈 「以陰日之天盤星為我，陽日之地盤星為他」 vs 法竅 「以陽日之天盤星為他…陰日之地盤星為
我」. Use the visit rule; mention the day rule only as a disputed refinement.

**三甲開闔 (秘笈 卷十一 p.40–41)** — the hour's 旬 gives a 主客 bias (OCR is rough; low weight):
| 旬首 | Status | Favours |
|---|---|---|
| 甲寅 (孟甲) | 內開 | host, defence |
| 甲申 (孟甲) | 外闔 | host, defence |
| 甲子 (仲甲) | 半開 | host / the later responder |
| 甲午 (仲甲) | 半闔 | guest, not defence |
| 甲辰 (季甲) | 闔 | guest |
| 甲戌 (季甲) | 闔 | host, meeting the attack |

For lawsuits the verse adds: 孟甲 → prolonged worry, 仲甲 → settles, 季甲 → watch for blame (p.44).

**VARIANT — 庚 by plate (張志春 開悟 p.404, a hypothesis):** 庚 on the 地盤 favours the host, 庚 on the 天盤 the guest.
It would explain why the classical tables call 丙+庚 (熒入白) "利主" and 庚+丙 (白入熒) "利客不利主", against the plain
stem-克 rule above. Flag both readings.

## 12. 應期 (timing)

### 12.1 Scale
- Strong (旺相) 用神, inner plate, 反吟 → near: hours/days. Weak (休囚死墓絕), outer plate, 伏吟 → far: months
  /years. Then choose the unit that fits the matter's nature ("應期七分在事", 道家陰盤; 張志春: a hospital
  discharge "in three days" is implausible after yesterday's surgery, so read 13 days).
- Fix the **branch first, then the stem** (法竅; 張志春).
- **值符 first, then 值使**: 符 gives the earlier/primary date, 使 the later (法竅 「符應在先，使應在後」).
- **Will it move, will it hold? (冲合動靜, 法竅 p.87).** A matter not yet started that meets a 冲 will start; one
  already under way that meets a 冲 disperses; not started + 合 → stays still; under way + 合 → is completed. Read it
  with the star and gate quality (冲合 shows movement, the symbols show 吉凶).
- **Within the 時辰** (event-scale questions: "when in the next two hours?"): 奇 effects come early in the
  double-hour, the star's mid-way, the gate's at the end (法竅 p.84). 符應經 三奇應靜 (全書 p.85): a 奇 in the 值符
  palace → start of the hour; one palace ahead → middle; two ahead → end (陽遁 counting forward, 陰遁 backward).

### 12.2 Core branch rules (法竅 論應期; adopted by 張志春 and 唐頤)
1. **Clash → use the combination:** 值符 旬首支 clashed by its palace (e.g. 甲子 符 at 離9 子午冲) → the 六合 of
   the 旬首支 (子→丑).
2. **Punishment → use the combination:** 甲子 符 at 震3 (子卯刑) → 丑; 甲戌 at 坤2 → 卯; 甲寅 at 巽4 → 亥.
3. **Void → leave the void (出旬/填實):** 符 in a void palace → the void branch itself (in corner palaces choose
   by 陽與陽比、陰與陰比).
4. **Otherwise** use the branch carried by the 天盤 儀; clash → its 合, combine → its 冲.
5. **Otherwise** by star–gate 生克: "生 meets 生 day, 克 meets 克 day".
六合: 子丑 寅亥 卯戌 辰酉 巳申 午未.

### 12.3 Success-type matters (張志春 開悟)
用神 comes into season (旺相/當令); the element it needs to be generated by arrives; the element that must
restrain its obstacle arrives; void 用神 → 填實 or 冲實; tombed 用神 → the clash that opens the tomb; clashed or
punished 用神 → its 合; the horse comes into season or is clashed; the **number(s) of the 值使 or 時干 palace**
give a count (days/months/years) and the stem in that palace can name the day.

### 12.4 Failure-type matters (張志春 開悟)
用神 reaches 休/囚/死/墓/絕; the opposing symbol comes into season; void 用神 fills (the "emptiness" becomes
fact); combined 用神 meets clash/punishment, clashed 用神 meets 合; palace numbers as above.
Worked (開悟 pp.128–129 PDF, on 神奇之門's 女測父病): the father's illness was judged incurable. Timing: 日干/時干
one inner and one outer, plus 星門伏吟, read slow, but the 年干 丙 and 天芮 in the inner plate read near, so months and
days. 丙 dies in 酉 and is tombed in 戌 → the 酉 or 戌 month. The 年命 甲午辛 sat in 午 (午午 self-punishment), and a
punishment resolves at its 合 (午–未), so a 未 day. He died on 丁酉月 丁未日. (海天 pp.124–126 reaches the 酉 month
from 庚 coming into strength, and says he cannot fix the day.)

### 12.5 Retrieval/stopping matters — 庚格 (張志春 開悟; 經典版 占行人; 秘笈 占走失)
- 天盤 庚 over the 地盤 年/月/日/時 stem = 年/月/日/時格 → resolved within that year/month/day/hour.
- No such 格: if the 日干 is the 用神 — 陰 日干 → read the stem **above** the 地盤 庚; 陽 日干 → the stem **below**
  the 天盤 庚; if the 時干 is the 用神 — 時干 with a 陰 star → stem above 庚; with a 陽 star → stem below 庚.
  (陽 stars: 蓬 任 冲 輔 禽; 陰 stars: 英 芮 柱 心 — 法竅.)
- 庚 in a void palace, or 乙 with 庚 (乙庚合), does not form a 格.

### 12.6 Other clocks (張志春 list)
用神 長生/旺 date; 用神 死/墓/絕 date; clash of the tomb; horse moving; 值使 palace number; 時干 palace number;
日支/時支 三合·六合 or 刑冲克害.
**Palace numbers** used for counts (derived rule — 河圖 element numbers ∪ 洛書 number ∪ 先天卦數; it reproduces
the four sets printed by 張志春: 巽 3·4·5·8, 震 3·4·8, 兌 2·4·7·9, 乾 1·4·6·9):
坎 1·6 · 坤 2·5·8·10 · 震 3·4·8 · 巽 3·4·5·8 · 離 2·3·7·9 · 乾 1·4·6·9 · 兌 2·4·7·9 · 艮 5·7·8·10.
- **Choosing within a set — by strength** (張志春 開悟 p.126, 364, 434–435): a 休囚 palace takes the smaller number, a
  旺相 one the larger (巽 in a season where wood is 休囚 → 3 goals; 戊 in 坤 with 土 囚 in a 亥 month → "2", i.e.
  about 200,000 yuan). Inner/fast → days or months; outer/slow → months or years. Then sanity-check against the
  matter (a "3 days" discharge right after surgery → read 13).
- **Corner palaces straddle two branches *and* three 節氣 — widen the window** (張志春 開悟 p.387). 乾6 holds 戌·亥
  by branch but 立冬·小雪·大雪 by 節氣, so 子 (from 大雪) half-belongs to 乾; likewise for the other corners. A
  乾-palace timing can therefore land in a 子 year or month; 張 records a miss by one year (戌/亥 years read, a 子
  year actual) for this reason. Give the neighbouring branch as the fallback.

### 12.7 Honesty about timing
法竅 itself says 應期 must be "understood spiritually, not fixed" (神而明之，不可執定); 張志春 lists his own missed
timings (three 伏吟 charts). Give a primary window and a fallback, with the rule used. The Daoist claim that its
timing is "theoretically 100%" (道家陰盤) should not be repeated.

## 13. Direction (方位) for action

Palace → compass: 坎1 N · 艮8 NE · 震3 E · 巽4 SE · 離9 S · 坤2 SW · 兌7 W · 乾6 NW (中5: none; use its lodging).
Measure from where the person is now (陰盤 "以自己所在地立太極", 李羽宸).
- **Where to go for X:** the palace of X's 用神 (job → 開門; money → 生門; a helpful official → 休門/值符).
  張志春 examples: a publisher "to the north" because 開門 was in 坎; seek treatment east/southeast because 天芮
  (土) at 坤 is restrained by 震/巽 木.
- **Is a direction good for *me*?** A destination palace with good gate/格 that **generates or matches** the 日干
  palace is favourable; one that 克s the 日干 palace with bad gates/格 is bad; void, tomb, or a palace where the
  日干/年命 is punished/entombed is unfavourable (秘笈 占出行; 張志春 ch.7).
- **Seat choice in a room** follows the same palace logic (張志春 開悟: advising a defendant to sit in the SE 巽木
  corner against a plaintiff in 坤土).
- 用 the 四吉神 for tactics: 九天 = advance, 九地 = hold, 太陰 = conceal, 六合 = withdraw/escape (烟波; 唐頤).
- Full hour-and-direction selection: `timing-selection.md`.

## 14. Step-by-step judgment checklist

1. **Clarify the question** into one matter, one asker, one time frame. Note who is asking about whom.
2. **Cast** for the correct moment (§2); record 局/遁/method, 節氣, 旬首, 值符/值使 and their palaces.
3. **Mark the four pillar stems on the 天盤** (甲 → 旬首儀), the asker's 年命, and the topic 用神 (`topics.md`).
4. **Mark modifiers:** 時旬空 palaces, 馬星 palace, 伏吟/反吟, 擊刑, 入墓 (stems and gates), 門迫, global patterns.
5. **Vertical read of the 日干 palace** (and 年命): star/stem/gate/deity, 天地盤 stem pair (格), 旺衰. Summarise
   the asker's situation in one sentence. (Daoist order: 日干 palace → 時干 palace → 空亡 → 馬星 → topic 用神.)
6. **Vertical read of the 時干 palace and topic 用神.** Is the matter itself strong, well-supported, void, tombed?
7. **Horizontal read:** 生克 between 日干/年命 and each 用神, plus third parties (值符, 年干, 月干, 時干).
8. **主客:** who should move first; is the hour 陽/陰; 伏/反吟.
9. **Distance/speed:** 內外盤, 伏/反吟 → choose the timing scale.
10. **Verdict by weight of evidence:** list supports vs obstacles; an unequivocal answer only when most layers
    agree. Weak/void obstacles are discounted; strong ones dominate (grade each 生/克 with §5.5).
    **Whole-chart check (余宮檢點, 全書 p.21):** a 吉門 + 三奇 palace is still flawed if other palaces carry bad 格,
    but when the 值符, 值使 and 時干 palaces are sound, flaws elsewhere matter little; when acting on 乙奇, avoid
    龍逃走 / 虎猖狂 anywhere on the board (雀投江 / 蛇夭矯 elsewhere can be ignored).
11. **應期:** apply §12 to the deciding 用神; give branch → stem → calendar date, plus the rule.
12. **Advice (決策):** what to do — first move vs wait (主客), which direction, which time
    (`timing-selection.md`), what the obstacle is and how to work around it in practical terms.
13. **Caveats:** state uncertainty, conflicting signals and school disagreements; end with the reference-only
    reminder (doctor/lawyer as relevant) and apply `topics.md` §16.

## 15. Worked example — graduate job placement (張志春 神奇之門, 下編 ch.5 實例一)

*Paraphrased from the book; board as printed there.* 1996-02-09 ~18:00, Shijiazhuang. A university student about
to graduate asks whether his job assignment will go smoothly and what kind of employer he will get.
Chart: 丙子年 庚寅月 丙子日 丁酉時, 陽遁2局, 甲午旬 (甲午辛 in 中5), 值符 天禽 → 艮8, 值使 死門 → 艮8.
旬空 辰巳 (巽4). Hour branch 酉 → 馬星 亥 (乾6).

Relevant palaces (天盤 stem / 地盤 stem as printed):
| Palace | Deity | Gate | Star | Stems |
|---|---|---|---|---|
| 巽4 (SE) | 太陰 | 開門 | 天心 | 壬 over 庚 |
| 坎1 (N) | 九天 | 景門 | 天英 | 丙 over 乙 |
| 乾6 (NW) | 九地 | 杜門 | 天輔 | 庚 over 壬 |
| 艮8 (NE) | 值符 | 死門 (值使) | 天禽 | carries 辛/戊 over 丁 |

How it was read:
1. **Locator by seat:** the student sat in the 巽4 sector, which holds **開門** (work, employer). 壬 on 庚 here
   and 庚 on 壬 in the opposite 乾6 form 移蕩 (shifting) patterns → a job move, i.e. the assignment itself.
   乾6 has 杜門 (blocked) → the NW is closed, the SE open: the employer lies SE of his home. 巽 = wind →
   "teaching/propaganda"; 開門 = public → a media/propaganda unit; 地盤 庚 = a large organisation; 陽遁 4 is
   **inner** → local (in the same city). 天心 + 太陰 → a hidden helper.
2. **Asker:** 年干 and 日干 are both 丙, on the 天盤 in 坎1 with 景門 (technical/science training), 丙+乙
   "日月並行" (a favourable 格), under 九天. 坎 水 generates 巽 木 (the 開門 palace) → he naturally connects to
   the post.
3. **Obstacle:** 值使 死門 is 反吟 at 艮8 (bad, sudden), but rides with the 值符 (softens it), and in a 寅 month
   土 is 死 — the 死門's 克 on his palace is ineffective. Verdict: some difficulty, but helped through; result
   satisfactory.
4. **Timing:** the 開門 palace is void (辰巳); 反吟 → fast and decisive; inner plate → near → this month, on a
   辰 or 巳 day (填實).
Outcome reported: the 辰 and 巳 days fell on the Spring-Festival holiday; on the next day (甲午) during the 巳
hour he signed with the provincial radio-TV bureau, SE of his home, and was formally assigned that summer.

**What it teaches:** seat-direction as locator; 開門 as job 用神; 日干/年干 palace generating the 用神 palace;
strength (寅月 土死) neutralising a bad gate; void + 反吟 + inner plate → near timing by 填實.

**Mini-example of horizontal reading** (張志春 開悟, 李月珍 case): 日干 庚 at 坤2; 時干 (juniors) at 巽4 and 月干
(peers, under 值符) at 震3 both 木 克 her 土 → complaints from staff and opposition from the old project head; but
her palace is void (she had already left), and her 年命 at 兌7 金 克s their 木. 生門 (property) at 艮8 比和 her
palace; 開門 (commercial premises) at 乾6 generated by her palace; 生門 土 generates 戊 (capital) at 乾 金 →
investment profitable. Verdict "go ahead"; dates followed the 土 and 金 months.

## 16. 陰盤 vs 陽盤 reading

**What 陰盤 is.** A modern Taiwanese/Daoist school (李羽宸·黃恆堉; 李聖湘; 道家陰盤 子辰) using a different
局 rule — 局 = (年支序 + lunar month + lunar day + 時支序) mod 9 (0→9), 遁 switching at the solstices, no 三元/
超接 — on what the user's validation found to be the same 轉盤 board for a given (遁, 局). So the *board* can
come from the engine (陰盤 mode); the *reading conventions* differ.

| Aspect | 陽盤 (classical, 張志春/唐頤/canons) | 陰盤 (李羽宸 / 李聖湘 / 道家) |
|---|---|---|
| 局 | 節氣 + 三元 (拆補/置閏) | sum mod 9 + solstice; optional 刻盤 (10-min sub-charts) when the hour chart is unfavourable |
| Star set | 9 stars, 天禽 rides with 天芮 | "天禽不用" — 8 stars shown; the extra stem appears as a **寄干** in 坤 and in 天芮's palace (= "more people/matters involved") |
| Extra stems | 天/地 stems only (法竅 adds 暗干 under 飛門, §19) | **引干/隱干** placed per palace = hidden factor, the "lead" to related palaces |
| Core judgment | 格局 (十干克應, 吉/凶格), 旺衰, 主客, 用神 生克 | **取象直讀** (direct image reading of the palace's symbols), then **四害**, then 生克 last ("不看生克就知道問題所在") |
| Harms | 凶格 list | 四害 ranked 門迫 > 擊刑 > 入墓 > 空亡, with energy losses: 門迫 ~50%, 擊刑 ~50%, 入墓 leaves ~20%, 空亡 leaves ~20%; 李羽宸 "only counts 門迫, not 門制" |
| Plates | 天盤 = guest/visible | 道家: 地盤 matters more than 天盤 (the hidden outweighs the visible); 天盤 = personality/what has surfaced, 地盤 = inner world/what is coming |
| 用神 | 日/時干 + topic symbols; 乙/庚 for marriage | 日干 → 時干 → 第三用神; kinship by stem polarity and 合干 (§3.4); seat direction, 報數, 年命 支 palace |
| Moving through the chart | rarely | **翻宮**: from a 用神's 天盤 stem, find the same stem on the 地盤 → the previous state; take the 地盤 stem under the 用神, find it on the 天盤 → the next state (up to three steps each way). **轉宮** when the 用神 is void, two people share a palace ("人壓人"), or person and matter share a palace ("人壓事") |
| Void | 空亡 = empty/later filled | mirror: read the opposite palace; then 轉宮 |
| 應期 | many rules (§12) | "非冲即填" — when the 用神 palace is clashed from the opposite palace or its time arrives (填); 填 is stronger than 冲 |
| Remedies | none (classical 術奇門) — advice = timing, direction, 主客 | extensive 化解/布局 (拆、補、移、換、合、通關, 行為風水, 符咒, 九字, 罡步) — treat as traditional practice only (`topics.md`) |

**轉宮 mappings** (李羽宸; 道家陰盤):
- **深挖** (asker physically present) — "先天的後天位": go to the 後天 palace of the trigram that occupies this
  location in the 先天 arrangement: 坎→坤2 · 艮→震3 · 震→離9 · 巽→兌7 · 離→乾6 · 坤→巽4 · 兌→坎1 · 乾→艮8.
- **飄移** (asker remote) — "後天的先天位": go to the 後天 palace located where this palace's trigram sits in
  the 先天 arrangement: 坎→兌7 · 艮→乾6 · 震→艮8 · 巽→坤2 · 離→震3 · 坤→坎1 · 兌→巽4 · 乾→離9.
- ⚠ 李羽宸 illustrates 深挖 with 兌→坎 and 震→離 (consistent with the first table) but also with 坤→坎, which is
  the 飄移 mapping — an internal inconsistency; flag it if used.
- If the turned-to palace is also void, stop turning. Final 生克 is still judged from the original palace (道家).
- Not every school turns: 海天 treats void as weakness, not a moved image, and never turns (§7.1).

**入局 / 動處 test (道家陰盤 p.15, 17–18).** 「天機藏在動處」: the four "moving" palaces are the 日干 palace (the
asker's present situation), the 時干 palace (the "vanguard", where they are heading), the void palace (change) and
the 馬星 palace (what they plan to change). Read the four as one cluster first. If the topic 用神 sits in one of them
the matter is live (入局, 坐實); if in none, it is dormant or not imminent.

### 16.1 李聖湘's 平台宮 procedure (陰盤道法奇門 pp.125–132)
- **平台宮 (platform palace)** = the 時干 palace (in 日時奇門, the 時辰 palace): the matter's overall setting.
  Platform 生/比 the 用神 palace → read positively; platform 克/洩/耗 the 用神 palace → it "detonates" (引爆) the
  用神's 四害 → read negatively.
- **本宮 / 對宮 / 隱干宮:** the opposite palace explains the home palace — home clean but opposite with 四害 → the
  用神 is hurt passively (by others); the 隱干's palace shows the channel and what the person cares about most.
- **馬星宮** = the latest state, sudden events, events within the year; force order 馬星 > 時干 > 日干 > 月干 > 年干.
- **來意 / linkage by "shared symbols" (共同符號):** palaces that share a symbol (same stem, star, gate…) are
  linked; if the 馬星 or void palace shares a symbol with the 用神 palace, it shows why they came. The same device
  links partners in relationship questions (more and stronger shared symbols = closer contact).
- **Five steps:** (1) choose the 用神; (2) good or bad — home 四害 → bad; clean home but 四害 opposite → passive harm;
  both clean → the platform relation decides; (3) 來意 (用神 + platform, or 馬星/void via shared symbols); (4) 用神
  strength from the 四綱 (年月日時干) palaces generating/matching it or 克/洩/耗ing it; (5) relations with the other
  palaces in detail.

**Practical policy.** Default to classical 陽盤 reading. If the user asks for 陰盤 or names those teachers, use the
陰盤 board and its conventions above, and keep the 化解 layer as cultural information. Don't mix the two
frameworks' patterns casually — the 道家 book itself warns against forcing 陽盤 格局 onto 陰盤 charts.

## 17. Variant and disagreement register

| Topic | Variants | Handling |
|---|---|---|
| 九星 旺衰 | special 我生旺 rule (烟波; 張志春; 唐頤; 李羽宸) vs ordinary 五行 rule (user's old code) | use the special rule for stars |
| 天乙 | star under 值符 on 地盤 (張志春) vs 值使 (秘笈 鄉會試/借貸) vs 乙奇 as defendant (other books; 張志春 rejects) | default 張志春; state it |
| 門宮 labels | 張志春: 迫 門克宮 · 制 宮克門 · 和 門生宮 · 義 宮生門; 唐頤 趨吉避凶: 制 · 害 · 義 · 和 respectively | reason from elements |
| 乙奇入墓 | 坤2 (全書 烟波 "臨二"; 唐頤 轉運換命 also 乾6) vs 乾6 (陰盤) | flag both; 張志春 accepts both |
| 丁奇入墓 | 艮8 (法竅; 張志春; 陰盤 verse) vs 乾6 (唐頤 趨吉避凶 hour tables, 五行 tomb convention) | default 艮8; mention 乾6 as a variant |
| 擊刑 scope | 天盤 值符 only (法竅; 唐頤) vs any 天盤 儀 (陰盤) | default: any 天盤 儀, strongest when it is the 值符; never 地盤 |
| 白虎猖狂 / 螣蛇夭矫 | 利客 (張志春; 唐頤's own table) vs one 唐頤 sentence "利主不利客" | treat as 利客; likely editing slip |
| 三奇得使 | 烟波 combos include bad 格; 張志春: usable only if the 值使 gate is there too; some authors drop it | low weight |
| 天網四張 | only 癸加癸 (癸亥 in 甲寅旬) (張志春) vs 甲寅 符 癸亥時 at 中5 (法竅) vs any 天盤 癸 by palace height (唐頤) | see `timing-selection.md` |
| 天輔/天顯時 | lists differ (`timing-selection.md`) | — |
| 婚姻 用神 | 乙/庚 + 六合 (陽盤 canon) vs 日干 合干 (陰盤) | name the school |
| 報數 remainder 0 | unspecified | assume 9; say so |
| 陰盤 深挖 example 坤→坎 | conflicts with stated rule | flag |
| 法竅 飛盤 陰遁 deity names | 白虎/玄武 (起時奇法) vs 勾陳/朱雀 (八神行宮圖說) — same slots | engine prints 白虎/玄武; mention the other |
| 月家 三元 | 法竅 (仲→1 孟→4 季→7) vs 全書 (孟→1 仲→7 季→4) vs 唐頤 (孟→1 仲→4 季→7) | default 法竅; `--yuejia`; always name it |
| 門宮 valuation by question type | 經典版 卷七 p.25–26 / 秘笈 p.25–26: 吉凶 → 九星 first, 「星克門吉，門克星凶」; travel/avoidance → 八門 first, 「門克宮吉，宮克門凶」; building/burial/moving → 九宮, 門宮相生 吉, 相克 凶. The travel line reverses the 門迫 doctrine (§6); 全書's 「迫門制其宮為吉」 (`patterns.md` §7.7) is the other witness | keep 門迫 = bad (三元經/烟波, 法竅 「吉門迫制，吉事不成」); report the reversal as a minority text |
| Pillar kinship | standard 年 parents · 月 siblings · 日 self · 時 children vs 經典版 卷二十一 p.78: 年干 ruler/parents, 月干 ministers/uncles, **日干 brothers/friends**, 時干 wife/children/servants (庚 on a pillar stem = harm to that relative; cast separate charts for the other pillars) | keep 日干 = self; note the variant |
| Lawsuit 用神 | 值符 = plaintiff/judge line (topics §6.1) vs 秘笈 訟占 verse p.43: 日干 plaintiff, 時干 defendant, 日支/時支 witnesses, 納音 the judge (the same chapter also makes 值符 the judge) | name the source |
| Visit 主客 day rule | 經典版/秘笈 陰日 天盤星 = me vs 法竅 陽日 天盤星 = them (§11) | use the visit rule only |
| 庚 and 主客 | stem-克 rule vs 張志春's plate hypothesis (地盤 庚 利主, 天盤 庚 利客) (§11) | flag |
| 擊刑 extensions | classical six vs 張志春's stem-pair and day-branch 刑 (§7.4) | mention as untested |
| 始末 | 奇/星/門 = start/middle/end (經典版; 法竅) vs 海天's neighbouring-stem method (§4) | default the classical line |
| Palace strength scale | §5.1 (same = 旺) vs 李羽宸 palace rule (生我 = 旺, same = 相) (§5.4) | state the scale |
| Void meaning | 空 = empty, later filled (classical) vs mirror + 轉宮 (陰盤) vs loss of strength only (海天) | name the school |
| Gate-over-palace hexagram (遁甲穿壬 / 掌中金) | 秘笈 p.87 and 唐頤 吉凶 p.369: gate trigram outer, palace trigram inner (休門 in 離 → 上坎下離 既濟); moving line from the 奇儀 palace number by the 甲己子午九 numbers, removing 6s; 飛爻 = present, 伏爻 = hidden, 互卦 = what follows, 反卦 = the other side | optional 易 overlay; do not mix with 李聖湘's unrelated "奇門穿六爻" remedies |
| 六壬 overlay | 唐頤 吉凶 p.352ff (遁甲穿壬): 月將加時, read which 六壬 神將 sits over the 旬's 奇 | mention as a tradition only |

## 18. Pitfalls and why readings miss

**Why readings miss — 張志春's own list** (神奇之門 p.428–429; he reports wrong readings openly and puts a skilled
reader at roughly 70–80%):
1. The reader: unfamiliarity, fatigue, misreading or mis-casting the chart.
2. School splits that change the board or its weights: 置閏 vs 拆補 (and where to leap); the 小值符 following the
   大值符 vs 劉廣斌's 八神 moving with the 地盤 六甲; star 旺衰 rule; 中5 lodging (坤2 always / 艮-坤 by 遁 /
   法竅 四維); differing 吉凶格 lists. → State the conventions you used.
3. The method's own limits (its "scientific" status is unproven, in his words).
4. Question–time relevance: the chart works best when the person asks about their own pressing matter, or a close
   relative asks; idle, vague or casual questions, or questions about strangers, read poorly.

**Scope limits the authors admit** (張志春 開悟 p.428–431): the same hour gives the same chart everywhere, so 奇門 cannot
tell one city's weather from another's; its 九宮 model (south = fire) was built for the northern hemisphere and does
not transfer to the southern one unchanged; for weather (and anything modern science handles) defer to modern sources.

- Reading 地盤 positions of 日干/時干 when the method calls for 天盤 (or vice versa) — state which.
- Forgetting 甲 → 旬首儀; forgetting 中5 lodging.
- Treating every 凶格 as decisive. Weak/void/tombed bad symbols are toothless; check strength first.
- Over-weighting a single 格 name; most weight goes to the 用神 relationships.
- Using the generic 日干/時干 when a specific 用神 exists (張志春: for ID papers, 景門 outranks 丁 and 時干).
- Mixing 局 methods near 節氣 boundaries; mixing 時空亡 with 日空亡 without saying so.
- Fixing a single exact date; give a window with the rule.
- Reading a lodged (寄宮) 值使/奇 as if it stood in its own palace (§7.8).
- Grave verdicts (illness, death, prison) stated without their recipe and book, or with more certainty than the book
  claims — or, the other way, blurred into vague "caution". Quote the rule and its strength (`topics.md` §4, §6.3).

## 19. 法竅 飛盤 and 年/月/日家 boards — what changes in the reading

**法竅 真飛盤** (`--plate fajiao`; board rules in `paipan-rules.md` §5.3). Read it with the usual layers (用神, 旺衰,
格, 主客, 應期) but note the differences the book itself draws:
- **The center is live.** The nine stars and their stems fly through 中5, so palace 5 has a 天盤 star and stem. The
  寄宮 (陽 艮8 / 陰 坤2, or 四維 by season) repeats them; read that palace with both pairs. 法竅 論飛宮 argues this
  is the point of flying: 轉盤 puts "two stars and two 儀 in one palace" (天芮+天禽 in 坤), which it rejects.
- **No gate in the center, and that direction is closed.** 論中宮用門: 「此方無門，則杜塞不通，不當趨向」 — do not
  send anyone toward the center/寄 position on the strength of its star alone; this is the book's reading of 避五.
- **九神.** 陽遁 勾陳/朱雀, 陰遁 白虎/玄武 in the 5th/6th slots (起時奇法). 法竅 八神行宮圖說 prints 勾陳/朱雀 for
  陰遁 too; the slots are identical, so read the 凶 deity by its slot and name the label used.
- **暗干 (論暗干; `--hidden-stems` adds `hiddenStem` per gated palace).** Each gate carries, as a hidden stem, the 地盤 stem of its home palace
  (陽1: 庚 sits in 震3, home of 傷門, so wherever 傷門 flies it carries 暗庚). Only 庚 and the 三奇 matter: 暗奇 under
  the 用神 star's gate = hidden help inside a bad-looking situation; 暗庚 = hidden obstruction inside a good-looking
  one. Derive it from the JSON: find the gate's home palace (休1 死2 傷3 杜4 開6 驚7 生8 景9) and take its
  `earthStem`. Only read it in the palace of the main star (「重在主星之下…落在餘宮，則勿論矣」).
- 法竅's 天網 (六癸 hours) and 游三避五 are defined on this board (`timing-selection.md` §9).

**年家 / 月家 / 日家** (`--scope year|month|day`; `paipan-rules.md` §7). The board is built like a 時家 board from
the year, month or day pillar and judged the same way: 「吉凶的判斷和時家奇門的方法一樣」 (唐頤 吉凶占斷 p.40).
- **What they are for.** Two uses. (1) **The state of the country and the world**: 年家 「主要是應用於國家大事」
  (唐頤 吉凶占斷 p.39); 「一般用於國事，國運，一年的國家吉凶禍福，風調雨順否」, 月家 for national affairs too (海天
  遁神 p.16). (2) **Directions**: 「審其方向，得奇門到者吉」 (全書 年家); 月家 「看方向，得奇門，到大利」; 日家
  「三吉門到方便出入行事吉」. 法竅 論年奇法 reads the 值符 and 值使 over the 行年 — here the year being used and its
  palace, not a person's 行年 (§3.3) — for 天上三奇 and the 開休生 gates. 唐頤: 時家 is the most important and most
  used, then 日家; 年/月家 are rarely used. 唐頤 also gives 年家 / 月家 a 紫白 star set (一白 … 九紫, p.40, p.411):
  not computed.
- **No book prints a worked 年家 or 月家 reading.** For the year's fortunes the classical texts cast a **立春 chart**
  (a 時家 board at the 立春 moment: 「以立春時刻日建起看天地二盤以決之，看奇吉落於何宮，以九宮分野定之」, 法竅
  占歲中豐歉 p.94; on 立春 day, 「嘗以本年立春過宮之日布局，使符用星就九宮分野，以辨吉凶」, 全書 推九星分野 p.60;
  `cn terms --year Y` gives the moment (UTC and Beijing time); cast `cn qimen --date --time --tz` with that moment in
  the capital's local time, or the user's place), and 張志春 reads national events
  from **question or event charts** (神奇 pp.372–381; 開悟 pp.181–221). In a world year reading, read the 年家 board
  and the 立春 chart; say which statement comes from which.
- **Reading a year (年家 board or 立春 chart) for the world:**
  1. *The whole:* 伏吟 / 反吟 (§7.5; 張志春 reads a 九星反吟 board as 「九星代表天時，…逆天而行」, 神奇 p.375), and
     where 值符 and 值使 stand and how strong they are (§5, §8).
  2. *Where good and bad fall:* 「看奇吉落於何宮」 (法竅 p.94); 「隨其善惡所到之方，定人民災祥歲時豐儉，人事得失，
     旱潦兵火」 (全書 p.60): the palaces with 三奇 + 吉門 are the regions and directions that fare well, the 凶 ones
     those that suffer, by compass bearing from the capital or the user's place.
  3. *Hazards by palace* (法竅 占所任地方 p.96; 唐頤 p.443): 「以禽落宮為帝畿」 (天禽's palace = the capital);
     開門 with 天蓬 = 盜賊; 庚 = 兵亂; 丙 / 壬 = drought / flood; 「不犯此者平安」.
  4. *Harvest:* 「以天任落艮震宮，主豐，不落者，為歉」 (法竅 占禾稼 p.94; 唐頤 p.505, who adds 青龍 / 六合 for
     「四民樂業」); crops: 法竅 傷門 = wheat, 生門 = grain, 唐頤 the reverse (VARIANT). 死傷杜驚 on the 日干 palace =
     locusts (法竅 p.94). Their drought / flood signs use 六壬 terms (貴神, 月將) that the board does not have.
  5. *The actors:* the head of state = 值符 (張志春: 「應以值符…為用神」 for a president, 開悟 p.181; 乾6 「在國家為
     國君」, 神奇 p.111; 「以歲干為天子」, 法竅 p.95); the social climate = 年干 (「年干代表社會大形勢」, 李聖湘); the
     people = 月干 (「月干甲代表美國人民」, 開悟); parliament or office = 開門; agreements and news = 景門. In 國事
     地盤 = 主, 天盤 = 客 (法竅 p.84, quoting 奇門一得). War: 值符 = the defender, 庚 = the attacker, 「凡值符落宮剋
     六庚落宮，則主勝，反之則客勝」 (張志春 神奇 p.372; §11).
  6. *Timing:* 應期 from the 值使 palace (§12); for later years, each year's 年干 against the actor's palace (神奇
     p.375).
  Give the year's tone, the regions or directions that fare better and worse, and the hazards and harvest signs the
  board shows, each with its sign. Where the books give no rule (the economy, markets, named countries outside China),
  say so and give none.
- **Limits.** The books' 分野 map the palaces to ancient Chinese provinces (全書 p.60; 法竅 p.62, p.54); for other
  places use compass bearings and say it is an extension. 張志春 warns that the 九宮 model is centred on China and
  the northern hemisphere, 「不可能放之四海而皆準」 (開悟 p.430). For weather give the signs (`topics.md` §8) and defer
  to forecasts.
- **Priority.** 「年吉不如月吉，月吉不如日吉，日吉不如時吉」 (法竅 論超接置閏; 全書; 唐頤). A good 時家 hour beats a
  bad 年/月 background; when choosing, pick the day with 日家 and then the hour with 時家 (`timing-selection.md`).
- **A person's year ahead.** On the 年家 (or 月家) board: which directions carry 三奇 + 吉門, where 值符 and 值使 sit,
  and the 格 in the asker's 年命 palace. This is background and direction, not events: the books give no rules for
  reading a person's events from the 年家 board.
- **Not the same as a personal yearly chart.** The 年家 board is one board for everyone that year. The personal
  "year-luck" chart of 張志春's students (a 時家 chart cast at the start of the year, read from the 日干) and
  year-by-year tracking on a birth chart are in `life-and-annual.md`.
- **Markers follow the driving pillar.** 旬空 and 驛馬 are from the year/month/day pillar (`voids.<scope>`); the
  hour-only checks (五不遇時, 時墓, 天顯時) are not applied.
- **月家 is school-dependent** (three 元 rules); always say which (`ju.rule`). 日家 here is 法竅's 論日奇法 board,
  not the separate 120-局 日家奇門 of 全書/唐頤 (休門 every 3 days, its own nine stars 太乙…, 黃黑道), which is
  not computed.

## 20. Sources

| Tag | Book | Local file (`.cache/text-qm/`) |
|---|---|---|
| 秘笈 | 奇門遁甲秘笈大全 (attrib. 劉伯溫; classical) | 奇门遁甲秘笈大全.md.txt / .pdf.txt |
| 經典版 | 奇門遁甲（經典版） (classical, parallel canon) | 奇门遁甲（经典版）.md.txt |
| 全書 / 烟波 / 符應經 | 奇門遁甲全書 (incl. 烟波釣叟歌, 遁甲神機賦 p.21–22, 遁甲符應經 p.74–94) | 奇门遁甲全书.md.txt |
| 法竅 | 錫孟樨《奇門法竅》(Qing) — 論應期, 論空亡, 論五陽時, 卷四 論應候先後/生克/克應 (p.84–91) etc. | 奇门法窍-飞盘奇门要诀秘法.md.txt |
| 張志春 神奇之門 | 張志春《神奇之門》(c. 1998–99: prefaces dated Sept 1998, latest case July 1998; the 後記 places it after 《未知之門》, 1993) — 中編 ch.4–6, 下編 cases, ch.16 人生機遇 p.395–398, accuracy p.427–430; phone-time casting (按打電話時間起局, e.g. pp.186, 191, 234) | 张志春-神奇之门.md.txt |
| 張志春 開悟 | 張志春《開悟之門》(c. 2003) — ch.4 判斷/應期 (failure-type timing worked case pp.128–129), ch.5 人生命運古文詳解, 下編 Q&A and 錯例 (local time p.408; letters cast by their written/stated time pp.254, 298, 410; one chart for three askers pp.435–440) (PDF = printed + 28) | 张志春-开悟之门.md.txt |
| 唐頤 吉凶占斷 | 唐頤《奇門遁甲大全：吉凶占斷》ch.5 占斷 | 奇门遁甲大全：吉凶占断.md.txt |
| 唐頤 趨吉避凶 | 唐頤《奇門遁甲大全：趨吉避凶》(陰遁 hour charts) | 奇门遁甲大全：趋吉避凶.md.txt |
| 唐頤 轉運換命 | 唐頤《奇門遁甲大全：轉運換命》ch.2 諸格 | 奇门遁甲大全：转运换命.md.txt |
| 李羽宸 | 李羽宸·黃恆堉《陰盤奇門遁甲》 (起局時間 p.175; 轉宮 p.142, 深挖/飄移 pp.184–185; 遠程問測 pp.187–200) | 李羽宸-黄恒堉-阴盘奇门遁甲.md.txt |
| 李聖湘 | 李聖湘《陰盤道法奇門》 (body-mark and clothing reading pp.289–292; 一局多斷 p.200) | 李圣湘阴盘道法奇门.md.txt |
| 道家陰盤 | 子辰《道家陰盤奇門遁甲理論與化解應用》 (遠測 月干 p.24; 年命 for calls/letters, 報數/編號 pp.26–27) | 道家阴盘奇门遁甲理论与化解应用.md.txt |
| 海天 遁神 | 海天《奇門遁神（印刷版）》(2017; 陽盤 with the author's own 能量/日課 system; case re-readings pp.119–153, 女測父病 timing pp.124–126; 代測 用神 p.153; PDF = printed + 10) | 奇门遁神印刷版.pdf.txt |
| interp.md | user's QMDJ project `docs/interpretation.md` (+ `interpretation/topics.ts`, `judge.ts`) | ~/Documents/projects/qiMenDunJia/ |

Quoted via 張志春: 奇門一得, 奇門統宗, 遁甲演義 (四庫). Quoted via 法竅: 奇門大全, 奇門大成, 奇門一得, 奇門統宗.
Page numbers (p.N) are PDF pages of the paged copies in `.cache/text-cn/qimen/*.txt`. OCR notes: 唐頤 tables contain character errors (e.g.
"天丙星" for 天芮, "乙命" for 乙奇); 李羽宸 chart grids are badly garbled in OCR — rules above were taken from the
prose, not the grids.
