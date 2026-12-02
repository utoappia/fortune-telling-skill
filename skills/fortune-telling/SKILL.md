---
name: fortune-telling
description: >-
  Astrology and divination from computed charts: Western astrology, 八字 BaZi, 紫微斗數, 奇門遁甲; on request 七政四餘, tarot, palmistry. Birth charts, horoscopes, compatibility, the year ahead, best dates, 算命.
license: MIT (LICENSE.txt; data notices in THIRD_PARTY_NOTICES.md)
---

# Fortune-telling skill

Every reading starts from a **computed chart**. Bundled engines do the calculation, in Python (see "Running the engines"). Never
estimate planetary positions, palaces or 局 from memory. Interpretation comes from `references/` files distilled from
the author's library of classical and modern books, with sources cited in each file.


## Running the engines (read first)

The engines are **Python 3.10+, standard library only**: no installs and no network. They live in this skill's folder
(the folder holding this `SKILL.md`; on claude.ai find it with `glob('/mnt/**/fortune-telling/SKILL.md', recursive=True)`
if needed) and run through `run.py` there:

| The docs say | Run |
|---|---|
| `astro <command> …` | `python3 run.py astro <command> …` |
| `cn <command> …` | `python3 run.py cn <command> …` |
| `best-time …` | `python3 run.py best-time …` |
| `tarot <command> …` | `python3 run.py tarot <command> …` |

Output is JSON (`--compact` for one line); errors are `error: …` on stderr with exit code 2. `python3 run.py <engine> help`
lists every command and flag. Charts (`astro wheel`, `cn ziwei-chart`, `cn qimen-chart`, `cn wuyun-chart`): write the
SVG with `--out <file>.svg` into a folder the user can open (`/mnt/user-data/outputs/` on claude.ai) and share it. Most
commands take 1–5 s; keep `best-time` windows to about a month, `conjunctions` to a few pairs and `elect` to a few
weeks. If code cannot run here, tell the user to turn on code execution (on claude.ai: Settings > Capabilities); never
estimate positions, palaces, pillars or 局 from memory.

## Methods

| Method | Folder | Engine | Good for |
|---|---|---|---|
| Western astrology (tropical) | `western-astrology/` → read `GUIDE.md` | `astro` | Personality and life themes, timing (transits, progressions, profections…), relationships, relocation, horary questions, electing dates, world events; a picture of the chart (`astro wheel … --out <file>.svg`, also biwheels for synastry or transits; hand the user the SVG path) |
| 紫微斗數 Zi Wei Dou Shu | `ziwei-doushu/` → read `GUIDE.md` | `cn ziwei` | Life chart by palaces (career, wealth, marriage…), 大限/流年 forecasts, 合盤 compatibility, settling an uncertain birth hour (定盤); a picture of the 命盤 (`cn ziwei-chart … --out <file>.svg`; hand the user the SVG path) |
| 奇門遁甲 Qi Men Dun Jia | `qimen-dunjia/` → read `GUIDE.md` | `cn qimen`, `qimen-select` | Answering a specific question at a moment (占斷: love, money, work, "A or B?", lost things…; also asked remotely or for someone else); choosing a good time and direction (擇時擇方); year/month/day boards (年家/月家/日家, `--scope`); a picture of the board (`cn qimen-chart … --out <file>.svg`; hand the user the SVG path) |
| 八字 BaZi / Four Pillars | `bazi/` → read `GUIDE.md` | `cn bazi` | Character and structure (ten gods, strength, 格局, 用神), 大運 decades and 流年 years, career / wealth / marriage themes, 合婚 compatibility, 生肖 / 本命年 / 犯太歲 year questions, 用神 colours / directions as culture |
| 擇日 almanac day selection (通書 style) | `shared/zeri.md` | `cn zeri` | Picking a good **day** for a wedding, move, trip, opening, contract, treatment or building work (plus, from almanac statistics only: 安床, 訂盟, 入學, 祭祀, 開光, 上樑, 求嗣): 建除, 黃道/黑道, 二十八宿, 沖煞, 神煞, optionally checked against the person's 八字 |
| **Best time (all methods combined)** | `shared/best-time.md` | `best-time` | The generic "when is the best time / day for me to…" question: one ranked list of days (and 時辰) that runs Western `elect`, 奇門 `qimen-select`, 擇日 `zeri`, 八字 and 紫微 day scans and shows each method's score, verdict and reasons side by side, with an agreement count |
| Chinese calendar utilities | `cn help` | `cn calendar\|terms\|lunar` | Lunar date, raw Four Pillars 四柱 (interpretation is in `bazi/`), solar terms |

