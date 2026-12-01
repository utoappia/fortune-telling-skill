# 奇門遁甲 (Qi Men Dun Jia) — method guide

The calculator is `cn` (`qimen`, `qimen-select`, `calendar`). The knowledge files in
`references/` are distilled from the author's library: 唐頤 大全, 張志春 神奇之門/開悟之門, 奇門法竅, 全書, 秘笈, 經典版,
and the 陰盤 books of 李羽宸, 李聖湘 and the 道家 school. The default board rules match the user's earlier engine,
which was validated against about 1,000 printed charts.

## 1. What Qi Men is used for
- **占斷 (divination):** cast a chart for the moment a question is asked, or the event moment, and judge the
  outcome. Typical questions: "Will I get the job?", "Is this deal good?", "Where is my lost item?".
- **擇時擇方 (choosing time and direction):** scan upcoming hours for the best 時辰 and compass direction for a
  purpose such as travel, moving, a negotiation or an exam.
- **年命 / personal charts:** a minority use. Some authors read a birth-time chart (終身局 / 陰盤 終生盤), track a
  life year by year, use 行年, or cast a personal chart at the start of the year (年運局). See
  `references/life-and-annual.md`, which also sets out the authors' own limits. For a full life reading, 八字 and
  紫微 are the main tools. The 年命 and 行年 used in ordinary questions are in `method.md` §3.3.
- **Longer horizons (年家/月家/日家):** the books build the same board from the year, month or day pillar
  (`--scope year|month|day`). 年家 gives the background of a whole year (state and large affairs in the books;
  use it for a "year ahead" overview), 月家 a month, 日家 a day. For the world, read the 年家 board with a 立春 chart
  by the step-by-step reading in `method.md` §19 (regions, hazards, harvest, the actors). The books rank them 「年吉不如月吉，月吉不如日吉，
  日吉不如時吉」: 時家 is the main tool and the finer scope wins when they conflict (`method.md` §19).

## 2. Workflow: answering a question
1. Get the **question** in one concrete sentence, plus the **asker's location and time zone**, and the asker's
   birth year if possible (年命). Use the moment the question is first clearly asked (`method.md` §2.1). For a
   question sent by message, or from another time zone, cast for when it was sent, in the asker's zone (`method.md`
   §2.4); for a question about someone else, see `method.md` §2.5. For a birth chart or a personal year-ahead chart, see
   `references/life-and-annual.md`.
2. Run `cn qimen --date YYYY-MM-DD --time HH:MM --tz <zone>`. With no date it uses the current moment, still in the
   time zone you pass. The default is 轉盤 + 拆補 時家; state it. Add `--birth-year Y --sex m|f` when you have the
   asker's birth year: the JSON then gains `nianMing` (本命 and both 行年 rules located on the board, `method.md` §3.3).
   Add `--hidden-stems` to see each gate's 暗干 (法竅 論暗干, `method.md` §8, §19). For a year/month overview add `--scope year` or
   `--scope month`; for "what is this day like" add `--scope day`.
3. Choose 用神 with `references/method.md` (用神 tables) and `references/topics.md`. 日干 is the asker and 時干 is
   the matter; there are topic-specific symbols such as 開門 for a job or 生門 for money.
4. Judge each relevant palace:
   - gate, star, deity, 天盤/地盤 stems and the stem-pair 克應 (`patterns.md`);
   - 旺衰 (`method.md`);
   - flags: 空亡, 入墓, 擊刑, 門迫, 驛馬.
5. Weigh the 主客 relationship and timing (應期), then answer: yes/no or the trend, timing, and what the person can
   do. Keep the board's reasons to yourself unless asked (`../SKILL.md`, "Presenting the answer"). Use the checklist in `method.md` and phrase things with `topics.md`.

### 2.1 Common questions — where to look
Everyday questions are often casual ("does he like me?", "A or B?"). Turn each into one concrete sentence (step 1),
then go to the playbook. `T` = `references/topics.md`, `M` = `references/method.md`.

