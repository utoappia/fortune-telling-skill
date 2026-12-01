# 太乙神數 (Tai Yi Shen Shu) — method guide

> `cn taiyi …` below runs the Chinese engine (`cn`, see `../SKILL.md`); `cn help` lists its flags. The
> references are in `references/`.

**What the method is.** 太乙神數 is the oldest of the three 式 (三式: 太乙, 奇門, 六壬) and the one made for **the state**. A
神 called 太乙 (identified with Jupiter, 歲星) walks the eight outer palaces of a nine-palace square, three years per palace;
the count runs from a 上元 epoch about ten million years ago (積年), so every year, month, day and hour has one of 72
arrangements (局). On each 局 two "eyes" stand on a ring of sixteen positions: **文昌**, the host's eye (主: the ruler, the
home side, the one who holds), and **始擊**, the guest's eye (客: challengers, rebels, foreign powers, the one who moves
first). From each eye the palace numbers are summed up to 太乙 (主算, 客算); the units give each side's great and deputy
generals (大將, 參將). The relations of these eight figures to 太乙 and to each other (掩, 迫, 擊, 關, 囚, 格, 對, 挾, 杜) and
the qualities of the sums (和 or 不和, long or short, complete or missing 天 / 地 / 人) are read as the year's fortune for the
realm: the ruler's safety, ministers' loyalty, war, rebellion, drought and flood, epidemic, harvest. Slow year-moving 神
(君基, 臣基, 民基, 五福, the calamity 神 天乙 / 地乙 / 值符 / 四神, 大游, 小游), a 240-year door cycle, regional 分野 and two
hexagram clocks (one line of a 64-卦 sequence lasts 24 or 36 years) add the dynastic layer. A short 命法 applies parts of it
to a birth.

**What it is for, honestly.** It is a **state-level, macro method**: a country's or the world's year, war and peace,
rulers and regimes, weather and disaster, regions, long periods. Its book reads hundreds of dated years from 秦 to 明 that
way. **Personal use is secondary**: the 命法 is short, partly garbled, and its central step (placing sixteen stars in the
twelve palaces) cannot be computed from the book. For a person's life use 八字, 紫微 or Western; for a question now, 奇門,
梅花, 六爻 or horary.

**Sources.** Two books.
- **統宗**: 《太乙神數》 (此書係《太乙數統宗大全》原版), an anonymous Qing compilation (序 by 李自明, 乾隆乙卯 1795; 重訂 羅集福
  1780), 罹軒 點校, 中州古籍出版社 1993, cited as **統宗 PDF N**. It quotes 《經》, 王希明, 張良, 李淳風, 宋琨, 樂產 and 郭璞. It is
  complete enough to compute. The core was reimplemented and checked against both printed 72-局 tables (all 144 plates
  reproduce once the misprints are corrected) and its dated examples (25 of 28 year plates reproduce exactly or up to one
  printed slip). Note: `../book-notes/taiyi-shenshu/anon-taiyi-shenshu-tongzong-daquan.md`.
- **金鏡**: its main source, 王希明《太乙金鏡式經》 (唐 開元, with 宋 景祐 additions; 四庫全書本), cited as **金鏡 卷 n**. Its
  rules are the 統宗's, and its own 72-局 tables agree with the engine in 850 of 864 cells. Its own numbers settle several
  of the 統宗's open points (§6): the day anchor, the month basis, the 陰局 文昌 start, 天內 / 天外, the 五福 offset and the
  hour count. Note: `../book-notes/taiyi-shenshu/wang-ximing-taiyi-jinjing-shijing.md`.

**Not the other 太乙s.** 太乙天符 in 五運六氣 is a year type; the 太乙 of 九宮八風 (靈樞) is a different walker; the 太乙 among the 九宮貴神 uses the 洛書 numbering. Do not mix them with this method.

## 1. When to use it

- **"The year ahead" for the world, a country or a region**: what the year holds for government and stability, war or
  conflict, coups and leaders' falls, drought / flood / fire, earthquakes, epidemics, harvests; which months are most
  dangerous; whether the period favours incumbents (主) or challengers (客). `references/topics.md` §1–6.
- **Long periods**: where an era stands in the 運卦 (the present line, 無妄 九五, runs 1996–2031), how long a regime lasts,
  the 陽九 / 百六 cycles. `references/regions-and-hexagrams.md` §3.
- **A confrontation now** (the book's 時計: will the other side come, is the message true, who wins a clash, will the
  fugitive be caught): `references/topics.md` §3, §8. Say it is a state method applied to a smaller matter.