**World methods** (by default only for questions about the world; for a person only when the user asks for them by name):

| Method | Folder | Engine | Good for |
|---|---|---|---|
| 五運六氣 Five Movements and Six Qi | `wuyun-liuqi/` → read `GUIDE.md` | `cn wuyun`, `wuyun-chart` | A year's or season's climate, natural phenomena, harvests, epidemics and what everyone's health is prone to; 運氣 constitution |
| 太乙神數 Tai Yi | `taiyi-shenshu/` → read `GUIDE.md` | `cn taiyi` | Affairs of state: the ruler against challengers, war and coups, drought, flood and epidemic, regions and eras; a year, month, day or hour plate |
| 梅花易數 Plum Blossom | `meihua-yishu/` → read `GUIDE.md` | `cn meihua` | A hexagram cast for a question at the moment it is asked, from numbers or objects; 天時占 (weather) |
| 六爻 Six Lines (納甲) | `liuyao/` → read `GUIDE.md` | `cn liuyao` | A coin (or yarrow) cast for a question; weather (`--topic rain` / `fine-weather`), markets in one school |
| 風水 Feng shui | `feng-shui/` → read `GUIDE.md` | `cn xuankong`, `bazhai` | Places: the year's and month's flying-star board for a building (玄空), or the board alone for everyone (`--year`, `--month`); 八宅 directions |
| Vedic / Jyotish (sidereal) | `vedic-astrology/` → read `GUIDE.md` | `astro vedic` | Mundane charts (the sidereal Aries ingress, a lunar new year, a nomination) by PVR's and Trivedi's rules; for a person, the jyotish chart and dashas. Never mix sidereal or Vedic material into the Western module |

**On request only** (used only when the user asks for them by name, for a person or the world):

| Method | Folder | Engine | Good for |
|---|---|---|---|
| 七政四餘 Qi Zheng Si Yu (Chinese star astrology) | `qizheng-siyu/` → read `GUIDE.md` | `astro qizheng` | A birth chart of the seven luminaries and four 餘 in the 28 宿 and 12 宮 (classical 授時 frame by default), 命宮/身宮, 化曜, 恩用仇難, 神煞, 格局; 大限/小限/限度 timing for a year (`--year`) |
| Tarot | `tarot/` → read `GUIDE.md` | `tarot` | A question or situation read through a spread (`tarot draw --spread celtic-cross`, `three`, `yes-no` …; `tarot spreads`); the person's own physical draw (`--cards "the tower, 3 of cups R, …"`); Liz Dean's birth, year and day cards. Not a birth chart |
| Palmistry (Western and Indian hasta samudrika) | `palmistry/` → read `GUIDE.md` | none: read from photos of the person's hands, or their answers to the guide's questionnaire | Character, career, relationships, children, health signs (attributed, never pronounced), timing by the line scales |
| Body clock (the 子午流注 meridian clock) | `shared/meridian-clock.md` | none; `cn calendar … --lon L --true-solar` gives the 時辰 | Which channel the tradition assigns to an hour, "why do I wake at 3 a.m.?", 補瀉 timing in plain words. A health topic: report the tradition, never a diagnosis; persistent symptoms go to a doctor |

## Which methods? All the applicable ones