| The user asks… | Main 用神 / device | Go to |
|---|---|---|
| "畫出盤 / show the board as a picture" (or alongside any reading) | `cn qimen-chart <same flags as qimen> --out <name>.svg [--theme dark] [--title "…"]` — hand the user the SVG path | South on top; 神 top, 星 + 天盤干 middle, 門 + 地盤干 bottom; pills mark 值符/值使, 空亡, 驛馬, 擊刑, 入墓, 門迫, 伏吟/反吟, 本命/行年; 隱X = 陰盤 隱干 (`--system yin`), boxed 暗X = 法竅 暗干 (`--hidden-stems`) |
| "Does he/she like me?", "should I confess?" | direction of 生 between the two sides, 六合; 主客 for "act or wait"; read the asker's side | T §3.5, §3.3 |
| "Will we get together / marry?", "should I marry them?" | 乙/庚 or 合干, both 年命, 六合 | T §3.4, §3.6 |
| "When will I meet someone / marry?" | the 六合 palace filling or clashed; the 太歲 year | T §3.7 |
| "Will we get back together?" | the ex = the 日干's 合干; void → "not yet" | T §3.8 |
| "Is my partner cheating?", "there's a third party" | **consent first**: asker's palace, 六合 and options only | T §3.9, §16 rule 4 |
| divorce, separation | 乙/庚 opposite, 六合 + 白虎, 丁 = the certificate | T §3.10 |
| same-sex couple | 六合 + partner's 年命 or 合干; say you are adapting | T §3.11 |
| "A or B?", "should I do X or not?" | one chart; give each option a symbol, direction or number first | T §0.6 |
| starting a business, opening a shop, launch day | 開門 + 生門/戊 + 日干; date via `qimen-select --purpose business` | T §1.5; this guide §3 |
| investment, shares | 生門 vs 戊; no stock-picking recipe in the books | T §1.6 |
| renting / letting a flat or shop | 日干 vs 時干 (the dwelling or tenant) | T §1.7 |
| job interview | exam frame (天輔, 丁, 景門, 年干) + 開門; 年命 for big moves | T §2.5 |
| contract, signing | 景門/丁 (paper), 六合 (deal); void → sign when the void is clashed | T §9.4 |
| emigration, visa, passport, residence | 開門 (the door), 景門/丁 (documents), 年干 (approving authority), 年命 | T §5.5 |
| asked by text/e-mail, from another city or country | cast for when the question was sent, in the **asker's** zone | M §2.4 |
| asking for a friend, child, parent | kinship stem + the subject's 年命; consent for private matters | M §2.5 |
| several questions, or several people, in one hour | one board, each question with its own 用神 / 年命 | M §2.2 |

## 3. Workflow: choosing a good time and direction
1. Run `cn qimen-select --from YYYY-MM-DD --to YYYY-MM-DD --tz <zone> --purpose <purpose> [--top 8]`. Purposes:
   travel, business, job, request, romance, money, move, exam, publicity, contract, hide, debt, competition, legal,
   general. Options:
   - `--direction N|NE|E|SE|S|SW|W|NW|北…|<palace 1-9>` when the direction is fixed (moving house, a set
     destination). **Ask for it** for moves and trips: the bearing from the current home to the new place or
     destination. Then only that palace is scored, and the job becomes finding the best *time*.
   - `--hours 07-21` keeps only 時辰 whose midpoint (local clock) falls inside the window. Use it for waking hours,
     office hours or a fixed schedule. A window like `22-06` wraps past midnight.
   - `--lon <deg> --true-solar` builds the boards by true solar time. Each candidate's `time` label still gives the
     local-clock window, e.g. `午時 2026-12-01 11:52 – 13:52 (local clock) [true-solar 12:00 ±1h]`.
   - `--factors all|hourstem,qigong,guxu,shike,jigong` adds optional book factors (off by default; echoed as
     `factors`): `hourstem` = 時加六X purpose fit ±1 (`timing-selection.md` §9.10); `qigong` = 三奇臨宮 ±1 by palace
     (`patterns.md` §6.8; disputed cells score 0); `guxu` = +1 for the 虛 direction, 背孤擊虛, `competition` only
     (§9.11); `shike` = −1 for 時干克日支 (`method.md` §7.7); `jigong` = −1 when the 值使 is lodged from 中5 (§7.8).
   - Unknown `--purpose` or `--factors` values are rejected.
