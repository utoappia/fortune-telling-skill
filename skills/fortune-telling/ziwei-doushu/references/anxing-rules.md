# 紫微斗數 安星法: building the chart, step by step

**Use this file when** you build a 紫微斗數 chart by hand, check or debug the engine's `ziwei` output, explain to a user why a star sits in a given palace, or decide which school's convention a chart follows.
**Default school:** 中州派 as published by 王亭之 (《安星法及推斷實例》, 《中州派紫微斗數初級講義》). It is the only complete placement system in the library, and this file checks it against two printed charts (§14). Where 《紫微斗數全書》 or the 飛星/四化 schools (梁若瑜, 河洛, 欽天, 第一本書) differ, the difference appears in a **VARIANT** table.

**Contents**
1. Index conventions for implementers
2. Inputs: calendar, year and month boundary, 閏月, clock corrections (DST, Taiwan/Tokyo time), 時辰 and 早子/晚子, twins and back-checks
3. 命宮, 身宮, the 12 palaces, 宮干 (五虎遁), 來因宮 and 元神位
4. 五行局 (納音)
5. 紫微, 天府 and the 14 主星
6. 六吉, 六煞, 祿存, 天馬 (year-stem, month and hour stars)
7. 四化, with every school variant
8. 雜曜 (minor stars)
9. The 12-god cycles: 博士, 長生, 歲前, 將前
10. 命主 and 身主
11. Brightness (廟旺利陷): 中州 table, 全書 lists, the 全書 7-level grid (= software grid)
12. Time cycles: 大限, 童限, 小限, 流年, 斗君/流月, 流日, 流時 and moving stars (流曜)
13. Variant summary: switches an engine should expose; 天盤/地盤/人盤 recasting
14. Worked examples with every star placed (checked against printed charts)
15. Pitfalls and checks for verifying an engine
16. Sources

---

## 1. Index conventions

- **Branch index** `b`: 子0 丑1 寅2 卯3 辰4 巳5 午6 未7 申8 酉9 戌10 亥11. All arithmetic is mod 12.
  **順 (forward)** means +1: 子→丑→寅…, which runs counter-clockwise on the printed square chart, where 寅 sits bottom-left. **逆 (backward)** means −1.
- **Stem index** `s`: 甲0 乙1 丙2 丁3 戊4 己5 庚6 辛7 壬8 癸9. Even stems are 陽 and odd stems are 陰.
- `y` is the birth-year branch index. `m` is the lunar month (1–12, after the 閏月 rule). `d` is the lunar day (1–30). `h` is the hour-branch index (子時=0 … 亥時=11).
- `Z` is the 紫微 position, `F` the 天府 position, `L` the 祿存 position, `M` the 命宮 and `S` the 身宮.
- "陽男陰女" means a 陽-stem year with a male native, or a 陰-stem year with a female native. Several sequences run 順 for 陽男陰女 and 逆 for 陰男陽女.

---

## 2. Inputs

### 2.1 Calendar basis
- 紫微斗數 uses the **lunar (夏曆/農曆) month and day**, not the solar-term months of 子平. A person born in lunar 正月 counts as 正月 whether or not 立春 has passed (王亭之 安星法; 陸斌兆 講義).
- **Year stem and branch.** The default follows the lunar year, so the year changes at 正月初一 (王亭之 安星法: "以夏曆來直接推算便可").
  - **VARIANT:** some modern software changes the year at **立春** to match 八字. No book in this library teaches that for 斗數. Flag it whenever a birth falls between 立春 and 正月初一.
- **VARIANT (month by solar term, 透派):** the "透派紫微大法" takes the birth month from the 月支, so the month changes at the 節. A child born on lunar 二月初三 before 驚蛰 is cast as 正月 (寅月). This moves 命宮, 身宮 and every month star. 王亭之 reports the school and rejects it. He reads the verse "不依五星要過節，只論年月日時生" as "do not follow the 五星 school's habit of waiting for the 節" (王亭之談). 第一本書 agrees: "以農曆為基準，不論節氣" (第一本書). Use this variant only to explain why another chart differs.
- Gender and 陰陽 come from the **year stem**: 甲丙戊庚壬 are 陽 and 乙丁己辛癸 are 陰, giving 陽男, 陰男, 陽女 or 陰女 (王亭之 安星法).

### 2.2 閏月 (leap month)

| School / source | Rule |
|---|---|
| **中州 / 王亭之 (DEFAULT)** | Split the leap month. Days 1–15 (through 15日亥時) count as the preceding month; from 16日子時 to month-end count as the following month. Day and hour are unchanged. Example: 閏三月初十 → 三月; 閏三月二十 → 四月 (王亭之 安星法, 初級) |
| 全書 (all editions) | The whole 閏月 counts as the **next** month ("閏月正月生者，要在二月內起安身命") (全書) |
| 陸斌兆 講義 | **Natal:** the next month, because the named month has already passed. **流年/流月:** a leap month is split at the 15th, citing "閏月斗指兩辰之間". So his split applies only to annual reading. 王亭之's note in the same book contrasts this with his own split rule for the natal chart (陸斌兆 講義 p.32, 王亭之注) |
| 第一本書 (許銓仁, 飛星) | Split at the 15th, like 中州: born before the 15th → this month, after → next month. The reason given is that a leap month has no 中氣 (第一本書 p.23) |
| 天紀 案例 notes (倪海廈) | The next month (案例 p.6) |
| "Treat as the same month" | Seen in some software. **紫雲 tests it** (next row). No book makes it the rule. |
| 紫雲 (論命) | Casts **both** the split chart and the same-month chart, then keeps whichever fits past events. He used the split rule at first, but it kept failing for births after the 16th. Worked case: a woman born 1957 丁酉, 閏八月 2x日, 子時. The split chart (九月) puts 命 at 戌 (紫微破軍), with a 壬子 decade of 武曲化忌 plus 廉貞 (財與囚仇) and 忌煞 on its 田宅. The same-month chart (八月) puts 命 at 酉 (天機巨門). Only the same-month chart explains her four property purchases in 1985–88. He states no rule; he asks for many more cases (紫雲 論命 pp.23–32) |

王亭之 advises casting both candidate charts for a 閏月 birth and checking each against life events (陸斌兆 講義, 王亭之注). 紫雲 does the same in practice. Do this for any birth from the 16th onward. Test the candidates against fixed past events (purchases, marriage, job changes) rather than appearance or personality, which 紫雲 calls too open to opinion.
For **流月** in a year that has a leap month, 中州 again splits the leap month at the 15th (王亭之 安星法; 陸斌兆 agrees). §12.5 covers 流日 in that case.

### 2.3 時辰, clock correction and 早子/晚子
- **Clock correction (中州).** First remove daylight-saving time; the book prints the Hong Kong DST table for 1941–1979. Then correct by longitude at 15° per hour (4 min per degree). The book states its reference as 洛陽 time, about 35 minutes from Shanghai on the same standard time. Births near a 時辰 boundary are the usual source of wrong charts (王亭之 安星法).
  - Whether to use local mean time, true solar time (真太陽時) or 洛陽 time is not fully pinned down in the text. Expose this as a setting.
- **The books disagree on longitude correction:**

| Source | Time basis |
|---|---|
| **中州 / 王亭之 (DEFAULT)** | Remove DST, then correct by longitude (above) |
| 第一本書 (許銓仁, 飛星) | **Local clock time at the birthplace**, explicitly "not corrected by longitude" ("絕非以經緯的地理時間落差處理"). In his words, the 出世落土時 is the local time (第一本書 p.20) |
| 劉振羽 關係 (modern) | Births abroad use the local **true solar time** of the birthplace, with no conversion to Chinese time (劉振羽 關係 p.11) |

- **Taiwan clock history (紫雲 論命 pp.35–56).** Before any longitude step, convert the recorded clock time to the standard time it was meant to show. 紫雲 prints this table (from 吳情《紫微斗數精解速成》, with his own correction):

| Period (民國 = Gregorian) | Clock in Taiwan |
|---|---|
| 26-10-01 to 34-09-30 (1937-10-01 to 1945-09-30) | **Tokyo time, +1 h** (Japanese era). His prose says "陰曆十月一日" for the start, but the table heading says 陽曆; prefer the table, flagged |
| 34–40年 (1945/46–1951) | DST 1 May–30 Sep. The table prints "34年" twice; read the second row as 1945 or 1946 |
| 41年 (1952) | DST 1 Mar–31 Oct |
| 42–43年 (1953–54) | DST 1 Apr–31 Oct |
| 44–48年 (1955–59) | DST 1 Apr–30 Sep |
| 49–50年 (1960–61) | DST 1 Jun–31 Oct |
| 63年 (1974) | DST 1 Apr–31 Oct. His note implies DST also ran in 1975 |
| 68年 (1979) | DST 1 Jul–30 Sep. 紫雲's correction: the table had said DST had ended for good |

  紫雲 adds that the mainland also used wartime and pre-1949 DST, and that he could not pin its dates down.
  - **Engine:** with `--tz Asia/Taipei` the IANA time zone data already applies Tokyo time (UTC+9) from 1937-10-01 and
    the DST years above; `input.tzOffsetMinutes` shows the offset used. It differs from 紫雲's table only at a few
    edges: Tokyo time ends on 1945-09-21 (table: 09-30), 1946 DST starts on 15 May (table: 1 May), and 1960–61 DST
    ends on 30 Sep (table: 31 Oct). For a birth in those windows, cast both charts.
  - Worked case ("一張錯了三十年的命盤"): a man born 1950, lunar 八月十八 just after 23:00, was read for thirty years as a 19日 子時 chart. That day (陽曆 30 Sep) was the last day of DST, so the true time was about 22:30: 亥時 of the 18th (紫雲 論命 pp.33–40).
  - Other intake errors 紫雲 met: 04:00 copied down as 16:00 (寅 vs 申), and village births timed loosely by a midwife. Ask how the time was recorded.
- **Other intake conventions (劉振羽 關係 p.11):** for a caesarean birth, use the time of the **first cry**. If the time is uncertain near a boundary, cast both adjacent 時辰 and decide during the reading.
- **Hour table (中州):** 早子 00:00–01:00, 丑 01–03, 寅 03–05 … 亥 21–23, 夜子 23:00–24:00.

