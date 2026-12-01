# 七政四餘 (Qi Zheng Si Yu, Chinese star astrology) — method guide

> `astro qizheng …` below runs the Western engine (`astro`, see `../SKILL.md`) on its
> ephemeris. It takes coordinates, not a city name: `astro geo --q "<city>"` gives them. The references are in
> `references/`.

**What the method is.** 七政四餘 is the classical Chinese natal astrology of the real sky. The **七政** are the Sun, the
Moon and the five visible planets (日 月 木 火 土 金 水) at their actual positions; the **四餘** are four invisible points:
紫炁 (a uniform 28-year point), 月孛 (the lunar apogee), 羅睺 and 計都 (the lunar nodes). The eleven 曜 are placed in twelve
palaces (宮, named by the branches) and in the 28 lunar mansions (宿), which give each degree a planet of its own (度主).
The 命宮 is found from the Sun's palace and the birth hour (時加太陽，數至卯), the 命度 from the Sun's degree, and the twelve
人事宮 are counted from it. The chart is read by season and sect, by the rulers of the 命 and 身 (宮主, and above all the
度主 of the 果老 school), by the year-stem transformations (化曜), the 神煞, the named 格局 and the 古賦 rules; it is dated by the
洞微 大限 (the 限 moving through the palaces degree by degree over a lifetime), the 流年 transits, the 小限 and 月限. The canon is
《張果星宗》 (the 果老 tradition, compiled by 陸位 in 1593).

**Sources.** Eleven library files, ten works (`../book-notes/qizheng-siyu/`):
- **張果星宗** (題 唐 張果, 明 陸位 輯, 1593), the 民國 集文書局 edition with the 量天尺 tables of 1700–1926: 卷一 alone (`GLXZ1`) and 卷一–十
  bound after 曹仁麟's book (the 合編). The canon: every computation rule, the 神煞 tables, 格局, the 賦, 三辰通載, the 限 and the 鄭氏星案.
