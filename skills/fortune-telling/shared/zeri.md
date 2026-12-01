# 擇日 — choosing a good day from the Chinese almanac (`cn zeri`)

> **Use this file when** someone asks for a good day (or wants to know whether a given day is good) for a wedding,
> moving house, a trip, opening a business, signing a contract, starting medical treatment or building work, the
> way a Chinese almanac (通書 / 黃曆) does it. The engine command is `cn zeri`. For the **hour and
> direction** inside the chosen day use 奇門 `qimen-select` (`qimen-dunjia/GUIDE.md` §3); for the person's own chart
> use 八字 (`bazi/GUIDE.md`).

## Contents
1. Command and output
2. The almanac terms (what each field means); 2.1 天德 in the 子卯午酉 months (`--tiande`)
3. The scoring
4. The personal checks (`--birth`)
5. Good 時辰 (`--shichen`)
6. Sources, validation and gaps
7. Reading policy and phrasing

---

## 1. Command and output

```sh
cn zeri --from 2026-11-01 --to 2026-12-31 --tz Asia/Shanghai --purpose marriage [--top 10] [--shichen] \
        [--birth 1990-03-15 [--birth-time 14:30] [--birth-tz Asia/Taipei] --sex f] [--late-zi] \
        [--tiande almanac|yuanhai|kaoyuan]
```

