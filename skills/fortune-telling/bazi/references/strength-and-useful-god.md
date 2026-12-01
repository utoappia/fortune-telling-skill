# Strength (旺衰), 格局 and 用神

Use this file when you judge whether the day master is strong or weak, name the chart's 格局 and judge how well it
works (成敗, 救應, 相神, 清濁, 高低), or choose the 用神 / 喜忌, including the special structures (專旺, 從, 化氣).
For a named 外格 a user brings from an app or an old book (飛天祿馬, 拱祿, 六乙鼠貴, 魁罡 …) see
`classical-patterns.md`.

Contents: schools and the two meanings of 用神 · §1 judging the day master · §2 counting (engine scheme) · §3 調候 ·
§4 格局 (selection with 透干會支, 成敗, 救應, 相神, 純雜, 高低, per-格 notes, 雜氣) · §5 special structures ·
§6 用神 and 喜忌 · §7 school differences · Sources.

**Schools.** Three ways of reading run through the library; say which one a statement comes from.

| School | Books here | What "用神" means | Strength |
|---|---|---|---|
| 格局派 (classical 子平) | 子平真詮 (沈孝瞻; modern commentary by 子平易), the 格 chapters of 淵海子平 and 三命通會 | the month's god itself ("八字用神，專求月令"): the 格; the helper that makes it work is the 相神 | used late, only to grade how high a 格 that is already 成 stands (子平真詮 pp.84, 103–109) |
| 扶抑 / multi-viewpoint (default here) | 陸致極, 林國雄, 李峰's commentary in 淵海子平 (徐樂吾 line) | the element that solves the chart's main problem (balance, climate, flow) | first step |
| 涵辰 school (新派) | 《八字培訓資料》 (a 李涵辰 "涵辰八字預測體系" course, pp.94, 99), 云博 (same 月令 = 50% / 受制次數 scheme) | "whatever makes the chart work better" | fixed numeric rules: 月令 ≈ 50%, times hurt, adjacency, 墓庫 polarity |

The 子平真詮 commentator attacks the 涵辰 rules by name (月令 "幾次受傷", p.79; 辰丑/未戌 earth rules, p.127;
"相鄰作用，隔不作用", p.136). Rules below tagged **涵辰** are that school's, not consensus. Default here: 陸's
viewpoints (the engine candidates), with the 子平真詮 vocabulary for judging a 格's quality. Tell users which meaning
of 用神 a reading uses.

## 1. Judging the day master: 得令, 得地, 得助
- **得令**: the month supports the day master — its element is 旺 or 相 in that season (`strength.deLing`,
  `dayMaster.seasonState`). The month is the 提綱 of the chart.
  - **涵辰** (培訓資料; 云博 p.56): the month is about half of the whole strength judgement, the other characters
    together the other half; the day branch (自坐) counts next, then the month and hour stems. 云博 grades damage
    to the month: controlled once = mutual damage (still ≈ 50%), twice < 50%, three times < 30%.
  - **子平真詮** disagrees in principle: the season cannot be "hurt" by other characters — spring stays spring; a
    chart with much metal around spring wood is endangered only when luck or the year empowers that metal (p.46,
    pp.79–80). Its rule **得時不旺，失時不弱** (pp.46–47): spring wood under 庚辛 with 酉丑 is in danger; autumn
    wood with 甲乙 stems and 寅卯 roots can bear a 官. "十干不論月令休囚，只要四柱有根，便能受財官食神而當傷官七煞":
    roots, not season, decide whether the day master can use 財官 or withstand 傷官/七殺.