- **A birth**, only if asked for 太乙 specifically: the computable parts (`references/nativity.md`), next to 八字 / 紫微.
- **Not for**: a person's character or life course as the main reading; markets (the book has none); medical decisions;
  picking a personal date (prefer 擇日 / 奇門; the 太乙 日計 is a state method).

### How it complements 五運六氣 and mundane astrology (the world's year)

| Method | Reads | Strength | Grain |
|---|---|---|---|
| **太乙** | the realm: ruler vs challengers, war, coups, regions, dynastic periods; weather only as drought / flood / fire / earthquake / epidemic | politics, conflict, who holds and who breaks; a 2,000-year book of dated political "驗" | a year (and 月 / 日 / 時 plates); 分野 by palace |
| **五運六氣** (`../wuyun-liuqi/GUIDE.md`) | climate and health: the year's 運, 司天 / 在泉, six seasonal steps, epidemics, organs | weather and disease by season, with remedies | a year in six steps of about 60 days |
| **Mundane astrology** (`../western-astrology/references/mundane.md`) | nations' charts, ingresses, eclipses, outer-planet cycles, markets | named countries and leaders, exact timing, markets | days to centuries, any place on earth |

For "what does 2027 hold for the world?" run all three (Western mundane: `astro ingress`, `conjunctions`, `eclipses`; 五運六氣: `cn wuyun --year Y`;
add `cn taiyi --year Y`). Let 太乙 speak on government, conflict and the incumbents' position; 五運六氣 on climate and health;
mundane astrology on countries, leaders, exact dates and markets. Where they agree (e.g. a 太乙 重陽 drought year and a
五運六氣 火 year), say so; where they disagree, give both, each in its own terms.

## 2. Intake

Ask once, briefly, for what is missing:
1. **Which year or moment.** The 太乙 year runs from **大雪** (about 7 December) to the next 大雪 (`computation.md` §4): a
   question asked in late December about "next year" may already be in the new 太乙 year. Echo the year boundary used.
2. **Whose fortune**: the world, a country (which), a region or city, a side in a conflict (who moved first: that side is
   the 客), or a person.
3. **For a 月 / 日 / 時 plate**: the date, time and time zone (the moment of asking for 時計 questions).
4. **For a birth** (only if asked): date, time, place / time zone, sex (the direction of the 命宮 count and the periods
   depends on 陽男 / 陰女).

## 3. Reading workflow (a year)

1. **Compute**: `cn taiyi --year Y`. Note the convention echo (epoch, year boundary).
2. **The plate** (`references/judgement.md` §9): 太乙's palace, its class (絕陽 / 絕陰 / 絕氣 / 易氣), 天內 or 天外 (helps 主 or
   客), and the year's 考治 role (理天, 理地, 理人).
3. **Conditions**, strongest first: 掩 → 擊 → 囚 / 關 → 格 / 對 → 迫 → 挾 → 杜; compound 四郭固 / 四郭杜 (`judgement.md` §1).
4. **The 算**: 主算 then 客算 (and 定算): 和 / 不和, grade, 長 / 短, 三才 against the 考治 role, 五音, 單 / 孤, 重陽 / 重陰
   (`judgement.md` §2).
5. **太歲格太乙** and 太陰 (`judgement.md` §7).
6. **Who is favoured**: 主 vs 客 (`topics.md` §3.2).
7. **The year 神**: 三基, 五福, 天乙 / 地乙 / 值符 / 四神, 大游 / 小游, with any two in one place; the 值事門 on 太乙; 九星
   (`references/year-spirits.md`).
8. **Where**: the palaces' and branches' 分野; 主 eyes act where they stand, 客 eyes on the opposite palace
   (`references/regions-and-hexagrams.md` §1–2).
9. **When in the year**: 歲中災廢月日 (`topics.md` §5).
10. **The long clocks**: the 運卦 line and the 流年值卦 (`regions-and-hexagrams.md` §3–4).
11. **Weigh** as the book does: "三才算和而無囚迫擊, 所主為輕"; a 和, long, complete 算 softens; a 不和, short, defective 算
    sharpens. Compare with the book's dated years of the same 局 (`references/examples.md`; e.g. 局 55 = 2026 = 秦二世's 掩
    year).

## 4. Request → command → reference