2. The engine applies `references/timing-selection.md` stages B and C:
   - hour filters (rejects 五不遇時 and 天網四張; penalises 時墓, 伏吟/反吟, 值符擊刑; bonuses for 天顯時, 玉女守門,
     五陽時). The +2 天顯時 (which also forgives the 伏吟) goes to the 孟甲 and 季甲 hours only; the two 仲甲 hours
     (甲子 on 甲/己 days, 甲午 on 丙/辛 days) get `0 刑德在門` instead (符應經: withdrawal only) and keep the bonus only
     for `--purpose hide`. 孟甲 hours carry a `0 孟甲 利主` hint and 季甲 hours `0 季甲 利客` (timing-selection B12);
   - palace exclusions (空亡, 門迫, 擊刑, 三奇入墓, severe 凶格);
   - palace scoring (gate, 奇, 吉格, deity, star, seasonal strength, palace–gate relation).
   - `--scope day` ranks **days** instead (日家奇門, one board per local date, window up to 366 days; only the
     伏吟/反吟/值符擊刑 day checks and the palace scoring apply). Use it to pick the day, then rerun the default hour
     scan on that day to pick the 時辰 (法竅: a good day plus a good hour; the hour decides).
   - `--plate fajiao` / `--center ..` score the 法竅 flying board or a different 寄宮 instead of the default.
3. Stage D, personalisation: add `--birth YYYY-MM-DD [--birth-time HH:MM] [--birth-tz Z] --sex m|f` (or
   `--birth-year Y --sex m|f` when only the year is known: 年命 + 行年, no 日干). Each candidate then shows
   `personPalaces` (日干 / 年命 / 行年 on the 天盤; 甲 → 旬首儀) and `personFlags` (空亡, 入墓, 擊刑 by the native's own
   branch, 門迫, gate, 日干 with 白虎/螣蛇/玄武), and every direction gets `宮生/比和/宮克 日干宮・年命宮` points; a direction
   that 克s the asker's palace with a 凶門 is dropped (秘笈 占出行; `timing-selection.md` §6). Without a birth date,
   apply stage D yourself with `cn qimen` for that hour. Present 3–5 options with direction, 時辰 range and
   practical caveats, plus one fallback (reasons only on request).
4. **Pick a good day first?** For almanac-style day choice (黃道吉日, 建除, 二十八宿, 沖煞) run `cn zeri --from … --to …
   --tz … --purpose … [--birth … --sex …]` (`../shared/zeri.md`), or `qimen-select --scope day` for the 日家 奇門 view;
   then scan the hours of the chosen day here.

## 4. Reading the JSON (`qimen`)
- **`scope`** (only for 年/月/日家): which pillar drives the board. 符 follows that pillar's stem and 使 its branch;
  `xunShou`, `voids` (keyed `year`/`month`/`day`), `horse` and `zhiFu`/`zhiShi` then refer to that pillar.
- **`pillars`:** year from 立春, month from 節, day, and hour.
- **`ju`:** 遁, 局 number, method, 節氣 and 元, and the 符頭. With `zhirun` it adds 超神 days and whether a leap
  (置閏) applies. For 年/月/日家: `method` 年家/月家/日家, `yuan`, the `rule` used (月家 also `blockYear`, the 甲/己
  year of its 60-month 元; 日家 also `term`).
- **`plate`:** 轉盤, 飛盤 (唐頤 naming) or 法竅飛盤. **`center`** (with `--center` or `--plate fajiao`): the 寄宮 rule
  and palace.
- **`xunShou`:** the hour's 旬首 and the 儀 it hides under (e.g. 甲寅癸).
- **`zhiFu`, `zhiShi`:** the duty star and duty gate, and the palace each has moved to.
- **`voids`:** 空亡 for the hour and the day. **`horse`:** 驛馬.
- **`input`:** UTC, offset, `localDate`, `timeMode`, `effectiveTime` and `timeChecks` (true solar time, offset and
  warnings when `--lon` is given). If a warning says the 時辰 may change, say which hour you used.