| School | 23:00–24:00 (晚子/夜子) | 00:00–01:00 (早子) |
|---|---|---|
| **中州 / 王亭之 (DEFAULT)** | 子時 of the **same** date. The day changes at 00:00. The author says this boundary is still disputed but his experience favours it (王亭之 安星法) | 子時 of that date |
| 全書 "論人生時要審的確" | Supports a change at midnight. 子時 and 亥時 are the hardest hours to fix. The early part of 子時 belongs to the night before, the later part to the new day. In bad weather, check the time with a 羅經 (全書 p.104 §19) | (later part = new day) |
| 第一本書 (飛星) | Same date: "廿三至廿四時生人，生日是今日，非以翌日計算" (第一本書 p.23) | new date |
| 天紀 案例 notes (倪海廈) | 晚子 stays on the previous (current) date (案例 p.6) | 早子: 子時 of the new date |
| 飛星 teacher in 學習筆記 | Counts as 子時 of the **next** date for 斗數, while 八字 keeps 晚子 on the current date. Worked case: 13日 23:xx is read as 14日子時 (學習筆記) | 子時 |

So four sources (中州, 全書, 第一本書, 天紀) keep 23:00–24:00 on the same date. Only 學習筆記 moves it to the next day.
Engine note: under the default, 23:30 and 00:30 on the same lunar date give the same chart. Under the next-day rule, 23:30 moves to the next day, which shifts 紫微 and every day-based star.
- **全書 "論人生時安命吉凶" (p.104 §18), low weight:** a 陽 hour (寅午戌申子辰) with 命 in a 陽 branch, or a 陰 hour with 命 in a 陰 branch, is favourable; a mismatch means "少遂" (less smooth). This is a reading remark, not a construction rule.

To settle an uncertain or boundary hour after these clock corrections, follow `rectification.md`.

