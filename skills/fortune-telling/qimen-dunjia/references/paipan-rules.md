# 奇門遁甲 排盤 Rules: Building and Checking a Chart

**Use this file when** you have to build a 奇門遁甲 (Qi Men Dun Jia) chart by hand, check what the engine's `qimen` command printed, explain why two apps disagree, or tell a user which school a chart follows. It covers chart construction only. Symbol meanings and 格局 judgement are in the other qimen reference files.
**Before you read any chart,** state the system the chart uses: 陽盤 or 陰盤, 轉盤 or 飛盤, and 拆補, 置閏 or 茅山. The same moment gives different charts under different schools.

## Contents
1. Pipeline and variant axes
2. Calendar inputs: 四柱, 子時, 旬首 and 六儀
3. 時家 局: 遁, the 24-term 局 table, 三元, and the 拆補, 置閏 and 茅山 methods
4. 時家 轉盤 board algorithm (地盤, 值符/值使, 天盤, 八門, 八神, 寄宮, 天禽)
5. Plate variants: 八神 names, 天/地盤八神, 唐頤 "飛盤", 法竅 真飛盤 (`--plate fajiao`)
6. 陰盤 (道家, 李羽宸 / 李聖湘 school): 局 by sum, 隱干, 刻盤
7. 日家, 月家 and 年家 奇門 (`--scope day|month|year`)
8. Markers and lookup tables: 旬空, 驛馬, 伏吟/反吟, 擊刑, 入墓, 門迫, 五不遇時, 天顯時格
9. Engine verification notes (known pitfalls and bugs)
10. WORKED CHARTS (machine-readable validation fixtures)
11. How to weigh variants, and pitfalls
12. Sources

---

## 1. Pipeline and variant axes

The pipeline: moment → 四柱 → (遁, 局) → 地盤 → 旬首 → 值符 star and 值使 gate → 天盤 → 八門 → 八神 → markers.

| Axis | Options | Default in the books used here |
|---|---|---|
| 盤系 (system) | 陽盤 (classical, 節氣-based) / 陰盤 (道家, 局 from a numeric sum) | 陽盤 (全書, 張志春, 唐頤); 陰盤 (李羽宸, 李聖湘, 道家陰盤) |
| 起局法 (how the 局 is chosen) | 拆補 / 置閏 (超神接氣) / 茅山 | 張志春 and 法竅 recommend 拆補. 古今圖書集成 (quoted in 唐頤 轉運) uses 置閏. |
| 排盤法 (plate method) | 轉盤 (排宮, rotating ring) / 飛盤 (飛宮, 洛書 numeric flight) | 轉盤 (張志春, 唐頤, 李羽宸). 法竅 uses 飛盤 (engine `--plate fajiao`). |
| 中五 寄宮 | 坤二 always / 陽艮八 陰坤二 / 四維 by season / 寄門 by 節氣 | 轉盤 books use 坤二 (see §4.6); engine `--center kun2|gen-kun|siwei` (寄門 not computed) |
| 八神 set | 白虎/玄武 or 勾陳/朱雀 names; 天盤八神 or 地盤八神 | §5.1 |
| 子時 boundary | 早子 (the day changes at 23:00) / 晚子 (夜子) | 早子 (張志春 開悟; see §2.4) |
| Scope | 時家 / 日家 / 月家 / 年家 / 刻 (陰盤 刻盤) | 時家; engine `--scope day|month|year` (§7); 刻盤 not computed |

---

## 2. Calendar inputs

### 2.1 Year pillar
- The year pillar changes at the exact **立春** moment, not at Chinese New Year (全書 practice; 李羽宸 四柱).
- Year index = (Y − 4) mod 60, with 甲子 = 0, for any moment after 立春 of Gregorian year Y. Before 立春, use Y − 1.

### 2.2 Month pillar
- The month branch changes at each **節**: 立春→寅, 驚蟄→卯, 清明→辰, 立夏→巳, 芒種→午, 小暑→未, 立秋→申, 白露→酉, 寒露→戌, 立冬→亥, 大雪→子, 小寒→丑.
- The month stem comes from 五虎遁 (keyed on the year stem):

| Year stem | 甲/己 | 乙/庚 | 丙/辛 | 丁/壬 | 戊/癸 |
|---|---|---|---|---|---|
| 寅 month stem | 丙寅 | 戊寅 | 庚寅 | 壬寅 | 甲寅 |

### 2.3 Day pillar
- The day pillar runs as a continuous 60-day cycle.
- Check formula: day index = (JDN + 49) mod 60, where 甲子 = 0 and JDN is the civil-date Julian Day Number.
- Checks: 2000-01-01 → 54 = 戊午. 1995-06-11 → 9 = 癸酉 (matches 張志春 神奇 例一).

### 2.4 Hour pillar and 子時
- The 12 時辰 run 子 23–01, 丑 01–03, … 亥 21–23 (張志春 神奇; 李聖湘).
- The hour stem comes from **五鼠遁** (keyed on the day stem): 甲己→甲子, 乙庚→丙子, 丙辛→戊子, 丁壬→庚子, 戊癸→壬子 (張志春 神奇; 李羽宸 table).
- **早子時 / 子初換日 (default in these books).** From 23:00 the next day's pillar applies, and the 子 hour takes that new day's stem.
  - Evidence: 張志春 開悟 casts 2000-09-21 23:45 as 「22日子時」 = 庚辰 乙酉 癸未 壬子, 陰9局. The engine reproduces this.
- **晚子時 / 夜子 (variant; no book in this library prescribes it).** 23:00–24:00 keeps today's day pillar. Schools differ on the hour stem:
  - Some take the stem from today's day stem.
  - The common 八字 夜子 practice takes the next day's 子 stem.
  - Always say which convention you used.
- The day pillar also fixes the 三元 under 拆補, so the 子時 convention can change the 局 at 23:00.
- **True solar time.** None of the 奇門 books here discusses 真太陽時. They use civil clock hours. If the engine applies longitude or equation-of-time correction, say so. Near a 時辰 boundary, show both charts.

### 2.5 旬首, 六儀, and 空亡

六甲 hide under the 六儀. The 旬首 is the 甲 that heads the 10-pillar group of the **hour** pillar (時家). Use the day pillar for 日家, and so on.

| 旬首 | 遁干 (儀) | Hours (or days) in the 旬 | 旬空 (空亡) |
|---|---|---|---|
| 甲子 | 戊 | 甲子 … 癸酉 | 戌 亥 |
| 甲戌 | 己 | 甲戌 … 癸未 | 申 酉 |
| 甲申 | 庚 | 甲申 … 癸巳 | 午 未 |
| 甲午 | 辛 | 甲午 … 癸卯 | 辰 巳 |
| 甲辰 | 壬 | 甲辰 … 癸丑 | 寅 卯 |
| 甲寅 | 癸 | 甲寅 … 癸亥 | 子 丑 |

- Formula: 旬首 index = floor(gz / 10) × 10.
- The hour's position inside the 旬 equals its stem index (甲 = 0 … 癸 = 9). That number is the 值使 step count in §4.3.

---

## 3. 時家 局 determination (陽盤)

### 3.1 遁 (polarity)
- 陽遁 runs from 冬至 through 芒種: 六儀 go forward, 三奇 backward.
- 陰遁 runs from 夏至 through 大雪: 六儀 go backward, 三奇 forward (唐頤 轉運 原注; 全書).
- Under 拆補 the switch happens at the exact 冬至/夏至 交節 moment. Under 置閏 the switch follows the 元 blocks (§3.4).

### 3.2 The 24-term 局 table (上元 / 中元 / 下元)

| 卦 | 陽遁 term | 上 中 下 | 卦 | 陰遁 term | 上 中 下 |
|---|---|---|---|---|---|
| 坎 | 冬至 | 1 7 4 | 離 | 夏至 | 9 3 6 |
| 坎 | 小寒 | 2 8 5 | 離 | 小暑 | 8 2 5 |
| 坎 | 大寒 | 3 9 6 | 離 | 大暑 | 7 1 4 |
| 艮 | 立春 | 8 5 2 | 坤 | 立秋 | 2 5 8 |
| 艮 | 雨水 | 9 6 3 | 坤 | 處暑 | 1 4 7 |
| 艮 | 驚蟄 | 1 7 4 | 坤 | 白露 | 9 3 6 |
| 震 | 春分 | 3 9 6 | 兌 | 秋分 | 7 1 4 |
| 震 | 清明 | 4 1 7 | 兌 | 寒露 | 6 9 3 |
| 震 | 穀雨 | 5 2 8 | 兌 | 霜降 | 5 8 2 |
| 巽 | 立夏 | 4 1 7 | 乾 | 立冬 | 6 9 3 |
| 巽 | 小滿 | 5 2 8 | 乾 | 小雪 | 5 8 2 |
| 巽 | 芒種 | 6 3 9 | 乾 | 大雪 | 4 7 1 |

**Verification.** The 歌訣 「冬至驚蟄一七四，小寒二八五…」 and 「夏至白露九三六…」 is printed identically in five books:
- 法竅 (卷), 張志春 神奇, 唐頤 吉凶 (twice), 經典版 and 秘笈.
- 唐頤 轉運 also gives the same table in grid form.
- 全書's OCR line garbles 小暑 as 「八五二」. That is an OCR error; every other source has 八二五.
- **Inverse cross-check** (法竅 起時奇法 「一局統四氣」, PDF p.164–165): each 局 number serves four (term, 元) slots.
  Checked against the table above, all 72 slots agree:

| 陽局 | Slots | 陰局 | Slots |
|---|---|---|---|
| 1 | 冬至上 驚蟄上 清明中 立夏中 | 9 | 夏至上 白露上 寒露中 立冬中 |
| 7 | 冬至中 驚蟄中 清明下 立夏下 | 3 | 夏至中 白露中 寒露下 立冬下 |
| 4 | 冬至下 驚蟄下 清明上 立夏上 | 6 | 夏至下 白露下 寒露上 立冬上 |
| 2 | 小寒上 立春下 穀雨中 小滿中 | 8 | 小暑上 立秋下 霜降中 小雪中 |
| 8 | 小寒中 立春上 穀雨下 小滿下 | 2 | 小暑中 立秋上 霜降下 小雪下 |
| 5 | 小寒下 立春中 穀雨上 小滿上 | 5 | 小暑下 立秋中 霜降上 小雪上 |
| 3 | 大寒上 雨水下 春分上 芒種中 | 7 | 大暑上 處暑下 秋分上 大雪中 |
| 9 | 大寒中 雨水上 春分中 芒種下 | 1 | 大暑中 處暑上 秋分中 大雪下 |
| 6 | 大寒下 雨水中 春分下 芒種上 | 4 | 大暑下 處暑中 秋分下 大雪上 |