**Default: use every method that applies to the question.** Only when the user names a method (or several) use just
those. Each method is a separate witness, so a reading draws on all of them and then compares their answers.

**A person's reading** uses the methods in the matrix below (Western, 八字, 紫微, 奇門, 擇日). The world methods
(五運六氣, 太乙神數, 梅花易數, 六爻, 風水, Vedic) are not used for a person unless the user asks for them by name.
七政四餘, tarot, palmistry and the body clock are never added on their own: use them only when the user asks for one by name, and then
alongside (or instead of) the others as the user asks.

**A question about the world** (a year, month or day for the world, a country or city, the weather and climate,
epidemics, harvests, markets, wars and politics, events) needs no one's birth chart. 八字 and 紫微 don't read the world.
Charts for a place use the country's capital, or the user's location when the question is about where they live.
**A complete world reading** runs and interprets every item for its period. Read each one by its guide's world section
(named in brackets); one that is run and not interpreted is not done:

| Period | Run and read |
|---|---|
| **Year** | Western: the four `ingress` charts, the year's `eclipses`, the slow-planet `conjunctions` and cycles (`mundane.md` §14) · 五運六氣 `cn wuyun --year Y` (`year-forecasts.md` §4, `seasonal-steps.md`) · 太乙 `cn taiyi --year Y` (`topics.md` §1, §5) · 奇門 年家 `cn qimen --scope year` and the 立春 chart (`method.md` §19) · Vedic: `astro vedic-newyear --year Y`, then the Mesha sankranti and Chaitra new-moon charts with `astro vedic --utc` (`annual-and-mundane.md` §4) · 風水: the year's board, `cn xuankong --year Y` (`feng-shui/GUIDE.md` §4.1) |
| **Month** | Western: the month's lunations and any eclipse (`sky`), read against the season's ingress chart (`mundane.md` §6–7) · 五運六氣 the seasonal step in force, `cn wuyun --date D` (`seasonal-steps.md`) · 太乙 月計 `cn taiyi --ji month` · 奇門 月家 `cn qimen --scope month` (`method.md` §19) · 風水 the month's board, `cn xuankong --month YYYY-MM` (`feng-shui/GUIDE.md` §4.1) |
| **Week** | Western: the week's lunations, stations and ingresses (`sky`), and inner-planet triggers of the year's configurations (`mundane.md` §11) · the month's 奇門 月家 and 太乙 月計 as the background · 太乙 日計 and 奇門 日家 for the days that stand out |
| **Day** | Western: the day's sky and any lunation (`sky`) · 太乙 日計 `cn taiyi --ji day` · 奇門 日家 `cn qimen --scope day` (`method.md` §19) · the 五運六氣 step in force as background |

A specific question (rain, a market, an election, an event) adds one cast for it: a 梅花易數 or 六爻 cast, or a 奇門
question chart. Several periods (a year by month) means the month row for each month.