- One almanac day per **local civil date** from `--from` to `--to` (inclusive, 1–366 days) in `--tz`.
- `--purpose`: `general` (default), `marriage` 嫁娶, `move` 移徙/入宅, `travel` 出行, `opening` 開市,
  `contract` 立券/交易, `medical` 求醫/治病, `construction` 動土/修造; and, scored from almanac statistics only
  (§3.1), `bed` 安床, `engagement` 訂盟/納采, `school` 入學, `worship` 祭祀/祈福, `consecration` 開光, `beam` 上樑,
  `offspring` 求嗣. **Burial/funeral dates are not offered** (the library has no 葬課 source; see §6). Buying or
  collecting a car (提車) has no almanac term (lunar-javascript's 造車器 is *making* vehicles): use `general` or
  `travel`, and say so.
- `--top N` (1–400, default 10): how many days to list. Days are sorted: usable days by score (high first, then
  date), rejected days last. To check a single date, give `--from D --to D`; the day is shown even when rejected.
- `--birth DATE [--birth-time HH:MM] [--birth-tz Z] --sex m|f`: add the personal checks of §4 (the birth zone
  defaults to `--tz`; without a time 12:00 is used and the hour pillar is left out). `--late-zi` applies 晚子時 to
  the birth.
- `--shichen`: list the good 時辰 of each listed day (§5).

Top-level JSON: `purpose`, `purposeZh`, `jianchuFit` (the 建除 values that suit / do not suit the purpose),
`purposeNote` (only for the §3.1 purposes: says the fit is statistical, not from a book),
`person` (with `--birth`: pillars, `usefulElements`, `tianYi`, `lu`, `taiSui`), `evaluated`, `rejected`, `days`,
`sources` (one line per rule family; it states where lunar-javascript / 協紀辨方 data were used instead of a book),
`note`.

Each `days[]` entry:

| Field | Meaning |
|---|---|
| `date`, `lunar`, `pillars` | local date, lunar date, year/month/day pillars (month by 節 and year by 立春, counted from the day the term falls on — almanac practice) |
| `jianchu` | 建除十二值 of the day |
| `huangdao` | `{god, type}`: the day's 十二神 and 黃道/黑道 |
| `xiu` | `{name, full, luck}`: the 二十八宿 on duty, e.g. 角木蛟, and its 吉/凶 |
| `chong`, `sha` | the 干支 / animal the day clashes (沖, e.g. 沖猴 甲申) and the 煞 direction |
| `spirits.good` / `spirits.bad` | the day's 神煞 from the rule list in §2 |
| `score`, `rating`, `rejected`, `reasons` | §3. `rating`: 吉 (score ≥ 3), 平, 凶 (≤ −2), 忌 (rejected) |
| `personFlags` | §4 (only with `--birth`) |
| `goodHours` | §5 (only with `--shichen`) |

## 2. The almanac terms

**建除十二值** — 建 除 滿 平 定 執 破 危 成 收 開 閉, counted from the month branch (月建) to the day branch: the day
whose branch equals the 月建 is 建, the next 除, and so on (全書 p.28 and 秘笈 p.61 give the cycle, applied there to
hours: 「建除滿平一順流，定執破危相接去，成收開閉掌中周」). The month changes at each 節, and the 節 day itself already
takes the new month, so the 建除 value repeats across the 節 (almanac convention). **破** is the day that clashes the
月建 (月破); 秘笈 calls 除危定開 the 「地四戶」 (good for leaving and hiding, p.4).

**黃道 / 黑道 十二神** (秘笈 卷二十 黃黑道日時 p.74) — 青龍 明堂 天刑 朱雀 金匱 天德 白虎 玉堂 天牢 玄武 司命 勾陳, in that
order. 青龍 starts at 申 in 子/午 months, 戌 in 丑/未, 子 in 寅/申, 寅 in 卯/酉, 辰 in 辰/戌, 午 in 巳/亥 (「子午從申起，
丑未戌上尋，寅申居子位，卯酉卻加寅，辰戌龍位上，巳亥午中行」). 青龍 明堂 金匱 天德 玉堂 司命 are 黃道 (good), the rest 黑道:
「黃道為祥黑道凶」. The same table, started from the **day** branch, gives the 黃道 hours. 秘笈 p.81 (月建屬九星出行歌訣)
also maps the 建除 values onto the same twelve gods (建 = 青龍, 除 = 明堂, 滿 = 天刑 … 閉 = 勾陳) for travel:
「黃道出行為大吉」.

**二十八宿** — the lunar mansion on duty cycles through 角 亢 氐 房 心 尾 箕 斗 牛 女 虛 危 室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫,
one per day, locked to the week (房 虛 昴 星 always fall on Sunday). Full names (角木蛟, 房日兔 …) as in 秘笈 p.58. The
吉/凶 split (吉: 角 房 尾 箕 斗 室 壁 婁 胃 畢 參 井 張 軫) is the 通書 tradition as encoded in lunar-javascript; the library
has no day-宿 吉凶 table.

**沖 and 煞** — the day clashes the opposite branch; the almanac prints it with the stem four places on (甲子日 沖
戊午, 「沖馬」). 煞 direction by the day branch's 三合 group: 申子辰 南, 寅午戌 北, 亥卯未 西, 巳酉丑 東. Tell people born
in the clashed animal year to take extra care with that day (the personal check in §4 does this from the chart).

**神煞 listed** (`spirits`; all by the 節-month and the day pillar):

| Name | Rule | Source |
|---|---|---|
| 天赦 | spring 戊寅, summer 甲午, autumn 戊申, winter 甲子 day | 淵海 論天赦; 三命 卷三 「宥罪赦過」 |
| 天德 | day stem = 正丁 三壬 四辛 六甲 七癸 九丙 十乙 十二庚. In 二五八十一月 the 天德 is a 卦 (坤 乾 艮 巽): see §2.1 and `--tiande` | 淵海 pp.52–53; 協紀 practice (validated: lunar-javascript lists none in those months) |
| 天德合 | the stem that combines with the 天德 stem; in the 卦 months the paired 卦 (坤↔巽, 乾↔艮), see §2.1 | 三命 卷三 (大統曆: 「二月坤與巽合」) |
| 月德 / 月德合 | 寅午戌月 丙/辛, 申子辰 壬/丁, 亥卯未 甲/己, 巳酉丑 庚/乙 | 淵海 pp.50–51 |
| 月空 | 寅午戌月 壬, 申子辰 丙, 亥卯未 庚, 巳酉丑 甲 | 三命 卷三 (its 巳酉丑 「申」 is a misprint for 甲) |
| 驛馬 | 寅午戌月 申, 申子辰 寅, 巳酉丑 亥, 亥卯未 巳 | 協紀 day rule (lunar-javascript) |
| 三合 / 六合 | day branch in the month branch's 三合 group / its 六合 partner | 協紀 day rule (lunar-javascript) |
| 歲破 | day branch clashes the year branch (太歲) | 李羽宸 陰盤 p.143: 「不要選擇與太歲相沖的日子」 |
| 月破 | the 破 day | — |
| 四離 / 四絕 | the eve of 春分 夏至 秋分 冬至 / of 立春 立夏 立秋 立冬 (local date) | 紫微斗數案例 p.6: 「大凶，諸事不宜」 |
| 楊公忌日 | lunar 正月十三, 二月十一, 三月初九, 四月初七, 五月初五, 六月初三, 七月初一 and 廿九, 八月廿七, 九月廿五, 十月廿三, 十一月廿一, 十二月十九 (not in leap months) | folk almanac rule; **no library source** |
| 四廢 | spring 庚申 辛酉, summer 壬子 癸亥, autumn 甲寅 乙卯, winter 丙午 丁巳 | 淵海 論四廢日 (one per season) + 協紀 (both) |
| 往亡 | 寅月寅 卯月巳 辰月申 巳月亥 午月卯 未月午 申月酉 酉月子 戌月辰 亥月未 子月戌 丑月丑 | named in 秘笈 p.97; rule 協紀 (lunar-javascript) |
| 歸忌 | 孟月 丑, 仲月 寅, 季月 子 | named in 秘笈 p.97; rule 協紀 (lunar-javascript) |
| 月厭 / 厭對 | 正月戌, 二月酉 … 十二月亥 (backwards); 厭對 = its clash | 秘笈 p.24 (「相沖即對不可用」); 三命 卷三 |
| 月煞 | 寅午戌月 丑, 亥卯未 戌, 申子辰 未, 巳酉丑 辰 | 三命 卷三 |
| 伏斷 | 子虛 丑斗 寅室 卯女 辰箕 巳房 午角 未張 申鬼 酉觜 戌胃 亥壁 (day branch + 宿) | 秘笈 p.73: 忌出軍、出行、上官、嫁娶、修船、豎柱、上梁 (the 酉 cell is lost in the scan; 觜 is the standard value) |

### 2.1 天德 in the 子卯午酉 months (`--tiande`)

In 二月 (卯), 五月 (午), 八月 (酉) and 十一月 (子) the 天德 is not a stem but a trigram direction: 坤, 乾, 艮 and 巽
(三命通會 卷三: the 天德 sit in the twelve 佐宮 甲庚丙壬 乙辛丁癸 乾坤艮巽 between the branches). A trigram is not a
day stem or branch, so the books disagree on how (or whether) to find it on a day:

| `--tiande` | 卯月 (坤) | 午月 (乾) | 酉月 (艮) | 子月 (巽) | 天德合 (paired 卦) | Source and logic |
|---|---|---|---|---|---|---|
| `almanac` (default) | — | — | — | — | — | Almanac practice (協紀辨方 tradition, as lunar-javascript): no day carries 天德 in these months. 淵海's annotator (李峰, p.52): 「天德代表天，故不採用地支」 — the 天德 is heavenly, so it is not looked for on a branch |
| `yuanhai` | 申 | 亥 | 寅 | 巳 | 卯月 巳, 午月 寅, 酉月 亥, 子月 申 | 淵海子平 (論天德貴人 p.52): 「坤為申，乾為亥，巽為巳，艮為寅」 — each 卦 read as the branch it sits beside (the 長生 branch). This is the reading the 八字 engine uses for natal 天德貴人 |
| `kaoyuan` | 未 | 戌 | 丑 | 辰 | 卯月 辰, 午月 丑, 酉月 戌, 子月 未 | 《星曆考原》 as quoted by 李峰 (p.52): 「乾是戌，坤是未，巽是辰，艮是丑」 — the 卦 read as the 庫 (storage) branch of the month's 三合 element, since 天德 is "the 三合 element's virtue" |

What the engine does: the chosen reading is scored (+2 天德, +1 天德合, labelled e.g. `+2 天德 (淵海: 坤→申)`). The other
readings that fall on a day are listed in `reasons` as `0 天德 (考原: 坤→未): not scored …`, so every day shows all
three views. Only these four months are affected; in the other eight months all three rules agree.

How to explain it to a user: "In this month the classical 天德 is a direction (坤/乾/艮/巽), not a day. Almanacs
therefore mark no 天德 day this month (default). 淵海子平 reads the direction as 申 (亥/寅/巳), and 《考原》 as 未
(戌/丑/辰); on day X one of those readings would add 天德." Name the rule used and treat the variants as minor bonuses,
never the reason to choose a day. Don't confuse this 天德 (a month spirit, 神煞) with the 黃道 god 天德 (one of the
twelve 黃道/黑道 gods, `huangdao`): they are different things that share a name.