### 2.4 Special cases: twins and back-checks
- **Twins (紫雲 school, 紫雲 論兄弟 pp.85–87):** the first-born is the elder and uses the 命宮. The younger uses the chart's **兄弟宮 as 命宮**, a rule 紫雲 had from his teacher 何茂松 and has applied for decades. He tested and rejects two other conventions: younger = 身宮 (breaks when 命身同宮) and younger = 遷移宮. Twins born in different 時辰 simply have different charts. His twin nephews were born about an hour apart, one with a 殺破狼 命 and the other with 機月同梁; one became outgoing and the other quiet. He gives no rule for triplets. In his twin-sisters case the younger's **first 大限 is the 兄弟 palace** (辰, where the elder's is the 命宮 at 巳), and he reads their childhood health from it with both parents' birth years added (p.88); the text does not spell out the later decades. Present this as a school convention, not a fixed law. The engine casts the elder's chart by default; `--twin younger` relabels the palaces from the 兄弟宮 and starts the 大限 there (same direction and 局 number, stars unchanged; the `twin` field says so). Later decades are the engine's extrapolation of the first.
- **Back-calculation check (學習筆記 p.13):** from 紫微's branch and the 局 you can list the lunar days that produce it. Example: 火六局 with 紫微 at 巳 → day 10, 24 or 29, which matches §5.1. Use it to test engine output, or to recover a birth day for a user who has only a printed chart.

---

Twins and other shared-chart cases are also covered as a rectification check in `rectification.md` §3.

## 3. 命宮, 身宮, palaces, 宮干

### 3.1 命宮 and 身宮 (口訣 "斗柄建寅起正月…逆回安命順安身")
- Start at 寅 as 正月 and count forward to the birth month. Call that palace P = 2 + (m−1).
- From P, count the hour **逆** to get 命宮: **M = (2 + (m−1) − h) mod 12**.
- From P, count the hour **順** to get 身宮: **S = (2 + (m−1) + h) mod 12**.
- Example (王亭之): 三月巳時 → P = 辰; M = 亥; S = 酉.
- **Consequence:** 身宮 always falls in one of six palaces, decided by the hour alone:

| Hour | 子/午 | 丑/未 | 寅/申 | 卯/酉 | 辰/戌 | 巳/亥 |
|---|---|---|---|---|---|---|
| 身宮 falls in | 命宮 (命身同宮) | 福德 | 官祿 | 遷移 | 財帛 | 夫妻 |

### 3.2 The 12 palaces
From 命宮 the palaces run **逆** (−1 each step) for men and women alike (全書: "男女俱從逆轉，切忌莫順去"):
命宮 → 兄弟 → 夫妻 → 子女 → 財帛 → 疾厄 → 遷移 → 交友(奴僕) → 官祿(事業) → 田宅 → 福德 → 父母.
Palace k (命=0 … 父母=11) sits at **(M − k) mod 12**.

### 3.3 宮干 by 五虎遁 (from the year stem)
The 寅 palace takes its stem from the year stem; the other palaces then follow forward from 寅. 子 and 丑 come last, so they repeat the stems of 寅 and 卯.

| Year stem | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 | 子 | 丑 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 甲/己 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 | 甲 | 乙 | 丙 | 丁 |
| 乙/庚 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 | 甲 | 乙 | 丙 | 丁 | 戊 | 己 |
| 丙/辛 | 庚 | 辛 | 壬 | 癸 | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 |
| 丁/壬 | 壬 | 癸 | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 |
| 戊/癸 | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 | 甲 | 乙 |

Formula: stem(寅) = (2·(s mod 5) + 2) mod 10, and stem(b) = (stem(寅) + ((b − 2) mod 12)) mod 10 (王亭之 安星法; 全書 "起五行寅例").
The 飛星 schools need 宮干 for 宮干四化 (飛化/自化). They also use **來因宮**, the palace whose 宮干 equals the year stem, and exclude 子/丑 when the stem repeats there (欽天 雲中清: "子丑位不做來因宮"). This gives a fixed result: 甲→戌, 乙→酉, 丙→申, 丁→未, 戊→午, 己→巳, 庚→辰, 辛→卯 (not 丑), 壬→寅 (not 子), 癸→亥 (河洛 止觀錄 confirms 乙→酉).
- **元神位 / 元神宮 (北派):** the palace on the native's **birth-year branch**. It is the 生肖 position, which Daoists call the 元辰宮; 欽天 also calls it the 太歲宮. A 丑-year native's 元神 is the 丑 palace, whatever its palace name. Both 河洛 and 欽天 define it this way (止觀錄 p.102; 欽天 雲中清 p.52), and 學習筆記 applies it ("丑年生人，元神宮在官祿", p.15). It is a pure lookup; the engine always outputs it as `yuanShen` (branch and palace name). 止觀錄 adds that for 壬子- and 辛丑-year natives the excluded 子/丑 palace is still the 元神位, so it must be read alongside the 寅/卯 來因宮 (p.92). Reading rules are in `sihua-schools.md` §6.4.

---

## 4. 五行局
Take the 納音 element of the 命宮 干支: 水 gives 水二局, 木 木三局, 金 金四局, 土 土五局 and 火 火六局. The 局 number is used both to place 紫微 and as the starting age of the first 大限.

**Table by 命宮 stem (王亭之 安星法):**

| 命宮干 \ 命宮支 | 子丑 | 寅卯 | 辰巳 | 午未 | 申酉 | 戌亥 |
|---|---|---|---|---|---|---|
| 甲乙 | 金4 | 水2 | 火6 | 金4 | 水2 | 火6 |
| 丙丁 | 水2 | 火6 | 土5 | 水2 | 火6 | 土5 |
| 戊己 | 火6 | 土5 | 木3 | 火6 | 土5 | 木3 |
| 庚辛 | 土5 | 木3 | 金4 | 土5 | 木3 | 金4 |
| 壬癸 | 木3 | 金4 | 水2 | 木3 | 金4 | 水2 |

**Equivalent table by year stem (全書 §9 "定金木水火土局"):** this table has been recomputed by script from 五虎遁 and 納音 and matches 全書.

| 年干 \ 命宮支 | 子丑 | 寅卯 | 辰巳 | 午未 | 申酉 | 戌亥 |
|---|---|---|---|---|---|---|
| 甲己 | 水2 | 火6 | 木3 | 土5 | 金4 | 火6 |
| 乙庚 | 火6 | 土5 | 金4 | 木3 | 水2 | 土5 |
| 丙辛 | 土5 | 木3 | 水2 | 金4 | 火6 | 木3 |
| 丁壬 | 木3 | 金4 | 火6 | 水2 | 土5 | 金4 |
| 戊癸 | 金4 | 水2 | 土5 | 火6 | 木3 | 水2 |

Mnemonic for 納音 (中州): 甲乙錦江烟, 丙丁沒谷田, 戊己營堤柳, 庚辛掛杖錢, 壬癸林鐘滿. The radicals of each three-character phrase give the elements for the branch pairs 子丑/寅卯/辰巳 and again for 午未/申酉/戌亥.
Example: 丙申 → 沒谷田 → 水火土 → 申酉 is the second pair → 火 → 火六局.

---

## 5. 紫微, 天府, the 14 主星

### 5.1 紫微 position (algorithm)
Given 局 n and lunar day d:
1. Find the smallest x ≥ 0 such that (d + x) is divisible by n. Let q = (d + x) / n.
2. Start at 寅 and count q steps forward, with 寅 as step 1. The base is (2 + q − 1).
3. If x is **odd**, move back x palaces. If x is even (including 0), move forward x palaces.
4. Z = result mod 12.

This "borrow" method has been checked by script against all 150 cells of the printed table below, with no mismatch. 王亭之's 掌訣 ("六五四三二，酉午亥辰丑；局數除日數，商數宮前走；若見數無餘，便要起虎口；日數小於局，徑直宮中守") is a remainder-based mental shortcut. His three worked examples agree with the table: 木三局 22日 → 亥; 土五局 20日 → 巳; 火六局 初三 → 亥 (王亭之 安星法).

**紫微 table (王亭之 安星便檢表; matches the algorithm):**

| 局 \ 日 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 水2 | 丑 | 寅 | 寅 | 卯 | 卯 | 辰 | 辰 | 巳 | 巳 | 午 | 午 | 未 | 未 | 申 | 申 |
| 木3 | 辰 | 丑 | 寅 | 巳 | 寅 | 卯 | 午 | 卯 | 辰 | 未 | 辰 | 巳 | 申 | 巳 | 午 |
| 金4 | 亥 | 辰 | 丑 | 寅 | 子 | 巳 | 寅 | 卯 | 丑 | 午 | 卯 | 辰 | 寅 | 未 | 辰 |
| 土5 | 午 | 亥 | 辰 | 丑 | 寅 | 未 | 子 | 巳 | 寅 | 卯 | 申 | 丑 | 午 | 卯 | 辰 |
| 火6 | 酉 | 午 | 亥 | 辰 | 丑 | 寅 | 戌 | 未 | 子 | 巳 | 寅 | 卯 | 亥 | 申 | 丑 |

| 局 \ 日 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 水2 | 酉 | 酉 | 戌 | 戌 | 亥 | 亥 | 子 | 子 | 丑 | 丑 | 寅 | 寅 | 卯 | 卯 | 辰 |
| 木3 | 酉 | 午 | 未 | 戌 | 未 | 申 | 亥 | 申 | 酉 | 子 | 酉 | 戌 | 丑 | 戌 | 亥 |
| 金4 | 巳 | 卯 | 申 | 巳 | 午 | 辰 | 酉 | 午 | 未 | 巳 | 戌 | 未 | 申 | 午 | 亥 |
| 土5 | 酉 | 寅 | 未 | 辰 | 巳 | 戌 | 卯 | 申 | 巳 | 午 | 亥 | 辰 | 酉 | 午 | 未 |
| 火6 | 午 | 卯 | 辰 | 子 | 酉 | 寅 | 未 | 辰 | 巳 | 丑 | 戌 | 卯 | 申 | 巳 | 午 |

(全書 also prints per-局 verse charts for 紫微. Their OCR is badly scrambled, so they were not used for checking.)

### 5.2 天府
天府 is the mirror of 紫微 across the 寅–申 axis: **F = (4 − Z) mod 12**. The two stars share a palace only at 寅 and 申, and 丑 pairs with 卯 (全書 "天府惟寅申二宮紫府同宮"; 王亭之 "唯有寅申同一位，其餘丑卯互安星").

| 紫微 | 子 | 丑 | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 天府 | 辰 | 卯 | 寅 | 丑 | 子 | 亥 | 戌 | 酉 | 申 | 未 | 午 | 巳 |

### 5.3 The two series (口訣 "紫微逆去宿天機，隔一太陽武曲移，天同隔二廉貞位…")

| 紫微 series (backward) | Offset from Z | 天府 series (forward) | Offset from F |
|---|---|---|---|
| 紫微 | 0 | 天府 | 0 |
| 天機 | −1 | 太陰 | +1 |
| (skip one) | | 貪狼 | +2 |
| 太陽 | −3 | 巨門 | +3 |
| 武曲 | −4 | 天相 | +4 |
| 天同 | −5 | 天梁 | +5 |
| (skip two) | | 七殺 | +6 |
| 廉貞 | −8 | (skip three) | |
| | | 破軍 | +10 |

Sources: 全書 "安南北斗諸星訣"; 王亭之 安星法 tables 7 and 9, which match these offsets cell by cell.

---

## 6. 六吉, 六煞, 祿存, 天馬

### 6.1 Month stars
| Star | Rule | Formula |
|---|---|---|
| 左輔 | 辰 = 正月, then 順 | (4 + m − 1) |
| 右弼 | 戌 = 正月, then 逆 | (10 − (m − 1)) |

Source: 全書 and 王亭之 agree.

### 6.2 Hour stars
| Star | Rule | Formula |
|---|---|---|
| 文昌 | 戌 = 子時, then 逆 | (10 − h) |
| 文曲 | 辰 = 子時, then 順 | (4 + h) |
| 地劫 | 亥 = 子時, then 順 | (11 + h) |
| 地空 | 亥 = 子時, then 逆 | (11 − h) |

Sources: 全書 and 王亭之. **Naming trap:** 全書 calls the hour-based empty star **天空** ("亥上起子順安劫，逆回便是天空鄉"). In 中州, 天空 is a *separate* year-branch star (§8), and the hour star is **地空**. When reading 全書 verses about 天空, treat them as 地空.

### 6.3 Year-stem stars: 祿存, 擎羊, 陀羅, 天魁, 天鉞
| 年干 | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 |
|---|---|---|---|---|---|---|---|---|---|---|
| 祿存 | 寅 | 卯 | 巳 | 午 | 巳 | 午 | 申 | 酉 | 亥 | 子 |
| 擎羊 (祿+1) | 卯 | 辰 | 午 | 未 | 午 | 未 | 酉 | 戌 | 子 | 丑 |
| 陀羅 (祿−1) | 丑 | 寅 | 辰 | 巳 | 辰 | 巳 | 未 | 申 | 戌 | 亥 |
| 天魁 | 丑 | 子 | 亥 | 亥 | 丑 | 子 | 丑 | 午 | 卯 | 卯 |
| 天鉞 | 未 | 申 | 酉 | 酉 | 未 | 申 | 未 | 寅 | 巳 | 巳 |

祿存 never falls in 辰戌丑未. 擎羊 always sits just ahead of 祿存 and 陀羅 just behind it, for both genders (全書, 王亭之).

**VARIANT: 魁鉞**
| Source | 庚 | 辛 |
|---|---|---|
| 中州 / 王亭之 (DEFAULT): "甲戊庚牛羊…六辛逢馬虎" | 魁丑, 鉞未 | 魁午, 鉞寅 |
| 全書 陳希夷本 and 573本: "六辛逢馬虎" | 丑/未 | 魁午, 鉞寅 |
| 全書 原本 and 必讀本: "六辛逢**虎馬**" | 丑/未 | **魁寅, 鉞午** (the order is reversed) |
| Some lineages use "庚辛逢馬虎", borrowed from the 八字 天乙貴人 verse | **寅/午** | 寅/午 |

The "庚辛逢馬虎" variant does not appear in any 斗數 text in this library, so treat it as unverified. When 魁 and 鉞 swap, only their roles change (魁 is the 陽 "day" noble, 鉞 the 陰 "night" noble); the set of palaces they occupy is unchanged.

### 6.4 火星 and 鈴星 (year-branch group, then count the hour 順)
Start palace for 子時, then count forward to the birth hour:

| Year branch group | 火星 子時 start | 鈴星 子時 start |
|---|---|---|
| 申子辰 | 寅 | 戌 |
| 寅午戌 | 丑 | 卯 |
| 巳酉丑 | 卯 | 戌 |
| 亥卯未 | 酉 | 戌 |

Example (王亭之): 壬辰年卯時 → 火星 寅+3 = 巳; 鈴星 戌+3 = 丑.

**VARIANTS: 火鈴**
- **Start for 寅午戌 火星:** 丑 in 中州, 全書原本 and 全書必讀本. It is **午** ("寅午戌人午卯方") in 全書陳希夷本 and 573本. The two 全書 families disagree, and 中州 sides with 丑.
- **Direction:** every source in this library counts **順 for everyone**. Some modern lineages run 陰男陽女 逆. That variant is not attested here, so flag it as unverified if the engine offers it.

### 6.5 天馬
| Year branch group | 申子辰 | 寅午戌 | 巳酉丑 | 亥卯未 |
|---|---|---|---|---|
| 天馬 | 寅 | 申 | 亥 | 巳 |

天馬 sits in the palace that clashes with the 長生 position of the year's 三合 group (全書, 王亭之). It only ever falls in 寅申巳亥.
- **VARIANT (year vs month):** the natal 天馬 is by **birth-year branch** in both 全書 and 中州. 中州 also has 流馬, placed by the 流年 branch for annual readings, and refers to a 月馬 for monthly readings (王亭之 初級, 深造上). Placing the *natal* 天馬 by birth month is reported in other lineages but **not found in this library**.

---

## 7. 四化

### 7.1 DEFAULT (中州 / 王亭之)
Mnemonic: 甲廉破武陽, 乙機梁紫陰, 丙同機昌廉, 丁陰同機巨, **戊貪陰陽機**, 己武貪梁曲, **庚陽武府同**, 辛巨陽曲昌, **壬梁紫府武**, 癸破巨陰貪.

| 干 | 化祿 | 化權 | 化科 | 化忌 |
|---|---|---|---|---|
| 甲 | 廉貞 | 破軍 | 武曲 | 太陽 |
| 乙 | 天機 | 天梁 | 紫微 | 太陰 |
| 丙 | 天同 | 天機 | 文昌 | 廉貞 |
| 丁 | 太陰 | 天同 | 天機 | 巨門 |
| 戊 | 貪狼 | 太陰 | **太陽** | 天機 |
| 己 | 武曲 | 貪狼 | 天梁 | 文曲 |
| 庚 | 太陽 | 武曲 | **天府** | **天同** |
| 辛 | 巨門 | 太陽 | 文曲 | 文昌 |
| 壬 | 天梁 | 紫微 | **天府** | 武曲 |
| 癸 | 破軍 | 巨門 | 太陰 | 貪狼 |

This table is confirmed in 王亭之 安星法 (verse and table 15) and 王亭之 初級. It is also used in worked cases: one 戊-year chart has 天機化忌 together with 太陽化科, and 陳公博's 壬-year chart has 天府化科, 紫微化權 and 武曲化忌.

### 7.2 VARIANTS: the contested stems (戊, 庚, 壬)
| 干 | 中州 / 王亭之 | 全書 陳希夷本, 573本 | 全書 原本, 必讀本, docx (578) | 飛星/四化 schools (梁若瑜, 第一本書, 河洛, 欽天, 學習筆記) |
|---|---|---|---|---|
| 戊 科 | **太陽** | 右弼 ("戊貪月弼機") | 右弼 | **右弼** |
| 庚 科 / 忌 | **天府 / 天同** | **天同 / 太陰** ("庚日武同陰") | **太陰 / 天同** ("庚日武陰同") | **太陰 / 天同** |
| 壬 科 | **天府** | 天府 ("壬梁紫府武") | 天府 | **左輔** ("梁紫左武") |

The other seven stems are identical in every source.

- 劉金府 discusses the 庚 controversy at length. He concludes that 太陰化科 under 庚 is correct and calls "陽武同陰" a copying error (劉金府 pp.232–234).
- Inside 全書 itself, the §31 太歲/小限 year tables repeatedly list 天同 as troublesome for 庚-born natives ("天同庚生人不宜", "天同丁庚生人多災") and 太陰 as favourable for 庚壬. This is indirect support for the 武**陰同** reading (天同忌) over 陳本's 武**同陰**; it is an inference, so state it as such. Edition detail is in `sihua-schools.md` §3.
- The 飛星 schools rely on 太陰 being 化科 under both 庚 and 癸. For example, 學習筆記 reads 庚 太陰科 as "血光" and 癸 太陰科 as "桃花", and 河洛 says the same. That interpretation only works under their table.
- A 庚 = 陽武同相 version (天同科, 天相忌) circulates in some modern lineages. **None of these books contains it**, so treat it as unverified.
- **Practical rule:** the modern "common table" (戊右弼科, 庚陽武陰同, 壬梁紫左武) is what most software and every 飛星 book here use. 中州 differs on four cells. Always state which table a reading uses. In a 飛星 reading, never mix in 中州's 戊/庚/壬 values.

### 7.3 Where 四化 apply
- **Natal (生年四化):** from the birth-year stem.
- **大限:** 中州 uses the **大限宮's 宮干** (from §3.3) for that decade's 四化 and moving stars (王亭之 安星法 推斷法).
- **流年:** 中州 uses the **流年 stem**, not the 宮干 of the 流年 palace ("流曜則仍依年干起，不用宮干").
- **流月, 流日, 流時:** use the 干支 of that month, day or hour from the calendar. Example (王亭之): in 乙丑 year, month 3 is 庚辰, so that month's 四化 are 庚's.
- **飛星 schools** also fly 四化 from *every* palace's 宮干 (宮干四化, 自化 and 來因宮). This is a reading technique built on top of the same chart; it does not change where any star is placed.

---

## 8. 雜曜 (minor stars), DEFAULT 中州

### 8.1 Year-stem minor stars
| 年干 | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 |
|---|---|---|---|---|---|---|---|---|---|---|
| 天官 | 未 | 辰 | 巳 | 寅 | 卯 | 酉 | 亥 | 酉 | 戌 | 午 |
| 天福 | 酉 | 申 | 子 | 亥 | 卯 | 寅 | 午 | 巳 | 午 | 巳 |
| 天廚 | 巳 | 午 | 子 | 巳 | 午 | 申 | 寅 | 午 | 酉 | 亥 |
| 截空 (陽宮 / 陰宮) | 申/酉 | 午/未 | 辰/巳 | 寅/卯 | 子/丑 | 申/酉 | 午/未 | 辰/巳 | 寅/卯 | 子/丑 |

- Mnemonic for 天官/天福: 甲喜羊雞, 乙龍猴, 丙年蛇鼠, 丁虎擒豬, 戊玉兔, 己雞…與虎, 庚豬馬, 辛雞蛇, 壬犬馬, 癸馬蛇. The first animal is 天官, the second 天福.
- 天廚 is noted as a 中州 transmission. 全書 has no 天官, 天福 or 天廚 placement rule.
- **截空 (截路空亡)** covers two palaces: 甲己 申酉, 乙庚 午未, 丙辛 辰巳, 丁壬 寅卯, 戊癸 子丑. 全書 and 中州 agree. In a 陽-stem year the 陽 palace is **正空** (strong) and the 陰 palace 傍空 (weak); in a 陰-stem year it is the reverse. 中州 counts only 正空 in readings (深造上).
- **旬空:** take the decade (旬) of the birth-year 干支 and void the two branches that follow 癸. Formula: 旬首 = (y − s) mod 12, voids = 旬首 + 10 and 旬首 + 11. Example: 戊午 → 甲寅旬 → 子丑. 正空 and 傍空 work as for 截空 (王亭之; 全書 "甲子旬中空戌亥…").

### 8.2 Year-branch minor stars
| Star | Rule | Formula / table |
|---|---|---|
| 天空 (中州) | One palace ahead of the year branch ("駕前一位") | y + 1 |
| 天哭 | 午 = 子年, then 逆 | 6 − y |
| 天虛 | 午 = 子年, then 順 | 6 + y |
| 龍池 | 辰 = 子年, then 順 | 4 + y |
| 鳳閣 | 戌 = 子年, then 逆 | 10 − y |
| 紅鸞 | 卯 = 子年, then 逆 | 3 − y |
| 天喜 | Opposite 紅鸞 | 9 − y |
| 孤辰 / 寡宿 | 寅卯辰 → 巳/丑; 巳午未 → 申/辰; 申酉戌 → 亥/未; 亥子丑 → 寅/戌 | Grouped by 方 (seasonal direction) |
| 蜚廉 | 子申 丑酉 寅戌 卯巳 辰午 巳未 午寅 未卯 申辰 酉亥 戌子 亥丑 | — |
| 破碎 | 子午卯酉 → 巳; 寅申巳亥 → 酉; 辰戌丑未 → 丑 | — |
| 華蓋 | 申子辰 → 辰; 寅午戌 → 戌; 巳酉丑 → 丑; 亥卯未 → 未 | The 三合 墓庫 |
| 咸池 | 申子辰 → 酉; 寅午戌 → 卯; 巳酉丑 → 午; 亥卯未 → 子 | The 三合 沐浴 |
| 劫煞 | 申子辰 → 巳; 寅午戌 → 亥; 巳酉丑 → 寅; 亥卯未 → 申 | The 三合 絕 position; one ahead of 華蓋 is a shortcut |
| 大耗 (年支) | Take the opposite branch, then step +1 for a 陽 branch or −1 for a 陰 branch | 子未 丑午 寅酉 卯申 辰亥 巳戌 午丑 未子 申卯 酉寅 戌巳 亥辰 |
| 年解 (生年解神) | 戌 = 子年, then 逆 | 10 − y |
| 天德 (中州) | 酉 = 子年, then 順 | 9 + y |
| 月德 (中州) | 巳 = 子年, then 順 | 5 + y |
| 龍德 (中州) | 未 = 子年, then 順 | 7 + y |
| 天才 | 命宮 = 子年, then 順 | M + y |
| 天壽 | 身宮 = 子年, then 順 | S + y |

These follow 王亭之's verses and tables. Where 全書 covers the same star, it agrees, except as listed next.

**VARIANTS for 天德 and 月德:** 全書 counts 天德 from 酉 and 月德 **from 子**, both to the **流年 太歲** ("順數至流年太歲上"). That makes them annual stars. 中州 places them natally by birth-year branch, with 月德 starting from 巳. The 全書 月德 start at 子 appears in all four editions here; it may be a long-standing error, but that cannot be confirmed.

### 8.3 Month minor stars
| 月 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 天刑 (酉起正月順) | 酉 | 戌 | 亥 | 子 | 丑 | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 |
| 天姚 (丑起正月順) | 丑 | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 | 子 |
| 解神 (月解) | 申 | 申 | 戌 | 戌 | 子 | 子 | 寅 | 寅 | 辰 | 辰 | 午 | 午 |
| 天巫 | 巳 | 申 | 寅 | 亥 | 巳 | 申 | 寅 | 亥 | 巳 | 申 | 寅 | 亥 |
| 天月 | 戌 | 巳 | 辰 | 寅 | 未 | 卯 | 亥 | 未 | 寅 | 午 | 戌 | 寅 |
| 陰煞 | 寅 | 子 | 戌 | 申 | 午 | 辰 | 寅 | 子 | 戌 | 申 | 午 | 辰 |

- 解神 changes every two months. For each odd month, it sits opposite that month's 建 branch (正月 is 寅, opposite 申), and the following even month repeats it.
- 天月 mnemonic: 一犬二蛇三在龍，四虎五羊六兔宮，七豬八羊九在虎，十馬冬犬臘寅中.
- 天刑 and 天姚 match in 全書 and 中州.

### 8.4 Day minor stars (built on the month and hour stars)
| Star | Rule | Formula |
|---|---|---|
| 三台 | From 左輔, count 初一 順 to the birth day | 左輔 + (d − 1) |
| 八座 | From 右弼, count 初一 逆 to the birth day | 右弼 − (d − 1) |
| 恩光 | From 文昌, count 初一 順 to the birth day, then step back one | 文昌 + d − 2 |
| 天貴 | From 文曲, count the same way | 文曲 + d − 2 |

全書 and 中州 agree on 三台 and 八座. One OCR'd table in 安星法 wrongly prints 文昌 as the base for 天貴; the verse ("文曲順數至生日，退後一步天貴方") and the 便檢表 both give 文曲.

### 8.5 Hour minor stars
| Star | Rule | Formula |
|---|---|---|
| 台輔 | Two palaces ahead of 文曲; equivalently 午 = 子時, then 順 | 6 + h |
| 封誥 | Two palaces behind 文曲; equivalently 寅 = 子時, then 順 | 2 + h |

全書 and 中州 give the same positions.

### 8.6 Palace-based stars: 天傷 and 天使
- **DEFAULT (中州):** for 陽男陰女, 天傷 sits in **交友** (M + 5) and 天使 in **疾厄** (M + 7). For **陰男陽女 they swap**: 天傷 goes to 疾厄 and 天使 to 交友 (王亭之 安星法; restated in 深造上 p.117: "傷使必夾遷移宮。陽男陰女順行，安天傷於交友宮，天使於疾厄宮", with the reverse for 陰男陽女). Their readings (天傷 虛耗, 天使 災病; the 全書 傷使夾限 death-limit rule) are in `stars.md` §9 and `timing.md` §5.5. Both printed charts in §14 (陰男) confirm the swap.
- **VARIANT (全書):** 天傷 is always in 奴僕 and 天使 always in 疾厄, with no swap. Together they flank 遷移.
- **Engine:** `--school zhongzhou` applies the swap for 陰男陽女 exactly as 深造上 p.117 states it (re-checked); the default school keeps the 全書 fixed placement (= iztro).

---

## 9. The 12-god cycles

### 9.1 博士十二神 (natal, from 祿存)
Order: 博士, 力士, 青龍, 小耗, 將軍, 奏書, 飛廉(蜚廉), 喜神, 病符, 大耗, 伏兵, 官府.
Start with 博士 on 祿存 for both genders. Run **順 for 陽男陰女** and **逆 for 陰男陽女** (全書 and 中州 agree). 中州 uses this set chiefly for 小限 (深造上).

### 9.2 長生十二神 (from 局)
Order: 長生, 沐浴, 冠帶, 臨官, 帝旺, 衰, 病, 死, 墓, 絕, 胎, 養.
長生 starts at 申 for 水二局 and 土五局, 亥 for 木三局, 巳 for 金四局, and 寅 for 火六局.

| School | Direction |
|---|---|
| **中州 (DEFAULT)** | 順 for 陽男陰女, 逆 for 陰男陽女 |
| 全書 | "男命順數，女命逆數", which depends on **gender only** |

The two disagree for 陰男 and 陽女, so expose this as a setting.

### 9.3 歲前十二神 (from 太歲)
Order, counting 順 from the year branch: 歲建(太歲) +0, 晦氣 +1, 喪門 +2, 貫索 +3, 官符 +4, 小耗 +5, 歲破(大耗) +6, 龍德 +7, 白虎 +8, 天德 +9, 弔客 +10, 病符 +11.
- 中州 lists this set as **流年** stars keyed to the 流年 branch (王亭之 便檢表 18), and 深造上 says it is used for 小限 and 流年.
- 全書 gives the subset 喪門 (+2), 弔客 (−2), 白虎 (+8) and 官符 (+4), also keyed to the 流年 太歲.
- Many charting programs also print them natally from the birth-year branch. That is a display convention, not a different rule.

### 9.4 將前十二神
Order: 將星, 攀鞍, 歲驛, 息神, 華蓋, 劫煞, 災煞, 天煞, 指背, 咸池, 月煞, 亡神.
將星 sits on the 帝旺 of the year's 三合 (申子辰 → 子, 寅午戌 → 午, 巳酉丑 → 酉, 亥卯未 → 卯) and the rest follow 順. 中州 keys this set to the **流年** branch (便檢表 19).
華蓋, 劫煞 and 咸池 inside this set land in the same palaces as the year-branch stars in §8.2.

### 9.5 全書 飛天三殺 (annual)
奏書, 將軍 and 官符 fly into the 三合 group that follows the year's own group: 寅午戌 → 亥卯未, 申子辰 → 巳酉丑, 亥卯未 → 申子辰, 巳酉丑 → 寅午戌. 中州 does not use this rule.

---

## 10. 命主 and 身主
| Branch | 子 | 丑 | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 命主 | 貪狼 | 巨門 | 祿存 | 文曲 | 廉貞 | 武曲 | 破軍 | 武曲 | 廉貞 | 文曲 | 祿存 | 巨門 |
| 身主 | 火星 | 天相 | 天梁 | 天同 | 文昌 | 天機 | 火星 | 天相 | 天梁 | 天同 | 文昌 | 天機 |

- **VARIANT for 命主:** 中州 looks it up by the **birth-year branch**. 全書 looks it up by the **命宮 branch** ("午宮安命，尋破軍星").
- 身主 uses the birth-year branch in both systems.

---

## 11. Brightness (廟旺利陷)

### 11.1 Scales
- **全書** uses a 7-level grid: 廟, 旺, 得地, 利益, 平和, 不得地, 落陷. This is the source of the modern "廟旺得利平不陷".
- **中州** uses 廟, 旺, 平, 閑, 陷, plus 地 for 得地 (深造上: "通常用廟、旺、平、閑、陷來代表").
- **全書's own "閑宮" list (§5 "定十二宮星辰落閑", p.53)** is not a scale step. It names specific idle placements: 紫微 子辰亥; 貪狼 寅申; 天相 辰戌; 七殺 辰亥; 天梁 巳酉; 天機 巳; 破軍 巳申; 武曲 申. The 全書 verses "X落閑宮" (天機, 天同, 天梁, 七殺, 擎羊, 火鈴) refer to these. They do not line up with 中州's 閑 cells, so do not convert one into the other.
- 紫雲 notes that nobody has fully explained the logic behind brightness tables, and that some reformers reject them entirely (紫雲 看盤方法). Treat brightness as a modifier, never the verdict.

### 11.2 中州 table, 14 主星 (DEFAULT; transcribed from 王亭之 安星便檢表 22)
OCR confidence is moderate. The PDF text layer agrees wherever it is legible, but it drops some cells.

| 星 | 子 | 丑 | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 紫微 | 平 | 廟 | 廟 | 旺 | 陷? | 旺 | 廟 | 廟 | 旺 | 平 | 閑 | 旺 |
| 天機 | 廟 | 陷 | 旺 | 旺 | 廟 | 平 | 廟 | 陷 | 平 | 旺 | 廟 | 平 |
| 太陽 | 陷 | 陷 | 旺 | 廟 | 旺 | 旺 | 廟 | 平 | 閑 | 閑 | 陷 | 陷 |
| 武曲 | 旺 | 廟 | 閑 | 陷 | 廟 | 平 | 旺 | 廟 | 平 | 旺 | 廟 | 平 |
| 天同 | 旺 | 陷 | 閑 | 廟 | 平 | 廟 | 陷 | 陷 | 旺 | 平 | 平 | 廟 |
| 廉貞 | 平 | 旺 | 廟 | 閑 | 旺 | 陷 | 平 | 廟 | 廟 | 平 | 旺 | 陷 |
| 天府 | 廟 | 廟 | 廟 | 平 | 廟 | 平 | 旺 | 廟 | 平 | 陷 | 廟 | 旺 |
| 太陰 | 廟 | 廟 | 閑 | 陷 | 閑 | 陷 | 陷 | 平 | 平 | 旺 | 旺 | 廟 |
| 貪狼 | 旺 | 廟 | 平 | 地 | 廟 | 陷 | 旺 | 廟 | 平 | 平 | 廟 | 陷 |
| 巨門 | 旺 | 旺 | 廟 | 廟 | 平 | 平 | 旺 | 陷 | 廟 | 廟 | 旺 | 旺 |
| 天相 | 廟 | 廟 | 廟 | 陷 | 旺 | 平 | 旺 | 閑 | 廟 | 陷 | 閑 | 平 |
| 天梁 | 廟 | 旺 | 廟 | 廟 | 旺 | 陷 | 廟 | 旺 | 陷 | 地 | 旺 | 陷 |
| 七殺 | 旺 | 廟 | 廟 | 陷 | 旺 | 平 | 旺 | 旺 | 廟 | 閑 | 廟 | 平 |
| 破軍 | 廟 | 旺 | 陷 | 旺 | 旺 | 閑 | 廟 | 廟 | 陷 | 陷 | 旺 | 平 |

The 紫微 at 辰 cell reads 陷 in both text layers. That conflicts with 全書 ("紫微…無陷"), so it is probably an OCR or printing error; verify it against a clean scan.

**Auxiliaries (中州; "/" means the star cannot occupy that palace):**

| 星 | 子 | 丑 | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 左輔 | 旺 | 廟 | 廟 | 陷 | 廟 | 平 | 旺 | 廟 | 平 | 陷 | 廟 | 閑 |
| 右弼 | 廟 | 廟 | 旺 | 陷 | 廟 | 平 | 旺 | 廟 | 閑 | 陷 | 廟 | 平 |
| 文昌 | 旺 | 廟 | 陷 | 平 | 旺 | 廟 | 陷 | 平 | 旺 | 廟 | 陷 | 旺 |
| 文曲 | 廟 | 廟 | 平 | 旺 | 廟 | 廟 | 陷 | 旺 | 平 | 廟 | 陷 | 旺 |
| 擎羊 | 陷 | 廟 | / | 陷 | 廟 | / | 平 | 廟 | / | 陷 | 廟 | / |
| 陀羅 | / | 廟 | 陷 | / | 廟 | 陷 | / | 廟 | 陷 | / | 廟 | 陷 |
| 火星 | 平 | 旺 | 廟 | 平 | 閑 | 旺 | 廟 | 閑 | 陷 | 陷 | 廟 | 平 |
| 鈴星 | 陷 | 陷 | 廟 | 廟 | 旺 | 旺 | 廟 | 旺 | 旺 | 陷 | 廟 | 廟 |
| 地空 | 平 | 陷 | 陷 | 平 | 陷 | 廟 | 廟 | 平 | 廟 | 廟 | 陷 | 陷 |
| 地劫 | 陷 | 陷 | 平 | 平 | 陷 | 閑 | 廟 | 平 | 廟 | 平 | 平 | 旺 |
| 祿存 | 旺 | / | 廟 | 旺 | / | 廟 | 旺 | / | 廟 | 旺 | / | 廟 |
| 天馬 | / | / | 旺 | / | / | 平 | / | / | 旺 | / | / | 平 |

The table also gives 天魁 as 旺 in 子, 丑 and 亥 and 廟 in 卯 and 午, and 天鉞 as 旺 in 寅, 巳 and 未 and 廟 in 申 and 酉.

### 11.3 全書 per-star lists (VARIANT; 原本 edition, with 陳希夷本 differences)
| 星 | 廟 | 旺 | 得地 / 利 / 平 | 陷 |
|---|---|---|---|---|
| 紫微 | 丑未午 | 寅申卯酉巳亥 | 平: 子 | none |
| 天機 | 子午 (陳本 adds 辰戌) | 辰酉 | | 丑未 |
| 太陽 | 卯 (陳本 卯午) | 寅辰巳午 (陳本 寅辰巳) | | 子 (陳本 戌亥子丑) |
| 武曲 | 辰戌丑未 | 子午 | 平: 巳亥 | none |
| 天同 | 巳亥 (陳本 卯巳亥) | 子申 | | 午 (陳本 丑未酉午) |
| 廉貞 | 寅申 | | 利: 辰戌丑未 | 巳亥 |
| 天府 | 子丑未寅辰戌 (陳本 子丑寅未) | 午酉 (陳本 adds 辰戌) | 地: 卯巳申亥 | none |
| 太陰 | 亥子丑 | 寅酉戌 (陳本 酉戌) | | 卯辰巳 (陳本 adds 午寅) |
| 貪狼 | 辰戌丑未 | 子午 | | 巳亥 |
| 巨門 | 寅申卯酉 | 子午巳亥 | | 辰戌 |
| 天相 | 子午丑寅申 | | 地: 辰戌巳亥未 | 卯酉 |
| 天梁 | 子午寅卯辰戌 (陳本 子寅辰午) | 丑未 | 地: 酉 (陳本 卯戌) | 申巳亥 |
| 七殺 | 辰戌丑未寅申 | 子午卯酉 | 平: 巳亥 | none |
| 破軍 | 子午 | 辰戌丑未 | | 卯酉 |
| 文昌/文曲 | 巳酉丑 | | 地: 申子辰 | 寅午戌 |
| 擎羊 | 辰戌丑未 | | | 子午卯酉 |
| 陀羅 | 辰戌丑未 | | | 寅申巳亥 |
| 火星/鈴星 | 寅午戌 | | 地: 巳酉丑 | 申子辰 |

### 11.4 全書 "十二宮廟旺落陷圖" (第十三節; VARIANT, the source of the software grid)
**CORRECTION.** An earlier version of this file said the grid was garbled in every copy and that software grids "do not come from these books". In 周宣屹's 573本 edition (pp.100–101) the grid is a clean 7-column table: 廟 / 旺 / 得地 / 利益 / 平和 / 不得地 / 落陷. It was checked against rendered page images, not the text layer. It is laid out by branch; below it is turned into a star × branch grid. Codes: 廟 旺 得(地) 利(益) 平(和) 不(得地) 陷; "·" = not listed.

| 星 | 子 | 丑 | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 紫微 | 平 | 廟 | 廟 | 旺 | 得 | 旺 | 廟 | 廟 | 旺 | 旺 | 得 | 旺 |
| 天機 | 廟 | 陷 | 得 | 旺 | 利 | 平 | 廟 | · | 得 | 廟 | 利 | 平 |
| 太陽 | 陷 | 不 | 旺 | 廟 | 旺 | · | 旺 | 得 | 得 | 平 | 不 | 陷 |
| 武曲 | 旺 | 廟 | 得 | 利 | 廟 | 平 | 旺 | 廟 | 得 | 利 | 廟 | 平 |
| 天同 | 旺 | 不 | 利 | 廟 | 平 | 廟 | 陷 | 不 | 旺 | 平 | 平 | 廟 |
| 廉貞 | 平 | 利 | 平 | 平 | 利 | 陷 | 平 | 利 | 廟 | 平 | 利 | 陷 |
| 天府 | 廟 | 廟 | 廟 | 得 | 廟 | 得 | 旺 | 廟 | 得 | 旺 | 廟 | 得 |
| 太陰 | 廟 | 廟 | 陷 | 陷 | 陷 | 陷 | 不 | 得 | 利 | 旺 | 旺 | 廟 |
| 貪狼 | 旺 | 利 | 平 | 得 | 廟 | 陷 | 旺 | 廟 | 平 | 利 | 廟 | 陷 |
| 巨門 | 旺 | 不 | 廟 | 廟 | 平 | · | 旺 | 平 | 廟 | 廟 | 平 | 旺 |
| 天相 | 廟 | 廟 | 廟 | 陷 | 平 | 得 | 得 | 得 | 廟 | 陷 | 得 | 得 |
| 天梁 | 廟 | 旺 | 廟 | 廟 | 廟 | 平 | 廟 | 旺 | 陷 | 得 | 廟 | 陷 |
| 七殺 | · | 廟 | 廟 | 旺 | 得 | 平 | 旺 | · | 廟 | 旺 | 廟 | 平 |
| 破軍 | 廟 | 旺 | 得 | 陷 | 旺 | 平 | 廟 | 廟/旺 | · | 陷 | 旺 | 平 |
| 文昌 | 得 | 廟 | 陷 | 旺 | 得 | 廟 | 陷 | 利 | 得 | 廟 | 陷 | 利 |
| 文曲 | 廟 | · | 平 | 利 | 得 | 廟 | 陷 | 旺 | 得 | 廟 | 陷 | 旺 |
| 擎羊 | 旺 | 廟 | / | 陷 | 廟 | / | 陷 | 廟 | / | 旺 | 廟 | / |
| 陀羅 | / | · | 不 | / | · | 陷 | / | 廟 | 平 | / | 廟 | · |
| 火星 | 陷 | 得 | · | 利 | · | · | · | · | · | · | · | · |
| 鈴星 | 陷 | · | · | 廟 | · | · | · | · | · | · | 廟 | · |
| 祿存 | 廟 | / | 廟 | 廟 | / | 得 | 廟 | / | · | · | / | 得 |

Printing notes (573本):
- 午 廟 is printed "此機破梁存"; read 此 as 紫, which 全書's prose confirms ("午宮入廟").
- 未 lists 破 under both 廟 and 旺.
- 寅 廟 lists "祿馬" (祿存, 天馬) while 寅 得地 lists 存 again. The 祿存 寅 cell is therefore uncertain.
- 火星 and 鈴星 appear only in a few cells. The 四煞 and 祿存 rows are clearly incomplete, so fill them from §11.3.

How it relates to the other tables:
- **Against the §11.3 per-star prose (§32 lists):** several cells disagree. Examples: 天梁 巳 is 平 here but 陷 in the prose; 擎羊 子/酉 are 旺 here but 陷 in the prose; 太陽 has no 巳 entry here. Both are 全書, so cite which one you use.
- **Against 中州 (§11.2):** 紫微 辰 is 得 here. That supports treating the 中州 "陷?" cell as a misprint.
- **Against the engine's default grid** (`shared/cn-engine` `BRIGHTNESS`, which used to call itself "common 7-level software grid, not from the library books" and is now labelled as the 全書 family with modern fills): it is clearly *derived from this grid*. 武曲 and 天府 match in every cell. The other 14 主星 differ in about 22 cells, half of them cells this grid leaves blank. The engine keeps this grid as its default (it is iztro's) but labels it as the 全書 family, and `--brightness quanshu` prints the book grid above as printed ("—" for the blank cells, 破軍 未 "廟/旺", 祿存 寅 "廟/得", 天馬 寅 廟 from "祿馬"). The differing cells: 紫微 寅 (書 廟 / engine 旺); 天機 酉 (廟/旺), 未 (blank/陷); 太陽 巳 (blank/旺); 天同 卯 (廟/平); 廉貞 寅 (平/廟); 太陰 寅 (陷/旺), 未 (得/不); 貪狼 丑 (利/廟), 卯 (得/利); 巨門 辰 (平/陷), 戌 (平/陷), 未 (平/不), 巳 (blank/旺); 天相 辰 (平/得), 午 (得/廟); 天梁 巳 (平/陷); 七殺 辰 (得/廟), 子/未 (blank/旺, 廟); 破軍 未 (廟+旺/旺), 申 (blank/得). Among the auxiliaries: 文昌 卯 (旺/利); 文曲 子 (廟/得), 卯 (利/旺); 擎羊 子, 酉 (旺/陷); 陀羅 寅 (不/陷), 申 (平/陷). The engine's 火星/鈴星 rows are a regular 三合 pattern with no source in this grid.

