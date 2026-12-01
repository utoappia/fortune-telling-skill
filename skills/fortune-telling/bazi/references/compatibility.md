# Compatibility (合婚) and other pairings

Use this file when a user asks whether two people suit each other: a couple (合婚), business partners, parent and
child, friends or colleagues. It expands the short 合婚 bullet in `topics.md` §4. Year-branch-only matching ("Are 鼠
and 馬 compatible?") is in `zodiac-and-taisui.md` §5; start there when only birth years are known.

Contents: §1 ground rules · §2 running the engine for two people · §3 the full-chart method, step by step · §4 the
traditional 合婚 methods in the library · §5 worked example (培訓資料 合婚命例) · §6 other pairings · §7 report pattern
· §8 pitfalls · Sources.

Page numbers are **PDF pages** of the extractions (as in `../../book-notes/bazi/INDEX.md`); 三命通會 is cited by
section and 3000-character chunk. Most of the explicit 合婚 rules come from one source, the 涵辰-school course
《八字培訓資料》 (ch.11 §9–10, pp.143–147); the classics and 陸 / 林 supply the principles behind them.

## 1. Ground rules

- **Consent.** Run the other person's chart only with their agreement, or with data they chose to share for this
  purpose. Without it, keep to the asker's own chart: how they relate, what they look for, their own marriage
  picture (`topics.md` §4). Private matters of the other person (health, fidelity, lifespan) need their consent
  (`../SKILL.md` reading policy; `topics.md` §10).
- **Never pass / fail.** The library's own 合婚 text says the charts are only part of it: first weigh age,
  personality, interests, education, family background (培訓資料 p.145), and "婚姻生活美滿與否是兩個人共同營造的"
  (p.147). Report "how you complement each other, where you may rub, which periods need care". Never "you should not
  marry" or a score out of 100.
- **Give the old wording with its source** when a rule is harsh ("莫婚", "必成不幸之怨偶", "生離死別"), with the
  book's own exceptions next to it and the dissent (§4). Do not add certainty the books don't claim.
- **Same-sex couples, unmarried partners.** The books are written for husband and wife. The structural checks
  (用神 exchange, day pillars, luck alignment) apply to any two charts; the 夫星 / 妻星 rules assume the classical
  sex-based star (men 財, women 官殺). Say so, and lean on the structural checks. (Synthesis: the library is silent.)
- **End** with the reference-only reminder; for health or fertility questions add "consult a doctor", for money or
  legal matters between partners a lawyer or financial adviser.

## 2. Running the engine for two people

The engine reads one chart at a time; you compare the two outputs by hand.

```
cn bazi --sex m --date YYYY-MM-DD --time HH:MM --tz <zone> --lon <deg> [--luck-count 10]
cn bazi --sex f --date YYYY-MM-DD --time HH:MM --tz <zone> --lon <deg> [--luck-count 10]
```
Add `--year YYYY` to look at one year for both; `--no-hour` when a time is unknown (then the hour-branch rule in
§3.3 is skipped). Resolve places with `cn geo --q <city>`.

Fields used (real names in the JSON):

| Field | Used for |
|---|---|
| `pillars[]` → `ganzhi`, `stem`, `branch`, `tenGod`, `hiddenStems[].tenGod`, `nayin` | the four pillars of each; day stem and day branch (spouse palace) |
| `dayMaster` → `stem`, `element`, `seasonState` | the two day masters |
| `strength` → `verdict` (身強 / 中和 / 身弱), `grade`, `percent` | the strength pairing (§3.4) |
| `usefulGodCandidates` → `fuyi.favourable[]` / `fuyi.unfavourable[]` (`element`, `group`), `tiaohou.stems[]`, `tiaohou.climate` | each one's 用神 and 忌神. There is **no single `usefulGod` / `yongShen` field**: pick the 用神 from the candidates as `strength-and-useful-god.md` §6 says, for each chart, before comparing |
| `pattern.candidates[]` | each 格局, so that neither partner's chart "breaks" the other's (§3.4) |
| `elementCounts.weightedPercent`, `elementCounts.tenGodGroups` | which element or ten-god group is excessive or missing |
| `interactions[]` | each chart's own natal 沖 / 刑 / 合, especially on the day branch |
| `luck.pillars[]` → `ganzhi`, `startYear`, `endYear`, `startAge`, `flags` | aligning the two sets of 大運 (§3.5) |
| `annual` (with `--year`) | a shared year: `ganzhi`, `flags`, `interactions` for each |

Relations between the two charts are not in the output: work them out with the tables in `fundamentals.md` §7–§8
(五合 甲己 乙庚 丙辛 丁壬 戊癸; 沖 甲庚 乙辛 丙壬 丁癸; branch 六合 / 三合 / 沖 / 刑 / 害). The ten god of the partner's
day stem as seen from your day master: same derivation as `ten-gods.md` §1.

## 3. The full-chart method, step by step

Read each chart alone first (strength, 用神, marriage picture: `topics.md` §4). Then compare in this order. 培訓資料
ranks the 用神 exchange highest ("最上乘之吉配婚", p.143), and the 合婚 case studies (pp.146–147) argue mainly from
用神 and luck; the branch rules come after.

### 3.1 Each one's 用神 in the other's chart (the main test)
- 培訓資料 (p.143, 法訣 四): the best match is when the two share the same 病 (the same excess) or the same 喜, or
  when their 用神 elements complement each other. It grades four outcomes: mutual help; only one helps the other;
  no help but no harm; no help and harm ("離婚分居").
- Its checklist (p.144, 方法 4): the two 用神 generate each other; one's 忌神 is the other's 用神 (good for one side);
  one's 忌神 is controlled by the other's chart (good for one side); neither chart breaks the other's 格局; together
  they do not hurt the 子女星 (官殺 / 食傷) of either; characters "不求相同，但求嚙合"; their life spans roughly
  match; **their 大運 should supply each other's 用神**.
- 五行損益配法 (p.145): pair excess with its cure — a man whose 木 is the 病 with a woman strong in 金; "命局能相互
  中和" (p.144, 方法 7). The reverse warning (p.145): do not let one chart damage the other's 用神 (a man whose 用神
  is 甲 正財 should not pair with a woman heavy in 金 / 水 比劫 for him).