**Generator check** (useful for unit tests):
- 上元 of the first term of each 卦 = that 卦's palace number (冬至1, 立春8, 春分3, 立夏4, 夏至9, 立秋2, 秋分7, 立冬6).
- The next two terms step +1 (陽) or −1 (陰).
- 中元 = 上元 + 6 and 下元 = 上元 + 12 for 陽, or −6 / −12 for 陰, taken mod 9 with 0 → 9.
- Why +6: 60 時辰 = 6 full cycles of 9 palaces plus 6 (張志春 神奇, quoting 趙漢雄).

### 3.3 三元 by 符頭
- The 符頭 of a day is the nearest 甲 or 己 day at or before it. Each 符頭 governs 5 days = 60 時辰.
- The 符頭 branch gives the 元: 子午卯酉 → 上元; 寅申巳亥 → 中元; 辰戌丑未 → 下元 (唐頤 轉運 原注; 張志春 神奇).
- Formula: 元 = floor(dayIndex / 5) mod 3, where 0 = 上, 1 = 中, 2 = 下.
- 上元 符頭: 甲子, 己卯, 甲午, 己酉. 中元: 己巳, 甲申, 己亥, 甲寅. 下元: 甲戌, 己丑, 甲辰, 己未.

### 3.4 Three methods for the 節氣 / 符頭 mismatch

24 terms × 15 days = 360 days, but a year is 365.2422 days. 符頭 therefore drift against the 交節 moments (張志春 神奇).

The classical vocabulary, from 古今圖書集成 as quoted in 唐頤 轉運:
- **正授**: the 上元 符頭 falls on the 交節 day.
- **超神**: the 符頭 comes before the 節. This is the usual case.
- **閏奇**: the inserted repeat 元 block.
- **接氣**: the 符頭 comes after the 節. This normally happens right after a 閏.
- The cycle runs 正授 → 超神 → 閏奇 → 接氣 → 正授.

#### A. 拆補法 (split and patch; engine default)
- **Term**: the 節氣 in force at the exact moment, i.e. the last 交節 at or before the moment, compared at minute precision.
- **元**: from the day pillar's 符頭 (§3.3).
- **局** = table[term][元].
- Consequence: a term starts with whatever 元 its first day's 符頭 dictates, possibly a "残" partial 元. The leftover days at the end of the term are "補" with the 元 that is current then. The pattern is "残上–中–下–補上" or "残下–上–中–補下" (張志春 神奇, 第三章五–六).
- 法竅 論拆局補局 describes the same scheme at 刻 precision, using the 時憲書 交節 time. Its worked 丙申 example: 立春 at 丙子 丑正一刻 → 立春下局 from that moment, then 己卯 立春上局, and so on.
  - The OCR of that passage says 「己未…作白露上局」. That must read 下局, because 己未 is a 下元 符頭.
- Boundary Q&A (張志春 開悟): "Use the 交節 moment. Before it, use the previous term; after it, the new one."
  - Example: 1998-11-07 10:00 is still 霜降 (立冬 comes at 23:08). The day is 戊午, 符頭 甲寅 → 中元 → 陰8局.
- 張志春 recommends 拆補 explicitly ("提倡使用拆補法定局"). 法竅 calls 拆補 "最要之關鍵".

#### B. 置閏法 (insert a leap 元; traditional)
- The 元 run as an unbroken sequence of 5-day blocks starting on 符頭 days. Each run of three blocks (上中下) is assigned to one term in order.
- **超神**: the new term's 上元 starts on the 上元 符頭 day before its 交節. Example: 1995 立春 fell on 丙寅 day, so 立春上元 started two days earlier on 甲子 (張志春 神奇).
- **Leap rule**: when 超神 reaches about 9 days, insert a full repeat of the term's three 元 (15 days). This is allowed **only in 芒種 (before 夏至) or 大雪 (before 冬至)**, so the 陰/陽 switch is never smeared (唐頤 轉運 原文; 張志春).
  - After the leap the 符頭 lags the 節 (接氣). The leftover days after the next 交節 still use the repeated term's blocks until the next 上元 符頭.
- **Classical worked case** (古今圖書集成 in 唐頤 轉運). 萬曆己丑 (1589) 大雪 交 on 癸卯 (10/29); 大雪 上元 had already started on 甲午 (10/20), 9 days early.
  - 大雪's 三元 finished on 甲辰/戊申.
  - The span 己酉–癸丑 is a 大雪 閏 上局, 陰4 (not 冬至 陽1).
  - 甲寅–戊午 is 閏 中局 (陰7). 己未–癸亥 is 閏 下局 (陰1).
  - 冬至 上局 (陽1) starts only on 甲子 (11/20). 冬至 actually fell on 戊午, so this is 接氣 by 5 days.
  - Do not re-check 1589 dates with a modern astronomical library. The Ming 大統曆 dates differ; the lunar-javascript library gives 大雪 1589 on 甲辰.