- **得地**: roots in the year, day or hour branches — the day master's element among their hidden stems
  (`strength.roots`). 祿/刃 (本氣) are strong roots; 長生, 餘氣 and 墓 are weak ones (陸).
  - 子平真詮 (p.47) grades roots against stems: one 墓庫 root outweighs one 比肩 stem (甲 in 未, 丙 in 戌 — not 乙
    in 戌 or 丁 in 丑, which hold no wood / fire); one 餘氣 root (乙 in 辰, 丁 in 未) outweighs two 比肩; one
    長生/祿/刃 outweighs three.
  - **涵辰** (培訓資料 pp.96–98): a yang stem born in its own 墓 month gets nothing from the month (甲 in 未月,
    丙 in 戌月, 庚 in 丑月, 壬 in 辰月 are weak); a 墓 in another branch roots only the stem of the same polarity
    (辰 roots 壬, not 癸; 丙戌 丁未 壬辰 癸丑 day pillars are "通根身庫"); 甲乙 never root in 未 (it counts as
    their 財); 辰丑 do not support 戊己, darken (晦) fire and do not control water; 未戌 support 戊己 (not 戌 as
    戊's month) and control metal and water. Contrast 子平真詮: 甲 in 未 is a light but real root, and the
    commentator calls "辰丑土不剋水晦火、未戌土不洩火脆金" a 涵辰 invention (p.127).
- **得助 / 得生 / 得勢**: 比劫 and 印 in the stems (`strength.helperStems`). 培訓資料's "four gains": 得令,
  得生 (印), 得勢 (roots), 得助 (比劫).
- **進退氣** (淵海子平 p.137, 定真論): "將來者進，功成者退" — an element whose season is approaching is stronger
  than one whose season has just passed (辛's 丙 官 in summer is 向官; in the eighth month it is 退). Use it as a
  tie-breaker between two close candidates.
- **The hour as 歸宿** (淵海 李峰 p.123): a 喜神 that is 生旺 in the hour lifts the chart's outcome, a 忌神 that is
  生旺 there drags it; a 忌神 at its 絕 in the hour is defused. 三命 §7.3 reads a woman's 夫 and 子 stars by where they
  land in the hour ("時為歸宿之地"), and 子平真詮 counts children from the hour (`ten-gods.md` §4.1). Help from children
  and late success: `topics.md` §5.

陸's six-step summary: in season and much help = strongest; out of season but much help = fairly strong; neither, but
rooted in the branches = moderately strong; in season but rootless = slightly weak; in season but surrounded by
control and drain = fairly weak; out of season and surrounded = weakest.

**涵辰** practical tests (培訓資料): if the month helps the day master, one more helper among 月干 / 日支 / 時干 makes
it strong; if the month drains it, one more drain makes it weak. The month only loses its say when it is "hurt
twice" (combined, clashed or controlled twice).

**VARIANT — 空亡 in the strength judgement (涵辰; 培訓資料 p.94, 云博 pp.61, 128–129).** A void month or hour branch
counts as absent; when the month branch is void the year branch takes over the month's half (培訓資料's 乙酉 戊寅
庚戌 丁亥: 寅 void → 身旺, not 從弱); the year branch is never void; with a void month the year and day branches do
not interact (云博); a void branch is "filled" by a luck or annual clash, combination or punishment. 陸 (表8.5,
`fundamentals.md` §9) only weakens a void favourable branch. Do not adopt by default; when `strength.monthVoid` is true
(the engine adds `monthVoidNote`), mention that this school would read the chart differently. `--strength hanchen`
recomputes the weights its way (void month ×0 and the year branch ×3, void hour ×0): it reproduces 培訓資料's 乙酉 戊寅
庚戌 丁亥 (1945-02-10 21:30 +08:00) as 強 (66.84%) instead of the default 稍弱 (44.29%). It changes only the counting;
the year–day interaction rules of this school are not modelled.

## 2. Counting: 陸's diagram and the engine scheme
陸's 強弱圖解: split the chart into **日主同方** (the day master, 同我, 生我) and **日主異方** (我生, 我剋, 剋我); count
stems and branch main qi as whole units and auxiliary hidden stems separately; write each element's seasonal state
next to it; compare the two camps and place the result on a nine-step scale:
極強, 很強, 強, 稍強, 中和, 稍弱, 弱, 很弱, 極弱. The two ends are where the special structures live (§5).

**Engine scheme** (an explicit convention, chosen to follow 陸's camps and the 涵辰 school's weighting of the month
and day branch; it is not a table from any book):
- every stem counts 1, including the day master;
- hidden stems split one unit per branch: 1 | 0.7 + 0.3 | 0.6 + 0.3 + 0.1 (本氣 / 中氣 / 餘氣);
- the month branch is multiplied by 3 and the day branch by 1.5;
- `percent` = (同我 + 生我) / total × 100; grade: ≥80 極強, ≥70 很強, ≥60 強, ≥54 稍強, >46 中和, >40 稍弱,
  >30 弱, >20 很弱, else 極弱; `verdict` 身強 ≥54, 身弱 ≤46.

The score ignores combinations, clashes, 墓庫 subtleties and adjacency, and its month weighting leans toward the
涵辰 / 陸 view rather than 子平真詮's "roots before season". Check it against the qualitative rules above, and when
they disagree, say so and follow the rules. In the worked examples it reproduces 陸's verdicts for 毛澤東 (稍弱 vs
engine 弱), 胡適 (弱), 杜月笙 (身弱), 張作霖 (弱) and 南懷瑾 (很強 vs engine 極強) — see `worked-examples.md`.

破繹's warning: under strict 得令 + 得地 + 得勢 definitions only about 1% of the 518,400 possible charts are 身強, and
under any definition 強/弱 bore no relation to achievement in their sample. Use strength to choose remedies, not to
grade a life.

## 3. 調候 (climate)
Climate is a separate viewpoint from strength (陸 ch.5): cold/wet charts need warmth (丙), hot/dry charts need
moisture (癸); "調候為急" — in a strongly unbalanced season it comes first. Use the score in `fundamentals.md` §6
(`tiaohou.climateScore`; −6…+6 = 中和) and the 窮通寶鑑 table below (`tiaohou.stems` with presence 透干 / 藏支 / 無).
The order of the stems is their priority (正月甲木: 丙 first, 癸 second).

