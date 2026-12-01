# 太乙神數 computation: 積年, the four 計, and the plate (太乙, 文昌, 計神, 始擊, 算, 將)

**Use this file when** you need to build or check a 太乙 plate by hand, explain how a number on the engine's plate was
reached, or decide which convention applies (year boundary, day anchor, hour count, 陰遁). It gives the book's rule for
every step with the page, the formula the skill uses, three hand-worked plates, and every open choice with its default.
The full 72 + 72 plates are in `tables.md`; what the plate means is in `judgement.md`; the year-moving 神 are in
`year-spirits.md`.

Contents: §1 the plate (16 positions, palace numbers, classes) · §2 積年 · §3 紀, 元, 局; 陽遁 and 陰遁 · §4 the four
計 (年, 月, 日, 時) and who uses which · §5 太乙 and 考治 · §6 文昌 (天目, 主目) · §7 計神 · §8 始擊 (客目) · §9 算 ·
§10 大將 and 參將 · §11 定目 and 定算 · §12 the book's nine-step order (式運之法) · §13 three plates by hand ·
§14 choices the book leaves open (this skill's defaults).

Sources:
- 《太乙神數》 (= 《太乙數統宗大全》, Qing compilation, 罹軒 點校, 中州古籍 1993), cited as **統宗 PDF N** (the PDF page;
  printed page = 2(N−14) up to about PDF 60, 2(N−13) from the 立成 tables on).
- Its main source, 王希明《太乙金鏡式經》 (唐 開元, with 宋 additions; 四庫全書本), cited as **金鏡 卷 n, section**.

Every rule below was checked against both books' 立成 tables (all 144 plates reproduce, `tables.md`) and their dated
examples (`examples.md`). Where 金鏡 settles a point the 統宗 leaves open, it is said in place.

## 1. The plate

太乙 (a 神 identified with 歲星, Jupiter's essence, 統宗 PDF 28) walks the eight outer palaces of a nine-palace square, three
units (years, months, days or hours) per palace, and never enters the centre. Around the palaces lie **16 positions**:
the eight palaces (正宮) and the eight 間辰 between them. Each position has a 神 (統宗 PDF 32, 91–92):

| ring index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| position | 子 | 丑 | 艮 | 寅 | 卯 | 辰 | 巽 | 巳 | 午 | 未 | 坤 | 申 | 酉 | 戌 | 乾 | 亥 |
| 神 | 地主 | 陽德 | 和德 | 呂申 | 高叢 | 太陽 | 大炅 | 大神 | 大威 | 天道 | 大武 | 武德 | 太簇 | 陰主 | 陰德 | 大義 |
| palace | **8** 坎 | – | **3** 艮 | – | **4** 震 | – | **9** 巽 | – | **2** 離 | – | **7** 坤 | – | **6** 兌 | – | **1** 乾 | – |
| 神's gist (PDF 91–92) | 動搖言語 | 施恩育物 | 和集成就 | 運主幸 | 發揮 | 厄會兵戈 | 申命號令 | 毀折破廢 | 光明威大 | 陰私 | 牝牡 | 傳送遷徙 | 更易肅殺 | 厄期兵喪 | 天符命令 | 計謀廢敗 |

- **Palace numbers (太乙 numbering):** 乾 1, 離 2, 艮 3, 震 4, 中 5, 兌 6, 坤 7, 坎 8, 巽 9 ("以乾為一宮, 巽為九宮", 前言
  PDF 11; 明太乙九宮所主術 PDF 29–30). This is **not** the 洛書 / 奇門 numbering (坎 1, 坤 2 …). The book itself switches to
  the 洛書 numbering for 九星值符 and 九宮貴神 (`year-spirits.md` §5); never mix the two.
- The text's variant spellings (土主, 大靈, 大昊, 大盛, 大簇, 太義, 呂中) are OCR or edition variants of 地主, 大炅, 大炅, 大威,
  太簇, 大義, 呂申.
- **Direction.** Counting goes in ring order (子 → 丑 → 艮 → 寅 …, 順). The position after 太乙 in that order is **前 / 外**,
  the one before it **後 / 內**. The 立成 tables fix this: 陽局 2 has 文昌 on 酉 with 太乙 on 乾, labelled 內宮迫, and 主參 on
  坎, labelled 外宮迫 (統宗 PDF 151).
- **Palace classes** (張良, 明太乙在純陰純陽之宮術 PDF 30): **陽宮** 8 3 4 9, **陰宮** 2 7 6 1; 1 = 絕陽 (the text calls
  it 純陽 and 絕陰 in different lines), 9 = 絕陰; **4 and 6 = 絕氣**; **2 and 8 = 易氣**. 正宮 count as 陽 and 間辰 as 陰 for
  the 重陽 / 重陰 test (PDF 33).
- **天內 / 天外**: 太乙 in **1 8 3 4** (乾 坎 艮 震) is **in the inner heaven and helps 主**; in **9 2 7 6** (巽 離 坤 兌) it is
  **outside and helps 客**. The sources:
  - The 統宗's 《經》 (明太乙為內外以助主客術 PDF 43): "太乙在一、八、三、四之宮, 為在天內".
  - 金鏡 卷四 推太乙在天外地內法: "太乙在八三四宮者為地內宮助主人, 太乙在九二七六宮者為天外宮助於客".
  - 卷六 推內外: "隂徳至太陽為內, 大炅至隂主為外", the ring from 乾 to 辰 and from 巽 to 戌.

  李淳風's "自一至四為內宮 … 自九至六為外宮" (金鏡 卷三 推提挾法; 統宗 釋提挾 PDF 40) counts along the ring (乾 → 坎 → 艮 → 震), not
  the numbers 1–4. This skill used to read it as 1 2 3 4; that reading is withdrawn. The engine's "side" field follows 1 8 3 4 內,
  9 2 7 6 外.
- **Opposite palaces:** 1 ↔ 9, 2 ↔ 8, 3 ↔ 7, 4 ↔ 6.

## 2. 積年 (years since the 上元)

- The 上元 is the moment when a 甲子 year, month, day and hour coincide at 天正冬至 with sun, moon and the five planets
  together; all four 計 count from it (求太乙積年術, 統宗 PDF 15).
- The book's three anchor figures (PDF 15, 155) are **years elapsed before** the year named: 景泰二年 1451: 10,155,367;
  大德七年 1303: 10,155,219; 康熙丙午 1666: 10,155,582 "余五十五算 … 即至壬子元五十五局". Every worked example uses the
  **inclusive** count, and 1666 is 局 55 only with it. Hence:

  **積年 N = Y + 10,153,917** (Y = astronomical year: 1 BC = 0, 2 BC = −1).

  Check: N ≡ 1 (mod 60) exactly in 甲子 years; 196 (丙子) → 10,154,113 (book PDF 36, `examples.md` §2).
- **金鏡's own figures agree** (金鏡 卷一 推上元積年; 卷三 五子元積年立成法; 卷七 推太乙積年法):

  | Figure | Year | 統宗 N | Agreement |
  |---|---|---|---|
  | 1,937,281 (王希明's 甲子元) | 開元十二年 甲子 724 | 10,154,641 | ≡ mod 720 |
  | 30,001 (short form) | 724 | 10,154,641 | ≡ mod 720 |
  | 40,801 (宋琨's; labelled 開元十五年 甲子, which is not a 甲子 year) | 724 | 10,154,641 | ≡ mod 720 |
  | 10,154,950 (宋 addition), the years elapsed before the year | 景祐元年 甲戌 1034 | 10,154,951 | equal |

  Hence 724 is 第三紀 丙子元 局 49 in both books ("以七十二約之不盡為入元局數"). 金鏡's list of 甲子 years by 紀 (卷二 推帝王年紀:
  周厲王三十七年 837 BC 第一紀 … 隋仁壽四年 604 第一紀, 龍朔四年 664 第二紀, 開元十二年 724 第三紀) runs exactly as N does.
- **Other epochs.** The editor's 前言 (PDF 11) gives two other figures:
  - 《太乙淘金歌》 10,153,977 (+60: probably a misprint of this book's figure).
  - 10,157,917, attributed to 《太乙金鏡式經》 (+4000; 4000 ≡ 40 mod 72 and mod 360, so 局 and 紀 shift by 40).

  **No figure in the 四庫 金鏡 gives 10,157,917.** The engine keeps the 前言's number as `--epoch qianyan` (`jinjing`, the
  old name, still works); it is not 金鏡's epoch. Software that uses +10,157,917 gives different plates for every year; name the epoch whenever
  plates are compared.
- The year's 干支 from 積年: N mod 60, remainder 1 = 甲子 (年紀太歲所在辰次法 PDF 19).

## 3. 紀, 元, 局; 陽遁 and 陰遁

周紀法 360, 紀法 60, 元法 72 (求太乙四計入曆紀元術 PDF 15; PDF 19–20):

| Quantity | Rule | Formula (mod1(x, m) = ((x − 1) mod m) + 1) |
|---|---|---|
| r | 積 (年, 月, 日 or 時) in the 360 cycle | r = mod1(N, 360) |
| 紀 (1–6) | 60 per 紀, the 上元 甲子 opens 第一紀 | 紀 = ⌈r / 60⌉ |
| 元 | 72 per 元: 甲子元, 丙子元, 戊子元, 庚子元, 壬子元 | 元 = the ⌈r / 72⌉-th name |
| **局 (1–72)** | "其入元年數就起第一局" (PDF 20) | **局 = mod1(N, 72)** |

- **陽遁 / 陰遁.** "歲、月、日、時四計皆同, 惟時計: 夏至後用陰局" (PDF 20–21, said three times; 前言 PDF 11): the 年, 月 and
  日 計 always use the **陽局**; the **時計** uses the 陽局 from 冬至 and the **陰局** from 夏至. Some modern schools also
  switch the 日計 to 陰遁 after 夏至; neither book does (§14).
- **The 陰局 is the 陽局 turned round.** 金鏡 states it as a rule: "惟隂遁取陽遁所衝各得所在也" (卷七 推太乙積年法). The 陰
  太乙 9 8 7 6 4 3 2 1, the 陰 文昌 from 呂申 (寅) and the 陰 計神 from 申 are each the opposite of the 陽 ones. The 算 are
  recounted on the turned plate.
- A 局 repeats every 72 units, so every year with the same 局 has the same 太乙, 文昌, 計神, 始擊, 主算 and 客算 (only the
  定目 changes with the year's branch, §11). The 局 diagrams of 卷五 (PDF 157–186) print the five 干支 years of each 局
  (陽局 5: 戊辰 庚辰 壬辰 甲辰 丙辰).

## 4. The four 計

| 計 | Count | Boundary | 遁 | Branch used for 定目 |
|---|---|---|---|---|
| **年計 (歲計)** | 積年 N (§2) | the 太乙 year starts with the **子 month** (天正十一月): "太乙歲、月、日、時四計之數皆始於子 … 今夜子時為明日, 今年子月自當為明年" (明太乙歲本論建子為正術 PDF 100). Default: the 節 **大雪**; a moment before 大雪 belongs to the civil 干支 year Y, from 大雪 on to Y + 1 | 陽 | the year branch |
| **月計** | 積月 M = (N − 1) × 12 + k, k = months since the 子 month (子 0 … 亥 11); 局 = (M mod 72) + 1 (求天正積月術 PDF 16; 求月計太乙入紀元局術 PDF 20) | months by 節: "若有閏月只以逐月節氣時刻為正" (金鏡 卷一 推六紀月建法); a leap month is not counted | 陽 | the month branch |
| **日計** | days since the anchor 甲子 day; 局 = (D mod 72) + 1, 紀 = ⌊(D mod 360) / 60⌋ + 1 | day starts at 子初 (23:00) ("今夜子時為明日", PDF 100) | 陽 | the day branch |
| **時計** | two readings (h = 時辰 number, 子 1 … 亥 12; 局 = mod1(T, 72)): **continuous 甲子 hours**, T = 12 × (days since the last 甲子 day) + h (張良 and every worked example, 金鏡 卷一, 卷九; `--hour-count jiazi`); or the 統宗's literal sentence, which restarts at each solstice, T = (d − 1) × 12 + h with d = days counted from the solstice day, that day = 1 (求時計太乙入紀元局術 PDF 20; `--hour-count solstice`). The engine default is `jiazi` | 遁 changes at the solstice moment (金鏡: "以冬至氣應 … 以此為元") | 陽 after 冬至, 陰 after 夏至 | the hour branch (金鏡's one example names the day branch's 合神, below) |

- **月計 (金鏡 卷一 推六紀月建法).** Five years = 60 months = one 紀 ("李淳風定時計五日六十時法以為月計五年六十箇月").
  - The 十一月 (建甲子) of a 甲子 or 甲午 year opens 紀 1: 太乙 1, 武德 the 天目, 計神 寅, 合神 丑.
  - In 己巳 and 己亥 years it opens 紀 2 (太乙 6, 地主); in 甲辰 / 甲戌 紀 3 (大炅); in 己卯 / 己酉 紀 4; in 甲申 / 甲寅 紀 5; in 己丑 /
    己未 紀 6.
  - This is exactly M = (N − 1) × 12 + k with the 子 month as k = 0, and it settles the month basis: months by 節, 12 a year.

  金鏡's separate 積月 by 章歲 657 / 章月 (printed 8,726; read 8,126) counts lunations. It finds the 經朔 (推積月朔法); it
  is not the 月計 count.
- **The 日計 anchor (settled by 金鏡).** The 統宗 states: "正德己巳十一月初六日甲子下元六紀; 庚午年正月初七日甲子上元第一紀" (PDF
  20): **正德五年 (1510) 正月初七, a 甲子 day = 日計 第一紀 局 1** (1510-02-15 Julian, JDN 2,272,631). So D = JDN − 2,272,631.

  The 統宗's own 上元 積日 arithmetic puts the 紀 start **240 days** elsewhere (求天正冬至積日術 PDF 16: 冬至積日 = ((積年 − 1) ×
  歲實 3,835,046.25 + 氣盈差 359,416.10) / 日法 10,500). The book itself rejects it: "惟歲計與日計加盈差二百四十 … 皆不相合者之於古,
  亦無所取. 今循舊法而用之" (PDF 20).

  **金鏡's dated day count decides it** (卷一 推日計差法). On 梁天監三年 (504) 六月八日 the 太史 reported "今日太乙在八宮和徳為天目
  文昌將外宮迫". 王希明 counts "七億七百五十萬一千六十一日 … 不盡二百六十一 … 為入第五紀": 707,501,061 days, giving 局 45, 紀 5,
  and the day 甲申. D = JDN − 2,272,631 gives exactly this plate on 504-07-06 (Julian, a 甲申 day): 局 45, 第五紀, 太乙 8, 文昌
  和德 艮, 外宮迫. D − 240 gives 局 69 (文昌 大威) and fails. (The modern lunar calendar puts 六月初八 a day earlier, on a 癸未
  day; the count's 干支 fixes the day.) The 正德 anchor is therefore the continuation of 金鏡's own count from the 上元.

  The five 日計 plates of the 七術 (PDF 89–91; 金鏡 卷六) are relative (甲子日 = 局 1, 庚午 = 局 7, 丙子 = 局 13, 乙酉 = 局 22,
  辛卯 = 局 28).
- **The 時計 count (金鏡 points to the continuous count, the engine default).**
  - **The 統宗's sentence** (PDF 20): "置冬至、夏至所距日減一, 以十二乘之為辰前半子正之初積時也, 加所求時為積日時". This counts
    from the solstice day.
  - **金鏡's fuller rule** (卷一 推冬夏二至以後太乙所在法) adds a term: "置冬夏二至以來幷今日所求日減一以十二乘之, **先加冬夏二至
    時數**, 並今加所求時數". The 二至時數 is the solstice's own 時實, (積日 − 1) × 12 + its hour, counted from the 上元 (推冬至太乙
    加時變行). It is a continuous hour count; the 統宗 dropped the base.
  - **張良's rule, as 金鏡 gives it** (卷一 求陽遁 / 陰遁太乙直使法): "冬至起乾, 六甲之日夜半在一宮 … 六巳之日夜半在六宮".
    - 陽遁 紀 1–6 open at midnight on 甲子甲午 / 己巳己亥 / 甲辰甲戌 / 己卯己酉 / 甲申甲寅 / 己丑己未, with 天目 武德, 地主, 大炅,
      武德, 地主, 大炅 and 計神 寅.
    - The 陰遁 mirrors it from 夏至: palaces 9 / 4, 天目 呂申, 大威, 陰德, 計神 申.

    This is the continuous 甲子-hour count, and all twelve openings reproduce.
  - **王希明's one change**: the 遁 switches at the solstice moment itself, "不分陽日陰日孟仲季辰".
  - **Every worked hour plate fits the continuous count**:
    - 金鏡 卷一: 十月五日 庚申日 戊寅時 = 陰遁 第六紀 壬子元 局 27, 太乙 9, 天目 大武, 主算 29, 始擊 高叢, 客算 單四.
    - 金鏡 卷九 and 統宗 PDF 192–194: 陽 局 25 戊子時, 陽 局 2 乙丑時, 陽 局 8 辛未時, and 陰 局 52 乙卯時 (第一紀 in the
      統宗; 金鏡 prints 第三紀).

    The solstice count reproduces such a plate only when the solstice falls on a suitable day (one in six for the 局, one in
    thirty with the 紀).

  The engine default is the continuous count (`--hour-count jiazi`); `--hour-count solstice` keeps the 統宗's sentence. Say
  which was used whenever an hour plate is read.
- **定目 in the 時計.** 金鏡's 庚申日 戊寅時 example names "巳為合神", the 合 of the day branch 申. The rule of §11 uses the hour
  branch (寅 → 合神 亥). It is a single example; the engine uses the hour branch.
- **The book's own 曆 constants** (PDF 15–19: 歲實 365.2425 d, 朔實 29.530590 d, 氣策, 辰法 875, 刻法 105, and tables of
  朓朒) are 授時-type mean motions for finding 冬至 and 朔. The skill's ephemeris replaces them.
- **Who uses which 計** (明太乙歲月日時計用式不同例 PDF 27): 王希明: "王者用定計 [歲計], 卿大夫用月計, 眾庶用日計, 天變災異、
  主客戰爭用時計"; 宋琨: "有土之君用歲, 公卿大夫用月, 令長丞尉士民用日, 外國動靜、主客相持、天變災異用時". 金鏡 卷二
  推太乙用式不同法 grounds it in the 洪範 ("王省惟歲, 卿士惟月, 師尹惟日"): "王者用嵗計, 卿士惟月計, 師尹惟日計, 故時通上下",
  that is, the 時計 serves everyone from the ruler down. So: a
  country's year = 年計; an institution or a season = 月計; a local matter or a day = 日計; a battle, a confrontation, a
  sudden sky or weather event, or a question asked now = 時計.

## 5. 太乙's palace; 考治

求四計太乙所在宮次術 (PDF 20; the printed "小周法二百四十" is a misprint for 二十四): 局 mod 24, divided by 行宮率 3, counted
from palace 1, "順行入宮不入中五".

| 局 (陽) | 1–3 | 4–6 | 7–9 | 10–12 | 13–15 | 16–18 | 19–21 | 22–24 | then 25 … 48, 49 … 72 repeat |
|---|---|---|---|---|---|---|---|---|---|
| 太乙 | 1 乾 | 2 離 | 3 艮 | 4 震 | 6 兌 | 7 坤 | 8 坎 | 9 巽 | |
| 局 (陰) | 1–3 | 4–6 | 7–9 | 10–12 | 13–15 | 16–18 | 19–21 | 22–24 | |
| 太乙 | 9 巽 | 8 坎 | 7 坤 | 6 兌 | 4 震 | 3 艮 | 2 離 | 1 乾 | |

Formula: palace index = ⌊((局 − 1) mod 24) / 3⌋ into 1 2 3 4 6 7 8 9 (陽) or 9 8 7 6 4 3 2 1 (陰). The literal "算外"
reading would move one 局 early; the 立成 table settles it.

**考治** (求太乙考治所主術 PDF 27–28): in each palace the **first** unit 太乙 理天 (sun, moon, stars, the five planets), the
**second** 理地 (the four seasons and eight 節, wind, rain, frost, snow, building works and harvests), the **third** 理人
(ruler and ministers, the courts, the orphaned and widowed). (局 − 1) mod 3 = 0, 1, 2 → 理天, 理地, 理人. A 三才 defect in the
算 matched to the year's role gives the omen (`judgement.md` §2.6).

**小游太乙** is this same 太乙 ("已載於歲計中", 明小游太乙所主術 PDF 60). The same section's "命起六宮" is a slip; its example
天祐元年甲子 (904) 小游 六宮 is 局 13 → 6 ✓.

## 6. 文昌 (天目, 主目)

求四計天目文昌所在術 (PDF 20–21; rendered page): "以天目文昌周法十八去之 … 命起武德, 順行宮間十六辰, 遇陰德乾、大武坤
宮, 重留一算". The eye stops twice at 乾 (天門) and 坤 (地戶) "以其司命故停之", making an 18-step cycle:

| 局 mod 18 (1 … 18) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 陽局 | 申 | 酉 | 戌 | 乾 | 乾 | 亥 | 子 | 丑 | 艮 | 寅 | 卯 | 辰 | 巽 | 巳 | 午 | 未 | 坤 | 坤 |
| 陰局 | 寅 | 卯 | 辰 | 巽 | 巽 | 巳 | 午 | 未 | 坤 | 申 | 酉 | 戌 | 乾 | 亥 | 子 | 丑 | 艮 | 艮 |

- The printed 陽 cycle has 辰 for 艮 in ninth place (misprint; the tables have 艮).
- The 陰局 doubles 艮 and 巽. The 統宗's printed 陰 cycle starts at 申. Five sources start it at **寅** (default):
  - the 陰局 立成 table (PDF 153–154);
  - the book's second rule ("置入局數, 坤盈二十二, 以天目周法十八去之不盡, 命起地主順行十六辰", PDF 21);
  - 金鏡's 陰局 立成 (卷三, first row 呂申);
  - 張良's 陰遁 直使 ("巽一紀 … 呂申為天目", 金鏡 卷一);
  - 金鏡's rule that the 陰遁 is the 陽遁's opposite (§3).

  The printed 申 is a slip.
- 金鏡's rule (卷一 推天目所在法): "置上元積年以周紀法去之不盡, 以元法七十二去之, 又不盡以天目周法十八去之, 不滿者命起武徳順行十六神,
  遇隂徳大武重留一筭".
- 文昌 is 太乙's 輔相 and "主人之上將"; it starts at 武德 because 武德 is the place of 肅殺 (PDF 21). It is 土, 鎮星's essence,
  the 地目 / 下目, and belongs to the **主** (host) side (PDF 26, 28). The tables call it 天目; the text calls 始擊 天目 too
  ("二目 … 總名曰天目", PDF 26). In this skill 文昌 = 主目, 始擊 = 客目.

## 7. 計神

求四計計神所在術 (PDF 21; rendered): 局 mod 12, "命起寅, 逆行十二辰次". 陽局: 局 1 寅, 2 丑, 3 子, 4 亥, 5 戌, 6 酉, 7 申,
8 未, 9 午, 10 巳, 11 辰, 12 卯, then repeat. For the 年計 this equals "子年起寅, 丑年丑, 寅年子" (by the year branch). 陰局
(時計 after 夏至) starts at 申: 申 未 午 巳 辰 卯 寅 丑 子 亥 戌 酉. 計神 is "計度之神", 屬火, 歲星之始; it starts at 寅 because 寅
is 鬼戶 (PDF 21, 29).

## 8. 始擊 (客目)

明太乙式運之法 第五 (PDF 26): "計神既加和德之宮, 視之天上文昌所臨之下而為始擊神也". Turn the 16-ring so that the 計神's
branch sits on 和德 (艮); the position under 文昌 is 始擊:

**始擊 = 文昌 + (艮 − 計神)** on the ring (indices of §1: 子 0, 丑 1, 艮 2 … 亥 15).

Example 局 9: 文昌 艮 (2), 計神 午 (8): 2 + 2 − 8 = −4 → 12 = 酉 太簇. 始擊 is 火, 熒惑's essence, the 客上將, 天目 / 上目
(PDF 28). Verified for all 144 局.

## 9. 算: 主算, 客算, 定算

明太乙式運之法 第七 (PDF 26): "文昌所臨在正宮, 從宮所起算; 在間神, 從間神所於一而起. 又順行依宮算數, 至太乙所在宮 … 而止".
The recipe, fixed by the tables:

1. Start at the eye's position: a palace counts its own number, a 間辰 counts **1**.
2. Walk in ring order, adding the number of every palace passed (間辰 add nothing), and **stop before 太乙's palace** (its
   number is not added).