- 培訓資料's 緣分 list (p.143): each one's chart holding what the other lacks (element or ten god), or one chart's
  elements being the other's 用 / 喜, means 有緣.
- How to check: list person A's chosen 用神 and 忌神 elements, then count where they sit in person B's
  `pillars[]` (stems, branches, `hiddenStems`) and B's `elementCounts.weightedPercent`; then the reverse.

### 3.2 Day stems
- 培訓資料 (p.143, 緣分): yang day stem with yin day stem attract; day stems in 五合 (甲己, 戊癸 …) = 有緣; day stems
  generating each other = 有緣. Its 方法 5 (p.144): the day pillars should 相生 and avoid 沖剋. 方法 8: when both charts
  are balanced and the two day stems 合化 into an element both use, "夫妻能同心一體，白頭偕老".
- The partner's day stem as a ten god: 方法 5 also says "夫妻星宜正配正、偏配偏" (a man's 正財 matched by a woman whose
  husband star is 正官). Check what A's day stem is in B's chart (`ten-gods.md` §1) and the reverse.
- 三命 §2.17 (ch.19) explains the 五合 as marriages (甲 gives his sister 乙 to 庚 …), the root of the 合 = 有緣 idea.

### 3.3 Day, month and hour branches
- 培訓資料 法訣 (pp.143–144), each with its stated timing and its escape clause:
  - month branch clashing month branch ("婚緣宮"): "莫婚", trouble within 1–3 years of marriage; **dissolved** if
    either chart has any 方局, 三合, 六合 or 妒合 ("不必要成化或不成化");
  - day branch clashing day branch (spouse palace): "莫婚", an unhappy couple by middle age; dissolved the same way;
  - hour branch clashing hour branch: affection but a lonely old age, friction with or harm to children; dissolved
    by a combination in a neighbouring branch;
  - year branches clashing: unfavourable, but the year branch weighs least and a pair good in other respects is
    still a good match; "六害犯者莫婚" (法訣 十一, p.144).
- Favourable (p.143 緣分; p.145 方法 9): day or month branches in 六合, 三合, 半合 or 三會; day branches free of 刑沖剋害
  and combining into a shared 喜用 element.
- Inside one chart (p.143, 法訣 七–九): two different clashing pairs, or the same clash twice, or the day branch
  flanked by two clashing branches are read as early or mid-life separation or the partner's short life ("五十一歲前後
  必生離死別"). These are single-chart rules; report them only as that course's reading, with `topics.md` §4.
- How to check: compare A's and B's `pillars[].branch` position by position (month–month, day–day, hour–hour,
  year–year) with the tables in `fundamentals.md` §8, then check each chart's `interactions[]` for the 合 that
  dissolves a clash.