窮通寶鑑 調候用神 (梁湘潤's table as printed by 陸, 表5.3):

| 日主 | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 | 子 | 丑 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 甲 | 丙癸 | 庚丙戊丁己 | 庚丁壬 | 癸丁庚 | 癸丁庚 | 癸丁庚 | 庚丁壬 | 庚丁丙 | 庚甲壬丁癸 | 庚丁戊丙 | 丁庚丙 | 丁庚丙 |
| 乙 | 丙癸 | 丙癸 | 癸丙戊 | 癸 | 癸丙 | 癸丙 | 丙癸己 | 癸丙丁 | 癸辛 | 丙戊 | 丙 | 丙 |
| 丙 | 壬庚 | 壬己 | 壬甲 | 壬庚癸 | 壬庚 | 壬庚 | 壬戊 | 壬癸 | 甲壬 | 甲戊庚壬 | 壬戊己 | 壬甲 |
| 丁 | 甲庚 | 庚甲 | 甲庚 | 甲庚 | 壬庚癸 | 甲壬庚 | 甲庚丙戊 | 甲庚丙戊 | 甲庚戊 | 甲庚 | 甲庚 | 甲庚 |
| 戊 | 丙甲癸 | 丙甲癸 | 甲丙癸 | 甲丙癸 | 壬甲丙 | 癸丙甲 | 丙癸甲 | 丙癸 | 甲丙癸 | 甲丙 | 丙甲 | 丙甲 |
| 己 | 丙庚甲 | 甲癸丙 | 丙癸甲 | 癸丙 | 癸丙 | 癸丙 | 丙癸 | 丙癸 | 甲丙癸 | 丙甲戊 | 丙甲戊 | 丙甲戊 |
| 庚 | 戊甲丙壬丁 | 丁甲丙庚 | 甲丁壬癸 | 壬戊丙丁 | 壬癸 | 丁甲 | 丁甲 | 丁甲丙 | 甲壬 | 丁丙 | 丁甲丙 | 丙丁甲 |
| 辛 | 己壬庚 | 壬甲 | 壬甲 | 壬甲癸 | 壬己癸 | 壬庚甲 | 壬甲戊 | 壬甲 | 壬甲 | 壬丙 | 丙戊壬甲 | 丙壬戊己 |
| 壬 | 庚丙戊 | 戊辛庚 | 甲庚 | 壬辛庚癸 | 癸庚辛 | 辛甲 | 戊丁 | 甲庚 | 甲丙 | 戊丙庚 | 戊丙 | 丙丁甲 |
| 癸 | 辛丙 | 庚辛 | 丙辛甲 | 辛 | 庚壬癸 | 庚辛壬癸 | 丁 | 辛丙 | 辛甲壬癸 | 庚辛戊丁 | 丙辛 | 丙丁 |

陸's caution: the table lists what the month *usually* needs; adapt it to the chart's real climate (王安石: a 癸 day
master in 子 month, table 丙辛; the chart is wet and strong, so only 丙 is useful and 辛 is unfavourable).

**調候 can override counting** (林 pp.120–127): 己丑 乙亥 乙卯 己卯 is strong by 得令 + 得地 + 得黨, yet 林 reads it as
**weak** — an 亥-month chart with no fire at all is "frozen wood" that cold water cannot feed; the good decades came
with the 未 luck (亥卯未 and warmth) and the 午 luck.

**子平真詮's 調候 maxims** (original text, pp.114–115): the month's 格 comes first, but "須配氣候而互參之":
- 印綬遇官 is normally noble, but winter wood with a 官 hardly so (frozen water cannot feed wood);
- an 印 格 that uses 食 is especially fine for winter wood (the fire both drains and warms);
- 傷官見官 is normally a breaking fault, but 金水傷官 may see a 官 ("金水傷官喜見官", e.g. 庚 in 申 with a water
  局 and 丁 透, no 壬癸 showing); "木火傷官喜見水" likewise;
- 傷官帶煞 is best for winter metal; 傷官佩印 best for summer wood;
- 傷官用財: winter metal → small wealth, little rank; summer wood → rank but less refinement (dry earth);
- 春木逢火 = 木火通明 (avoid a 官); 秋金遇水 = 金水相涵 (a 官 does no harm) — not said of summer wood or winter metal.
The modern 子平易 commentary rejects 調候 outright (pp.112–113) and cites two 三命通會 charts that rose without any
調候 element. Present climate as one viewpoint, with this dissent, not as a rule.

## 4. 格局 (patterns from the month)
### 4.1 Selecting the 格
**Ordinary patterns (正格).** Selection order (林; 陸 ch.6–7; engine `pattern.candidates`):
1. The month branch is the day master's 祿 → 建祿格; its 陽刃 → 陽刃格 (月刃; yang stems only; 戊午 disputed).
   If the month's 本氣 is otherwise 比肩/劫財 (e.g. 乙 in 寅) the engine reports 月劫格. 子平真詮 then names the
   chart after the 財, 官 or 食傷 that shows elsewhere (the engine lists any 透干 month auxiliaries).
2. The 本氣 of the month branch shows in a stem (透干) → its ten god is the 格 (e.g. 甲 born 申, 庚 透 → 七殺格).
3. Otherwise an auxiliary (中氣/餘氣) of the month shows → that (e.g. 庚 born 午, 己 透 → 正印格).
4. Otherwise the 本氣 as it is (e.g. 甲 born 辰, nothing 透 → 偏財格).

陸 (p.127): stems before branches — stems are 清 (clear, exposed), branches 濁 (mixed, hidden); within the branch,
本氣 before auxiliaries; "the same order as choosing the 用神".

**透干會支 (子平真詮 pp.92–98, 121–122; engine `pattern.candidates`).** Besides 透干, a 三合 that includes the month
branch (會支) can change the 格 when no stem decides it:
- 丁 born 亥 (官) with 卯未 → 印格; 甲 born 辰 with 申子 → 印格 (water 局); 癸 born 寅 with 午 (or 丙 透) → 財格;
  乙 born 寅 (月劫) with 午戌 and 戊 透 → 食傷 / 財; 丙 born 申 (財) with 子辰 and 壬 透 → 七殺 (a change for the worse).
- The commentary's conditions: 透干 outranks 會支; a 局 counts only when its 旺 branch (子午卯酉) is present ("支露",
  p.94) — 癸 born 寅 with 戌 alone keeps the 寅 本氣 (p.95).
- Several month stems 透: take the 本氣 first, then 中氣, then 餘氣; the others become 兼格 or helpers, and you judge
  whether the pair is 純 or 雜 (§4.5) (p.96).
- Other authors always take the 本氣 whether or not it shows, and 三命通會 tends to pick the 財官 among the month's
  hidden stems (p.93). 三命 §5.2 also lets a 官 be taken from any pillar when the month has none: "明干有氣明干取，
  明干無氣暗中取"; the month comes first because "年管十五，時管五十後".

- A stem of the same element counts as 透 (p.122: 甲生辰月透壬為印, 丁生辰月透壬為官 — 辰 holds 癸, not 壬).

Engine: after the 透干 candidates (exact stem, else a same-element stem, 本氣 → 中氣 → 餘氣) it adds a **會支**
candidate when the month branch is the 生 or 墓 of a 三合 and that 局's 旺 branch stands in another pillar (半合 or
full 三合); the 格 is the ten god of the month's own hidden stem of the 局 element (丙 born 申 + 子 → 申's 壬 = 七殺;
a 比劫 result is named 月劫格, "化為劫"). Only when neither applies does it report the 本氣 (未透). Several candidates
mean 兼格 or a choice (透而又會則透並用, p.122): judge 有情 / 無情 (§4.5).

陸 also gives the "dominant force" view: the 格 is whichever ten god dominates the chart — usually, but not always,
the one rooted in the month (毛澤東: 癸 七殺 rooted in 子 month → 七殺格 by both methods). When the views differ,
mention them.

### 4.2 Using the 格: 順用 / 逆用, 成 and 敗
子平真詮 via 陸 表7.2–7.3:

| 格 ("善", 順用 — protect it) | Must avoid | 格 ("不善", 逆用 — restrain it) | Wants |
|---|---|---|---|
| 正官格 | 傷官 | 七殺格 | 食神 (制殺) or 印 (化殺) |
| 正財 / 偏財格 | 比劫 | 傷官格 | 印 (傷官配印) |
| 正印格 | 財 | 偏印格 | 財 |
| 食神格 | 偏印 (梟) | 陽刃 / 建祿格 | 官殺 (刃 needs 殺) or 財/食傷 |

**成格 / 敗格 per 格** (子平真詮 pp.86–88):

| 格 | 成 (made) when | 敗 (broken) when |
|---|---|---|
| 正官 | 官 meets 財 and 印, no 刑沖破害 | 官 meets 傷官, or 刑沖 |
| 財 | 財旺生官; or 財 fed by 食神 with a strong day master that has 比 help; or 財 with an 印 placed so the two do not clash | 財 light, 比劫 heavy, and a 七殺 shows |
| 印 | 印 light and meets 七殺; or 官印雙全; or 身 and 印 both strong, drained by 食傷; or heavy 印 with a 財 that shows but is lightly rooted | 印 light and meets 財; or 身強 印重 and a 殺 shows |
| 食神 | 食神生財; or 食 with 殺 and 印 (棄食就殺, 印 透) | 食神 meets 梟; or 食 生財 with a 殺 exposed |
| 七殺 | 身強 and the 殺 controlled (制伏) | 殺 fed by 財 with no control |
| 傷官 | 傷官生財; or 傷官佩印 (傷 strong, 印 rooted); or 傷 strong, self weak, 殺 and 印 透; or 傷官帶殺 with 財 | 傷官 (except 金水) meets 官; or 生財 with a 殺 and a weak self; or 佩印 with weak 傷 and strong self |
| 陽刃 | 官 or 殺 透, with 財印, no 傷官 | no 官殺 |
| 建祿 / 月劫 | 官 透 with 財印; or 財 透 with 食傷; or 殺 透 and controlled | no 財官; or 殺 and 印 透 together |

A 格 is "broken" (破格) when the avoided god arrives — in the chart or by luck (杜月笙's 正官格 broken in a 傷官 luck
period, 陸 ch.7). The commentary stresses the verb 逢: a spoiler counts only if it actually reaches its target — a
傷官 separated from the 官 by another stem does not break the 官格 (p.91; the example 丙 戊 辛 壬 on p.111: 壬 cannot
cross 戊 to hit 丙). Strength enters here only as "is the 格神 (resource) strong and is its helper (tool) strong
enough" (p.88).

### 4.3 帶忌 and 救應 (spoilers and rescues)
A 格 that is 成 can carry a spoiler (帶忌); a 格 that is 敗 can be rescued (救應) (子平真詮 pp.89–91):

| Problem | Rescue |
|---|---|
| 官 meets 傷官 | 印 透 to control the 傷 |
| 官殺 mixed | 合殺 (or 合官) to clear it |
| 刑沖 on the 格 | a 會 or 合 that resolves the clash |
| 財 meets 劫 | 食傷 透 to turn the 劫 (化), or a 官 to control it (生官以制之) |
| 財 meets 殺 | 食神 controls the 殺; or the 殺 is combined away (存財合殺) |
| 印 meets 財 | 劫財 controls the 財; or the 財 is combined away (合財存印) |
| 食 meets 梟 | turn to the 殺 (就殺成格); or 財 protects the 食 |
| 殺 controlled by 食 but an 印 protects the 殺 | a 財 removes the 印 (去印存食) |
| 傷官生財 with a 殺 透 | the 殺 is combined away |
| 陽刃 using 官殺, with 傷食 | heavy 印 protects |
| 建祿/月劫 using 官, meeting 傷 | the 傷 is combined away; using 財 with a 殺 → the 殺 is combined away |

The rescuer, too, must actually reach the spoiler. Combination is a gentler rescue than clash or control
("冲制不如合制", p.108). 因成得敗 / 因敗得成 (pp.110–111): one extra character can spoil a good structure or save a
bad one, so read the whole chart before labelling.

### 4.4 相神 (the helper the 格 depends on)
"月令既得用神，則別位亦必有相" (子平真詮 pp.116–120): the 相神 is the one character the 格 depends on to be 成 —
官逢財生: 官 is the 用, 財 the 相; 財旺生官: 財 the 用, 官 the 相; 殺逢食制: 殺 the 用, 食 the 相; 甲 using 酉官 with 丁
and 壬: the 壬 that combines the 丁 (傷官) is the 相. A practical test: remove each character in turn — the one whose
removal breaks the 格 is the 相.
- "傷用甚於傷身，傷相甚於傷用": damage to the 用 hurts more than damage to the day master, damage to the 相 more
  than damage to the 用. A luck pillar or year that combines, clashes or controls the 相 is the classical timing
  for a set-back (甲 用 酉官 with 丁 and 癸 印: a 戊 that combines 癸 disables the 相; see `luck-cycles.md`).

### 4.5 純 and 雜 (clear vs mixed)
When two stems drawn from the month both show (子平真詮 pp.99–101):
- **純** when they help each other: 辛 born 寅 with 甲丙 (財 feeds 官); 戊 born 申 with 庚壬 (食 feeds 財); 癸 born 未
  with 乙己 (食 controls 殺 — a fitting control).
- **雜** when they fight: 壬 born 未 with 乙己 (傷 against 官); 甲 born 辰 with 戊壬 (財 against 印); 癸 born 午 with
  丁己 (財 feeding 殺).
- Placement matters: 甲 must be able to reach 丙; with 丙 月 · 辛 日 · 甲 時, a strong 辛 between them blocks it.
- 陸 (p.129) uses 清 / 濁 the same way: one kind of dominant god is 清; 官殺混雜 (especially both in the stems) is 濁.