- **`globalPatterns`:** 五不遇時, 時干入墓, 天顯時格 (followed by its 符應經 三甲 class: 仲甲 刑德在門 / 孟甲 利主 / 季甲
  利客), 時干克日支 (法竅 論日干時支, `method.md` §7.7), 伏吟, 反吟, 門伏吟/門反吟 (the 值使 gate is in its home palace or
  the opposite one, which moves every gate with it), and 值使寄宮 (轉盤: the 值使 reached 中5 and is lodged, 「寄宮終非
  正位」, §7.8).
- **`nianMing`** (with `--birth-year --sex`): `benMing` (birth-year 干支) and `xingNian` under both rules (全書 fixed
  丙寅/壬申; 張志春 by birth 旬), each with the 天盤 `symbol` (甲 → 旬首儀), `heavenPalaces` and `branchPalace`;
  `nominalAge` is the 虛歲 from the chart's 立春 year. Give the birth year as the year of the birth year pillar
  (the previous year for a birth before 立春).
- **`hiddenStem`** (with `--hidden-stems`): on each gated palace and on `zhiShi`, the 法竅 暗干 = the 地盤 stem of
  the gate's home palace. The 值使's 暗干 is always the 旬首儀 (暗庚 in the 甲申旬). Read only 暗庚/暗奇 under the main
  star's gate.
- **`palaces[1..9]`** (Luo Shu: 1 坎 N, 8 艮 NE, 3 震 E, 4 巽 SE, 9 離 S, 2 坤 SW, 7 兌 W, 6 乾 NW, 5 center):
  - `heavenStem` / `earthStem`. `extraHeavenStem` is the center stem travelling with 天芮/天禽 (with the star of the
    寄宮 under `--center gen-kun|siwei`); `extraEarthStem` in the 寄宮 (坤2 by default) is the center 地盤 stem.
  - `star` (`(禽)` marks 天禽 riding with 天芮), `gate`, `deity`;
  - **法竅飛盤 only:** palace 5 has its own `heavenStem` and `star` (the nine stars fly through the center), and the
    寄宮 palace repeats them as `extraHeavenStem` / `extraStar`. Palace 5 still has no gate or deity. Read the 寄宮
    palace with both its own and the lodged star/stem. 九神 names: 勾陳/朱雀 in 陽遁, 白虎/玄武 in 陰遁.
  - `flags`: 值符, 值使, 旬空, 驛馬, X擊刑, X入墓, 門迫, 星/門 伏吟/反吟.
- **`centerNote`:** shown when the 值使 reached palace 5 and was lodged in the 寄宮 (坤二 by default). Under 法竅飛盤 it
  also flags 逾六/逾四 (a 值使 count that lands on 5 moves on to 乾6 in 陽遁, 巽4 in 陰遁), a 值符 star flying into the
  center, and the experimental case of a 旬首 in the center.
- **Drawing the board** (south at top): row 1 = 4 9 2, row 2 = 3 5 7, row 3 = 8 1 6.

## 5. Conventions and variants

| Item | Default | Alternatives |
|---|---|---|
| Scope | 時家 (hour pillar) | `--scope day|month|year` (日家/月家/年家; `paipan-rules.md` §7). 月家 局 is school-dependent: `--yuejia fajiao` (default) `|quanshu|tangyi` |
| Plate | 轉盤 | `--plate fei` (唐頤 九神 naming: 勾陳/朱雀; board unchanged). `--plate fajiao`: the true 法竅 飛盤 (飛宮) of 錫孟樨 (`paipan-rules.md` §5.3); default 寄宮 陽艮八/陰坤二 |
| 局 method | 拆補 | `--method zhirun` (置閏, bigfishmarquis-compatible, leaps when 超神 > 9 days; 古今圖書集成 leaps at exactly 9), `--method maoshan` |
| System | 陽盤 | `--system yin` (陰盤; 局 = 年支+月+日+時支 mod 9, year branch from the 立春 year) |
| Center palace | 值符/值使 → 坤二, both 遁 (轉盤) | `--center gen-kun` (陽艮八/陰坤二), `--center siwei` (法竅 寄四維 by season), `--center kun2`; see `paipan-rules.md` §4.6. The 寄門-by-節氣-triad variant (法竅 論中五) is not computed |
| 子時 | 23:00 starts the next day | `--late-zi` |
| Time | civil clock in the asker's zone | `--true-solar --lon` (the books don't discuss true solar time; state your choice). Pass `--lon` anyway: if `timeChecks` reports an offset over 30 min, or warns that the 時辰 changes, mention both |