## 3. The scoring

The score is a transparent heuristic: almanac lore ranks days, it does not decide them. Every point is listed in
`reasons`.

| Rule | Points |
|---|---|
| 歲破, 月破 (except `medical`), 四離, 四絕 | **R** (rejected: 「諸事不宜」) |
| 建除 suits the purpose / is avoided for it (`jianchuFit`) | +2 / −3 |
| `travel`: the 出行歌訣 god of the 建除 value is 黃道 / 黑道 (秘笈 p.81) | +1 / −1 |
| 黃道 / 黑道 day | +1 / −1 |
| 宿 吉 / 凶 | +1 / −1 |
| 天赦, 天德, 月德 | +2 each |
| 天德合, 月德合, 月空 | +1 each |
| 驛馬 (`travel`, `move`) | +1 |
| 三合, 六合 with the month (`marriage`, `contract`) | +1 each |
| 楊公忌日, 四廢 | −2 each |
| 往亡 (`travel`, `move`, `marriage`) | −2 |
| 歸忌 (`travel`, `move`) | −1 |
| 月厭 | −3 for `marriage`, else −1 |
| 厭對 (`marriage`) | −2 |
| 月煞 | −1 |
| 伏斷 | −2 for `travel`, `marriage`, `construction`, else −1 |

**The 建除 purpose table** (`jianchuFit`) is not from a book in the library (there is no 通書 or 協紀辨方). It is a
rule-based summary of the 協紀辨方 宜忌 tables as encoded by lunar-javascript: a 建除 value is 宜 when the almanac lists
the purpose as 宜 clearly more often than average and rarely as 忌, and 忌 when it lists it as 忌 far more often or
almost never as 宜 (statistics printed by `tests/oracles/cmp_zeri.cjs`):

