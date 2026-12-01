# best-time: one ranked answer to "when is the best time for me to…"

> **Use this file when** someone asks a generic timing question ("when is the best day / time for me to sign, move,
> marry, travel…?") and hasn't named a method. Run `best-time` first. It gives one ranked list with
> every method's reasons side by side. Then go deeper with the method-specific tools (§5).
> `best-time` only aggregates: every score and reason comes from an engine command, and it adds no divination rule.

## Contents
1. Command and flags
2. Output
3. Purpose mapping
4. Normalisation, verdicts, agreement and rank
5. Reading the result; when methods disagree
6. Reading policy
7. How it works; tests

---

## 1. Command and flags

```sh
best-time --from 2026-12-01 --to 2026-12-31 --tz Asia/Taipei --purpose marriage \
    --lat 25.03 --lon 121.56 --hours 09-18 [--granularity hour] [--methods western,qimen,zeri,bazi,ziwei] \
    [--top 10] [--top-hours 3] \
    [--birth-date 1990-03-15 --birth-time 14:30 --birth-tz Asia/Taipei --birth-lat 25.03 --birth-lon 121.56 --sex f]
```

| Flag | Meaning |
|---|---|
| `--from`, `--to` | local dates, inclusive. Up to 62 days with `--granularity day` (the Western `elect` limit), up to 31 days with `hour` (the 奇門 hour-scan limit). |
| `--tz` | zone of the place where the act happens (IANA, `+08:00`, `UTC`, `LMT`). It is passed to every engine. |
| `--purpose` | shared vocabulary (§3), default `general`. |
| `--lat --lon` | place of the act. The Western election needs them (it is skipped without them). `--lon` also goes to 奇門 and 擇日. |
| `--hours HH-HH` | local clock window (start inclusive, end exclusive, may wrap midnight: `22-02`). It limits the Western moments and the 時辰 listed. Use it: otherwise the best Western moment of a day can be 03:00. |
| `--granularity` | `day` (default): ranked days. `hour`: the same ranked days, each with its best 時辰 (`--top-hours`, default 3). |
| `--methods` | subset of `western,qimen,zeri,bazi,ziwei` (default all). |
| `--top` | number of days listed (1–62, default 10). The three lowest-ranked days are always added under `lowest`. |
| birth flags | `--birth-date` (+ `--sex m\|f`, required with it), `--birth-time` (unknown → leave it out), `--birth-tz` (default `--tz`), `--birth-lat --birth-lon` (needed only by the Western radical election). |

How the birth flags reach each engine:

| Method | Flags passed | Without birth data |
|---|---|---|
| Western `elect` | `--natal --birth-date --birth-time` (or `--birth-time-unknown`) `--birth-tz --birth-lat --birth-lon` | ephemeral election (chart only). With a birth date but no birth place, it is not personalised (noted). |
| 奇門 `qimen-select` | `--birth --birth-time --birth-tz --sex` (Stage D: 日干 / 年命 / 行年) | Stages B–C only |
| 擇日 `zeri` | `--birth --birth-time --birth-tz --sex` (personal 八字 checks) | almanac only |
| 八字 `bazi --days-from/--days-to` | `--date --time --tz --lon --sex`, `--no-hour` when the time is unknown | skipped (it is a personal method) |
| 紫微 `ziwei --days-from/--days-to` | `--date --time --tz --lon --gender` | skipped; also skipped without `--birth-time` (紫微 needs the 時辰) |

**Days** run from 23:00 the evening before (子初換日), the same convention as the Chinese engines. The 子時 slot
(23:00–01:00) therefore opens the day, and the Western scan starts at 23:00 on the eve of `--from`.

## 2. Output

```
command, input            the request echoed (lat/lon as given; dayBoundary)
methods.<m>               status: used | skipped (reason) | not requested
                          used: purpose (the engine's own), personal, command (the exact engine call, to rerun for depth),
                          a natal / person / chart summary, verdictBasis, evaluated {days[, hours]}, notes
scale                     the normalisation, verdict, combined, agreement and rank rules (§4), in words
evaluated                 days in the window
days[]                    best first: rank, date, combined, agreement, methods{<m>: …}, hours[] (granularity hour)
lowest[]                  the three lowest-ranked days, worst first (compact)
policy[]                  reminders to pass on (§6)
note                      only when no method could score the request
```

Each `methods.<m>` entry inside a day or hour always starts with **`raw`** (the engine's own score, unchanged),
**`norm`** (0–100, §4) and **`verdict`** (`good` / `neutral` / `bad` / `rejected`), followed by that engine's own fields:

| Method | Day fields | Hour fields |
|---|---|---|
| western | `at` (the best `elect` moment of the day, local), `natalScore`, `reasons` (every + and −, natal ones tagged with their source), `moonNext` | the same, for the best moment in the 時辰 |
| qimen | `board` (局), `pillar` (day 干支), `flags` (board-level), `personFlags`, best `direction` / `palace` / `gate` / `star` / `deity`, `recommended`, `mark`, `reasons` (of that direction) | the same from the 時家 board (`pillar` = hour 干支) |
| zeri | `rating`, `jianchu`, `huangdao`, `xiu`, `chong`, `reasons`, `personFlags` | `ganzhi`, `god` when the 時辰 is in `goodHours`; otherwise a reason line |
| bazi | `rating`, `ganzhi`, `stemTenGod`, `branchTenGod`, `flags`, `reasons` | the 流時 `ganzhi`, ten gods, `reasons` |
| ziwei | `rating`, `ganzhi`, `dailyNatalPalace`, `sihua`, `reasons` | none (the scan has no hours) |

`agreement` = `{good, neutral, bad, of, goodBy[], badBy[], rejectedBy[]}`.

## 3. Purpose mapping

One shared vocabulary, mapped onto each engine's own purposes. **Every method runs for every purpose** (the skill uses
all applicable methods unless the user names one). Where an engine has no purpose that fits, the nearest one is used
(*italic* below) and `methods.<m>.notes` says so. Use `--methods` only when the user asks for specific methods.

| `--purpose` | Western `elect` | 奇門 `qimen-select` | 擇日 `zeri` | 八字 `bazi` | 紫微 `ziwei` |
|---|---|---|---|---|---|
| `general` | (no `--purpose`: generic factors only) | `general` (any 吉門) | `general` | `general` | `general` (命宮) |
| `marriage` (wedding, engagement) | `marriage` | `romance` (休門) | `marriage` 嫁娶 | `marriage` | `marriage` (夫妻) |
| `romance` (dating, proposal, relationship) | `relationship` | `romance` | *`general`* (嫁娶 is the wedding itself) | `marriage` | `marriage` (夫妻) |
| `move` (moving house) | `move` | `move` | `move` 移徙/入宅 | `move` | `property` (田宅) |
| `travel` | `travel` | `travel` | `travel` 出行 | `travel` | `travel` (遷移) |
| `business` (opening, launch) | `business` | `business` | `opening` 開市 | `money` | `career` (官祿) |
| `contract` (signing, deal) | `contract` | `contract` | `contract` 立券/交易 | `general` | *`career`* (官祿/事業) |
| `money` (investment, loan, purchase) | `money` | `money` | *`contract`* 立券/交易 | `money` | `money` (財帛) |
| `job` (interview, new post) | `job` | `job` | *`general`* | `career` | `career` (官祿) |
| `exam` (exam, study, application) | `study` | `exam` | *`general`* | `exam` | `study` (官祿) |
| `legal` (filing, hearing) | `legal` | `legal` | *`general`* | *`general`* | *`career`* (官祿, where 官非 is read) |
| `property` (buying/selling real estate) | `property` | *`move`* (生門, timing-selection.md §9.5) | `contract` 立券/交易 | *`money`* (財) | `property` (田宅) |
| `medical` (elective treatment) | `--for-house 8` (electional.md §8.0) | *`general`* (生門 by hand, §9.5) | `medical` 求醫/治病 | *`general`* | `health` (疾厄) |
| `construction` (ground-breaking, renovation) | `--for-house 4` (electional.md §8.0) | *`general`* | `construction` 動土/修造 | *`general`* | *`property`* (田宅) |

Judgement calls (all listed in the output notes):
- 八字 `contract` → `general`: `bazi/GUIDE.md` sends "a good day for me to sign" to the general personal day score.
- `business` → 八字 `money` (財/食傷) and 紫微 `career` (官祿 = 事業).
- `move` → 紫微 田宅 (home), not 遷移 (going out).
- The *italic* fallbacks: the nearest purpose or palace, or the general day quality when nothing is closer. Weigh
  a fallback method's verdict below a method with a dedicated purpose when they disagree (§5).
- Western `medical` / `construction` use the `--for-house` stand-ins that `electional.md` §8.0 names. The purpose
  rules (§8.5 surgery, construction) still need checking by hand.
- Methods are skipped only for missing data: Western needs `--lat/--lon`; 八字 and 紫微 need birth data; 紫微 needs
  the birth time. Ask for the missing data rather than dropping the method.
- Burial and funeral dates are not offered: `zeri` has no 葬課 source, and the other engines have no such purpose.

## 4. Normalisation, verdicts, agreement and rank

The engines score on different, open-ended additive scales (a Western day's best moment often scores around +10, an
擇日 day a few points either side of 0). `best-time` keeps every raw score and adds a common scale.

- **`norm` (0–100): percentile within the window.** For each method separately, `norm` is the percentile rank of the
  unit's raw score among all units that method scored in this window (days, or 時辰 slots for hours). Ties share
  the average rank: `round(100 × (below + (equal − 1) / 2) / (n − 1))`. A population of one gives 50. Units the
  engine **rejects** (擇日 忌 days; 奇門 days or hours missing from the engine's candidates) get 0 and are left out of
  the population. The scale is relative: 100 means "this method's best in this window", not "excellent".
- **`verdict`**: from the engine's own judgement wherever it gives one:
  - 擇日: rating 吉 → good, 平 → neutral, 凶 → bad, 忌 → rejected (zeri.md §3). Hours: listed in `goodHours` → good,
    otherwise bad (zeri.md §5).
  - 八字, 紫微 (days): rating 吉 (≥ 3) → good, 凶 (≤ −2) → bad, else neutral.
  - 奇門: good when the engine marks the best direction `recommended` (吉門 or purpose gate, ≥ 6) **and** the
    candidate total is ≥ 6 (timing-selection.md §5 "minimum to recommend"). Rejected when missing from the
    candidates (五不遇時, 天網四張, or no usable direction). Otherwise neutral.
  - Western, and 八字 hours (no rating in the engine): **relative**, `norm` ≥ 75 → good, ≤ 25 → bad. Each method's
    `verdictBasis` field states which rule applies.
- **`combined`**: the rounded mean of the `norm`s of the methods that scored the unit, all methods weighted equally.
- **`agreement`**: how many methods call the unit good / neutral / bad (rejected counts as bad), with their names.
- **Rank**: units rejected by fewer methods come first, then higher `combined`, then more good minus bad
  verdicts, then the earlier date (or 時辰).

## 5. Reading the result; when methods disagree

1. **Present the days, not the machinery** (`../SKILL.md`, "Presenting the answer"). Use `agreement` to decide which
   days to recommend; tell the user the recommended days and hours and any practical caveats, without scores,
   agreement counts or `reasons`. Give those only when the user asks why.
2. **A rejection is a rule of that method.** 擇日 rejects 歲破/月破/四離/四絕 days outright (「諸事不宜」), and 奇門
   drops 五不遇時 hours. The rank pushes such units down. If the user prefers another method, say which tradition
   rejects the day rather than hiding it (the "why" on request).
3. **`norm` is window-relative.** In a poor window the top day can still carry 凶 ratings. Check `verdict` and
   `rating` (absolute where the engine has them) before calling a day "good".
4. **When methods contradict each other, say so** by name ("擇日 rules this day out, while 奇門 favours it"), not
   something to average away.
   Each method's own guide says what weighs most within it:
   - Western: the natal promise comes first. An election cannot rescue what the nativity or current directions
     deny (electional.md §1). Read the top 3–5 moments by hand (§8 by purpose).
   - 八字 and 紫微: a day only triggers what the 大運/流年 (大限/流年) already promise (bazi `luck-cycles.md` §4.1, §5;
     紫微 `timing.md` §3, §9). Read those layers before trusting a day score.
   - 奇門: within 奇門 the finer scope wins: 「日吉不如時吉」 (qimen-dunjia method.md §19). The hour board can redeem
     a middling 日家 day.
   - 擇日 is almanac lore that ranks days; it does not decide them (zeri.md §3).
   If the user follows one tradition, let that tradition decide and use the others as colour.
5. **Go deeper with the method tools** for the 1–3 days you shortlist. `methods.<m>.command` is the exact engine
   call, so you can rerun it and widen it:
   - Western: `elect` with `--top` and narrower `--from/--to`, then `moon-void` and `hours`.
   - 奇門: `qimen-select` on the chosen day for hour × direction, adding `--direction` if the direction is fixed.
   - 擇日: `zeri --shichen`.
   - 八字: `bazi --day D --hours`.
   - 紫微: `ziwei --target D --daily --hours`.
6. **Practicalities.** Use `--hours` to keep to waking or business hours. Western `at` is the best moment of the day,
   to the nearest 20 minutes. 奇門 directions are bearings from the starting point.

## 6. Reading policy

`policy[]` carries the reminders to pass on:
- Every reply says the reading is for **reference only**.
- `--purpose medical`: **the doctor sets medical and surgical dates.** Use the ranking only to choose among dates the
  medical team already considers safe. Never suggest delaying, refusing or changing treatment for a date
  (`western-astrology/references/electional.md` §1, `medical.md` §0). Close with a doctor referral.
- Health in any other question: suggest a doctor. For `contract`, `money`, `legal`, `property` and `business`, also
  suggest a lawyer or financial adviser.
- The full policy is in `../SKILL.md` ("Reading policy").

## 7. How it works

`best-time` is a thin orchestrator: it runs the other engines' scans in-process (`astro elect`, `cn qimen-select`,
`cn zeri`, `cn bazi` and `cn ziwei` day scans) with the same arguments, parses their JSON, then merges, normalises and
ranks. An engine error is passed on: the engine's `error: …` line, then `error: <method> engine failed (<command>)`,
exit 2. Runtime is roughly 2–7 s for a week; a 62-day window with the Western method takes 20–35 s, and a 31-day
`--granularity hour` window with Western about 17–25 s.