Near a 節氣 boundary, or within about 10 days before 冬至/夏至, warn that 置閏 or 茅山 users may get a different 局.

## 6. Reading policy
Follow the reading policy in `../SKILL.md`. Every topic is answered from the books' rules, including death, lifespan,
illness, pregnancy, infertility, accidents, sentencing and detention: keep the book's own wording and confidence
(don't soften it, don't add certainty), name the book and recipe only when asked how, mention school disagreements
when they change the answer, and end each reply with the
reference-only reminder (plus "consult a doctor" for health, "consult a lawyer/adviser" for legal or money matters).
Where to find the recipes: illness, doctors, pregnancy and lifespan in `topics.md` §4; sentencing and detention in
§6.3; birth-chart family, health and death-dating lines in `life-and-annual.md` §4.7–§9. In addition:
- Missing persons and anyone in danger: police or emergency services first; a crisis comes before any reading.
- Never advise delaying, refusing or replacing medical treatment. The books' herbal formulas may be passed on only as
  tradition, with the remedy framing in `../SKILL.md` ("Traditional remedies are reported, not prescribed").
- Third parties: no reading of someone else's health, lifespan, fidelity or criminal matter without their consent; no
  accusations from theft or crime charts. For a crush, partner or ex, read the asker's side, the relationship (六合)
  and the asker's options (`topics.md` §3.3, §3.9); asking "for a friend" doesn't remove the need for consent.
- Business, investment, contracts, emigration and divorce: end with "consult a lawyer / licensed financial or
  immigration adviser"; never give trade signals, and never suggest skipping a legal step because of a chart.
- 化解/轉運 and rituals: describe them as cultural tradition when asked about remedies; never something to buy, never a
  guaranteed fix, no fear-based selling.
- Don't frighten people with a 凶格 on its own: give the rule, its weight in the whole chart, and 張志春's point that
  吉凶 are relative.
Details: `topics.md` §16 (agent rules) and §15 (phrasing), `life-and-annual.md` §10.

## 7. Reference index

| File | Contents |
|---|---|
| `paipan-rules.md` | Complete 排盤 algorithm, 局 tables, 拆補/置閏/茅山, 轉盤/飛盤/法竅飛盤/陰盤/刻盤, 年/月/日家, markers, worked validation charts |
| `symbols.md` | 九宮, 八門, 九星, 八神, 三奇六儀, stems/branches 類象, 長生 by palace |
| `patterns.md` | 十干克應 (all stem pairs), 八門克應, 吉格/凶格 with exact conditions, engine flags vs book definitions |
| `method.md` | Casting (incl. remote askers, time zones, asking for someone else), 用神 (incl. 年命/行年), 旺衰, the four harms, 值符/值使, 主客, 應期, 方位, judgement checklist, worked example, 陰盤 vs 陽盤, variant register, why readings miss, reading 法竅 飛盤 and 年/月/日家 |
| `life-and-annual.md` | Birth-time charts (陽盤 占人生貴賤 incl. family/health/lifespan lines; 陰盤 終生盤), life-period schemes and 道家 大限關口, year-by-year tracking incl. illness/death dating, the personal yearly chart (年運局), policy checklist |
| `topics.md` | Playbooks: choice questions (A or B), wealth/opening a business/investment/renting, career/exams/interviews, relationships (feelings, marriage, getting back together, third parties, divorce, same-sex couples), illness/doctors/pregnancy/lifespan, travel/moving/emigration and visas, lawsuits/sentencing/detention, lost items/people, weather, negotiation/contracts, choosing times, remedies (as tradition); phrasing; agent rules |
| `timing-selection.md` | 擇時擇方 algorithm (the basis of `qimen-select`), gate-by-purpose, 四吉神 tactics, compass sectors |
| `../shared/zeri.md` | 擇日 almanac day selection (`cn zeri`): 建除, 黃道/黑道, 二十八宿, 沖煞, 神煞, personal 八字 checks |