3. If the eye sits **in 太乙's palace**, the 算 is that palace's number (立成 陽局 9: 文昌 和德 with 太乙 3 → 主算 3; 天寶十五年
   "主算單三").

- **主算** from 文昌, **客算** from 始擊, **定算** from 定目 (§11). Range 1–40 (亥 to 乾 all the way round = 40, 陽局 3 客算).
- Reason given: "君者無為而處尊位, 臣者有用 … 故算至太乙前一宮而止" (PDF 26).
- 金鏡's wording and example (卷二 推太乙運式法, 第八): "若天目在正宮則按本數, 若天目間神則加一數而行筭至太乙宮止矣. 假令太乙在
  九宮大義為天目, 後大義一筭, 地主八筭, 和徳三, 髙叢四, 計得十六"; and for the 將 "若得十置一, 若得二十四棄二十置四".

## 10. 大將, 參將

第八 (PDF 26): 算 1–9, 11–19, 21–29, 31–39 → "去十用零": the units digit is the **大將**'s palace; 10, 20, 30, 40 → "以九
去之": 1, 2, 3, 4. **參將 = 大將 × 3, 去十用零**: 1 → 3, 2 → 6, 3 → 9, 4 → 2, 5 → 5, 6 → 8, 7 → 1, 8 → 4, 9 → 7.