- **欧阳彦《圖解古代星象學：果老星宗》** (2010): the 古今圖書集成 text of 卷六–十 with a modern paraphrase.
- **曹仁麟《星度指南》** (1940): a step-by-step manual with a fully positioned 1886 chart and the 乾元秘旨 cases (清, tropical frame).
- **九紫辰**'s five books (c. 2013–2017): 《古今星制之別考》 (用制考: the frame evidence, 授時 data, the 洞微 rule), 《傳習錄》 (25 cases),
  《古賦注》 上 中 下 (the 果老 賦 with their old 注), 《果老星宗入門圖示》 (a beginner's course).
- **萬民英《星學大成》** (明, 30 卷; the 四庫全書 text from Wikisource): the older schools copied whole with 萬民英's notes — 琴堂, 耶律 (十二宮安命論),
  望斗經, 三辰通載 (each star in the 28 宿 and its 宿-degree dignities), 總龜 (the named 格), 碧玉真經, 喬拗, 天機淵微 — and three 卷 of 凡例 (化曜 explained
  as 十神, the 神煞, the 洞微 / 竹羅 / 飛限 systems). It defines 羅 as the node where the Moon goes south (the default) and has eight dated 宋 nativities.
- **林容瑄《七政四余論命》** (Taiwan; tropical, with long copies of 星學大成) and **抱景《講義》 1–3** (modern; one MOIRA chart with every degree).
- The engine spec's chart tests (`.cache/qizheng-spec.md`) decide the frame, the nodes and the 紫炁 model. 楊國正《占星學講義》 in the same folder is
  Western astrology and is not used here.

## 1. When to use it

- **A life reading from a birth moment** — character, career, wealth, marriage, children, health, the course of the life
  and its years — when the birth **time** is known to the 時辰 (the 命宮 changes every two hours, the 命度 with the Sun's
  degree). It answers in the same areas as 八字 and 紫微 and is a separate witness beside them and beside Western natal
  astrology (`../SKILL.md` "Which methods?").
- **Dating:** the 洞微 大限 gives, year by year, the palace, 宿 and degree the life has reached and the natal stars it meets;
  the 流年 transits and the 小限 / 月限 time events inside it. Good for "when", for decades and for turning points.
- **Not for:** a chart without a birth time (no 命宮, no 命度, no 限; give 八字 with three pillars instead); a question about a
  matter now (use horary, 奇門, 梅花易數, tarot); choosing a date (擇日, 奇門); the year's world weather (五運六氣). The books in
  the library hold no 七政 horary or electional method.

## 2. How it relates to Western astrology

Same sky, different reading. Use Western concepts only to explain; never mix the techniques in one chart.

| | 七政四餘 | Western astrology (for comparison) |
|---|---|---|
| Bodies | the seven classical bodies at their real geocentric places; 羅 / 計 = the lunar nodes (default 計都 = **north** node, 羅睺 = south: the pre-清 convention; the 清 books reverse it); 月孛 = the mean lunar apogee (= mean Black Moon Lilith); 紫炁 = no astronomical body | the same seven, plus the outer planets and asteroids (林 and 抱景 add them; the skill does not) |
| Zodiac | **classical: star-fixed and equatorial** — twelve equal arcs of the equator fixed to 宿 degrees (授時 宮界), unequal on the ecliptic; today the 戌 palace (labelled 白羊) begins about 15° into tropical Aries; **清 / 民國: tropical** (the 量天尺) | tropical signs (sidereal in some schools) |
| Mansions | the 28 宿 subdivide every palace; each 宿 has a planet (度主) and its own meanings | none (no lunar-mansion layer in natal practice) |
| Ascendant | **命宮 = Sun's palace + hour, counted to 卯** — a whole-palace "rising" set by the Sun's hour angle on the equator, the same at every latitude; 命度 = the Sun's palace degree carried into the 命宮 | the ecliptic degree on the local eastern horizon |
| Houses | whole palaces from 命 in the same order as Western houses (命 1, 財帛 2, 兄弟 3, 田宅 4, 男女 5, 奴僕 6, 妻妾 7, 疾厄 8, 遷移 9, 官祿 10, 福德 11, 相貌 12) but counted **against** the branch order | house systems from the horizon |
| Rulers | **宮主** = the Ptolemaic domiciles laid on the branches (子丑 土, 寅亥 木, 卯戌 火, 辰酉 金, 巳申 水, 午 日, 未 月); **度主** (the 宿's planet) usually weighs more ("宮主者州，度主者縣") | sign rulers |
| Sect | 晝 stars 日 木 土 水 (+ 炁 計 孛), 夜 stars 月 火 金 羅 | the same diurnal / nocturnal split of the seven, with Mercury on the day side |
| Dignities | 入垣 (domicile), 升殿 (own 宿), 廟 / 旺 / 樂 by 宿 degree, 喜宮, 失陷 — tied to the mansions | domicile, exaltation, triplicity, term, face |
| Relations | by palace: 三方 (trines), 對 (opposition), 四正, 夾, 前後, 迎送, 引從; and **同絡** (the same palace degree in other palaces: exact multiples of 30°) | aspects by degree with orbs |
| Year layer | **化曜** (ten transformations by the year stem) and **神煞** by year stem and branch, from the Chinese calendar | none |
| Timing | **洞微 大限**: the 限 walks the palaces 命 → 相貌 → 福德 → 官祿 … with fixed years per palace (10, 11, 15, 8, 7 …), degree by degree; 小限 one palace a year in the order 命 → 財帛 → 兄弟 (like an annual profection); 月限; 流年 transits | transits, progressions, directions, profections |
| Default frame in the skill | classical star-fixed; `--frame tropical` or `liangtian` for the 清 / 民國 school | tropical (Western module) |

Practical consequences: a planet in tropical early Aries is usually in the 亥 palace here; the 命宮 is often not the Western
rising sign; a Western reading and a 七政 reading of the same chart can disagree, and both are reported in their own terms.

## 3. How it relates to 八字 and 紫微斗數

- **八字** shares the calendar: the year stem gives the 化曜 (曹仁麟 reads them as the 十神 of the year stem — exact for yang
  years only), the stems and branches give the 神煞 (祿, 刃, 天乙, 驛馬, 華蓋 …), 五虎遁 and the 納音 give the chart-derived
  stars and 壽元. The tradition of **星平會海** combines the two (星 = 七政, 平 = 子平): two people with the same 八字 sixty
  years apart have different 星盤 (蔡京 and a 鄭家 child, `references/examples.md` §9). Both have a ten-year-like run, but the
  大限 starts from the Sun's degree, not from the 節 ("其法與子平推大運相同，但子平大運有陰陽順逆，且從節氣起算", 林 p.114).
- **紫微斗數** also sets a 命宮 from the month (here: the Sun's palace) and the hour and has palaces of similar names, but
  its stars are placed by the lunar date and are not in the sky; 七政 reads the real positions. 林容瑄's preface claims 七政
  as the source of 紫微, 鐵板 and 八字 (attributed; not a finding).
- **When to use which:** 七政 when the birth time and place are good and an astronomical second opinion is wanted, or the
  person asks for it; 八字 when only the date (or a rough time) is known; 紫微 for its palace-by-palace detail. In a
  multi-method reading, 七政 is a separate witness: keep its reasoning in its own terms and report contradictions.

## 4. Intake

Ask once, briefly, for what is missing:
1. **Birth date and time** (to the minute if possible; at least the 時辰) and the **place** (city, or latitude / longitude
   and time zone). The engine turns clock time into local apparent solar time; near a 時辰 boundary say that the 命 may
   change.
2. **Sex** (the women's rules read the 夫星, `references/topics.md` §14).
3. **The question** (life overview, a topic, a year) and the year(s) of interest for timing.
4. Optional: which school they follow (classical star-fixed, or the 清 / 民國 tropical 量天尺) and which 羅 / 計 naming.

## 5. Commands

`astro qizheng` runs on the Western engine's ephemeris. It takes the birth moment and coordinates, not a city name: look
the place up first with `astro geo --q "Xiangtan"` (latitude, longitude, time zone). `astro help` lists every option.

```
astro qizheng --date 1893-12-26 --time 08:00 --tz Asia/Shanghai --lat 27.85 --lon 112.9 --text             # natal chart, classical frame (default)
astro qizheng --date 1893-12-26 --time 08:00 --tz Asia/Shanghai --lat 27.85 --lon 112.9 --year 1931 --text # + the 限度, 小限, 月限, 流年 化曜 and 太歲 of 1931
astro qizheng --date 1886-11-06 --time 04:00 --tz Asia/Shanghai --lat 30.0 --lon 120.87 --frame liangtian  # the 民國 量天新尺 (1864 table)
astro qizheng --date 1680-08-10 --time 22:00 --tz Asia/Shanghai --lat 39.9 --lon 116.4 --frame tropical --nodes qing   # 清: 羅 = north node
```

| Option | Values (default first) | Meaning | Reference |
|---|---|---|---|
| `--frame` | `classical` \| `zheng` \| `tropical` \| `liangtian` | classical = 授時 star-fixed equatorial 宮界, RA-based (明 and earlier); zheng = MOIRA 鄭氏恆星制 as reconstructed from the screenshots (equal 30° sidereal palaces with the 授時 宿); tropical = 黃道今制 (tropical palaces, 宿 from the 距星 of date); liangtian = tropical palaces with the 民國 量天新尺 宿 | `chart-and-frames.md` §5–8 |
| `--nodes` | `ming` \| `qing` | ming: 計都 = north node (pre-清); qing: 羅睺 = north node (清 時憲曆) | `siyu.md` §2 |
| `--node` | `mean` \| `true` | lunar node | `siyu.md` §2 |
| `--hour-basis` | `apparent` \| `mean` | solar time for the 時辰 | `chart-and-frames.md` §9 |
| `--ming-rule` | `mao` \| `solstice` | always 卯, or the 二至 rule (辰 / 寅) | `rulers.md` §3 |
| `--ming-period` | `continuous` \| `rows` \| `zhongqi` \| `fixed15` | the 命 period: version B, A, C, D | `timing.md` §3 |
| `--ming-span` | `degree` \| `palace` | the 限 in 命 runs from the 命度, or over all 30° | `timing.md` §3 |
| `--kongwang` | `jia` \| `geng` | 空亡 by the 甲 旬 (陽年 the yang branch, + 半空 = the other branch of the pair; 星學大成) or 張果's 庚-decade table | `shensha.md` §7 |
| `--tianxiong` | `table` \| `verse` | 地雌 3rd / 天雄 9th, or reversed | `shensha.md` §5 |
| `--wenchang` | `verse` \| `table` | 文昌 庚 亥 辛 戌 and 爵星 申 土 亥 火 (the verse = 星學大成 卷一), or 張果's table (庚 戌 辛 亥; 申 火 亥 水) | `shensha.md` §2, §4 |
| `--xiaoxian-change` | `birthday` \| `lichun` | the 小限 changes at the birthday (星學大成; taken as the Sun's return to its birth longitude; `--year` also gives the 小限 before it) or at 立春 | `timing.md` §7 |
| `--lunar-month N` | the 節 month | birth month for the 月限 | `timing.md` §7 |
| `--year Y` | — | adds the 限度 (with the stars it 頂 / 對照 / 三合 / 四正), 小限, 月限, 流年 化曜, 太歲 | `timing.md` |
| `--text` | JSON | the printed table | — |

Output (JSON and text): each 政 / 餘 in 宮 and 宿度 with 留 / 逆 and 廟旺 marks; 命宮, 命度, 身宮; the 12 宮 with their 主; 化曜 by
year stem; 恩用仇難; 神煞; the 大限 table (palace, ages, years); with `--year`, the current 小限, 月限 and 限度. The engine also flags
points on a boundary (岐) and names the frame and node convention in use. Everything else — season, sect, the weight of the 主,
格局, the 古賦 rules, 限 judgements — is the reader's (`references/chart-and-frames.md` §12).

## 6. Reading workflow

1. **Chart.** Run `astro qizheng`; echo the frame, the node convention, the 時辰 and 晝 / 夜 used. Check for 岐 points (命度, 身, the
   主 stars near a boundary) and say when a frame change would move them (`chart-and-frames.md` §4–5, §11).
2. **The 主.** List 命宮主, 命度主, 身主, 身度主 (`references/rulers.md` §5); for a night birth weigh the 身度主 up.
3. **Season and sect** of each 主 and of the 日 and 月 (七政四時論, `references/stars.md` §4; `references/judgement.md` §2–3).
4. **Place of each 主:** palace, 宿, 升殿 / 入垣 / 廟旺 / 失陷 / 斷纏 (`stars.md` §3, §5), 得次 / 失次, 朝陽, motion; its 恩 用 仇
   難 and where they stand (`references/huayao.md` §7–8).
5. **The 命度 and its ties:** 經 / 絡 / 貫 / 串, stars 守 / 沖 / 關 / 拱 the 命, 明頂 / 暗頂 (`rulers.md` §8).
6. **The 四餘:** 餘奴犯主, the 羅計 axis, 截 / 漏, 掩 / 蝕 (`references/siyu.md` §4–5).
7. **化曜 and 神煞:** the year's 化曜 by 管庫, the 神煞 on the 命, 身 and the topic palaces, who "掌" them (`huayao.md` §3–6;
   `references/shensha.md`).
8. **二十四秘法 and 格局:** run the 24 checks (`judgement.md` §5) and look for named 格 with their conditions
   (`references/patterns.md`); a 格 counts only when 得用.
9. **The topic** (`references/topics.md`): the palace, its 主, the 管庫 化曜, the topic star, then the 限 that reaches it.
10. **Timing** (`references/timing.md`): the 大限 table; for each year asked, the 限度 (宮, 宿, 度), what it 頂 / 切照, the 宿's
    element against the 命度's (行度假如, 限度宜忌), the 限宮主 and 限度主, the 流太歲 (填 沖 釣 合) and transits, the 小限 and 月限.
11. **理 over 數.** Weigh, don't add up: "論殺無過於論理"; one transit is never an event by itself.

## 7. Request → reference

| User says… | Read |
|---|---|
| "Read my birth chart / 七政 / 果老星宗" | `rulers.md`, `stars.md`, `judgement.md`, then `patterns.md`, `topics.md` |
| "Which zodiac / why are my signs different from Western?" | `chart-and-frames.md` §3–5; §2 above |
| "What does my 命度 / 宿 mean?" | `xiu-and-palaces.md` §2; `stars.md` §5 |
| "Career / rank / exams" | `topics.md` §2; `huayao.md` §6 |
| "Money / property" | `topics.md` §3; `patterns.md` §8 |
| "Marriage / spouse" (man / woman) | `topics.md` §6 / §14 |
| "Children" | `topics.md` §7 |
| "Health" (policy: see a doctor) | `topics.md` §9 |
| "Parents / siblings" | `topics.md` §4–5 |
| "Character / looks" | `topics.md` §11; `stars.md` §2 |
| "When? Which years are good?" / "this year" | `timing.md` |
| "Am I in a 格?" | `patterns.md` |
| "What is 化曜 / 天祿 / 天官?" | `huayao.md` |
| "What is 紫炁 / 月孛 / 羅睺 / 計都?" | `siyu.md` |
| "What does this 神煞 mean?" | `shensha.md` |
| "Show me how the books read a chart" | `examples.md` |

## 8. Conventions and variants (tell the user when one changes the chart)

| Item | Default | Variants |
|---|---|---|
| Frame | classical 授時 star-fixed equatorial (pre-清, 九紫辰's argument, 41/42 test placements) | MOIRA 鄭氏恆星制 (`--frame zheng`); tropical 黃道今制 (林, 抱景, MOIRA: `--frame tropical`); 民國 量天新尺 (星度指南: `--frame liangtian`) |
| 宿 degree | by right ascension (classical) | ecliptic longitude of the 距星 of date (tropical) |
| 羅 / 計 | 計 = north node, 羅 = south node (星學大成 望斗經 注: at 羅 "月在黃道外", going south) | 羅 = north node (清): `--nodes qing` |
| Node, 月孛 | mean node; mean apogee | true node (MOIRA): `--node true` |
| 紫炁 | 10228-day uniform cycle, MOIRA epoch | 29-year verse; 31-year (抱景) |
| 命宮 | always 卯 | 二至 rule (辰 / 寅 after the solstices: `--ming-rule solstice`); local sunrise, 赤道命度 (not computed) |
| 命度 | the Sun's palace degree | continuous, 1° per 4 minutes (林) |
| Hour | local apparent solar time; 子 = 23:00–01:00 | local mean time: `--hour-basis mean` |
| Year | from 立春 | — |
| 晝 / 夜 | by the hour: 寅–未 晝, 申–丑 夜 | the Sun above / below the horizon |
| 命 period | version B (10 + d/3 + months since 立春), the 限 in 命 from the 命度 | A (3-度 rows; 星學大成 起大限), C (days to the 中氣 ÷ 3 + 10), D (fixed 15; 洞微百六, 琴堂): `--ming-period rows\|zhongqi\|fixed15`; `--ming-span palace` |
| 小限 change | at the birthday (every 星學大成 statement: "小限者是流年生日後交過宮"); the engine takes the Sun's return to its birth longitude, so when the lunar birthday is near the change date say which 小限 applies | at 立春 (張果, 星度指南 give no date): `--xiaoxian-change lichun` |
| 恩用仇難 | 五行 version + the 日 / 月 exceptions; 八殺 宮主 as 難 (八殺) | 古賦注 (仇 = 克我) |
| 天雄 / 地雌 | 地雌 3rd, 天雄 9th from 太歲 | 天雄 3rd: `--tianxiong verse` |
| 空亡 | the 甲 旬, 陽年 the yang branch, 陰年 the yin one, the other branch 半空 (星學大成, 林, 張果's verse; `references/shensha.md` §7) | the 庚-decade table of 張果 卷一: `--kongwang geng` |
| 文昌, 爵星 | the verse = 星學大成 卷一 (文昌 庚 亥, 辛 戌; 爵星 申 土, 亥 火) | 張果 卷一's table: `--wenchang table` |
| 加盤 / 通關 | listed as data, no verdicts | the 琴堂 key |

## 9. Pitfalls

- **Tropical by habit.** The classical frame is star-fixed; most Chinese software and 林 / 抱景 are tropical. Say which frame,
  and never read a 清 book's chart in the classical frame (or the reverse).
- **羅 and 計 swapped.** Check the convention before applying a book's 羅 / 計 rule (pre-清 books: 計 = north node).
- **命宮 from the local ascendant.** The 命 is the 卯 count from the Sun, not the rising sign.
- **Clock time at a 時辰 boundary.** Use apparent solar time; give both 命 if the time is uncertain.
- **The year at 1 January or 春節.** Every year item changes at 立春.
- **宮主 only.** The 果老 school reads the 度主 first; read both.
- **Ignoring the season.** "論星先要論時": the same star means different things in different seasons.
- **Counting 格.** A 格 that is not 得用 is "安身傍鬼"; weigh the 主.
- **One transit = one event.** The books require natal, palace, 限 and 流 to coincide.
- **Outer planets and Western aspects.** Not part of the method; leave them out.
- **The 化曜 as 十神 for a yin year.** They diverge; name the 化曜.

## 10. Delivery, reading policy

- **Results, not technique** (`../SKILL.md` "Presenting the answer"): "a slow start, recognition from the early thirties, a
  difficult stretch around 2031" — not "命度主 金 冬令 失時, 限 入 辰 頂 羅". No 宿 / 化曜 / 格 vocabulary or book names unless the
  user asks how, or another method contradicts on something that matters. Echo the birth data used, the frame, and any
  boundary that could change the result.
- **Reading policy** (`../SKILL.md`): the books' sayings on illness, disability, death, childlessness, divorce and the
  manner of death are given as the tradition's readings, at their own confidence, neither softened nor made more certain.
  Every reply ends with a short reference-only reminder; health questions add: consult a doctor or a qualified medical
  professional; legal and financial decisions: a lawyer or financial adviser. Never advise delaying or refusing treatment;
  no substances or doses; no fear-based selling of remedies. Another person's chart needs their consent for private matters.

## 11. Gaps

- **The 紫炁 epoch** is not in the books (張果's and 星學大成's 積日 have no 曆元); the engine calibrates it on one MOIRA chart. Positions are good
  to a few degrees. 星學大成's 總龜算法 puts all eleven bodies on one 積日, so the epoch could be fitted from the planets (`references/siyu.md` §2.3);
  that fit has not been done (open).
- **Mean or true node** cannot be decided by the palace-level tests.
- **The 鄭氏星案** (40 pillar-only charts) are not yet dated and tested; their wheels are images in the 合編 scan.
- **Tables read from page images** (張果 卷一 神煞, 化曜, 量天尺) and OCR-garbled verses (宿 widths verse, 魁星 / 文昌 / 爵星) are noted
  where they disagree (`shensha.md` §12).
- **No English translation** of 張果星宗 in the library; no 七政 horary or electional text. 星學大成 is in the library only as the 四庫 text: its
  star plates, 量天尺 and 宮度 tables are not transcribed, and its numbers are often miscopied.
- **Modern additions** (林: Uranus, Neptune, Pluto, four asteroids, Western Sun aspects; 抱景: Western sign readings) are not used.

## 12. Reference index

| File | Contents |
|---|---|
| `references/chart-and-frames.md` | What a chart holds; 古度 units; the frame each book uses; the chart tests; the default (classical star-fixed) and why; 授時 宿 widths and 宮界; 推變黃道; the tropical 量天尺 (1864 anchor, widths, precession); hour, 晝夜 and year; 留逆伏遲; 岐; engine vs reader |
| `references/xiu-and-palaces.md` | The 28 宿 (group, 度主, animal, 距星, widths), 宿 meanings and the 宿 as 命度; the 12 地盤 palaces (次, sign label, 分野, 宮主, 卦); 宿 per palace in both frames; 正垣 / 偏垣; the 12 人事宮 with meanings and 七強 / 五弱; 四正, 三方, 前後, 東西, 陰陽宮, 天門; 加盤 / 通關 |
| `references/stars.md` | The eleven 曜 at a glance; each star's nature, needs, images and looks; dignities (入垣, 升殿, 廟旺樂 by 宿, 入廟 / 乘旺, 喜宮, 殿垣, 失陷, 斷纏, 經克緯); 七政四時論 by season; the 28 × 11 grid of the stars in the 宿 (林 / 星學大成) and 星辰妙度歌; 化名 and 躔次喜忌 by palace; stars as people, numbers, illnesses |
| `references/siyu.md` | 紫炁, 月孛, 羅睺, 計都: the node naming question with the evidence, mean / true node, the apogee, the 28-year 紫炁 model; motion and dignities; the 餘奴 doctrine (餘奴犯主, 抗殺, 劃度); the 羅計 axis, 攔截, 掩, 蝕, 截, 漏; each 餘 in reading |
| `references/rulers.md` | 安命 (rule, formula, checks), 命度, the variants and why 卯; 身; the four 主 and the books' weights; judging a 主; the other palaces' 主 (飛, 互垣, 以輕易重); 經 絡 貫 串 守 沖 關 拱, 明頂 / 暗頂; 掌; 三限 主, 九事, 四元 |
| `references/huayao.md` | The 十干化曜 table; 天官 生官 傷官 祿元 仁元; 管庫; each 化曜's rules; 化曜 as 十神 (and the yin-year divergence); 化曜 in reading (星度指南 名論); 恩用仇難 in three versions with the default and the full table; 值難 |
| `references/shensha.md` | Stem stars; 祿 刃 唐符 國印 and 刃度; branch stars; the 駕前 series (天雄 / 地雌 conflict); 歲殿 and other branch rules; 空亡 (庚-decade vs 甲 旬); month stars; 長生 by 納音; chart-derived stars (天元祿 … 卦氣 斗杓) with worked examples; meanings; variants |
| `references/patterns.md` | How the books use 格; 日月 格; 諸星得經; 張果 星格; 先天心法 grades; 入格真偽; 貴, 富, 貧, 賤, 疾 and 壽夭 lists; 至寶論 cases where a 格 failed |
| `references/judgement.md` | Reading orders of the books; season; sect (晝夜, 明晦, 升沉, 五殘星); the relational terms (入門字義); 二十四秘法; 四十二詳論; 生克 subtleties; 命 and 限; the books' warnings |
| `references/topics.md` | The 古賦 rules by topic: how to read a palace; career; wealth; parents; siblings; marriage; children; subordinates; illness; travel; looks and character; longevity and death; religious life; women; the stars in each palace (攔駕經); 星平合參 |
| `references/timing.md` | 洞微 大限 (sequence, years, rates); the four versions of the 命 period; the 限 inside a palace; reading the 限度 (頂, 迎送, 限宮主 / 限度主, 行度假如, 限度宜忌, 三滅關); 流年; 小限, 月限, 童限; 倒限 (剗度 and the rest); 星學大成's other 限 systems (增減, 飛限, 竹羅三限, 急腳); worked timelines |
| `references/examples.md` | Rule examples; the pre-清 frame-test charts; 毛潤之; 曹仁麟's 1886 chart with every 限度; 乾元秘旨 1680 / 1711; 抱景's MOIRA chart; the 25 傳習錄 cases; 入門圖示's cases; 星平合參; the 鄭氏星案 list; 星學大成's 宋 cases and dated sky statements |

## 13. Sources

| Tag | Work | Library file |
|---|---|---|
| 張果 | 《張果星宗》 (題 唐 張果; 明 陸位 輯校, 韓擢 序 1593), 民國 集文書局 edition with 童光韞《訂正量天新尺》: 卷一 (cited by PDF page of `GLXZ1`) and 卷二–十 (cited 合編 卷N) | `GLXZ1.pdf`; `898147418-曹仁麟-张果老-星度指南果老星宗合编.pdf` |
| 星度指南 | 曹仁麟《星度指南》 (1940), bound with the above as 星度指南果老星宗合編 | `898147418-曹仁麟-张果老-星度指南果老星宗合编.pdf` |
| 圖解 | 欧阳彦《圖解古代星象學：果老星宗》 (陝西師範大學出版社 2010), 卷六–十 with 白話 and the 星案 | `779448489-图解古代星象学-果老星宗.pdf` |
| 用制考 | 九紫辰《七政四余古今星制之别考》 (file title 七政四余排盘用制考) | `924890297-七政四余排盘用制考.pdf` |
| 傳習錄 | 九紫辰《七政四余传习录》 | `924890294-七政四余案例传习录.pdf` |
| 古賦注 上 / 中 / 下 | 九紫辰《七政四余古賦注》 上冊, 中, 下 | `924887061-七政四余古赋注-上册.pdf`, `924887056-七政四余古赋注-中.pdf`, `924887094-七政四余古赋注-下.pdf` |
| 入門圖示 | 九紫辰《中國的占星學 七政四余：果老星宗入門圖示》 | `733340774-果老星宗入门图示.pdf` |
| 林 | 林容瑄《七政四余论命》 (象山圖書; its .doc source is the same text) | `825199977-七政四余.pdf` |
| 抱景 | 《抱景七政四余讲义1-3》 | `898161946-抱景七政四余讲义1-3.pdf` |
| 星學大成 | 萬民英《星學大成》 30 卷 (明; 四庫全書本, zh.wikisource text, fetched 2026-11-28), cited by 卷 and section | `wikisource-星學大成.txt` |
| spec | the skill's engine spec and chart tests (`.cache/qizheng-spec.md`); not a book | — |