| Purpose | 宜 | 忌 |
|---|---|---|
| marriage 嫁娶 | 除 定 危 開 | — |
| move 移徙/入宅 | 除 定 危 | 建 |
| travel 出行 | 建 定 危 | 收 |
| opening 開市 | 滿 成 開 | 建 執 收 閉 |
| contract 立券/交易 | 滿 危 成 | 執 |
| medical 求醫/治病 | 除 破 成 | — (the 破 day is good for treatment, so it is not rejected here) |
| construction 動土/修造 | 除 定 成 開 | 建 滿 平 收 |
| general | — | — |

### 3.1 Purposes scored from almanac statistics only

Added 2026-11-16. The library has no source at all for these activities, so the 建除 fit is read off the same
lunar-javascript statistics (`cmp_zeri.cjs`; a 14,000-day run from 1990 confirmed the 3,000-day figures). Every
other rule of the table above applies unchanged: these purposes get no purpose-specific 神煞 (no 驛馬, 往亡, 月厭 −3 …).
The output carries `purposeNote`; mention briefly that this purpose is ranked by almanac statistics, not by a book.

| Purpose | 宜 | 忌 | Statistics (% of days listed 宜 / 忌 by lunar-javascript) |
|---|---|---|---|
| bed 安床 | 滿 定 危 | — | 滿 63/12, 定 50/4, 危 50/20; others ≤ 44 |
| engagement 訂盟/納采 | 定 危 成 開 | — | 定 39, 危 45, 成 41, 開 41; 忌 never above 8% |
| school 入學 | 除 開 | — | **weak**: listed on at most 10% of days (除 9, 開 10) |
| worship 祭祀/祈福 | 定 執 開 | 滿 | listed on most days; 定 86, 執 81, 開 86; 滿 24/47 |
| consecration 開光 | 除 滿 定 成 開 | 閉 | 除 49, 滿 56, 定 57, 成 60, 開 57; 閉 0/74 |
| beam 上樑 | 除 成 | — | 除 32, 成 28 (weak); for the building work itself run `construction` too |
| offspring 求嗣 | 定 開 | — | 定 45, 開 54; never 忌. A prayer rite: **not** conception or delivery timing |

