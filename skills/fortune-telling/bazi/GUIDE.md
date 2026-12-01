# 八字 (BaZi, Four Pillars, 子平) — method guide

The calculator is `cn bazi` (`cn help` lists its flags). The knowledge files in `references/` are distilled from the author's library:
陸致極《八字命理學基礎教程》(the systematic textbook, default for most rules), 林國雄《子平八字命理》, the
classics 子平真詮 (with a modern 格局派 commentary), 三命通會 and 淵海子平 (with 李峰's commentary), the training
compendium《八字培訓資料：命局、大運、流年作用關係》, 云博《道家八字秘法》, the statistical critique《破繹八字》, and
two short health sources (《八字看病方法》, 程佩 et al.《從生辰八字看臟腑疾病》). Sources are cited inside each file;
the full list is in §8.

**School framing.** 《八字培訓資料》 is a course text of the 李涵辰 ("涵辰", 新派) school: it calls its method
"涵辰八字預測體系" and names 李涵辰 as the founder of its doctrines (pp.94, 99); 云博 uses the same scheme. Its rules
(月令 ≈ 50% of strength and the month "hurt twice", 墓庫 roots only for same-polarity stems, the 辰丑 / 未戌 earth
rules, a void month replaced by the year branch, 虛實, 反斷) belong to **that school** and are not consensus. The
references label them "涵辰" and contrast them with 子平真詮 (格局派: the month's god is the 用神, roots matter more
than season) and with 陸 (multi-viewpoint, the default here). See the schools table in
`references/strength-and-useful-god.md`.

## 1. Workflow
1. **Intake.** You need:
   - the birth date and clock time, how reliable the time is, and the place or time zone;
   - the **sex**, which sets the direction of the 大運 (陽年男 / 陰年女 run forward);
   - the year the person is asking about, if any (`--year`).

   Resolve the place with `cn geo --q <city>` and always pass `--lon`. Tell the user the 時辰 you used.
   - **Solar time.** The books disagree: 《破繹八字》 says clock time must be corrected for longitude, the equation
     of time and daylight saving before the hour pillar is right; 林國雄 says to use the recorded clock time as it is
     (daylight saving and time zone included). 陸致極 does not discuss it; his worked examples simply use the
     recorded time. Default: the civil clock.
     When `input.timeChecks` reports more than 30 minutes, or warns that the 時辰 may change, run the chart with and
     without `--true-solar`, show both hour pillars and let the user choose.
   - **子時.** Default 子初換日: 23:00 starts the next day (培訓資料, 云博). 林國雄 uses 夜子時 (23:00–24:00 keeps
     the day pillar, the hour stem moves on): `--late-zi`. Between 23:00 and 01:00, show both.
   - **Time unknown.** Run with `--no-hour` (三柱 reading: year, month and day only). Say that the hour pillar
     (children, later life, part of the strength judgement) is missing. 《破繹八字》 notes three pillars already
     carry most of the information; you can also test candidate hours against past events with the user
     (procedure: run each candidate 時辰 and score it against dated events, `references/topics.md` §1).
     The library also carries hour-rectification folklore (培訓資料 pp.29–30: birth order by hour group, face shape,
     hair whorls, moles, finger length, number of siblings, posture at birth, build and voice, and which parent died
     first by the early / middle / late third of the 時辰). Give it as the course's folk rules if asked (details in
     `references/topics.md` §1); checking past events with the user is more reliable.
2. **Compute.**
   `cn bazi --date YYYY-MM-DD --time HH:MM --tz <zone> --lon <deg> --sex m|f [--year YYYY | --from D --to D] [--period-tz Z] [--luck-count 10]`.
   Check `pillars[].ganzhi` and `input` (UTC, offset, effective time) with the user.
