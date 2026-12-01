# 大運, 流年, 小運 and timing

Use this file when you compute or read 大運 (ten-year luck), 流年 (annual 太歲), 流月, 流日 / 流時 or 小運, judge how luck interacts
with the natal chart (and with the 用神 / 格局), name a 太歲 configuration (日犯歲君, 晦氣, 歲運並臨 …), time events
(應期), or answer what the books say about lifespan and death years (§9.1). The natal analysis it builds on is in
`strength-and-useful-god.md` and `ten-gods.md`.

Contents: 1 Direction · 2 Starting age · 3 Reading a 大運 (direction, stem vs branch, when it acts, 用神 / 格 / strength /
climate, folklore) · 4 流年, 流月, 小運 (4.1 流日 and 流時) · 5 How chart, 大運 and 流年 interact · 6 The 太歲 rules · 7 Special
configurations (engine flags; 先天死關) · 8 合化 in luck — school disagreement · 9 應期 (9.1 lifespan and death years) ·
10 Engine fields · Sources

## 1. Direction
陽男陰女順, 陰男陽女逆 (all books): a man born in a yang-stem year (甲丙戊庚壬) or a woman born in a yin-stem year
counts forward from the month pillar; the other two count backward. The year stem is the 立春 year's stem. The first
大運 is the pillar after (or before) the month pillar; each lasts ten years. Engine: `luck.direction`, `luck.rule`.
The 大運 grows out of the month pillar ("月令者, 運元也", 淵海 論大運), which is why luck that clashes the month is
weighed heavily (§6).

## 2. Starting age (起運)
Count the time from birth to the next 節 (forward) or back to the previous 節 (backward) — 節, not 中氣 — and convert
**3 days = 1 year** (so 1 day = 4 months, 1 時辰 = 10 days). The arithmetic follows the old 360-day year: 3 days =
36 時辰 ↔ 360 days (三命 §2.13).