Check (3,000 days): days we rate 吉 are listed 宜 more often than average for every one of them (bed 38% vs 33%,
engagement 41 vs 26, school 10 vs 4, worship 77 vs 67, consecration 48 vs 32, beam 21 vs 18, offspring 37 vs 22).
Not added: 置產 (property purchase) and 赴任 (taking up a post) are listed on too few days to give a pattern; 提車 has
no almanac term. For `offspring` and anything touching pregnancy follow §7: reference only, consult a doctor, and
never pick a caesarean or induction date.

The 協紀辨方 宜/忌 **lists** themselves (dozens of activities per day) come from a large month × 干支 lookup table built
from about 150 神煞 and their 用事 rules. That table is not reproduced: only the rule-based parts above are. If the
user needs an almanac's exact 宜/忌 list, say so and suggest reading a printed 通書 for that day.

## 4. The personal checks (`--birth`)

The engine builds the person's 八字 (same code as `cn bazi`, default options) and checks each day against it.
`personFlags` are added to the score.

| Check | Points | Source |
|---|---|---|
| Day branch 沖 the year branch (生肖相沖) / the day branch | −3 each | 李羽宸 陰盤 p.143: 「年命也不能與四綱年月日時相刑克」 |
| … and the day stem also clashes that pillar's stem (天剋地沖) | −2 more | same; engine 天剋地沖 = 甲庚 乙辛 丙壬 丁癸 + 沖 |
| Day branch 刑 / 害 the year or day branch | −1 each | same; 三命通會 「日時與太歲生克刑沖」 |
| Day branch 六合 / 三合 the year or day branch | +1 each | 三命通會 (和合) |
| Day stem element = first 扶抑 用神 / another 喜神 / a 忌神 | +2 / +1 / −1 | `bazi` `usefulGodCandidates.fuyi` (`bazi/references/strength-and-useful-god.md`) |
| Day branch element = 喜用 / 忌 | +1 / −1 | same |
| 天乙貴人 day (day branch = 貴人 of the day master, 曹振圭 table) | +1 | 淵海; `bazi/references/shensha.md` |
| 祿 day (day branch = 祿 of the day master) | +1 | 陸致極 表7.4 |

`person.taiSui` gives, for each year in the window, the person's relation to the 太歲 (值 / 沖 / 刑 / 害太歲). It is
not scored (it is the same for every day of the year) but should be mentioned: many people avoid starting big things
in a year they clash the 太歲.

