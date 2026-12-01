# 紫微斗數 (Zi Wei Dou Shu, Purple Star Astrology) — method guide

The calculator is `cn` (`cn help` lists its commands and flags).
The knowledge files in `references/` are distilled from the author's library: 全書, 王亭之 中州派 lectures, 陸斌兆,
紫雲, 欽天, 河洛, 梁若瑜 and others, with sources cited inside each file.

## 1. Workflow
1. **Intake.** You need:
   - the birth date and clock time, with place or time zone;
   - the **gender**, which sets the direction of the 大限 and the cycles;
   - optionally, a lunar birth date if that is all the person knows.

   Look up the time zone with `cn geo --q <city>`. Tell the user the 時辰 you are using (e.g. 未時 13:00–15:00). If
   the time is within about 15 minutes of a 時辰 boundary, or between 23:00 and 01:00, ask about it or show both
   charts. See the 子時 conventions in §4.

   **Solar time.** Always pass `--lon` (from `geo`) so the engine can check it. It reports
   `input.timeChecks`: `trueSolarTime`, `solarMinusClockMinutes` and `warnings`. When the offset is more than 30
   minutes, or a warning says the 時辰 may change (common in western China, Spain, and wide zones such as
   Xinjiang on Beijing time), run the chart twice, with and without `--true-solar`. Tell the user both hours, say
   that schools differ on this, and let them choose, or compare both 命宮 descriptions with them.