**Practical rule:** a 7-level label from software or the engine is a 全書-family reading with modern fills. A 中州 reading should use §11.2. State which grid a brightness claim comes from.

**How to weigh brightness:** 王亭之 repeatedly ranks it below the star combination (星系), the 四化, and the 煞/吉 that meet in the 三方四正. A 陷 star with good 化 and support can outperform a 廟 star under 煞忌 (陸斌兆 講義 注; 深造上). Note also that 貪狼's brightness behaves unusually compared with other stars (王亭之談).

---

## 12. Time cycles

### 12.1 大限 (ten-year periods)
- The first 大限 occupies **命宮** and starts at **age = 局數** in nominal age (虛歲), which equals Western age + 1. So 水二局 runs 2–11, 木三局 3–12, and so on. Each later palace covers the next 10 years.
- Direction: **陽男陰女 順**, **陰男陽女 逆** (王亭之 安星法; 全書; 案例).
- 全書 phrases this as "陽男陰女從命前一宮起是父母宮…", naming the palace *after* 命宮 in the direction of travel. Every worked chart in 安星法 starts 大限 1 in 命宮, which this file confirms in §14.
- **Reading a 大限 (中州):** treat the 大限 palace as that decade's 命宮 and lay out its own 12 palaces 逆. Compute 流 四化, 祿, 羊, 陀, 魁, 鉞, 昌 and 曲 from that palace's **干支**.
- 劉金府's "分限法" argues that a 大限 can effectively run 8 to 12 years. That is an interpretive idea and does not change the construction.