The 扶抑 用神 is only one of the engine's 用神 candidates; if the user's reading uses 調候 or another 用神, re-weigh by
hand. When the chart is 中和 there is no 扶抑 用神 and the 用神 lines are skipped.

## 5. Good 時辰 (`--shichen`)

For each listed day, `goodHours` gives the 時辰 that are 黃道 (the 十二神 started from the day branch, 秘笈 p.74), minus
the hour that clashes the day branch (日破時), the 五不遇時 (hour stem 克s the day stem with the same polarity,
`qimen-dunjia/references/timing-selection.md` §9.1) and, with `--birth`, the hours that clash the person's year or day
branch. Clock windows are the civil clock of `--tz`; 子時 is 23:00–01:00 and begins the previous evening (子初換日).
For a precise hour and a direction, run `qimen-select` on the chosen day.

## 6. Sources, validation and gaps

Library sources (book notes in `book-notes/qimen-dunjia/` and `book-notes/bazi/`): 奇門遁甲秘笈大全 (卷二十 黃黑道日時
p.74, 出行歌訣 p.81, 建除 p.61, 月厭 p.24, 伏斷 p.73, 往亡/歸忌 named p.97, 二十八宿 names p.58), 奇門遁甲全書 (建除 p.28),
淵海子平 (天德, 月德, 月德合 pp.50–53 printed; 天赦; 四廢), 三命通會 卷三 (天德合 and 月德合 after 大統曆, 月空, 月厭, 月煞,
天赦日), 李羽宸《陰盤奇門遁甲》 用事時辰擇吉 (p.143 printed: avoid days that clash the 太歲 or 刑克 the 年命),
紫微斗數案例 p.6 (四離四絕).

**Validation** (`shared/cn-engine/tests/oracles/cmp_zeri.cjs`, against lunar-javascript 1.7.8's `Lunar` almanac,
3,000 days, tz Asia/Shanghai): 建除, 黃道 god, 宿, 沖, 煞, lunar date, 立春 year and all 36,000 hour gods identical;
四離/四絕 match the solar-term dates; the 神煞 day lists agree except for a few dozen lunar-javascript table entries that
contradict their own rule (details in `tests/oracles/README.md`). Our rating also tracks the almanac's 宜/忌: days rated
吉 are listed as 宜 for the purpose 1.5–2.1 times as often as average and as 忌 no more often (half as often for marriage,
opening, contract and construction); days rated 凶 are listed as 宜 about half as often as average.

**Gaps:**
- The §3.1 purposes (安床, 訂盟/納采, 入學, 祭祀/祈福, 開光, 上樑, 求嗣) rest on lunar-javascript statistics, not a book.
- No 協紀辨方 / 通書 in the library: the full 宜/忌 lists, 不將 (marriage), 天喜, 母倉, 王/官/守/相/民日, 天狗, 受死,
  紅沙, 十惡大敗 days and the 葬課 (burial) rules are not implemented.
- 楊公忌日 and the 宿 吉凶 have no library source (folk almanac / lunar-javascript tradition).
- 天德 in 二五八十一月: three readings, `--tiande almanac|yuanhai|kaoyuan` (§2.1); the almanac's "none" is the default.
- The month counts from the date of the 節 (almanac), not its exact minute (八字). Births use the exact minute.
- Days are local civil dates in `--tz`; lunar-javascript works in Beijing time, so near a term the two can differ
  for zones far from UTC+8.

## 7. Reading policy and phrasing

Follow the skill's reading policy (`fortune-telling/SKILL.md`): give what the almanac and the books say as plain results
("avoid this day; it is unfavourable for everything"), with the almanac terms (破日 …) only when asked, and end with a short **"for reference only"** line.
For medical dates add **"follow your doctor's schedule; consult a doctor"**: never suggest delaying treatment for a
better day. Legal, safety and hard deadlines always win over the almanac. Present 化解 or "lucky day" advice as
cultural tradition, not as a guarantee.