3. **Read the natal chart** in this order (陸致極's flow; details in `references/strength-and-useful-god.md`):
   1. 日主 (`dayMaster`) and 月令 (`monthCommand`: season, element states, 人元司令);
   2. 強弱 (`strength`): 得令, roots (得地), helpers (得助), the weighted score, and any special-structure candidate;
   3. 調候 (`usefulGodCandidates.tiaohou`): the 寒暖燥濕 score and the 窮通寶鑑 stems for this 日主 and month;
   4. 格局 (`pattern`): what the month branch makes of the chart (check 會支, then 成敗 / 救應 / 相神 and how 清 and
      有力 the structure is); treat any named 外格 a user mentions with `classical-patterns.md`;
   5. 用神 / 喜忌: weigh the candidates (扶抑, 調候, 通關, 病藥, or 順勢 for 從/專旺) and pick one, saying why;
   6. 刑沖會合 (`interactions`), then the ten gods by position (`ten-gods.md`), then 神煞 last (`shensha.md`).
4. **Time it.** `luck` (大運) and `annual` (流年 + 12 流月) — read with `references/luck-cycles.md`.
   **Every period has engine dates; quote them and never compute boundaries yourself** (`../SKILL.md` "Time
   frames"). The 流年 runs from the 立春 date to the day before the next 立春 (`annual.period`); each 流月 from its 節
   date (`annual.months[].start/end`); each 大運 from `luck.pillars[].startDate` to `endDate`. A boundary day belongs
   to the new period; dates before the 立春 date belong to the previous year's 流年. For any window (a calendar year,
   "March to June", "the next three years") run `--from D --to D`: `periods.years` / `periods.months` /
   `periods.luck` list every period overlapping it, with `overlapStart` / `overlapEnd`, so a calendar year comes back
   as two 流年 pieces. Add `--period-tz <zone>` when the person now lives in another time zone. The 用神 you chose
   decides whether a period is supportive; the interaction lists show what is activated.
   **Judge every 大運 / 流年 / 流月 you report as 喜 or 忌 for this chart — never by its ten god alone.** Each carries
   `xiji` {stem, branch, stemRole, branchRole, lean, weight}: the 扶抑 role of its stem and branch and which half
   dominates by `pillarType` (`luck-cycles.md` §3.2). Start from `lean`, then adjust for the 用神 you actually chose
   (if 調候, 通關 or 從/專旺 overrides 扶抑, re-judge the roles yourself), the `flags` (調候忌運, 十干敗亡, 太歲 rules) and
   the clashes / combinations. The same ten god can be good for one chart and bad for another: a 劫財 period helps a
   weak day master and robs a strong one. `xiji` is `null` for a 中和 chart: judge by 格局, 調候 and the interactions.
   For a day or hour (流日 / 流時) add `--day DATE [--hours]`, or rank a window with `--days-from D --days-to D
   --purpose …` (`luck-cycles.md` §4.1); read those only inside the 大運 / 流年 picture.
5. **Deliver.** Use the topic playbooks and stance in `references/topics.md`. Name the conventions you used (time,
   子時, 用神 method), and end with the reference-only reminder (§6).

## 2. Request → command → reference

| User says… | Run | Read |
|---|---|---|
| "排八字 / what's my BaZi / Four Pillars?" | `bazi --sex …` | `fundamentals.md`, `ten-gods.md` |
| "Am I 身強 or 身弱? What is my 用神 / 喜用神?" | `bazi` | `strength-and-useful-god.md` |
| "What is my 格局 / do I have a special pattern (從格, 化格, 專旺)?" | `bazi` | `strength-and-useful-god.md` §4–5 |
| "My app says I have 飛天祿馬 / 拱祿 / 魁罡 / 六乙鼠貴 / 金白水清…" | `bazi` | `classical-patterns.md`, then `strength-and-useful-god.md` §4 |
| "How is this year / next year / this decade?" | calendar year or any window: `bazi … --from YYYY-01-01 --to YYYY-12-31` (both 流年 pieces, dated); the Chinese year / 流年 itself: `bazi … --year YYYY` | `luck-cycles.md` |
| "When will I marry / change job / move?" (應期) | `bazi … --year` for each candidate year | `luck-cycles.md` §6, `topics.md` §9 |
| "Which day this month is good for me (signing, money, an exam, a trip, a wedding matter)?" | `bazi … --days-from D --days-to D --purpose general\|marriage\|travel\|move\|money\|career\|exam [--top N] [--hours]` | `luck-cycles.md` §4.1, §5–6, §9; `topics.md` §9 (pair it with `cn zeri` for the almanac side) |
| "How is this particular day / which hour of it?" (流日 / 流時) | `bazi … --day YYYY-MM-DD [--hours] [--purpose …]` | `luck-cycles.md` §4.1 |
| "Career / money / marriage / children / parents / health?" | `bazi` (+ `--year`) | `topics.md` |
| "Will I be rich? Salary or business? Why do I keep losing money? When will money come?" | `bazi` (+ `--year`, `--purpose money` for days) | `topics.md` §3 (level, 正財 / 偏財, loss and debt, timing); end with the financial-adviser reminder |
| "Am I good at studying? Will I pass this exam / get the degree? Which year?" | `bazi … --year` (+ `--purpose exam`) | `topics.md` §7 (印 / 食傷 / 官, 傷官佩印, 文昌 / 學堂, exam timing) |
| "What will my partner be like (looks, character, age, where we meet)? Early or late marriage? How many marriages?" | `bazi` (+ `--year`) | `topics.md` §4 (describing the partner; early / late; number of marriages); the asker's own chart only |
| "Should I move / emigrate / travel? Which direction? When?" | `bazi … --year` (+ `--purpose move\|travel`; `cn zeri` for the day) | `topics.md` §8 (驛馬, branch clashes, 用神 direction, timing); `practical-elements.md` §4 |
| "What colour / direction / number / industry / place is lucky for me?" | `bazi` (read `usefulGodCandidates`) | `practical-elements.md` (culture only); industries `topics.md` §2 |
| "Will I have children / a son? Is the baby a boy?" | `bazi` | `topics.md` §5, `ten-gods.md` §4.1 |
| "Illness / accident / lawsuit / prison risk?" | `bazi … --year` | `topics.md` §6 (health, accidents), §2 (官災, 牢獄) |
| "How long will I live / when is my danger year?" (壽元) | `bazi` (+ `--year`) | `luck-cycles.md` §9.1, §7 (先天死關), §6 |
| "What does 天乙貴人 / 桃花 / 驛馬 / 華蓋 / 空亡 mean in my chart?" | `bazi` (`pillars[].shensha`, `void`) | `shensha.md` |
| "What does 七殺 / 傷官 / 偏印 mean for me?" | `bazi` | `ten-gods.md` |
| "I don't know my birth time" / "Can you work out my hour from my life events?" | `bazi --no-hour …`, then `bazi --time HH:MM` per candidate 時辰 (+ `--year` for event years) | §1 above; `topics.md` §1 (procedure, what the books say) |
| "I'm 屬馬 — how is 2027 for me? / Is this my 本命年? / Do I 犯太歲?" | `cn calendar --date … --time … --tz …` (check the 立春 animal); with a birth date `bazi … --year YYYY [--no-hour]` (`annual.flags`, `annual.interactions` 年支–歲支) | `zodiac-and-taisui.md` §2–4, then `luck-cycles.md` §6 |
| "Are 鼠 and 馬 compatible? / which 生肖 suits me?" | — (year branches only; `cn calendar` to confirm each animal) | `zodiac-and-taisui.md` §5, then offer `compatibility.md` |
| "Are we compatible? / 合婚 / is he or she right for me?" | `bazi --sex …` for each person (with consent; `--luck-count 10`) | `compatibility.md` §1–3, §7; `topics.md` §4 |
| "Is this a good business partner / how do my child and I get along?" | `bazi` for each (with consent) | `compatibility.md` §6 |
| "Pick a good day (wedding, move, opening, trip, signing, 安床, 訂盟, 入學, 祭祀, 開光, 上樑, 求嗣…) / is this date lucky for me?" | `cn zeri --from … --to … --tz … --purpose … --birth DATE [--birth-time] --sex …` (`--shichen` for hours) | `../shared/zeri.md` (day vs 年支/日支 沖刑害合, 用神 day, 天乙/祿 days; §3.1 for the purposes scored from almanac statistics only) |
| "Just the pillars / lunar date" | `cn calendar …` | — |
| "Check against another app / a book" | `bazi` | `worked-examples.md`, §4 below |

## 3. Reading the JSON
- **`input`**: UTC, `tzOffsetMinutes`, `localDate`, `timeMode`, `effectiveTime`, `timeChecks`, `ziHourRule`,
  `hourKnown`, `options` (the variant flags in force, §4). Read the warnings first.
- **`pillars[]`** (year, month, day, hour; three entries with `--no-hour`):
  - `ganzhi`, `stem`, `branch`, their elements and 陰陽;
  - `tenGod`: the stem's ten god relative to the day stem (`日主` for the day pillar);
  - `hiddenStems[]`: 藏干 with `tenGod`, `role` (本氣 / 中氣 / 餘氣) and the `weight` used for counting;
  - `lifeStage`: the day master's 十二長生 stage on this branch; `selfLifeStage`: the pillar's own stem on its branch
    (自坐);
  - `nayin`; `void` (branch is 空亡 for the day's 旬), `voidByYear` (空亡 for the year's 旬);
  - `shensha[]`: `{name, basis}`; basis says what it was looked up from (日干, 年干, 日支, 年支, 月支, 日柱).
- **`dayMaster`**: stem, element, 陰陽, `seasonState` (旺 相 休 囚 死 in the birth month).
- **`monthCommand`**: month branch, `season` (季 = the earth months 辰未戌丑), `elementStates` for all five elements,
  the 節 that opened the month, `daysSinceJie`, and `siling` (人元司令: which hidden stem rules on the birth day by
  the 淵海子平 day split; `--siling rhyme|sanming` for the other tables, `source` names the one used).
- **`elementCounts`**: `visible` (8 characters: stems + branch elements), `withHidden` (stems + weighted hidden
  stems), `weighted` (month branch ×3, day branch ×1.5), `weightedPercent`, `tenGodGroups` (比劫 食傷 財 官殺 印,
  day master excluded) and the `scheme` text. The weights are an engine convention (see
  `strength-and-useful-god.md` §2), not a book table.
- **`strength`**: `deLing`, `roots[]` (branches holding the day master's element, with role and 長生 stage),
  `helperStems[]` (比劫/印 stems), `supportWeight`, `opposeWeight`, `percent` (日主同方 share), `grade` (陸致極's
  nine grades 極強 … 極弱), `verdict` (身強 / 中和 / 身弱), `monthVoid` (+ `monthVoidNote`: the 涵辰 school would
  read the chart differently; `--strength hanchen` recomputes the weights its way) and `specialCandidates[]` (專旺,
  從強, 從弱, 化氣; each with `status` and the `conditions` checked; 化氣 entries also carry `contested` (爭合),
  `jealous` (妒合 stems) and `juComplete` (the 化神's 局 in the branches)).
- **`pattern`**: `monthMainTenGod` and `candidates[]` (name + basis), in 子平真詮's order: 建祿 / 陽刃 / 月劫;
  月令本氣透干 (or a same-element stem: 壬 透 counts for 辰's 癸); 中氣/餘氣透干 (same rule); then **會支** (the month
  branch in a 三合 / 半合 whose 旺 branch is present, e.g. 甲 born 辰 with 子 → water 印); only when none applies the
  本氣未透. Several candidates = 兼格 or a choice to make (`strength-and-useful-god.md` §4.1).
- **`usefulGodCandidates`**: `fuyi` (favourable / unfavourable elements with ten-god group and reason), `tiaohou`
  (窮通寶鑑 stems with presence 透干 / 藏支 / 無, `climateScore`, `climate`, `avoidLuckStems` = luck stems that 合 or
  剋 a 調候 stem), `tongguan` (only when two large opposing
  elements clash), `bingyao` (only when one element exceeds 40%), `note` when a special structure is flagged. These
  are **candidates**: you choose and explain.
- **`interactions[]`**: natal 天干五合, 天干相沖, 地支六合, 三合 / 半合, 三會, 六沖, 相刑 / 三刑 / 自刑, 六害, 六破,
  each with `members` (年干, 月支 …), `chars`, `element` for combinations and `adjacent` (neighbouring pillars
  interact most strongly).
- **`interactionResolution`** (`--resolve`): the same relations in the order the pillars "arrive" (年月, +日, +時;
  子平易 pp.76–77) and, for each 沖 / 刑, the combinations that bind one of its members (會合解沖 candidates). It
  lists; you decide which relation holds (`fundamentals.md` §8).
- **`virtualBranches`** (`--gongjia`): 拱 (三合 ends) / 夾 (one branch apart) between two adjacent pillars with the
  same stem, with the virtual branch, its hidden ten gods, labels 拱祿 / 拱貴 / 夾丘, `filled` (填實) and `void`.
- **`luck`**: `direction` (順/逆) and `rule`, the 節 used, `startOffset` {years, months, days, hours}, `startDate`,
  `handover` (the app-style "逢乙、庚年 M月D日交運" label, Gregorian date) and `pillars[]`: `ganzhi`, `stemTenGod`,
  `branchTenGod`, `hiddenTenGods`, `lifeStage`, `nayin`, `pillarType` (干支同氣 / 上生下 / 下生上 / 蓋頭 / 截腳,
  `luck-cycles.md` §3.2), `startYear`, `endYear`, `startAge` (completed years), `startAgeNominal` (虛歲, as most
  software prints it), `interactions` with the natal chart (labels 運干 / 運支), `pillarRelations` (伏吟, 天剋地沖
  against a natal pillar) and `flags` (十干敗亡 when the day master is 很弱 or weaker; 調候忌運; 先天死關 on the sixth
  大運 — present in every chart, weigh it as `luck-cycles.md` §7 says).
- **`annual`** (`--year`, default the current year): 流年 `ganzhi` (from 立春), ten gods, `pillarType`, `minorLuck`
  (that year's 小運), `luckPillar` in force that year, `interactions` (歲干 / 歲支 with the natal chart and the current
  大運), `pillarRelations`, `flags` (伏吟, 反吟 = 天剋地沖 on the day pillar, 歲運並臨, 值太歲, 沖太歲, 歲傷日干,
  日犯歲君, 運剋歲, 晦氣 with the definition named — 淵海 天合地合 or 三命 干合, 陽刃沖合歲君 with full / halved weight;
  `luck-cycles.md` §6) and `months[]` (12 流月 from 立春, each with its 節 start time and ten gods).
- **`minorLuck`**: 小運 for 虛歲 1 up to the first 大運 (hour method by default, `--xiaoyun fixed` for 丙寅 / 壬申; the
  hour method needs the birth hour).
- **`day`** (`--day YYYY-MM-DD`; `--year` then defaults to that day's 流年): the 流日 `ganzhi` and ten gods, the
  `yearPillar` / `monthPillar` / `luckPillar` in force that day (流年/流月 at the end of the date in the birth zone, 大運
  by its exact start date), `interactions` (流日干 / 流日支 against the natal chart, 運, 歲 and 流月), `pillarRelations`
  (伏吟 / 天剋地沖 against each natal pillar and luck / annual / monthly), `shensha` (天乙貴人, 文昌, 祿神, 羊刃, 驛馬,
  桃花, 紅鸞, 天喜 that the day brings), `flags` (伏吟 / 反吟, 歲破日, 月破日, 天剋地沖 or 伏吟 with 大運 / 流年 / 流月,
  歲運並臨), `score`, `rating` (吉 ≥ 3, 凶 ≤ −2) and `reasons` (each with its weight and source), `rules` and
  `sources`. `--hours` adds the 12 流時 (`hours[]`: 干支 by 五鼠遁, clock window, ten gods, score, reasons).
  `--purpose` adds the topic stars (money 財/食傷, career 官殺/印, exam 印/官殺 + 文昌, marriage the spouse star + 桃花 /
  紅鸞 / 天喜, travel / move 驛馬).
- **`dayScan`** (`--days-from D --days-to D`, up to 366 days, `--top N` default 10): instead of the chart, the output
  is `input`, `natal` (pillars, day master, 扶抑 elements, 天乙貴人, 祿), `dayScan.days` (best first, the same fields
  as `day` without `interactions`) and `dayScan.lowest` (five worst with their flags). The scores are ranking aids:
  put the 大運 / 流年 picture first and present days as fine-tuning within it (reasons only on request).

## 4. Conventions and variants (tell the user when one matters)

| Item | Default (engine) | Alternatives in the library |
|---|---|---|
| Year / month boundary | 立春 / each 節 (all books) | — |
| Day boundary | 子初換日 at 23:00 (培訓資料, 云博) | 夜子時: `--late-zi` (林國雄) |
| Clock | civil clock (林; 陸 is silent) | true solar time `--time-mode true-solar --lon` (`--true-solar` for short; 破繹八字 insists on longitude + EoT + DST correction); mean solar time `--time-mode mean-solar --lon` (longitude only) |
| Southern-hemisphere births | standard 節氣 months, unreversed (the sun's longitude sets the month everywhere) | **the library is silent** on reversing seasons: no book discusses a southern 月令. 林 (p.198) only treats Australia as "south" (= fire) for direction. Two modern practices exist, neither book-sourced: keep the northern 節氣 months (what the engine does), or swap the month branch for its opposite (寅 ↔ 申 …) to match local seasons; some also reverse the 調候 judgement. Name the convention if the user raises it |
| 藏干 | 淵海子平 table (陸 表3.4; identical in 培訓資料) | 陸's 司令 table also puts 丙 in 午 (output as `siling`, not as a hidden stem) |
| 十二長生 | 陽順陰逆, 戊 with 丙, 己 with 丁 (火土同宮) | 陰陽同生同死 (淵海 原文 p.124): `--changsheng tongsheng`; 陸 uses only six stages (生 祿 旺 餘氣 墓 絕) and calls 陰生陽死 disputed; 林 rarely uses 長生 |
| 人元司令 | 淵海 分日用事 (陸 表3.3) | 淵海 rhyme 午 丙→丁→己: `--siling rhyme`; 三命 7/5/18 table: `--siling sanming` |
| 陽刃 | yang stems only (陸 ch.3/7, 子平真詮) | 林: yin stems too, one before 祿 (乙寅 丁巳 己巳 辛申 癸亥); 陸 表8.1: one after 祿 (乙辰 丁未 己未 辛戌 癸丑) |
| 戊 in 午 month | reported as 陽刃格 with a note | many authors do not count it (陸 ch.7) |
| 起運 | exact minutes to the 節, 3 days = 1 year, 360-day years (陸's worked example; lunar-javascript sect 2) | whole days + 時辰 (1 時辰 = 10 days; 林, 云博, 培訓資料; lunar-javascript sect 1): differs in years/months in ~18% of charts, in the start year ~1% |
| Age | `startAge` completed years (陸: modern practice) and `startAgeNominal` 虛歲 | — |
| 大運 reading | whole pillar for ten years, stem leaning to the first five, branch to the last five (陸) | stem 5 years then branch 5 years (older practice quoted by 陸); 大運重地支 (培訓資料, after 三命通會) |
| Strength | weighted score + 陸's nine grades | 陸's counting diagram; 涵辰 school (培訓資料, 云博): 月令 ≈ half of the strength, day branch next, month "hurt" n times; 子平真詮: roots outweigh season (得時不旺，失時不弱) |
| 空亡 in strength | not used (陸: a void favourable branch is weakened); `strength.monthVoid` flags a void month | 涵辰: a void month / hour branch counts as absent; the year branch replaces a void month (`--strength hanchen`) |
| 格局 selection | 子平真詮 透干會支: 本氣 → 中氣 / 餘氣 透干 (same-element stems count), then 會支, then 本氣未透 | some authors always take the 本氣; 三命 tends to pick the 財官 among the month's hidden stems |
| Meaning of "用神" | the helpful element (扶抑 / 調候 / 通關 / 病藥 / 順勢) | 子平真詮: the month's god itself (= the 格), helped by a 相神. Say which sense you use |
| 用神 choice | candidates from 扶抑, 調候, 通關, 病藥, 順勢 | 陸: decide by the chart's main problem; 培訓資料 (涵辰): 用神 = whatever makes the chart work, 調候 often first in extreme seasons; the 子平真詮 commentator rejects 調候 |
| Named 外格 | not computed (only 專旺 / 從 / 化氣 candidates) | 三命通會 / 淵海子平 catalogues; 子平真詮 and 李峰 reject most (`classical-patterns.md`) |
| 伏吟 / 反吟 | same 干支 / 天剋地沖, against each natal pillar (day pillar named) | 林: by the year branch only (same branch = 伏吟, clashing branch = 返吟) |
| 天乙貴人 | 甲戊庚 丑未, 乙己 子申, 丙丁 亥酉, 辛 午寅, 壬癸 巳卯 (陸 表8.1) | the 庚辛 午寅 rhyme (`--guiren rhyme`); 陽貴 for day births, 陰貴 for night births (`--guiren split`; engine: 卯–申 時辰 = 晝) |
| 紅豔煞 | 乙 午 (陸 表8.1) | 三命: 戊 子, 壬 巳 (`--hongyan sanming`); 乙 申 (林) |
| 小運 | hour method (培訓資料, 李峰, 三命's 醉醒子) | fixed 丙寅 / 壬申 (淵海 原文, 三命 古法): `--xiaoyun fixed` |
| 午未合 | element 土 | some texts say 火 or 日月合 (no element) |

## 5. Caveats to keep in view
- **Same chart, different lives.** There are only 518,400 combinations of four pillars (破繹; 陸 pp.41, 44 counts early
  and late 子 separately, 561,600, doubled to 1,123,200 by the sex-dependent luck direction); in the last century every
  時辰 produced thousands of people with the same chart. A chart describes a pattern or type, not a fate
  (《破繹八字》, quoting 梁湘潤). The classics agree: 三命通會 (§4.3) says birthplace (each element is 得地 in
  different provinces) and the weather and day or night at birth make identical 八字 differ, so "貴賤壽夭難以八字拘".
- **Twins.** The chart cannot separate twins. Traditional folklore (三命通會 §7.4) judges by the early or late part of
  the 時辰 and by the yin/yang of the day and hour (yang favours the elder, yin the younger), or by the direction each
  faced at birth. Present it only as folklore.
- **Strength is a judgement call.** Under strict 得令 + 得地 + 得勢 tests only about 1% of possible charts are
  身強; real 專旺 charts are almost non-existent; in a database of about 70,000 notable people, 格局 type showed no
  link to achievement (《破繹八字》). Present 強弱, 格局 and 用神 as reasoned opinions, not measurements.
- **Single-factor rules mislead.** 神煞, 十二長生, 空亡 and palace-by-palace sayings tested poorly in the
  《破繹八字》 sample; 林國雄 himself says he rarely uses them. Use them as colour, never as the main reason.
- **The engine does not choose for you.** Its weights, thresholds and special-structure checks are a transparent
  starting point. Override them when the books' qualitative rules (墓庫, 合化, 虛實, adjacency) point elsewhere, and
  say so.
- **Health from a chart is crude** by the health sources' own account (程佩 et al.: "粗略"); the books' illness rules
  are in `topics.md` §6.

## 6. Reading policy
- Follow the reading policy in `../SKILL.md`. All topics are answered: the books' own judgements (剋夫 / 剋妻, 剋子,
  children's number and sex, pregnancy, 夭折, death years and 先天死關, illness, accidents, 官災 and 牢獄) are reported
  when asked, at the confidence the books claim; source, school and the dissent the references record are given when
  the user asks how, or when they change the answer. Presentation follows `../SKILL.md`, "Presenting the answer". Where to find them: `topics.md` §2, §4–6; `luck-cycles.md` §6–7, §9.1; `ten-gods.md` §3–4;
  `classical-patterns.md` §3.
- End each reply with a short reference-only reminder; for health, lifespan, fertility or pregnancy add "consult a
  doctor", for legal or money decisions a lawyer or financial adviser.
- If someone seems to be in danger or at risk of harming themselves, point them to emergency services or a crisis line
  before anything else.
- For a third party's chart (partner, child, parent, boss), private matters such as health or lifespan only with
  their consent; keep compatibility to the asker's own experience.
- Not done: advice to delay or refuse medical treatment, prescribing substances (remedies the books give are reported as
  tradition with the framing in `../SKILL.md`), choosing birth or caesarean dates,
  selling remedies. 改運 / 化解 are cultural practices only; no fear-based selling. See `topics.md` §11 and
  `references/practical-elements.md`.

## 7. Reference index

| File | Contents |
|---|---|
| `references/fundamentals.md` | 干支, 五行 生剋 and excess rules, 旺相休囚死, 藏干 and 司令, 十二長生, 祿刃, 寒暖燥濕, 合沖刑害破, 化氣 conditions, 納音, 空亡 |
| `references/ten-gods.md` | 十神 derivation and table, meanings (strengths and pitfalls), classical handling and outcome readings (傷官見官, 劫財 / 敗財, 刃), 六親 for men and women (children's sex conventions, parents' loss), palaces, social roles |
| `references/strength-and-useful-god.md` | schools (格局派 / 陸 / 涵辰), 得令/得地/得助 and their variants, 強弱 grades and the engine scheme, 調候 (窮通寶鑑 table, 子平真詮 maxims), 格局 (透干會支, 成敗, 救應, 相神, 純雜, 有情/有力, 雜氣), 從/專旺/化氣/兩神成象, 用神 steps, school differences |
| `references/classical-patterns.md` | named 外格 from 淵海子平 / 三命通會 / 子平真詮 (飛天祿馬, 倒沖, 拱祿, 鼠貴, 朝陽, 魁罡, 金白水清 …): condition, spoilers, classical vs modern verdict; 神趣八法 |
| `references/luck-cycles.md` | 大運 direction and 起運, 流年/流月, 命局-大運-流年 rules, 相神 and 墓 luck, 伏吟/反吟, 歲運並臨, 天剋地沖, 先天死關, 十干敗亡, 應期, lifespan and death years (壽元, 夭折) |
| `references/shensha.md` | 神煞 lookup rules, meanings, variants and how much weight each book gives them |
| `references/topics.md` | Unknown birth hour (fixing it from life events), career, lawsuits and prison, wealth (levels, 正財 / 偏財, loss and debt, timing), marriage (剋夫 / 剋妻, 女命 格, describing the partner, early / late, number of marriages), children (count, sex, pregnancy, infants' 關煞), family, health, injury and accidents (臟腑 rules from 三命, 看病, 程佩, 云博, 培訓資料), study and exams, moving / travel / emigration, timing; report template; stance |
| `references/zodiac-and-taisui.md` | Year-only questions: 生肖 by 立春, 太歲 relations (值 沖 刑 害 破 合) with a lookup table and what the books support, year-branch matching (合婚大忌歌 and its critics), no 生肖 personality in the library, 安太歲 as culture |
| `references/compatibility.md` | 合婚 and other pairings: consent and framing, two-chart engine workflow and JSON fields, 用神 exchange, day-stem / branch rules (培訓資料 法訣), strength and 硬配, luck alignment, year pillars, which traditional methods the library has, worked couple, partners / parent–child, report pattern |
| `references/practical-elements.md` | 用神 in daily life, as culture: element → direction, season, colour, numbers (河圖 vs 培訓資料), hours, places to live, house / bed / desk orientation, the sixteen 後天改命 methods (培訓資料 ch.21); how to answer "what is lucky for me?" from `usefulGodCandidates`; the books' own cautions |
| `references/worked-examples.md` | Book charts reproduced with engine output (陸's 大運 example, 毛澤東, 胡適, 杜月笙, 張作霖, 南懷瑾) |

## 8. Sources
- 陸致極《八字命理學基礎教程》, 圓方出版社, Hong Kong 2016 (306 pp). Chapters 3–10 (structure analysis, 調候,
  格局, 形象, 神煞, 大運/流年), 11–13 (六親, 財官, health). Cited as 陸.
- 林國雄《子平八字命理》(原名《子平命理八字新論》), 圓方出版社 (260 pp). Cited as 林.
- 沈孝瞻《子平真詮》 with the modern 格局派 commentary of 子平易 (逻辑命理系列 原文精解, 296 pp). Cited as 子平真詮.
- 萬民英《三命通會》 (Ming; 精美排版 edition). Cited as 三命通會 / 三命 with section numbers.
- 徐升 編《淵海子平》音義評註, 李峰 注譯 (海南出版社 2002). Cited as 淵海子平 (原文) and 淵海 李峰 (commentary).
- 《八字培訓資料：命局、大運、流年作用關係》, anonymous course notes of the 李涵辰 (涵辰) school (217 pp, simplified
  Chinese). Cited as 培訓資料; its school-specific rules are labelled 涵辰.
- 云博《道家八字秘法》, 2008 (282 pp; mainland 新派 with the same 月令 = 50% scheme). Cited as 云博.
- Aaron, Cecilia, Harold《破繹八字》, 1st ed. 2017 (202 pp): deductive versus inductive testing of 子平 theory on
  about 70,000 notable people. Cited as 破繹.
- 《八字看病方法》 (2-page chart); 程佩, 沈秋蓮, 史周薇, 胡素敏「從生辰八字看臟腑疾病——大數據時代命理健康研究」,
  《中國中醫藥現代遠程教育》21(6), 2023.
- Validation oracle (software, not an authority): lunar-javascript `EightChar`; see
  `../shared/cn-engine/tests/oracles/README.md`.