| From | 大將 | 參將 | Element and star (統宗 PDF 28) |
|---|---|---|---|
| 主算 | 主大 | 主參 | 主大 金 (太白, 旺 autumn); 主參 水 (born of 金, 旺 winter) |
| 客算 | 客大 | 客參 | 客大 水 (辰星, 旺 winter); 客參 木 (born of 水, 旺 spring) |
| 定算 | 定大 | 定參 | 定計 belongs to the 客 ("重審之神, 屬於客", PDF 29) |

A units digit **5** puts the 將 in 中五: 算 5, 15, 25, 35 = **杜** ("杜塞無門", both 將 shut in the centre). With 太乙 (木, 歲星),
文昌 (土) and 始擊 (火) these make the **八將** of the plate; the book's "五將" for 將發 are 天目 + the four 將 (PDF 42–43).

## 11. 定目 (定計目), 定算, 定大, 定參

第九 (PDF 26): "以歲、月、日、時所用之計合神, 如歲、月、日、時之辰, 視天上文昌所臨何宮, 其下即為定計目 … 依此宮間之神算
至太乙之前 … 命為定計大將之宮, 又三因之取定計參將". Put the 六合 partner (合神) of the 計's branch on that branch; the
position under 文昌 is 定目:

**定目 = 文昌 + (branch − 合神(branch))** on the ring; 合神: 子丑, 寅亥, 卯戌, 辰酉, 巳申, 午未.