- **Threshold disagreement (flag it):**
  - 古今圖書集成 inserts the leap at exactly 9 days 超.
  - 劉廣斌 also inserts at 9 days (1995 大雪).
  - 劉金喜 and 郭志誠/李至高, with 張志春 agreeing, did not leap at "only just 9 days". They leapt at the next eligible term instead (芒種 1996).
  - The project engine's 置閏 port (bigfishmarquis) leaps only when 超神 > 9 days. It therefore differs from 古今圖書集成 at exactly 9.
  - Result: on some days the 置閏 schools differ by a whole 局 (張志春's example: 1996-04-03 is 陽9 under 劉廣斌, 陽1 under the others).

#### C. 茅山法
- Start at the exact 交節 moment with the term's 上元 局. Use it for 60 時辰, then 中元 for 60 時辰, then 下元 until the next 交節.
- The 下元 is truncated or stretched to fit. 日干支 符頭 are ignored (張志春 神奇).
- Ambiguity: whether to count 時辰 from the exact 交節 minute or from the start of the 時辰 that contains it. The engine counts elapsed 2-hour units from the exact moment.
- 張志春 calls it impractical without a printed almanac.

**Which to use.** Default to 拆補. Name the method on every chart. If a chart falls within about 10 days before 冬至/夏至, or near any 交節, warn that 置閏 or 茅山 users may see a different 局.

---

## 4. 時家 轉盤 (排宮法) board algorithm

### 4.1 Palaces and home positions

```
巽4 杜門 天輔 | 離9 景門 天英 | 坤2 死門 天芮
震3 傷門 天沖 | 中5  —   天禽 | 兌7 驚門 天柱
艮8 生門 天任 | 坎1 休門 天蓬 | 乾6 開門 天心
```

- 洛書 numeric order (used for 地盤 and 值使 counting): 1→2→…→9→1. It **includes** 5.
- Clockwise ring R (used for rotating stars, gates and deities), from 坎: **1 → 8 → 3 → 4 → 9 → 2 → 7 → 6 → 1**.
- In 轉盤, stars and gates always rotate clockwise around R. Only 地盤 laying, 值使 counting and 八神 reverse for 陰遁 (唐頤 轉運 凡例: 陰遁 counts backward only on the 九宮 numbers; on the 八卦 ring both 遁 go forward; 李聖湘 第九節).
- Palace branches: 1子, 8丑寅, 3卯, 4辰巳, 9午, 2未申, 7酉, 6戌亥.

### 4.2 地盤 (earth plate)
- The fixed sequence 戊 己 庚 辛 壬 癸 丁 丙 乙 starts with 戊 in palace = 局 number.
- 陽遁 goes 1→9; 陰遁 goes 9→1. Both pass through 5.
- Formula for the i-th stem (i = 0…8): 陽 palace = ((局 − 1 + i) mod 9) + 1; 陰 palace = ((局 − 1 − i) mod 9) + 1.
- Example, 陽1: 戊1 己2 庚3 辛4 壬5 癸6 丁7 丙8 乙9.
- Example, 陰9: 戊9 己8 庚7 辛6 壬5 癸4 丁3 丙2 乙1.
- The stem at 中5 is lodged for display and judgement; see §4.6.

### 4.3 值符 (on-duty star) and 值使 (on-duty gate)
1. Find the hour's 旬首 → its 儀 (§2.5) → that 儀's 地盤 palace H.
2. **值符** = home star of H. **值使** = home gate of H.
   - If H = 5: 值符 = 天禽, which travels with 天芮 (§4.7). 值使 = 死門, the gate of 坤二, under the 寄坤 rule.
   - 唐頤 names such charts 「值符天禽」 (e.g. 陽1 乙巳: 值符天禽在離九宮). 張志春 does the same (陰8 戊戌).
3. **值符隨時干**: the 值符 star goes to the 地盤 palace of the hour stem.
   - If the hour stem is 甲, use the 旬首儀. The chart is then 伏吟 (星 and 干 at home).
   - If that palace is 5 → **坤二**.
4. **值使隨時宮**: let steps = the hour stem index within the 旬 (甲0 … 癸9), equivalently (時支 − 旬首支) mod 12.
   - Start from H itself. Note that H may be 5.
   - Move ±1 per step in 洛書 numeric order: 陽 +1, 陰 −1, wrapping 9↔1 and **passing through 5**.
   - If you land on 5, the 值使 lodges in **坤二** (both 遁; §4.6).
   - Worked text: 張志春 神奇. 陽2局, 壬戌 hour, 旬首 甲寅癸 at 7 → 寅7 卯8 辰9 巳1 午2 未3 申4 酉5 戌6 → 驚門 at 6.
   - 李羽宸 counts inclusively ("8步" from 甲子 to 辛未). It is the same position. Do not double-count.

### 4.4 天盤 (heaven plate: 九星 with their 天盤干)
- Rotate the 8-star ring so the 值符 star sits on its 落宮. Every star keeps the 地盤 stem of its **home** palace; that stem becomes the 天盤干 where the star lands.
- Ring order, clockwise from 坎: 蓬1 → 任8 → 沖3 → 輔4 → 英9 → 芮2 → 柱7 → 心6.
- shift = idx_R(落宮) − idx_R(home of 值符; use 2 if home is 5). Each star moves from home h to R[idx_R(h) + shift].
- 天禽 rides 天芮: it lands in 天芮's palace and carries the 中5 地盤 stem as a second 天盤干. That palace shows e.g. 「天芮禽 乙庚」 (張志春 神奇 例一).

### 4.5 八門 (gates)
- Place the 值使 gate on its landing palace. Fill the other gates in fixed order **休 生 傷 杜 景 死 驚 開** clockwise along R, for both 遁 (李聖湘 第九節; 張志春).
- Equivalently, apply the same ring shift to every home gate. The gate shift is generally different from the star shift.
- 中5 never holds a gate.

### 4.6 中五 寄宮 rules (**record of the user's project finding**)

| Context | Rule | Evidence |
|---|---|---|
| 值符 落宮 when the hour stem's 地盤 palace is 5 | → 坤二 (both 遁) | 張志春 神奇 (1995-01-26 陽9: 「值符天沖星落5宮寄坤2宮」); 唐頤 趨吉 「值符天英星在中五宮，寄於坤二宮」 |
| 值使 lands on 5 | → **坤二, both 遁** | 唐頤 PDF figures: 阳1丙戌 draws 傷門 in the 坤二 cell; 53 陽 + 57 陰 prose statements 「值使…在中五宮，寄于坤二宮」; 張志春 (阳1 丁丑: 「值使死門運轉到五宮，寄二宮」); 李羽宸 / 李聖湘 「落中宮則寄坤宮」 |
| 值使 counting when 旬首 is at 5 | gate name = 死門 (寄坤 gate); **counting starts from 5 itself** | 唐頤 轉運 阳1 乙巳: 「值使死門在乾六宮」 (5 → 6). 張志春 陰8 戊戌: 午5 未4 … 戌1 |
| 天禽 and the center 地盤 stem | travel with 天芮; the center stem is read in 坤二's 地盤 (張志春: 1995-01-26 坤2 shows 辛加庚 **and** 辛加癸, with 癸 = the center stem, in 陽遁) | 張志春 神奇; 李羽宸 grid (坤宮 「壬丙」 in 陽7); 唐頤 凡例 「天禽無位，寄在坤二宮」 |
| 八神 when 值符 落 5 | start from 坤二 | follows from the 值符 rule |

- **Project validation finding** (qiMenDunJia `docs/validation.md`): the earlier engine inherited a 3meta rule that lodged a centre-landing 陽遁 值使 in 艮八. The 唐頤 figures and prose prove **坤二 for both 遁**.
- After the fix, the engine matched 99.19% of 1066 PDF-figure charts. The residue was traced to parsing artifacts, not engine errors.
- The fix diverges from 3meta only on 值使/八門 for 旬首-at-centre charts.
- Other conventions exist. Use them only when a school explicitly asks for them:
  - 陽遁 寄艮八 / 陰遁 寄坤二 (`--center gen-kun`): used by 法竅 飛盤 圖式 (「陽遁九局五宮之星符，均寄於艮宮」,
    「陰遁…均寄於坤宮」, 起時奇法) and some 轉盤 software (3meta lodges a centre 陽遁 值使 in 艮8).
  - 寄四維 by season (`--center siwei`): 法竅 論寄宮 — 立春 → 艮 (生門), 立夏 → 巽 (杜門), 立秋 → 坤 (死門), 立冬 → 乾
    (開門), i.e. 立春–穀雨 艮8, 立夏–大暑 巽4, 立秋–霜降 坤2, 立冬–大寒 乾6 (the term in force at the moment). The
    author's own preference (「較之專寄於二八兩宮者，尤通元妙」), and 論奇門定向 repeats it.
  - 寄門 by 節氣 triad: 法竅 論中五 — 冬至 3 terms 休門, 立春 生, 春分 傷, 立夏 杜, 夏至 景, 立秋 死, 秋分 驚, 立冬 開.
    **Not computed.**
  - 張志春 lists 坤二 / 艮八 / 四維 as known variants and uses 坤二.
- **How the engine applies a 寄宮 J on the 轉盤** (no book prints a 轉盤 chart under 艮八 or 四維, so this is the
  plain generalisation of the 坤二 rule, not a validated one): the centre 地盤 stem is shown in J (`extraEarthStem`);
  天禽 and the centre stem ride with J's home star (天任 for 艮8, 天輔 for 巽4, 天心 for 乾6); a 值符 or 值使 landing
  on 5 goes to J; a 旬首 at 5 takes J's gate as 值使 (論寄宮: 艮 用生門, 巽 用杜門, 坤 用死門, 乾 用開門) and J as its
  ring home. The 值使 count still starts at 5 itself. With `--center kun2` (default) the output is unchanged.

### 4.7 天禽 handling summary (轉盤)
- 天禽 never occupies an outer palace alone. It always sits with 天芮, carrying the 中5 地盤 stem.
- If the 旬首儀 is at 5, the 值符 is 天禽. Rotate it as 天芮 (天芮 and 天禽 land together on the hour-stem palace). The 值使 is 死門.
- 陰盤 (李羽宸) lists 九星 as 「天禽不用」 but still carries the centre stem with 天芮 (Chart F).

### 4.8 八神 (spirits)
- 小值符加大值符: the 值符 spirit sits on the 天盤 值符 star's palace (坤二 if 5).
- Then follow the order **值符 → 螣蛇 → 太陰 → 六合 → 白虎 → 玄武 → 九地 → 九天**:
  - 陽遁: clockwise along R (1 → 8 → 3 → 4 → 9 → 2 → 7 → 6).
  - 陰遁: counter-clockwise (1 → 6 → 7 → 2 → 9 → 4 → 3 → 8).
- Sources: 張志春 神奇 第十步; 唐頤 轉運 「小直符加大直符…陽順陰逆」; 李聖湘 第八節; 李羽宸 (八神 sit over the 天盤符頭干).
- 烟波 mnemonic check: 六合 is 3 positions ahead of 值符, 太陰 2 ahead; 九天 is 1 behind, 九地 2 behind (法竅 論直符用法).
- **Relative-position check, both 遁** (唐頤 趨吉 附錄 遁甲神機賦, PDF p.588: 「陽符左為前數，陰符右為前尋」). Count
  "ahead" clockwise along R in both 遁:
  - 陽遁: 九天 後一, 九地 後二, 六合 前三, 太陰 前二.
  - 陰遁: 九天 前一, 九地 前二, 六合 前五, and the text prints 太陰 **前七**. **Book-internal correction:** the book's
    own charts put 太陰 **前六** (陰9 甲子, p.39: 值符 離9 → 九天 坤2, 九地 兌7, 六合 艮8, 太陰 震3). 前六 is what the
    counter-clockwise order above produces, and it is what the engine prints; read 「前七」 as a text error.

### 4.9 Compact pseudo-code (轉盤)

```
R = [1,8,3,4,9,2,7,6]; seq = 戊己庚辛壬癸丁丙乙
earth[p]   : seq[i] at ((ju-1±i) mod 9)+1        # + for 陽, − for 陰
xun        = floor(hourGZ/10)*10; yi = 六儀[xun]
H          = palace of yi in earth                # may be 5
fuStar     = homeStar[H==5 ? 禽(as 芮,2) : H]
shiGate    = homeGate[H==5 ? 2 : H]               # 死門 when H==5
tgt        = palace of (hourStem==甲 ? yi : hourStem) in earth; if tgt==5: tgt=2
steps      = hourStemIndex                        # 0..9 inside the 旬
zs         = H; repeat steps: zs = 陽 ? zs%9+1 : (zs+7)%9+1   # passes through 5
if zs==5: zs = 2
stars: rotate ring so fuStar(home or 2) → tgt; each star carries earth[home]; 禽 rides 芮 with earth[5]
gates: rotate ring so shiGate → zs, fixed order 休生傷杜景死驚開 clockwise
deities: 值符 at tgt; 陽 clockwise / 陰 counter-clockwise along R
```

---

## 5. Plate variants

### 5.1 八神 naming and placement variants

| Set | Order | Used by |
|---|---|---|
| Modern 八神 | 值符 螣蛇 太陰 六合 **白虎 玄武** 九地 九天 | 張志春; 唐頤 趨吉 (陰遁 charts); 李羽宸; 李聖湘 |
| Classical 八詐門 | 直符 螣蛇 太陰 六合 **勾陳 朱雀** 九地 九天 | 古今圖書集成 (both worked charts in 唐頤 轉運, **陽 and 陰**); 法竅 (both 遁, e.g. 陰9 例: 勾陳 in 坎, 朱雀 in 乾) |
| 唐頤 轉運 陽遁 grids | same slots, labelled 勾陳 / 朱雀 | the project calls this "飛盤·九神". The placement is identical; only the names differ |
| 九神 (9 positions, with 太常) | 值符 螣蛇 太陰 六合 勾陳 太常 朱雀 九地 九天 (陽順). 秘笈's 陰遁 line swaps in 白虎 and 玄武 | 秘笈 (OCR line is ambiguous); used on 九宮 飛 boards |

- 白虎 ≡ 勾陳 and 玄武 ≡ 朱雀 occupy the same slots (張志春 writes 「白虎（勾陳）、玄武（朱雀）」). The interpretations differ, so report which label a chart uses.
- **天盤八神 vs 地盤八神**:
  - Most authors make the 小值符 follow the 天盤 值符 (moving every 時辰).
  - 劉廣斌 (cited in 張志春 神奇) uses 地盤八神: the 小值符 sits on the 地盤 旬首儀 palace and changes only every 旬.
  - 張志春 uses the 天盤 version only.

### 5.2 "飛盤" in 唐頤 vs 真飛盤
- 唐頤's series labels its grids 「飛盤排布」, but the boards equal 轉盤 cell for cell (project validation: 99.75% markdown and 99.19% PDF, residue = OCR).
- Treat 唐頤 "飛盤" as 轉盤 with 勾陳/朱雀 names. Do not confuse it with 法竅.

### 5.3 法竅 真飛盤 (飛宮法), after 錫孟樨 奇門法竅 — engine `--plate fajiao`

The author argues that the 轉盤 18-局 "rotating overlay" loses the 飛布 method and wrongly puts two stars and two 儀
in 坤 (論飛宮). Sources: 論飛宮, 論直使, 論八神, 論中宮用門, 卷五 活圖捷法 (PDF p.122–123), 八神行宮圖說, 間宮直使圖說,
陽一局 飛宮圖式 (p.127), 起時奇法 (p.182), 論日奇法 (p.24), 論玉女守門.

- **地盤**: same as 轉盤 (戊 at the 局 palace, 陽順陰逆 through 1–9 including 5).
- **天盤 (九星 + 干)**: put the 值符 star (home of the 旬首儀, may be 天禽 at 5) on the 地盤 palace of the hour stem
  (旬首儀 for 甲), which **may be 5**. Every star moves by the same numeric offset through all nine palaces
  (蓬芮沖輔禽心柱任英 in 洛書 order: 「陽遁…均順飛一二三四五六七八九宮」, 陰遁 「逆飛九八七…」 — the same shift)
  and carries its home 地盤 stem.
- **值使**: the gate of the 旬首 palace (旬首 at 5: the 寄宮 gate, 「甲辰在中五，禽星為直符，寄宮之門為直使」).
  Count from the 旬首 palace (5 itself when the 旬首 is there) one palace per hour of the 旬 through the **nine**
  palaces, 陽 +1 / 陰 −1. If the count lands on 5: **不入中五而逾於六 (陽) / 逾於四 (陰)**.
  - Evidence that the count runs through the nine palaces (not "8 outer palaces, one step per hour"):
    論玉女守門 — at 冬至上元 the 值使 「必加」 the 地盤 丁 palace (兌7) at 庚午 己卯 戊子 丁酉 丙午 乙卯: from 1, 2, 3,
    4, 5, 6 with 6, 5, 4, 3, 2, 1 steps, all → 7 only by nine-palace counting (the 甲辰旬 case also proves the
    count starts at 5). 論日奇法 — 陽1 庚子 day: 杜門 (4) + 6 → **坎1** (「即以杜門為直使加坎」; PDF text layer checked).
    間宮直使圖說 — the 值使 "rotates into the centre" (輪至中宮), which only happens with nine-palace counting.
- **Other gates**: fill the eight outer palaces in numeric order from the 值使, in the 卦氣 order 休 死 傷 杜 開 驚 生 景
  (陽 ascending 1 2 3 4 6 7 8 9; 陰 descending, i.e. 景 生 驚 開 杜 傷 死 休 — 論直使, citing 《真授秘集》). 論日奇法:
  「杜門為直使加坎、開坤、驚震、生巽、景乾、休兌、死艮」. No gate in 5 (論中宮用門: 「此方無門，則杜塞不通」).
- **八神**: 「八神不用飛宮」 — 直符 on the 值符 star's palace (小直符加大直符), then 螣蛇 太陰 六合 X Y 九地 九天 along
  坎艮震巽離坤兌乾 (1 8 3 4 9 2 7 6), 陽 forward, 陰 backward (八神行宮圖說). 值符 in 5 → start from the 寄宮
  (「如五中宮直符，即按寄宮卦位之八神次序布之」). Names in slots X/Y: **陽 勾陳/朱雀; 陰 白虎/元武(玄武)** per 起時奇法
  (p.182: 「陰遁以直符、螣蛇、太陰、六合、白虎、元武、九地、九天為次」); 八神行宮圖說 prints 勾陳/朱雀 for 陰 as well
  (陰9 例: 勾陳 in 坎, 朱雀 in 乾). Book-internal conflict; the engine prints 白虎/玄武 for 陰遁.
- **寄宮**: the printed 圖式 lodge the centre star and stems in 艮8 (陽) / 坤2 (陰) — p.127 shows 「禽 壬」 in 艮 —
  default `--center gen-kun`; `--center siwei` gives the author's preferred 寄四維; `--center kun2` is accepted. The
  寄宮 palace shows the centre 天盤 star/stem (`extraStar`, `extraHeavenStem`) and the centre 地盤 stem.
- **局**: 拆補/超接 as for 轉盤 (起時奇法 uses the same 子午卯酉/寅申巳亥/辰戌丑未 符頭 元); `--method`/`--system` apply.
- **Validation**: `shared/cn-engine/tests/oracles/check_fajiao_book.ts` reproduces **17/17** book placements: the 9 of
  the user's `fixtures-fajiao.json` (陽1 甲子/乙丑/丙寅/丙子; 陰9 甲子/乙丑/丙子; 陰8 甲子/乙丑), the two 論日奇法
  boards (stars, stems, all gates) and the six 玉女守門 hours.
- **Difference from the user's earlier engine (`@qmdj/core` 法窍飞盘)**: it advances every gate one outer palace per
  hour (skip-centre stepping), which agrees with the nine-palace count only until the count passes 5. On 2,000
  random charts the two engines agree on 局, 地盤, 天盤 stars and stems, 值符 and 八神 in all 2,000; gates/值使
  differ in 1,081 (all explained by this rule or the 旬首-at-5 case). Its rule fails 5 of the 6 玉女守門 hours and the
  論日奇法 陽 example; the engine follows the book.
- **OPEN issue (do not "fix" silently)**:
  - The 活圖捷法 section (PDF p.123) prints 陰9 甲戌旬 丙子 值使 生門 at **坤二**.
  - The book's own canonical 起時奇法 (p.182) gives **乾六** (8 → 7 → 6), and so does the nine-palace count.
  - The PDF text layer confirms this is a genuine misprint or conflation, not OCR. The 值符 also sits at 坤二 in that sentence.
  - The engine follows the canonical 乾六, as the user decided (`referenceBooks/notes/OPEN-法竅-值使-跨旬-存疑.md`).
- **Centre 值使 under 飛盤** (旬首 at 5): 法竅 論中宮用門 posits a 寄門 without a worked chart. The engine names the
  寄宮 gate, counts from 5 (as 玉女守門 requires) and applies 逾六/逾四 when the count stays on 5; it says so in
  `centerNote`. Treat it as experimental.

---

## 6. 陰盤 奇門 (道家 school: 李羽宸·黃恆堉, 李聖湘, 道家陰盤)

### 6.1 局 and 遁
- **遁**: 冬至 → 夏至 = 陽遁; 夏至 → 冬至 = 陰遁. There is no 三元, 超接 or 拆補 (李羽宸 第一節(二); 李聖湘 第二節).
- **局** = (年支序 + 農曆月 + 農曆日 + 時支序) mod 9, with remainder 0 → 9. Branch ordinals run 子1 … 亥12. Month and day are the plain **lunar** numbers, ignoring 節氣 (「直取月份數，不用考慮是否交節氣」).
- Worked checks:
  - 李羽宸: 2019-06-11 14:20 = 農曆五月初九, 己亥 庚午 己卯 辛未 → 12 + 5 + 9 + 8 = 34 → 7 → **陽7局**.
  - 李聖湘: 2006-05-23 戌時, 農曆四月廿六, 丙戌 … 庚戌 → 11 + 4 + 26 + 11 = 52 → 7 → 陽7局.
  - 道家陰盤 (per the project manifest): 2023-08-19 巳時 → 4 + 7 + 4 + 6 = 21 → 陰3; 2024-09-07 未時 → 5 + 8 + 5 + 8 = 26 → 陰8.
- The year branch follows the 立春 year. 李羽宸 states 「年柱、時柱取地支數；月柱、日柱取農曆數」: the year and hour numbers come from the four-pillar 年柱 / 時柱 (which change at 立春), while only the month and day are lunar numbers. 李聖湘 also builds the four pillars first (第十一章 第一節). So between lunar New Year and 立春 (or the reverse) the 陰盤 局 uses the 立春 year branch, not the lunar year. Example: 2004-02-04 19:24 (before 立春 that evening, lunar 甲申年正月十四) → 癸未 → 8 + 1 + 14 + 11 = 34 → **陽7局**. The user's `@qmdj/core` oracle takes the lunar year here (甲申 → 陽8局); the engine follows the books.
- **Unverified edges**: none of the three books states the rule for remainder 0 (9 is the only sensible reading) or for a **leap lunar month**. The engine uses the month number unchanged. Flag both when they occur.
- "拆補" in 道家陰盤 means the 拆/補/移 feng-shui remedy, **not** a 局 method. Do not confuse the two.

### 6.2 Board
- 地盤: 戊 at the 局 palace, 陽 forward / 陰 backward, centre 寄坤.
- 天盤: put the 符頭干 (旬首儀) over the hour stem's 地盤 palace and rotate clockwise.
- 九星: the 值符 star rotates to the 值符 palace, always clockwise; 天禽 is not used.
- 八神: the 值符 spirit sits on the 天盤 符頭干; 陽 clockwise, 陰 counter-clockwise.
- 值使: steps from 旬首 to the hour, flown 陽順陰逆 through 九宮 including 5, 寄坤. Then 休生傷杜景死驚開 clockwise.
- Sources: 李羽宸 第一節 (五)–(八); 李聖湘 第七–九節.
- **Finding: for a given (遁, 局) the 陰盤 plate is identical to the 轉盤 plate.**
  - Checked cell by cell against 李羽宸 陽7 辛未 and 李聖湘 陽7 庚戌 (Charts F and G).
  - The project validated 6/6 examples across the three books on 局 + 值符 + 值使.
  - An older manifest note claiming "天盤 differs" is superseded.
- 陰盤 lodges the centre 地盤 stem in 坤宮 for **both** 遁 (李羽宸 陽7: 坤 shows 「壬丙」).

### 6.3 隱干 (引干 / 暗干)
- Put the **hour stem** (旬首儀 if the hour stem is 甲) in the **值使門's palace**. Then lay the remaining stems clockwise in the order the 天盤干 occur around the ring (李羽宸 第九節; 李聖湘 第十節). The pair-stem 「壬丙」 (天芮 + centre) moves as one unit.
- **伏吟 exception** (李羽宸): if the 隱干 would equal the 天/地盤 stem of the 值使 palace, as on 甲 hours:
  - Start the 引干 at 中5 (寄坤) with that 儀.
  - Fly the 9 stems in 洛書 order (陽 5 → 6 → … → 4; 陰 reversed) in the sequence 戊己庚辛壬癸丁丙乙, rotated to begin at that 儀.
  - Example: 2019-05-22 甲戌 hour, 陽9 → 己5 庚6 辛7 壬8 癸9 丁1 丙2 乙3 戊4.
- 李聖湘 says "天盤的順序或者地盤的三奇六儀順序"; the two give the same cyclic order, so the books agree. He is silent on the 伏吟 case.
- **Trigger, as read here:** 李羽宸 says 「若逢伏吟盘，宫位天地盘与引干符号相同」, so the exception needs 天 = 地 = 隱干 at the 值使
  palace. That holds on every 甲 hour, every 癸亥 hour, and on a few 寄宮 coincidences.
  - About 9% of board-hours put the hour stem's 天盤 palace on the 值使 palace without 伏吟. There 隱干 = 天盤 in every
    palace (only 地盤 differs). No book re-flies these, so the engine keeps the normal rule.
- **Engine:** `qimen --system yin` (時家, 轉盤/`fei`) computes this as `palaces[].yinGan` + `extraYinGan` (the 中五 stem that
  rides along) + `yinGanNote`. On a 伏吟 board, palace 5 gets the starting 儀 and the 寄宮 repeats it as `extraYinGan`.
  `qimen-chart` draws it as 隱X. It reproduces Charts F and G and the 甲戌 example above cell by cell.

### 6.4 Markers in 陰盤 practice
- 空亡 and 驛馬 are taken from the **hour pillar** (時空, 時馬).
- The "奇門四害" are 門迫 > 擊刑 > 入墓 > 空亡 (道家陰盤; 李聖湘 p.81). One symbol that is both 擊刑 and 入墓 counts as 擊刑.
- 陰盤 applies 擊刑 and 入墓 to **any** 天/地盤 stem in the palace (§8), not only to the 值符儀.

### 6.5 刻盤 (10-minute chart, 李羽宸 第二節)
- Split each 時辰 into 12 刻 of 10 minutes each, 子 … 亥.
  - Example for 未時: 13:00–13:09 子, 13:10 丑 … 14:20–14:29 申 … 14:50–14:59 亥.
- 刻干 = 五鼠遁 from the **hour stem**, treated as if it were a day stem. Example: 辛未 hour, 14:20 → 丙申 刻.
- 局 = (年支序 + 農曆月 + 農曆日 + 時支序 + 刻支序) mod 9. Example: 12 + 5 + 9 + 8 + 9 = 43 → 陽7.
- 旬首, 符頭, 空亡 and 馬 come from the 刻柱. The board is otherwise built as in the hour chart.
  - Example: 丙申 刻 → 甲午旬 辛 at 坎1 → 值符 天蓬, 值使 休門.
- For reading, the pillars shift one place: 月→年, 日→月, 時→日, 刻→時.

---

## 7. 日家, 月家 and 年家 奇門 (`--scope day|month|year`)

Board rules follow 時家 with the driving pillar swapped in (全書: 「將甲頭直符之星，逐年干轉，直使隨年支逆飛」;
月家 「逐地下月干…隨月支飛泊」; 唐頤 吉凶 the same). `--plate` and `--center` apply as for 時家.

| Scope | 符 follows | 使 follows | 旬空 / 驛馬 from |
|---|---|---|---|
| 年家 | year stem (立春 year) | year branch | year pillar |
| 月家 | month stem (節 month) | month branch | month pillar |
| 日家 | day stem | day branch | day pillar |

All four scopes are described in 全書, 唐頤 吉凶 and 法竅. The hour-only patterns (五不遇時, 時干入墓, 天顯時格) are
not applied to 年/月/日家 boards.

- **年家**: always 陰遁, one 局 per 60-year 元.
  - 上元 甲子 → 陰1 (坎), 中元 → 陰4 (巽), 下元 → 陰7 (兌) (全書; 唐頤 吉凶; 法竅 「上中下三局即陰遁一四七三局飛布法也」).
  - Anchor: 全書 / 法竅 say 嘉靖43年 (1564) 甲子 started on **杜門**, moving every 10 years to 休門 at 萬曆甲午 (1594), in
    the order 杜傷死休景生. That is exactly 陰4 (中元). **Engine check**: 1564 杜門, 1574 傷門, 1584 死門, 1594 休門,
    1604 景門, 1614 生門 (the 值使 of each 甲 year at its home palace).
  - So 1684 = 上元, 1864 = 上元, 1924 = 中元, 1984–2043 = 下元 (陰7). 2026 丙午 → 陰7, 甲辰旬, 值符 天沖 → 離9,
    值使 傷門 → 坎1.
  - 唐頤 吉凶's claim that the cycle starts at 黃帝 甲子 (2697 BCE) does not reconcile with the 1564 anchor. The
    engine uses the 1564 / 1864 anchors. The year changes at the exact 立春.
- **月家**: always 陰遁, one 局 per 60 months. The engine starts each 元 at a **甲子 month** (the 子 month of a 癸/戊
  year; 全書: 「自嘉靖四十二年十一月甲子起休門」) and labels it by the 甲/己 year that follows (`ju.blockYear`). The
  books **disagree** on the 局 (`--yuejia`):

| `--yuejia` | Source | 上元 陰1 | 中元 | 下元 |
|---|---|---|---|---|
| `fajiao` (default) | 法竅 論月奇法 (lists the years: 甲子–戊辰, 甲午–戊戌, 己卯–癸未, 己酉–癸丑 = 上元) | 子午卯酉 block | 寅申巳亥 → 陰4 | 辰戌丑未 → 陰7 |
| `quanshu` | 全書 月家奇門 「甲己遇四孟為上元…四仲為中元，在七宮…四季…在四宮」 | 寅申巳亥 | 子午卯酉 → 陰7 | 辰戌丑未 → 陰4 |
| `tangyi` | 唐頤 吉凶 「年支遇寅申巳亥…坎一…子午卯酉…巽四…辰戌丑未…兌七」 | 寅申巳亥 | 子午卯酉 → 陰4 | 辰戌丑未 → 陰7 |

  - 全書's two historical anchors split: 1563 十一月 甲子 「起休門在坎」 (陰1) fits **法竅**'s rule; 萬曆41 (1613) 十一月
    甲子 「起休門在坎」 fits **全書**'s own rule. They are 600 months (10 元) apart, so no single 3-元 cycle fits both.
    Engine check: 1563-12-20 (甲子 month) → 陰1 休門@1 with `fajiao`; 1613-12-20 → 陰1 休門@1 with `quanshu`.
  - Default 法竅: it matches the first anchor and uses the same 子午卯酉 = 上元 符頭 logic as 時家 and 日家.
  - Always state the 月家 rule in use (`ju.rule`), and treat 月家 output as school-dependent.
- **日家**: two different traditions.
  - (a) **Computed** — 法竅 論日奇法: 冬至 → 陽遁 局 1, 7, 4; 夏至 → 陰遁 9, 3, 6. Each 元 = 60 days ≈ 4 terms
    (「一元統四氣」): 冬至 小寒 大寒 立春 → 上元, 雨水 驚蟄 春分 清明 → 中元, 穀雨 立夏 小滿 芒種 → 下元 (陰遁 likewise from
    夏至, 處暑, 霜降). 「先視節氣，次視符頭，或超或接，或拆或補」: the engine uses the 拆補 reading — the 元 switches at
    the exact term (the term in force at the moment). A 超接 reading would switch at the nearest 甲子 day instead; flag
    days within a few days of 冬至, 雨水, 穀雨, 夏至, 處暑 or 霜降. 符 follows the day stem, 使 the day branch.
  - Worked checks (論日奇法, PDF p.24, text layer): **陽1 庚子日** — 甲午 值符 天輔 加震3; 天上庚 in 坤; 杜門 加坎, 開坤
    驚震 生巽 景乾 休兌 死艮; 休門 with 丙 in 兌. **陰9 丁卯日** — 天上丁 in 乾6; 景門 加乾, 休兌 死艮 傷離 杜坎 開坤 驚震
    生巽; 丙 in the centre. Both reproduced with `--plate fajiao`. (The book's list 「加震丁、乾丙、兌乙…」 is garbled
    by one position; its stated conclusions are what the engine matches.)
  - (b) **Not computed** — 全書 / 唐頤 吉凶 / 法竅 起八門九星法 日家奇門: a separate system. 休門 starts at 坎 on 甲子 and
    moves every 3 days through 坎 坤 震 巽 乾 兌 艮 離 (全書; 法竅's 選擇 version moves one palace a day), with its own
    nine stars (太乙, 攝提, 軒轅, 招搖, 天符, 青龍, 咸池, 太陰, 天乙), 黃黑道 and 喜神.
- **Validation vs the user's vendored engines** (`@qmdj/core` castScope, bigfishmarquis MIT; 1,000 random moments
  each, boards compared with the oracle's 局 forced; note its output swaps the 天/地 stem fields):
  - 年家: 局 1000/1000; boards identical in 998 (2 = a 立春 day before the exact 立春 time; the oracle switches by date).
  - 月家 (`--yuejia quanshu`, the oracle's rule): 局 969/1000 — all 31 differences in 子/丑 months, where the oracle
    starts the 元 at 立春 rather than at the 甲子 month; boards identical in 918, 80 differ only in gates where the
    旬首 is at 5 (the oracle counts the 值使 from 坤2, the books from 5 — §4.6) and 2 at the 立春 boundary.
  - 日家: 局 926/1000 (the oracle counts 甲子 days from the solstice with an approximate formula — e.g. it gives 陰9 on
    2044-12-27, six days after 冬至); boards identical in 919, the other 81 are the same 旬首-at-5 gate case.

---

## 8. Markers and lookup tables

### 8.1 旬空 (空亡)
- Use the table in §2.5.
- Palaces hit: 戌亥 → 乾6; 申酉 → 坤2, 兌7; 午未 → 離9, 坤2; 辰巳 → 巽4; 寅卯 → 艮8, 震3; 子丑 → 坎1, 艮8 (李聖湘 第十一節).
- 時家 normally uses the hour's 旬 (時空). Many readers also mark 日空 from the day's 旬. Label which one you mean.

### 8.2 驛馬 (from the hour branch in 時家)

| Branch group | 馬 | Palace |
|---|---|---|
| 申子辰 | 寅 | 艮8 |
| 寅午戌 | 申 | 坤2 |
| 巳酉丑 | 亥 | 乾6 |
| **亥卯未** | **巳** | **巽4** |

Sources: 李聖湘 第十一節; 張志春 開悟; 李羽宸 charts (辛未 hour → 馬星 巳).

### 8.3 伏吟 and 反吟 (張志春 神奇; 秘笈 / 經典 賦)
- **星伏吟**: all stars at home. In 轉盤 this happens on every 甲 hour, together with 干伏吟 (天盤干 = 地盤干 in every palace) and 值符伏吟.
- **門伏吟**: the 值使 sits at its home gate palace. This happens on 甲 hours, and also whenever steps ≡ 0 mod 9 on the 洛書 count (e.g. a 癸 hour, 9 steps).
  - Example: 張志春's 1995-01-26 癸卯 chart — 傷門 「又落回3宮」.
- **反吟**: a star, gate or 值符 sits in the palace opposite its home (1↔9, 2↔8, 3↔7, 4↔6). 干反吟 = 天盤 儀 over its 沖 儀, e.g. 甲子戊 over 甲午辛.
- Traditional reading: 伏吟 favours the host and slowness; 反吟 favours the guest, speed and reversal.
- 天顯時 overrides the bad sense of 伏吟 (張志春).

### 8.4 六儀擊刑 (table verified in 全書, 張志春 and 道家陰盤)

| 儀 (甲) | Punishing palace | Reason |
|---|---|---|
| 戊 (甲子) | 震3 | 子刑卯 |
| 己 (甲戌) | 坤2 | 戌刑未 |
| 庚 (甲申) | 艮8 | 申刑寅 |
| 辛 (甲午) | 離9 | 午自刑 |
| 壬 (甲辰) | 巽4 | 辰自刑 |
| 癸 (甲寅) | 巽4 | 寅刑巳 |

- **Scope variant**: classically (葛洪 in 全書; 張志春) it is the **天盤 值符儀** landing there. Modern software and 陰盤 apply it to any 天盤 儀 in that palace; 陰盤 even includes the 地盤 one.
- The project engine applies it to a lone 天盤 儀 and skips the 芮/禽 pair.

### 8.5 入墓
- **三奇入墓** (天盤 奇 on its 墓 palace):
  - 乙 → 坤2 (未, generic wood 墓; 全書 / 王璋) **or** 乾6 (戌, 陰木 by 陽生陰死; 張志春 accepts both).
  - 丙 → 乾6 (戌). 丁 → 艮8 (丑).
- **時干入墓** has two definitions; label which you mean:
  - (a) The six hours whose branch is the stem's 墓: 丙戌, 戊戌, 壬辰, 癸未, 丁丑, 己丑 (全書; 秘笈 「戊戌壬辰兼丙戌，癸未丁丑亦同凶」; 唐頤 轉運).
  - (b) The 天盤 hour stem landing in its 墓 palace (張志春 神奇).
- **十干入墓 by palace** (道家陰盤 table; used by 陰盤 for any stem):
  - 巽4 (辰): 辛 壬.
  - 坤2 (未): 癸 (甲).
  - 艮8 (丑): 丁 己 庚.
  - 乾6 (戌): 乙 丙 戊.

### 8.6 門迫 / 門制 / 和 / 義 (gate vs palace element)
- 迫 (gate overcomes palace):
  - 驚, 開 (金) at 震3 or 巽4.
  - 休 (水) at 離9.
  - 傷, 杜 (木) at 坤2 or 艮8.
  - 生, 死 (土) at 坎1.
  - 景 (火) at 乾6 or 兌7.
  - Mnemonic: 「驚開三四休臨九，傷杜還歸二八宮，生死排來居第一，景門六七總相同」 (張志春 神奇; 道家陰盤 table).
- 制 = palace overcomes gate; 和 = gate produces palace; 義 = palace produces gate.
- 吉門被迫 means a good thing does not come off. 凶門被迫 means the trouble worsens.

### 8.7 五不遇時 (the hour stem overcomes the day stem, same polarity)

| Day stem | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 |
|---|---|---|---|---|---|---|---|---|---|---|
| Hour | 庚午 | 辛巳 | 壬辰 | 癸卯 | 甲寅 | 乙丑 | 丙子 | 丁酉 | 戊申 | 己未 |

- Identical in 全書, 張志春 and 法竅.
- 法竅 例言 calls it the worst time-killer, one that even 奇門 cannot rescue.

### 8.8 天顯時格 (also called 天輔大吉時)
- 甲/己 days at 甲子 or 甲戌 hour; 乙/庚 days at 甲申; 丙/辛 days at 甲午; 丁/壬 days at 甲辰; 戊/癸 days at 甲寅 (張志春 神奇 ⑦).
- These are the 旬首 hours that 合 the day stem. The chart is 伏吟 but reads as auspicious.

### 8.9 Other quick definitions
- 三奇受刑 (受制): 丙/丁 at 坎1 or over 壬癸; 乙 at 乾6/兌7 or over 庚辛 (張志春).
- 天網四張 = 癸 over 癸 only (張志春's strict view: only the 癸亥 hour in 甲寅旬). Older books apply it more loosely.

---

## 9. Engine verification notes (check these in any engine)

1. **驛馬 bug.** The earlier qiMenDunJia tables map 亥卯未 → 申. All the books give **巳 (巽4)**. Charts F and G show 馬 at 巽. Any engine output with 馬 at 坤 on a 亥/卯/未 hour is wrong.
2. **Centre 地盤 stem display.** The earlier engine attaches the 中5 地盤 stem to 艮8 in 陽遁. 張志春 (1995-01-26 陽9: 「辛加庚 … 辛加癸」 in 坤2), 李羽宸 (坤 「壬丙」 in 陽7), 李聖湘 (「中宮的奇儀寄坤二宮」, 陽7) and 唐頤 凡例 all read it in **坤2** for both 遁. Only 法竅's 飛盤 uses 陽 艮八.
3. **值使/值符 centre landing → 坤二 for both 遁.** The 值使 count starts from 5 when the 旬首 is at 5 (§4.6). This is the validated correction.
4. **置閏 threshold.** The engine's port leaps at 超神 > 9 days. 古今圖書集成 leaps at 9 (§3.4 B).
5. **法竅 八神 names.** 陰遁 prints 白虎/玄武 (起時奇法 p.182); 八神行宮圖說 uses 勾陳/朱雀 for both 遁. The slots agree; the book contradicts itself on the label (§5.3).
5a. **法竅 值使 count.** The earlier engine steps every gate one outer palace per hour; the book counts the 值使 through the nine palaces with 逾六/逾四 (玉女守門, 論日奇法). This engine follows the book (§5.3).
6. **晚子 hour stem.** The engine's opt-in 晚子 takes the 子 stem from today's day stem. The common 夜子 practice uses the next day's. Expose both or document the choice.
7. **年/月/日家** in the earlier app come from a vendored MIT engine (bigfishmarquis). This engine implements them natively (§7): 年家 agrees with it; 月家 differs at 甲子-month boundaries and offers all three book rules; 日家 uses 法竅 term groups instead of the vendored 甲子-day approximation.
8. **3meta oracle.** It equals 拆補 轉盤 except for the centre-值使 bug in item 3. Do not use it as ground truth for 旬首-at-centre charts.
8a. **陰盤 隱干.** The engine computes it (§6.3; `--system yin`). Check any engine against Charts F and G and the 李羽宸 伏吟
    example (2019-05-22 甲戌, 陽9 → 己5 庚6 辛7 壬8 癸9 丁1 丙2 乙3 戊4). `@qmdj/core` has no 隱干. Its `hiddenStems` are 暗甲
    names, so it cannot serve as an oracle here.
9. **Unused validation data: 唐頤《趨吉避凶》.** It holds all **540** 陰遁 hour charts (9 局 × 60; 局9 PDF p.39–98, 局8
   100–159, 局7 161–220, 局6 222–281, 局5 283–342, 局4 345–404, 局3 406–465, 局2 467–526, 局1 528–587), not the 236 the
   qiMenDunJia MANIFEST (#3) states. Each hour's 原文 line (「…天八，地三，陰七，合二」 style) records the 值符 star and
   palace, the 值使 gate and palace and the four 吉神 palaces in a compact, parseable form, and its text layer is
   cleaner than the 2009 陰遁540 scan behind the earlier 94% parse — a re-run could close the residue.

---

## 10. WORKED CHARTS (machine-readable validation fixtures)

<!-- BEGIN QMDJ-WORKED-CHARTS -->
Format: one header block plus one table per chart.

- `天盤干`: the stem(s) carried by the star(s) in that palace. A second stem is the 中5 stem riding with 天芮.
- `地盤干`: the stem fixed in that palace.
- `星`: the 九星 present; `芮+禽` means 天禽 rides along.
- `門`: the gate.
- `神`: the 八神. Where a book prints 勾陳/朱雀, the alternate name is given in brackets.
- `隱干`: 陰盤 only.
- Every chart below was recomputed from the rules in §4 and agreed with the book on every stated cell. Charts A–G were also reproduced by the project engine (with the §9 caveats).

### Chart A — 張志春《神奇之門》例一 (轉盤, 拆補)
```
moment: 1995-06-11 09:30 (civil, 早子)   pillars: 乙亥 壬午 癸酉 丁巳
term: 芒種 (交 1995-06-06) | 符頭: 己巳 → 中元 | 局: 陽遁3
旬首: 甲寅(癸) at 艮8 | 值符: 天任 → 離9 | 值使: 生門 → 坤2 (寅8 卯9 辰1 巳2)
空: 子丑 (1,8) | 馬: 亥 (6) | 中5 地盤: 庚 (寄坤2)
```
| 宮 | 天盤干 | 地盤干 | 星 | 門 | 神 |
|---|---|---|---|---|---|
| 1 坎 | 乙,庚 | 丙 | 芮+禽 | 景 | 白虎 |
| 8 艮 | 壬 | 癸 | 柱 | 死 | 玄武 |
| 3 震 | 辛 | 戊 | 心 | 驚 | 九地 |
| 4 巽 | 丙 | 己 | 蓬 | 開 | 九天 |
| 9 離 | 癸 | 丁 | 任 | 休 | 值符 |
| 2 坤 | 戊 | 乙 (+庚) | 沖 | 生 | 螣蛇 |
| 7 兌 | 己 | 壬 | 輔 | 傷 | 太陰 |
| 6 乾 | 丁 | 辛 | 英 | 杜 | 六合 |
| 5 中 | — | 庚 | — | — | — |

### Chart B — 張志春《神奇之門》例二 (旬首 at centre: 天禽值符)
```
moment: 1995-08-13 20:00   pillars: 乙亥 甲申 丙子 戊戌
term: 立秋 (交 1995-08-08) | 符頭: 甲戌 → 下元 | 局: 陰遁8
旬首: 甲午(辛) at 中5 | 值符: 天禽(+天芮) → 艮8 | 值使: 死門, count 午5 未4 申3 酉2 戌1 → 坎1
空: 辰巳 (4) | 馬: 申 (2) | 中5 地盤: 辛 (寄坤2)
```
| 宮 | 天盤干 | 地盤干 | 星 | 門 | 神 |
|---|---|---|---|---|---|
| 1 坎 | 乙 | 丙 | 英 | 死 | 螣蛇 |
| 8 艮 | 丁,辛 | 戊 | 芮+禽 | 驚 | 值符 |
| 3 震 | 己 | 癸 | 柱 | 開 | 九天 |
| 4 巽 | 庚 | 壬 | 心 | 休 | 九地 |
| 9 離 | 丙 | 乙 | 蓬 | 生 | 玄武 |
| 2 坤 | 戊 | 丁 (+辛) | 任 | 傷 | 白虎 |
| 7 兌 | 癸 | 己 | 沖 | 杜 | 六合 |
| 6 乾 | 壬 | 庚 | 輔 | 景 | 太陰 |
| 5 中 | — | 辛 | — | — | — |

### Chart C — 唐頤《轉運換命》陽遁一局 乙庚日 丙戌時 (值使 lands at centre → 坤2)
```
input: 局 陽1, hour 丙戌 (book keys charts by 局+時; any 乙/庚 day)
旬首: 甲申(庚) at 震3 | 值符: 天沖 → 艮8 (丙) | 值使: 傷門, 申3 酉4 戌5 → 中5 → 寄坤2
空: 午未 (9,2) | 馬: 申 (2) | 中5 地盤: 壬
book text: 「值符天沖星在艮八宮，值使傷門在中五宮，中宮無位，而寄居在坤二宮」
```
| 宮 | 天盤干 | 地盤干 | 星 | 門 | 神 |
|---|---|---|---|---|---|
| 1 坎 | 丙 | 戊 | 任 | 死 | 九天 |
| 8 艮 | 庚 | 丙 | 沖 | 驚 | 值符 |
| 3 震 | 辛 | 庚 | 輔 | 開 | 螣蛇 |
| 4 巽 | 乙 | 辛 | 英 | 休 | 太陰 |
| 9 離 | 己,壬 | 乙 | 芮+禽 | 生 | 六合 |
| 2 坤 | 丁 | 己 | 柱 | 傷 | 白虎 [勾陳] |
| 7 兌 | 癸 | 丁 | 心 | 杜 | 玄武 [朱雀] |
| 6 乾 | 戊 | 癸 | 蓬 | 景 | 九地 |
| 5 中 | — | 壬 | — | — | — |

### Chart D — 古今圖書集成 example (in 唐頤《轉運換命》ch.1): 超神 case
```
moment: 萬曆己丑 正月初二 庚戌日 辛巳時 (1589; Ming calendar — do not re-derive dates)
局: 雨水 超神 上局 → 陽遁9 (符頭 己酉 precedes 雨水 on 初六)
旬首: 甲戌(己) at 坎1 | 值符: 天蓬 → 震3 (辛) | 值使: 休門, 戌1 亥2 子3 丑4 寅5 卯6 辰7 巳8 → 艮8
空: 申酉 (2,7) | 馬: 亥 (6) | 中5 地盤: 癸 | book: 天盤丙加地盤甲戌 = 鳥跌穴 (坎)
```
| 宮 | 天盤干 | 地盤干 | 星 | 門 | 神 (book name) |
|---|---|---|---|---|---|
| 1 坎 | 丙 | 己 | 柱 | 開 | 九地 |
| 8 艮 | 丁 | 乙 | 心 | 休 | 九天 |
| 3 震 | 己 | 辛 | 蓬 | 生 | 直符 |
| 4 巽 | 乙 | 壬 | 任 | 傷 | 螣蛇 |
| 9 離 | 辛 | 戊 | 沖 | 杜 | 太陰 |
| 2 坤 | 壬 | 庚 | 輔 | 景 | 六合 |
| 7 兌 | 戊 | 丙 | 英 | 死 | 勾陳 [白虎] |
| 6 乾 | 庚,癸 | 丁 | 芮+禽 | 驚 | 朱雀 [玄武] |
| 5 中 | — | 癸 | — | — | — |

### Chart E — 古今圖書集成 example (唐頤《轉運換命》ch.1): 置閏 case
```
moment: 萬曆己丑 十一月初六 庚戌日 戊寅時 (1589)
局: 大雪 閏奇 上局 → 陰遁4 (NOT 冬至 陽1; 超神 reached 9 days)
旬首: 甲戌(己) at 震3 | 值符: 天沖 → 巽4 (戊) | 值使: 傷門, 戌3 亥2 子1 丑9 寅8 → 艮8
空: 申酉 (2,7) | 馬: 申 (2) | 中5 地盤: 乙 (寄坤)
book: 開門+乙 at 兌, 休門+丁 at 乾, 生門+丙 at 坎 (生門迫坎)
```
| 宮 | 天盤干 | 地盤干 | 星 | 門 | 神 (book name) |
|---|---|---|---|---|---|
| 1 坎 | 丙 | 辛 | 心 | 生 | 六合 |
| 8 艮 | 辛 | 癸 | 蓬 | 傷 | 太陰 |
| 3 震 | 癸 | 己 | 任 | 杜 | 螣蛇 |
| 4 巽 | 己 | 戊 | 沖 | 景 | 直符 |
| 9 離 | 戊 | 壬 | 輔 | 死 | 九天 |
| 2 坤 | 壬 | 庚 (+乙) | 英 | 驚 | 九地 |
| 7 兌 | 庚,乙 | 丁 | 芮+禽 | 開 | 朱雀 [玄武] |
| 6 乾 | 丁 | 丙 | 柱 | 休 | 勾陳 [白虎] |
| 5 中 | — | 乙 | — | — | — |

### Chart F — 李羽宸·黃恆堉《陰盤奇門遁甲》時盤 (陰盤, with 隱干)
```
moment: 2019-06-11 14:20 (農曆五月初九)   pillars: 己亥 庚午 己卯 辛未
局: 亥12 + 5 + 9 + 未8 = 34 → 34 mod 9 = 7 → 陽遁7 (陰盤; 拆補 would give 陽6 芒種上元)
旬首: 甲子(戊) at 兌7 | 值符: 天柱 → 坎1 (辛) | 值使: 驚門, 7 steps 7→8→9→1→2→3→4→5 → 寄坤2
空: 戌亥 (6) | 馬: 巳 (4) | 中5 地盤: 丙 (寄坤) | 隱干: 辛 at 值使宮2, then 天盤 order clockwise
```
| 宮 | 天盤干 | 地盤干 | 星 | 門 | 神 | 隱干 |
|---|---|---|---|---|---|---|
| 1 坎 | 戊 | 辛 | 柱 | 生 | 值符 | 丁 |
| 8 艮 | 乙 | 己 | 心 | 傷 | 螣蛇 | 庚 |
| 3 震 | 辛 | 癸 | 蓬 | 杜 | 太陰 | 壬丙 |
| 4 巽 | 己 | 丁 | 任 | 景 | 六合 | 戊 |
| 9 離 | 癸 | 庚 | 沖 | 死 | 白虎 | 乙 |
| 2 坤 | 丁 | 壬 (+丙) | 輔 | 驚 | 玄武 | 辛 |
| 7 兌 | 庚 | 戊 | 英 | 開 | 九地 | 己 |
| 6 乾 | 壬,丙 | 乙 | 芮 | 休 | 九天 | 癸 |
| 5 中 | — | 丙 | — | — | — | — |

### Chart G — 李聖湘《陰盤道法奇門》第十一章 (陰盤, with 隱干)
```
moment: 2006-05-23 戌時 (book prints 19:19 / 19:30 / 19:45 — all 戌; 農曆四月廿六)
pillars: 丙戌 癸巳 壬子 庚戌 | 局: 戌11 + 4 + 26 + 戌11 = 52 → 7 → 陽遁7 (拆補 would give 陽5)
旬首: 甲辰(壬) at 坤2 | 值符: 天芮 → 離9 (庚) | 值使: 死門, 2→3→4→5→6→7→8 → 艮8
空: 寅卯 (3,8) | 馬: 申 (2) | 隱干: 庚 at 艮8; ring order 庚→壬→戊→乙→辛→己→癸→丁 (book)
```
| 宮 | 天盤干 | 地盤干 | 星 | 門 | 神 | 隱干 |
|---|---|---|---|---|---|---|
| 1 坎 | 己 | 辛 | 任 | 景 | 白虎 | 丁 |
| 8 艮 | 癸 | 己 | 沖 | 死 | 玄武 | 庚 |
| 3 震 | 丁 | 癸 | 輔 | 驚 | 九地 | 壬丙 |
| 4 巽 | 庚 | 丁 | 英 | 開 | 九天 | 戊 |
| 9 離 | 壬,丙 | 庚 | 芮 | 休 | 值符 | 乙 |
| 2 坤 | 戊 | 壬 (+丙) | 柱 | 生 | 螣蛇 | 辛 |
| 7 兌 | 乙 | 戊 | 心 | 傷 | 太陰 | 己 |
| 6 乾 | 辛 | 乙 | 蓬 | 杜 | 六合 | 癸 |
| 5 中 | — | 丙 | — | — | — | — |

### Chart H — 錫孟樨《奇門法竅》真飛盤 陽一局 (伏吟 甲子 + 乙丑)
```
陽1 甲子時 (伏吟): every star/gate/stem at home; 天盤 = 地盤
  stems: 1戊 2己 3庚 4辛 5壬 6癸 7丁 8丙 9乙 | stars: home incl. 天禽 at 5 | gates: home, none at 5
  八神 (bagua path from 坎): 1直符 8螣蛇 3太陰 4六合 9勾陳 2朱雀 7九地 6九天   ← book §八神 / 3089
陽1 乙丑時: 值符 天蓬 → 離9 (乙); stars fly numerically 9蓬 1芮 2沖 3輔 4禽 5心 6柱 7任 8英
  gates (step 1, skip 5): 1景 2休 3死 4傷 6杜 7開 8驚 9生
  book-stated cells: 9蓬, 1芮, 休@2, 死@3 (rest derived by the same rule; engine-consistent)
  八神: 9直符 2螣蛇 7太陰 6六合 1勾陳 8朱雀 3九地 4九天 (derived)
```

### Chart I — 法竅 飛盤: 值使 through the nine palaces (engine `--plate fajiao --ju N --dun ..`)
```
陽1 庚午時 (甲子旬, 6 steps): 值使 休門 1→2→3→4→5→6→7 = 兌7 (地盤 丁 → 玉女守門, 論玉女守門)
  gates: 7休 8死 9傷 1杜 2開 3驚 4生 6景        (skip-centre stepping would put 休 at 艮8)
陽1 丙午時 (甲辰旬 at 5, 2 steps): 值使 = 寄宮 gate (生門 under 陽艮八), count 5→6→7 = 兌7 (玉女守門)
陽1 戊辰時 (甲子旬, 4 steps): count 1→…→5 → 逾六 → 乾6; 庚午 (5 steps) also 乾6 (centerNote flags it)
陽1 庚子日 (日家, 論日奇法): 值符 天輔 → 震3; 天盤 1己 2庚 3辛 4壬 5癸 6丁 7丙 8乙 9戊 (+癸 lodged in 艮8);
  值使 杜門 4→5→6→7→8→9→1 = 坎1; gates 1杜 2開 3驚 4生 6景 7休 8死 9傷 — matches the book line for line
陰9 丁卯日: 值符 天英 → 震3 (丁); 天上丁 → 乾6; 丙 → 中5; 值使 景門 9→8→7→6 = 乾6; gates 6景 7休 8死 9傷 1杜 2開 3驚 4生
```

### Chart J — 年家 / 月家 anchors (engine `--scope year|month`)
```
年家 1564 甲子 → 陰4 中元, 值使 杜門 (全書/法竅 「嘉靖四十三年甲子起杜門」); 1574 傷, 1584 死, 1594 休 (「萬曆甲午年移休」), 1604 景, 1614 生
年家 2026 丙午 → 陰7 下元, 甲辰旬 壬@3: 值符 天沖 → 離9 (丙), 值使 傷門 3→2→1 = 坎1
月家 1563-12 甲子月 → 陰1 (法竅 rule), 休門@坎 = 全書 「嘉靖四十二年十一月甲子起休門」; with --yuejia quanshu → 陰7 (does not fit)
月家 1613-12 甲子月 → 陰1 with --yuejia quanshu (全書 「萬曆四十一年十一月甲子，起休門在坎」); 法竅 rule gives 陰4
```

### Quick-check set (局 / 值符 / 值使 only)
| Source | Input | Expected |
|---|---|---|
| 張志春 神奇 (satellite case) | 1995-01-26 06:40, 甲戌 丁丑 丁巳 癸卯 | 大寒 中元 陽9; 值符 天沖 落5 → 寄坤2; 值使 傷門 back at 震3 (門伏吟); 九天 at 離9 over 乙+戊; 五不遇時 |
| 張志春 開悟 | 2000-09-21 23:45 (早子 → 22日) | 庚辰 乙酉 癸未 壬子, 陰9, 甲辰旬, 星伏吟 |
| 張志春 神奇 | 冬至上元 乙丑日 丁丑時 | 陽1; 值符 天芮 → 7; 值使 死門 → 5 → 寄2 |
| 唐頤 轉運 | 陽1 乙巳 | 值符 天禽 at 離9; 值使 死門 at 乾6 (count from 5) |
| 張志春 開悟 Q&A | 1998-11-07 10:00 | still 霜降 (立冬 23:08), 戊午 → 中元 → 陰8 |
| 李羽宸 刻盤 | 2019-06-11 14:20, 丙申刻 | 局 43 → 陽7; 甲午旬 辛@1 → 值符 天蓬, 值使 休門 |
| 道家陰盤 | 2024-09-07 未時, 甲辰 癸酉 甲戌 辛未 | 陰8 (5+8+5+8=26); 值符 天任, 值使 生門 |
<!-- END QMDJ-WORKED-CHARTS -->

---

## 11. How to weigh variants, and pitfalls

- **Name the school before you interpret.** A 陰盤 sum-局 chart and a 陽盤 拆補 chart for the same minute usually have different 局 (Chart F: 陽7 vs 陽6). The palaces then mean different things.
- **Near a boundary, show the alternatives.** Within one 時辰 of a 交節, 23:00, or a 時辰 edge (especially without true solar time), or within the 置閏 window before 冬至/夏至, say that the 局 is school-sensitive. Do not hide this.
- **Do not mix layers from different systems.** Examples: 陰盤 隱干 on a 法竅 飛盤 board, or 九神 太常 on an 8-slot 轉盤. If you report 勾陳/朱雀, do not also read 白虎/玄武 meanings into the same slot.
- **Centre cases are where engines disagree most.** For 旬首-at-5 or 時干-at-5 charts, check the 坤二 lodging (§4.6) before trusting output.
- **Book labels mislead.** 唐頤's "飛盤" is a 轉盤 board. 道家陰盤's "拆補" is a remedy, not a 局 method. "值符" may mean the 九星 值符, the 八神 值符 or the 六甲 值符. 張志春 開悟 says 天乙 has at least six meanings in the classics (listed in `symbols.md` §6.3).
- **OCR hazards** in these extractions:
  - Swapped digits in 局 mnemonics (全書 小暑).
  - Gate names turned into star names (「柱在離」 = 杜門).
  - 「勾陳」 vs 「白虎」 mixed within one book.
  - 「下局」 printed as 「上局」 (法竅 拆補 example).
  - Grid cells drifting between rows in markdown tables.
  - When cells matter, check the `.pdf.txt` layer.
- **Ethics.** A chart is a symbolic model of a moment. Building it correctly does not make its predictions certain. Present the system choice openly, and never use a "bad" 局 (五不遇, 伏吟) to frighten a user.

---

## 12. Sources

| Tag | Book | Local file (`.cache/text-qm/` unless noted) |
|---|---|---|
| 張志春 神奇 | 張志春《神奇之門》(c. 1998–99; prefaces dated Sept 1998, cases to July 1998; written after 《未知之門》 1993) | `张志春-神奇之门.md.txt` / `.pdf.txt` |
| 張志春 開悟 | 張志春《開悟之門》 | `张志春-开悟之门.md.txt` / `.pdf.txt` |
| 唐頤 轉運 | 唐頤《奇門遁甲大全：轉運換命》(陽遁 grids; quotes 古今圖書集成 凡例, 口訣, 閏奇超神接氣直指) | `奇门遁甲大全：转运换命.md.txt` / `.pdf.txt` |
| 唐頤 趨吉 | 唐頤《奇門遁甲大全：趨吉避凶》(all 540 陰遁 hour grids; 附錄 八神 relative positions p.588) | `奇门遁甲大全：趋吉避凶.md.txt` / `.pdf.txt` |
| 唐頤 吉凶 | 唐頤《奇門遁甲大全：吉凶占斷》(四家奇門, 局 歌訣) | `奇门遁甲大全：吉凶占断.md.txt` / `.pdf.txt` |
| 唐頤 陰遁540 | 唐頤《奇門遁甲大全·陰遁540局》(OCR) | `奇门盾甲大全-阴遁.md.txt` / `.pdf.txt` |
| 法竅 | 錫孟樨《奇門法竅·飛盤奇門要訣秘法》(鄭同校注) | `奇门法窍-飞盘奇门要诀秘法.md.txt` / `.pdf.txt` |
| 全書 | 《奇門遁甲全書》(古籍輯錄) | `奇门遁甲全书.md.txt` / `.pdf.txt` |
| 秘笈 | 《奇門遁甲秘笈大全》(劉伯溫 attrib.) | `奇门遁甲秘笈大全.md.txt` / `.pdf.txt` |
| 經典 | 《奇門遁甲（經典版）》 | `奇门遁甲（经典版）.md.txt` / `.pdf.txt` |
| 李羽宸 | 李羽宸·黃恆堉《陰盤奇門遁甲》 | `李羽宸-黄恒堉-阴盘奇门遁甲.md.txt` / `.pdf.txt` |
| 李聖湘 | 李聖湘《陰盤道法奇門》 | `李圣湘阴盘道法奇门.md.txt` / `.pdf.txt` |
| 道家陰盤 | 《道家陰盤奇門遁甲理論與化解應用》(子辰) | `道家阴盘奇门遁甲理论与化解应用.md.txt` / `.pdf.txt` |
| proj validation | qiMenDunJia `docs/engine.md`, `docs/validation.md`, `packages/core/VALIDATION.md`, `referenceBooks/MANIFEST.md`, `referenceBooks/notes/OPEN-法竅-值使-跨旬-存疑.md` | `~/Documents/projects/qiMenDunJia/` |