Variants:
- **Exact** (陸's worked example: a 2016-02-06 10:00 birth starts its 大運 after "9 years 4 months 7 days 16
  hours"): use the real interval in minutes. Engine default: whole clock minutes from birth to the 節, then
  4320 min = 1 year, 360 min = 1 month, 12 min = 1 day, 1 min = 2 hours (the same rule as lunar-javascript's
  `getYun(gender, 2)`). Output `luck.startOffset` and `luck.startDate` (the birth date plus that offset).
- **Days and 時辰** (林, 云博, 培訓資料, 淵海): count whole days and 時辰 only (林's example: 27 days and 3 時辰 → 9 years
  1 month). In the oracle test this differs from the exact rule in the years or months for about 18% of charts and
  in the calendar year of the first 大運 for about 1%. If a user's software shows a 大運 change one year off, this is
  the usual cause.
- **Age labels**: 陸 notes modern practice gives 實歲 (completed years, engine `startAge`); older books and most
  apps use 虛歲 (engine `startAgeNominal` = calendar year − birth year + 1).
- The engine's `startDate` is when the first 大運 begins; each later 大運 begins on the same month and day ten years
  later (`startYear` + 10 per step).
- **"逢乙、庚年 X 月 X 日交運"** (淵海 李峰 p.113): apps and almanac-style books print the turning day as a label naming
  a pair of year stems five apart. Because each decade starts ten years after the last, every change falls in a year
  with the same stem; the pair (乙/庚 = Western years ending in 5 or 0, 丙/辛 = 6 or 1, 丁/壬 = 7 or 2, 戊/癸 = 8 or 3,
  甲/己 = 4 or 9) is just the traditional way to write it. Older books give the month and day in the lunar calendar.
  Engine: `luck.handover.label` (Gregorian date in the birth time zone).

## 3. How to read a 大運

### 3.1 Direction first (方位)
- 三命 (§2.13) and 子平真詮 (p.279): "大運重地支, 故有行東方、南方、西方、北方之辨". Branch sequences run through the
  seasons (寅卯辰 east/wood, 巳午未 south/fire, 申酉戌 west/metal, 亥子丑 north/water), and three consecutive decades
  form one 30-year direction — describe a stretch of life by it (東方木運 …), as 陸 does for 杜月笙 (west → north →
  east).
- 子平易's reading of 子平真詮 (pp.279–280): a decade first strengthens the element of its season, for all ten years.
  辰 luck = east = wood strong, and also fire's 冠帶 (fire grows, it is not "dimmed" by wet earth); 戌 = west = water's
  season (戌 does not simply block water); likewise 未 for metal, 丑 for wood. An earth branch's controlling action
  (e.g. 戌 against a natal 亥) needs a 流年 to trigger it (a 午 year that combines and activates the 戌).

### 3.2 Stem versus branch
The books disagree on how to split a pillar:

| View | Rule |
|---|---|
| 淵海 原文 (論大運) | "大運看支, 歲君看干" — luck by its branch, the year by its stem |
| 三命 §2.13 | "在干兼用地支之神, 在支則棄天干之物": the branch dominates; a stem decade still borrows the branch's 方位 |
| Older practice (cited by 朱鵲橋, 陸) | stem = first five years, branch = last five, independent |
| Modern (朱鵲橋, 陸 p.193; 李峰) | read the pillar as one unit; the stem colours the first half and the branch the second |

**But a luck stem can supply what the chart lacks** (三命 §2.16): if the chart has no 官 / 財 / 殺 in its branches, a
luck stem that is 官 brings rank, a 財 stem brings money, a 殺 stem brings trouble ("支無財而運干是財, 亦可發財; 支無煞
而運干是煞, 亦足為禍").

**Weight by the pillar's own make-up** (李峰 淵海 pp.415–416; 陸 pp.197–201). Classify each luck (or year) pillar by
how its stem relates to the branch's 本氣 (engine `pillarType` on `luck.pillars[]` and `annual`):

| Type | Pillars | Reading |
|---|---|---|
| 干支同氣 (上下同) | 甲寅 乙卯 丙午 丁巳 戊辰 戊戌 己丑 己未 庚申 辛酉 壬子 癸亥 | equal weight; the most marked decades, good or bad |
| 上生下 (stem feeds branch) | 甲午 乙巳 丙辰 丙戌 丁丑 丁未 戊申 己酉 庚子 辛亥 壬寅 癸卯 | the branch dominates; its effect peaks in the second five years (good if the branch is 喜, a danger zone if 忌) |
| 下生上 (branch feeds stem) | 甲子 乙亥 丙寅 丁卯 戊午 己巳 庚辰 庚戌 辛丑 辛未 壬申 癸酉 | the stem dominates; the first five years carry the decade |
| 上剋下 (蓋頭) | 甲辰 甲戌 乙丑 乙未 丙申 丁酉 戊子 己亥 庚寅 辛卯 壬午 癸巳 | the branch dominates (李峰), but a favourable branch is "capped" — its benefit roughly halved; an unfavourable branch is restrained |
| 下剋上 (截腳) | 甲申 乙酉 丙子 丁亥 戊寅 己卯 庚午 辛巳 壬辰 壬戌 癸丑 癸未 | the branch dominates; a favourable stem has no footing and is "empty" for all ten years; an unfavourable stem is defused |

陸: a 喜 in the branch suffers less from 蓋頭 than a 喜 in the stem suffers from 截腳. His 表9.1 ranks pillars for each
wanted element in four tiers — wood: I 甲寅 乙卯 (同氣) > II 甲子 乙亥 (stem fed by its branch) > III 壬寅 癸卯 (branch
fed by the stem) > IV 庚寅 辛卯 / 甲申 乙酉 (蓋頭 or 截腳); the other elements follow the same pattern (fire: 丙午 丁巳 >
丙寅 丁卯 > 甲午 乙巳 > 壬午 癸巳 / 丙子 丁亥).

**One element, two stems or branches act differently** (子平真詮 p.281): 丁 born 亥 with 壬 官 exposed — 丙 luck helps the
day master, 丁 luck combines the 官 away (干同一類而不兩行); 戊 born 卯 in an 丑 year — 申 luck is the day master's
長生, 酉 luck joins 丑 to hurt the 官 (支同一類而不兩行). And 行干不行支 (丙 born 子 in a 亥 year: 丙丁 luck helps, 巳午
luck clashes) vs 行支不行干 (甲 born 酉 with a weak 辛 官: 申酉 luck roots the 官, 庚辛 luck mixes in 殺).

### 3.3 When a decade acts (得氣深淺)
三命 §2.13: if the natal promise is "deep" (strongly rooted), the luck acts as soon as it starts; if "shallow", only
after the decade is well under way; middle — mid-decade. And "原有官行官運發官, 原有財行財運發財, 原有災行災運發災":
luck releases what the chart already holds (§5 rule 4).

### 3.4 Judging the decade
Four viewpoints (陸 ch.10), in this order: strength, 格局 / 用神, climate, then 刑沖會合.

**(a) Strength.** "干旺宜行衰運, 干弱宜旺運" (淵海 p.416). 陸 (pp.204–210) refines:
- a **很強** chart (several 祿 / 旺 / 長生 roots) dislikes further 比劫 / 刃 luck or years ("身旺無依") and clashes to its
  旺 roots;
- a **很弱**, rootless chart is most exposed in its **十干敗亡** decades — 甲 申, 乙 酉, 丙 子, 丁 亥, 戊 寅, 己 卯, 庚 午,
  辛 巳, 壬 辰/戌, 癸 丑/未 (mostly the stem's 絕 or a heavily controlling branch). The old verse quoted by 陸 (p.210,
  表10.1) is a death verse: "甲申乙酉見閻王，丙子丁亥急切防；庚午辛巳風中燭，戊寅己卯亦重傷；壬辰戌、癸丑未，未別浮生
  入鬼鄉". 陸's own reading: for a day master with no root in the branches these decades "的確要多加小心" — he applies
  the verse to 很弱 charts only, not to every chart. Engine: `luck.pillars[].flags` "十干敗亡" when the grade is 很弱 or
  極弱 (percent ≤ 30); check the roots yourself (陸: "地支上沒有根基").
- 陸's counter-case for 很強 (洪丕謨, 庚 day, pp.206–209): the 6th luck 癸巳 attacked the 調候 用神 丁 and clashed the
  month; in the 乙酉 year (2005: 庚's 刃 year, 乙庚 合金 with three 庚, 晦氣 on the hour pillar) the chart "became all cold
  metal and water", and 陸 records his friend's death from lung cancer that May — his illustration that a very strong
  chart fears 劫刃 luck and years.
- 專旺 / 從 charts follow their force ("順勢"); their luck rules are in `strength-and-useful-god.md` §5.

**(b) The 用神 and the 格.** A 大運 is good when it feeds the 用神 or removes what attacks it, bad when it feeds the
忌神 (三命: "官欲運生, 不欲運傷; 煞欲運制, 不欲運助; 財欲運扶, 不欲運劫; 印欲運旺, 不欲運衰; 食欲運生, 不欲運梟").
Generic ten-god readings of decades (比劫 luck = losses, 傷官 luck = trouble with children …) are what 淵海 itself calls a
"死法" (p.416) — always route through the chart's 用神. The engine's `xiji` on each period (§10) gives the 扶抑 starting
point.

**Luck that hits the 相神** (子平真詮 pp.116–120; `strength-and-useful-god.md` §4.4): "傷用甚於傷身，傷相甚於傷用" — a
decade or year that combines, clashes or controls the 相 (the character the 格 depends on) is the classical timing
for a set-back, heavier than one that hits the 用 itself. The book's case (p.118): 甲 using 酉 官 with 丁 (傷官) and 壬 —
the 壬 that combines the 丁 is the 相; by the rule, luck that removes the 壬 (a 戊 controlling it) frees the 丁 against
the 官 (this application is ours, not the book's).

**墓 luck — VARIANT** (`strength-and-useful-god.md` §4.8): 三命 §6.62 says 官, 印, 傷官 or 七殺 used as 用神 fear their 墓
decade ("旺官旺印與旺財，入墓有禍"; "旺煞入墓，壽算難延"; one's own 庫 late in life excepted, "幼年不宜逢墓庫，老年值此
卻豐隆"); 培訓資料 (涵辰, p.97): "用神逢墓庫不應吉凶". 陸's "旺殺投墓，住壽難延" (§6, 毛澤東) is the same old saying.

子平真詮's **取運 per 格** (pp.170–263) — use when the 格 is clear:

| 格 / configuration | Good luck | Bad luck |
|---|---|---|
| 正官用財 | 印, 身旺 (if 身旺 with weak 財官: 財官 luck) | 食傷 |
| 正官佩印 | 財 (when 印 is heavy), 食傷 | (官重身輕: 身旺 luck; 財 breaks the 印) |
| 正官帶傷食, 用印制 | 官, 印 | 財 |
| 殺用食制 | 殺重食輕 → help the 食; 殺輕食重 → help the 殺; equal with weak root → help the day master | 官 mixing, 梟 (takes the 食) |
| 殺用印 | 傷官, 印, 身旺 | 財 |
| 財滋弱殺 (財 to feed a weak 殺) | 財 not yet enough → 財 and exposed 殺; enough → 食, 印, 身旺 | — |
| 財旺生官 | 身旺, 印 | 七殺 (混), 傷官 (unless the chart shows 印) |
| 財用食生 | 殺 luck tolerable | 官, 印 |
| 財格佩印 | 官, 印 | 財 that breaks the 印 |
| 財帶七殺 | 食傷, 身旺 | — |
| 印用官 | 官露印重 → 財, 食傷 | — |
| 印用食傷 | 財, 食傷; 殺 fine | 官 |
| 印用七殺 | 食傷, 身旺 | 財 at once |
| 食神生財 | 財, 食 (財重食輕); 身旺 (財食重) | 官殺 |
| 食太旺帶印 | 財 best, 食傷 | 印 worst, 官殺 |
| 傷官用財 | 財旺身輕 → 印比; 身強財淺 → 財, 傷官 | — |
| 傷官佩印 | 官殺, 印; 食傷 harmless | 財地 (a 財 direction) |
| 陽刃用官 | help the 官 (財; if the 官 is deeply rooted, 印 / 比劫 also good) | 食傷 hurting or combining the 官 |
| 陽刃用殺 | balance 殺 against 刃 | 食 (removes the 殺) |
| 祿劫用官 | 財 (when 印 protects the 官) | 官 combined away, 殺 mixing |
| 祿劫用食傷 | 財 best, 殺 tolerable | 印, exposed 官 (if 食傷 are very heavy, 印 is acceptable) |

陸's simpler **表10.3** (pp.212–213) by 格 × strength × dominant group (陸 calls it rough, for beginners):

| 格 | 日主 | Dominant | 用神 | Good luck | Bad luck |
|---|---|---|---|---|---|
| 正官 | weak | 財 | 比劫, 印 | 比劫, 印 | 財, 官 |
| 正官 | weak | 食傷 | 印 | 官, 印 | 食傷, 財 |
| 正官 | weak | 官殺 | 印 | 比劫, 印 | 官殺, 財 |
| 正官 | strong | 比劫, 印 | 官 | 財, 官 | 比劫, 印 |
| 正官 | strong | 印 | 財 | 食傷, 財 | 比劫, 印 |
| 正官 | strong | 食傷 | 財 | 財, 官 | 比劫 |
| 七殺 | weak | 財 | 比劫 | 比劫, 印 | 食傷, 財 |
| 七殺 | weak | 食傷 | 印 | 比劫, 印 | 食傷, 財 |
| 七殺 | weak | 官殺 | 印 | 比劫, 印 | 財, 官 |
| 七殺 | strong | 比劫 | 七殺 | 財, 殺 | 比劫, 印 |
| 七殺 | strong | 印 | 財 | 食傷, 財 | 官印, 比劫 |
| 七殺 | strong | 官殺 | 食傷 | 食傷 | 官殺, 印 |
| 財 | weak | 食傷 | 印 | 比劫, 印 | 食傷, 財 |
| 財 | weak | 財 | 比劫 | 比劫 | 食傷, 財 |
| 財 | weak | 官殺 | 印 | 比劫, 印 | 官殺, 財 |
| 財 | strong | 比劫 | 食傷, 官殺 | 食傷, 官殺 | 比劫, 印 |
| 財 | strong | 印 | 財 | 食傷, 財 | 比劫, 印 |
| 印 | weak | 官殺 | 印 | 比劫, 印 | 財, 官殺 |
| 印 | weak | 食傷 | 印 | 比劫, 印 | 食傷, 財 |
| 印 | weak | 財 | 比劫 | 比劫, 印 | 食傷, 財 |
| 印 | strong | 比劫 | 官殺, 食傷 | 官殺, 食傷 | 比劫, 印 |
| 印 | strong | 印 | 財 | 食傷, 財 | 比劫, 印 |
| 印 | strong | 財 | 食傷, 財 | 食傷, 財 | 比劫, 印 |
| 食神 | weak | 官殺 | 印 | 比劫, 印 | 官殺, 財 |
| 食神 | weak | 財 | 比劫 | 比劫, 印 | 食傷, 財 |
| 食神 | weak | 食傷 | 印 | 比劫, 印 | 食傷, 財 |
| 食神 | strong | 印 | 財 | 食傷, 財 | 比劫, 印 |
| 食神 | strong | 比劫 | 食神 | 食傷, 財 | 比劫, 印 |
| 食神 | strong | 財 | 官殺 | 財, 官殺 | 比劫, 印 |
| 傷官 | weak | 財 | 比劫 | 比劫, 印 | 官殺, 財 |
| 傷官 | weak | 官殺 | 印 | 比劫, 印 | 官殺, 財 |
| 傷官 | weak | 食傷 | 印 | 官殺, 印 | 食傷, 財 |
| 傷官 | strong | 比劫 | 官殺 | 官殺, 財 | 比劫, 印 |
| 傷官 | strong | 印 | 財 | 食傷, 財 | 比劫, 印 |

**Seeming good, really bad — and the reverse** (子平真詮 p.281): 似喜實忌 — a 官 chart meeting 印 luck when the chart
already combines that 印 away; an 印 chart meeting 官 luck when it uses 殺. 似忌實喜 — a 官 chart meeting 傷 luck when
the chart shows 印 (the 印 shields the 官); a 財 chart meeting 殺 luck when the chart shows 食 (the 食 controls it).

**Luck completes or changes the 格** (子平真詮 pp.282–284: "較之喜忌禍福尤重"):
- **成格**: luck finishes a half-made 格 — 丁 born 辰 with 壬 官 exposed, then 申子 luck forms the water 局; 乙 born 辰
  with 申子 印 局, then 壬癸 luck exposes it.
- **變格**: luck re-labels the chart — 丁 born 辰 with 壬 官, then 戊 luck exposes 辰's 本氣 傷官; 壬 born 戌 with 丁 己
  exposed, then 戊 luck exposes the 殺 (官殺混); 壬 born 亥 using 己 官, then 卯未 luck turns the 建祿 month into a
  傷官 局.
- Exceptions: 成格 not welcome when the chart holds what breaks it (壬 born 午, 己 官 luck, but 甲乙 in the chart);
  變格 harmless when the chart holds the remedy (丁 born 辰 with 甲 protecting 壬 against the 戊; 壬 born 亥 + 卯未 luck
  with 庚辛 making 傷官佩印).
- 子平易 (p.284): 寅申巳亥 and 辰戌丑未 months change 格 easily (several hidden stems); 子午卯酉 hardly.

**(c) Climate (調候).** Luck that combines or controls the 調候 用神 is a 忌運 even if strength says otherwise. 陸
(pp.210–212, 表10.2 after 梁湘潤 and 窮通寶鑑) lists, for each day master and month, the luck stems that attack the
調候 stems — e.g. 甲 born 寅 uses 丙 癸: a 辛 decade combines 丙 away, 戊 / 己 decades attack 癸; 洪丕謨's 庚 born 亥
uses 丁: a 癸 decade attacks it. Derive the 忌 stems from the 調候 table in `strength-and-useful-god.md` §3 (the stems
that 剋 or 合 the 調候 stems) rather than copying 陸's long table. Engine: `usefulGodCandidates.tiaohou.avoidLuckStems`
(the 合 partner and the same-polarity controller of each 調候 stem, skipping stems that are themselves in the 調候 list)
and the luck flag "調候忌運"; it is broader than 梁湘潤's hand-picked table, so weigh it against the chart's climate. Broadly: 暖燥 charts like west / north luck, 寒濕
charts east / south.

**(d) 刑沖會合** with the natal chart (`luck.pillars[].interactions`), then the 太歲 rules in §6.

### 3.5 Colour and folklore
- **長生 stages of luck** (三命 §2.13; 培訓資料): 長生 = new ventures, 臨官/帝旺 = flourishing, 衰/病 = decline, 死/絕 =
  setbacks, 沐浴 (敗) = drift, 墓 / 胎 / 冠帶 = steady consolidation. Treat as colour only (`lifeStage`).
- **接木 / 轉角** (淵海 p.416): changes of luck at 丑→寅, 辰→巳, 未→申, 戌→亥 (and stem changes 癸→甲) were old danger
  points — the 原文 says a bad chart dies there and a good one meets disaster ("格局凶者死，格局善者災"). 李峰 rejects
  them with a case (朱家寶 rose on entering 寅 because wood was his 用神). If a user asks about "交運" dangers, give the
  原文's claim and 李峰's rejection; his test is 喜忌, not the transition.
- **Chart twins** (破繹 p.28): identical natal charts recur after 60 / 180 years (and in the same 時辰), but their 起運
  and often their luck differ — one reason the chart alone never fixes a life.

## 4. 流年, 流月 and 小運
- **流年** (太歲): the year pillar from 立春 to 立春 (engine `annual`; `--year` picks the year). 林 uses its branch
  against the natal year branch: same branch = 伏吟 / 值太歲, opposite = 返吟 / 沖太歲 (engine `annual.flags`).
- **流月**: twelve months from 立春, changing at each 節, stems by 五虎遁 from the 流年 stem (`annual.months` with the
  exact 節 time in UTC).
- **Dates (engine; never compute them yourself).** A period that starts at an exact instant starts on the local date
  containing it; that whole day belongs to the new period, and the period ends the day before the next one starts.
  So the 流年 Y runs from the 立春 date of Y to the day before the 立春 date of Y+1 (`annual.period`), dates before
  the 立春 date belong to Y−1, and each 流月 has `start` / `end` / `startLocal`. A 大運 changes on its exact date
  (`luck.pillars[].startDate` / `endDate`), usually in the middle of a 流年: `annual.luckPillar` names the decade by
  year, so when the change falls inside the window, read both decades for their parts. `--from D --to D` lists every
  overlapping 大運, 流年 and 流月 with `overlapStart` / `overlapEnd`; `--period-tz` moves the dates to the zone the
  person lives in now. The birth chart itself uses the exact minute (a birth on 立春 day before the 節 moment keeps
  the old year pillar).
- **Before the first 大運**: the 流年 acts on the natal chart directly (云博 p.105), and 小運 (below) stands in for the
  大運. 四柱運限 ages (`ten-gods.md` §7) give background colour for childhood.
- **小運** (engine `minorLuck` for 虛歲 1 up to the first 大運, and `annual.minorLuck` for `--year`; `--xiaoyun fixed`
  for the old method; the hour method needs the birth hour). Variants:

| Method | Rule | Sources |
|---|---|---|
| Hour method (default) | 陽男陰女 forward, 陰男陽女 backward, **starting from the pillar after the hour pillar**: age 1 (虛歲) = next pillar (壬子 hour, forward → age 1 癸丑, 2 甲寅 …; backward → 辛亥, 庚戌 …) | 培訓資料 p.40; 李峰 (淵海 p.116: 己巳 hour → 庚午); 三命 §2.14 (醉醒子, "嘗試用之, 屢驗") |
| Fixed old method | ignores the chart: men start at 丙寅 forward (11 = 丙子, 21 = 丙戌 …), women at 壬申 backward (11 = 壬戌, 21 = 壬子 …) | 淵海 原文 p.115; 三命 §2.14 ("古人 … 一定而不可易") |

  李峰 calls the fixed method inferior (unrelated to the chart). Weigh 小運 against the chart like a 流年. Mainly for
  children; 三命 also uses it to qualify adult years ("大運雖吉, 其小運不通, 未可便言吉利").
### 4.1 流日 and 流時 (engine `--day`, `--days-from` / `--days-to`)
The books treat the day and the hour as the last links of the same chain, never as independent forecasts:
- **林國雄** (p.145): a 用神 the chart lacks "要待大運、流年、流月、流日、流時的出現" — and can even be met by working in the
  hours of its element (亥子丑 = water hours). His case on p.190: a husband died "在己未年、丁丑月、丁未日，甲辰時 … 皆因
  大運、流年、流月、流日、流時組合強勁的傷官" — the day and hour completed what the luck and year had set up.
- **培訓資料** (ch.3 §12 如何斷流月, pp.102–103, 涵辰): a year's matter shows in the month when its element is strongest
  ("流年只有在流月最旺時 … 吉凶結果才最為明顯"); §13 lists the 喜用 element's hours as 吉時 (金 用: 15:00–19:00).
- **陸致極** (p.220): 毛澤東's death (1976-09-09) is drawn with 伏吟 across 大運, 流年, 流月 and 流日 — the stacking
  argument of §6–7 carried down to the day.
- **破繹八字** (pp.5, 30, 113) counts 流日 as part of the 流運 but sets 流日/流時 aside in ordinary analysis.

So read a day only inside its 大運 and 流年 (§5): the day can trigger what they promise, it does not create it.

**Engine.** `bazi … --day YYYY-MM-DD` adds `day` (the 流日 pillar with ten gods, the 流年/流月/大運 in force that day,
interactions of 流日干/支 with the natal chart, 運, 歲 and 流月, 伏吟/天剋地沖 against every pillar, the 神煞 the day
brings, `flags`, a `score` with `reasons`); `--hours` adds the 12 流時. `--days-from D --days-to D` (≤ 366 days)
ranks the days instead of printing the chart. The score is transparent and additive (every line in `reasons` names
its weight):

| Signal | Weight | Basis |
|---|---|---|
| day stem = 用神 / 喜神 / 忌神 (扶抑); day branch 喜用 / 忌 | +2 / +1 / −1; +1 / −1 | 林 p.145; 培訓資料 p.102 (same weights as `cn zeri --birth`) |
| day branch 沖 natal 年支 / 月支 / 日支 / 時支 | −3 / −2 / −3 / −1 | zeri weights (李羽宸 p.143; 三命 §2.15); 子平真詮 p.281 沖年月則急, 沖日時則緩; 日支 = 夫妻宮 |
| … and 天剋地沖 with that pillar | −2 more | §6–7 (反吟) |
| 刑 / 害 a natal branch; 六合 / 三合 a natal branch | −1; +1 | zeri |
| 伏吟 of a natal pillar | −1 | 林 p.190 "反吟伏吟淚淋淋" |
| 日沖運支 / 天剋地沖 大運 / 伏吟 大運 | −2 / −2 / −1 | §5 (luck–year logic carried down) |
| 日沖太歲 (歲破日) / 天剋地沖 流年 (征) / 伏吟 流年 | −3 / −2 / −1 | 李羽宸 p.143; 淵海 p.435 |
| 日沖月建 (月破日) / 天剋地沖 流月 | −2 / −1 | almanac 月破 (`../../shared/zeri.md`) |
| three or more 伏吟 pairs among 大運 / 流年 / 流月 / 流日 and the natal pillars | −2 | 陸 p.220 (毛澤東, 1976-09-09: 大運 = 流年 丙辰, 流月 丁酉 = 日柱, 流日 甲子 = 月柱); plain 歲運並臨 and 流月 = a natal pillar are only flagged (三命 §2.15: 歲運並臨 凶 only for 羊刃/七殺) |
| 天乙貴人 day, 祿 day | +1 each | shensha.md |
| purpose: topic star on the day stem / branch 本氣 (money 財/食傷, career 官殺/印, exam 印/官殺, marriage 男財 女官殺) | +1 (0 if it is a 忌神) | `topics.md` §2–4, §7–9; §9 (luck activates the god of the event) |
| purpose: 驛馬 (travel, move), 桃花/紅鸞/天喜 (marriage), 文昌 (exam) | +1 | shensha.md |
| hours: 時干/時支 用/喜/忌; 時沖 natal 年支/日支; 時沖流日 (日破時); 天乙/祿 hour | as the day; −2; −2; +1 | 林 p.145; 培訓資料 p.103; zeri `--shichen` |

Rating: 吉 ≥ 3, 凶 ≤ −2, else 平. The weights are an engine convention built from the rules above (no book gives
day scores); they use the 扶抑 用神 only, so when you choose 調候 or another 用神, re-read the element lines yourself.
Days follow the local civil date; 流年 and 流月 are taken at the end of the date in the birth time zone (the 節 day
takes the new month, as `zeri`); the 大運 changes on its exact start date (`luck.startDate` + 10 years per step).
For an almanac view of the same days, run `cn zeri --birth …` alongside.

## 5. How 命局, 大運 and 流年 interact (培訓資料 ch.3 §7, with other views)
1. The natal chart decides everything; luck only adds or subtracts.
2. 大運 and 流年 act on each other first; the result then acts on the natal chart. 大運 leads, 流年 follows; the 流年
   acts on the chart directly when the 大運 is void (空亡), when they are 比劫 to each other, or when the 流年 is
   strengthened. (云博 p.128, p.265 disagrees on the void: a luck branch is never 空亡 — 空亡 belongs to the birth
   moment; he also treats a void natal month or hour branch as filled when a 流年 刑 / 沖 / 合 reaches it.)
3. Luck acts on the natal chart, not the other way round: a 官 year hurts a weak day master even if a natal 傷官
   could "counter-attack" it.
4. Luck "brings onstage" what is already in the chart: a combination or clash that only completes with the 大運 or
   流年 is when the natal promise happens.
5. Table of outcomes. Read the 大運 first: "a money year gives money only inside a money decade" (云博 p.112 — if the
   decade is not a 財 decade, a favourable 財 year may bring little).

| 大運 | 流年 | Year overall |
|---|---|---|
| good | good | very good |
| good | bad | more good than bad |
| good | neutral | moderately good |
| neutral | good | mildly good |
| neutral | bad | mildly bad |
| bad | good | more bad than good |
| bad | bad | very bad |
| bad | neutral | moderately bad |

6. Stem and branch of a 流年 can pull in opposite directions (stem helps the 用神, branch hurts it = mixed; both help
   = very good; a helpful stem whose branch is clashed loses some benefit).
7. A 流年 that would help but is combined away or controlled by the chart gives little; a harmful one that is
   neutralised gives little harm.
8. **Direction of luck–year conflict — classical variant** (淵海 "又一法" p.418; 三命 §2.16): "歲沖剋運者吉, 運剋歲者凶" —
   a year that clashes or controls the 大運 is easier than a 大運 that clashes or controls the year (the subject
   attacking the ruler); 歲運相生 is good. 李峰: if what is clashed away is a 忌神, the clash is good. This sits beside
   培訓資料's "大運 leads"; both agree that luck–year fights matter, they differ on which side is worse.
9. **VARIANT 虛實 luck rule (涵辰 school, 培訓資料 pp.92–94)**: characters absent from the chart are 虛 (the day stem
   counts as 虛). "實用 luck brings good events, 實忌 bad; **虛用 luck often brings bad events, 虛忌 luck good ones**";
   a 虛 character that combines or clashes the chart counts as 實; 混雜 counts as 實 regardless. Counter-intuitive and
   school-specific — mention only if the user follows this school. 云博 (p.112) explicitly disputes it with a case.

陸 ch.10 summarises the viewpoints in motion: strength (does the luck feed the weak side?), climate (does it warm a cold
chart?), 格局 (does it bring what the 格 needs or what breaks it — e.g. 傷官 luck for a 正官格), and 刑沖會合.

## 6. The 太歲 rules
The 流年 is the "ruler of the year" (太歲, 歲君); the 大運 is its minister (三命 §2.15). The books state the rules below
as danger signs, some in strong words (災殃立至, 勃然禍至, 甚者死) — quote that wording when asked, with its source.
Every book that states them also gives the exceptions: a 太歲 that is the chart's 用神 is harmless or good, and a chart
with a rescuer (救) escapes them. 李峰 and 陸 both warn against reading any of them without 喜忌, so give the
exceptions with the rule.

| Name | Definition | Classical weight and exceptions |
|---|---|---|
| **歲傷日干** | the 流年 stem controls the day stem (庚 year for a 甲 day) | "有禍必輕" — the superior correcting the subordinate (三命 §2.15) |
| **日犯歲君** | the day stem controls the 流年 stem (甲 day in a 戊 year — the year is the native's 財) | "災殃必重" — conflicts with superiors, money disputes. Heavier for yang day stems, lighter for yin. **有救** (relieved) when the chart or luck restrains the day stem (庚辛 / 申酉, a metal 局 for 甲), when a 癸 combines the 戊 ("壬以癸妹配戊, 凶為吉兆", 有情), or a fire 局 bridges (丙丁 between 甲 and 戊); then the year can bring money instead. Harmless when the 太歲 is the 用神 or the day stem carries 天 / 月德 (三命 §2.15; 淵海 p.419). 陸 (p.220): toward 太歲, 剋 and 沖 are heavy, 合 and 同 lighter |
| **運剋歲** | the 大運 stem/branch controls or clashes the 流年 | "與日犯同" (三命 §2.16) — as heavy as 日犯歲君 |
| **晦氣** | VARIANT definitions (engine flags name which one): (a) the day pillar combines the 流年 in **both** stem and branch (甲子 day, 己丑 year), also the hour pillar, or a 大運 that combines the year stem (淵海 p.436; 陸 p.221); (b) the day or hour **stem** combines the year stem (三命 §2.16) | "不明之象": a murky year, reversals, progress slower than wanted. 三命: day 甲 meeting a 己 year is heavier than day 己 meeting a 甲 year; the nearer the pillar, the heavier. 李峰: if the 合 transforms into a 喜 element or removes a 忌, the year is good |
| **征太歲** | the day pillar, or the 大運, in 天剋地沖 with the 流年 (either direction) (淵海 p.435; 三命 §2.15) | = the engine's 反吟 / 天剋地沖 flags. 李峰: clashing away a 忌 is good, a 喜 bad; a chart with a mediating element softens it |
| **歲運並臨** | 流年 = 大運 pillar | 喜忌篇 (quoted in 三命 §6.72 and by 陸 p.220): "歲運並臨，災殃立至". 三命 §2.15 narrows it: bad only when the pillar is 羊刃 or 七殺 for the chart; good when it is 財, 官 or 印 (also 培訓資料). 陸 (pp.220–221) adds that repetition always brings some unexpected change, quotes the folk saying "歲運並臨不死自己死家人", and gives a second aggravating factor: the pillar being the **墓 of the chart's dominant god** — 毛澤東 died in 1976, a 丙辰 year in his 丙辰 luck, 辰 being the 墓 of his 七殺 water, which 陸 says fits the old saying "旺殺投墓，住壽難延" (三命 §6.62 has "旺煞入墓，壽算難延") |
| **日年相並** | 流年 = day pillar | 三命 §2.15: favourable for those in office (recognition), bad for ordinary people unless the hour harmonises; it quotes "太歲當頭立，諸神不敢當，若無官事擾，定主見重喪" (a lawsuit, or else mourning), and when further 凶煞 (喪吊, 白虎, 羊刃 …) coincide, "禍患百出，甚者死" |
| **Clash of the month (運元)** | 大運 and 流年 together clash the month pillar | 三命 §2.16: "若歲運沖月必禍" — the worst pairing, because the month is the root of the luck |
| **陽刃沖合歲君** | a 流年 that clashes or combines the natal 刃 (or the day pillar that holds it), with luck doing the same | 三命 §6.72 quotes "陽刃沖合歲君，勃然禍至" and says it holds for a thin chart ("命元淺薄，遇此誠然"); halved when only luck or only the year does it; with a deep-rooted chart or 天 / 月德 "亦無大咎". 淵海 p.285 (日刃): a 刃 met by a combination brings "奇禍"; 李峰's case (壬 with three 子 刃) died in a 丙子 year when 午 luck clashed the 刃 |

Further refinements:
- **沖年月則急, 沖日時則緩**; a clash inside a favourable decade is light, inside an unfavourable one heavy (子平真詮
  p.281).
- **逢沖而不沖**: a clash can be blocked by the chart (甲 using a 酉 官: natal 巳酉 會 protects 酉 from 卯 luck; natal 亥未
  draw 卯 into a 會 instead). **Two against two**: two natal 申 do not clash one 寅, but a 寅 luck makes 2 against 2 and the
  clash fires (子平真詮 p.281).
- A 天剋地沖 already present in the natal chart is not much worsened when a year repeats it (三命 §2.15 "天沖地擊, 柱中
  原有, 流年再遇, 亦無大咎").
- **Stacking** (陸 pp.192–197, 杜月笙): a natal year–hour 天剋地沖 is a standing early-life / late-life instability theme;
  it activates when luck adds another 反吟 (his 6th luck 丙寅 vs month 庚申) and years add 伏吟 / 反吟 (1948 戊子: his
  asthma worsened) and 日犯歲君 (1949 己丑, 乙 day: flight to Hong Kong); in 1951 (辛卯) the 七殺 辛 hit the rootless 乙
  and 子卯 punished its 祿, and 陸 reads that year as his death (from asthma, August 1951) — "the last straw". Count the
  converging signals; one alone means little.

## 7. Special configurations (engine flags)

| Term | Definition (engine) | Book notes |
|---|---|---|
| 伏吟 | the luck or year pillar repeats a natal pillar exactly | 培訓資料: 流年 = day pillar is "日年相並"; 林: same branch as the year branch; traditionally a time of grief ("反吟伏吟，涕泣零零": illness, loss or mourning for the native or the family, 培訓資料 p.39; 陸 p.220 "淚水淋淋"; 林 pp.175, 190, 208 "反吟伏吟淚淋淋，不死自己死他人") — 陸: depends on 喜忌, but expect the unexpected. 林's cases: a 辛酉 decade repeating a 辛酉 day in a chart left all metal (luck and 壬申 year clashed away every 財 wood) — his wife was diagnosed with cancer and left, and his 辛 business partner (the hour stem) was murdered in the 申 month of 1992 (pp.207–209); a 丙申 decade repeating a 丙申 day — the daughter (食神 戊) died when the 壬申 year and 己酉 month made the 食神 rootless (p.190) |
| 反吟 | 天剋地沖 against the day pillar | 林: the year-branch clash (返吟); = 征太歲 (§6) |
| 天剋地沖 | stems control each other and branches clash (甲子 vs 庚午) | 培訓資料: heavy; 陸's 張作霖 1928: 戊辰 year against 甲戌 luck |
| 歲運並臨 | 流年 = 大運 pillar | see §6 |
| 值太歲 / 沖太歲 | 流年 branch = / clashes the natal year branch | |
| 並沖 | 大運 and 流年 clash the same natal branch | 培訓資料: the clash removes that branch entirely (e.g. natal 午, 子 luck, 子 year) |
| 四沖 / 四庫 | 子午卯酉, 寅申巳亥 or 辰戌丑未 all present across chart + luck + year | 培訓資料: violent; the clashed direction is "off limits" |

**The sixth 大運 always 天剋地沖 the month pillar.** Six steps move the stem to the one that controls it or is
controlled by it (甲 → 庚, 戊 → 甲 …) and the branch to its clash (寅 → 申), so `luck.pillars[5].pillarRelations` will
always flag 天剋地沖 against the month — for everyone. Tradition calls it **先天死關** (the "death pass"): it falls at
roughly ages 50–70, and "人生七十古來稀" (陸 pp.196, 209, 219–220). 陸's reading: a chart is a house on four pillars;
with one pillar knocked over it is a "危樓", and a 流年 that clashes again can bring it down — "尤其是日主弱的人，是很難
撐過去的". It weighs most when the month holds the 用神 (洪丕謨: 6th luck 癸巳 against month 丁亥, died 2005) or when
other pillars are already clashed (杜月笙: 6th luck 丙寅 against month 庚申 plus a natal year–hour 反吟, died 1951). It is
present in every chart, so state it as the tradition's danger decade and weigh it by 喜忌 and the stacked signals.
Engine: the sixth `luck.pillars[]` entry carries the flag "先天死關" (only when `--luck-count` ≥ 6).

陸's "連環刑沖": when natal, 大運 and 流年 form a chain of clashes and punishments on the same pillars, it is "往往是大劫難的
信號" (p.215): 張作霖 (庚辰 day, 甲戌 大運, 戊辰 流年 — 辰戌 clash, 辰辰 self-punishment, 天剋地沖 between luck and year)
was killed in the 皇姑屯 bombing in that year, 1928. 陸 notes such stacked clashes can override the 喜忌 picture because
they shake the "pillars" themselves, and describes his own heart disease found in a month of stacked clashes (p.219).
The engine shows this as several entries in `annual.interactions` plus the flag `天剋地沖 (大運)`.

## 8. 合化 in luck — school disagreement
Whether a luck or annual stem that combines with a natal stem (or with each other) transforms:

| School | Rule |
|---|---|
| 培訓資料 (涵辰), fundamentals.md §7 — **default** | luck combinations do not transform natal stems; 六親 keep their original stems |
| 云博 (pp.22–27) | luck–natal 合 can be read as 化 only under strict conditions; otherwise it binds (絆) |
| 破繹 (pp.128–132) | transforms freely in luck: a 食傷 luck stem combined away, then a 偏財 year → the expected money becomes a loss (Julia's case); a luck stem that combines and transforms can turn a helper into a 忌. Its death case: 辜成允 (戊 day, 官殺 against 比肩) died after a fall in January 2017 — 辛 luck + 丙申 year: 丙辛 and 巳申 both 化水, feeding the 官殺 wood (pp.128–130); the same 丙辛 pair in his first decade (丙 luck, 辛丑 year 1961) is read as only a bad illness at seven, because 子丑 合土 kept the 化水 incomplete — completeness of the 化 sets the severity. Branch 化 too: a 壬 woman with natal 午戌 and a 戊戌 七殺 month pillar was burned in an explosion in a 寅 month (寅午戌 fire = 財 feeding the 七殺); the 印 stems of that year are read as what saved her, and 破繹 says every 寅 decade, year or month repeats the risk (pp.129–130) |
| 林 (p.124) | an 乙 day master in a 庚 大運 is read as transformed into metal for the decade (and 林 transforms relatives' stems the same way) |
| 李峰 (淵海 p.436) | 合 implies 化; judge whether the 化 produces a 喜 or a 忌 |

Default stays non-transforming, but always check whether a luck stem is **bound** (合絆) before reading its ten god — a
bound 食傷 or 財 luck stem cannot deliver what its name promises. Mention the transforming reading when the chart's
化 conditions (month support, no 妒合, see `strength-and-useful-god.md` §5) are actually met in the luck.

## 9. 應期 (when things happen)
- An event promised in the natal chart happens when luck **activates** the relevant god or palace: brings it (透),
  combines with it, clashes it, or fills its 空亡.
- 培訓資料: the 大運 sets the decade's tone and the 流年 the year; harm falls in the month when the unfavourable element
  is strongest (流月 of that element); a combination involving two luck/annual items with one natal item often means
  a third party entering a relationship.
- **Whom an event concerns** (培訓資料 pp.100–101, 涵辰 heuristics): when luck hits the character that generates or
  controls a 用 / 忌 god, the event mostly concerns the relative or matter that character stands for; when it hits the
  用 / 忌 itself, the native. A strong 用 hit by luck → trouble from the thing that hits it; a weak 用 hit → loss in the
  用's own domain. The size of the natal promise sets how early it shows; good or bad luck brings it forward or delays it.
- **The natal promise sets the event** (培訓資料 p.100, 涵辰): "命局決定為官命，行運最吉時升官 … 為富命，行運最吉時發財
  … 為官災命，行運最凶時官災 … 為夭折命，行運最凶時死亡 … 二婚，財官作用最凶時婚變或喪偶". Its worked cases (pp.101–102)
  time a father's death the same way: the 偏財 (father) as a heavy 忌 means an early loss, and the decade and year are
  the ones that remove what restrains it (男 甲子 庚午 壬午 壬寅: father died in the 辛未 luck, 戊寅 year).
- Spouse timing: the spouse star (財 for men, 官 for women) arriving or combining, the day branch (夫妻宮) being
  combined or clashed, 紅鸞 / 天喜 years (see `shensha.md`, `topics.md` §4).
- Give windows (a year, a season), not dates, and list the competing signals.

### 9.1 Lifespan and death years (壽元, 夭折) — what the books say
The books treat this as an ordinary part of 應期 and state it with high confidence; report each rule as its book's,
with the book's conditions, and add the policy reminder (reference only; health → a doctor). A third party's lifespan
(a parent, a partner) only with that person's consent — the method itself reads relatives from the native's chart.

| Source | Rule |
|---|---|
| 三命 §10.1 看命口訣 (ch.75–76), "生死則以格局論" | death comes when luck repeats what breaks the 格: 印綬 meeting 財, then a 財 luck at the 印's 死絕 → "必入黃泉" (a 比肩 in the chart may save it); 正官 met by 殺, 傷官 or 刑沖破害, with 歲運相並 → 必死; 財 split by 比肩 / 刃, 歲運 clashing or combining → 必死; 傷官格 with 財旺身弱 and 官煞 mixed, met again in luck → 必死 ("有制則傷殘"); 拱祿 / 拱貴 填實 with 官煞 → 即死; 歸祿 hit by 七殺 and 刑沖 → 必死; with 凶煞 piled on (勾絞, 亡神, 劫煞, 吊客 …) "九死一生". Also: 丙丁 day with 庚辛 around it in a 酉 decade or 庚辛 year → 必死 "若有救則吉，無救定凶"; "金多夭折，水盛漂流，木旺則夭"; 壬 born in the 2nd month dies in a 申 decade, born in the 7th in a 卯 decade ("遇生怕死，即死怕生"). Its stance: "一不可拘，二須敢斷 … 決定無疑" |
| 三命 §6.62, 陸 pp.220–221 | 旺煞入墓，壽算難延 / 旺殺投墓，住壽難延 (毛澤東 1976, §6) |
| 三命 §5.19 | a yang day master forced to 從殺: "棄命相從壽不堅" (`strength-and-useful-god.md` §5) |
| 陸 pp.196–197, 209–210, 219–221 | 十干敗亡 decades for 很弱 charts (§3.4a); 先天死關 = the 6th luck (§7); stacked 反吟 / 伏吟 / 日犯歲君 (杜月笙 1951, 洪丕謨 2005); 連環刑沖 (張作霖 1928). 徐樂吾 read his own end from his chart — "戊運燥土晦火，壽元至此已終，如六十一不死，當至六十三、四" — and died in 1948 (戊子, 戊 luck) at 63 (陸 p.234) |
| 培訓資料 ch.14–15 (pp.155–156, 涵辰) | find the decade first, then the year. One's own life is read from the **day branch**: when it is 用 and is controlled, or 忌 and is fed, in luck → death. Parents: 偏財 / 正印 as strong 用 or weak 忌 = long-lived, the reverse = "剋父 / 剋母" (they die earlier). **夭折命** = both conditions at once: the parents' stars strong (parents outlive) and one's own 用 far from the day master, weak or controlled, the 忌 near or fed. Illness deaths show in the branches, violent / accidental ones in the stems. The course adds that identical charts differ by 風水 and that a foreseen accident can be guarded against |
| 云博 ch.17 (pp.249–251) | long life: 用神 strong and fed, 忌神 weak and controlled, 用 unhurt; death when the 用 is hurt beyond carrying the chart (mostly illness) or when the chart's main combination is broken (mostly accident). His cases: a 從強 甲 (壬寅 辛亥 甲寅 乙亥) drowned in a 壬申 year (申 clashed 寅, the 壬 that held the 忌 官 辛 was used up); a 從強 丙 woman was murdered in a 壬午 year of her 壬辰 luck (壬 clashed 丙, the 午 刃 was controlled by 辰 — "辰 = 官 = 鬼"); a doctor (從弱 戊) died of cancer in a 甲申 year |
| 淵海 原文 with 李峰 (pp.156–157, 174, 247–248, 257–258, 471) | **印 as 用**: a 大運 or 流年 at the 印's 死絕 or controlled place, or one that "steals" it, "即入黃泉，不可疑也" (p.247); 李峰's map of those places (丙丁's 甲乙 印 at 申酉, 戊己's 丙丁 at 亥子, 甲乙's 壬癸 at 巳 / 辰戌丑未, 壬癸's 庚辛 at 寅卯 / 巳午, 庚辛's earth at 酉亥 / 寅卯) and his scale "輕者是非迭起，重則喪命"; case: a weak 壬 woman using 辛 印 died of cancer at 48 in a 丙寅 year of her 丙子 decade. Also "印綬怕行財運，主惡死或血疾" (p.471) and 印 meeting 財 luck "宜退身避位，不然必遭降謫徒配" (p.174; the 原文's case died in a 丙寅 year). Where the 原文 explains an execution by 印 at 死絕, 李峰 recomputes it as the 酉 decade clashing away the 卯 root of the 甲 官 — "格局破損", not the 印 (pp.156–157). **食神 as 用 with 梟**: the 壬 decade brought deaths in the family and the 壬辰 year in the 亥 decade (亥 clashing the 巳 用) killed the native — "用為食神不可梟" (pp.257–258; `ten-gods.md` §3.4, §3.6) |
| 林 (pp.168–172, 199–200, 220–221) | his rule of thumb: the year the 用神 reaches its 絕 while the 忌神 is at full strength. He times one woman's death to the hour (weak 壬 using 庚: 甲戌 year 甲 clashes 庚 and 戌 earth attacks 壬, 戊辰 month, 庚寅 day = 庚 at its 絕, 午 hour completes 寅午戌 and melts the metal); a strong-earth politician using 辛 食神 collapsed and died when the 戊 decade combined the month 癸 into fire that attacked the 辛 ("辛 = lungs, breathing"); a 丁 woman's husband died the year after the wedding when 己未 (食神 over-controlling the 癸 殺) and 未 clashing 丑 removed the hidden 夫星 — her day branch sat in 丑戌未 三刑, which 林 reads as "非離即死" (pp.220–221) |
| 云博 ch.11 (pp.183–187, 190–203) | relatives: a parent's or spouse's star "dies" in the year it loses its support (as 用) or its restraint (as 忌) — parents, drowning and road-accident cases in `topics.md` §4–5 |
| 三命 §7.4 (ch.51–52) | children: 煞重身輕, 財多身弱, 傷官 or 食神 piled up, or an unbalanced day master with 刑沖 = "難養促壽"; 關煞 ages (`topics.md` §5) |

Contrary voices to give alongside: 三命 §4.3 itself says identical charts live differently ("貴賤壽夭難以八字拘", GUIDE
§5); 李峰 rejects 接木 and many 神煞 death-signs with cases; 子平真詮's commentator calls "非富即貴、非貧即夭" a slogan
(`strength-and-useful-god.md` §4.6).

## 10. Engine fields
`luck.pillars[]`: `ganzhi`, `stemTenGod`, `branchTenGod`, `hiddenTenGods`, `lifeStage`, `nayin`, `startYear`,
`endYear`, `startAge`, `startAgeNominal`, `interactions` (labels 運干 / 運支 with the natal 年干 … 時支), and
`pillarRelations` (伏吟 / 天剋地沖 against each natal pillar). Each pillar also has `startDate` / `endDate`.
`xiji` on every `luck.pillars[]`, `annual` and `annual.months[]` entry (and the range-mode copies): `stem` / `branch`
(e.g. "丁火 劫財 = 用神", "亥水 七殺 = 忌神"), `stemRole` / `branchRole` (用神 / 喜神 / 忌神 from
`usefulGodCandidates.fuyi`; the branch by its 本氣 element), `lean` (喜 / 忌: the role of the dominant half — the stem
for 下生上, the branch for every other type, §3.2) and `weight` (the §3.2 reading: 蓋頭 halves a favourable branch, 截腳
empties a favourable stem or defuses an unfavourable one). `null` for a 中和 chart. It is the §3.4(a) strength view
only: re-judge when your 用神 comes from 調候, 通關, 格局 or 從/專旺, and weigh the flags and interactions before calling
the period good or bad. Rule text: `periodRules.xijiRule`.
`annual`: `ganzhi`, ten gods, `lifeStage`, `luckPillar` (the 大運 whose year span contains `--year`; `luckNote` when
none), `interactions` (歲干 / 歲支 against natal and current 大運; natal–luck pairs are in the luck entry),
`pillarRelations`, `flags`, `months[]` (each with `start`, `end`, `startLocal`), `period` (`start`, `end`, `startUtc`,
`startLocal`, `endUtc`, `note`). `periodRules` states the boundary rules and the time zone used. `--from D --to D`:
`periods.luck` / `periods.years` / `periods.months` (each with `overlapStart` / `overlapEnd`; months only for windows of
up to 3 years).

`day` (`--day`; with `yearPeriod` and `monthPeriod`, the dated 流年 and 流月 the date falls in) and `dayScan`
(`--days-from`/`--days-to`): §4.1.

Also computed: `luck.handover` (交運 label, §2); `luck.pillars[].pillarType` and `annual.pillarType` (§3.2);
`luck.pillars[].flags` — 十干敗亡 (very weak day master, §3.4a), 調候忌運 (§3.4c), 先天死關 (sixth 大運, §7);
`annual.flags` adds 歲傷日干 / 日犯歲君 (day stem vs 流年 stem), 運剋歲 (運干剋歲干 or 運支沖歲支), 晦氣 (淵海 天合地合
of the day or hour pillar, 淵海 運干合歲干, 三命 日干 / 時干合歲干 — each labelled), 陽刃沖合歲君 (流年 and / or 大運
沖, 六合 or 三合-partner of the natal 刃; one side only = "減半"); `minorLuck` and `annual.minorLuck` (小運, §4).
The flags are raw signals: the 有救 / 喜忌 exceptions of §6 are for you to apply.

## Sources

| Tag | Work | Local file |
|---|---|---|
| 陸 | 陸致極《八字命理學基礎教程》ch.9–10 (pp.192–221: 杜月笙, 李師科, 洪丕謨, 十干敗亡, 張作霖, 毛澤東), p.234 (徐樂吾) (PDF page = printed + 1) | `books/906157510-八字命理学基础教程-陆致极.pdf` |
| 林 | 林國雄《子平八字命理》排大運 / 算運數 / 神殺篇; p.124 (luck 合化); 實例篇 cases pp.168–172, 175, 190, 199–200, 207–209, 220–221 (PDF page = printed + 2) | `books/874058681-子平八字命理.pdf` |
| 培訓資料 | 《八字培訓資料》ch.2 §3–4, ch.3 §7–12 (p.39, pp.92–102), ch.14 壽元, ch.15 夭折 (pp.155–156) — course notes of the 涵辰 (李涵辰) school; its rules are that school's | `books/976145575-八字培训资料-命局-大运-流年作用关系.pdf` |
| 云博 | 云博《道家八字秘法》ch.4 (pp.105, 112, 128–129, 265), ch.11 六親 (pp.183–203), ch.17 壽元 (pp.249–251) | `books/840892522-云博-道家八字秘法.pdf` |
| 破繹 | Aaron et al.《破繹八字》p.28, pp.128–132 (合化 cases: 辜成允, the fire-局 burn case) | `books/980065450-破繹八字.pdf` |
| 淵海 / 李峰 | 徐升《淵海子平》原文 with 李峰's commentary (論起大運法, 論行小運法, 論大運, 論太歲吉凶, 論征太歲, 論晦氣; 論日刃 p.285; 印 death-luck pp.156–157, 174, 247–248, 471; 用食逢梟 pp.257–258); PDF pages (printed + 32) | `new_references/852113884-渊海子平.pdf` |
| 三命 | 萬民英《三命通會》§2.13 論大運, §2.14 論小運, §2.15 論太歲, §2.16 總論歲運, §4.3, §5.19 棄命從煞, §6.62 附論墓運, §6.72 論陽刃, §7.4 論小兒, §10.1 看命口訣 (ch.75–76) | `new_references/526909208-三命通会-精美排版.doc` |
| 子平真詮 / 子平易 | 沈孝瞻《子平真詮》with 子平易's commentary: 取運 chapters, 論相神 (pp.116–120), 論行運 (pp.275–281), 論行運成格變格 (pp.282–284) | `new_references/917233168-子平真诠-原文精解子平易.pdf` |

(`books/` = `~/Documents/projects/books/`; `new_references/` = `~/Documents/projects/WuYunLiuQi_expo/new_references/`.)