Then 定算, 定大, 定參 as in §9–10. 定計 is "太乙為客重審之法" (the 客's second check, 張良: "兵之道為客, 尤難"); "子房、孔明皆得
此法" (PDF 26, 50). 金鏡's 運式 has eight steps and no 定計 step (§12). The 定計 is still part of the older layer: 李淳風 sets the
八門 on the "定計大將" (金鏡 卷一 推八門占嵗計法). Book example (淘金訣, PDF 24–25): 崇禎甲戌 1634, 局 23: 文昌 乾 (14), 合神 of 戌 = 卯; 定目 = 14 + (13 − 4) =
23 → 7 = 巳; 定算 巳 1 + 午 2 + 坤 7 + 酉 6 + 乾 1 + 子 8 + 艮 3 + 卯 4 = 32; 定大 2 (printed 三宮, a slip), 定參 6 ✓.

## 12. The book's order: 式運之法 九事 (統宗 PDF 25–26)

| Step | The book | This file |
|---|---|---|
| 1 | 太歲所在之辰 → 計神 and 合神 | §7, §11 |
| 2 | 太乙在何宮 | §5 |
| 3 | 何神為天目 (文昌) | §6 |
| 4 | 何為計神 | §7 |
| 5 | 計神加和德 → 始擊 | §8 |
| 6 | 文昌 = 地目 / 主; 始擊 = 天目 / 客 | §6, §8 |
| 7 | 主算, 客算 | §9 |
| 8 | 主客大將、參將 | §10 |
| 9 | 定計目, 定算, 定大小將 | §11 |

金鏡 (卷二 推太乙運式法: "運式之儀有八") has steps 1–5 as above; its 6–8 are the two eyes' 算, the 將, and the 10 → 1 rule. On step 5 it adds the reason for 和德: "以艮為鬼門,
方求幽冥吉凶, 故加和徳而計之". It has no step 9.

Then judge (`judgement.md`): conditions, 算 qualities, the palaces' 分野, the year's 神 and doors.

## 13. Three plates by hand

1. **建安元年 196 (丙子)** (統宗 PDF 36–37). N = 196 + 10,153,917 = 10,154,113 (book: "一千零一十五萬四千一百十三"). r =
   10,154,113 − 360 × 28,205 = 313 → 紀 6, 元 ⌈313 / 72⌉ = 5 = 壬子, 局 313 − 288 = 25. 太乙: (25 − 1) mod 24 = 0 → 1 乾.
   文昌: (25 − 1) mod 18 = 6 → seventh step = 子 地主. 主算: 子 8 + 艮 3 + 卯 4 + 巽 9 + 午 2 + 坤 7 + 酉 6 (間辰 0), stop
   before 乾 → 39. Book: "太乙入第六紀壬子元二十五局 … 文昌在地主, 主算三十九為角" ✓.
2. **天寶十五年 756 (丙申)** (PDF 44). N = 10,154,673, r = 153 → 紀 3, 戊子元, 局 9. 太乙 3 艮. 文昌 ninth step = 艮 和德, in
   太乙's palace → 主算 3 (主大 3 = 囚, 主參 9). 計神 (9 − 1) mod 12 = 8 → 午. 始擊 = 2 + 2 − 8 → 酉 太簇. 客算 酉 6 + 乾 1 +
   子 8 = 15 (杜). Book: "第三紀戊子元九局 … 文昌在和德艮囚, 主算單三 … 主大在三宮艮囚 … 始擊大簇 … 客算十五 … 客二將杜塞
   無門" ✓.
3. **乾寧三年 896 (丙辰)** (PDF 45). N = 10,154,813, r = 293 → 紀 5, 壬子元, 局 5. 太乙 2 離. 文昌 fifth step = 乾 (the
   second 乾). 主算 乾 1 + 子 8 + 艮 3 + 卯 4 + 巽 9 = 25 (杜). 計神 戌. 始擊 = 14 + 2 − 13 = 3 = 寅 呂申. 客算 寅 1 + 卯 4 +
   巽 9 = 14; 客大 4, 客參 2 (in 太乙's palace → 囚). Book: "太乙在午二宮, 文昌在陰德乾, 主算二十五, 二將杜塞無門 … 始擊在呂
   申寅, 客算十四和, 客大四 … 客參二宮囚" ✓.

The month, day and hour plates use the same steps with the 計's own 局 and branch.

## 14. Choices the book leaves open (this skill's defaults)

| Question | Book | Default | Alternatives (name them when they change the plate) |
|---|---|---|---|
| 積年 epoch | 10,153,917 + Y (統宗, inclusive); 金鏡's 724 and 1034 figures agree | 統宗 | 10,157,917 (the 前言's figure "of 金鏡", not found in the 四庫 金鏡), 10,153,977 (淘金歌) |
| Year boundary | "建子為正" (PDF 100); 金鏡's 月計 opens each 紀 with the 十一月 | 大雪 (start of the 子 month) | 冬至; 立春; lunar new year (most modern software) |
| Month boundary | 金鏡: "若有閏月只以逐月節氣時刻為正" (settled) | months by 節 | lunar months, with 天正十一月 = the month containing 冬至 (not supported by either book) |
| 日計 anchor | 正德五年正月初七 甲子 = 第一紀 局 1 (PDF 20); 金鏡's 梁天監三年 count agrees (settled) | 正德 (JDN 2,272,631) | 上元 constants (240 days apart; fails 金鏡's example) |
| Day start | 子時 ("今夜子時為明日") | 23:00 | 00:00 (子正) |
| 時計 count | 統宗's solstice-reset sentence vs 張良's 甲子-day rule, 金鏡's fuller formula and all five worked examples (continuous) | continuous 甲子-hour count (`jiazi`) | the 統宗's solstice reset (`--hour-count solstice`) |
| 陰遁 | 時計 only, after 夏至; 金鏡: switch at the solstice moment | as the books | 日計 also 陰 after 夏至 (some modern schools) |
| 陰局 文昌 start | 統宗's printed cycle 申; both tables, the second rule and 金鏡's 張良 table 寅 | 寅 | — |
| 掩 by 文昌 | 統宗's 釋掩 says yes; the definitions, the 命法 and 金鏡 ("始擊將臨太乙宮謂之掩") reserve 掩 for 始擊 | 掩 = 始擊 only; 文昌 in 太乙's palace = 囚 (金鏡 推囚法; the 統宗 also says 關) | — |
| 內 / 外 palaces for 主 / 客 | 1 8 3 4 內, 9 2 7 6 外 (統宗's 《經》 PDF 43; 金鏡 卷四, 卷六; "自一至四" counts along the ring) | 1 8 3 4 / 9 2 7 6 | — |

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| 統宗 | 《太乙神數》 (此書係《太乙數統宗大全》原版; Qing compilation, 李自明 序, 罹軒 點校, 中州古籍出版社 1993): 前言 (PDF 11), 求太乙積年術 and the calendar constants (PDF 15–19), 六紀 / 五元七十二局 / 月計 / 日計 / 時計 / 宮次 / 天目文昌 / 計神 (PDF 19–21), 淘金訣 定計 (PDF 24–25), 式運之法 九事 (PDF 25–26), 歲月日時計用式不同例 and 考治 (PDF 27–28), 五將分屬五星 (PDF 28), 九宮所主 and 純陰純陽之宮 (PDF 29–30), 十六宮間神 (PDF 32, 91–92), 歲本論建子為正 (PDF 100), 立成 tables (PDF 151–154), 局 diagrams (PDF 157–186), 時計 example (PDF 192–193) | `~/Desktop/newBooks/太乙神数统宗大全（原版）.pdf`; text `.cache/text-cn/taiyi/太乙神数统宗大全.txt` (tables read from the page images); note `../../book-notes/taiyi-shenshu/anon-taiyi-shenshu-tongzong-daquan.md` |
| 金鏡 | 王希明《太乙金鏡式經》 (四庫全書本, Wikisource transcription; 唐 開元 with 宋 景祐 additions): 卷一 推上元積年, 太歲, 紀, 太乙, 天目, 計神 (積年 at 開元十二年), 推六紀月建法, 推太乙月計差法, 推積月, 推日計差法 (梁天監三年 積日), 推冬至 / 夏至太乙加時變行, 推冬夏二至以後太乙所在法, 求陽遁 / 陰遁太乙直使法 (張良), 推太乙當時法 (時計 example); 卷二 推太乙運式法, 推太乙用式不同法, 推帝王年紀; 卷三 推提挾法, 陽局 / 陰局 立成, 五子元積年立成法; 卷四 推太乙在天外地內法; 卷六 推內外以占攻擊; 卷七 推太乙積年法 (景祐元年; 陰遁取陽遁所衝); 卷九 時計 examples | `~/Desktop/newBooks/wikisource/wikisource-太乙金鏡式經.txt`; text `.cache/text-cn/taiyi/wikisource-太乙金鏡式經.txt`; note `../../book-notes/taiyi-shenshu/wang-ximing-taiyi-jinjing-shijing.md` |
| cn calendar | the skill's calendar engine (節 dates, solstices, day and hour 干支, JDN); not a book | `../../shared/cn-engine/` |