| User says… | Run | Read |
|---|---|---|
| "What does 2027 hold for the world / for China / for my country?" | `cn taiyi --year 2027` (+ Western mundane and `cn wuyun --year 2027`) | `topics.md` §1, `judgement.md` §9, `year-spirits.md`, `regions-and-hexagrams.md` §1 |
| "Will there be war / a coup / will the leader fall?" | `cn taiyi --year Y` | `topics.md` §2–3; `judgement.md` §1, §7 |
| "Drought, floods, earthquakes, epidemic this year?" | `cn taiyi --year Y` (+ `cn wuyun --year Y`) | `topics.md` §4 |
| "Which months of the year are dangerous?" | `cn taiyi --year Y` | `topics.md` §5 |
| "What era are we in? / how long will this regime last?" | `cn taiyi --year Y` | `regions-and-hexagrams.md` §3, §6; `topics.md` §5 |
| "This month / this season for the country" | `cn taiyi --ji month --date D --tz Z` | `judgement.md`; `topics.md` §1 |
| "Who wins this confrontation? / will they come? / is the message true?" | `cn taiyi --ji hour --date D --time T --tz Z` | `topics.md` §3, §8 |
| "Read my birth with 太乙" | `cn taiyi --ming --date D --time T --tz Z --sex m` | `nativity.md` |
| "How is a 太乙 plate computed? / check this number" | `cn taiyi --year Y` | `computation.md`; `tables.md` |
| "Show me how the book read history" | — | `examples.md` |

## 5. Commands

`cn taiyi` (Chinese engine; the flags below are the interface the engine implements; `cn help` has the final list,
including the options for each open convention of §6).

```
cn taiyi --year 2027                                              # 年計: 積年, 紀/元/局, plate, conditions, 算 qualities, year 神, 卦 periods
cn taiyi --ji month --date 2026-11-28 --tz Asia/Shanghai          # 月計 (the month by 節)
cn taiyi --ji day --date 2026-11-28 --tz Asia/Shanghai            # 日計 (day anchor: see §6)
cn taiyi --ji hour --date 2026-11-28 --time 15:10 --tz Asia/Shanghai   # 時計 (陰局 after 夏至; the continuous 甲子-hour count, §6)
cn taiyi --ming --date 1990-05-17 --time 08:30 --tz Asia/Taipei --sex m --year 2027   # 命法: the computable parts (+ that year's 限 and 卦)
cn taiyi --ju 55                                                  # one 局 of the 立成 tables (--dun yin for the 陰局, --branch for 定目)
```

Output (JSON, plus a text form): 積年; 紀, 元, 局 and 遁; 太乙's palace; 文昌; 計神; 始擊; 主 / 客 / 定 算 with 大將 and 參將; the
named conditions; the 算 qualities; the year 神 with years in place; 八門值事, 九星; the 運卦 and 流年值卦. With `--ming`: 命宮,
身宮, the twelve palaces, 百六 受氣 and 大 / 小限, 陽九限, 出身卦 / 流年卦 / 月卦 / 日卦, 飛祿 / 飛馬. Without the engine, a year plate
can be read straight from `references/tables.md` (局 = (Y + 10,153,917) mod 72, remainder 0 = 72).

## 6. Conventions and open questions (tell the user when one changes the plate)