### 12.2 童限 (before the first 大限)
Ages 1–6 move through: 1 命宮, 2 財帛, 3 疾厄, 4 夫妻, 5 福德, 6 官祿. Use these only until the 局 age is reached; a 木三局 child, for example, uses 童限 for ages 1–2 and then enters the 3–12 大限 (王亭之; 全書 "一命二財三疾厄，四妻五福六官祿").

### 12.3 小限 (annual, by birth-year branch group)
Age 1 starts in the palace opposite the group's 墓 (tomb branch): 寅午戌 → **辰**, 申子辰 → **戌**, 巳酉丑 → **未**, 亥卯未 → **丑**. Men count **順** and women **逆**, regardless of 陰陽. The palace for age a is start ± (a − 1), using nominal age (全書, 王亭之). 中州 reads 小限 mainly with the 博士, 將前 and 歲前 gods (深造上).

### 12.4 流年
- **中州 (DEFAULT):** the 流年 命宮 is the palace of the **流年 branch** (太歲宮). Lay out its 12 palaces 逆 from there. Annual moving stars come from the 流年 干支 (王亭之 安星法 §45; 推斷法).
- 全書 weighs the 大限, the 小限 and the 太歲 together ("岁限俱凶則凶").

### 12.5 斗君, 流月, 流日, 流時
- **斗君 (正月 of a given year):** start at that year's 太歲 palace as 正月, count **逆** to the birth month, then count the birth hour **順** from 子. Formula: **斗君(year Y) = (Y_branch − (m − 1) + h) mod 12**. Example (王亭之): a 五月卯時 birth has 子年 斗君 at 亥. 全書 gives the same rule ("太歲宮中便起正，逆尋生月…順到生時").
- **流月:** the 斗君 palace is 正月's 命宮, and later months follow 順. The month's 四化 come from its calendar 干支, using 五虎遁 on the 流年 stem. The book's own example: 乙丑年 斗君 in 未, so month 3 is 酉 with 庚辰 四化. A leap month is split at the 15th (王亭之 安星法). 飛星 practice also uses 斗君 for 流月 (學習筆記).
- **流日:** the 流月 palace is 初一, then count 順; 十三 and 廿五 come back to the same palace. In a month followed by a leap month, run the count straight on through 15 extra days before restarting (王亭之 安星法).
- **流時 (CORRECTED):** the 流時 命宮 is **fixed by the hour branch**. 子時 is the chart's 子 palace, 丑時 the 丑 palace, and so on to 亥時 at 亥. It does not count from the 流日 palace. The hour stem comes from 五子遁 on the day stem: 甲己日 甲子, 乙庚 丙子, 丙辛 戊子, 丁壬 庚子, 戊癸 壬子 (王亭之 初級 p.112). 安星法's wording "以流日子宮起子時，順數亥宮為亥時" means the same thing ("start 子時 at the 子 palace … 亥時 at 亥"); an earlier version of this file misread it. Check: 初級's worked accident case has a 壬子 day with the 流日 命 at 午, and the 午時 流時 命 is also 午 with stem 丙. Under a count from the 流日 palace, 午時 would land at 子, so the case confirms the fixed method. Both texts call 流時 too fine to be worth routine use. `timing.md` §2.8 uses the same rule, and so does the engine's `ziwei … --target DATE --daily|--target-time HH:MM|--hours` by default (`--daily-rule iztro` gives the software convention).