### 3.4 Spouse star, palace and strength
- Each chart's own marriage picture first (`topics.md` §4: star, palace, 子平易's reading order, 培訓資料's grading).
- **Strength pairing** (培訓資料 p.145): best both 中和, or the man a little strong and the woman a little weak; then
  man strong / woman weak; worst one very strong and the other very weak. (The same course's case p.146 also calls
  "弱命配弱命" good; its rules are not fully consistent.)
- **硬配** (p.145): a man with heavy 比劫 (read as 剋妻) is matched with a woman with heavy 食傷 (剋夫), and the reverse,
  "可免中年喪偶之痛". Report it as that course's method.
- **Ten-god complement** (p.144, 方法 6): heavy 比劫 seeks heavy 食傷; heavy 官殺 seeks heavy 印; heavy 食傷 seeks heavy
  財; heavy 財 seeks heavy 官殺; heavy 印 seeks heavy 比劫 (each excess meets what drains it). Use
  `elementCounts.tenGodGroups`.
- **What the man looks for, what the woman looks for** (p.143, 合婚要領): 男家擇婦 looks at her 夫星 and 子星 (clear and
  undamaged = "旺夫益子"); 女家擇夫 values a balanced chart ("貴得中和之氣…其壽必長").
- 林 (pp.108–118): one chart already contains the spouse: read the spouse star as a day master against the native's
  month to get the partner's strength and 喜忌; 林 shows a husband's 財-based picture matching his wife's real chart
  (身弱 husband, weak 夫星 in the wife's chart), and says parents, children, siblings, partners and bosses can be
  compared the same way. Useful as a cross-check when both charts are known.
- 神煞 (p.144, 方法 2): too many 桃花; 紅豔 or 流霞 in a woman's chart; birth on a 陰陽差錯 day. Weak evidence
  (`shensha.md`); mention only as colour.

### 3.5 Luck-cycle alignment
- 培訓資料 (p.144, 方法 4.8): "雙方行運之用神最好能夠相互補益". In its case 1 (p.146) each partner's coming 大運 run in
  the other's 喜用 elements, which the course reads as a strong match.
- **Hard decades at the same time.** Its case 2 (p.147): the husband's 戊寅 decade (50–60) clashes his month
  palace while the wife's decade at 56–66 clashes hers; the course calls this "信息同步" — evidence the two belong
  together, and a period of serious marital upheaval, with living apart for a while as the mitigation it suggests.
- The classical root: 三命 §7.2 (ch.50) "若父病推其子命 … 夫妻亦準此推" and §11.4 消息賦 (ch.96) "父病推其子祿，
  妻災課以夫年": a relative's trouble shows in the other's chart and luck, and a strong partner's year can soften it.
- How to check: line up both `luck.pillars[]` by calendar year (`startYear`–`endYear`); mark each decade 喜 or 忌 for
  its owner (stem and branch against that person's 用神, `luck-cycles.md` §3.4); flag years where both are in 忌
  decades, or where both decades clash the spouse palace (day branch) or the month branch. Then check the shared
  流年 with `--year` for both.

### 3.6 Year pillars
- 培訓資料 (p.145, item 5 of its "應注重" list and the two notes after it): avoid year pillars in 天剋地沖 (甲子 / 庚午, 甲戌 / 庚辰). It then
  gives its own exceptions: some 天剋地沖 couples "闖過五十四周歲關口" because the clash removed each one's 忌神 and
  each chart held what the other needed (case: 甲子 乙亥 己丑 癸酉 man, 庚午 壬午 丙申 戊子 woman); and some 天合地合
  couples (戊辰 / 癸酉 …) divorce because the combination bound away a 用神 — "百害而無一益" (p.146).
- 三命 §1.5 (ch.10) reads certain clashing year pillars by 納音 as complementary (丙午 with 壬子, 丁巳 with 癸亥: "水火
  相濟…有夫婦配合之理"; 甲寅 with 庚申 "不為刑"). So the year pillar is a minor check whose meaning turns on the 用神.
- Year branch alone: `zodiac-and-taisui.md` §5.

### 3.7 Minor and folk items (label them)
- 命宮 should not clash (p.145, 方法 10; 命宮 is not computed by the engine, see `fundamentals.md` §9).
- Wedding-year folk rules (p.145): both born in yang-stem years marry in a yin-stem year and vice versa; mixed couples
  follow the man; a yang-year man often marries the year after a 三合 year of his branch. Timing proper is
  `topics.md` §4 and §8.

## 4. Traditional 合婚 methods: what is and is not in the library

| Method | In the library? |
|---|---|
| 生肖 (year-branch) matching, 合婚大忌歌 | Yes: 淵海 p.44 (with 李峰's rejection), 培訓資料 p.144; 三命 §3.15 (ch.26) dismisses the 鼠忌羊頭歌. See `zodiac-and-taisui.md` §5 |
| Full-chart 合婚 (用神, day pillars, branches, luck) | Yes: 培訓資料 ch.11 §9–10 pp.143–147 (the only systematic text), with two worked couples |
| 納音合婚 | Named only: 《破繹八字》 (p.19) lists it among year-based relics. No library book gives the method or table. 三命 §1.5 has 納音 notes on clashing pillars (§3.6) |
| 男女宮 / 命卦 (八宅) 合婚 | **Not in the library.** It exists in almanac and 八宅 practice; say so and do not improvise a table. (淵海's "男女宮中仔細詳", p.145, is about children, not 合婚) |
| A 合婚 chapter in 三命通會 or 淵海子平 | **None.** 三命 has the principles (五合 as marriage §2.17; women's 夫星 §7.3; 六親 §7.5; cross-reading relatives §7.2, §11.4); 淵海 has 六親 and 女命 (pp.342–371, see `topics.md` §4) and the song (p.44) |
| 子平真詮, 陸, 林, 云博 | No 合婚 section. 林 pp.108–118 compare spouses' charts (§3.4); 陸 speaks only to 合夥 (§6) |

**School note.** The 法訣 in 培訓資料 p.143 use 妒合, 方局 and 卦局 and harsh outcome words; they are a course
compilation of the 涵辰 school and others, not a classical consensus. 破繹 (pp.46–47, 126–127) warns that the 夫妻宮
(day branch) reading itself has never been tested statistically, and gives couples with "bad" day pillars who stayed
happily married. Give that counterweight when a rule sounds fatal.

## 5. Worked example: 培訓資料 合婚命例一 (p.146)

The book gives pillars and luck only. Dates that reproduce them (engine, Asia/Shanghai):
`cn bazi --sex m --date 1969-12-10 --time 00:30 --tz Asia/Shanghai` and
`cn bazi --sex f --date 1973-02-15 --time 06:00 --tz Asia/Shanghai`. The luck matches the book (his 乙亥 from 1, hers
乙卯 from 6).

| | Man | Woman |
|---|---|---|
| `pillars` | 己酉 丙子 己未 甲子 | 癸丑 甲寅 壬午 癸卯 |
| `strength.verdict` / `grade` | 身弱 / 稍弱 (41%) | 身弱 / 弱 (32%) |
| `fuyi.favourable` | 土, 火 | 金, 水 |
| `tiaohou` | 丙, 甲 透干; 寒濕 | 丙, 戊 藏支, 庚 無; 寒濕 |
| book's 用神 | 火 (調候), 土 and 木 喜 | 金, 水 喜 |
| `luck.pillars` | 乙亥 1970, 甲戌 1980, 癸酉 1990, 壬申 2000, 辛未 2010 | 乙卯 1979, 丙辰 1989, 丁巳 1999, 戊午 2009, 己未 2019 |

The checks: day stems 己 / 壬 — his 己 is her 正官 and her 壬 is his 正財 (正配正); day branches 未 / 午 六合; year
branches 酉 / 丑 half 金 frame ("雞牛相合為吉"); hour branches 子 / 卯 相刑 (a minor strain the book does not mention);
her 用 金 sits in his 酉, his 用 火 in her 午 and 寅 (丙). The book: both weak ("弱命配弱命為吉"), her luck rich in the
木火 he wants, his in the 金水 she wants — "天賜良緣". It also notes his many 財 (popular with women) and her strong 食傷
(sharp tongue), and reads 2001–2009 as years of friction: by `fuyi`, his 壬申 decade (2000–09) and her 丁巳 decade
(1999–2008) are both 忌 for their owners, the "hard decades at the same time" of §3.5. (The engine's `fuyi` marks 木
unfavourable for him while the book makes it 喜 through 調候: an example of choosing the 用神 before comparing.)

## 6. Other pairings

The library has very little outside marriage. What exists:
- **Business partners.** 陸 (p.250): a weak day master that uses 財 likes 比劫, and suits 合夥 (partnerships), physical,
  risky, PR, agency and brokerage work; a strong day master using 財 fears 比劫 (they split the money; 比劫 luck "易起
  爭端"). 陸 (p.253): 殺印相生 people value name over profit and do not suit business or 合夥經營. 林 (p.118): partners
  and bosses can be read from one chart. *Synthesis (not in a book):* apply §3.1 and §3.5 — does the partner's chart
  hold my 用神 or my 忌神 (a partner heavy in my 比劫 when I am strong and use 財 is the classic warning)? Do our hard
  decades coincide? For contracts and money, a lawyer or financial adviser.
- **Parent and child.** 三命 §7.2 and §11.4 read a parent's trouble from the child's chart and luck (§3.5). 林
  (pp.108–113) reads parents and children as day masters inside the native's chart. Each chart's own 六親 rules:
  `topics.md` §5, `ten-gods.md` §4. *Synthesis:* compare 用神 as in §3.1; an element the child's chart needs that is
  strong in the parent's chart is support. Never use it to judge a child's worth or future fixedly; no birth-date
  selection (`topics.md` §10).
- **Friends, colleagues, helpers.** 培訓資料 (p.44): someone whose 生肖 is your 天乙貴人 branch tends to be your helper
  (folk). 林 (p.118) includes friends among the people one chart can describe. *Synthesis:* §3.1–3.2 apply loosely;
  keep it light and in the asker's own terms.

## 7. Report pattern

1. **What was used**: both charts (pillars, time conventions), or one chart plus what the other shared; say if a time
   is missing.
2. **Each person in two lines**: day master, strength, chosen 用神 / 忌神 (and why, if candidates conflict).
3. **How you complement each other** (§3.1–3.2): whose chart supplies whose 用神; day stems; partner as ten god.
4. **Where you may rub** (§3.3–3.4): branch clashes and what dissolves them; strength and ten-god imbalance.
5. **Timing** (§3.5): decades that support both, decades that are hard for both at once, a coming shared year.
6. **Traditional checks** (§3.6–3.7, 生肖) briefly, with how much weight the books give them.
7. **Practical guidance** in the asker's own terms. Remedies only as culture (培訓資料's suggestions — living apart for
   a while, direction, names — are reported as that course's, not prescribed).
8. Reference-only reminder (doctor / lawyer / financial adviser where relevant).

## 8. Pitfalls

- Judging on 生肖 alone, or opening with the 合婚大忌歌.
- Reading the partner's chart without consent, or reading their health, fidelity or lifespan for the asker.
- A pass / fail verdict, a score, or "莫婚" stated as the skill's own advice instead of as a quoted rule with its
  escape clause.
- Comparing 用神 before choosing them: the engine gives candidates (`usefulGodCandidates`), not a verdict.
- Forgetting that a clash between the two charts is dissolved by a combination in either chart (培訓資料 p.143).
- Treating 硬配 or "剋妻 / 剋夫" readings as facts about a real person; give them as the course's reading with
  破繹's counterweight (§4).
- Inventing 納音合婚 or 命卦 tables: they are not in the library.

## Sources

| Tag | Book and places used | Local file (`.cache/text-cn/bazi/`) |
|---|---|---|
| 培訓資料 | 《八字培訓資料》 (涵辰 school): p.44 (貴人 生肖), ch.11 §9 緣分 and §10 男女合婚 pp.143–145, 合婚命例一 p.146, 命例二 p.147 | `976145575-八字培训资料-命局-大运-流年作用关系.txt` |
| 三命 | 萬民英《三命通會》: §1.5 納音取象 (ch.10), §2.17 十干合 (ch.19), §3.15 元辰 (ch.26), §7.2 疾病 (ch.50), §7.3 女命, §7.5 六親 (ch.52), §11.4 消息賦 (ch.96) | `526909208-三命通会-精美排版.txt` |
| 淵海, 李峰 | 《淵海子平》 with 李峰's commentary: 合婚大忌歌 and 六害 pp.44–45, p.145, 六親 and 女命 pp.342–371 | `852113884-渊海子平.txt` |
| 林 | 林國雄《子平八字命理》: reading relatives inside one chart and comparing spouses' charts pp.108–118 | `874058681-子平八字命理.txt` |
| 陸 | 陸致極《八字命理學基礎教程》: 合夥 pp.250, 253 | `906157510-八字命理学基础教程-陆致极.txt` |
| 破繹 | 《破繹八字》: p.19 (納音合婚 as a year-based method), pp.46–47 (夫妻宮 untested), pp.126–127 (陽刃 day-pillar couples) | `980065450-破繹八字.txt` |

Gaps: no library book describes 納音合婚, 男女宮 / 命卦 合婚, or compatibility of business partners, parents and
children, or friends beyond the passages above; those parts of §6 are labelled synthesis. 子平真詮, 陸 and 云博 have no
合婚 section.