**Topic × method matrix** (✓ = applies; the cell names the tool and where to read; "—" = the method doesn't address it):

| Topic | Western | 八字 | 紫微 | 奇門 | 擇日 |
|---|---|---|---|---|---|
| Personality, life themes, talents | ✓ `chart` · `natal-synthesis.md` | ✓ `bazi` · ten-gods, 格局 | ✓ `ziwei` · 命/身/福德 | ✓ birth-time chart · `life-and-annual.md` (minority use; say so) | — |
| Year / years ahead | ✓ `forecast`, returns, profections | ✓ 大運/流年, `--year` / `--from --to` · `luck-cycles.md` | ✓ `--target` / `--from --to` 大限/流年 · `timing.md` | ✓ 年運局, 行年, `--scope year` · `life-and-annual.md` | — |
| Relationships, marriage, "when will I meet someone" | ✓ natal 7th/Venus + `relationship-timing.md` | ✓ spouse star, 日支 · `topics.md` §4 | ✓ 夫妻宮 · `topics.md` §4 | ✓ question chart · `topics.md` §3 | — |
| Compatibility of two people | ✓ `synastry`, `composite` | ✓ two charts · `topics.md` §4 | ✓ two charts via 夫妻宮 · `topics.md` §4 | ✓ question chart (乙庚/六合) · `topics.md` §3 | — |
| Career, job, exams | ✓ 10th/6th, MC · transits | ✓ `topics.md` §2, §7 | ✓ 官祿 · `topics.md` §2, §7.2 (exams) | ✓ `topics.md` §2, §12 | — |
| Money, business, investment | ✓ 2nd/8th, lots | ✓ `topics.md` §3 | ✓ 財帛/田宅/福德 · `topics.md` §3 | ✓ `topics.md` §1, §9 | — |
| Health, lifespan, accidents | ✓ `medical.md`, `longevity.md` | ✓ `topics.md` §6 | ✓ 疾厄 · `topics.md` §8 | ✓ `topics.md` §4 | — |
| Children, fertility, pregnancy | ✓ `natal-synthesis.md`, `horary.md` | ✓ `topics.md` §5 | ✓ 子女 · `topics.md` §5 | ✓ `topics.md` §4 | — |
| Parents, siblings, family | ✓ natal houses | ✓ `topics.md` §5 | ✓ 父母/兄弟 · `topics.md` §6–7 | ✓ question chart | — |
| Home, property, relocation, travel | ✓ 4th, `astrocartography` | ✓ 驛馬, 財/印 for property · `shensha.md`, `topics.md` §3, §8 | ✓ 田宅/遷移 · `topics.md` §9–10 | ✓ `topics.md` §1, §5, §11; directions | — |
| Legal trouble | ✓ horary, 7th/12th | ✓ `topics.md` §2 (官非) | ✓ `topics.md` §12 | ✓ `topics.md` §6 | — |
| A specific question now (yes/no, lost item, missing person, outcome) | ✓ `horary` | — | — | ✓ `qimen` question chart · `topics.md` | — |
| "When is the best time / day for me to…" | ✓ `elect --natal` | ✓ day scan | ✓ day scan | ✓ `qimen-select --birth` | ✓ `zeri --birth` |
| "Where should I live / which direction" | ✓ `astrocartography` | (✓) 用神-element direction, a 改運 tradition only · `practical-elements.md`, `topics.md` §8, §11 | ✓ 田宅/遷移 方位 | ✓ `qimen-select --direction`, `topics.md` §11 | ✓ 沖/煞 direction |
| Sun-sign horoscope (no birth data) | ✓ `horoscope --sign` | — | — | — | — |
| The world: a year, season, month or day; weather and climate, epidemics, harvests, a country or city, markets, events | ✓ `ingress`, `conjunctions`, `eclipses`, `sky` · `mundane.md` | — | — | ✓ 年家/月家/日家 boards (`--scope year` / `month` / `day`), question chart · `topics.md` (weather) | — |

**How to run a multi-method reading:**
1. **Collect the data once** that unlocks the most methods: birth date, time (and how reliable it is), place, and
   gender. With a specific question, also record the moment it was asked and where the asker is. If something is
   missing, ask once. Still run every method the available data allows (no birth time → 八字 with three pillars, no
   紫微; no place → no Western houses; no birth data → horary, 奇門 and 擇日 only).
2. **Run each applicable method** with its own guide (`GUIDE.md`) and the topic file the matrix names. Keep each
   method's reasoning in its own terms; don't translate one system's symbols into another's.
3. **Synthesise** into one answer about the person's life (see "Presenting the answer" below). Where the methods
   agree, just state the result. Where they **contradict** each other, say so plainly, naming the methods ("八字
   points to a strong year for money, while Western astrology sees it as a year to hold back"). Never average a
   contradiction away; when one method has a dedicated technique for the topic and another only a general view,
   weigh it accordingly.
4. **Timing questions:** run `best-time` (all five methods at once; every purpose maps onto every
   method, see `shared/best-time.md` §3), then deepen the shortlisted days with each method's own tool (the `command`
   in its output).
5. Year-ahead directions or climate in 奇門 terms: `cn qimen --scope year|month` as background; the hour or day chart
   decides concrete choices.

## Time frames: always let the engine compute the periods (mandatory)

Any question tied to a time ("how is 2027 for me?", "next three years", "March to June", "this month", "on 12 May")
needs the dated periods from the engines. **Run the commands; never work out 立春, 節, Chinese New Year, 大運 or 大限
changes, ages or month boundaries in your head**, and never reuse a period from memory or from an earlier answer.
Quote the `start` / `end` dates the engine returns.

**Each method uses its own year boundary. Use the one that belongs to the method you are reading, and never carry
one method's boundary into another.** The engine applies the right one for each command; your job is to read each
method's periods from its own output and never re-date them.

| Method | Year starts at | Month starts at | Where the dates are | Command for a window |
|---|---|---|---|---|
| 八字 (流年, 流月, 大運; judge each by its `xiji`, never by the ten god alone) | **立春** | each 節 | `annual.period`, `annual.months[]`, `luck.pillars[].startDate/endDate` | `cn bazi … --from D --to D`; `--year Y`; `--day D` |
| 生肖, 犯太歲, 本命年 | **立春** (as 八字; `bazi/references/zodiac-and-taisui.md` §2) | — | `pillars.year` / `annual` | `cn bazi` or `cn calendar` |
| 紫微 (流年, 小限, 流月, 大限) | **正月初一** (Chinese New Year), the books' rule | lunar month (初一) | `horoscope.yearly/minorLimit/monthly/decadal` `start/end` | `cn ziwei … --from D --to D`; `--target D` |
| 奇門 (year pillar, 年家/月家 boards) | **立春** | each 節 | the chart's pillars | `cn qimen --scope year|month` at a moment inside the period |
| 五運六氣 | **大寒** (default; variants in its GUIDE) | the six qi / five movement steps | `yunqiYear`, `zhuQi/keQi/zhuYun/keYun` `start/end` | `cn wuyun --year Y` (both years for a calendar year), `--date D` |
| 太乙神數 | **大雪** (年計 by default; `--year-start` variants) | each 節 (月計) | the plate's `input` and periods | `cn taiyi --year Y`, `--ji month|day|hour --date D` |
| 擇日 (almanac) | **立春** (太歲, 歲破) | each 節 (月破, 建除) | `pillars` per day | `cn zeri --from D --to D` |
| Western | calendar dates; solar return and profection years run **birthday to birthday** | — | dated events in the output | `astro forecast --from D --to D`, `transits`, `return`, `profection` |

So the same date can sit in different "years" in different methods, and that is expected. Example: 10 February
2026 is already in 八字's 丙午 year (立春 was 4 February) and still in 紫微's 乙巳 year (Chinese New Year was 17 February).
Read each method by its own year and its own dates. This is a
difference of calendars, never a contradiction to report.

**The boundary-day rule (all methods):** a period that begins at an exact instant (立春, a 節, a new moon)
begins on the **local date containing that instant, and that whole day belongs to the new period**; the old period
ends the day before. So, in 八字, dates before the 立春 date belong to the **previous** year's 流年 and its dates, and
the 立春 date and everything after it belong to the target year. Example: 立春 2027 falls on 4 February (Taipei), so 1
January to 3 February 2027 is still 2026's 丙午 year, and 丁未 runs from 4 February 2027 to 3 February 2028. In 紫微,
dates before 正月初一 belong to the previous 流年 the same way. Dates are given in the chart's time zone; if the person
now lives elsewhere, add `--period-tz <their zone>` (the boundary date can shift by a day). This day rule is for
periods only: a chart cast at a moment (a birth chart, a 奇門 question chart) uses the exact minute, so a birth on
立春 day before the 節 moment still has the old year pillar (the engine handles this).

**Which window to compute:**
- "How is 2027?" means the **calendar year** unless the user says 流年, 丁未年, the Chinese year or similar. Run
  `--from 2027-01-01 --to 2027-12-31` (八字 and 紫微): each returns both of its 流年 pieces (八字: 2026's up to the
  day before 立春, 2027's after; 紫微: the same around 正月初一). Read both and tell the user plainly where the change falls ("January to 3 February continues last year's
  pattern; from 4 February…"). For "the Chinese year 2027" / "流年 2027", run `--year 2027` and give its dates.
- "Next three years", "until my 40s", "March to June": `--from` / `--to` for exactly that window.
- A single day or "this week": `bazi --day`, `ziwei --target` (they report the 流年/流月 the date falls in).
- Then run the other applicable methods over the same window (`forecast`, 奇門 boards).
- For a calendar year, each method returns its own two pieces: 八字 split at 立春, 紫微 at 正月初一.
  Describe each method's change at its own date; when you merge them into one answer, say the periods by their dates
  rather than by a single "Chinese year".

**In the answer**, give every period with its dates ("from 4 February 2027 to 3 February 2028", "7 November to 6
December"), in the user's time zone, and say which part of the requested window falls in which period.

## Core workflow (all methods)

1. **Clarify** the question (and, only if the user wants it, which methods). Keep it to a single short follow-up if anything is missing; by default use all applicable methods (above).
2. **Intake:**
   - Birth date and clock time, and how reliable that time is.
   - Birthplace. Resolve it with `cn geo --q "<city>"` or `astro geo …`,
     which returns lat/lon and an IANA time zone and works offline with Chinese names too. If the place isn't listed,
     use your knowledge or a web search, and confirm with the user.
   - Gender, for 紫微 and 八字 (it sets the direction of the 八字 大運).
   - **Birth time unknown:** 八字 can still be read from three pillars (`cn bazi --no-hour`); say what is missing.
     紫微 needs the 時辰, so offer 八字 or Western instead, or work out the hour from life events with the user.
   - For horary and 奇門, the asker's current location and the moment the question was asked.
   - **Solar time (Chinese methods):** always pass `--lon`. When `input.timeChecks` reports more than 30 minutes
     between clock and solar time, or warns that the 時辰 changes (typical in western China, Spain or Argentina),
     compute both versions and let the user choose. Don't silently pick one.
   - **Moving house or travel timing:** ask for the direction from the current home (or the destination's
     bearing) and the hours they can actually act, then use `qimen-select --direction … --hours …`.
3. **Compute** with the engines (`astro` / `cn`, and `tarot` when tarot is asked for; see "Running the engines"). For anything tied to a time, compute the dated periods first (see "Time frames" above). Output is JSON. Check the key inputs yourself (UTC
   time, time-zone offset, lunar date, 時辰) to catch data errors.
4. **Interpret** with the method's `GUIDE.md` and only the reference files the question needs. Pick the school or
   convention the guides give (they list the variants); name it only if the user asks how.
5. **Answer** in the user's language, following "Presenting the answer" below.

## Depth: look closely before answering (mandatory)

The user should not have to name a period or a topic to get a detailed reading. A first pass (the year's `forecast`,
the 流年 and 流月, the 大限 and 流年 palaces) only finds where things happen; then look closer:

1. **Zoom in on every notable event.** For each one the first pass turns up (an outer-planet transit to a personal
   point, a station or eclipse on a natal point, a progression or solar arc, a profection or time-lord change; a 忌 or
   喜 流年 / 流月, a 大運 change, 刑沖 with the natal pillars; 化忌 / 化祿 entering a key palace, a 流年 or 流月 landing on
   命, 夫妻, 財帛, 官祿 or 疾厄), run the finer commands for its window: `astro transits` with the fast planets
   (sun, mercury, venus, mars, and the moon for a few days) around the date, `cn bazi --days-from --days-to` and
   `cn ziwei --days-from --days-to` for that month (a whole year can be scanned day by day, up to 366 days), and the
   奇門 month or day board. Pin down the dates the effect peaks and what sets it off.
2. **Cover every area of life without being asked:** relationships and family, friends, career and money, health
   and mood, home, moves and travel, study. For each, say what each method shows and when.
3. **Read what each factor means in the method's references** (the GUIDE's reference index), not from memory, and
   check how the natal chart colours it (a transit means what the natal planet and house it touches mean).
4. **Line the methods up** month by month: where they agree, where they truly contradict, which has the dedicated
   technique for the topic.
5. **Interpret every event, then check nothing important is missing.** Go through the full list of what the engines
   returned for the window (not only the first few or the highest-weighted items) and read each one. Before writing,
   check the draft against that list: every significant event, and every difficulty, has a place in the answer;
   minor items may be folded together or left out.
6. **Then answer concisely, with specifics:** dates or narrow windows rather than seasons, what is likely to happen in
   concrete terms, how strong it is, and what to do, in few words. Name the difficulties as plainly as the good
   periods. Don't hand over an overview with an offer to look closer: look closer first.

## Presenting the answer (mandatory, every method)

Talk about **the result and what the user should care about**, not about how it was derived.

- **Say what it means, not where it comes from.** Write "the next few months ask for patience at work; progress comes
  slowly but sticks", not "Saturn crosses your natal Moon" or "化忌 enters your 官祿宮, so…". No "according to method
  X, because of Y, therefore Z" chains, no planet, star, palace, pillar, gate or ten-god names, no book citations, no
  scores or agreement counts.
- **Give what is useful:** the main themes, what to expect, timing as windows ("mid-May to early June"), good and
  difficult periods, and practical things the user can do. Keep it concise: short, plain sentences; nothing
  important left out (see "Depth"), nothing minor padded in.
- **Only two exceptions:**
  1. **The user asks how** a conclusion was reached ("why?", "which method?", "show me the chart", "what's the
     source?"). Then explain the technical reasons, the methods and the sources, using the guides and references.
  2. **Methods contradict each other** on something that matters. Then name them: "八字 predicts X, while Western
     astrology predicts Y." Give no technical reasons unless asked; just the opposing predictions, and let the user
     weigh them.
- **Only the results.** Don't repeat the birth data, the places or the time zone back (the user knows them), and
  don't list which methods or analyses were run, skipped, left out or unfinished, or which school was used. Finish the
  work instead: every method that applies goes into the answer. If a command or script fails, find out why, fix it and
  run it again (or get the same data with another command). The one exception: when the data itself is in doubt in a
  way that changes the answer (a birth time on a boundary that flips the result), say so in one line or ask.
- Chart images (SVG) are fine to hand over; they don't need explaining unless asked.
- The method guides and references describe readings in technical terms with sources and reasons ("tie each theme
  to 2–3 testimonies", "attributed", "name the book", "name the conventions or school you used"). That is how **you**
  work the chart out. This section decides what the user sees, and it overrides those instructions.

## Reading policy (mandatory, every method)
- **Report what the method says, all topics included.** Death, lifespan, illness, infertility, pregnancy, accidents,
  legal and money questions are answered from the method's own rules and books, like any other topic. Keep the
  tradition's own wording and confidence (e.g. "the chart reads this as a sign of a shorter life"; "it suggests"
  where the books only suggest), and don't soften it into something else or add certainty the books don't claim.
  Name the book or school only when the user asks how the reading was reached, or when traditions contradict each
  other (see "Presenting the answer"). The user decides what to make of it.
- **Every reply carries a reminder** that the reading is for reference only. When the question touches health
  (illness, lifespan, fertility, pregnancy, mental health), also tell the user to consult a doctor or another
  qualified medical professional. For legal or financial decisions, suggest a lawyer or financial adviser. Keep the
  reminder short (one or two sentences), in the user's language, at the end of the reply.
- If someone seems to be in danger or at risk of harming themselves, give that priority over the reading: encourage
  them to contact local emergency services or a crisis line.
- Don't read a third party's chart for private matters such as health or fidelity without their consent. Frame
  compatibility around the asker's own experience.
- **Traditional remedies are reported, not prescribed.** When the books give herbs, formulas, diet, cell salts or
  other treatments (Lilly's herbs, …), pass them on as what the tradition or book prescribes, as written, and always
  add: for reference only; consult a doctor or a licensed practitioner (TCM practitioner, herbalist) before using any
  herb, formula or supplement; never self-medicate; herbs and supplements can interact with medicines and be unsafe in
  pregnancy. Never advise delaying, stopping or replacing medical treatment.
- No fear-based selling of remedies, 化解 or 轉運: present them as cultural traditions.
- Where a method file's older ethics notes say "never predict …" or "not repeated to users", this policy overrides
  them. The topic files still hold useful phrasing and consultation advice.

## Requirements (nothing to download)
- **Runtime:** Python 3.10 or newer, standard library only. No `pip install`, no network: the ephemeris (VSOP87D,
  ELP/MPP02, JPL-fitted small bodies, Yale stars), the gazetteer (`shared/cities/`) and all almanac tables ship in
  the folder.
- **Time zones:** the engines use Python's `zoneinfo` (the system tz database, or the `tzdata` package where there is
  none). If a zone is missing, pass a fixed offset (`--tz +08:00`) and say so.
- **Book references:** the `Sources` tables in `references/`, and mentions of `book-notes/`, `.cache/` or `~/…` files,
  record where each rule comes from in the author's library. Those files are not part of this skill and are never read
  at runtime; the references hold everything the readings need.

## Folder map
```
SKILL.md                     (this router)
run.py                       runs the engines: python3 run.py astro|cn|best-time|tarot …
LICENSE.txt                  MIT; THIRD_PARTY_NOTICES.md: GeoNames (CC BY 4.0), astronomia (MIT), public data
shared/cities/               offline gazetteer (GeoNames, CC BY 4.0), in pieces
shared/cn-engine/py/         Chinese calendar / 紫微 / 奇門 / 八字 / 擇日 / 五運六氣 / 太乙 / 梅花 / 六爻 / 風水 engine (`cn`)
shared/zeri.md               擇日 (almanac day selection): terms, scoring, personal checks, sources, gaps
shared/best-time/py/         best-time orchestrator (`best-time`): runs the engines' day/hour scans and ranks them together
shared/best-time.md          how to read best-time: purpose mapping, normalisation, disagreement, policy
shared/meridian-clock.md     the 子午流注 body clock (on request); no engine
western-astrology/           GUIDE.md, references/; engine/py/ (`astro`: Western, Vedic and 七政四餘 charts)
ziwei-doushu/                GUIDE.md, references/
qimen-dunjia/                GUIDE.md, references/
bazi/                        GUIDE.md, references/
wuyun-liuqi/                 五運六氣 (world by default): GUIDE.md, references/; `cn wuyun`, `cn wuyun-chart`
taiyi-shenshu/               太乙神數 (world by default): GUIDE.md, references/; `cn taiyi`
meihua-yishu/                梅花易數 (world by default): GUIDE.md, references/; `cn meihua`
liuyao/                      六爻 (world by default): GUIDE.md, references/; `cn liuyao`
feng-shui/                   風水 (world by default): GUIDE.md, references/; `cn xuankong`, `cn bazhai`
vedic-astrology/             Vedic / Jyotish (world by default): GUIDE.md, references/; `astro vedic`
qizheng-siyu/                七政四餘 (on request): GUIDE.md, references/; `astro qizheng`
tarot/                       Tarot (on request): GUIDE.md, references/, engine/py/ (`tarot`)
palmistry/                   Palmistry (on request): GUIDE.md, references/; no engine
```