### 12.6 流曜 (moving stars; 中州 list)
流魁, 流鉞, 流祿, 流羊, 流陀, 流昌, 流曲, 流馬 and 流四化, plus 流年 年解. Use the same tables as the natal stars, keyed to the period's stem (or branch for 馬 and 年解). They are **not written on the chart**; they are carried mentally (王亭之 安星法 §43; 深造上).
**流昌/流曲 (中州 transmission; 坊本 lack 流曲 and 年解):**

| 干 | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 |
|---|---|---|---|---|---|---|---|---|---|---|
| 流昌 | 巳 | 午 | 申 | 酉 | 申 | 酉 | 亥 | 子 | 寅 | 卯 |
| 流曲 | 酉 | 申 | 午 | 巳 | 午 | 巳 | 卯 | 寅 | 子 | 亥 |

Neither star enters the 四墓 (辰戌丑未). The same tables serve years, months, days and hours by stem.

---

## 13. Variant summary: switches an engine should expose

| Switch | DEFAULT (中州) | Alternatives |
|---|---|---|
| Year boundary | 正月初一 | 立春 (software only) |
| Month basis | Lunar month | 月支 by 節 (透派, rejected by 王亭之; engine `--month-basis jie`) |
| 閏月 | Split at the 15th (also 第一本書) | Next month (全書, 陸斌兆 natal, 天紀); same month (紫雲 tests both; software). Engine `--leap-rule split15\|next\|same` |
| 晚子 23:00–24:00 | Same date, 子時 (also 全書, 第一本書, 天紀) | Next date (學習筆記) |
| Time correction | Remove DST/Tokyo time, then longitude at 15°/h (洛陽 framing) | True solar time (劉振羽); local clock with no longitude step (第一本書) |
| Brightness grid | 中州 (§11.2) | 全書 圖 (§11.4, = software family; engine `--brightness quanshu` as printed); 全書 per-star lists (§11.3) |
| Chart frame | 天盤 | 地盤 / 人盤 recast (§13.1; engine `--plate di\|ren`) |
| 流時 命宮 | Fixed by hour branch (engine `--daily-rule books`, the default) | (none in the books); iztro and similar software count from the 流日 palace (engine `--daily-rule iztro`) |
| 四化 戊/庚/壬 | 陽科 / 府科同忌 / 府科 | 弼科 / 陰科同忌 / 輔科 (common table); 全書 陳本 庚 = 同科陰忌 |
| 魁鉞 辛 | 午/寅 | 寅/午 (全書 原本); 庚 also 寅/午 (unverified) |
| 火星 for 寅午戌 | 丑 | 午 (全書 陳本, 573本) |
| 火鈴 direction | 順 for everyone | 逆 for 陰男陽女 (unverified) |
| 長生 direction | By 陽男陰女 | By gender only (全書) |
| 天傷/天使 | Swap for 陰男陽女 | Fixed in 交友/疾厄 (全書) |
| 命主 | By year branch | By 命宮 branch (全書) |
| 天德/月德 | Natal, 酉/巳 + y | 流年-based, 酉/**子** start (全書) |
| 天空 | Year branch + 1 | 全書 "天空" = the hour-based 地空 |
| 大限 四化 | 大限宮干 | (same in 飛星 schools) |

### 13.1 天盤, 地盤, 人盤 (中州 recasting)
- **Construction (王亭之 初級 pp.112–113, once called a "不傳之秘"):**
  - **天盤** is the normal chart.
  - **地盤** treats the 天盤's **身宮 as 命宮**. Take the 身宮's own 干支 for the 納音 五行局, then re-place 紫微, 天府 and the 14 主星.
  - **人盤** does the same with the **福德宮** as 命. 王亭之 says the proper name is "地盤之人盤".
  - **Only the 命 position and the 14 主星 change.** Every other star keeps its palace.
  - If 命 and 身 share a palace, 天盤 = 地盤. If 身 is in 福德, 地盤 = 人盤.
- **Engine option:** `--plate di|ren`. It uses the 宮干 already on that palace for the 局, re-places 紫微/天府 and the 14 主星 with the same lunar day, relabels the palaces and restarts the 大限 from the new 命 with the new 局. Every other star, 長生 included, stays where the 天盤 put it. 命主 (default school) follows the new 命宮 branch. The `recast` field records the 天盤 命宮 and 局.
- **When to use it.** The books disagree:
  - 陸斌兆 treats 地盤 as the "foundation" (先天根源) and 人盤 as a chart that moves with time, i.e. the 流盤 (陸斌兆 講義 p.34).
  - 王亭之's note gives a second view: use the 地盤 for the **first 15 minutes** of a 時辰 and the 人盤 for the **last 15 minutes** (卡罅時), and the 天盤 otherwise. For 卯時 (05–07): 05:00–05:15 地盤, 05:15–06:45 天盤, 06:45–07:00 人盤. He calls this only a rough rule. His own teacher's method also uses 三元甲子 to choose the chart, details in 安星法 (陸斌兆 講義 p.36 王注).
  - 安星法 casts 曾國藩 and 慈禧 on 人盤 (§15).
  - No book here gives separate reading rules for the recast charts. Use them only to test a birth time near a boundary, never as a second fate.
- **Name clash:** 欽天 also uses "天/地/人" for **branch classes**: 子午卯酉 天, 辰戌丑未 地, 寅申巳亥 人 (欽天 雲中清 p.52). That is a different idea. 欽天 also allows re-laying the 12 palaces with the **元神位 (太歲宮) as 命** to study it (same page).

---

## 14. Worked examples (fully computed; checked against 王亭之's printed charts)
Each chart below was computed with the DEFAULT rules above, then compared cell by cell with the OCR'd chart in 《安星法及推斷實例》. Every legible star matched, including 截空, 旬空, 天傷/天使 (swapped, since both natives are 陰男), 天才/天壽, the 博士 direction and the 長生 cycle.

### 14.1 于右任: 1879 己卯年, 三月二十日, 申時, male (陰男) (王亭之 安星法, 官祿宮 case)
- 命宮: m=3, h=8 → 申; 身宮 → 子 (in 官祿). 申's stem is 壬 (己 year, 寅 = 丙), so 命宮 = 壬申 (劍鋒金) → **金四局**.
- 紫微: d=20, n=4 → x=0, q=5 → 寅+4 = **午**, so 天府 is at 戌. As a 陰男 he runs 逆: 大限 4–13 in 申, 14–23 in 未, and so on.
- 四化 for 己 (all schools agree on 己): 武曲祿, 貪狼權, 天梁科, 文曲忌.

| Palace | 干支 | 大限 | Stars |
|---|---|---|---|
| 命宮 | 壬申 | 4–13 | 破軍, 右弼, 天鉞, 恩光, 天廚, 截空(傍), 旬空(傍), 大耗, 月德; [伏兵] 〈絕〉 |
| 兄弟 | 辛未 | 14–23 | 地劫, 擎羊, 龍池, 鳳閣, 華蓋, 年解; [官府] 〈胎〉 |
| 夫妻 | 庚午 | 24–33 | 紫微, 左輔, 祿存, 鈴星, 天貴, 天喜; [博士] 〈養〉 |
| 子女 | 己巳 | 34–43 | 天機, 陀羅, 火星, 天馬, 孤辰, 蜚廉, 破碎; [力士] 〈長生〉 |
| 財帛 | 戊辰 | 44–53 | 七殺, 天月, 天空; [青龍] 〈沐浴〉 |
| 疾厄 | 丁卯 | 54–63 | 太陽, 天梁化科, 地空, 天姚, 天哭, 天壽, 天傷; [小耗] 〈冠帶〉 |
| 遷移 | 丙寅 | 64–73 | 武曲化祿, 天相, 文昌, 台輔, 天巫, 天福; [將軍] 〈臨官〉 |
| 交友 | 丁丑 | 74–83 | 天同, 巨門, 三台, 八座, 寡宿, 天使; [奏書] 〈帝旺〉 |
| 官祿 (身) | 丙子 | 84–93 | 貪狼化權, 文曲化忌, 天魁, 紅鸞, 咸池, 天德; [飛廉] 〈衰〉 |
| 田宅 | 乙亥 | 94–103 | 太陰, 天刑, 天才; [喜神] 〈病〉 |
| 福德 | 甲戌 | 104–113 | 廉貞, 天府, 封誥, 解神, 陰煞; [病符] 〈死〉 |
| 父母 | 癸酉 | 114–123 | 天官, 截空(正), 旬空(正), 天虛; [大耗] 〈墓〉 |

The 小限 for age 1 (卯 is in the 亥卯未 group) falls in 丑 and runs 順. The printed chart marks "一歲限" in 丑. 王亭之 reads the 福德 combination of 廉貞 and 天府 as a balanced, honest character.

### 14.2 汪精衛: 1883 癸未年, 三月廿八日, 巳時, male (陰男) (王亭之 安星法, 福德宮 case)
- 命宮 → 亥, which is 癸亥 (大海水) → **水二局**. 身宮 → 酉 (in 夫妻).
- 紫微: d=28, n=2 → q=14 → 寅+13 = **卯**, so 天府 is at 丑. 大限 runs 逆 from 2–11.
- 四化 for 癸: 破軍祿, 巨門權, 太陰科, 貪狼忌.

| Palace | 干支 | 大限 | Stars |
|---|---|---|---|
| 命宮 | 癸亥 | 2–11 | 武曲, 破軍化祿, 陀羅, 台輔, 天刑, 天貴, 天廚, 天哭, 龍池; [力士] 〈絕〉 |
| 兄弟 | 壬戌 | 12–21 | 天同, 解神, 陰煞; [青龍] 〈胎〉 |
| 夫妻 (身) | 辛酉 | 22–31 | 文曲, 三台, 旬空(正); [小耗] 〈養〉 |
| 子女 | 庚申 | 32–41 | 右弼, 旬空(傍), 天空, 紅鸞, 孤辰; [將軍] 〈長生〉 |
| 財帛 | 己未 | 42–51 | 廉貞, 七殺, 封誥, 恩光, 華蓋; [奏書] 〈沐浴〉 |
| 疾厄 | 戊午 | 52–61 | 天梁, 左輔, 地空, 天官, 天才, 天傷; [飛廉] 〈冠帶〉 |
| 遷移 | 丁巳 | 62–71 | 天相, 文昌, 天鉞, 天馬, 八座, 天福; [喜神] 〈臨官〉 |
| 交友 | 丙辰 | 72–81 | 巨門化權, 地劫, 天月, 寡宿, 天德, 天壽, 天使; [病符] 〈帝旺〉 |
| 官祿 | 乙卯 | 82–91 | 紫微, 貪狼化忌, 天魁, 鈴星, 天姚, 鳳閣, 蜚廉, 年解; [大耗] 〈衰〉 |
| 田宅 | 甲寅 | 92–101 | 天機, 太陰化科, 火星, 天巫, 天喜; [伏兵] 〈病〉 |
| 福德 | 乙丑 | 102–111 | 天府, 擎羊, 截空(正), 天虛, 破碎; [官府] 〈死〉 |
| 父母 | 甲子 | 112–121 | 太陽, 祿存, 截空(傍), 咸池, 大耗, 月德; [博士] 〈墓〉 |

Things to notice:
- As a 陰男 he runs 博士 逆: 子 → 亥.
- 天才 = 亥 + 7 = 午, and 天壽 = 酉 + 7 = 辰.
- 王亭之's commentary on the 戊午 大限 (疾厄 palace, 天梁) cites "太陰化權化科, 太陽又化科, 天機化忌". Those are the 大限 stem 戊 laid over the natal 癸. The 太陽化科 there only exists under the **中州 戊 = 太陽科** rule. Under the common table it would be 右弼化科, and the "日月雙化科" reading would disappear. This is a concrete case where the 四化 variant changes the interpretation.

### 14.3 Illustration of the 戊 variant (computed, not printed as a chart)
王亭之's sample native is a woman born 1938 戊寅, lunar 十一月初六, 辰時 (陽女). The book prints only her data sheet. Computed: 命宮 申 (庚申) → 木三局; 紫微 卯; 太陽 sits in 子 (官祿).
- Under 中州, 官祿 holds **太陽化科**.
- Under the common table the 化科 goes to **右弼**, which here is also in 子 (月 11 → 戌 − 10 = 子). So the 化科 stays in the same palace by coincidence, but on a different star.

Engines should therefore test the 戊/庚/壬 cells directly; matching palaces does not prove matching stars.

---

## 15. Pitfalls and engine-verification checks
1. **Invariants every chart must satisfy:**
   - 紫微 and 天府 coincide only in 寅/申.
   - 七殺 always faces 天府 (F + 6).
   - 祿存 never falls in 辰戌丑未.
   - 天馬 only falls in 寅申巳亥.
   - 擎羊 and 陀羅 flank 祿存.
   - 左輔 + 右弼 ≡ 2 (mod 12). Likewise 文昌 + 文曲 ≡ 2, 地空 + 地劫 ≡ 10, 天哭 + 天虛 ≡ 0, and 龍池 + 鳳閣 ≡ 2.
   - 天喜 = 紅鸞 + 6.
   - 身宮 is always in 命, 福, 官, 遷, 財 or 夫 (§3.1).
2. **Test vectors:** use §14.1 and §14.2. They cover a 陰男 金四局 chart and a 陰男 水二局 chart, a 天府 mirror at 戌 and at 丑, and both 截空 and 旬空 parities. Add a 陽男 or a 陰女 case to exercise forward 大限 and forward 博士.
3. **Mixing schools** is the most common silent error. The usual mistake is pairing 中州 placement with 飛星 四化, or the reverse. Label each chart with its 四化 table.
4. **Day-based stars** (紫微 and its series, 三台, 八座, 恩光, 天貴) all move when the 晚子 date rule changes. Hour stars (昌, 曲, 空, 劫, 台, 誥, 火, 鈴, 命宮, 身宮) move when the 時辰 boundary or the time correction changes. For births within about 20 minutes of a boundary, offer the reader both charts. 中州 checks which chart is right from physique and appearance. 紫雲 prefers fixed past events. 王亭之 also uses the recast 天, 地 and 人 charts (§13.1; 曾國藩 and 慈禧 are cast as 人盤). Treat these as rectification tools. Before any of this, check the clock history (§2.3: DST, Tokyo time in Taiwan 1937–45).
5. **Annual vs natal minor stars.** 歲前, 將前, 飛天三殺 and 全書's 天德/月德 are 流年 stars. Showing them natally is a display convenience.
6. **Ages are nominal (虛歲).** A person is 1 at birth and gains a year at 正月初一. 王亭之: "西曆二十九歲，農曆作三十歲算."
7. **Outcomes in the case books.** The construction rules are mechanical. The books' charts of historical figures attach outcomes such as illness, death and imprisonment *after the fact*. When citing them, attribute the outcome to the book's reading of that chart ("王亭之 reads this as…"), and keep the placement and the outcome distinct.

---

## 16. Sources
| Tag | Book | Local file(s) in `.cache/text-zw/` |
|---|---|---|
| 王亭之 安星法 | 王亭之《安星法及推斷實例》(中州派, 復旦 2013): 安星訣, 掌訣, 便檢表, 24 cases | `安星法及推断实例.md.txt`, `安星法及推断实例.pdf.txt` |
| 王亭之 初級 | 王亭之《中州派紫微斗數初級講義》(same 安星訣 text and same cases) | `503197062-王亭之-中州派紫微斗数初级讲义.pdf.txt` |
| 深造上 | 王亭之《中州派紫微斗數深造講義》上 (雜曜, 流曜, 12 gods, 廟陷 scale) | `910674556-…深造讲义-上.pdf.txt` (= `83971626-…`) |
| 深造下 | the same, 下 | `910674898-…深造讲义-下.pdf.txt` (= `503196946-…`) |
| 陸斌兆 講義 | 陸斌兆《紫微斗數講義·星曜性質》, 王亭之注 (閏月 natal vs 流年, p.32; 天/地/人盤 and 卡罅時, pp.34–36) | `紫微斗数讲义：星曜性质.md.txt`, `433892448-紫微斗數講義.pdf.txt`, `664117184-…` |
| 王亭之談 | 《王亭之談紫微斗數》(貪狼 brightness; 透派 節-month variant, p.15) | `王亭之谈紫微斗数.pdf.txt` |
| 全書 陳本 | 《紫微斗數全書》陳希夷 edition (落閑 §5 p.53; 生時 §18–19 p.104; year tables §31) | `紫微斗数全书 - 陈希夷.md.txt` / `.pdf.txt` |
| 全書 原本 | 《紫微斗數全書（原本）》 | `紫微斗数全书（原本）.md.txt` / `.pdf.txt` |
| 全書 必讀本 | 《紫微斗數全書（命理學必讀經典）》 | `紫微斗数全书（命理学必读经典）.md.txt` / `.pdf.txt` |
| 全書 573本 | 周宣屹's punctuated edition of 全書 卷一–三 (紫微斗數圈). It is the only copy with a clean **十二宮廟旺落陷圖** (pp.100–101, read from page images). 卷四, the sample charts, is not transcribed: "參考掃描版". So the canon does have worked charts; this library just lacks a usable copy of them | `573250495-紫微斗数全书.pdf.txt`; PDF `referenceBooks/573250495-紫微斗数全书.pdf` |
| 全書 docx | 《紫微斗數全書》docx conversion (same family as 原本: "庚日武陰同") | `.cache/text-cn/ziwei/578585251-紫微斗數全書.txt` |
| 梁若瑜 飛星 | 梁若瑜《飛星紫微斗數·入門篇》(四化 table) | `724961021-梁若瑜-飞星紫微斗数-入门篇.pdf.txt` |
| 第一本書 | 許銓仁《紫微斗數第一本書》(四化 table) | `708086865-紫微斗数第一本书-….pdf.txt` |
| 河洛 止觀錄 | 《北派河洛紫微斗數止觀錄》(來因宮, 元神位 p.102, 四化 usage) | `868751232-北派河洛紫微斗数止观录-简体版.pdf.txt` |
| 欽天 雲中清 | 《欽天紫微斗數基礎》雲中清講義 (來因宮 rule, 戊貪陰右機; 元神位 and branch 天/地/人, p.52) | `757888899-钦天紫微斗数基础云中清老师讲义.pdf.txt` |
| 劉金府 | 劉金府《紫微斗數體系文檔》(庚 四化 debate, 分限法) | `824157104-刘金府-紫微斗数体系文档.pdf.txt` |
| 學習筆記 | 《紫微斗數學習參考筆記》(飛星 class notes: 晚子, 斗君 流月, 四化; 紫微 back-calculation p.13; 元神宮 p.15) | `900706512-紫微斗数学习参考笔记-1-347.pdf.txt` |
| 案例 | 《紫微斗數-案例》, notes from 倪海廈's 天紀 course (排盤注意: 閏月 → next month, 晚子 = same day; p.6) | `740267504-紫微斗数-案例.pdf.txt` |
| 紫雲 看盤方法 | 紫雲派看盤方法 (on 廟旺利陷 tables) | `782030223-紫云派看盘方法-….pdf.txt` |
| 紫雲 論命 | 紫雲《斗數論命》: 閏月 case (pp.23–32), DST case and Taiwan clock table (pp.33–56) | `.cache/text-cn/ziwei/790406498-紫雲-斗數論命.txt` |
| 紫雲 論兄弟 | 紫雲《斗數論兄弟》: twins (pp.85–87) | `.cache/text-cn/ziwei/879858896-紫云-斗数论兄弟.txt` |
| 劉振羽 關係 | 劉振羽《用紫微斗數經營重要關係》: birth-time intake (p.11) | `.cache/text-cn/ziwei/用紫微斗数经营重要关系.txt` |
| 第一本書 (time) | 許銓仁《紫微斗數第一本書》 pp.20, 23: local time without longitude, 閏月 split at the 15th, 23:00–24:00 = same day | `.cache/text-cn/ziwei/708086865-…第一本书….txt` |

Newer page-aware extractions of all of these are in `.cache/text-cn/ziwei/` (plain `.txt`, page breaks preserved). Page numbers in this file are PDF pages of those texts. Originals are in `~/Documents/projects/ziWeiDouShu/referenceBooks/` (see `MANIFEST.md`).
