# 太乙神數 year-moving 神: 三基, 五福, 天乙, 地乙, 值符, 四神, 大游, 小游, the doors, stars and long cycles

**Use this file when** you read a **year** (年計) and need the slower layer around the plate: where the 君基, 臣基 and 民基
(ruler, ministers, people), the 五福 (blessing), the four calamity 神 (天乙, 地乙, 值符, 四神) and the 大游 / 小游 stand that
year, which region they fall on, what two of them in one palace mean, the 五福吉算 and 大游凶算 (who benefits or suffers),
the year's ruling door (八門值事) and star (九星值符), and the long 陽九 / 百六 cycles. These 神 belong to the 年計 only.
The plate itself is in `computation.md`; regions in `regions-and-hexagrams.md` §1.

Contents: §1 the rule, the table of cycles, and where the 盈差 come from (金鏡's 上元 counts) · §2 三基 (君基, 臣基, 民基) ·
§3 五福, 五福吉算 · §4 八門值事; the 時計 doors · §5 九星值符, 文昌九宮 · §6 天乙, 地乙, 值符, 四神 and the 推四神太乙立成曆 ·
§7 大游, 大游凶算, 大游天目; 小游 · §8 the three banners; 九宮貴神 · §9 陽九, 百六, their dated periods and 邦, the 水旱 list ·
§10 十精太乙 (weather 神; 金鏡's rules) · §11 what is computable.

Sources:
- 《太乙神數》 (= 《太乙數統宗大全》, 罹軒 點校, 中州古籍 1993) 卷二, cited as **統宗 PDF N**.
- 王希明《太乙金鏡式經》 (四庫全書本) 卷一, 卷四, 卷五, 卷七, cited as **金鏡 卷 n**. It gives each 神's own 上元 積年 at 開元十二年
  (724), which fixes several 盈差.

積年 N = Y + 10,153,917 (`computation.md` §2).

## 1. The rule

For each 神: r = mod1(N + 盈差, cycle) (values 1 … cycle); the 神's position = the ⌊(r − 1) / step⌋-th item of its
sequence; "years in the place" = ((r − 1) mod step) + 1. The book's checks (a year that "入" a new place has r ≡ 1 in that
step) fix this reading.

**Where the 盈差 come from (金鏡 卷五, 卷七).** 金鏡 counts these 神 from their own 上元 instead of adding a 盈差, and states
each count at 開元十二年 724:
- the **甲寅 上元**: 13,331 years for 五福, 大遊 and 陽九 / 百六, A = Y + 12,607;
- the same as 371 from 晉永和十年 (354);
- 285,011, or 611 from 漢安帝元初 (114), for 三基 (counted from 戌);
- 3,361 for 小遊, 四神, 天乙, 地乙, 直符 and the 八門 (≡ N mod 240).

The 統宗's 盈差 are these counts expressed on N:
- 13,331 − (724 + 10,153,917) ≡ **34** (mod 288, 大游), **130** (mod 4,560, 陽九), **2,050** (mod 4,320, 百六) and **250** (mod
  360, 三基 from 午);
- for 五福 (mod 225) the same count gives **115**, not the printed 250;
- for 大游天目 (mod 18) it gives **16**, while the printed 216 is ≡ 0.

| 神 | 盈差 | Cycle (大周) | Step | Sequence (first item = r 1 … step) | Book check | Element, nature |
|---|---|---|---|---|---|---|
| 君基 | 250 (printed 二萬五千) | 360 (3,600) | 30 yr | 午 未 申 酉 戌 亥 子 丑 寅 卯 辰 巳 (順 12 邦) | 開元二年 714 入午邦; 天寶三年 744 入未邦 ✓; 金鏡's count (285,011 from 戌) gives the same every year | the ruler |
| 臣基 | 250 | 36 (360) | 3 yr | 午 未 … 巳 | 貞觀十六年 642 入午邦 ✓ | the ministers |
| 民基 | 250 (printed 萬五千) | 12 (360) | 1 yr | 戌 亥 子 … 酉 | 貞觀元年 627 入未邦 ✓ (only with +250) | the people |
| 五福 | **115** (金鏡's 甲寅 上元, the engine's value; the 統宗 prints 250) | 225 (2,250) | 45 yr | 乾 艮 巽 坤 中 | with 115: 武德七年 624 "入玄室宮中宮" ✓ (r 1) and 金鏡's "今開元十二年甲子在遼東 [艮] 十一年" ✓; with 250 both fail (巽, 中) | blessing |
| 天乙 (太乙金神) | 0 | 36 (360) | 3 yr | 6 7 8 9 絳宮 明堂 玉堂 1 2 3 4 5 | 武德五年 622 玉堂 ✓ | 金: arms and deaths |
| 地乙 | 0 | 36 | 3 yr | 9 絳 明 玉 1 2 3 4 5 6 7 8 | 應順元年 934 明堂 ✓ | 土: locusts, epidemics |
| 值符 | 0 | 36 | 3 yr | 5 6 7 8 9 絳 明 玉 1 2 3 4 (the text says 明堂, 絳宮; the 立成 has 絳 first) | 立成 table ✓ | 火: fire, drought |
| 四神 | 0 | 36 | 3 yr | 1 2 3 4 5 6 7 8 9 絳 明 玉 | 天祐四年 907 六宮 ✓ | 水: floods |
| 大游 | 34 | 288 (printed 388 / 3,880) | 36 yr | 7 8 9 1 2 3 4 6 (順, not 中五) | 長興元年 930 入七宮 ✓; 金鏡: 724 = year 371 from 永和十年 → 9宮, 11th year ✓ | 金: the worst |
| 大游天目 | **16** by 金鏡's 甲寅 上元, the engine's value (printed 216, ≡ 0) | 18 (printed 188) | 1 yr (金鏡's constants imply 12 yr: cycle 216; §7) | 未 坤 坤 申 酉 戌 乾 乾 亥 子 丑 艮 寅 卯 辰 巽 巳 午 | none in either book; 724 → 丑 (yearly) or 寅 (12-year steps) | 土: punishment, inspection |
| 小游 | — | = the 年計 太乙 | 3 yr | 1 2 3 4 6 7 8 9 | 天祐元年 904 六宮 ✓ | famine, arms, floods, drought |
| 八門值事 | 0 (the book rejects the 盈差 60) | 240 (2,400) | 30 yr | 開 休 生 傷 杜 景 死 驚 | 24 dated 甲子 / 甲午 years ✓ | §4 |
| 九星值符 | 0 | 90 (900) | 10 yr | 天蓬 天芮 天衝 天輔 天禽 天心 天柱 天任 天英 | 崇禎甲戌 1634 "余四十一算即天禽為值符" ✓ | §5 |
| 文昌九宮 (文曲) | 0 | 270 (2,700) | 30 yr | palaces 1 … 9 | — | §5 |
| 太陰黑旗 | 15 | 36 (360) | 3 yr | 亥 戌 酉 申 未 午 巳 辰 卯 寅 丑 子 (逆) | — | §8 |
| 陽九 | 130 | 4,560 | 456 yr | 小元 1 … 10 | 金鏡's dated 陽九 starts 751 BC, 295 BC, 162, 618 ✓ (§9) | §9 |
| 百六 | 2,050 | 4,320 | 288 yr | 小限 1 … 15 | 金鏡's dated 百六 starts 223 BC, 66, 354, 642 ✓ (§9) | §9 |

- **絳宮, 明堂, 玉堂** are three "palaces" beyond the nine: 絳宮 = 并州 (統宗 PDF 57; its 分野 text: 巳 宮, 交州), 明堂 = 益州
  (申), 玉堂 = 幽州 (寅) (PDF 57, 64–68, 93). 金鏡 卷八 九宮分野 has **絳宮 = 交州** (南越: 合浦, 交趾, 九真, 日南 …), 明堂 = 益州,
  玉堂 = 幽州; read 絳宮 as 交州 (the far south), as the engine does.
- Misprinted constants (corrected above): 君基 / 民基 盈差 "二萬五千" for 二百五十 (民基 needs +250 to pass its example; +25,000
  gives 丑); 大游 周法 "三百八十八" for 二百八十八; 小周法 "二百四十" for 二十四 (PDF 20).
- **五福 with 盈差 115 passes both books' examples.** With the printed 250, 624 gives r = 91 → 巽, while the book says
  "玄室宮中宮", and 724 gives 中, while 金鏡 says 遼東 (艮). With 金鏡's count (13,331 at 724; 115 on N): 624 → r 181 → 中, the first
  year ("入") ✓; 724 → r 56 → 艮, 11th year ✓. The engine uses 115: r = mod1(N + 115, 225),
  palace = [乾 艮 巽 坤 中][⌊(r − 1) / 45⌋].

## 2. 三基 (明君基 / 臣基 / 民基太乙所主術 PDF 54–55)

"君基乃有土之君也, 故三十年行一邦而為一世之君; 臣基 … 三年遷一邦; 民基 … 一年一易" (PDF 55). The 邦 is a branch; its region
is the 十二辰 分野 (`regions-and-hexagrams.md` §1.2: 子 齊, 丑 吳越, 寅 燕, 卯 宋, 辰 鄭, 巳 楚, 午 周, 未 秦, 申 晉, 酉 趙, 戌 魯,
亥 衛).

| 神 | Where it stands (alone) | With another 神 in the same place |
|---|---|---|
| **君基** | the ruler's star: if he cultivates virtue, far and near submit; if he misrules, floods, drought, war, epidemic. The land it is in should send treasures; the ruler should visit it | 五福: the dynasty secure, the realm at peace; 臣基: ruler and ministers meet, the state rich; 民基: farming and silk, the five grains ripen; 太乙: spread virtue, train troops, punish the unjust (if warlike: fires, quarrels); 地乙: if the ruler is virtuous, renewal; if dissolute, portents from the earth, epidemics; 值符: fix the statutes, separate the loyal from the false (else fire and drought); 四神: keep the ancestral rites (else floods); 大游: arms, floods, drought, epidemic: reform government; 小游: "陰掩陽, 猶月掩日, 有爭之象" |
| **臣基** | the chief minister's star: the land produces talent able to serve the throne | 五福: ministers greatly favoured; 民基: the worthy in office, people at ease; 天乙: "有橫逆不義, 侵君之位", thieves and troops in that land; 地乙: building works, people neglect farming; 值符: rites unclear, fire and drought; 四神: heavy taxes, floods; 大游: unjust lawsuits, drought, plague; 小游: "下侵上, 君囚臣" |
| **民基** | "民庶富, 五穀豐登, 無戈兵疾疫之厄" | 五福: the people rich and long-lived; 天乙: thieves, famine; 地乙: labour levies, harvest lost, epidemics; 值符: fire, drought, locusts, troops; 四神: floods or drought, famine, people displaced; 大游: war and fire; 小游: half a harvest, conscription |

金鏡 (卷五 推君基 / 臣基 / 民基太乙法) is shorter: "君基所臨之地, 至宜服其地, 或幸其方以應兆也"; "臣基所臨之分, 宜進獻以供聖人也".
It counts all three from 戌 on its own 甲寅 上元 (285,011 at 724: 君基 午, 臣基 酉, 民基 申, the engine's values).

Dated: 開元二年 (714) 君基 入午邦 (洛京): thirty years of peace and plenty, rice at 五十文 a 斗 (PDF 54); 貞觀十六年 (642) 臣基 入午邦:
"主明臣良, 同德之驗" (PDF 55); 貞觀元年 (627) 民基 入未邦 (秦): "君臣同德, 萬民安樂" (PDF 55).

## 3. 五福 and 五福吉算 (明五福太乙所主術 PDF 56–57)

"上帝錫福之神也. 所臨分野, 其君福厚, 其民富壽, 無兵革疾疫之厄"; 45 years per palace: 15 years 理天 (wind and rain in
season), 15 理地 (jade, 靈芝), 15 理人 (talent, peace). Its five palaces: 黃祕宮 (乾, 西河, 晉 冀 衛, 戌亥), 黃始宮 (艮, 遼東, 燕
吳 越 齊, 丑寅), 皇室宮 (巽, 東吳, 揚 楚, 辰巳), 黃庭宮 (坤, 蜀川, 秦 晉 益, 未申), 玄室宮 (中, 洛邑, the four 正 子午卯酉; 河內
河東 河南). With 君基: the ruler blessed and long-lived; 臣基: worthy ministers; 民基: the people at ease; with 四神 or 大游: the
blessing halved, troops and thieves remain; with 小游: "有德者昌, 無德者殃". 金鏡 卷五 推五福太乙法: "所臨之分無兵革疾疫饑荒水旱之災",
"行宮有五, 四十五年移一宮, 二百二十五年一周". Its palaces are 黃秘宮 (西河, 乾), 黃始宮 (遼東, 艮), 黃室宮 (東吳, 巽), 黃庭宮 (西蜀, 坤)
and **玄師宮** (京都洛陽, 中; the 統宗 has 玄室).

**五福吉算** (PDF 56): the years already spent in the palace (1–45), by their units digit, say **who benefits**:

| Units | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 / 20 / 30 / 40 |
|---|---|---|---|---|---|---|---|---|---|---|
| 福利於 | the ruler | dukes and ministers | the empress and consorts | the heir | the common people | the commanders | the senior general | the middle general | the junior general | the soldiers |

**大游凶算** (PDF 59) uses the same scale for 大游's years in its palace (1–36) to say who is **harmed**.

## 4. 八門值事 (求四八門值事所在術 PDF 21–22)

門 = [開, 休, 生, 傷, 杜, 景, 死, 驚][⌊((N − 1) mod 240) / 30⌋], 30 years each, no 盈差: "求歲計值積年加門盈差六十 … 考古
推原 … 加之盈差, 反遭污穢, 故不取焉". Book list (PDF 21–22), every entry reproduced: 乾德二年 964 甲子 開; 天聖二年 1024 生;
元豐七年 1084 (printed 八年) 杜; 紹興十四年 1144 死; 嘉泰四年 1204 開; 至元元年 1264 生; 泰定元年 1324 杜; 洪武十七年 1384 死;
正統九年 1444 (printed 正德九年) 開; 弘治十七年 1504 生; 嘉靖四十三年 1564 杜; 天啟四年 1624 死; and the 甲午 years 994 休, 1054 傷,
1114 景, 1174 驚, 1234 休, 1294 傷, 1354 景, 1414 驚, 1474 休, 1534 傷, 1594 景, 1654 驚.

金鏡 (卷一 推八門占嵗計法; 卷四 推三門具不具) gives the same count, with no 盈差: "置上元甲子以來距所求積年 … 以大遊紀法七百二十去之,
不盡以三分紀法二百四十除之, 餘以三十約之為直門數 … 命起開門, 以次休生門左行八門". Its example: "開元十二年甲子即開門為直使, 至三十一年
甲午嵗即休門" (724 開, 754 休 ✓). This is the 王希明 rule; the older 李淳風 rule put 開門 itself on 太乙 (`judgement.md` §8).

Use: put the 值事門 on 太乙's palace and run the doors round (`judgement.md` §8) to read each region's door and 門具.

**The 時計 doors.** The two books describe them differently.
- **統宗** (PDF 22): doors counted from the solstice (積時 mod 120, ÷ 30; 冬至 counts 開 → 休 → 生 …, 夏至 starts at 杜). The engine
  follows this by default, on whichever 積時 `--hour-count` gives: 陽 開 休 生 傷, 陰 杜 景 死 驚.
- **金鏡** (卷一 推八門用法; 推冬至 / 夏至加時所直門法) uses only **four doors per 遁**, 30 時 each, in a different order:
  - 張良: "陽遁冬至甲日夜半甲子以後開門直使, 丙日日中甲午以後生門直使, 己日夜半甲子以後驚門直使, 辛日日中甲午以後休門直使, 三十時移門".
    The 陰遁 runs 杜 → 死 → 傷 → 景 on the same days.
  - Its summary: "陽遁四門開生驚休, 隂遁四門杜死傷景".
  - 王希明 takes the solstice's 時實 mod 120 ÷ 30 from 開 ("不拘其甲丙己辛日").

  "常以直門加太乙及主客大將 … 太乙三時一移, 大將一時一移". On the continuous hour count (`computation.md` §4) the two 金鏡 forms
  coincide. The engine gives 金鏡's sequence with `--hour-doors jinjing` (the 值事門 on 太乙, the other doors in the eight-door order,
  which 金鏡 does not give). Where the doors matter for an hour plate, give both.

## 5. 九星值符 and 文昌九宮

**九星值符** (明太乙九星所值吉凶之術 PDF 50–53; 淘金歌 PDF 23): ⌊((N − 1) mod 90) / 10⌋ → 天蓬, 天芮, 天衝, 天輔, 天禽, 天心,
天柱, 天任, 天英 (10 years each). The book then places the 值符 star on the palace of the year's 旬 儀 and flies the stars
through the nine palaces in the **洛書 numbering** (坎 1 坤 2 震 3 巽 4 中 5 乾 6 兌 7 艮 8 離 9: "坎一戊 坤二己 … 離九乙"), as in
年家 奇門; the 六儀三奇 tables for this (PDF 22–24) are too garbled in both text layers to use. The stars with their 斗 star,
州 and grade: 蓬 (招搖, 冀) 凶; 芮 (玄戈, 荊) 凶; 衝 (瑤光, 青) 凶; 輔 (闓陽, 徐) 吉; 禽 (衡, 豫) 吉; 心 (權, 雍) 吉; 柱 (璣, 梁)
凶; 任 (璇, 兗) 吉; 英 (樞, 揚) 吉 (PDF 51–53).

**文昌九宮** (明文昌九星行九宮所主術 PDF 53): ⌊((N − 1) mod 270) / 30⌋ + 1 → palace, 30 years each; the nine names 文昌 (1 乾,
冀), 玄鳳 (2 離, 荊), 明維 (3 艮, 青), 陰德 (4 震, 徐), 招搖 (5 中, 豫), 華明 (6 兌, 雍), 玄武 (7 坤, 益), 玄冥 (8 坎, 兗), 雄明 (9 巽,
揚). Under 甲乙 wind and rain; 丙丁 fire and quarrels; 庚辛 arms and deaths; 壬癸 floods, the consorts; 戊己 locusts.

## 6. 天乙, 地乙, 值符, 四神 (PDF 57–59)

| 神 | Book's character | Same place as … |
|---|---|---|
| **天乙** (太乙金神), 金 | "主兵革之事 … 其神經行之分, 兵戈大起 … 血流數里"; in years of continuous war "天乙臨之, 即有勝負"; helps the righteous, the unrighteous fall | 地乙: troops, building works, thieves, famine; 值符: great drought, arms, famine; 四神: floods, frost, troops, roads closed; 大游: war and chaos, famine; 小游: inferiors overrun superiors |
| **地乙**, 土 | "掌地之方域 … 有兵喪; 若臨無道之邦, 主飛蝗、疾疫, 五穀荒歉, 庶民流亡" | 值符: great drought, troops, building works, illness; 四神: floods and drought, illness, portents from the earth; 大游: war and death, famine, bandits; 小游: building works, harsh laws |
| **值符**, 火 | "天地之使 … 得道者助之, 失道者咎之": on a land without the Way, "火光旱涸之厄, 千里草木不生", war, epidemic, locusts | 四神: floods and drought uneven, epidemics; 大游: war, failed harvests; 小游: fires, war |
| **四神**, 水 | "紀綱有道之代即昌, 無道之代即亡"; in a 克戰 land with an unrighteous ruler: floods, drought, famine, bandits | 天乙: heavy rain; 地乙: rivers burst; 值符: flood or drought, war, famine; 大游: war, famine, displacement; 小游: unrest, epidemics |

**四神 克戰之鄉** (PDF 59): with 太歲 辰 / 戌 (the palace is lost in print); 四神 in 5 / 9 with 太歲 丑 / 未; in 7 / 3 with 太歲
巳 / 午: "尊卑相臨, 上凌下失序, 凶咎生焉" (water, drought, war, famine).

Dated: 武德五年 (622) 天乙 in 玉堂 (幽州): in 624 燕王 高開道 killed by his general (PDF 57); 應順元年 (934) 地乙 in 明堂 (梁益): 孟知祥
proclaims himself emperor of 蜀 and dies, his son 昶 succeeding (PDF 57); 天祐四年 (907) 四神 in 六宮 (雍): 唐 abdicates to 朱全忠 (PDF 59).

**推四神太乙立成曆** (PDF 58–59): for each block of three 太歲 years, the palaces of 四神, 天乙, 地乙, 值符 in the 上元 (第一,
四紀), 中元 (第二, 五紀) and 下元 (第三, 六紀) 紀; it equals the rule (中 = +8 steps, 下 = +4). Recipe values (`*` = the print
differs, mostly swapped 中 / 下 cells; the 丁卯 row is defective in print):

| 太歲 | 四神 上中下 | 天乙 | 地乙 | 值符 |
|---|---|---|---|---|
| 甲子乙丑丙寅 | 一 九 五* | 六 二 絳 | 九 五 一 | 五 一 九 |
| 丁卯戊辰己巳 | 二 絳 六* | 七 三 明* | 絳 六 二* | 六 二 絳 |
| 庚午辛未壬申 | 三 明 七 | 八 四 玉 | 明 七 三 | 七 三 明 |
| 癸酉甲戌乙亥 | 四 玉 八 | 九 五 一 | 玉 八 四 | 八 四 玉 |
| 丙子丁丑戊寅 | 五 一 九 | 絳 六 二 | 一 九 五* | 九 五 一 |
| 己卯庚辰辛巳 | 六 二 絳* | 明 七 三 | 二 絳 六 | 絳 六 二 |
| 壬午癸未甲申 | 七 三 明 | 玉 八 四* | 三 明 七 | 明 七 三* |
| 乙酉丙戌丁亥 | 八 四 玉 | 一 九 五* | 四 玉 八 | 玉 八 四* |
| 戊子己丑庚寅 | 九 五 一 | 二 絳 六 | 五 一 九 | 一 九 五 |
| 辛卯壬辰癸巳 | 絳 六 二* | 三 明 七 | 六 二 絳 | 二 絳 六* |
| 甲午乙未丙申 | 明 七 三* | 四 玉 八 | 七 三 明 | 三 明 七 |
| 丁酉戊戌己亥 | 玉 八 四 | 五 一 九 | 八 四 玉 | 四 玉 八 |
| 庚子辛丑壬寅 | 一 九 五 | 六 二 絳 | 九 五 一 | 五 一 九 |
| 癸卯甲辰乙巳 | 二 絳 六 | 七 三 明 | 絳 六 二 | 六 二 絳 |
| 丙午丁未戊申 | 三 明 七 | 八 四 玉 | 明 七 三* | 七 三 明 |
| 己酉庚戌辛亥 | 四 玉 八 | 九 五 一* | 玉 八 四 | 八 四 玉 |
| 壬子癸丑甲寅 | 五 一 九 | 絳 六 二 | 一 九 五 | 九 五 一 |
| 乙卯丙辰丁巳 | 六 二 絳 | 明 七 三* | 二 絳 六 | 絳 六 二 |
| 戊午己未庚申 | 七 三 明 | 玉 八 四 | 三 明 七 | 明 七 三 |
| 辛酉壬戌癸亥 | 八 四 玉 | 一 九 五 | 四 玉 八 | 玉 八 四 |

(絳 = 絳宮, 明 = 明堂, 玉 = 玉堂.) Which column applies: the 紀 of the 年計 (`computation.md` §3): 紀 1 and 4 上, 2 and 5 中, 3 and 6 下.

**金鏡's copy** (卷五 四神三元五紀立成) is the cleaner witness. Of its 720 cells, 690 equal the rule; the asterisked 統宗 cells
above are slips. The exception is its 直符 中元 column from 辛卯 to 癸亥 (30 cells), printed three steps ahead.
- **Rule** (推四神太乙法): "置上元甲子所求積年 [3,361 at 724] 以一百八十去之, 不盡以三十六除之為紀數 … 入紀有五, 三十六為一紀:
  第一甲子, 第二庚子, 第三丙子, 第四壬子, 第五戊子; 置入紀年以三除之為宮數 … 命起一宮, 順行盡九宮, 又以絳宮明堂玉堂接之".
- **Starts**: 天乙 starts at 6 and 直符 at 5, each "順行盡九宮, 又以三宮接之". 地乙's text is missing in 金鏡; its column starts at 9.
- **Natures**: 天乙 "金神 … 取六宮金氣主兵革"; 直符 "火神 … 天帝之使者". At 724 (下元 甲子) 金鏡's table and the engine agree:
  四神 5, 天乙 絳宮, 地乙 1, 直符 9.

## 7. 大游, 大游天目, 小游 (PDF 59–60)

**大游** ("驅六宮之氣, 金神也"): 36 years per palace (12 理天, 12 理地, 12 理人), never 中五. 《經》: "太乙至陽宮, 遼東不見兵;
太乙至陰宮, 中國可全身" — in the 陽宮 (8 3 4 9) the calamity falls on the north-eastern peoples, in the 陰宮 (2 7 6 1) on the
"夷狄"; the book's centre is the Chinese realm. With 五福: war in the opposite land; 太乙: great wars, sky portents; 地乙:
bandits, locusts; 值符: war, great drought; 四神: floods and drought, famine; 小游: war, death, floods and drought. Dated:
長興元年 (930) 大游 入七宮 (梁益): 東川 and 西川 revolt, years of war in 蜀 (PDF 59). 大游凶算: §3.

**大游天目** ("土神 … 主威刑, 行訪察"): 18-step cycle from 未 with 乾 and 坤 doubled. Where it stands, a ruler who shows mercy
avoids ruin; one who oppresses meets it quickly. The 統宗's own 積 figures for it (正德庚辰 424,517; 崇禎甲申 424,652) belong to
another count, and no example tests it.
- **Count.** Both books count it from a **甲寅** 上元 (統宗: "亦初甲寅之歲積"). 金鏡 (卷五 推大遊天目所在法): "置上元以來積年,
  以天目元法七十二去之, 不盡以天目周法十八去之, 命起天道順行十六神, 遇大武隂徳重留一筭". With 金鏡's 甲寅 count (shared with
  大遊), the 盈差 on N is **16**; the 統宗's printed 216 is a no-op for a cycle of 18, so the engine, which had used it, was off by two
  places; it now uses 16.
- **Step.** 金鏡's 大遊 constants scale the year plate by 12 years: "太乙行宮三十六〈以三乘十二〉", "天目周率二百一十六〈以十二乘
  十八〉", 紀法 720, 元法 4,320. They imply a step of 12 years (216-year cycle). The 統宗 says "三十六年經行二周" (yearly).
- **Example.** 724 is 丑 by the yearly reading, 寅 (11th of 12 years) by the 12-year reading. The engine prints both:
  `大游天目` (yearly) and `大游天目 12年` (cycle 216, 盈差 106), with the step marked open.
- **The 大遊 plate.** 金鏡 gives a full one: at the 甲寅 上元, 大遊 太乙 in 7, 天道 its 天目, 子 its 計神.

**大游** in 金鏡 (卷五 推大遊太乙所在): "巡考八宮, 與小遊同宮一考三十六年, 十二年治天, 十二年治地, 十二年治人 … 二百八十八年一周 …
太乙在陽宮遼東不見兵, 太乙在隂宮蜀漢可以全身". Its near 上元 is 晉穆帝永和十年 甲寅 (354): "至今開元十二年甲子計三百七十一年".

**小游** = the 年計 太乙 (`computation.md` §5): "主饑饉、兵革、水旱流亡". 金鏡 counts it from 3,361 at 724 (卷五 推小遊太乙積年法,
"與四神天乙地乙直符同用": palace 1, first year), the same as the 年計 太乙. With 四神: hunger; 值符: great wars; 天乙: heaven sends
disaster; 地乙: drought, "寸草不生"; 五福: disaster turns to blessing; 君基: disaster in that land, do not raise troops; 臣基:
ministers harmed; 民基: epidemics among the people. Dated: 天祐元年 (904) 小游 六宮 (雍): 朱全忠 forces the move of the capital to
洛陽, 長安 demolished (PDF 60).

## 8. The three banners; 九宮貴神

- **三旗** (PDF 87–88): 太歲青龍旗 = the year branch (12-year, from 子); **太陰黑旗**: +15, 36-year cycle, 3 years per branch from 亥
  逆; **宮氣赤旗**: 亥 申 巳 寅 逆, 1 year each (40-year 大周) — its 盈差 is not printed, so it is not computed.
- **九宮貴神** (PDF 77–86): a 27-year count ("小周法三九") through the nine palaces in the 洛書 numbering, 逆 from palace 1: 一 太乙,
  九 天乙, 八 太陰, 七 咸池, 六 青龍, 五 天符, 四 招搖, 三 軒轅, 二 攝提. Its 盈差 is not printed; not computed.

## 9. 陽九, 百六 and the 水旱 list (PDF 73–77)

- **陽九**: r = mod1(N + 130, 4,560), 456 years per 小元 (1–10). **百六**: r = mod1(N + 2,050, 4,320), 288 years per 小限
  (1–15). "大數之終 = 臣弒君、子弒父; 小數之終 = 大國弱小國強、女后專權; 陽極火旱, 陰極水澇" (PDF 73–75).
- **金鏡's dated periods** (卷七 推太嵗有陽九之災法, 推太乙有百六之厄法), counted from its 甲寅 上元 (13,331 at 724), agree with
  both 盈差:
  - **陽九**: 周平王二十年 庚寅 (751 BC) 第七, 周赧王二十年 丙寅 (295 BC) 第八, 漢桓帝延熹五年 壬寅 (162) 第九 ("桓靈道喪"),
    隋義寧二年 = 武德元年 戊寅 (618) 第十 ("隋祿永終歸於我唐"), and "開元十二年以後三百五十年方會陽九" (1074).
  - **百六**: 秦始皇二十四年 戊寅 (223 BC) 第十四, 漢明帝永平九年 丙寅 (66) 第十五, 東晉永和十年 甲寅 (354) 第二元一,
    貞觀十六年 壬寅 (642) 第二元二.

  The earlier entries (炎帝, 少昊, 舜, 夏, 殷) continue the same steps. 金鏡's reading: "若入元之始及元之末, 或與太嵗衝併於分野,
  亡國弒君事也" (陽九); 百六 "其災為簒弒之禍".
- **The 陽九 / 百六 邦** (金鏡 only; the engine's `bang` field, reading 38 years for 陽九). Within its period each moves through the 12 邦 from 寅 順:
  - 百六 "二十四年移一邦" (288 / 12);
  - 陽九 printed "十三年移一邦", which should be 38 years (456 / 12).

  The 邦 is read by the 十二辰 分野 (`regions-and-hexagrams.md` §1.2).
- **陰陽水旱括** (PDF 74): within one 元: after 106 years a 陽九 (drought, 9 years); +374 a 陰九 (flood, 9); +480 陽九 (9);
  +720 陰七 (7); +720 陽七 (7); +600 陰五 (5); +600 陽五 (5); +480 陰三 (3); +480 陽三 (3); "總 4,617 策" (4,560 + 57 disaster
  years). The list's 4,617 does not fit the 4,560 cycle the rule uses, and the book gives no dated example. **The skill
  reports the 陽九 / 百六 position only and does not date droughts or floods from this list.**
- **明陽九百六大游行限觀曆術** (PDF 76–77): dynasty lengths from 大游 trigram periods (外卦 10 years, 80 = 1 境, 57 境 = 4,560;
  內卦 36 years per palace, 288 = 1 境, 15 境 = 4,320) and the accession year's 干支 put on 大義, reading 太陽 / 陰主. The worked
  example (漢高祖) is garbled.

## 10. 十精太乙 (weather 神 for the month, day and hour 計; PDF 196–198, 155)

Ten counters, all "求之惟時計, 冬至陽局, 夏至陰局, 陰局取陽局對衝": 1 天皇 (mod 20 on the 16 positions from 武德, the 四維
doubled); 2 帝符 (mod 20 from 陰主, the 四正 doubled); 3 天時 (mod 12 from 呂申); 4 太尊 (mod 4: 地主, 太簇, 大威, 高叢); 5 飛鳥
(mod 9, palaces from 1); 6 五行 (mod 5: palaces 1 8 3 9 7); 7 八風 (mod 9 from palace 2); 8 五風 (mod 9: 1 3 5 7 9 2 4 6 8); 9 三風
(mod 9: 3 7 2 6 1 5 9 4 8); 10 太乙數 (the 局). Readings: in the same palace as 太乙 in a 陽宮 = drought or wind, in a 陰宮 = rain;
天皇 with 太乙 in a 陽宮 = solar halo, darkness by day; in a 陰宮 = lunar halo; with 天目 in 旺相 = halo and great wind; the sky's
colour decides (thick = rain, thin = wind, yellow mist = dim, red = hot wind, clear white = cold wind).

**十精雲氣** (PDF 197–198): when 太乙 changes palace, watch the clouds at sunrise, noon and sunset: 青 with a 計 of 3 or 4 → the change
at 寅卯 hours; 赤 with 9 or 2 → 巳午; 白 with 7 or 6 → 申酉; 黑 with 1 or 8 → 亥子.

**金鏡's version** (卷七 推天皇 … 推太乙數; 推十精太乙) is clearer.
- **Which 積**: "演紀尋元步厯考數, 並起上元甲子求嵗月日時之積十精, 以陽遁所衝即各得隂遁十精所在也". Each 精 is counted on the 積年
  for the year (the 統宗 N: 景祐元年 = 10,154,950 elapsed) and on the 積月 / 積日 / 積時 for the short 計. The 陰遁 position is the
  opposite of the 陽遁 one.
- **Cycles and starts**:
  - 天皇: mod 20 from 武德, staying twice on 陰德, 大炅, 大武, 和德.
  - 帝符: mod 20 from 陰主, twice on 地主, 高叢, 大威, 太簇.
  - 天時: mod 12 from 呂申.
  - **太尊**: mod 4 from 8, "順行四正宮" = 8 4 2 6 (子 卯 午 酉; the 統宗's 地主 太簇 大威 高叢 runs the other way).
  - 飛鳥: mod 9 from 1.
  - 五行: "小周五 … 命起一宮以三五七九二四六八" (garbled; the 統宗 has 1 8 3 9 7).
  - 三風: mod 9, 3 7 2 6 1 5 9 4 8.
  - 五風: mod 9, 1 3 5 7 9 2 4 6 8.
  - 八風: mod 9 from 2, "二三五六七八九一" (eight places printed).
  - 太乙數: the 局 ("五子元七十二之數").
- **Readings**:
  - 天皇 with 太乙: halo and great wind in the east, halo and clouds in the west, darkness in the south, gloom in the north.
  - 帝符, 太尊, 天時, 五行 or 八風 with 太乙: clear and dry in a 陽宮, rain in a 陰宮 ("合陰合陽者在位也").
  - 飛鳥 with 太乙: wind from its quarter.
  - 太乙數 30: halo and wind; 40: rain and yellow fog.

The 十精 are not in the engine; with 金鏡's rules they could be computed (a pending follow-up). Use them only to explain the
book until then.

## 11. What is computable

| Computed by the engine (`cn taiyi --year Y`) | Not computed |
|---|---|
| 君基, 臣基, 民基, 天乙, 地乙, 值符, 四神, 大游, 小游, 八門值事, 九星值符, 文昌九宮, 太陰黑旗, 陽九, 百六, with years in place; 五福 (盈差 115, §1); 大游天目 (盈差 16, yearly, and the 12-year alternative, §7); the 陽九 / 百六 邦 (§9) | 宮氣赤旗, 九宮貴神 (no 盈差 in either book), 飛符 (no placement rule in either book), the 九星 flight through the palaces, the 十精 (rules in 金鏡, §10; not yet implemented), the 水旱 dating |

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| 金鏡 | 王希明《太乙金鏡式經》 (四庫全書本, Wikisource transcription): 卷一 推八門用法, 推冬至 / 夏至加時所直門法, 推八門占嵗計法; 卷四 推三門具不具; 卷五 推積年法, 推君基 / 臣基 / 民基 / 五福太乙法, 推大遊太乙入紀年及天目法, 推大遊天目所在法, 推小遊太乙積年法, 推四神 / 天乙 / 直符太乙法, 四神三元五紀立成; 卷七 推太乙積年法, 十精 (推天皇 … 推太乙數, 推十精太乙, 推𠉀十精太乙雲氣法), 推太嵗有陽九之災法, 推太乙有百六之厄法; 卷八 九宮分野 (絳宮 交州) | `~/Desktop/newBooks/wikisource/wikisource-太乙金鏡式經.txt`; text `.cache/text-cn/taiyi/wikisource-太乙金鏡式經.txt`; note `../../book-notes/taiyi-shenshu/wang-ximing-taiyi-jinjing-shijing.md` |
| 統宗 | 《太乙神數》 (此書係《太乙數統宗大全》原版; 罹軒 點校, 中州古籍 1993): 小周法 (PDF 20), 八門值事 and 歲計八門略例 (PDF 21–22), 九星 / 淘金歌 (PDF 23, 50–53), 文昌九宮 (PDF 53), 君基 / 臣基 / 民基 (PDF 54–55), 五福, 五福吉算 (PDF 56–57), 天乙金神, 地乙, 值符 (PDF 57–58), 四神, 四神克戰之鄉, 推四神太乙立成曆 (PDF 58–59, read from the page images), 大游, 大游凶算, 大游天目 (PDF 59–60), 小游 (PDF 60), 分野 of 絳宮 / 明堂 / 玉堂 (PDF 64–68, 93), 陽九百六, 陰陽水旱括, 行限觀曆 (PDF 73–77), 九宮貴神 (PDF 77–86), 三旗 (PDF 87–88), 十精太乙, 十精雲氣 (PDF 196–198) | `~/Desktop/newBooks/太乙神数统宗大全（原版）.pdf`; text `.cache/text-cn/taiyi/太乙神数统宗大全.txt` |
