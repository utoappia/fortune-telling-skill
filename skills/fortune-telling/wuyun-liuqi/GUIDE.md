# 五運六氣 (Five Movements and Six Qi, 運氣學說) — method guide

> `cn X …` below = `cn X …` (see `../SKILL.md`); `cn help` lists a command's flags. The references
> are in `references/`.

The calculator is `cn wuyun` (`cn help` lists its flags).
The knowledge files in `references/` are distilled from the author's library: the 運氣七篇 of the 《黃帝內經素問》 (天元紀,
五運行, 六微旨, 氣交變, 五常政, 六元正紀, 至真要) with the two 遺篇 刺法論 and 本病論 (大中華文庫 edition); 柳少逸《五運六氣
三十二講》 (the systematic textbook, with a 60-year appendix and the 三因司天方); 田合祿《五運六氣臨床應用大觀》 (clinical,
birth-year case book, SARS analysis); 陳遠國《五運六氣：中醫運氣理論與運用》 (a 玄珠密語-based school with its own timing and
layer model, birth-structure constitution); and 陳斌《五運六氣：中醫精準診療解密》 (six constitutions by 屬相, with formulas).
Since 2026-11-28 the library also holds the full classical texts the moderns quote: 劉溫舒《素問入式運氣論奧》 (宋 1099, the classic
primer, with the 遺篇 and its 注), 《素問六氣玄珠密語》 (託 王冰, the 陳遠國 school's source), 陳無擇《三因極一病證方論》 (the 16
三因司天方 with weights), 汪機《運氣易覽》 (明), 張景岳《類經圖翼》 運氣 卷 (明), 《醫宗金鑑·運氣要訣》 (清) and 陸懋修's 《內經運氣表》
and 《內經運氣病釋》 (清, with 繆問's 方解). Rules once cited second-hand now cite these directly. Also added then: 任應秋《运气学说六讲》
(1959 / 1981), the standard modern textbook, whose 60-year 交司表 the engine reproduces year by year, and 杜武勛《五運六氣體質辨識及
選方用藥指導（體質篇）》 (2018), a constitution for each of the 30 year-pairs read from the birth year's 運 and 司天 / 在泉, with formula
groups. Sources are cited inside each file; the list is in §8.

**What the method is.** 五運六氣 reads time as the interplay of five elemental "movements" (運, counted by the year's
heavenly stem) and six climatic qi (氣: 風, 君火/熱, 濕, 相火/火, 燥, 寒, counted by the earthly branch). Each year has a
dominant 運 (太過 or 不及), a 司天 qi ruling the first half and a 在泉 qi the second, and six seasonal steps in which a
moving guest qi (客氣) sits on a fixed host (主氣). From these the classics forecast weather, natural phenomena, harvests,
animal fertility and epidemics, and which organs people in general will suffer in; modern authors also read a person's
constitution from the 運氣 at birth. The scheme repeats every 60 years.

**Two scopes, one method.** It forecasts **the world** (a year or season's climate and health for everyone, a region,
crops, epidemics, long runs of years) and **the person** (birth constitution and how each year treats it). Remedies (the
classic's flavour rules, the 三因司天方 formulas, the 刺法論 acupuncture, grains, seasonal self-care) are recorded in full,
attributed, under a fixed safety framing (§6).

**School framing.** The classic gives the rules and the year descriptions; the 宋–清 primers (論奧, 汪機, 圖翼, 金鑑) give the
standard conventions — 大寒 start with fixed hours by 年支 group, 客運 (from the 天元玉冊), 甲己 南政, 8 歲會 — and 柳少逸 follows them
(his 15-year 平氣 list is his own mix); 任應秋 follows them too, with three choices of his own: strict 太少 alternation for the 客運,
南北政 by the 歲支 (after 陸儋辰), and no fixed 平氣 list. 陳遠國 dissents on several points (no 客運, separate hand-over dates for each layer,
irregular 間氣, organ mapping by element only, his own SARS explanation). 田合祿, 陳斌 and 杜武勛 add birth-year readings with
different year boundaries. The references label each view; `references/fundamentals.md` §11 tabulates the differences.

## 1. Workflow

**Every request**: decide the scope (world / place / person / remedy), compute, read with the references the table in §2
names, deliver as results (§6).

1. **A year or season forecast (world or a place).** `cn wuyun --year Y` (or `--date` for "this season"). Read
   `references/year-forecasts.md` §4 (the build-up), then `seasonal-steps.md` for the steps and `transformations.md` for
   abnormal turns. For a place, adjust with `epidemics-and-regions.md` §3–4 (altitude, north/south, coast; southern
   hemisphere not covered by the books). A chart: `cn wuyun-chart --year Y --out <file>.svg --view combined`.
2. **Epidemic or climate outlook.** `cn wuyun --from-year Y-3 --to-year Y` (epidemics lag up to three years after a 剛柔
   失守 year). Read `epidemics-and-regions.md` §5 and `transformations.md` §4–6.
3. **A person's constitution.** Ask for the birth date, time (optional, used by 陳斌's hour rule) and place/time zone.
   `cn wuyun --date <birth> [--time] --tz <zone>`. Read `constitution.md`: run the four methods (田 birth-year 上/中/下;
   陳斌 six types + month + hour; 陳遠國 five-layer structure; 杜武勛's year-pair constitution, §6). Births between about 1 January and 4 February need the
   year-boundary check (`constitution.md` §2).
4. **This year × my constitution.** The birth computation plus `cn wuyun --year <this year>` (and the two previous years
   for accumulation). `constitution.md` §7 gives the step-by-step marking of risky and easy windows.
5. **Best season for health care / when to tonify, travel, move.** Constitution + the year's steps; `constitution.md` §7
   ("best season"), `remedies.md` §6, `topics.md` §7. For a specific day or hour, hand over to `../shared/best-time.md`,
   擇日 or 奇門; 五運六氣 is season-level.
6. **Long-range years / a range / history.** `cn wuyun --from-year A --to-year B`; `year-forecasts.md` §1 (60-year table),
   §5 (cycles, analogues); `epidemics-and-regions.md` §2 (historical epidemics).
7. **"What does the classic say about X?"** `references/classics.md` (chapter map and quick finder), then the topic file.
8. **Remedies.** `remedies.md` (§1 principles, §2 flavours, §3 formulas, §4 acupuncture, §5 diet, §6 養生), always with the
   safety framing.

## 2. Request → command → reference

| User says… | Run | Read |
|---|---|---|
| "What is 2027 like? / 今年運氣如何 / the year ahead for everyone" | `cn wuyun --year 2027` | `year-forecasts.md` §1–4, `seasonal-steps.md` §2 |
| "What's the weather / health outlook for this season (here)?" | `cn wuyun --date <today> --tz <zone>` | `seasonal-steps.md` §2, §6; `transformations.md` §1–2; `epidemics-and-regions.md` §3 |
| "Will there be floods / drought / a cold winter / a warm winter?" | `cn wuyun --year Y` | `year-forecasts.md` §2–3, §6; `transformations.md` §2 |
| "Is there an epidemic risk this year? / flu season?" | `cn wuyun --from-year Y-3 --to-year Y` | `epidemics-and-regions.md` §1, §5; `transformations.md` §4–6 |
| "What did 運氣 say about SARS / the 1643 plague / COVID?" | `cn wuyun --year <that year>` (± 3 years) | `epidemics-and-regions.md` §2 (library analyses exist only up to 2017–2018) |
| "How does it differ where I live (north / south / mountains / coast / southern hemisphere)?" | `cn wuyun --year Y` | `epidemics-and-regions.md` §3–4 |
| "Good year for crops / which crops / livestock / which herbs to stock?" | `cn wuyun --year Y` | `year-forecasts.md` §2.3, §3.1; `topics.md` §5; `remedies.md` §1 (司歲備物) |
| "What is my 運氣 constitution? / 運氣體質 / which organs are weak?" | `cn wuyun --date <birth> [--time] --tz <zone>` | `constitution.md` §2–6 |
| "How will this year treat me? / when should I be careful?" | birth `--date` + `cn wuyun --year <now>` (+ previous 2 years) | `constitution.md` §7; `seasonal-steps.md` |
| "When is the best season for me to tonify / rest / travel / move?" | as above | `constitution.md` §7; `remedies.md` §6; `topics.md` §7 |
| "My baby was born on …" / "when to conceive?" | birth or candidate dates `--date` | `constitution.md` §5–6, §8; `topics.md` §8 |
| "Which years from 2025 to 2040 are hardest / have epidemics / are 天符?" | `cn wuyun --from-year 2025 --to-year 2040` | `year-forecasts.md` §1, §5; `transformations.md` §6 |
| "What formula / food / acupuncture does the tradition give for this year / my type?" | `cn wuyun --year Y` (or birth `--date`) | `remedies.md` §2–5 (for a birth year: §3.3 陳斌, §3.6 杜武勛; always with the safety framing) |
| "What does 六元正紀大論 / 至真要大論 / 刺法論 say about …?" | — | `classics.md` |
| "Explain 司天 / 在泉 / 客主加臨 / 天符 / 平氣 / 南北政" | `cn wuyun --year Y` to illustrate | `fundamentals.md` |
| "Show me the chart" | `cn wuyun-chart --year Y --out <file>.svg [--view wuyun\|liuqi\|combined]` (or `--date`) | hand over the SVG path |

## 3. Reading the JSON

- **`yunqiYear`** `{year, ganzhi, start, end}`: the 運氣 year and its 干支, with its start and end instants (大寒 by
  default). A date before `start` belongs to the previous 運氣 year; say so when near the boundary (`fundamentals.md` §6).
  A calendar-year question ("weather in 2027") spans two 運氣 years: run `--year` for both (or `--from-year Y-1
  --to-year Y`) and give each part with the engine's dates; never compute 大寒 or step dates yourself
  (`../SKILL.md` "Time frames").
- **`suiYun`** `{gan, element, state, label, yin, ji, pingQi, pingQiReason}`: the 歲運 from the stem (甲己 土 …), `state`
  太過 / 不及, `label` (e.g. 水運太過), `yin` the 五音 (太羽 …), `ji` the 紀 name (流衍之紀 …); `pingQi` true when the engine's rule set calls the year 平氣, with the reason
  (e.g. 不及 helped by the branch, 太過 held by the 司天, 干德符). Treat as a candidate and name the school
  (`fundamentals.md` §8).
- **`siTian`**, **`zaiQuan`** `{qi, element}`: the first-half and second-half qi (`year-forecasts.md` §3).
- **`zhuYun[5]`** `{step, element, yin, taiShao, start, end}`: the five host 運 with 五音 and 太/少 (`fundamentals.md` §4).
- **`keYun[5]`**: the guest 運 (first = the 歲運). 陳遠國 rejects 客運; mention it only if useful. The 太/少 of steps 2–5 is
  school-dependent: default `--keyun-taishao alternate` = strict 太少相間 from the 歲運 (圖翼 and 任應秋, whose 60-year table it
  matches); `--keyun-taishao zhuyun` = each tone keeps its 主運 太/少 (六元正紀's printed lines, 金鑑, 陸). They differ in every year
  except 壬 and 丁 years (`fundamentals.md` §4).
- **`zhuQi[6]`** `{step, qi, element, start, end}`: the fixed host steps 厥陰 → 太陽 from 大寒.
- **`keQi[6]`** `{step, qi, element, start, end, zhuQi, relation}`: the guest qi of each step, the host it sits on, and the
  客主加臨 relation (相得 / 不相得; 順 / 逆, e.g. 君位臣 / 臣位君). Read with `seasonal-steps.md` §2–3. `客克主·相得·順`
  follows 柳少逸 (第六講) and 任應秋 (p.54–55); 圖翼 and 運氣易覽 treat any 上克下 as 不相得, so say "相得 per 柳 / 任; 從 (素問 74)"
  for that case.
- **`yearType[]`**: 天符, 歲會, 太乙天符, 同天符, 同歲會 (同化) and 順化, 天刑, 小逆, 不和 (異化) (`fundamentals.md` §7;
  prognosis 68.28). 任應秋 adds 類歲會 (壬寅 庚申 癸巳 辛亥; not in the engine) and rejects the four 異化 names as not from the 大論.
- **`nanBeiZheng`**: 南政 / 北政 (甲己 years 南政: 論奧, 玄珠, 三因, 圖翼, 金鑑, 柳 all agree; 任應秋, after 陸儋辰, instead takes the
  歲支: 亥–辰 南政, 巳–戌 北政 — not in the engine) — used only for the classic's pulse rules; the 不應 position and the school readings
  are in `fundamentals.md` §9.
- **`jianQi`**: the four 間氣 (left and right of 司天 and 在泉).
- **`zaiGong`**: the 災宮 (palace of calamity) of a 不及 year from 素問 71, else null (`year-forecasts.md` §1).
- **`shengJiang`** `{shengBuQian, jiangBuXia}`: the 升之不前 / 降之不下 risk for the year (the 中運 克s the qi rising to
  司天左間 or descending to 在泉左間; reproduces 柳's two 12-year lists). Read with `transformations.md` §4; whether it
  actually happens depends on the observed weather, so present it as a risk.
- **`sanYinFormula`** `{yun, siTian}`: names of the 三因司天方 for the 歲運 and for the 司天 (checked against 陳無擇, 三因 卷五; the
  engine spells the 癸 formula 黃芪茯神湯, 陳 prints 黃耆). The compositions, printed weights, step additions and use are in
  `remedies.md` §3, always with the remedy framing (§6); for a date, the step addition is the row of `current.qiStep`.
- **`current`** `{zhuYunStep, keYunStep, qiStep}` (with `--date`): which 運 step and which qi step the date falls in.
  With `--zhongyun-shift xuanzhu*` (or a 氣 year starting before the 大寒 moment under `--qi-steps ke*` / `--year-start
  zhengyue`), `zhuYunStep` can be 0 (this year's 初運 hasn't started yet) or 6 (next year's 初運 has already begun).
- **Classical extras** (full definitions in the engine README, section 五運六氣):
  - `suiYun.huaShu`, `siTian.hua` (正化/對化) and `siTian.huaShu`: the 化數 of 素問 71 / 玄珠.
  - `suiYun.tongZheng`: the 「同正」 tone of 六元正紀 (抑平 / 助運), or null.
  - `suiYun.ganDeFuMonth`: the 干德符 month in a 不及 year (only before the 勝 arrives or after 勝 and 復 are over).
  - `suiYun.xuanzhuClass` and `xuanzhu` (with `--zhongyun-shift xuanzhu*`): 玄珠's class of the 歲運 and its layer
    timings (司天之天 days, 運 join, 在泉 hand-over, 間化).
  - `maiBuYing`: where the pulse is 「不應」 by 南北政 (`--mai-school lunao|jinjian`; pulse diagnosis is practitioner
    material).
  - `shengFu`: in a 不及 year, the overcoming 勝 element (steps 1–3) and the 復 that answers it (steps 4–6).
  - `zaiGongStar`: the 天元玉冊 star of the 災宮.
  - `ganRouShiShou`: 剛柔失守 epidemic candidates by school. These are candidates only: the trigger is the observed
    weather (`transformations.md` §6).
  - `tuoLin`: a 脫臨 year (玄珠, rare).
  - `tianShaWindow`: the 天殺 13 days before 大寒 in six years.
  - `huaYuan`: the 「先取化源」 month of the 司天.
  - `shengJiang.days` / `labels`: day counts and labels for 升之不前 / 降之不下.
  - `sanYinFormula.stepAddition` (with `--date`): 陳無擇's 加減 for the current step.
  - `zhuYun[].ke`, `zhuQi[].ke` …: the 刻 of each hand-over under `--yun-hour group` / `--qi-steps ke*`.
- **Range mode `years[]`** (`--from-year A --to-year B`, up to 200 years): one compact entry per year — `year`,
  `ganzhi`, `suiYun{label}`, `siTian{qi}`, `zaiQuan{qi}`, `yearType`, `pingQi`; group them by type for long-range answers.
- **`conventions`**: the variant flags in force (`yearStart`, `yunSteps`, `keyunTaishao`, `pingqi`, `zhongyunShift`); `sources` names the
  books behind them; `input` echoes the date, time zone and UTC instant. Read these first and mention a variant when it
  changes the answer (§4).
- **Chart** (`cn wuyun-chart`): `--view wuyun` (the five 運 rings), `liuqi` (six steps 客 / 主), `combined`.

What the engine does **not** give (read from the references): climate and disease texts, the 上 / 下 化 numbers, 藥食宜 (all in
`year-forecasts.md` §1), 不遷正 / 不退位 and 剛柔失守 (they depend on observed weather; `transformations.md` §4, §6), and the
remedy texts.

## 4. Conventions and variants (tell the user when one matters)

Engine switches (see `conventions` in the JSON; exact rules in the engine README):
- `--year-start dahan|lichun|zhengyue`: 立春 shifts every boundary one 節 later (田's 斗曆 reading); `zhengyue` uses 陸懋修's
  steps by lunar month from 正月朔.
- `--yun-steps jieqi|equal|lunao`: 柳's solar-term 主運 dates, five equal parts (陳斌), or 劉溫舒's dates counted from
  大寒 / 春分 / 小滿 / 大暑 / 秋分.
- `--yun-hour jieqi|group`: the 交運 hour, either the anchor's moment or 圖翼's hour and 刻 by 年支 group.
- `--qi-steps jieqi|ke|ke-day`: 氣 hand-overs at the 節氣 moments, or by the books' 刻 count (each step 60 日 87 刻半).
- `--keyun-taishao alternate|zhuyun`: 客運 太/少 strictly alternating (default: 圖翼, 任應秋), or as in the 主運 (六元正紀's lines,
  金鑑, 陸). 任's 60-year table = the defaults plus `--yun-hour group --qi-steps ke-day` in every year (one 甲寅 misprint).
- `--pingqi books|sitian|extended|jinjian|xuanzhu`:
  - `books` (default): 運太過而被抑 / 運不及而得助 — the 12 「同正」 years — plus 干德符 from the 大寒 day or 交司 hour. This
    makes it date-dependent; e.g. it adds 丁丑 1997 and 癸卯 2023.
  - `sitian`: the 12 fixed years only.
  - `extended`: adds 歲會, 同歲會 and 年支相佐. This is exactly 劉溫舒's 論奧 rule set.
  - `jinjian`: 金鑑's 18 years.
  - `xuanzhu`: 玄珠's 13 平氣運 years plus 庚寅 and 干德符.
- `--gande-hour group|dahan`: which 時辰 counts for 干德符.
- `--zhongyun-shift none|xuanzhu|xuanzhu-strict`: 玄珠 卷五 「太過來早十三日，不及來晚十三日」. `xuanzhu` takes 平氣 from
  `--pingqi`. `xuanzhu-strict` uses 玄珠's own classes: 太過 −13 d, 天刑 +5 d, its 13 平氣運 years at 大寒, 不及 +13 d. The
  運氣 year and the qi still change at 大寒.
- `--mai-school lunao|jinjian`: the 南北政 不應 pulse table (the four 間氣 cases differ).

Not switches: 陳遠國's 立春 在泉 (apply by hand near 立春), 楊子建's 冬至 year, 任應秋 / 陸儋辰's 南北政 by 歲支 (`fundamentals.md` §9).

| Item | Default | Alternatives in the library |
|---|---|---|
| Start of the 運氣 year and of the six steps | **大寒** (素問 68.38; 論奧, 三因 卷五, 汪機, 圖翼, 金鑑; 柳 第6講; 陳遠國 for 司天 and steps) | 中運 13 days before 大寒 in 太過 years, 13 days after in 不及 years, on 大寒 in the 13 平氣運 years, 5 days after in the 6 天刑 years (玄珠 卷五 [L133], 卷六; quoted by 柳 and 陳遠國 pp.66–67); 在泉 at 大寒 + 15 days ≈ 立春 (玄珠 卷十二 [L585]; 陳遠國 p.120); 田's 斗曆 steps from 立春 (中編 p.68–80); **正月朔**, two lunar months per step (陸懋修 運氣表 表七); 冬至 (楊子建, reported by 汪機). 任應秋 states the ±13 days (p.31) but starts every year of his table and his 1981 example at 大寒 |
| Hour of each hand-over | the 節氣 moment (engine) | the 節氣 day at a fixed hour by 年支 group: 氣 申子辰 03:00 → 00:00 → 21:00 …; 運 at 03:00 + 72 min per step (論奧 卷上 第七–八; 汪機; 圖翼 卷二; 任應秋 p.37 and his whole 60-year table = `--yun-hour group --qi-steps ke-day`) — `fundamentals.md` §6.1 |
| Birth year for a constitution | the 運氣 year (大寒) | lunar-calendar year (田 下編 cases); 立春 or lunar year (杜武勛's cases: 1980-02-02 = 己未; `--year-start lichun`); Gregorian 1 January (陳斌 第三章); per-layer dates (陳遠國). Show each when a birth falls 1 Jan – 4 Feb (`constitution.md` §2) |
| Start hour of the 初之氣 | 寅初 in 申子辰 years, +25 刻 each following year (素問 68.38–68.40) | 柳 L376 gives the same as 寅初 / 巳初 / 申初 / 亥初 |
| 平氣 | engine's rule set (`pingQiReason`) | 論奧 / 汪機 = `--pingqi extended`; 玄珠's 13 平氣運 years; 金鑑's 18 (adds 不及 generated by the 司天); 柳's 15-year list (第13講); 陳遠國's 9 fixed years + 干德符 (pp.57–59, = 玄珠 卷一–二); 田 / 方藥中: 太過被抑, 不及得助, 歲會 / 同歲會 (中編 p.227); 任應秋: the same principle, no fixed list ("平氣不能預期"), 同化 years not 平 (p.31–32, p.61); 杜武勛: 26 fixed years (齊化, 同化, 得政, 兼化 + 癸巳 辛亥; p.43–45) + 干德符, no engine mode. The month 干德符 is conditional (玄珠, 論奧, 任). Name the school (`fundamentals.md` §8) |
| 歲會 count | 8 years (素問 68.18 "土運臨四季"; 論奧, 汪機, 圖翼, 金鑑, 陸, 任應秋 p.57) | 柳 第6講 gives 6 (contradicting his 第23講). The 同化 total: 24 (六元正紀's count), 26 distinct, 27 / 28 (汪機 / 圖翼, 金鑑 miscounts) |
| 客運 | 太少相生 from the 歲運 (天元玉冊 via 論奧; 柳 第6講; 田 中編 p.183), with strict 太少 alternation (`--keyun-taishao alternate`: 圖翼; 陳斌; 任應秋 p.38–39 and 59 of his 60 tables, reading 六元正紀's tones as the 主運's) | 太/少 = the 主運 tone's (`--keyun-taishao zhuyun`: 金鑑, 陸, 六元正紀's printed lines, 杜武勛 表1-6); does not exist (陳遠國 pp.41–43, wrongly saying 天元玉冊 lacks it); 主運 = 四季五運 |
| 主運 step dates | 大寒, 春分+13 d, 芒種+10 d, 處暑+7 d, 立冬+4 d (圖翼 卷二; 金鑑; 柳 第6講 / 第8講; 任應秋 p.37) | 小滿+25, 大暑+37, 秋分+49 (論奧 第二十三, 汪機) — same nominal points, 0.4–1.4 days earlier; equal fifths (陳斌); seasons from the 四立, 土 in 未 or the last 18 days of each season (陳遠國) |
| 南北政 | 甲己 南政, others 北政 (論奧 卷中 第二十; 玄珠 卷三; 三因; 圖翼; 金鑑; 柳 第32講) | **by 歲支**: 亥子丑寅卯辰 南政, 巳午未申酉戌 北政 (陸儋辰《運氣辨》, followed by 任應秋 p.50–52; sides fixed by the 三陰). 張景岳: same years, different reason (甲己 head the 甲子 cycle). 不應 side when 少陰 is a 間氣: by 少陰's position (王冰, 圖翼, 金鑑) vs 太陰 always left / 厥陰 always right (論奧, 汪機); 田, 陳遠國, 陳斌, 陸 silent |
| 間氣 | regular 紀步 (素問 74.12) | acting only when the 天 is 虛, 大間 / 小間 by year (玄珠 卷三, 卷十一); irregular separate layer lasting 10× its number in days (陳遠國 pp.109–113; the durations are from 天元玉冊, not 玄珠) |
| Which organ a qi enters | by element and the 至真要 "病本於…" lists | element only (陳遠國, calling same-name mapping an error); same-name meridians (陳斌 附錄四); 田's own 三部六經; by branch pair (金鑑); 陽明 → 肺 胃 大腸, 太陽 → 腎 膀胱 小腸 (陸 表二) |
| Stem → organ in person readings | 運 element → organ overrun / weakened | the stem's own 臟腑 and body part (陳斌 第三章); the transformed element's 腑 (yang stem) or 臟 (yin stem) (金鑑 [L24–25], which rejects 陳斌's list for 運氣) |
| 太乙天符 prognosis | "病暴而死" (素問 68.28; 論奧, 金鑑, 圖翼 "heaviest") | 柳 第23講 later softens it to "between 天符 and 歲會" |
| 剛柔失守 candidate years | the 24 true 太過 years = 30 yang years minus the 6 天刑 (玄珠 卷五; 柳; 陳遠國) | 10 years (陸懋修 遺篇病釋, both branches of each pair); the 木疫 / 火疫 years: 甲申 / 乙酉, 庚戌 / 辛亥 (論奧 遺篇 注) |
| 三因司天方 compositions | 陳無擇 as printed (三因 卷五, with weights) | 繆問's versions (陸 病釋 卷八–九; 柳 follows): 木香, 白芍, no 鍾乳粉, no 薑棗 …; 汪機 calls the 壬 formula 蒼朮湯 |
| 2003 SARS cause | — (report all) | 柳: 三虛 水疫 + 庚辰 金疫; 田: 癸未 寒疫 (寒濕外束，君火內鬱) + 庚辰 金疫; 陳遠國: 二之氣 double fire, rejects 金疫 |
| Southern hemisphere | standard computation | 陳遠國 p.46: the south's yin-yang runs opposite, no rule given; nothing else in the library (`epidemics-and-regions.md` §4) |

## 5. Caveats to keep in view

- **Tendency, not certainty.** "時有常位而氣無必也" (素問 74.60); sudden changes do not follow the calendar (素問 69.18);
  "因病以測歲氣，非執歲氣以求病" (柳 第1講). The 60-year appendix is "僅供參考" (柳).
- **Written for one region.** The classics' climate and phenomena are those of the Yellow River plain; adjust for place
  and say so (柳 第1講; `epidemics-and-regions.md` §3).
- **Many layers.** A forecast built from one or two layers often fails (陳遠國 p.175); combine 運, 司天, 在泉, 主氣, 客氣,
  the solar term and the observed weather.
- **Person readings are modern.** The classics read years and populations; birth constitutions come from four modern
  authors who disagree on year boundaries and organ mappings. 陳遠國 puts the birth date at about 70% of constitution;
  陳斌 ranks present signs above constitution; 杜武勛 would treat the birth-year key even without signs (reported as his; the
  default stays present signs and a doctor first).
- **Engine limits.** It computes the calendar structure; climate texts, risks and remedies are read from the
  references. 平氣 is school-dependent.
- **OCR texts.** Three modern sources are OCR transcriptions; the classical texts are clean digital transcriptions (jicheng, kanripo) but lose their figures; slips are noted in `../book-notes/wuyun-liuqi/`.

## 6. Delivery, reading policy and remedy safety

- **Results, not technique** (`../SKILL.md` "Presenting the answer"): say what the year, season or constitution means and
  what to do ("late spring turns cool and windy; people with weak digestion should eat warm, cooked food"), not "客氣
  陽明 sits on 主氣 少陰". No 司天 / 客氣 / 天符 vocabulary, book names or citations unless the user asks how, or two
  sources contradict on something that matters ("田合祿's birth-year reading points to the lungs, while 陳遠國's method
  points to the heart").
- Echo the inputs briefly (the year and its 干支, or the birth date, time and place used) and say when a convention
  changes the answer (near 大寒 / 立春; 平氣 by school). Chart SVGs can be handed over without explanation.
- **Reading policy** (`../SKILL.md`): all topics are answered from the books at their own confidence — epidemics, sudden
  death, the classic's fatal pulse signs, lifespan and organ-death timing, pregnancy loss ("反者孕乃死"), 陳遠國's danger
  windows for given birth years. Every reply ends with a short reference-only reminder; when health is involved, tell the
  user to consult a doctor or qualified medical professional. Crisis referral comes first if someone seems at risk.
  Another person's health reading needs their consent. No fear-based selling.
- **Remedy safety framing** — include it, in the user's language, whenever a herb, formula, acupuncture point, dietary
  therapy or self-treatment from the books reaches the user: *this is what the tradition / the named book prescribes,
  for reference only; consult a licensed physician or qualified TCM practitioner before using any herb, formula or
  acupuncture; never self-medicate; never delay, stop or replace medical treatment; herbs can interact with medicines and
  can be unsafe in pregnancy.* Toxic or banned items (小金丹, 雄黃, 犀角, unprocessed 附子) are recorded as history only and
  never recommended (`remedies.md` §7). In an epidemic, public-health guidance comes first.
- Remedies are given when the user asks for them or clearly wants practical treatment information; everyday advice
  (warmth, diet, rest, seasonal habits) can be offered by default.

## 7. Reference index

| File | Contents |
|---|---|
| `references/fundamentals.md` | Three layers; stem → 歲運 (五音, 紀 names); branch → 司天 / 在泉 / 間氣; 主運 / 客運 (dates, 太少); 主氣 / 客氣 and 客主加臨 vocabulary; hand-over dates and year start (all variants), with the classical hour and 刻 of every 運 and 氣 (§6.1); 天符 / 歲會 / 太乙天符 / 同天符 / 同歲會 and 順化 / 天刑 / 小逆 / 不和; 平氣 routes and every school's list; 南北政 (years, 不應 pulse table, two schools); 化數 (正化 / 對化), 災宮, 標本中氣, 亢害承制; school-difference tables (classical primers; modern authors) |
| `references/year-forecasts.md` | The 60-year table (type, 平氣, 化, 災宮, 藥食宜, 升降, formulas, CE years); the ten 運 太過 / 不及 (climate, organs, planets, 復, region, crops); the six 政 (climate, 司天 / 在泉 illness, 歲穀, planets, animals); building a year reading; ranges and long cycles; omens; caveats |
| `references/seasonal-steps.md` | Step dates; all 36 客主 windows with climate and illness (and 杜武勛's organs per window); 客勝 / 主勝 symptoms; 正味 treatment per step; 主運 seasons, 四時 調養, 有餘 / 不足; reading a step |
| `references/transformations.md` | 勝復 and 亢害承制; 五鬱之發 (signs, timing, illness, treatment); 反勝 and out-of-season qi; 升之不前 / 降之不下; 不遷正 / 不退位; 剛柔失守 → 三年化疫 and 三虛; 陳遠國's structures |
| `references/epidemics-and-regions.md` | Doctrine of 疫 (guest qi, warm winters, kinds, contagion and protection); epidemics analysed in the library (SARS 2003 three ways, 癸未 history, 建安, hepatitis, encephalitis); regions (direction, altitude, terrain, 災宮, 分野, how to adjust); southern hemisphere; public-health outlook procedure |
| `references/constitution.md` | Who reads persons and how; year boundary for births; 田 (birth year 上/中/下, 汪德云 statistics, gestation year); 陳斌 (six types by 屬相, month, hour, 八字 count); 陳遠國 (five-layer structure, worked cases, group predictions); 杜武勛 (運 + 氣 through 乘 / 侮 / 復, the 30 year-pair constitutions, ten cases); current year × constitution (three time points); life stages, conception, pregnancy; limits |
| `references/remedies.md` | Safety framing; 治則; flavour rules (司天 / 在泉 / 反勝 / 勝 / 復 / 歲宜 / 田's 運 tables); the 16 三因司天方 from 陳無擇 himself (printed weights, step additions, 繆問 / 柳 variants, 陳's own usage rules); 陳斌's six formulas; 杜武勛's formula groups by birth year and visit-time rule; epidemic formulas; acupuncture (升降, 遷正 / 退位, 疫刺, 原穴 / 背俞 — with the 論奧 遺篇 注's depth variants; 小金丹 as history; 將勝 and 資化源; seasonal); 歲穀 / 間穀 and diet; 養生; limits |
| `references/classics.md` | Chapter-by-chapter map of 素問 66–74 (incl. 遺篇 72–73) with paragraph numbers and key passages; 病機十九條 (with 陸懋修's channel mapping); quick finder; map of the later classics (§11) |
| `references/topics.md` | Playbooks: personal health, everyone's health, climate, epidemics, agriculture, world events (scope), travel / relocation / timing, newborns and conception, long-range; report template; stance |

## 8. Sources

- 《黃帝內經素問》, 大中華文庫 漢英對照, 李照國 英譯, 劉希茹 今譯, 世界圖書出版西安公司 2005 (3 vols): ch.66–74 incl. 遺篇 刺法論,
  本病論. Cited as 素問 chapter.paragraph. Files: `~/Documents/projects/ChronoAcupuncture/referenceBooks/黃帝內經素問-{I,II,III}.md`
  (+ PDFs; identical copies `~/Documents/projects/books/WC152.pdf`–`WC154.pdf`).
- 柳少逸《五運六氣三十二講》 (32 lectures + 附錄一 六十年運氣概況及致病之治, 附錄二 推演簡表). Cited as 柳. File:
  `~/Documents/projects/books/五运六气三十二讲 by 柳少逸.md` (OCR; PDFs alongside).
- 田合祿《五運六氣臨床應用大觀——天人合一診療法》 (上編 運氣證候 / 方劑, 中編 傷寒真原, 下編 運氣治驗醫案, 附 非典, 禽流感). Cited
  as 田. File: `~/Documents/projects/books/513363437-五運六氣臨床應用大觀-田合祿.pdf_by_PaddleOCR-VL-1.5.md`.
- 陳遠國《五運六氣：中醫運氣理論與運用》, 2019 (218 pp). Cited as 陳遠國 with printed pages. File:
  `~/Documents/projects/WuYunLiuQi_expo/new_books/896660187-五运六气.pdf` (text layer extracted to
  `.cache/text-cn/wuyun/896660187-五运六气.txt`; printed page = PDF page − 11).
- 陳斌《五運六氣：中醫精準診療解密》. Cited as 陳斌 with chapter. File:
  `~/Documents/projects/books/五运六气 - 中医精准诊疗解密 by 陈斌.pdf_by_PaddleOCR-VL-1.5.md`.
- 劉溫舒《素問入式運氣論奧》 (宋 1099; 四庫本 from kanripo KR3e0024, with the 遺篇 刺法論 / 本病論 and an anonymous 注). Cited as 論奧
  with 卷 and 論. Text `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/素問入式運氣論奧 (kanripo 四庫本).txt`; original
  `~/Documents/projects/WuYunLiuQi_expo/new_books/jicheng/素問入式運氣論奧 (kanripo KR3e0024 四庫本).txt`.
- 《素問六氣玄珠密語》 (託 王冰, 17 卷). Cited as 玄珠 with 卷 and 紀篇. Text `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/素問六氣玄珠密語.txt`.
- 陳無擇《三因極一病證方論》 (1174; 運氣 in 卷五, 疫 in 卷六). Cited as 三因. Text `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/三因極一病證方論.txt`.
- 汪機《運氣易覽》 (明 1528). Cited as 汪機. Text `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/運氣易覽.txt`.
- 張景岳《類經圖翼》 (1624; 運氣 卷一–二). Cited as 圖翼. Text `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/類經圖翼.txt`; original
  `~/Documents/projects/ChronoAcupuncture/referenceBooks/jicheng/類經圖翼 (jicheng.tw).html`.
- 《醫宗金鑑·運氣要訣》 (1742). Cited as 金鑑. Text `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/醫宗金鑑·運氣要訣.txt`.
- 陸懋修《內經運氣表》 and 《內經運氣病釋》 (1884; the latter with 繆問's 方解 of the 三因 formulas). Cited as 陸 表 / 陸 病釋. Texts
  `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/內經運氣表.txt`, `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/內經運氣病釋.txt`.
  (Originals of the jicheng texts: `~/Documents/projects/WuYunLiuQi_expo/new_books/jicheng/<title> (jicheng.tw).html`.
  Cite them by 卷 and heading plus `[L…]`, the line in the .txt.)
- 任應秋《运气学说六讲》 (first written 1959, 增訂 1981; 新校本 中國中醫藥出版社 2019). Cited as 任應秋 with the PDF page of the
  微信读书 capture `~/Desktop/newBooks/运气学说六讲.pdf` (texts `.cache/text-cn/wuyun/运气学说六讲.txt` and `.md.txt`); its 60-year
  table is transcribed in `.cache/oracles/wuyun-ren-liujiang/book60.tsv`.
- 杜武勛《五運六氣體質辨識及選方用藥指導：五臟生克制化辨證模式（體質篇）》, 上海交通大學出版社 2018. Cited as 杜武勛 with the PDF page of the
  微信读书 capture `~/Desktop/newBooks/五运六气体质辨识及选方用药指导 五脏生克制化辨证模式（体质篇）.pdf` (397 pp.; the user's
  PaddleOCR markdown `….md` next to it; text `.cache/text-cn/wuyun/五运六气体质辨识及选方用药指导 五脏生克制化辨证模式（体质篇）.md.txt`).
- Book notes: `../book-notes/wuyun-liuqi/` (`INDEX.md`). The computable rules of these books are in the engine (§3–4).

## 9. Gaps

- **Missing books.** 樓中亮《算癌症》 (cited by the user's old app) is not on disk (searched ~/Documents, ~/Desktop, ~/Downloads and
  Spotlight, 2026-11-17); nothing from it is used. Also cited by the old app and now in the library (2026-11-28): 任應秋《运气学说六讲》
  and 杜武勛《五運六氣體質辨識及選方用藥指導（體質篇）》. 杜 cites two 運氣 constitution books not held: 田合祿 / 毛小妹 / 秦毅《自然體質》
  (2012) and 毛小妹《醫易時空醫學》 (2007, her 白羽三五體質學). Still known only as quoted: 《天元玉冊》 (the source of the 客運 and of 陳遠國's 間氣
  durations), 張景岳《類經》 itself (his 鬱 treatments and the 刺法 depths "after 張景岳" — 圖翼's standard depths differ for about
  ten points; 任應秋 quotes two 運氣類 passages), 王冰's 素問 commentary, the 《聖濟總錄》 運氣 圖說, 汪德云's birth-year studies. 陸懋修's 運氣表 is held, but this
  edition lacks most of its table grids.
- **Doses.** 陳無擇 prints 宋 weights for all 16 三因 formulas (`remedies.md` §3); they are history, not doses for users. 杜武勛's
  cases print modern gram amounts for single patients; not passed on either.
- **Southern hemisphere and other latitudes.** Only one sentence (陳遠國 p.46); no rule for re-mapping steps or years.
- **World events.** No book links 運氣 to politics, wars or markets; only weather, disasters, harvests, epidemics.
- **Long cycles.** Only qualitative remarks (陸九芝's 77 甲子, sunspot cycles); no method.
- **平氣 and 南北政.** No agreed 平氣 rule: at least seven lists (`fundamentals.md` §8); 任應秋 refuses a list altogether ("平氣不能
  預期"). 南北政 years are agreed (甲己) by every classic, but 任應秋 (after 陸儋辰) takes them by the 歲支 instead; and the 不應 side in
  the four 間氣 cases differs between 王冰 / 張景岳 / 金鑑 and 論奧 / 汪機 (任 sides with the latter).
- **Unresolved disagreements.** Year start (大寒 / ±13 days / 立春 / lunar / Gregorian); whether to treat a birth-year
  constitution without signs (杜武勛 yes; 陳斌, 陳遠國, 論奧 no); 客運 existence; organ mapping of
  the six qi; 間氣 behaviour; 客運 太少 (主運 tone: 六元正紀, 金鑑, 陸 — vs strict alternation: 圖翼, 任應秋); SARS cause; 剛柔失守 candidates (24 vs 陸's 10); the 主運 anchor (芒種 / 處暑 / 立冬 vs 小滿 / 大暑 /
  秋分); 三因 compositions (陳 vs 繆問). (柳's 2033 金疫 forecast does fit 2030 庚戌; an earlier note here was wrong.)
- **Settled by 任應秋** (a fourth modern source agreeing with the classics, and a full 60-year table the engine reproduces): the 主運 dates
  and the 運 / 氣 hours by 年支 group (圖翼 / 論奧), 客勝 = 相得 (as 柳), 8 歲會 and 26 同化 years, the 大寒 start in practice.
- **Text problems.** OCR damage in 柳's appendix (several year entries partly lost), 田's tables 表9 and 表32 (empty),
  and some 素問 paragraphs (73.4, 74.100); the 論奧 四庫本 lost all 29 figures; 汪機, 圖翼 and 金鑑 figures are untranscribed
  images; 陸 運氣表 grids missing; 玄珠 has lacunae (□) and internal contradictions; noted in the book notes.
- **Engine.** Climate texts, the 上 / 下 化 numbers, 藥食宜 and 不遷正 / 不退位 are not in the JSON (they depend on observed
  weather or on readings the books do not agree on). Not implemented: 陳遠國's 立春 在泉, the 冬至 year (楊子建), 陳遠國's
  地形 rule (contradicted by 玄珠 卷七), 任應秋 / 陸儋辰's 南北政 by 歲支 and his 類歲會 label, any birth-constitution output (田's
  上 / 中 / 下 and 杜武勛's 30 pairs are read from `constitution.md`), and 杜武勛's 26-year 平氣 list.