### 4.6 Quality: 有情, 有力 (格局高低)
- 子平真詮 (pp.102–109): beyond 成/敗, a 格 is high or low by **有情** (the parts cooperate — 甲 using 酉官 with 丁 傷
  combined by 壬; 財 格 whose 劫 and 殺 combine each other) and **有力** (the parts are strong — 乙 born 酉, 辛 殺 透,
  丁 strong, wood strong: top grade). 無情: 印 using 七殺 when the day master and 印 are already heavy; 傷官佩印 with
  weak 傷 and heavy 印 (the 原文's verdict on the first: "透煞反為孤貧", p.109). 無力: strong 殺 and strong 食 with a
  rootless day master; strong day master with a 財 that has no qi. The commentary calls the old slogan "成格者非富即貴，
  敗格者非貧即夭" a line for clients, not a rule (p.104): a modest 成 格 gives an ordinary, steady life; only a badly
  broken chart running into bad luck is "非貧即夭", and that depends on the times (war, pre-1949; p.105). Yet the same
  commentator holds the saying "官殺混雜，非貧即夭" (for an uncontrolled 混雜) to have no counter-example (pp.68, 204).
- 陸 (pp.128–131) gives two tests each. 格: **清** (one kind of dominant god) and **有力** (rooted in the month).
  用神: **有力** (rooted, fed) and **有情** (supported by its neighbour, not controlled or combined). 毛澤東 vs
  徐樂吾, both 七殺格: 毛's 甲 印 sits on 子, is fed by the year 癸 and appears twice — strong and well supported;
  徐's only 印 is hidden in 辰, so the fallback 丙 比肩 is used and is attacked by the month 壬.
- **真神得用** (陸 pp.140, 285): all the hidden stems of the month branch show in the stems (杜月笙: 申 → 庚 壬 戊
  透) — a classical mark of a well-built chart.
- "有病方為貴" (云博 pp.80, 156): a chart with no 忌神 and a flat structure is not the high one; a strong 忌神 that is
  controlled makes a strong chart — the classical root of 病藥 (§6).
- 淵海子平 雜論口訣 (p.437): "論官星不論格局，論格局不論官星"; "入格者非富即貴" — 李峰: 入格 only means the chart is
  orderly enough to yield a clear 用神.
Use these terms first to describe how well a structure works. When a user asks for the verdict, quote the book's own
(富 / 貴 / 貧 / 夭) with its source and conditions, and the dissent above.

### 4.7 Per-格 notes (成格 / 破格 details)
- **正官** (陸 pp.149–151; 三命 §5.2, §10.1): the day master must be healthy; one 官 only ("官多不貴";
  "四位純官，仕宦虛名"); broken if the month branch is 刑沖破害 (甲 in 酉 with 卯 / 酉 / 午 / 戌), by 傷官, by 七殺
  mixing (unless 合殺留官) or when the 官 is combined away (貪合忘官 — also in luck: "罷職休官，只為官星逢合");
  逢官看印 when weak, 逢官看財 when strong.
- **七殺** (陸 pp.151–152; 三命 §5.13–5.16): "有殺先論殺". 食神制殺 when 身 and 殺 are both strong; 殺印相生 when
  身弱; 財滋弱殺 when the 殺 is shallow; broken by a 梟 against the 制殺 食神 ("食神制殺逢梟") and by 官 mixing
  (合官留殺). 三命: with control it is 偏官, without it 七殺; four remedies — 印 化, 財 (strong self, weak 殺),
  食神 制, 刃 合 ("煞無刃不顯，刃無煞不威"); "原有制伏，煞出為福；原無制伏，煞出為禍"; over-control (one 殺, two or
  three controllers) wants 殺 luck. **時上一位貴**: a single 殺 透 at the hour with a strong day master.
  **年上七煞**: one 殺 on the year stem is not to be controlled; it wants a strong day master with 刃 and 財
  (rising from humble origins).
- **正財 / 偏財** (陸 pp.152–154): rooted in the month (得時乘旺) and a strong self; "財宜藏，藏者豐厚，露者浮蕩"
  (exposed 財 invites 比劫); a strong 財格 wants a 官 to guard against 比劫; broken when 身旺財衰 meets 比劫 with
  no 官 or 食傷 to mediate, or 身衰財旺 also meets 官殺. 偏財 needs a guarding 官 even more.
- **印** (陸 pp.154–156): best with a slightly weak day master; broken by 財 (worst when a 殺 relies on the 印 to be
  transformed). With a strong self a 偏印 格 may 棄印就財.
- **傷官** (陸 pp.156–157): 傷官生財 (strong self) or 傷官佩印 (weak self); 傷盡 without 財 = talent without outlet. 子平真詮
  (pp.269–270) rejects the folk rule that a 傷官 must destroy the 官 completely ("傷官傷盡") and then meet 傷 luck.
- **食神** (陸 pp.157–158): 身 and 食 both strong, a single 食神; a 財 透 shields it from the 梟; the 梟 breaks it.
- **建祿 / 劫刃** (陸 pp.144–149; 三命 §6.73; 子平真詮 pp.252–260): the 用 comes from the opposing camp, best as
  食傷生財 or 財滋官殺; a 劫刃 chart should not rely on a lone exposed 財 next to the 劫 (南懷瑾's 戊 attacked by 乙:
  money set-backs) — use the 食傷 that turns 劫 into 財. "根在苗先，實在花後": without natal 財官, 財官 luck pays
  little (三命). 子平真詮's luck rules: 祿劫用官 (with 印 protection) fears the 官 combined and 七殺 mixing; 祿劫用財帶
  食傷 — 殺 luck harmless, 官 luck no blessing; 祿劫用食傷 — 財 luck best, 殺 not feared, 印 luck poor, a 官 bad.

### 4.8 雜氣 (辰戌丑未 months)
The four store months hold several stems ("所藏者多，用神不一").
- **Both books**: the stem that shows decides (透財 → 財格, 透官 → 官格, 透印 → 印格); 子平真詮 adds 會支 and "取其清者
  用之" — e.g. 甲 born 辰 with 癸 透 and 申子 → a clear 印格; 丙 born 辰 with 癸 官 and 乙 印 透 (the 乙 also removes
  the 辰 earth) → 有情; 壬 born 未 with 己 官 透 but 亥卯 forming a 傷官 局 → 無情 (pp.121–124).
- **三命通會 §6.61**: if nothing shows, a little 刑沖 plus a strong day master "opens" the store; an earth stem sitting
  on the store with no clash locks it ("財官鎖閉，少年不發").