| Item | Default | Alternatives (engine option) | Where |
|---|---|---|---|
| 積年 epoch | Y + 10,153,917 (統宗; 金鏡's own figures for 724 and 1034 agree) | 10,157,917, which the 統宗's 前言 attributes to 金鏡 but which no 金鏡 figure supports (every 局 shifts by 40); 10,153,977 (淘金歌) (`--epoch tongzong\|qianyan\|taojin`; `jinjing` is the old name of `qianyan`) | `computation.md` §2 |
| Year boundary | 大雪 (the 子 month: "建子為正") | 冬至; 立春; lunar new year, as most modern software (`--year-start daxue\|dongzhi\|lichun\|cny`) | §4 |
| Month boundary | by 節 (settled: 金鏡 "若有閏月只以逐月節氣時刻為正") | lunar month (`--month-basis jie\|lunar`) | §4 |
| Day anchor (settled) | 正德五年正月初七 甲子 (1510) = 第一紀 局 1, as the 統宗 states; 金鏡's 梁天監三年 (504) day count gives the same plate | the 統宗's own 上元 積日 constants, 240 days apart, which the 統宗 rejects and 金鏡's example refutes (`--day-anchor zhengde\|shangyuan`) | §4 |
| Hour count | the continuous 甲子-hour count: 張良's rule in 金鏡, 金鏡's fuller formula and all five worked hour plates of both books fit it | restart at the latest solstice day (the 統宗's sentence, which drops 金鏡's 二至時數 term) (`--hour-count jiazi\|solstice`) | §4 |
| Day start | 23:00 (子時) | 00:00 (`--late-zi`) | §4 |
| 陰遁 | 時計 only, after 夏至 | 日計 too, as some modern schools (`--day-dun yang\|solstice`) | §3 |
| 掩 | 始擊 only (文昌 in 太乙's palace = 囚, as 金鏡 says; the 統宗 also says 關) | 文昌 too, after one sentence of 釋掩 (`--yan-rule shiji\|wenchang`) | `judgement.md` §1 |
| 天內 / 天外 (settled) | 1 8 3 4 helps 主, 9 2 7 6 helps 客 (both books' 《經》; 金鏡 卷四, 卷六; the engine's "side" field) | — | `judgement.md` §3.3 |
| 五福 (settled) | 盈差 115 from 金鏡's 甲寅 上元: passes 624 (統宗) and 724 (金鏡) | — (the printed 250 fails both) | `year-spirits.md` §1 |
| 大游天目 | 盈差 16 from 金鏡's 甲寅 上元, one position a year | a 12-year step (216-year cycle) as 金鏡's constants imply: the engine prints it as `大游天目 12年`. No example in either book: the step is open | `year-spirits.md` §7 |
| 時計 doors | 陽 開 休 生 傷, 陰 杜 景 死 驚 (統宗) | 金鏡: four doors per 遁, 陽 開 生 驚 休, 陰 杜 死 傷 景, 30 時 each from the 甲 days (`--hour-doors tongzong\|jinjing`) | `year-spirits.md` §4 |
| **命法 star placement (not computable)** | not placed | — (the book never says which 計 places the sixteen stars or how palaces become branches) | `nativity.md` §1 |
| 命法 base 計 | the birth-day 日計 ("當生日計身命"); the engine also prints the birth's 年 and 時 plates | the birth-year plate | `nativity.md` §1 |
| 陽九限 stem | the birth month's stem (the text: "取當生之月") | the 受氣 stem, as for 百六 (`--yangjiu-stem month\|shouqi`) | `nativity.md` §5.2 |

## 7. Pitfalls

- **Wrong numbering.** 太乙 palaces are 乾 1, 離 2, 艮 3, 震 4, 中 5, 兌 6, 坤 7, 坎 8, 巽 9, not the 洛書 / 奇門 坎 1 坤 2 ….
- **Wrong year.** The 太乙 year starts at 大雪, not 立春 or the lunar new year; mid-December to early February belongs to a
  different year than the 八字 year. Check the epoch when comparing with other software.
- **Mixing up 主 and 客.** 文昌 / 主算 = the holder, the home side; 始擊 / 客算 = the side that moves first. In a civil
  conflict decide who is the incumbent before reading.
- **Reading one condition alone.** The book always weighs the 算: a 和, long, complete 算 lightens a 囚 or 迫.
- **Modern borders.** The 分野 are 九州 and Warring-States lands; for other countries use direction from the centre and say so,
  or read the realm as a whole (`regions-and-hexagrams.md` §1.4).
- **Taking the 驗 as statistics.** The book's examples were chosen after the event.
- **Precise dates.** A year plate gives a year's character; 歲中災廢 gives candidate months; nothing in 太乙 gives a day for a
  world event with confidence.
- **Personal fatalism.** The 命法's verdicts (早終, 刑獄, 產厄) are the book's, and its star step is not computable; never
  present them as a person's fate.

## 8. Delivery and limits

- **Results, not technique** (`../SKILL.md` "Presenting the answer"): "the plate for 2027 favours challengers over those in
  power, with a dry, hot year and earth disturbances; the danger months are …", not "主算 15 杜, 客大 外宮迫". Use the terms
  only if the user asks how. State the year boundary and, for 月 / 日 / 時 plates, which convention was used.
- **Say what it is**: a classical Chinese state method, read as its one book reads it; its political categories (ruler,
  ministers, generals, the realm) are translated loosely to the present, and that translation is the reader's.
- **Reading policy** (`../SKILL.md`): war, regicide, famine, epidemic and death are stated as the book states them,
  attributed, neither softened nor sharpened. Health questions: consult a doctor; no remedy selling; no advice to delay
  treatment. Do not frame forecasts about real, named living leaders as certainties.
- **Limits recorded in the book notes.** Settled by 金鏡 (and followed by the engine): the day anchor, the month basis (節), the
  陰局 文昌 start, 天內 / 天外, the 五福 offset and the hour count (continuous; the solstice reset is kept as an option). Still open:
  - **the 命法 star placement**, which is not computable (金鏡 has no 命法);
  - 宮氣赤旗, 九宮貴神 and 飛符, which neither book places;
  - the 陽九 水旱 list, which cannot be dated;
  - the 大游 / 小游 卦 offsets and the 大游天目 step.

  《太乙淘金歌》 is known only through the 統宗's 前言.

## 9. Reference index

| File | Contents |
|---|---|
| `references/computation.md` | The 16 positions and palace numbers; 積年 and the epochs; 紀, 元, 局, 陽 / 陰遁; the four 計 (year boundary, month, day anchor, hour count) and who uses which; 太乙 and 考治; 文昌; 計神; 始擊; 主 / 客 / 定 算; 大將 / 參將; 定目; the nine-step order; three plates by hand; every open choice |
| `references/tables.md` | Both 72-局 立成 tables in full (陽 and 陰), with 定目 / 定算 and a computed conditions column; the misprints of the 統宗's and 金鏡's printed tables, corrected and marked; the 局 diagrams |
| `references/judgement.md` | The named conditions with the book's meanings and dated 驗; 和 / 不和 and the grade lists; 重陽 / 重陰; 單 / 孤; 長 / 短; 多少; 三才; 五音; palace classes and 九宮所主; 天內 / 天外; the 將 as five stars and 旺相; 文昌 / 始擊 by position and 28 宿; the four 將; 太歲格太乙; the 八門 and 門具; the order of judgement |
| `references/topics.md` | The year for a realm; ruler, ministers, generals, succession; war (主 / 客, who wins, choosing a day or hour, the 七術); weather and disaster; danger months, reign lengths; cities; tours and appointments; the 時計 questions of 卷六; modern questions and what 太乙 can't say |
| `references/year-spirits.md` | 三基, 五福 and 五福吉算, 八門值事, 九星值符, 文昌九宮, 天乙 / 地乙 / 值符 / 四神 with the 立成 table, 大游 and 大游凶算, 大游天目, 小游, three banners, 九宮貴神, 陽九 / 百六 and the 水旱 list, 十精; what is computable |
| `references/regions-and-hexagrams.md` | 九宮 / 十二辰 / 十干 分野 and their use outside China; how a region is read; the 太乙運卦 (order, line lengths, anchors, the full 11,520-year timeline, what each 運 and line means); 流年太歲值卦; 大游 / 小游 卦; where the present years fall |
| `references/nativity.md` | 命法: 命宮 / 身宮 and the twelve palaces; the 算 grades for a birth; the conditions for a person; 百六 and 陽九 periods; 出身卦 / 流年卦 / 月卦 / 日卦; 飛祿 / 飛馬; the sixteen stars (not computable); the 附錄 (not 太乙) |
| `references/examples.md` | The 統宗's 28 dated year plates with conditions, events and verdicts; 金鏡's 積年 and 紀 checks; seven step-by-step cases; the year 神 checks (both books); the 梁天監三年 day plate and the 七術 day plates; the five hour plates; nativity examples; 2026 and 2027 by the same rules; tally of the books' slips |

## 10. Sources

| Tag | Work | Local file |
|---|---|---|
| 金鏡 | 王希明《太乙金鏡式經》 (唐 開元 with 宋 景祐 additions; 四庫全書本, Wikisource transcription); all ten 卷: 積年 and the four 計 with 張良's 時計 rule (卷一), 運式 and 帝王年紀 (卷二), conditions and both 立成 tables (卷三), war use and 天外地內 (卷四), year 神 with their own 積年 and the 四神 立成 (卷五), 七術 (卷六), 十精, 陽九, 百六 (卷七), 分野 (卷八), 時計 questions (卷九), rites, 嵗中災發 and small 占 (卷十) | `~/Desktop/newBooks/wikisource/wikisource-太乙金鏡式經.txt`; text `.cache/text-cn/taiyi/wikisource-太乙金鏡式經.txt`; note `../book-notes/taiyi-shenshu/wang-ximing-taiyi-jinjing-shijing.md` |
| 統宗 | 《太乙神數》 (此書係《太乙數統宗大全》原版; anonymous Qing compilation, 李自明 序, 罹軒 點校, 中州古籍出版社 1993, from the 上海中原書局 丙寅 石印本); all six 卷: 積年 and the four 計 (PDF 15–27), the plate and its judgement (PDF 25–53), the year 神 (PDF 54–60), 分野 (PDF 60–68), 卦 periods and 陽九百六 (PDF 69–77, 95–140), 立成 tables and 局 diagrams (PDF 151–186), 時計 questions (PDF 192–197), 命法 (PDF 198–214) | `~/Desktop/newBooks/太乙神数统宗大全（原版）.pdf`; text `.cache/text-cn/taiyi/太乙神数统宗大全.txt` (tables read from the page images); note `../book-notes/taiyi-shenshu/anon-taiyi-shenshu-tongzong-daquan.md` |
