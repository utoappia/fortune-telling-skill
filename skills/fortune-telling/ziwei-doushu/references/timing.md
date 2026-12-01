# 紫微斗數 Timing & Forecasting (大限 · 流年 · 小限 · 斗君 · 流月 · 流日)

**Use this file when** the user asks "what happens in year X", "how is this decade", "when will I marry / change job / buy property", or any question that needs the natal chart to be *moved through time*. It gives the exact algorithms for every time layer (so you can sanity-check the engine's `ziwei` output), the reading rules for overlaying layers (疊宮), how 生年/大限/流年 四化 interact, 化忌沖 rules, 太歲入卦, 應期 (timing-of-manifestation) rules, and a step-by-step forecasting workflow.
Pair it with `sihua-schools.md` (飛星/宮干四化 methods), `topics.md` (which palaces to read per question; health, lifespan and legal playbooks in §8 and §12) and `star-systems.md` (how a natal star system reacts to each period's system).

## Contents
1. Time layers at a glance
2. Algorithms (age convention, 大限, 童限, 小限, 流年, 斗君, 流月, 流日, 流時, 閏月, palace stems, 流曜)
3. Which 四化 belongs to which layer — and how the layers relate
4. 疊宮: overlaying decade/year palaces on the natal chart
5. 化忌 and 沖 rules (雙忌, 三代忌, 忌沖祿, 夾忌, death and danger limits, 連祿/連忌)
6. 太歲入卦 (太歲入宮) and "event-year" 四化
7. 應期: when does a promise actually manifest?
8. Reading a decade (大限)
9. Reading a year (流年), then month/day — and when *not* to
10. Step-by-step forecasting workflow
11. Weighing, pitfalls, example phrasing
12. School differences on timing (summary table)
13. Sources

---

## 1. Time layers at a glance

| Layer | Span | Where its 命宮 is | Stem used for its 四化 & 流曜 | Main school use |
|---|---|---|---|---|
| 本命 (natal, 天盤) | life | 命宮 | birth-year stem (生年四化) | all |
| 童限 (child limit) | ages before the first 大限 | fixed sequence 命→財→疾→夫→福→官 | — (use 流年 四化 of that year) | 全書, 中州 |
| 大限 (decade, 大運) | 10 years | palace reached by stepping from 命宮 | **stem of that palace** (宮干) | all |
| 小限 (minor limit) | 1 year | by birth-year branch group + sex | (traditionally read with 流年 stem; 中州 adds 博士/將前/歲前 sets) | 全書; 中州 secondary; 紫雲 "小限派" |
| 流年 (太歲) | 1 year | palace whose branch = that year's branch | that year's stem | all (main yearly layer) |
| 斗君 | 1 year (marker) | computed (see §2.6) | — | 全書 (as yearly indicator), 中州 (as 流月 正月 anchor) |
| 流月 | 1 lunar month | starts from 斗君 = 正月 | month stem (五虎遁 from year stem) | 中州, 紫雲 |
| 流日 | 1 day | from 流月 palace = 初一 | day stem (calendar) | 中州, 紫雲 (sparingly) |
| 流時 | 1 double-hour | fixed: 子時 = 子 palace … 亥時 = 亥 palace | hour stem (五子遁 from the day stem) | rarely used |

Classical metaphor (紫雲派 lecture, 看盤): natal chart = **skeleton**, 大限 = **muscles and nerves**, 流年 = **skin and facial features** — the natal chart is the root, the 流年 is what actually shows, the 大限 transmits between them. (紫雲 看盤)

---

## 2. Algorithms (check the engine against these)

### 2.1 Age convention
- All limit ages are **虛歲 (nominal age)**: age 1 in the birth year, +1 at each lunar New Year (正月初一). Example given by 王亭之: born 1956, in 1985 Western age 29 → reckoned as 30. (王亭之 安星推斷)
- When the user gives a Gregorian year, convert: `虛歲 = targetLunarYear − birthLunarYear + 1`. Edge: dates between 1 Jan and Chinese New Year belong to the previous lunar year.
- 斗數 months are **lunar months** (not solar terms). (王亭之 安星推斷 §過節氣)

### 2.2 大限 (decade limits)
- **Start age** = 五行局 number: 水二局 → 2, 木三局 → 3, 金四局 → 4, 土五局 → 5, 火六局 → 6. First 大限 covers `局 .. 局+9` (e.g. 金四局: 4–13, 14–23 …). (王亭之 初級; 全書 安大限訣; 欽天 雲中清)
- **First 大限 palace = 命宮.**
- **Direction:** 陽男陰女 順行 (forward through branches 子→丑→寅…), 陰男陽女 逆行. 陰/陽 is from the **birth-year stem** (甲丙戊庚壬 陽; 乙丁己辛癸 陰). (全書; 王亭之 初級; 欽天)
  - 全書 phrases it as "陽男陰女 from the palace in front of 命 = 父母宮; 陰男陽女 from the palace behind = 兄弟宮" — i.e. the 2nd decade goes to 父母 (forward) or 兄弟 (backward). Same rule.
- **大限 twelve palaces:** the 大限 palace becomes 大限命宮; lay out 大限兄弟, 大限夫妻 … in the normal reverse order from it, *ignoring the natal palace names*. (王亭之 初級)
- **大限 stem** = the heavenly stem already written on that palace (§2.10). It drives 大限四化 and 大限流曜.
- Variant (飛星, 梁若瑜): "命宮無大限" — the years before the second 大限 are read through the **夫妻宮 as 少小限** ("少小看夫妻"). Treat as a 飛星-school reading habit, not a calculation change.

### 2.3 童限 (before the first 大限)
- Sequence by age: **1 命宮, 2 財帛, 3 疾厄, 4 夫妻, 5 福德, 6 官祿**, used only until the 大限 start age. E.g. 木三局: age 1 命, age 2 財, from age 3 the first 大限 applies. (全書 安童限訣 "一命二財三疾厄…"; 王亭之 安星推斷 §47)
- 全書's verse adds "余年一派順流行" (afterwards proceed in order); 中州 simply hands over to the 大限.
- Practical note: 王亭之's worked child case reads the 童限 palace *together with the 流年 四化 and 流年羊陀 that year*. The 全書 uses the 童限 for a child's survival ("小兒命坐凶鄉，三五歲必然夭折…", p.9; 金鎖鐵蛇關, §5.5); report that as the 全書's rule with its conditions, and send health concerns to a paediatrician.

### 2.4 小限 (minor limit, one palace per year)
- Start palace at age 1 by **birth-year branch** (墓庫沖處): 寅午戌 → 辰; 申子辰 → 戌; 巳酉丑 → 未; 亥卯未 → 丑.
- **Male: forward; female: backward — regardless of 陰陽 of the year.**
- `小限(age n) = start ± (n−1)` (mod 12). Ages 1, 13, 25, 37 … return to the start palace. (全書 安小限訣; 王亭之 初級 §44; 王亭之 安星推斷 table)

### 2.5 流年 (太歲)
- **Boundary:** the 紫微 流年 runs from 正月初一 to the day before the next 正月初一 (the books' year; 八字 uses 立春 instead). The engine gives the Gregorian dates (`horoscope.yearly.start/end`, `--from/--to` windows); quote them.
- 流年命宮 = the palace whose **branch equals the year's branch** (甲子 year → 子宮, 丙申 → 申宮). Lay out 流年兄弟, 夫妻… in reverse order from it.
- 流年四化 and 流年流曜 come from the **year stem**, *not* from the stem printed on that palace. (王亭之 初級 §45; 王亭之 安星推斷)
- Consequence: everyone born in the same 12-year cycle's branch shares the same 流年命宮 palace position *relative to the board*, but their stars there differ.

### 2.6 斗君 (also 子年斗君 / 月將)
Algorithm (全書 安斗君訣; 王亭之 初級 §46): start at the **流年太歲 palace** (year branch) as 正月, count **backward** to the birth month; from there call it 子時 and count **forward** to the birth hour.

```
doujun(yearBranch) = yearBranch − (birthMonth − 1) + birthHourIndex   (mod 12)
   branch indices 子=0 … 亥=11; birthHourIndex 子=0 … 亥=11
```
Checks: 子年, born 5th month 卯時 → 0 − 4 + 3 = −1 → 亥 ✓ (王亭之's example). Born 2nd month 寅時 → 子年斗君 丑, 丑年斗君 寅 ✓. Each later year's 斗君 advances one palace.
- Leap-month birth: not stated for 斗君 in the sources; follow the same 閏月 convention the engine uses for 命宮 (half-month split, §2.9). **Unverified.**

### 2.7 流月
- **正月 流月命宮 = that year's 斗君 palace**; 二月 the next palace forward, etc. (王亭之 初級; 安星推斷)
- 流月四化 use the **month stem** from 五虎遁 on the year stem (甲己年 正月丙寅, 乙庚 戊寅, 丙辛 庚寅, 丁壬 壬寅, 戊癸 甲寅). Example: 乙丑年 三月 = 庚辰 → 庚 四化, even though 三月's palace was found via 斗君. (王亭之 初級)
- Variant: some 四化-school notes start 流月 from a different anchor (one study-notes file counts from the 流年交友 position). Treat as a school variant; default to 斗君. (學習筆記 — unverified)

### 2.8 流日 and 流時
- 流日: the 流月 palace is 初一; count forward one palace per day (初一 → 13 → 25 return to it). Day stem/branch from the calendar (萬年曆). (王亭之 初級)
- 流時 (**resolved**): the 流時 命宮 is fixed by the hour branch. 子時 sits at the chart's **子宮**, 丑時 at 丑, and so on to 亥時 at 亥 (王亭之 初級 p.112). 安星推斷's wording "以流日子宮起子時，順數亥宮為亥時" says the same: start 子時 at the 子 palace and end with 亥時 at 亥. It does not mean counting from the 流日 palace. The worked case settles it: on a 壬子 day whose 流日 命 is at 午, the 午時 流時 命 is 午 (stem 丙, 廉貞 化忌), whereas counting from the 流日 palace would put 午時 at 子. `anxing-rules.md` §12.5 now uses the same rule. Hour stem by 五子遁: 甲己日 甲子, 乙庚 丙子, 丙辛 戊子, 丁壬 庚子, 戊癸 壬子. Both texts say 流時 is rarely worth computing. 王亭之 calls it needlessly fine and repeats that the chart shows only a trend.
- **Engine:** `ziwei … --target DATE --daily` adds `horoscope.daily` (流日 palace, day 干支, 流日四化, 流曜, layout); `--target-time HH:MM` adds one 流時 (`horoscope.hourly`) and `--hours` all twelve (`horoscope.hours`). The default `--daily-rule books` follows this section and §2.9 (流時 fixed by the hour branch; leap-month days 1–15 continue the previous month's count, the 16th restarts at the next month's palace). `--daily-rule iztro` reproduces iztro's `horoscope()` (流時 counted from the 流日 palace; leap days counted from the split month's palace); outside leap months the 流日 is the same under both rules, and the two rules give the same 流時 only when the 流日 palace is 子. Verified against iztro 2.6.5 (`tests/oracles/cmp_ziwei_h.cjs`): 流日/流時 palace, stem and 四化 identical in 6,000 random targets under `--daily-rule iztro`. `--days-from D --days-to D --palace NAME|--purpose P` ranks the days of a window by the 流日 (and 流月) 四化 entering or striking (沖) the chosen palace of the natal chart, the 大限, the 流年 and the 流日 (scoring in `../GUIDE.md` §3; use it under the §9 policy).

### 2.9 閏月 (leap months)
- Birth chart: days 1–15 of a leap month = previous month; 16–end = next month (安星推斷 §4; 第一本書 p.23 agrees). Some put the whole leap month into the next month (全書; 陸斌兆; 天紀 案例), and 王亭之 considers that doubtful. 紫雲 casts both the split chart and a same-month chart and keeps the one that fits past events (紫雲 論命 pp.23–32). See `anxing-rules.md` §2.2. For a 閏月 birth from the 16th on, confirm the chart from past events *before* forecasting.
- 流月: same half-split. 陸斌兆, who uses the next month for natal charts, also splits at the 15th for 流年/流月 ("閏月斗指兩辰之間"; 陸斌兆 講義 p.32). 流日 inside a leap month: the two 王亭之 texts give two counting methods (continue counting through 45 days vs restart at the next month's palace on the 16th). Prefer: days 1–15 continue the previous month's count; from the 16th start at the next month's palace. Flag uncertainty if it matters.

### 2.10 Palace stems (宮干) — needed for 大限四化 and all 飛化
五虎遁 from the birth-year stem: 寅宮 gets 甲己→丙, 乙庚→戊, 丙辛→庚, 丁壬→壬, 戊癸→甲; then forward 卯, 辰 … 亥, **子, 丑** (子丑 repeat the stems of 寅卯). Example 甲 year: 丙寅 丁卯 戊辰 己巳 庚午 辛未 壬申 癸酉 甲戌 乙亥 丙子 丁丑. (王亭之 安星推斷 §3)

### 2.11 流曜 (moving stars) — 中州 set
For each 大限 / 流年 / 流月 / 流日, compute from that layer's stem (and branch for 天馬). Not written on the chart; held "in the head". (王亭之 初級 §43; 安星推斷 §43)

| Stem | 流祿 | 流羊 | 流陀 | 流魁 | 流鉞 | 流昌 | 流曲 | 流四化 (祿權科忌, 中州 table) |
|---|---|---|---|---|---|---|---|---|
| 甲 | 寅 | 卯 | 丑 | 丑 | 未 | 巳 | 酉 | 廉 破 武 陽 |
| 乙 | 卯 | 辰 | 寅 | 子 | 申 | 午 | 申 | 機 梁 紫 陰 |
| 丙 | 巳 | 午 | 辰 | 亥 | 酉 | 申 | 午 | 同 機 昌 廉 |
| 丁 | 午 | 未 | 巳 | 亥 | 酉 | 酉 | 巳 | 陰 同 機 巨 |
| 戊 | 巳 | 午 | 辰 | 丑 | 未 | 申 | 午 | 貪 陰 (右弼/太陽*) 機 |
| 己 | 午 | 未 | 巳 | 子 | 申 | 酉 | 巳 | 武 貪 梁 曲 |
| 庚 | 申 | 酉 | 未 | 丑 | 未 | 亥 | 卯 | 陽 武 (府/陰/同*) (同/陰*) |
| 辛 | 酉 | 戌 | 申 | 午 | 寅 | 子 | 寅 | 巨 陽 曲 昌 |
| 壬 | 亥 | 子 | 戌 | 卯 | 巳 | 寅 | 子 | 梁 紫 (府/左輔*) 武 |
| 癸 | 子 | 丑 | 亥 | 卯 | 巳 | 卯 | 亥 | 破 巨 陰 貪 |

\* 戊/庚/壬 科 (and 庚 忌) differ by school — see the variant table in `sihua-schools.md` §3. Use the engine's configured school and say which one you used.
- 流羊 = 流祿 +1, 流陀 = 流祿 −1. 魁鉞 mnemonic: 甲戊庚牛羊, 乙己鼠猴鄉, 丙丁豬雞位, 壬癸兔蛇藏, 六辛逢馬虎 (全書; 王亭之 初級).
- 流昌/流曲 table is 中州-transmitted (王亭之 says ordinary books lack 流曲). (安星推斷 §42)
- 流馬 from the layer's **branch**: 寅午戌→申, 申子辰→寅, 巳酉丑→亥, 亥卯未→巳. For 大限 use the 大限宮支 (王亭之 初級).
- 中州 also uses a second set *only for 小限*: 博士十二神, 將前十神, 歲前十二神 (e.g. 青龍 進財, 小耗/大耗 耗財, 病符 small illness/是非, 伏兵 暗算/拖延, 奏書 文書喜). (王亭之 深造上 流曜總論)
  - A rare case where 中州 weights these: for **天相 命** natives, the 流年 命 or 小限 that lands on 天相 is sensitive to them. 喪門, 弔客, 白虎, 大耗, 貫索 and 官符 count for more; 青龍, 奏書, 龍德 and 天德 help (深造下 p.9). Traditional readings: 喪門/弔客/白虎 = mourning or injury, 貫索/官符 = legal entanglement, 大耗 = loss.
- **叠魁鉞:** when 流魁/流鉞 fall exactly on (or 沖) the natal 魁鉞, expect a sudden lift: recognition, a sponsor, promotion. 王亭之 names it as the favourite period for 巳亥 天府 natives and also for 子午 七殺 natives (深造下 pp.7, 11).
- **全書 year tables (§31, low weight):** for each 太歲 branch, 全書 lists stars that "入廟化吉" or "不入廟化凶" for named birth stems when 太歲 *and* 小限 reach that palace. Examples: 未年 太陰 favours 庚壬-born natives; 戌年 天同 is unfavourable for 庚-born. It is a classical 小限/太歲 layer that 中州 does not use. Its 化凶 entries are traditionally read as 官非, 孝服 (mourning), 灾晦 and loss of people or money; for example, 丑年 天同廉貞 with 丁庚 births → 官非. Cite it as 全書 and rank it below 流曜 evidence (全書 pp.111–115).

---

## 3. Which 四化 belongs to which layer — and how the layers relate

| Layer | Source of 四化 | Role (consensus of 中州 + 紫雲) |
|---|---|---|
| 生年四化 | birth-year stem | the fixed "nature"/potential of each palace; the *only* 四化 that colours the whole life |
| 大限四化 | stem of the 大限命宮 palace | the decade's theme; how the person *reacts* during those ten years |
| 流年四化 | year stem | what actually triggers events this year |
| 流月/流日四化 | month/day stem | fine timing of something already promised by 大限 + 流年 |

Key rules:
1. **流曜 dominate; natal duplicates sleep unless struck.** When a star has a 流 version (流祿, 流羊…), read the 流 one. The natal copy acts only when the 流 copy hits it in 三方四正. (王亭之 初級, rule 1–2)
2. **Strength of a 沖/會: same palace > opposite palace > 三合.** (王亭之 初級, rule 3; the same order is used for 對星 by 王亭之 安星推斷)
3. **Which pairs to compare:** reading a 大限 → natal stars vs 大限流曜; reading a 流年 → 大限流曜 vs 流年流曜 (natal duplicates negligible unless two 流曜 hit them); reading a 流月 → 流年 vs 流月 流曜 (大限 ones only if struck); 流日 → 流日 + 流月 only. This keeps the chart from becoming "flower-patterned" noise. (王亭之 初級)
4. **本質 vs 反應 (中州 secret):** first understand each natal palace's nature; then read the decade/year palace as *a reaction of that nature*. The same 大限 star group (e.g. 天同化祿 with 太陰化忌) means "white-handed prosperity spoiled by petty gain" for a 紫微-with-擎羊 native, but "sudden bad investment decision under others' influence" for a 天機化權 native. Never read a 大限 palace's 三方四正 in isolation. (王亭之 深造下 前言)
5. **Three layers, increasing concreteness:** the more layers hit the same palace in the same direction, the more concrete the event. One layer = attitude; two = tendency; three = likely event — still filtered by real-world conditions (紫雲派's "條件輸入"). (紫雲 看盤)
6. **Same chart, different lives.** Natal 官祿 化忌 + 大限 官祿 化忌 + 流年 官祿 化忌 does *not* mean everyone with this chart is fired; people start different work at different times and react differently. (紫雲 看盤)
7. **Re-transformation of the same star (中州):** natal 化祿 on a star that the 大限 stem turns 化忌 → over-confidence, then a cash squeeze. Natal 化忌 that the 大限 turns 化祿 → a way out of difficulty, unless the 大限's own 忌 also strikes the palace, in which case it is "吉處藏凶". With heavy 祿忌交沖 on a 流年 財帛, a person in a "凶事" trade (funeral services, medicine) may do well (深造下 p.35). See §5.3 for the 紫雲 sense of 忌沖祿.
8. **叠祿 and 祿重 (中州):** 化祿 + 祿存 in the same or opposite palace = 叠祿. It counts across natal × 大運 and 大運 × 流年, but natal × 流年 is weak, and in the 三合 it is weaker still. Natal + 大運 + 流年 祿 together = a strong money year. But stacking the decade's 化祿/祿存 onto *both* a natal 祿存 and a natal 化祿 is **祿重** when the natal 命/財帛 is not a wealthy structure. Read 祿重 as friction rather than gain: disputes, falling out with friends or siblings, strain on health or marriage. 化祿 + 祿存 always brings 羊陀夾; read that as a spur, not damage (深造下 p.35; 深造上).
9. **When a change shows inside a period (紫微星訣, 中州):** a natal 紫微 of "material" polarity changes *at once* on entering a 七殺 period. A "spiritual" 紫微 changes only in the **second half**: the second half of a 流年, or the last five years of a 大限. 破軍 periods work the same way with bigger swings (深造上 pp.17–18). This parallels the 全書 南北斗 halves rule (§7 point 8). Material polarity comes from 化祿/化權 on 貪狼/武曲, 天府化科 and 百官朝拱; spiritual polarity from 化科 on 紫微 or 貪狼/武曲 化忌.

---

## 4. 疊宮 — overlaying decade/year palaces on the natal chart

**Definition.** Every palace has up to three names at once: its natal name, its 大限 name, its 流年 name. "大X疊本Y" means *the decade's X-palace sits on the natal Y-palace*. The overlay tells you **what life area the decade/year theme is played out in**. (欽天 雲中清 "宮位重疊…天地人三層"; 紫雲 論命; 梁若瑜)

How to compute: for 大限 palace D, list `(大限 name, natal name)` pairs for all 12 palaces; same for 流年 vs 大限 and 流年 vs natal.

How to read:
- Read **the 大限 role as the actor/theme and the natal role as the arena/resource**. Example: 大遷疊本田 (decade travel palace on natal property) with 生年祿 there → "acquiring property away from home" (欽天 雲中清 example). 
- **The 大限命宮's natal identity sets the decade's focus** (紫雲派 看盤): 大限命宮 on natal 兄弟 → peers/partners/siblings dominate; on natal 夫妻 → relationship becomes the centre of life; on 子女 → raising the next generation/ventures; on 財帛 → making money; on 田宅 → home, family base, assets; on 官祿 → career; on 遷移 → outside world, relocation, social standing; on 福德 → inner life, hobbies, spending, karma-like "luck"; on 父母 → authority, documents, superiors, studies; on 疾厄 → body, workplace environment, stamina; on 交友 → networks, staff, competition.
- **Within one decade, a 流年 whose 命宮 coincides with the 大限命宮 ("大限流年重疊")** doubles the stem's effect — the 流年 stem and 大限 stem act on the same 12 palaces. 紫雲 treats such years as markedly stronger, good or bad (論名人: 庚寅 year in a 庚寅 大限 → "四化引動作用加倍"; 論命: a 大限流年重疊 year coinciding with 七殺重逢 was the gravest).
- **Overlay + 四化 = event address** (飛星 practice, 梁若瑜): a natal 夫妻宮 化祿 entering natal 命 appears in the 2nd decade as "natal 夫妻 祿 into 大限兄弟/父母" (close-kin palaces → romance begins), and in the 3rd decade as "into 大限夫妻" (direct hit → relationship matures). Use overlays to decide *which decade* a natal promise ripens.

Common overlay readings (use as hypotheses; confirm with 四化/煞):

| Overlay | Typical reading |
|---|---|
| 大命疊本夫 / 本官 | decade centred on partnership / career; spouse and work affect each other (夫官線) |
| 大財疊本田 or 大田疊本財 | money moves into/out of assets; buying or selling property |
| 大遷疊本田 / 大田疊本遷 | living or investing away from home; relocation |
| 大疾疊本命 / 大命疊本疾 | health and stamina are a decade theme (give care advice, not diagnoses) |
| 大官疊本遷 | work that involves travel, outside postings, outward-facing roles |
| 大友疊本兄 / 大兄疊本友 | partners, colleagues, peer competition |
| 流年夫妻疊大限子女 | relationship this year tied to children / sexuality / a joint venture |
| 流年命疊大限官祿 | this year's personal agenda is the decade's career theme |

---

## 5. 化忌 and 沖 rules

### 5.1 Vocabulary (note the two meanings of 沖)
- **中州 meaning:** any 煞/忌 appearing in the 三方四正 of the palace = 沖 / 沖破. (王亭之 安星推斷 術語 25)
- **紫雲 & 飛星 meaning:** a 化忌 sitting in palace B **沖 the opposite palace** (B+6). "忌入" affects B (holding, attachment, debt, focus); "忌沖" damages the opposite palace. (紫雲 論命 cases "貪狼化忌由申沖子"; 梁若瑜 "冲交友", "冲夫妻")
State which sense you mean.

### 5.2 Stacking
- **雙忌 / 三代忌:** 化忌 from two (or three) layers — 生年, 大限, 流年 — landing in or striking the same palace. 三代忌 > 兩代忌 in force. **雙忌夾忌** (a palace already holding 化忌 flanked by two other 忌) is worse than a plain 雙忌夾. (紫雲 看盤; 紫雲 論命)
- **雙祿夾祿 / 雙祿會:** the mirror; a palace with 雙祿夾祿 is "eight times out of ten the key palace". (紫雲 看盤)
- 飛星 counting (梁若瑜): single 忌 = holding/paying a debt (judge by palace: in 命三方 or 田宅三方 not a loss; in 交友三方 or 福德三方 more like loss); **雙忌 = start of breakdown anywhere; 三忌 = serious; 四忌 = crisis of stay-or-go.** Rephrase these as intensity levels, never as fate.
- 中州 triple pattern from a worked case: **刑忌夾印 + 雙忌夾 + 羊陀夾** on the same 天相 palace in one year was the worst year of a life (王亭之 初級) — rescue came from a 流年祿存 in the palace. Always look for the 祿 that cushions.

### 5.3 忌沖祿 / 忌祿沖
- A star that holds natal 化祿 and is turned 化忌 by the 大限 or 流年 stem (or vice versa) — "忌沖祿". Reads as gain that flips into loss, contested benefit, or a deal that collapses. (王亭之 初級: 丁酉大限 巨門化忌 on natal 巨門化祿; 中州 深造上 on 叠權 struck by 忌 → power struggle)
- In property questions 紫雲 reads 忌祿 colliding on 田宅 as **selling rather than buying** ("忌祿自沖，當做出售論"). (紫雲 論田宅)

### 5.4 夾 patterns to check every year
羊陀夾忌, 雙忌夾, 火鈴夾, 空劫夾, 刑忌夾印 (天相 between 化忌 and 擎羊), 財蔭夾印 (positive). With 流羊/流陀 the 夾 can be newly created by the year. (王亭之 初級, 安星推斷)

### 5.5 Death limits and danger periods (as each school states them)
Report these as the school's rule, with the conditions and rescues it gives, and say where schools disagree (`topics.md` §8.4 has the lifespan playbook). End with the reminder: reference only; health → a doctor.
- **羊陀迭並:** natal 擎羊/陀羅 in the 三方四正 of the limit palace + 流羊/流陀 striking again. **七殺重逢:** natal 七殺 in 三方 + 流羊流陀 沖照. 全書 calls them very dangerous; it also lists rescues (入廟 lightens; 紫微/天相/祿存 三合拱照 解). (全書 第二十七、二十八節)
- **太歲沖大限/小限**, 天傷/天使 夾 the limit, 地劫地空 at the limit, 辰戌 天羅地網 limits. (全書 第二十二、二十三、二十九節) §22 in full: a fallen 大限 palace with 羊陀火鈴空劫忌, joined by 流年 malefics and a bad 小限 → "官災死亡立見"; "若歲限臨無吉星，命中無救，其年難過必死"; for 傷使/空劫/羊陀 limits "若逃得過須看壽星": 紫微, 天同, 天梁 or 貪狼 in 命 rescue (全書 p.106). The 傷使禍福緊慢圖 grades 天傷/天使 by year stem: "凡歲限行到此星必死，若有救始不妨也" (p.60; render the page for the grid).
- **Star-specific limits (全書):** "七殺臨於陷地，流年必見死亡" (p.9); 鈴昌陀武 at 辰戌 for 辛壬己 births → "定遭水厄；又加惡殺，必死外道"; 天羅地網 limits with 武貪 + 喪門/弔客/白虎 + 劫空四煞 → "其限最凶" (p.30); 太歲 + 傷使/羊陀/火鈴/空劫 → "財破人亡", for women "產難" (p.81).
- **Children (全書):** "小兒命坐凶鄉，三五歲必然夭折；更有限逢惡殺，五七歲必主災亡"; "童子限弱，水上浮泡；老人限衰，風中燃燭；遇殺必驚，流年最緊" (p.9). **金鎖鐵蛇關** (p.52): from 戌 as 子, count forward to the birth-year branch, then the month backward, the day forward, the hour backward; landing on 丑/未 → illness that is survived, on 辰/戌 → death. The engine outputs it as `jinSuoTieShe` (palace and verdict; the month is the one used for 命宮, i.e. after the 閏月 rule); give it as the 全書's childhood rule, for reference only, with the see-a-doctor reminder.
- **竹蘿三限** (全書 p.52): counted like the preceding 帝皇局 rule but backward (too brief to reconstruct with certainty); falling on the 三方四正 of 七殺/破軍 = 竹蘿 limit; with 巨門 and malefics, judge by the 三方四正; "若大小二限相遇，作死限斷".
- **天紀 (倪海廈 notes):** "未來十年無大運，大限在前十年；未來一年無大運，大限在前一年": when the coming decade (year) has no good luck, the death limit falls in the decade (year) before it (pp.8, 23). 半空折翅格 → the limit around 30–40 (pp.10, 13, 26).
- **中州:** 王亭之 gives no death-limit rule. He dates illness, surgery and crisis windows by the 病星 group struck in a period's 疾厄/命/福德 (§8 "Timing an illness"), with 命 for 生死安危, and chooses safer months for an already flagged risk (§9).
- **全書 §26 (陰騭延壽):** the same limits are survived by people who do good; the canon itself presents them as conditional. Report this clause together with the limit, as the 全書 does.

### 5.6 連祿 / 連忌 (continuity across decades)
- If a palace is hit by 化祿 (in palace, 三合, or 夾) for **three consecutive 大限**, it is reinforced ("雪中送炭 + 錦上添花"); hit by 化忌 for thirty years, even a strong palace is worn down — most dangerous for 六親 palaces, and the harm tends to surface in the second such decade. 連權 → domineering; 連科 → reputation exceeding substance. (紫雲 看盤; 紫雲 論名人: 蔡萬春's 田宅 had 連祿 through five decades, then 連忌 from 癸巳 大限)
- Structural reason: 子/丑 palaces repeat the stems of 寅/卯, so decades passing 子丑寅卯 meet the same stem twice. Stems 丙丁戊己庚辛 tend to produce 連祿 (their 祿 stars mutually 會照); 甲乙壬癸 tend to produce 連忌 (太陽/太陰/武曲/貪狼 忌 often 會照). (紫雲 看盤)
- 紫雲 also traces an **event's starting-year 忌** forward: a company founded in a 辛 year carries 文昌化忌 on its palace; each later 大限 that again makes 文昌化忌 hits it (論名人).

---

## 6. 太歲入卦 (太歲入宮) and event-year 四化

紫雲's signature technique ("太歲入卦", later "太歲入宮"): a chart only shows *your attitude* toward a relationship; to judge an actual person you must **input their birth data**. (紫雲 看盤; 紫雲 論兄弟; 紫雲 論子女)

Algorithm:
1. Take the other person's birth year (lunar), e.g. sister born 戊申.
2. **Position** = the palace on *your* chart whose branch = their year branch (申宮). Treat it as their 命宮 for personality (read its 三方四正).
3. **Influence** = apply their **birth-year stem 四化** (戊: 貪狼祿, 太陰權, 右弼科, 天機忌 in the 紫雲 table) onto your chart, *together with* the existing 生年四化, and, per 紫雲 論子女, also the stem already on their 太歲 palace. For a child's effect on a parent, add the stem of the **parent's 大限 in which the child was born** (出生大限) as well (紫雲 論子女 p.147). Example: 蔡萬春's son's birth-year and 出生大限 stems both favoured his 事業 palace, matching the son's later succession. To explain why siblings of one family differ, 紫雲 also feeds in the **parents'** birth-year 四化 ("血緣影響"; 紫雲 論兄弟 pp.6, 39–45).
4. Read: their 化祿 entering your 命宮 / its 三合 / forming 雙祿夾 → they benefit you without asking return; their 化忌 entering your 命 → friction or hindrance; their 化權 on your 兄弟宮 → they dominate the sibling relationship; if their 太歲 palace is in your 命宮 三合 → similar temperament, easy communication.
5. Time it: the year you **met / started** with that person also supplies a stem (see below).

Event-year 四化 ("定位" philosophy): for a *matter*, take the year it began (joining a company, marriage, buying a car) — that year's stem 四化 keeps acting on that matter until it ends; for a *person*, position by their birth year and add the 四化 of the year you met. (紫雲 看盤; 紫雲 論名人)

Limits stated by the sources:
- 紫雲's lecturer: 太歲入卦 can also be pushed to 大限/流年 readings but "has limits — do not over-inflate it". (紫雲 看盤)
- It cannot tell *how many* siblings or birth order; 紫雲 rejects reading sibling count or rank from one chart. (紫雲 論兄弟)
- A child's position is disputed even within the school: by their birth-year branch, or by *your* 流年子女宮 of their birth year (the lecturer flags this as 有爭議). Give both if relevant. (紫雲 看盤)
- **Strength of the other person's palace:** a strong 太歲 palace makes that relative's 吉化 effective and softens their 凶. A weak or empty one leaves their 吉 weak and their 凶 strong (紫雲 論田宅 p.69).
- **"有其事實必有其命理現象，有其命理現象未必有其事實":** every real event shows in the chart, but not every chart sign becomes an event. Families are smaller now, so a "harsh" 兄弟宮 may simply never come into play (紫雲 論兄弟 p.149).
- **One chart gives intention, not the event.** In the native's own chart, decade 吉化 on 夫妻 or 紅鸞/天喜 shows *willingness* to marry. A wedding also needs a partner whose 太歲 palace is favourable in that period. 紫雲's case: the elder of two sisters had good signs and stayed single; the younger married a 戊申-born man whose 申 palace became 火貪 with 戊's 貪狼祿 and had the 紅鸞 lit by her 庚寅 decade (紫雲 論兄弟 pp.90–91). Apply the same logic to partnerships and hiring.
- **天紀 star-matching (folk method, 倪海廈; 案例 p.11):** compare two charts by star groups. If the stars in his 父母宮 = the stars in her 命宮, the pair is "母子格" (she relates to him like a mother). His 命 stars in her 父母 = "父女格"; his 兄弟 stars in her 命 = "兄弟格"; his 交友 stars in her 命 = "朋友格". Use it only as a quick label for the dynamic.
- Consent: inputting a third party's birth year for private matters (health, fidelity, death) needs that person's consent; without it, keep to the relationship as seen from the user's chart. 紫雲 does read a child's or sibling's illness and early death this way (`topics.md` §5–§6).

---

Step-by-step use of 太歲入卦 with the engine, and how it compares with the other schools' 合盤, is in `relationships.md` §2–§3.

## 7. 應期 — when does a promise actually manifest?

Use several independent triggers; the more coincide, the firmer the timing.

1. **Three-layer convergence:** natal promise + 大限 activation + 流年 trigger on the same palace (or its 對宮/三合). The year in which 流年四化 (and 流祿/流羊) hit the palace already activated by the 大限 is the 應期. (王亭之 初級; 紫雲 看盤)
2. **流曜 must strike natal stars:** a natal 格局 (e.g. 巨火羊, 火貪) is "asleep" until a 流 star or 四化 moves it; the classical patterns "only count when 四化 引動". (王亭之 初級 rule 1–2; 紫雲 看盤 "格局…以四化星引動才算")
3. **The topic palace walks onto its trigger star group** (中州 克應): for many configurations 王亭之 names the star group whose arrival as 流年/大限 X-palace brings the event, e.g. 兄弟宮 events "應" in years when the 流年兄弟宮 is 機巨 / 破軍 / 紫相 for certain natal types; 紫相 natives fear the decade in which 紫相 becomes the 大限夫妻宮. Consult 中州 per-palace notes for these. (王亭之 深造下)
4. **樞紐 decades/years:** for each natal 命宮 star system, 中州 names the 大限 and 流年 palaces that act as life hinges (王亭之 深造下 pp.2–12). Use this when asked "which decade matters most". The hinge says *where to look*; whether it turns out well or badly comes from the 化 and 煞 there. A selection:

| Natal 命 | Hinge decades (大限) | Hinge years (流年) |
|---|---|---|
| 紫府 | retrograde: 太陽 or 武曲 decade; forward: 貪狼 (武曲 opposite) or 巨門 (太陽 opposite) decade | — |
| 紫相 | retrograde: 貪狼, 武府 decades; forward: 七殺, 廉貞 decades | 殺破狼 years bring change |
| 紫殺 | 太陽巨門 (寅 better than 申); 天相 and 武貪 decades | — |
| 天機 丑未 | 太陽/太陰 palaces | 天同/巨門 palaces |
| 機巨 卯酉 | 太陽太陰 palace and 七殺 palace | 殺破狼 palaces |
| 機梁 辰戌 | 武貪 | 紫殺, 廉破 |
| 武府 | 天同, 太陰太陽 (life hinges) | 貪狼, 紫相, 七殺, 破軍 |
| 武貪 | 太陽巨門, 天同太陰 | 天府, 廉破, 機梁 |
| 武相 | 陽梁, 天機, 太陰 | 七殺, 破軍, 貪狼, 紫微 |
| 天梁 子午 | 機陰, 巨門, 太陽, 天同 (年限) | same |
| 七殺 寅申 | 廉相, 巨門, 破軍, 太陽 (運限流年) | same |
| 破軍 辰戌 | 七殺, 貪狼, 紫相, 機巨 (流年大限) | same |
| any 貪狼 | 七殺, 破軍, 太陰, 太陽, 巨門, 紫微 | same |
| 天相 alone | the palaces that receive 化祿/權/科/忌 | same |

   Other examples from the same pages: 天同 natives generally do well in 七殺 decades or years (the spur), provided a 祿 meets the 三方四正 and the natal chart is not loaded with 煞忌 (p.5). For 紫相 natives, a 流年 命 that again lands on 紫相 is a poor year to start partnerships, with reversals the following year. They dislike 貪狼化忌 anywhere, and the palace it falls in shows the area affected: 父母 → a supportive superior is replaced; 夫妻 → a relationship change (p.3).
5. **緣起 / 緣滅 (紫雲):** a 化祿 entering the relevant 流年 palace marks the start of a matter; a later 化忌 (often of the same palace or the same star) marks its end. Example: a job that began in a 丁卯 year (太陰化祿 on that year's 事業 palace) ended in 戊辰. Continuity: 丁's 太陰化祿 lands in the 戊辰 流年 事業, and 戊's 貪狼化祿 + 流祿 keep it going for a while. End: 丁's 巨門忌 and 戊's 天機忌 meet the decade's 文昌忌 in the year palace, with 鈴星 and 流陀, striking the 事業. (紫雲 論命 pp.77–80; 紫雲 看盤)
6. **重點宮位 (紫雲):** for any matter there are three candidate palaces (natal, 大限, 流年 of the same name, plus related palaces). **The one most strongly triggered** (三代忌 > 兩代忌; 雙祿夾祿 > 會雙祿) is the key palace; time the matter by that palace's later 四化 hits. Example: lost property at home → 田宅; lost while out → 福德. (紫雲 看盤; 紫雲 論命 失物復得; 紫雲 論田宅)
7. **忌轉忌 / 飛宮遇生年 (欽天):** follow the 化忌 chain (`sihua-schools.md` §6.3). **The branch of the palace where the converted 忌 lands names the year.** Both that branch and its opposite are candidates; keep only the year that falls **inside the currently active 大限**. In 雲中清's example the 忌轉忌 landed in 亥, so the purchase came in a 巳 or 亥 year, whichever fell inside the decade (欽天 雲中清 p.59). "飛宮遇生年其象必發生": a flying 化 that lands on a star carrying 生年四化 is an event signal.
7a. **向心 starts, 離心 ends (北派, 劉金府 "菜鳥心經"):** when a 大限 or 流年 reaches a palace holding a **向心** 自化 linked to a 生年 化, that 生年 effect *switches on*. When it reaches a **離心** 自化 palace, the effect *ends*. 劉's example: a 祿 gained in a 子 year is gone by the 寅/卯/辰 years where the 離心 sits; a 忌 that starts in the 辰 decade ends when the decade reaches the 離心忌 at 子. If the 自化 is on the *same star* as a 生年 化: same group (祿–忌 or 權–科) → the matter closes there; different group → the matter spreads (劉金府 pp.645–647). He calls this "the most basic level". Use it only as a 北派 second opinion and label it. Mechanics are in `sihua-schools.md` §6.3.
7b. **飛星 marriage timing (第一本書 p.77):** a 自化 in the natal 夫妻 palace marks a change of status (single → married). The 大限 or 流年 that activates that palace dates it. Label it 飛星 (許銓仁).
7c. **紅鸞/天喜 years (中州):** for marriage or conception, the year when the 流年 命 or 流年 夫妻 holds **紅鸞 and 天喜 together** is the 應期, but only if that palace's major-star group is stable and favourable. Otherwise expect it one or two years later, when 命/夫妻 becomes favourable. 紅鸞 leans to marriage and 天喜 to childbirth. 鸞喜 in the 流年 田宅 = a household addition; with 左輔/右弼 = guests staying (深造上 p.118). 安星推斷 examples: a 子女 palace where 天同化祿 strikes 巨門化祿, with 鸞喜 in the year 命, marks a family-addition year (p.75). 天巫 in 子女 suggests children taking over one's work, and the handover year came when the 流年 子女 had 廉貞化祿 striking the decade's 貪狼化祿 with 天巫 present (pp.81–82). See `topics.md` for marriage and children.
8. **北斗/南斗 halves (全書, low weight):** 陽男陰女 favour 南斗 stars, 陰男陽女 北斗. 北斗 stars' effects show in the first five years of a 大限 / first half of a 小限 year; 南斗 stars in the last five years / second half. Use only as a tie-breaker. (全書 第二十四節)
9. **斗君 months (全書):** the palace the year's 斗君 passes over is "in charge" from 正月初一; good stars there → good month/year for that topic (e.g. 斗君 in 財帛 with 吉 → "其月發財"). Treat as the 中州 流月 starting point rather than an independent prediction. (全書 斗君過度 entries)

---

## 8. Reading a decade (大限)

Procedure (王亭之 初級 觀察法則 + 紫雲 看盤):
1. **Natal baseline first.** 命 + 福德 together; 父母 + 田宅 for background. Note natal 生年四化 positions and natal 格局. A high-grade natal chart limits how bad a poor decade gets; a low-grade one limits how good a fine decade gets. (王亭之 初級 序論; 王亭之 安星推斷)
2. **Locate the decade:** 大限命宮 palace, its natal identity (§4), its stars (借星安宮 if empty — borrow the whole opposite star group, and also borrow for any empty palace in the 三方四正). (王亭之 安星推斷)
3. **大限四化** from the 大限 stem: where do 祿/權/科/忌 land in *大限 names* and in *natal names*? Does 大限化忌 hit natal 化祿 (忌沖祿) or natal 化忌 (雙忌)? Is the decade palace 自化 (its own stem transforms a star inside it)? 紫雲 notes "大限本宮自化忌" as an aggravating factor.
4. **Polarity check (中州):** how does the native's natal star system, with its polarity, react to the decade's system? Use `star-systems.md` (六十星系) and §3 rule 9 (紫微星訣) before judging the decade palace on its own stars.
4a. **大限流曜:** 流祿/羊/陀/魁鉞/昌曲/馬 — do they 沖起 natal 羊陀祿? (同宮 strongest.) 祿馬交馳 formed by 流祿 + 流馬 → gain away from home. (王亭之 初級 example: 甲寅 大限 天馬 + 流祿 → "必能發財 in 外地")
5. **Find the best and worst palaces of the decade** and *why* (which 大限 palace is struck); then the 三方 affected by them. (王亭之 初級 法則一~三)
6. **連 check:** is this the 2nd/3rd consecutive decade of 祿 or 忌 on a palace? (§5.6)
7. **Summarise as a theme + 2–3 sub-themes**, with the years inside the decade that will carry them (go to §9 only for those).

Decade refinements from the case books:
- **Weighting (天紀 案例 p.6):** "命好不如限好". Read the 大限 with its full 三方四正, but the yearly palace only with itself and its opposite. Example: a 財 decade whose yearly palace holds 空劫 = a good decade with a costly year. This matches 中州 practice and is another witness for it.
- **陀羅 in the 大限 財帛 (中州):** money tends to come in the **later five years** of the decade (深造下 p.35).
- **Timing an illness (中州, 深造下 pp.46–51):** break the boundaries of the 12 palaces. Find the chart's "病星" group wherever it sits, not only in the natal 疾厄. Then find the 大運 or 流年 in which that group is struck by 煞, 忌, 刑 and 耗 *and* falls in that period's 疾厄, 命 or 福德 palace: that is the 克應 period for an illness, surgery or crisis. Read 疾厄, 命 and 福德 together. 王亭之 says 命 is the palace for judging "生死安危", and 福德 shows how an illness affects wellbeing. The natal 疾厄 alone gives constitution, not the dated events. The per-star-system disease groupings (e.g. 紫府 + 火鈴 + 武曲化忌 → digestive ulcers or growths, and with 天月/天虛/陰煞 a tendency toward cancer; 紫相 + 武曲化忌 → surgery, especially on the kidneys) are in `star-in-palace.md` (疾厄 rows and §3.15); the health playbook is `topics.md` §8. 王亭之 adds that the chart shows a tendency and that prevention can lessen it (p.46). 紫雲's version: the period stem that turns a star into an 凶格 names the organ system by that star's 五行 (`topics.md` §8.2).
- **Assets carry the decade's 忌煞 (紫雲 論命 pp.195–204):** in a decade whose 財帛 is empty and struck (no interest in shares) but whose 田宅 is strong (府相朝垣 + 輔弼 + 祿存), the person buys property. But the decade 命 carries many 忌煞, so the assets inherit them: old buildings, land awaiting development, a shop cut by road widening. Result: capital tied up. Read the *quality* of what is acquired from the decade 命, not only the 田宅.
- **奴欺主 (紫雲 論名人 p.40):** when a decade's 兄弟 palace (here empty, borrowing 武曲忌 + 火星) outweighs the decade 命, siblings or partners prevail; in that case a family firm split.
- **When a decade's change shows:** see §3 rule 9 (紫微星訣) and §7 point 8 (南北斗 halves).
- **欽天 career timing:** 生年四化 in 命 or 疾厄 (一六共宗) = a gift usable from youth; 生年四化 in 財/官 has to wait for the matching 大限 (欽天 雲中清 p.54; see `sihua-schools.md` §7.2).

Decade-level phrasing examples:
- "This decade puts partnership at the centre: your 大限命宮 sits on the natal 夫妻 palace and the decade 化祿 lands in your career palace, so relationships and work tend to support each other. The 大限化忌 falls on 福德, so the cost is inner pressure — plan rest deliberately."
- Avoid: "Your marriage will fail in this decade."

---

## 9. Reading a year (流年), then month/day — and when not to

Year procedure:
1. 流年命宮 (year branch) and its 三方四正, read as a *reaction* of the natal palace and of the 大限 palace it sits in.
2. 流年四化: where do they land in 流年, 大限, natal names? Which palace receives the most hits (祿 or 忌)? → 重點宮位.
3. 流年流曜 vs 大限流曜 collisions (王亭之: in a year read 大限 vs 流年 流羊陀祿; natal ones only if two 流曜 strike them).
4. Check 流年 palaces relevant to the question (e.g. 流年夫妻 for marriage) and *their* 夾/沖.
5. Cross-check 小限 if using 全書/小限 methods, and 太歲入卦 if another person is involved.
6. Decide intensity: attitude / tendency / probable event (§3 rule 5).

Year-level patterns from 中州 cases (安星推斷):
- **借星 in period palaces:** an empty 流年 夫妻 (or any empty period palace) borrows the opposite stars *and* still meets the 命 system. Without borrowing, a year's trouble can be misread as general quarrels when it is really a marriage matter. In 王亭之's case, a wedding fell in a year whose 流年 夫妻 had 天機忌 + 文曲忌, struck by the decade's 巨門忌 and the year's 天機忌, and the marriage stayed nominal. Later decades kept 文曲忌 on 夫妻 (pp.80–81).
- **Before relocating, check the 流年 遷移 for stacked 忌.** A woman emigrated after a divorce in a year whose 流年 遷移 met three 化忌 (文曲, 太陽, and the year's 天機), and the move went badly (p.89).
- **交友 years:** a 流年 交友 holding the year's 文昌忌 and the decade's 文曲忌, with heavy 桃花 and 羊陀, = a year to be selective about associates. The following 福德 years showed the lapse in judgement (pp.91–92).
- **Trace the year that *started* a matter.** A 1978 house fire (流年 田宅 文昌擎羊 borrowing 陽梁; 天機忌 flanked by 羊陀 sets off 天同忌, joined by the decade's 擎羊) was followed in 1984 by a housing application filled in wrongly (流年 田宅 陽梁, 太陽 natal 祿 but 忌 in decade and year, triple 羊陀). The official dispute showed the next year. 王亭之's lesson: not applying would have avoided it (p.96).
- **紫相 natives:** a 流年 命 back on 紫相 is a poor year to start partnerships (深造下 p.3).
- **One-off speculative deals (紫雲 論田宅 pp.110–116):** for a single property trade, the **流年 田宅** outweighs the natal and 大限 田宅. Long-term holding is judged from natal + 大限. In a group investment, read the decision-maker's chart. These are chart tendencies, not investment advice.

Month/day:
- **流月 sequence (紫雲 論命 pp.57–66):** after a year is flagged, walk the months. 紫雲 told a part-time stock trader in 戊辰 to be out by months 7–8, because the 庚, 辛, 壬 and 癸 months put successive 化忌 on her 流年 財帛/福德: 文昌忌 completing 昌貪 at 午, 武曲忌 on the 流年 命, 貪狼忌 opposite. **His own limit:** the chart shows the *person's* cycle of gain and loss, never the market's direction. Keep that limit, and give no trading instructions.
- 王亭之: do **not** routinely forecast 流月 — too fine; it unsettles people. Use it only after a year is already flagged (e.g. travel risk), to choose safer months; always trace 大限 → 流年 → 流月, never jump into a random month. (王亭之 初級 乙)
- 流日 even less ("水太清則無魚"); acceptable only for practical date-choice when an action is unavoidable. Even then he adds that care, ethical conduct and good deeds can lighten outcomes, and that 斗數 shows only a trend. (王亭之 初級 丙)
- Agent policy: follow 王亭之: month-level guidance after a year is flagged, with reasons; no day-level forecasts of events. A day-level *date choice* is acceptable when the user must act anyway (王亭之's own exception): read the 大限 and 流年 first, then use `--daily` or the day scan (`--days-from/--days-to`) to compare candidate days, give the 四化 reasons, and say that 斗數 shows a trend, not an outcome.

---

## 10. Step-by-step forecasting workflow

Use for "What will year X bring?" / "How is my next decade?" / "When will Y happen?"

1. **Clarify the question and data.** Birth date + time (+ place for true solar time if the engine supports it), sex, and the target year(s). If the time is uncertain, note that 大限 direction/start and 命宮 may change; consider the adjacent hour. 紫雲 論命 shows a "chart wrong for thirty years" caused by a daylight-saving error. Check DST and Taiwan's Tokyo-time period (1937–45) against `anxing-rules.md` §2.3, and confirm a 閏月 chart from past events (§2.9).
2. **Run the engine's `ziwei` command** for the natal chart plus the requested horoscope layers (大限, 流年, and if needed 小限/流月). Record: 局, 大限 table (ages + palaces + stems), 生年四化, 大限四化, 流年四化, 流曜 positions, 斗君.
3. **Verify** a few values by hand with §2 (大限 start age = 局; direction from stem 陰陽 + sex; 流年命宮 = year branch; 斗君 formula). If the engine's 四化 school differs from the one you intend to use, say so.
4. **Natal baseline** (one paragraph): 命/福德/身宮 nature; strongest and weakest natal palaces; natal 生年四化.
5. **Decade layer** (§8): theme from 疊宮 + 大限四化 + 流曜; best/worst palaces; 連祿/連忌.
6. **Year layer** (§9): 流年 overlay on decade and natal; 重點宮位; 化忌沖, 雙忌/三代忌, 忌沖祿, 夾; cushions (祿, 魁鉞, 科).
7. **Topic palaces** (from `topics.md`): read the natal/大限/流年 versions of the relevant palaces and their 對宮; add 太歲入卦 if another person's year is known.
8. **應期** (§7): list concrete windows (years, optionally months) where ≥2 triggers coincide; rank them.
9. **Synthesis:** for each theme give *direction* (supportive / mixed / demanding), *domain* (which life area), *mechanism* (which stars/四化), *window*, and *what helps*. Separate "chart indications" from "real-world conditions" (job market, law, health care) — 斗數 "cannot override physical, political, or economic realities". (紫雲 看盤)
10. **Policy pass** before answering (`SKILL.md` reading policy): report hard readings (death limits, illness windows, accidents, legal trouble) as the school states them, with conditions and rescues; no advice to delay treatment, no substances, no remedy selling or fear-based urgency; consent for third-party charts; crisis support first if the user seems at risk. End with the short reminder: reference only; health → a doctor; legal/financial decisions → a lawyer or adviser.

Answer template for a year:
```
Year 20XX (流年 [干支], 虛歲 N; inside the 大限 [palace/干], ages a–b)
• Big picture: [1–2 sentences: decade theme + what this year activates]
• Most activated area (重點宮位): [palace, natal/decade identity] — because [四化/流曜 evidence]
• Supportive signals: [...]   • Demanding signals: [...]
• Timing windows: [months or "first/second half", with reason]   (optional)
• Practical suggestions: [non-directive, agency-preserving]
• Confidence & caveats: [layer agreement; birth-time sensitivity; school used]
```

---

## 11. Weighing, pitfalls, example phrasing

How to weigh:
- **Natal > decade > year in *capacity*; year > decade > natal in *visibility*.** A year can only realise what the natal and decade make possible.
- **Count agreeing layers, not stars.** One 化忌 is an attitude; 雙忌 on the same palace is a tendency; 三代忌 plus 羊陀 collision is a likely event (still non-deterministic).
- **Always look for the rescue:** 祿存/化祿 in the same palace, 魁鉞, 天梁/紫微 解, 入廟 stars. 王亭之's suicide-attempt case survived because a 流年祿存 sat in the struck palace — report cushions explicitly.
- **Prefer mechanisms over labels.** "化忌 on the 流年財帛 striking from the 福德 opposite" is checkable; "bad money year" is not.

Pitfalls:
- Reading every palace of every 流年 mechanically ("固定地移宮換位") without referring back to natal nature — 王亭之's main criticism. (深造下 前言)
- Mixing 流年四化 with the stem printed on the 流年 palace (中州 uses the year stem; 飛星 may *additionally* use palace stems — label which).
- Forgetting 借星安宮 for empty 大限/流年 palaces and for empty palaces in their 三方四正.
- Stating a classical 死限/凶限 as certain. The 全書 attaches rescues and the 陰騭 clause, 中州 does not use death limits, and 天紀's rule is one teacher's: give the rule with its school, the layers that agree and the rescues present.
- Over-precision: 流日/流時 forecasts, exact dates of events.
- Ignoring age/sex/era context: a "child" palace in a 70-year-old's decade usually means grandchildren, juniors or projects, not childbirth.

Example phrasing:
- Good: "2027 (丁未) puts the year's 化忌 on 巨門 in your 流年 官祿, while your decade already carries a 化忌 nearby — expect more scrutiny or friction in communication at work. The same year gives 太陰化祿 into your 財帛, so effort can still pay; documenting agreements is a sensible precaution."
- Good (timing): "The chart's clearest window for a property move is 2029–2030: the decade's 田宅 receives 化祿 and the 流年 田宅 is not struck. That is a favourable *tendency*, not a guarantee — practical factors decide."
- Good (hard reading): "By the 全書's 竹蘿三限 rule the decade at 54–63 is a 死限 candidate: …; 王亭之's school does not use such limits, and the 全書 itself says they are passed by people who do good. This is for reference only; for health questions a doctor is the person to consult."
- Bad: "You will lose your job in March." / "You will die at 63." / "Buy before June."

---

## 12. School differences on timing (summary)

| Topic | 全書 (classical) | 中州 (王亭之) | 紫雲 / 紫雲派 | 飛星 / 欽天 / 河洛 |
|---|---|---|---|---|
| Yearly layer | 大限 + 小限 + 太歲 all read together | 流年 (太歲) primary; 小限 secondary with its own 流曜 sets | three camps exist (流年派, 小限派, 合參); the lecturer recommends 流年 only | 流年 via palace overlays and flying 四化 |
| 四化 for a decade | (implicit) | 大限宮干 | 大限宮干 | 大限宮干 + flying chains from every 大限 palace |
| Natal vs moving stars | — | 流曜 dominate; natal stars only if struck | 3-layer stacking (生年/大限/流年) | 生年 = 體, 宮干 = 用; "飛宮遇生年" |
| Event timing | 太歲沖限, 羊陀迭並, 南北斗 halves, §31 year tables | 流曜 collisions; 樞紐 palaces; topic-palace star groups; 鸞喜 years; 紫微星訣 halves; 叠魁鉞 | 重點宮位, 連祿/連忌, 緣起緣滅, 太歲入卦 (+ partner's 太歲 for weddings) | 忌轉忌 lands → year branch inside the active decade; 疊宮; 向心 starts / 離心 ends (劉金府); 夫妻 自化 (第一本書) |
| 流月 | 斗君 per month | 斗君 = 正月; month stem by 五虎遁; 閏月 split at 15th | same as 中州 | some variants (unverified) |
| 流時 | — | fixed: hour branch = palace; stem by 五子遁 (both 王亭之 texts; engine default) | — | — (software such as iztro counts from the 流日 palace: engine `--daily-rule iztro`) |
| Childhood | 童限 | 童限 | — | "少小看夫妻" (梁若瑜) |

When schools disagree, say which method you are using and why (usually: 中州 mechanics for the time frame, 紫雲 for 四化 stacking and other people's years, 飛星 chains only as a second opinion — see `sihua-schools.md` §8).

---

## 13. Sources

| Tag | Book | Local file (text extraction) |
|---|---|---|
| 全書 | 紫微斗數全書 (陳希夷, canon) — 安斗君/大限/小限/童限訣, 論大限十年禍福, 論二限太歲, 南北斗, 羊陀迭並, 七殺重逢, 陰騭延壽, §31 太歲/小限 year tables (pp.111–115); death and danger limits in §5.5 cite PDF pages of `text-cn/ziwei/紫微斗数全书 - 陈希夷.txt` (童限 p.9, 鈴昌陀武/天羅地網 p.30, 金鎖鐵蛇關/竹蘿三限 p.52, 傷使圖 p.60, 太歲 p.81, §22 p.106) | `text-zw/紫微斗数全书 - 陈希夷.md.txt` (cross-checked `紫微斗数全书（原本）.md.txt`) |
| 王亭之 初級 | 王亭之《中州派紫微斗數初級講義》— 年限推斷法, 流曜, 斗君, 小限, 流月/流日/流時 (流時 fixed by hour branch, p.112) | `text-zw/503197062-王亭之-中州派紫微斗数初级讲义.pdf.txt` |
| 王亭之 安星推斷 | 王亭之《安星法及推斷實例》— 流曜/流昌流曲 tables, 斗君/小限 tables, 推斷要領 (借星安宮, 星曜互涉, 見星尋偶); cases pp.75–96 | `text-zw/安星法及推断实例.md.txt` |
| 王亭之 深造上 / 深造下 | 王亭之《中州派紫微斗數深造講義》上 (流曜總論, 叠祿/叠權, 紫微星訣 pp.17–18, 鸞喜 p.118) / 下 (宮垣論, 本質-反應原則, 樞紐 pp.2–12, 叠祿/祿重 p.35) | `text-zw/910674556-…深造讲义-上.pdf.txt`, `text-zw/910674898-…深造讲义-下.pdf.txt` |
| 紫雲 看盤 | 紫雲派《斗數基礎技法講義 / 看盤方法》(a 紫雲-school lecturer, from 玄玄網易論壇) — 三層結構, 連, 太歲入卦, 重點宮位, 緣起緣滅, 流年派 vs 小限派 | `text-zw/782030223-紫云派看盘方法-….pdf.txt` |
| 紫雲 論命 | 紫雲《斗數論命》— cases: 閏月 both charts (pp.23–32), 錯了三十年的命盤 (DST, pp.33–56), 股票 流月 (pp.57–66), 緣起緣滅 (pp.77–80), 失物復得, 餐廳拆夥, assets carrying decade 忌煞 (pp.195–204) | `text-zw/790406498-紫雲-斗數論命.pdf.txt` |
| 紫雲 論名人 | 紫雲《斗數論名人》— 蔡萬春 cases (連祿/連忌, 大限流年重疊), 奴欺主 (p.40) | `text-zw/744480828-509A紫云-斗数论名人.pdf.txt` |
| 紫雲 論田宅 / 論兄弟 / 論子女 | 紫雲 palace volumes — 忌祿沖=出售, 太歲入宮, 個別差異; 論田宅 p.69 (strength of a relative's 太歲 palace), pp.110–116 (one-off deals); 論兄弟 pp.6, 39–45 (parents' 四化), pp.90–91 (marriage needs the partner too), p.149; 論子女 p.147 (出生大限) | `text-zw/773899826-…论田宅….pdf.txt`, `879858896-…论兄弟.pdf.txt`, `949317376-…论子女.pdf.txt` |
| 欽天 雲中清 | 《欽天紫微斗數基礎》雲中清 lectures — 宮位重疊 三層, 忌轉忌 定流年, 飛宮遇生年 | `text-zw/757888899-钦天紫微斗数基础云中清老师讲义.pdf.txt` |
| 梁若瑜 | 梁若瑜《飛星紫微斗數 入門篇》— 少小看夫妻, 忌 counts, 大限 契應 | `text-zw/724961021-梁若瑜-飞星紫微斗数-入门篇.pdf.txt` |
| 學習筆記 | 《紫微斗數學習參考筆記》(modern 自化/破象 notes) — 流月 anchor variant | `text-zw/900706512-紫微斗数学习参考笔记-1-347.pdf.txt` |
| 第一本書 | 許銓仁《紫微斗數第一本書》(飛星) — 夫妻 自化 marriage timing (p.77) | `text-cn/ziwei/708086865-紫微斗数第一本书-….txt` |
| 劉金府 | 劉金府《紫微斗數體系文檔》— 菜鳥心經: 向心/離心 timing (pp.645–647) | `text-cn/ziwei/824157104-刘金府-紫微斗数体系文档.txt` |
| 案例 (天紀) | 《紫微斗數-案例》, 倪海廈 天紀 course notes — 命好不如限好 weighting (p.6), death-limit rule "無大運" (pp.8, 23), 半空折翅 ages (pp.10, 13, 26), star-matching 合盤 (p.11) | `text-cn/ziwei/740267504-紫微斗数-案例.txt` |
| 陸斌兆 講義 | 陸斌兆《紫微斗數講義》with 王亭之注 — 流年 閏月 split (p.32) | `text-cn/ziwei/664117184-紫微斗数讲义-星曜性质-陆斌兆-王亭之.txt` |

OCR notes: the 王亭之 初級 and 紫雲 PDFs are two-column layouts whose text layer interleaves columns; rules above were reconstructed from readable runs and cross-checked against the cleaner `安星法及推断实例.md` where possible. The 流時 start palace is now resolved (both 王亭之 texts give the fixed method, §2.8). 閏月 流日 counting still differs between the two texts (§2.9); the engine follows the preferred reading there. Page-aware texts are in `.cache/text-cn/ziwei/`; page numbers cited here are PDF pages of those files.