- **子平真詮 disagrees** (pp.125–128): "財官入庫，不沖不發" is a vulgar saying. A clash moves the store's earth, not the
  other stems inside: for an earth 財/官 it may help (甲 using 戊 財 with 辰戌 clash), for water 財官 in 辰 it harms
  (己 born 辰, 壬 財 透: a 戌 clash stirs the 劫); a 透 印 with 辰戌 clash cannot "reach the month" and the 印格 fails.
  Later compromise quoted by the commentary: "透怕沖，不透要沖" (p.128). Nor does a day master "enter its 庫" just
  because a store appears in another pillar.
- When the store month gives nothing clear, take its 本氣, but remember the hidden 餘氣 (甲 born 辰, 財格 with wood
  in the 辰; 甲 born 戌 with 辛 官 透 and fire in the 戌) (p.124).
- **VARIANT 墓 luck** (三命 §6.62): an 官, 印, 傷官 or 七殺 used as 用神 dislikes its 墓 luck ("旺官旺印與旺財，入墓
  有禍"), except one's own 庫 late in life; 培訓資料 (涵辰, p.97) says the opposite ("用神逢墓庫不應吉凶"). Mention when
  a user asks about 入墓; `topics.md`'s "財庫 clash releases money" carries the same caveat.

## 5. Special structures (外格 / 形象) — engine `strength.specialCandidates`
These sit at the ends of the nine-step scale and are **rare**; flag them as candidates and check the conditions.
子平真詮 (pp.261–262) adds a gate: consider any 外格 only when the stems show no 官 or 殺, and no 財 that is deeply
rooted or shown twice — otherwise read the ordinary 格. For the old named 外格 (飛天祿馬, 拱祿 …) see
`classical-patterns.md`.

**專旺 (一行得氣) — five types** (陸 ch.8, 林, 培訓資料 局會格; 淵海子平 pp.328–330):

| Name | Day master | Month | Branches | Must not have | Classical luck (淵海 原文) |
|---|---|---|---|---|---|
| 曲直格 (仁壽, 青龍) | 甲乙 | spring | 寅卯辰 or 亥卯未 | 庚辛 / 申酉 | likes east and north, fears west |
| 炎上格 | 丙丁 | summer | 巳午未 or 寅午戌 | 壬癸 / 亥子 | likes east, fears water and metal |
| 稼穡格 | 戊己 | 辰戌丑未 | all four 庫 or all earth | 甲乙 / 寅卯 | likes west and south-west, fears east and north |
| 從革格 | 庚辛 | autumn | 申酉戌 or 巳酉丑 | 丙丁 / 巳午 | — |
| 潤下格 | 壬癸 | winter | 亥子丑 or 申子辰 | 戊己 / 未戌 | likes west, fears 辰戌丑未 |

陸: one controlling element is tolerated only if it is floating (no root) or bound/attacked — then it is a "假"
(false) 專旺, which collapses when luck activates that element; a wet 辰 (water 庫) does not break 潤下, and the 用 can
be named as the month branch itself (王守仁: 亥, or its 壬) (pp.163–165). The 用神 is the dominant element itself
(順勢用神, "follow, don't fight"); 林 adds the favourable companions (e.g. 曲直: water, wood, fire; avoid metal).
子平真詮 (p.262): needs the full 三合 or 三會 and "印露而體純" (an 印 showing, the body pure); without the 印 it ranks
lower. 三命 §6.31: 曲直 is truly in the 格 only with 亥 (印) present. Luck (淵海 李峰 p.330; 子平真詮 p.263): 印 and
比劫 luck best, 食傷 luck (吐秀) also good, 官殺 luck worst; 財 luck sets the 比劫 fighting unless a natal 食傷
bridges (the commentary disputes the 財 part); 李峰: such charts "多破敗凶禍於官殺財運". 破繹 searched two centuries of births and found textbook 專旺 charts
essentially absent.

**強勢 (not a special structure)** (陸 pp.167–170): a chart that is 很強 with one unmistakable force (梁啟超: 木火,
寅午 半火局, 甲 on the month) is not balanced against; the 用神 is taken *inside* the force (甲 feeding 丙); a 癸 that
feeds the 甲 is 喜, a 癸 that fights the fire is the 病.

**從強 (從旺)**: very strong, the restraining forces powerless; follow the strength (從印 / 從比). 用 = 印 and 比劫;
食傷 that drain the surplus are also good (培訓資料). Engine: percent ≥ 80 and 官殺 weight < 1.

**從弱 (棄命從勢)**: very weak, no 比劫/印 root to rely on; the day master "gives itself up" to the dominant force:
從財 (財), 從殺 / 從官 (官殺), 從兒 (食傷), or 從勢 (a mixture). 用 = the dominant force and what feeds it; 印/比劫
luck is dangerous. Conditions vary by book:
- 三命通會 §5.19: yin day masters follow easily, yang ones less readily, and **yang wood never** (it is "dead wood"
  that the axe only harms); 從殺 wants 會 of the 殺 and 財, no 比肩 or 印 at all; a luck that strengthens the day master
  against the 殺 brings disaster ("與煞為敵，從煞不專，故為禍患"). Its verse: "五陽坐日全逢煞，棄命相從壽不堅" — a yang
  day master forced to follow the 殺 is short-lived; a yin one "身衰煞旺吉堪言".
- 子平真詮 (pp.267–269): 從財 fails if the day master relies on an 印, or if a 官殺 is present ("無從財兼從煞之理");
  從煞 fails if 食傷 control the 殺 or an 印 transforms it. Its worked 從財 (王十萬: 庚申 乙酉 丙申 乙丑) is only "富而
  不貴". The commentary notes that 子平真詮, 淵海 and 三命 have no 從兒 格 as such (the 原文 calls it 傷官生財).
- 涵辰 (培訓資料): a yang day master with even a slight root does not follow; a yin day master follows easily; a
  rooted 印 prevents following; a day branch 印 or 庫 root prevents it unless that root is hurt twice.
- 林: 從財 needs a chart "almost all 財", rootless and helpless; 從殺 needs no 食傷 to fight the 殺; 從兒 tolerates
  比劫 (they feed the 食傷) but needs some 財 and no 印.
- 陸: 真從 = nothing but the opposing camp besides the day master; 假從 = one helper that is floating, bound or
  attacked. Both depend on the luck cycles following the trend. 陸's own 從財 (己丑 戊辰 乙未 丙戌, pp.165–167): 辰戌丑未
  form an earth 局 and cancel the 乙's small roots in 辰 / 未 — the condition that lets a "rooted-looking" day master
  follow.
- Luck (淵海 李峰 p.330): 從財 — 財, 食傷, 官殺 luck good; 從殺 — 財 and 殺 luck; 從兒 — 財 and 食傷 luck; all suffer in
  印比 luck. **破繹's check** (pp.114–118): celebrities with 從殺-type charts had their productive decades in 印,
  食傷 or 財 luck, not in the "favourable" 官殺 luck the rule predicts. Present 從-structure luck rules as hypotheses.
Engine: percent ≤ 20 and no 比劫/印 本氣 in any branch; names the dominant group (≥ 50% of the opposing weight) or
從勢.

**化氣格** (林, 培訓資料; 淵海子平 pp.421–432; 子平真詮 p.264): the day stem combines with the *adjacent* month or
hour stem and transforms: 甲己 → 化土, 乙庚 → 化金, 丙辛 → 化水, 丁壬 → 化木, 戊癸 → 化火. Conditions:
- the 化神 commands the month or is strong in the branches, the transforming stems are weak, nothing controls the 化神
  (林's month lists: 化土 in 辰戌丑未 months, 化金 in 巳酉丑申, 化水 in 申子辰丑, 化木 in 亥卯未寅, 化火 in 寅午戌巳);
  淵海: born in a month where the 化神 is 生旺, 臨官 or in its 庫; 子平真詮: the 化神 in season and its 局 complete in
  the branches (in-season month = higher, e.g. 乙庚 化金 born 申酉戌 above 巳丑);
- **爭合** (one 甲 between two 己; two 丁 on one 壬) and **妒合** (甲己 with an 乙 showing) spoil it (淵海 p.430).
  李峰 (p.430): the transforming stems' own 比劫 spoil it — 乙 for 甲己, 甲 for 乙庚, 丁 or 庚 for 丙辛, 丙 or 癸 for 丁壬,
  己 or 壬 for 戊癸 — except a stem of the 化神's own element (戊 does not spoil 甲己 化土, 辛 does not spoil 乙庚 化金); a
  luck pillar that removes the spoiler lets the 化 work for that decade (化之真 vs 化之假). **三命 §2.19 differs**
  (`fundamentals.md` §7): it names one spoiler per pair — 戊 for 甲己, 甲 for 乙庚, 丁 for 丙辛, 丙 for 丁壬, 己 for 戊癸,
  and for 甲己 only when the 戊 stands between them ("有戊字間之則不化"). The two agree on four pairs; they contradict on
  戊 for 甲己 化土 (三命: spoils it if between; 李峰: never), and 李峰 adds the second partner's 比劫. Default: apply both
  lists and say which one rejects the 化;
- what it wants (淵海 化氣十段錦 pp.424–427): the 化神's 印 and 比劫, and its 食傷 when it is very strong; it fears the
  化神's controller and 妒合 (甲己化土 likes 丙丁, and 庚辛 as outlet when strong). 子平真詮: luck likes the 化神 and its
  印; 財 and 傷 acceptable; 官殺 bad.
用 = the 化神, what feeds it, and what removes its enemies. 培訓資料 (涵辰) drops the 真/假化 distinction and the
"龍 (辰) must be present" rule and adds: a yang day master transformed by its 正財 tends toward wealth, a yin one
transformed by its 正官 toward rank; relatives keep their original stems. Engine: lists each adjacent day-stem
combination with status `candidate` when the 化神 element is the season's and no stem controls it, otherwise
`unlikely`; it checks 爭合 (either partner shown twice → `contested`) and 妒合 (李峰's list: a 比劫 of either partner,
except a stem of the 化神 element → `jealous`) and then downgrades to "candidate (爭合/妒合: 化 usually fails)" — 李峰's
own case (甲寅 丁丑 甲戌 己巳) shows a rescue, so read it as a qualifier; `juComplete` says whether the 化神's 三合 /
三會 (earth: all four 庫) is in the branches (子平真詮 p.264: higher grade). 三命's single-spoiler list is covered for
adjacent pairs (its 甲己 rule needs a 戊 *between* the pair, impossible for neighbours).

**兩神成象** (林): only two elements, evenly split (4 + 4 characters), either generating each other or one
controlling the other; follow the two (or the bridging element when they clash). Not detected by the engine.

**神趣八法** (淵海子平 pp.428–432): the classical names for shape-charts — 類象 / 屬象 (專旺), 從象, 化象, 照象 (a 專旺
with a single 印 in year or hour feeding it — finer still), 反象, 鬼象 (= 從殺), 伏象. Explained in
`classical-patterns.md` §4.

## 6. 用神 and 喜忌
陸's five classical classes plus his three principles:

| Class | Use when | Principle |
|---|---|---|
| 扶抑 | the chart leans strong or weak | 平衡 (balance) |
| 調候 | the season makes it too cold/wet or hot/dry | 平衡 |
| 通關 | two strong elements fight (e.g. 金 vs 木 → 水 between them) | 流通 (flow) |
| 病藥 | one element is the "disease" (excess or a spoiler); the 用神 is its "medicine" | 平衡 |
| 專旺 / 從 (順勢) | special structures | 順應 (follow the trend) |

In 子平真詮's sense the "用神" is fixed by the month (§4); what the other classes pick is closer to its 相神 / 喜神.

- **扶抑** (engine `fuyi`): 身弱 → 印 and 比劫 (印 first when 官殺 or 食傷 press hardest, 比劫 first when 財 does);
  身強 → 官殺, 食傷, 財 (財 first when the strength comes from 印, 官殺 first when it comes from 比劫). 陸: prefer a
  用神 that is in the chart (透 and rooted) and not attacked; "用神不可損傷, 日主最宜健旺" (繼善篇).
- **調候**: see §3.
- **通關** (engine `tongguan`): reported when the two heaviest elements are each ≥25% and one controls the other.
  The bridge may be a hidden stem (王安石: the 乙 in 未 between metal–water and the 丙 用; 滴天髓 "關內有織女，關外有
  牛郎", 陸 pp.176–179); a weak bridge is said to show as a rigid temperament, and it "opens" in the luck that brings
  the bridging element (乙未 運).
- **病藥** (engine `bingyao`): reported when one element is ≥40%; medicine = its controller (陸's 杜月笙: excess
  metal is the disease, 壬 印 converts it — both 扶抑 and 病藥). "有病方為貴" (§4.6).
- **喜神 / 忌神**: 喜 = what helps the 用神 (generates it or removes its enemy); 忌 = what attacks the 用神; 仇 / 閑
  neutral in many books. 培訓資料: "用神 = whatever makes the chart work better"; the hidden-only 用神 is weaker
  (虛).

Choosing — work through these steps:
1. Decide which problem is most urgent — extreme climate first (調候為急), then strength, then the 格's needs.
2. Prefer a candidate that is 透 and rooted, 有力 and 有情 (§4.6); between two close ones, the one whose season is
   approaching (進退氣, §1).
3. **Check whether the 用神 itself is bound or transformed** (陸 pp.170–173, 李師科): 戊 born 寅 with 丁 印 as the 用
   and 壬 beside it — 丁壬 combine, and in a 寅 month they 化木: the 用 vanishes and feeds the 七殺 instead.
4. One 用神 often does several jobs (王安石's 丙: 扶抑 and 調候; 毛澤東's 甲: strength, climate and 格) — that is
   ideal; do not force a single label. Always explain the choice and offer the runner-up.

破繹's critique: 用神 theory treats a dynamic balance as fixed and ignores 合化; in their sample, traditional
用神-based predictions often failed. Keep 用神 language modest ("supportive elements", "pressures to manage").

## 7. School differences (summary)

| Question | 子平真詮 (格局派) | 陸 | 林 | 涵辰 school (培訓資料 / 云博) | 破繹 |
|---|---|---|---|---|---|
| Strength method | roots before season (得時不旺, 失時不弱); used only to grade a 成 格 | 得令/得地/得助 + counting diagram, nine grades | 旺相休囚死 + 生剋, 調候 can override | 月令 ≈ 50%, times the month is hurt, 日支 next; 虛實; same-polarity 墓庫 roots; void month → year branch; "試斷法" (test a doubtful 從 against past years) | strict 身強 ≈ 1% of charts; strength not linked to success |
| 格局 | 透干會支; 成敗, 救應, 相神, 純雜, 有情/有力 | dominant force, usually from the month | month 本氣 透 → 餘氣 透 → 本氣 | used little; 扶抑 / 從 / 化 grouping | no link to achievement |
| 用神 | = the month's god; helpers are 相神 | five classes, three principles | 喜忌 from 強弱 and 格 | "what improves the chart"; 調候 often first | theory needs revision |
| 調候 | original keeps it inside 格局; commentator rejects it | separate viewpoint, can come first | can override counting | often first in extreme seasons | — |
| 墓庫 / 雜氣 | 透干會支 decides; "不沖不發" rejected | weak roots | — | yang stem in own 墓 month weak; 辰丑 / 未戌 rules | — |
| 陽刃 for yin stems | no | no (ch.7) | yes, 祿 −1 | — | — |
| 化氣 | 化神 in season + 局 complete | — | strict month lists | 化神旺 suffices; no 辰 rule; no 真/假 | — |
| 外格 | only if no 官殺 / strong 財 in the stems; most named ones rejected | 形象 viewpoint only | 外格 chapter | — | — |

## Sources

| Tag | Book | Local text (under `.cache/text-cn/bazi/`) |
|---|---|---|
| 陸 | 陸致極《八字命理學基礎教程》, 圓方 2016; ch.3, 5–8 (pages = PDF pages, printed + 1) | `906157510-八字命理学基础教程-陆致极.txt` |
| 林 | 林國雄《子平八字命理》, 圓方; 強弱 / 喜忌 / 格局 / 外格, case pp.120–127 (PDF pages) | `874058681-子平八字命理.txt` |
| 子平真詮 | 沈孝瞻《子平真詮》 with the modern 格局派 commentary of 子平易 (逻辑命理系列 原文精解): 有情 / 有力 and 貧夭 pp.68, 102–109, 204; PDF pages = printed + 4 | `917233168-子平真诠-原文精解子平易.txt` |
| 三命 / 三命通會 | 萬民英《三命通會》 (精美排版 edition); cited by section number (§2.19 化氣, §5.2 論正官 … §5.19 棄命從煞 … §6.73 論建祿; §7.3 女命 for the hour as 歸宿) | `526909208-三命通会-精美排版.txt` |
| 淵海子平 / 淵海 李峰 | 徐升 編《淵海子平》音義評註, 李峰 注譯 (海南 2002): 原文 and 李峰's 意譯與解說 (p.123 歸宿, p.330 專旺 luck, p.430 化 spoilers); PDF pages = printed + 32 | `852113884-渊海子平.txt` |
| 培訓資料 | 《八字培訓資料：命局、大運、流年作用關係》, 涵辰 school course notes; PDF pages = printed + 2 | `976145575-八字培训资料-命局-大运-流年作用关系.txt` |
| 云博 | 云博《道家八字秘法》, 2008 (新派; same 月令 = 50% scheme) | `840892522-云博-道家八字秘法.txt` |
| 破繹 | Aaron, Cecilia, Harold《破繹八字》, 2017; ch.4, ch.6 (frequencies, 用神 checks pp.114–118) | `980065450-破繹八字.txt` |
| 窮通寶鑑, 滴天髓, 繼善篇 | cited through 陸 | — |