2. **Compute.** Run
   `cn ziwei --date YYYY-MM-DD --time HH:MM --tz <zone> --gender male|female [--target YYYY-MM-DD]`.
   With only a lunar date: `cn ziwei --lunar 1979-3-20 [--leap] --time 16:00 --gender female`.
   `--lunar` can't be combined with `--tz`, `--lon` or the solar-time flags. The engine echoes the converted
   `input.solarDate`; if solar time matters, rerun with that solar date and `--date/--tz/--lon`.
   Check `lunar`, `yearPillar`, `mingPalace`, `bodyPalace` and `fiveElementsClass` against what the user expects.
   Every chart also carries `yuanShen` (元神位, the birth-year-branch palace; `sihua-schools.md` §6.4) and
   `jinSuoTieShe` (全書 金鎖鐵蛇關: landing palace and the book's 丑未/辰戌 verdict; `timing.md` §5.5). For a
   Taiwan birth, `--tz Asia/Taipei` already applies the 1937–45 Tokyo time and the post-war DST years from the time
   zone database (`anxing-rules.md` §2.3 lists the few days where 紫雲's table differs).
3. **Interpret.** Follow `references/patterns.md` (the natal workflow) and `references/palaces.md`. Read the 命宮
   and its 三方四正 first, then 身宮 and 福德, then the palaces relevant to the question. For a given star in a given
   palace, look it up in `references/star-in-palace.md`; for the system's polarity, `references/star-systems.md`.
4. **Time.** Use the `horoscope` block for 大限, 流年 and 流月, and read it with `references/timing.md`. Day and hour
   layers (流日, 流時) and the day scan are opt-in (§3); use them only for a practical date choice once the 大限 and
   流年 are read (王亭之's rule, `timing.md` §9).
   **Dates come from the engine; quote them and never compute boundaries yourself** (`../SKILL.md` "Time frames").
   紫微 years run from 正月初一 (Chinese New Year) to the day before the next one, per the books, not from 立春:
   `horoscope.yearly.start/end`, `horoscope.monthly.start/end` (lunar month; `leap` / `assignedMonth` for a 閏月),
   `horoscope.decadal.start/end` (大限 converted from 虛歲 to dates). For any window (a calendar year, "March to
   June", "the next three years") run `--from D --to D` instead of `--target`: `periods.decadal` / `periods.yearly` /
   `periods.monthly` list every period overlapping it with `overlapStart` / `overlapEnd`. A boundary day belongs to
   the new period. Add `--period-tz <zone>` when the person now lives in another time zone.
5. **Deliver.** Follow the report templates (full reading, single topic, timing, and the short summary for multi-method readings) and the reading policy in `references/topics.md` (§13–§14). Say which school you used:
   `school` and `sihuaSchool` in the output.

## 2. Request → command → reference

| User says… | Run | Read |
|---|---|---|
| "幫我排紫微命盤 / read my Zi Wei chart" | `ziwei … --gender …` | `palaces.md`, `stars.md`, `patterns.md` |
| "What does 紫微 in my 命宮 mean / 化忌 in 夫妻宮?" | `ziwei` | `star-in-palace.md` (each major star in each palace, 中州), `stars.md` (star natures, 四化), `palaces.md` |
| "Which way does my star system lean / which decades suit me?" | `ziwei` (+ `--target`) | `star-systems.md` (中州 六十星系 polarities), `timing.md` |
| "Do I have any special patterns (格局)?" | `ziwei` | `patterns.md` (exact formation and 破格 rules) |
| "今年運勢 / how is this year / this decade for me?" | a calendar year or any window: `ziwei … --from YYYY-01-01 --to YYYY-12-31` (dated 流年 pieces); one date: `--target YYYY-MM-DD` | `timing.md` (疊宮, 流年四化, 化忌沖, 應期), `sihua-schools.md` |
| "Career / money / marriage / children / health / property / moving?" | `ziwei` (+ `--target` for timing) | `topics.md` (playbook per topic) |
| "Should I start my own business / invest / am I heading for debt?" | `ziwei` (+ `--target`) | `topics.md` §2 (employee vs owner, 創業, founding-year seed), §3 (偏財, speculation, debt and insolvency signals), §9 (property deals); end with "consult a financial adviser" |
| "Will my brother and I get on / go into business together? How many siblings?" | `ziwei` (+ each sibling's birth year, with consent, for 太歲入卦) | `topics.md` §6 (天機 兄弟主, counts, partnerships, timing), §11; `timing.md` §6 |
| "Will I pass the exam / which year to sit it / study abroad?" | `ziwei … --target` (day scan `--purpose study` only to refine) | `topics.md` §7.2 (父母 文書宮, 陽梁昌祿, 昌曲/魁鉞/化科, timing) |
| "Should I move / emigrate / is this trip safe?" | `ziwei … --target` (day scan `--purpose travel`) | `topics.md` §10 (動象, 天馬, 遷移 as 命 after a move, accidents → §8), `palaces.md` §4.7 |
| "Friends, staff, clients, a partner who may cheat me?" | `ziwei` (+ `--target`; the other person's birth year with consent) | `topics.md` §11 (star table, being cheated, partnerships, timing) |
| "I'm 屬馬 — am I 犯太歲 this year?" | `cn bazi …` (or `cn calendar` for the 生肖) | `../bazi/references/zodiac-and-taisui.md`. The 紫微 books have no 犯太歲 rule; their own 太歲 is the 流年 palace (the year branch's palace is the 流年 命宮) read with that year's 四化 (`topics.md` §0 rule 4, `timing.md` §2.5). Offer a `--target` reading of that year instead |
| "What's my lucky colour / direction?" | — | Colours are a 八字 用神 matter: `../bazi/references/practical-elements.md` (culture only). 紫微 has no general colour or relocation-direction rule: 紫雲's 方位 reads sectors **inside** a home or factory (`topics.md` §9, §10 "Direction"); 許銓仁 gives stem colours only for romance (the stem that puts 化科/化祿 on the 子女 palace, 第一本書 pp.32–33, a 飛星-school device). Say so; for a direction to move, see `../SKILL.md` (奇門, astrocartography) |
| "Which day this month is good for signing / money / travel / my marriage matter?" | `ziwei … --days-from D --days-to D --purpose money\|career\|marriage\|travel\|property\|health\|study\|children\|friends\|general` (or `--palace 財帛`) `[--top N]` | `timing.md` §2.8, §3, §5.1, §9 (read 大限 + 流年 first; the scan only refines them) |
| "What does this particular day / hour look like for me?" (流日 / 流時) | `ziwei … --target DATE --daily` (`--target-time HH:MM` for one 流時, `--hours` for all 12) | `timing.md` §2.8–2.9, `anxing-rules.md` §12.5 |
| "Is this an illness year / how long will I live / will I have children / will this lawsuit go badly?" | `ziwei` (+ `--target`) | `topics.md` §5, §8, §12; `timing.md` §5.5, §8; `star-in-palace.md` (疾厄) |
| "Flying-star (飛星/四化) analysis" | `ziwei` (palace stems are in `palaces[].stem`) | `sihua-schools.md` (宮干自化, 飛化, 祿隨忌走, 來因宮) |
| "How is the chart built / check my chart against another app" | `ziwei`, or with `--school zhongzhou` | `anxing-rules.md` (all tables and variants) |
| "Are we compatible / what is my partner like / what about my boss, mother or business partner?" | `ziwei` for each person, same `--school`/`--sihua` (with consent); or the asker's chart plus the other person's lunar year (`cn calendar` → `lunar.yearGanzhi`) | `relationships.md`, `timing.md` §6, `topics.md` §4 |
| "I don't know my exact birth time / my chart doesn't fit me" | `ziwei` for each candidate `--time` (+ `--target` for event years; `--true-solar --lon`, `--late-zi`, `--leap-rule`, `--plate di\|ren` as needed) | `rectification.md`, `anxing-rules.md` §2.3–2.4, §13.1 |
| "畫出我的命盤 / show me my chart as a picture" (or alongside any reading) | `cn ziwei-chart <same flags as ziwei> --out <name>.svg [--target YYYY-MM-DD] [--theme dark] [--title "…"]` | Give the user the SVG path. Layout: 寅 bottom-left, then clockwise; `--target` frames the 大限 命宮 (amber) and tints the 流年 命宮 (teal), with 大限 四化 as squares and 流年 四化 as circles. Not drawn: 流曜, 借星, 三方四正 lines, 流日/流時 |
| "What's my lunar birthday?" | `cn calendar …` | — (`lunar.textZh`, `zodiacAnimal`, `yearNayin`) |
| "What's my 八字 / Four Pillars?" | `cn bazi --sex …` | `../bazi/GUIDE.md` (a separate method; don't mix its 用神 language into a 紫微 reading) |

## 3. Reading the JSON
- **`palaces[]`** has 12 entries, indexed by branch (子 = 0). Each entry contains:
  - `name` (命宮, 兄弟 … 父母), `stem` (宮干), `isBody`;
  - `stars[]`, each with `name`, `type` (major, minor or adjective), `brightness` (廟 旺 得 利 平 不 陷; 中州 adds
    閑 and 地) and `sihua` (祿 權 科 忌, from the birth year);
  - `changsheng`, `boshi`, `suiqian`, `jiangqian`: the four twelve-spirit cycles;
  - `decadal`: the 大限 age range (nominal age, 虛歲) and `ages` (小限 ages).
  - `sanfang`: the `triad` and `opposite` branches (三方四正);
  - `borrowedMajors`: on an empty palace (空宮), the major stars borrowed from the opposite palace (借星安宮).
- **`input`:** UTC, `tzOffsetMinutes`, `localDate`, `timeMode`, `effectiveTime` (the time used for the 時辰) and
  `timeChecks` (see §1). Read the warnings before interpreting.
- **Natal summary:** `fiveElementsClass` (五行局), `mingPalace`, `bodyPalace`, `mingZhu` / `shenZhu` (with the rule
  used), and `sihua` (the birth-year 四化).
- **`horoscope` (with `--target`):**
  - `decadal`: palace, natal palace, 大限 stem and its 四化, `movingStars` (大限 流祿/流羊/流陀/流魁/流鉞/流昌/流曲/流馬,
    by branch), plus the 12-palace layout of that decade. In childhood
    it becomes `childLimit` (童限).
  - `minorLimit`: the 小限.
  - `yearly`: 流年 palace, 流年四化, `movingStars` (as above, plus 流紅鸞/流天喜) and layout.
  - `monthly`: 斗君, 流月 palace and the 流月四化 from the month stem.
  - Dates: `yearly`, `minorLimit`, `monthly` and `decadal` carry `start` / `end` (Gregorian, in `--period-tz` or the
    chart's zone); `yearly.lunarYear`, `decadal.lunarYears`. `periodRules` states the boundaries. With `--from D --to D`
    the same blocks come back per period in `periods`.
  - `daily` (with `--daily`, `--target-time` or `--hours`): 流日 palace, natal palace, day 干支, 流日四化, `movingStars`
    and layout. `hourly` (`--target-time HH:MM`) and `hours[]` (`--hours`, 子…亥) give the 流時 the same way (hour stem by
    五鼠遁). Default rule (`--daily-rule books`, 王亭之): 流日 counts from the 流月 palace as 初一; 流時 命宮 = the palace of
    the hour branch; in a leap month days 1–15 continue the previous month's count and the 16th restarts at the next
    month's palace. `--daily-rule iztro` counts the 流時 from the 流日 palace and the leap days from the split month's palace
    (= iztro). With `--target-time` 23:00–24:00 the 流日 is the next date (子初換日) unless `--late-zi`.
- **`dayScan`** (`--days-from D --days-to D`, up to 366 days, with `--palace NAME` or `--purpose P`, `--top N`): the
  output is `input`, a `chart` summary, `dayScan.days` (best first) and `dayScan.lowest` (five worst), each day with its
  流日 palace, the target palace of each layer (`targets`: 本命, 大限, 流年, 流日), the 流日四化, the 流月 palace and
  stem, `score`, `rating` and `reasons`. Score: 流日 化祿 into a target +2, 化權/化科 +1, 化忌 into it −2, 化忌 into its
  opposite (沖) −2; 流月 化祿 +1, 化忌 into it or its opposite −1. Layer mechanics are 中州; 忌入/忌沖 is the 紫雲 / 飛星
  sense of 沖 (`timing.md` §5.1). It is a ranking aid, not a forecast: present days as fine-tuning within the 大限/流年 picture (reasons only on request).
- **三方四正 of a palace at branch b:** b, b+4, b+8 (the triad) and b+6 (the opposite palace), all mod 12. When a
  palace has no major star (空宮), borrow the stars of the opposite palace (借星安宮).
- **Grid** (traditional 4×4 drawing): top row 巳 午 未 申; left column 辰 卯 (with 寅 at bottom-left); right column
  酉 戌 (with 亥 at bottom-right); bottom row 寅 丑 子 亥.

## 4. Conventions and variants (tell the user when one matters)

| Item | Default | Alternatives |
|---|---|---|
| School preset | Common modern practice (= iztro): 全書-family brightness grid with modern fills, 庚 = 陽武陰同 | `--school zhongzhou` (王亭之): 中州 brightness, 戊/庚/壬 四化 variants, 命主 by year branch, 天傷/天使 swap |
| 四化 for 戊 / 庚 / 壬 | 右弼科 / 太陰科 天同忌 / 左輔科 | 中州: 太陽科 / 天府科 / 天府科 (`--sihua zhongzhou`); 全書 陳本: 庚 天同科 太陰忌 (`--sihua quanshu`) |
| 23:00–24:00 | 子初換日: next day's 子時 | `--late-zi`: same day. Most library books keep the same date (中州/王亭之, 第一本書, 天紀 notes); the 學習筆記 飛星 teacher moves it to the next day (`anxing-rules.md` §2.3). Show both charts for a birth at 23:00–24:00 |
| Leap month | split at the 15th | `--leap-rule same` / `next` (紫雲 casts the split and the same-month chart and keeps the one that fits) |
| Month basis | lunar month | `--month-basis jie`: 透派, month from the month pillar (節); rejected by 王亭之, use it only to explain another chart. Needs the solar moment (not `--lunar`); the output gains `monthBasis` |
| Brightness grid | the school's grid | `--brightness quanshu`: the 全書 十二宮廟旺落陷圖 as printed ("—" = the book lists nothing for that cell; 祿存/天馬 added); `--brightness default|zhongzhou` picks the other grids |
| Chart frame | 天盤 | `--plate di|ren`: 地盤 (身宮 as 命) / 人盤 (天盤 福德宮 as 命); 局 from that palace's 干支, only the 14 主星 move; output gains `recast`. A rectification tool for births near a 時辰 edge (`anxing-rules.md` §13.1) |
| Twins | elder (命宮) | `--twin younger`: 兄弟宮 read as 命宮, 大限 counted from it, stars and 局 unchanged (紫雲); output gains `twin`. Not combinable with `--plate di|ren` |
| Clock | civil clock (`--time-mode clock`) | `--time-mode mean-solar` or `true-solar` (`--true-solar` is shorthand), always with `--lon <deg>`. Books differ: 中州 removes DST and corrects by longitude, 第一本書 uses the local clock uncorrected, 劉振羽 uses local true solar time (`anxing-rules.md` §2.3). `input.effectiveTime` shows the time used |
| Southern hemisphere | standard calendar | None. The library is silent: no 紫微 book discusses southern births (劉金府 mentions the hemispheres only in number symbolism). 紫微 is cast from the lunar date and the 時辰, which do not depend on the seasons, so the 八字 debate about reversing seasons touches 紫微 only through the month, and no book proposes changing the lunar month. The engine uses the standard calendar; say so if asked |
| Year boundary | Chinese New Year | — (立春 is not used for 紫微 in the library sources) |

Brightness: the default grid (= iztro) is the 全書 十二宮廟旺落陷圖 family with modern fills in about 22 cells and a
regular 火鈴 row (`anxing-rules.md` §11.4); `brightnessTable` says which grid was used. With `--school zhongzhou` the
engine uses 王亭之's table; `--brightness quanshu` gives the book grid as printed. Bad values for any of these
options are rejected. Books rank brightness below star combinations, 四化 and the
煞/吉 in the 三方四正, so never let it decide a reading by itself.

## 5. Delivering a reading
- **Structure:** core personality (命 / 身 / 福德) → strengths and challenges (格局 and 四化) → the topic asked
  about → timing (current 大限 and 流年) → practical, encouraging advice.
- **Results, not techniques** (`../SKILL.md`, "Presenting the answer"): say what the chart means for the person,
  not which star sits in which palace. When the user asks how, translate terms for English speakers (命宮 = Life
  palace, 化忌 = transformation of obstruction, and so on). Reply in the user's language.
- **Reading policy (`../SKILL.md`):** the references record the books' readings on death, lifespan, illness,
  fertility, pregnancy, accidents and prison, attributed with page refs and their conditions. Answer these topics
  like any other: keep the book's wording and confidence, don't soften it or add certainty, name the school when
  asked how, and say where schools disagree when it changes the answer (e.g. 中州 rejects the 全書/天紀 death-limit rules). Playbooks: `topics.md` §5
  (children, pregnancy), §8 (health, lifespan, danger periods), §12 (legal trouble); limits in `timing.md` §5.5.
  End every reply with a short reminder that the reading is for reference only, plus "consult a doctor" for
  health questions (lawyer/adviser for legal or financial decisions). Crisis support comes before any reading;
  third-party charts for private matters need consent; no advice to delay treatment, remedies only as reported tradition (`../SKILL.md`), no fear-based
  selling of remedies. See `topics.md` §13.

## 6. Reference index

| File | Contents |
|---|---|
| `anxing-rules.md` | The complete 安星法: every table, school variant, worked charts and engine test cases |
| `stars.md` | 14 主星, 六吉, 六煞, 祿馬, 四化, 雜曜: natures, brightness, palace keynotes, pairings |
| `star-systems.md` | 中州 六十星系: each star system's polarity, what pushes it each way, the periods it likes and dislikes |
| `star-in-palace.md` | Each of the 14 major stars in each of the 12 palaces (中州 深造下 宮垣論, incl. 疾厄 by disease class), with conditions and page refs |
| `palaces.md` | The 12 palaces and 身宮, 三方四正, 借星, palace relationships (incl. 立太極 lookup), palace stems, 北派 groupings |
| `patterns.md` | About 75 格局 with exact formation and breaking conditions, and the natal reading workflow |
| `relationships.md` | The partner from one chart (夫妻 stars, 四化, helpers, 立太極, 身宮), every school's 合盤 / 太歲入卦 / star-matching with engine steps, other close relationships, consent and report pattern |
| `rectification.md` | 定盤: what the birth hour changes, each school's test (past events, family facts, looks, 天地人盤), clock checks, engine procedure, reporting uncertainty |
| `timing.md` | 大限, 童限, 小限, 流年, 斗君/流月/流日, 疊宮, 化忌沖, 應期, forecasting workflow |
| `sihua-schools.md` | Flying-star methods (自化, 飛化, 祿隨忌走, 來因宮) and the schools compared |
| `topics.md` | Topic playbooks (career and 創業, wealth and debt, marriage, children and pregnancy, siblings, parents, study and exams, health and lifespan, property, travel and emigration, friends and staff, legal trouble), reading policy, report templates (full, single-topic, timing, multi-method summary) |
