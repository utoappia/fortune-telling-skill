# 玄空飛星 Flying Stars: the chart, formations, star meanings, pairs, water by period, annual and monthly stars

> **Use this file when** you build or read a building's 玄空 (Xuan Kong) flying-star chart: how the engine constructs
> it from the period and the facing, what 旺山旺向 / 上山下水 / 雙星 and the other formations mean, which stars are timely
> in period 9, what each star and each star pair means (李居明's verses, Goh's 81 pairs, Sang, Han's three-star
> combinations), where water and mountains belong by period (零神 / 正神 / 照神, 城門訣), and the annual and monthly stars
> with 五黃, 二黑, 太歲, 歲破 and 三煞. The engine command is `cn xuankong` (`../GUIDE.md` §8). Form comes first
> (`form-school.md`); people's directions are `eight-mansions.md`.

## Contents
1. [Roots and lineage](#1-roots)
2. [Inputs: period and facing](#2-inputs)
3. [Building the chart (下卦), as the engine does it](#3-building-the-chart)
4. [Formations](#4-formations)
5. [The nine stars: timely and untimely](#5-the-nine-stars)
6. [How to read a chart](#6-how-to-read)
7. [Star pairs and three-star combinations](#7-pairs)
8. [Water and mountain by period: 零神, 正神, 照神, 城門訣](#8-water-by-period)
9. [Annual, monthly, daily and hourly stars](#9-annual-and-monthly-stars)
10. [太歲, 歲破, 三煞, 五黃, 二黑](#10-afflictions)
11. [Period 9 (2024–2044)](#11-period-9)
12. [Other "紫白" systems in the library](#12-other-systems)
13. [Sources](#sources)

Page key as in `foundations.md`. The star and pair readings include illness, death, fertility and crime statements
from the books; report them at the book's own confidence under the reading policy (`../../SKILL.md`), never as a
diagnosis or a certainty, and with the health reminder.

---

## 1. Roots

- **The root texts** (楊筠松 tradition; the modern books interpret them, and the verses state none of the chart
  mechanics):
  - 《青囊奧語》: "雌與雄，交會合玄空 … 明玄空，只在五行中，知此法，不須尋納甲" (lines 12–16); "顛顛倒，二十四山有珠寶；順逆行，
    二十四山有火坑" (line 20), which 玄空 reads as the mountain and water stars flying forward or backward and giving
    旺山旺向 or 上山下水; "第六秘，八國城門鎖正氣" (line 28; 城門, §8).
  - 曾文辿《青囊序》 with 蔣大鴻's 傳 (地理辨正): "知其衰旺生與死 … 但逢死氣皆無取", 傳 "衰旺有運，生死乘時" (lines 166–168:
    time decides, the principle of the periods); "山管山兮水管水" (162); "山上龍神不下水，水裡龍神不上山" (186: mountain
    stars belong on mountains and water stars in water, the source of the names 上山 / 下水, §4); "陽山陽向水流陽，執定此說
    甚荒唐" (178, against fixed yin-yang rules).
  - 《天玉經》 verse: "惟有挨星為最貴，泄漏天機秘" (挨星 = the flying stars, line 176); "東西父母三般卦" (143) and "天地父母三般卦"
    (186: 三般卦, §4); "北斗七星去打劫，離宮要相合" (271: 七星打劫); "前兼龍神前兼向 … 明得零神與正神" (291: 兼向 and 零神 /
    正神, §8). Its Siku commentary reads all of these the 三合 way (挨星 started from the facing by 長生, 正神 = the branches):
    quote the verse for 玄空 terms, the commentary only as the 三合 view.
- **The 替卦 caveat.** 《青囊奧語》 opens with four groups of mountains, "坤壬乙，巨門從頭出；艮丙辛，位位是破星；巽辰亥，盡是武曲位；
  甲癸申，貪狼一路行" (lines 6–8), which 玄空 reads as the star numbers 2, 7, 6, 1 given to those twelve mountains: the root
  of 替卦. The full 替卦 table (the other twelve mountains) is **not stated** in this verse, in 天玉經, in the 地理辨正
  fragment, or in any modern book of the library. The engine computes 下卦 charts only. Han Module 4 (p.156) prints a
  different, 三合 version of the same opening ("坤壬乙 文曲從頭出 … 乾甲丁 貪狼一路行", the four 三合 water frames) and calls
  it 青囊奧語: all four lines differ from the text; say which version is meant if the opening is quoted.
- **沈氏玄空學** (沈竹礽), the modern standard on which Joseph Yu and 李居明 build (李 quotes its 陽宅三十則, pp.160–161),
  and **宅運新案** are **not in the library**, nor are 地理辨正 卷三–五 (蔣's commentary on 天玉經 and 青囊奧語).
- Library books that construct charts: Moran/Yu (pp.155–162, rules and one worked chart; the 216 charts are images),
  Han Module 1 (pp.232–245, three worked charts), 李 (pp.73–78, rules and formations), Wikipedia (pp.22–27, rules).
  Diamond (pp.138–187) and Goh (2022 pp.34–59; 2020 chunks 19–20) read charts. All of the worked charts check out
  when recomputed (Han P8 酉 facing, P7 丙 facing, P8 寅 facing; 李 7運 子山午向; Goh P7 丙山壬向; Moran/Yu P7 N1).
- Schools that reject 玄空: 邵 (ch.39, PDF 154–156: "turns good houses into bad"; he keeps only the period and annual
  五黃, but admits "玄空流年飛星還是很準"); the 課件 course (p.7: useless above about six floors). Sang's "Xuan Kong"
  (ch.6) is a different, timeless house-number system (§12).

## 2. Inputs

**The period of the building** (三元九運, `foundations.md` §8). Which date counts is disputed:

| Date that fixes the period | Books |
|---|---|
| Construction **completed** (roof on, "capped") | Moran/Yu p.146 ("completed construction"; from municipal or tax records); 李 pp.161–162 (completion of the building; renovation never changes it, rebuilding does); Zi pp.7–8 (capped after the period's 立春; a building straddling two periods may have mixed charts); Shen p.49 ("the year the house was built"); Xu p.171 ("construction date") |
| **Move-in** / first occupation | Han Module 1 pp.232–236 (the move-in date gives the period star: the "cosmic trinity" of roof, walls and inhabitants changes when new people move in); Wikipedia pp.21–22 (occupation; a house built in 2003 and first occupied after 立春 2004 is period 8; a major renovation changes it) |
| Completion **and** first occupation | Goh 2020 chunk 19; Goh 2022 pp.27–32 |
| Change of chart by work | Diamond pp.44, 168–175: gutting the roof or ceiling creates a new chart; a later addition is its own mini-grid; a moved or prefab house takes a chart on its new site; a small quake shift does not; 李: renovation never, rebuilding yes |

**Default: the completion (roof-on) date of the building**, with the move-in chart as a second reading when the two
dates fall in different periods (most books, and the classical 沈氏 practice the Hong Kong books follow, use
completion). Say which date was used. If the user knows neither, ask for the year the building was finished; failing
that, the year they moved in, and say the chart is provisional. Never guess the period from the style of a building.

**The facing** (向) in degrees, measured as in `foundations.md` §9 and judged as in `../GUIDE.md` §3.2. The facing of the
**house**, not of the door, sets the chart (Yu pp.9–10; VIP c8–12; Han's door rule is a way of finding the house
facing, Module 1 pp.246–252). The sitting (坐) is opposite. Flats: `../GUIDE.md` §3.2.

## 3. Building the chart

The rules as stated by Moran/Yu (pp.155–160), Han Module 1 (p.235), 李 (pp.73–78) and Wikipedia (pp.22–27); they
are equivalent and reproduce every worked chart in the library. This is the 下卦 (正向) chart; for a facing within 3°
of a mountain boundary the books call for a 替卦 chart they do not give (`foundations.md` §7).

1. **Period chart (運盤)**: put the period number in the centre and fly it **forward** along the Luoshu path (centre →
   NW → W → NE → S → N → SW → E → SE). Period 9: C 9, NW 1, W 2, NE 3, S 4, N 5, SW 6, E 7, SE 8.
2. **Mountain star (山星, 坐星, 丁星)**: the period-chart number in the **sitting** palace goes into the centre.
   **Water star (向星, 水星, 財星)**: the period-chart number in the **facing** palace goes into the centre.
3. **Direction of flight** for each: forward (順) or backward (逆), by the polarity of the mountain in the same
   position (地元 1 / 天元 2 / 人元 3) as the sitting mountain (for the 山星) or the facing mountain (for the 向星), taken
   in the home palace of the number that entered the centre (李 p.75). Compressed (Han p.235; Moran/Yu p.160):

| Number entering the centre | sitting / facing in mountain 1 (壬 甲 丙 庚 丑 辰 未 戌) | mountain 2 (子 卯 午 酉 艮 巽 坤 乾) | mountain 3 (癸 乙 丁 辛 寅 巳 申 亥) |
|---|---|---|---|
| odd: 1, 3, 7, 9 | forward | backward | backward |
| even: 2, 4, 6, 8 | backward | forward | forward |
| **5** | as the **period** number's parity (Han: "star #5 follows the Period Star"; Moran/Yu p.160; Wikipedia) | | |

   李 (p.77) states the 5 rule as "use the sitting / facing mountain's own polarity"; it gives the same result,
   because the 5 always lands in a palace of the period number's parity.
4. **Fly** each star along the same path, forward (+1 each step) or backward (−1 each step).
5. **Notation**: mountain star top left, water star top right, period star below (Han; Moran/Yu p.157; Goh); 李 adds
   the annual star bottom right ("四星匯聚", p.78). The engine labels them explicitly.

**Worked check** (Moran/Yu p.160; recomputed): period 7, sitting 壬 (N1), facing 丙 (S1). Period chart C 7, NW 8, W 9,
NE 1, S 2, N 3, SW 4, E 5, SE 6. 山星 = 3 (N palace), N1 is mountain 1, 3 is odd → forward; 向星 = 2 (S palace), S1
mountain 1, 2 even → backward. Result (山/向): C 3/2, NW 4/1, W 5/9, NE 6/8, S 7/7, N 8/6, SW 9/5, E 1/4, SE 2/3: both 7s at
the facing (雙星到向; Han p.242 has the same chart).

**Equivalences and slips in the books**: 邵 prints 7運 子山午向 with the stars flown the wrong way and calls it 雙星到向 (the
correct chart, as 李 has it, is 山星 3 逆, 向星 2 順, both 7s at the **sitting**: 雙星到坐) (邵 ch.39, PDF 155). Diamond's
centre table prints west-facing P4 as 6–2 (should be 2–6, p.160). Shen (pp.42–43) builds only the period chart.

## 4. Formations

Where the period star of the mountain chart and of the water chart land decides the four basic types (李 pp.13–14,
78–81; Diamond pp.67, 173–187; 白 cases 43, 90; Moran/Yu name none):

| Type | Mountain-chart period star at | Water-chart period star at | Books' reading |
|---|---|---|---|
| **旺山旺向** (到山到向) | the sitting | the facing | people and money both; wants a mountain (or something tall) behind and water or open space in front (李; Diamond) |
| **上山下水** (倒山倒向) | the facing | the sitting | the reverse: wants water behind and a mountain in front; poor for people and money otherwise (李; Diamond "reversed"; 《青囊序》's "山上龍神不下水" in reverse) |
| **雙星到向** | the facing | the facing | money; Diamond: wants a mountain **and** water in front (water nearer, mountain beyond); **李 (pp.80–81, 144–145) brands it dangerous to health** ("rich, then ill or dead", "雙星劫財"); most books read it as a money formation |
| **雙星到坐** | the sitting | the sitting | health and relationships; money only with water or openness behind (李 pp.80, 124–125: in a 7運 子山午向 office he seats the boss in the double-7 sector and opens a window or puts water there); Diamond: water behind helps money |

Special patterns (李 pp.135–145; Diamond; Han Module 4 pp.207–208):
- **伏吟**: a mountain or water chart with 5 in the centre flown forward, identical to the Luoshu (元旦盤); **反吟**: 5 flown
  backward. 7運 甲山庚向 and 庚山甲向 are 伏吟 (李; correct). Goh (2022 p.36) reads 1-6 pairs in 反吟 / 伏吟 houses with a
  door there as loss of wealth.
- **合十**: 李's definition: period star + mountain star = 10 in every palace (or period + water star); his example 7運
  子山午向. Others define 合十 as mountain + water = 10, or a star + the palace's Luoshu number = 10 (李 p.141 vs the
  common usage noted in the extraction). The engine uses 李's by default (the only definition printed in the library;
  `--heshi pair` gives 山 + 向). Read as harmony, "good marriage".
- **父母三般卦**: every palace holds one of 1-4-7, 2-5-8, 3-6-9 (example 8運 坤山艮向, an 上山下水 chart "rescued");
  **連珠三般卦**: every palace holds three consecutive numbers (example 7運 巽山乾向) (李 pp.143–144). Diamond: 8運 NW1
  (辰山戌向) = 連珠 and "bad for elderly women" (her claim).
- **入囚 (Money Lock / People Lock)** (Diamond pp.140, 151): the centre water (or mountain) star equals the **current**
  period → "locked" for the period; cure with generous visible, audible water on the property and an open plan. A
  period-8 house facing NW (water star 9 in the centre) is money-locked in period 9; one facing SE (mountain star 9 in
  the centre) is people-locked from 2024 (Diamond; recomputed). A chart is never locked in its own period.
- **出卦 / 兼向**: `foundations.md` §7.

**Lists by period** (下卦 charts; a facing is named by its mountain):
- **Period 7** (李; 白 case 43, verified): 旺山旺向 酉山卯向, 卯山酉向, 辰山戌向, 戌山辰向, 乙山辛向, 辛山乙向; 上山下水
  甲山庚向, 庚山甲向 (also 伏吟), 乾山巽向, 巽山乾向, 亥山巳向, 巳山亥向 (the last four from the chart rules, also 連珠三般卦;
  李 names 甲山庚向); the four 旺山旺向 of 卯 / 酉 and 乙 / 辛 are also 反吟.
- **Period 8** (李 pp.13–14; Diamond pp.173–187; verified): 旺山旺向 乾山巽向, 巽山乾向, 亥山巳向, 巳山亥向, 丑山未向,
  未山丑向; 上山下水 坤山艮向, 艮山坤向, 申山寅向, 寅山申向, 辰山戌向, 戌山辰向; 雙星到向 facing N1, E1, S2/S3, W2/W3;
  雙星到坐 facing N2/N3, E2/E3, S1, W1; 未山丑向 and 丑山未向 are also 合十 and 反吟; 坤山艮向, 艮山坤向, 申山寅向,
  寅山申向 are 伏吟 and 父母三般卦; 辰山戌向, 戌山辰向 連珠三般卦. KEW (p.31) lists exactly the 16 period-8 facings whose water star 8 is at the
  front (without naming the period: it is not advice for other periods).
- **Period 9**: no library book prints a list. **Computed with the rules of §3: under 下卦 no facing is 旺山旺向 or
  上山下水 in period 9**; every chart is 雙星到向 or 雙星到坐. 雙星到向: facing N2/N3 (午山子向, 丁山癸向), NE2/NE3, E2/E3,
  SE1, S1, SW1, W1, NW2/NW3. 雙星到坐: facing N1, NE1, E1, SE2/SE3, S2/S3, SW2/SW3, W2/W3, NW1. 伏吟 (5 forward in one
  chart): 丙山壬向 and 壬山丙向; 反吟 (5 backward): 子山午向, 癸山丁向, 午山子向, 丁山癸向. 合十 (李's definition): 乾山巽向,
  亥山巳向 (山 + 運), 巽山乾向, 巳山亥向 (向 + 運). The engine's `formations` gives the same results for all 24 facings. These are the engine's results,
  not a book's; 旺山旺向 in period 9 would need the 替卦 charts the library lacks.

## 5. The nine stars

**Timeliness** (Moran/Yu pp.151–153): the ruling star is the current period's; the previous one is retiring (still
influential); the next is the future ruler; the one after is an "apprentice"; the rest are "dead". 李 (period 8): 8
current, 9 future (good), 1 "未來吉星", 2–7 out of season. **In period 9 (by the same wheel): 9 ruling; 8 retiring; 1
future; 2 growing; 3–7 out of season** (Han Module 4 p.146 for period 9: door on 9 or the coming 1 and 2). A star in
season (得令) shows its good side, out of season (失令) its bad side.

**By nature** (Moran/Yu p.150): 1, 6, 8 good; 2, 3, 7 bad; 4 neutral; 5 worst; 9 amplifies whatever it accompanies.
Sang (pp.176–177) and the 紫白 books fix them for good (1, 4, 6, 8 good; 2, 3, 5, 7 bad; 9 enhancer) regardless of the
period; the 玄空 books (李, 白, Moran/Yu) make them period-dependent. Default: period-dependent (玄空); the fixed values
belong to the 紫白 annual system (§12).

| Star | Family | In season | Out of season (books' claims) |
|---|---|---|---|
| 1 一白 water | middle son | wisdom, fame, official rank, career (Moran/Yu; 李) | marital conflict, separation (Moran/Yu); "peach-blossom" trouble (李) |
| 2 二黑 earth | mother | health, fertility, land and property (Moran/Yu; Goh) | **病符**: illness, losses, widowhood (李; Moran/Yu; Biktashev p.150: mountain 2 at the bed is the most virulent — move the bed) |
| 3 三碧 wood | eldest son | abundant wealth (Moran/Yu) | disputes, lawsuits, theft (all) |
| 4 四綠 wood | eldest daughter | 文昌: scholarship, writing, romance (all) | affairs, scandal (李; Moran/Yu) |
| 5 五黃 earth | — | power, success (only in its own period, Moran/Yu) | the worst: catastrophe, accidents, illness, death (all; 李: 正關煞) |
| 6 六白 metal | father | authority, dignity, 偏財 (李; Moran/Yu) | solitude, lawsuits (Moran/Yu) |
| 7 七赤 metal | youngest daughter | speech, singers, fortune-tellers, financial gain (李; Moran/Yu) | robbery, fire, accidents, lungs (李; Moran/Yu) |
| 8 八白 earth | youngest son | steady wealth, property (all; the period-8 star) | harm to the young, loneliness (Moran/Yu) |
| 9 九紫 fire | middle daughter | celebrations, promotion, love, property; **the period-9 star** (李; Xu p.171 "future prosperity, joy") | fire, eyes, heart, litigation (李; Moran/Yu) |

Also: Wikipedia pp.27–33 (body part, family, timely and untimely by star; cross-check only); Zi pp.44–48 (objects,
colours, body parts by star); Xu pp.170–171 (one-line meanings).

## 6. How to read

**Mountain star = people** (health, relationships, family, benefactors); **water star = money** (wealth, career,
opportunities) (Han Module 1 p.117; Goh 2020 chunk 20; Diamond; 李). Each needs its matching form: a timely mountain
star wants something tall and solid in its palace (a higher building, a hill, a wall, tall furniture); a timely water
star wants water, openness, a door, a road, activity (青囊序; Diamond pp.67, 178–183; Wikipedia pp.15–21; 白 case 39:
坐實朝空 only with a facing in season). An untimely water star with real water, or an untimely mountain star with a
mountain, is the bad case.

李's nine rules (九大要訣, pp.127–137), the fullest reading procedure in the library:
1. A **氣口** (door, window, fan, extractor) activates whatever star is in its palace; 1, 6, 8 (and in period 9, 9) are
   the stars to have there.
2. Let the period-ruling star rule ("一貴當權，群凶懾服"): move the door or the main activity to the palace of the
   current star.
3. Only the mountain and water stars matter for the house; the period star can be ignored (Sang reads the period star
   too; 李's own view).
4. The annual star "吊入" (flies in) changes things each year (§9).
5. Pure-yin or pure-yang pairs are worse (yin 2 4 7 9; yang 1 3 6 8).
6. Annual star against the house star: **生入** (the annual star produces the house star) best; 比旺 (same phase) good;
   退氣 (the house star produces it) draining; 冲煞 (it controls the house star) bad; 勞死 (the house star controls it)
   tiring.
7. The first-written (mountain) star dominates the second.
8. Yin stars (2 4 7 9) under attack are the worst.
9. 反吟 / 伏吟 (§4).

Other reading rules:
- **Where to lay the chart**: over the plan from its centre, as a 3 × 3 grid or as 45° sectors (`interior.md` §2), and
  again over each room, bed and desk; for bed and desk 李 uses the **annual** chart (pp.87–88, 157–159).
- **Rooms by star** (李 pp.124–127 office case; VIP c97–100; Diamond pp.132–135): the boss or main earner in the palace
  of the current star; study and writing where 1 and 4 meet (白 case 69: 一四同宮 is the "real" 文昌); bedrooms away from
  2 and 5 (Zi p.85: the couple's bedroom not on 5, 2, 3, 7); kitchen and toilet where untimely water stars or 2 / 5 are
  (they "suppress"; Han Module 1 pp.169–181); stove judged by the star its fire mouth faces (李 p.164: toward 1 or
  3 / 4 good, 8 fair, 9 minor, 7 fire attacks metal, 2 / 5 "病灶").
- **The centre** (天心) is activated by a staircase, bathroom, stove or heavy use (Diamond pp.132–135, usually
  negative); Han (Module 1 p.178): keep it open.
- Annual stars matter only where you spend at least an hour a day (Diamond p.121).
- Confirm a chart against the household's past, as Yu does for an uncertain facing (pp.13–15).

## 7. Pairs

Pairs are read mountain star first, water star second (or house star with the annual star). The sources differ in
scope: 李 gives the classical verses; Goh's 2022 edition the only full 81-pair table; Sang a 9 × 9 table for his
house-number system (§12), often borrowed for 玄空; Moran/Yu and Wikipedia a few named pairs; Han Module 4 three-star
combinations.

**李's verses** (pp.89–118; most are from the 飛星賦 / 紫白訣 tradition):
- 1-2 / 2-1 中男滅絕不還鄉 (the second son leaves); 1-3 震坎乍交 (two men, disputes); 1-4 **四一同宮 科名** (文昌; out of
  season 四蕩一淫); 1-5 子癸生瘍; 1-6 水淫天門; 1-7 金水多情 貪花戀酒; 1-9 離壬合十 喜產多男.
- 2-2 a widows' house (except in period 2); 2-3 **鬥牛煞** (mother against eldest son; stomach); 2-4 室有欺姑之媳; 2-5
  **二五交加必損主**; 2-6 富比陶朱; 2-7 二七合火 (fire); 2-8 widow with son; 2-9 火見土 出愚頑之夫.
- 3-3 蚩尤煞; 3-4 碧祿風塵; 3-5 寒戶遭瘟; 3-6 天門受煞 (the father's limbs); 3-7 **三七疊至 賊匪官災**; 3-8 傷小口; 3-9 木火通明.
- 4-4; 4-5 廉貞入煞; 4-6 木見戌朝 鼓盆 (losing the wife); 4-7 knife wounds; 4-8 小口疯狂; 4-9 風吹火動.
- 5-6 土埋; 5-7 **紫黃毒藥 兌口休嘗** (poisoning, wrong medicine); 5-8 小口遭殃; 5-9 土鈍執拗; 5-7-9 青樓染病.
- 6-7 **交劍煞**; 6-8 **富比陶朱** 堅金遇土; 6-9 **火燒天門** (father, lungs).
- 7-7 醫卜興家 (out of season: mouth illness); 7-8 wealth; 7-9 **回祿之災** (fire); 2-7-9 fire.
- He covers about half the 81 pairs and refers to his 《風水之道》 for the rest (not in the library).

**Goh's 81 pairs** (2022 edition pp.34–59; mountain star, water star; condensed; his health and death claims kept as
his, see the policy note above):

| Mountain → water | Goh's reading (positive / negative) |
|---|---|
| 1-1 | study, creativity / a hill there: ears, kidneys |
| 1-2, 2-1 | — / earth on water: women's health, miscarriage, the middle son (his claim) |
| 1-3, 3-1 | career, quick income that fades / debt collection, gossip; with annual 7 "piercing heart" |
| 1-4, 4-1 | study, writing, research (best study room) / affairs if water or the door is wrong |
| 1-5, 5-1 | — / illness, accidents (5); the middle son's health |
| 1-6, 6-1 | wealth and career in manual or military work / injuries from blades (6-1) |
| 1-7, 7-1 | — / womanising, alcohol, bleeding |
| 1-8, 8-1 | a good door increases revenue / bad for the middle son |
| 1-9, 9-1 | a happy marriage, many children / eyes, heart with bad landforms (9-1) |
| 2-2 | land and property / children's health, the middle son |
| 2-3, 3-2 | — / **鬥牛 "bullfight"**: family arguments, lawsuits, gossip, women's stomach trouble |
| 2-4, 4-2 | — / mother and daughter-in-law quarrel; hips, diabetes (his claim) |
| 2-5, 5-2 | (5-2 healing only in periods 1–2) / **the worst**: bankruptcy, cancer, miscarriage, death: "avoid entirely" |
| 2-6, 6-2 | wealth and nobility / stomach, menstrual trouble, superstition; nightmares when both retreating |
| 2-7, 7-2 | — / food poisoning; women domineering; fire with annual 9 (7-2) |
| 2-8, 8-2 | land, inheritance, many properties / affairs |
| 2-9, 9-2 | — / women domineering and single; children's development (his claim) |
| 3-3 | — / fights, lawsuits, violence |
| 3-4, 4-3 | wealth with know-how / indecision, losses, gambling |
| 3-5, 5-3 | — / bankruptcy, addiction; liver (his claim); the eldest son |
| 3-6, 6-3 | — / leg injuries, headaches; not for the eldest son |
| 3-7, 7-3 | — / robbery, fraud, divorce, metal and knife injuries, business failure; fire with 9 |
| 3-8, 8-3 | a door here brings wealth / children's illness and injury, parent–child discord |
| 3-9, 9-3 | intelligent, studious children / liver (3-9); fire with annual 7 (9-3) |
| 4-4 | — / idleness, extravagance |
| 4-5, 5-4 | — / gambling, gangs; skin, breast (his claim) |
| 4-6, 6-4 | — / **交劍**: injury from metal, hectic work; suicide / strangling (his claims) |
| 4-7, 7-4 | — / respiratory or blood trouble, quarrelling sisters, unpopular at work |
| 4-8, 8-4 | wealth / parent–child conflict; children sickly |
| 4-9, 9-4 | intelligent, prudent children / domineering women, stinginess |
| 5-5 | — / poor health, divorce |
| 5-6, 6-5 | — / fractures, head injuries; the eldest son |
| 5-7, 7-5 | — / alcohol, food poisoning, respiratory trouble, backstabbers |
| 5-8, 8-5 | — / skin; bad for young children |
| 5-9, 9-5 | — / surgery, drugs, eyes and heart near the stove |
| 6-6 | wealth and health in period 6 / fractures, head |
| 6-7, 7-6 | — / **交劍**: fights, robbery, quarrels between brothers |
| 6-8, 8-6 | career, fame, authority, land / loneliness |
| 6-9, 9-6 | — / **火燒天門**: rebellious children, autocratic father; epidemics with annual 5 (his claim) |
| 7-7 | doctors, lawyers, feng shui masters if the door faces a gourd-shaped hill / theft |
| 7-8, 8-7 | a door here builds wealth / elopement |
| 7-9, 9-7 | — / fire, quarrels among women |
| 8-8 | land ownership |
| 8-9, 9-8 | joyous events; with annual 2 great prosperity |
| 9-9 | wealth, many children / rocky hills facing it: eyes |

Goh's readings are timeless as printed (he rarely says which period); in period 9 weigh them with §5 (9 is now in
season: 9-x pairs read better than in period 8).

**Named pairs in the other books**: Moran/Yu (pp.68, 124, 149): 2-1 divorce; 4-1 and 9-8 romance and marriage; 7-6
financial loss; 8-9 weddings and pregnancy; 5-1 ear and kidney trouble; 4-5 financial loss; 1-8 is a control pair but in
period 8 add water, not metal. Wikipedia (pp.33–39): 3-2 bull fight; 2-5 death and disaster; 2-7 and 7-9 fire; 3-7
"penetrating the heart" (robbery); 1-4, 3-9, 1-6 wisdom; 6-7 "metal in battle"; 6-8 and 2-6 wealth and authority; 8-9
fame. Sang (p.177; 9 × 9 table pp.180–188): 1-4 study and fame; 1-6, 1-8, 6-8 money and career; 2-3 lawsuits and
sickness; 2-5 accidents, deaths ("the most critical combination"); 3-7 robbery; 1-2 divorce; 8-8 very good for money and
property; 9-9 "needs a qualified practitioner".

**Three-star combinations** (Han Module 4 pp.207–208: mountain, water and a third star, usually the annual or the period
star): good 1-6-8 "Golden Road of Prosperity" (best), 2-6-8 (wealth, real estate), 1-2-6 (wealth), 2-6-9 (many
children), 3-7-9 (only with an open quiet garden: influential people), 8-8-8 (sudden opportunities); bad 2-8-4 ("bitten
by tiger or snake"), 3-4-5 ("Green Wind Monster", serious disease), 5-7-9, 2-5-7, 2-7-9 (fire). Han: "always depends on
period and on which star is activated". Zi (p.50): 9 and 7 together = fire hazard.

## 8. Water by period

**零神 and 正神** (Han Module 1 pp.139–142; Diamond pp.70–76; Zi pp.34–35, 80; 白 cases 18, 32, 36; 李 pp.60–61;
Erlewine p.96):
- **正神** (True Spirit) = the palace of the current period's number: it wants a mountain, something tall and solid; water
  there "breaks money" (李).
- **零神** (False Spirit) = the opposite palace: it wants water or open space (a lake, a park, a square, a wide road, a
  car park: Zi's "virtual water"): "撥水入零堂" (白). Han: pure 正神 = the period number, pure 零神 = 10 − period; in
  下元 the 6–9 palaces are 正神 and 1–4 零神; water in the 零神 palaces, mountains in the 正神 palaces.
- **照神** (wealth-gathering, second-best water) = period ± 5 (Diamond's Formula 2: subtract 5 for 6–9, add for 1–4; Zi:
  due E in period 8, SE in the next).

| Period | 正神 (mountain) | 零神 (best water) | 照神 (second water) |
|---|---|---|---|
| 1 | N | S | NW |
| 2 | SW | NE | W |
| 3 | E | W | NE |
| 4 | SE | NW | S |
| 6 | NW | SE | N |
| 7 | W | E | SW |
| 8 | NE | SW | E |
| **9** | **S** | **N** | **SE** |

(Diamond pp.71–76 for periods 1–4 and 6–9; period 5 is split 4/6 in her lineage, 2/8 in others.)
- **《天玉經》** "陰陽二字看零正，坐向須知病" (line 111) and "正神百步始成龍，水短便遭凶；零神不問長和短" (117) are the classical
  root. Its Siku commentary reads 正神 and 零神 differently, as the twelve branches versus the eight stems and four
  corners (lines 113, 326), not by period. The period reading (正神 = the period's palace) is the modern 三元 one used by
  every book above (李 pp.60–61); say so if asked for the classical source.
- The 玄空 chart refines this: water belongs where the timely **water star** is (§6). When the 零神 palace and the
  chart's water star disagree, the books do not rank them; default: the chart's water star for a specific house, 零神
  for a general (no-chart) answer.

**城門訣** (Castle Gate) (Han Module 4 pp.201–206; 《青囊奧語》 "八國城門鎖正氣"; 《青囊序》 "水發城門須要會", where the 地理辨正
commentary defines 城門 as the three-forked meeting of two waters):
- Needs a large body of **real water** (or, in the city books, a busy road or junction).
- Pairs (河圖 pairs within the Luoshu): 坎–乾 (N–NW), 坤–兌 (SW–W), 震–艮 (E–NE), 巽–離 (SE–S). A door opened 45° from the
  original door, in the paired palace and facing the water, takes over: all water stars change and fly **backward**;
  the old door is closed. From Han's examples (period 8): the new water star in the centre is the period chart's
  number in the gate palace (facing 甲 with the gate at 丑 → 2 in the centre, flown backward). Han gives the rule only
  through image examples; treat it as an advanced reading and say so.
- 白 (cases 13, 35) gives 城門 verdicts for city flats (a flyover entrance, a zebra crossing) without the rule; Zi (p.78)
  mentions 城門 as an extra qi inlet.

## 9. Annual and monthly stars

**Annual star (年紫白, 流年飛星)**: the year runs from **立春** (Wikipedia pp.42–43; Diamond pp.117–122; Sang p.171; 邵
PDF 139–140). Its centre number drops by one each year; it is 1 in 1999, 2008, 2017, 2026 (Wikipedia). Formula: centre
= 11 − (Y mod 9), reduced to 1–9 (Diamond's tables agree: 2006 → 3, 2024 → 3). It flies **forward** along the Luoshu
path like a period chart (邵's "流年五黃是逆飛" means only that the year number falls). The engine computes it, with the
立春 boundary.

| Year (from 立春) | 干支 | Centre | 五黃 | 二黑 | 8 | 9 | 1 | 4 | 太歲 | 歲破 | 三煞 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2024 | 甲辰 | 3 | W | SE | N | SW | E | NW | SE1 辰 | NW1 戌 | S |
| 2025 | 乙巳 | 2 | NE | C | SW | E | SE | W | SE3 巳 | NW3 亥 | E |
| 2026 | 丙午 | 1 | S | NW | E | SE | C | NE | S2 午 | N2 子 | N |
| 2027 | 丁未 | 9 | N | W | SE | C | NW | S | SW1 未 | NE1 丑 | W |
| 2028 | 戊申 | 8 | SW | NE | C | NW | W | N | SW3 申 | NE3 寅 | S |
| 2029 | 己酉 | 7 | E | S | NW | W | NE | SW | W2 酉 | E2 卯 | E |
| 2030 | 庚戌 | 6 | SE | N | W | NE | S | E | NW1 戌 | SE1 辰 | N |
| 2031 | 辛亥 | 5 | C | SW | NE | S | N | SE | NW3 亥 | SE3 巳 | W |
| 2032 | 壬子 | 4 | NW | E | S | N | SW | C | N2 子 | S2 午 | S |

(Computed with the rules above; it matches Diamond's year tables pp.91, 117–122 and 邵's 五黃 list PDF 139–140 where
they overlap.) Remember that a calendar year contains two of these years: January to the day before 立春 belongs to the
previous row (`../../SKILL.md` "Time frames").

**Using the annual star**: lay it over the house chart (李's "吊入" and his 生入 … 勞死 relations, §6); the three-star
combinations (§7) and the pairs with an annual third star (Goh) come from this overlay. Diamond's yearly advice
(pp.91, 117–122): annual 8 (wealth, happy events) and 4 (romance, writing; for single people) are stimulated; annual 2
(sickness, separation) and 5 (accidents, pain) are weakened with metal and kept quiet; 3 (arguments, lawsuits) is
calmed with fire / red; 2 needs no red. Bose (pp.12–13) is a worked example for 2021.

**Monthly star** (Wikipedia p.43; Erlewine p.432, male column; 李 pp.119–120 reads it from the almanac): by the solar
month (節, from 立春), descending month by month:

| Year branch | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 | 子 | 丑 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 子 午 卯 酉 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 9 | 8 | 7 | 6 |
| 辰 戌 丑 未 | 5 | 4 | 3 | 2 | 1 | 9 | 8 | 7 | 6 | 5 | 4 | 3 |
| 寅 申 巳 亥 | 2 | 1 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 9 |

The month runs from its 節 (寅 month from 立春, 卯 from 驚蟄 …), not from the 1st of the calendar month: always use the
engine's month boundaries. Goh's pair readings often say "with monthly or yearly star n".

**Daily and hourly stars** (Wikipedia pp.43–48, simplified): from the first 甲子 day after the winter solstice the daily
star starts at 1 and ascends; from the first 甲子 after the summer solstice at 9 and descends. Hour (子 hour, ascending
half): 1 on 子午卯酉 days, 4 on 辰戌丑未, 7 on 寅申巳亥; descending half 9, 6, 3. The classical rule picks the 甲子 nearest
the solstice; reference only, used for timing work, not for a house reading.

## 10. Afflictions

- **太歲** (the year's branch) and **歲破** (the opposite branch). Width disputed: a **15° mountain** (VIP c87–88; Bose
  p.13; Goh 2022 p.61 and 2020 chunks 28–30: 太歲 15°, 歲破 15°) or the whole **30° branch sector** centred on the branch
  (Yu p.27: Rat 345–15 …). Default: the 15° mountain as the core, and say that Yu widens it to 30°.
- **三煞** (劫煞, 災煞, 歲煞: Goh): the three branches of the 三合 frame opposite the year's: 申子辰 years → S (巳午未); 寅午戌
  → N (亥子丑); 亥卯未 → W (申酉戌); 巳酉丑 → E (寅卯辰) (Yu p.28; VIP c88; Goh 2020; all agree). Width 90° (Goh).
- **五黃** (annual 5) and **二黑** (annual 2): §9 table; Goh: the 五黃 sector is 45°.
- **Rules** (Yu pp.27–29; VIP c88; Goh 2020 chunks 28–30; 白 cases 5, 85, 99; Sang pp.191–209):
  - no digging, demolition or major construction in the 太歲, 三煞 or 五黃 sector (all), nor when the house sits there
    (Goh); 白 (case 5): digging in the 三煞 sector "moves" it;
  - sit with your back to 太歲 and face 歲破; never sit with your back to 三煞 (Goh; VIP);
  - a door there is not "disturbed" by ordinary opening and closing (Yu p.29); Goh: 五黃 at the main door, the stove or a
    bed with a bad pair causes problems; moving into a house whose facing palace has 五黃 is possible if the door is not
    there;
  - a sha (a pitched roof, a road) "acts" when the annual 2 or 5 reaches its sector (Sang);
  - timing of renovations by 日照山 (Han Module 4 pp.214–217, `water-and-date-methods.md` §9) or by an 擇日 day
    (`../../shared/zeri.md`).
- **The period 五黃**: the 5 of the period chart (period 8: SW, 2004–2024; period 9: **N**, 2024–2044) (邵 ch.37: in
  period 8 no bedroom or office in the SW). 邵 reads period 5 with the 坤 palace or the period 5 meeting the annual 5 as
  二五同宮, "great disaster".
- 犯太歲 for a person (their birth-year animal against the year) is a 八字 / 生肖 question: `../../bazi/references/zodiac-and-taisui.md`.

## 11. Period 9

- **Began at 立春 2024, ends at 立春 2044** (every book that names it; Shen's "period 8 to 2025" is the outlier,
  `foundations.md` §8). The XKDG 卦運 calendar's "period 9 from 2017" (Han Module 4 p.147) is a different system.
- **Timely stars**: 9 ruling, 8 retiring, 1 and 2 coming (§5). 正神 S, 零神 N, 照神 SE (§8). The period 五黃 sits in the N
  (邵's rule applied to period 9).
- **New buildings** (completed after 立春 2024) take period-9 charts: no 下卦 旺山旺向 exists (§4), so every chart is
  雙星到向 or 雙星到坐 and the form (water in front or behind, mountain in front or behind) decides how it reads (Diamond
  pp.67, 178–183 for how each type wants its forms).
- **Period-8 buildings in period 9**: their 8 stars are now retiring (still usable, fading); their 9 stars become the
  best stars; NW-facing period-8 houses are money-locked and SE-facing ones people-locked (入囚, Diamond). Most books
  wrote before 2024 and give period-8 advice (KEW p.31, Diamond's period-8 types, 李, Goh): adapt it by the wheel, do not
  copy it.
- Xu (p.171) says period 9 "emphasises fire"; Moran/Yu (pp.153–154) give period 7 and 8 social commentary (7 favoured
  women, voices, litigation; 8 builders, land, "stopping"): none of the library books offers comparable period-9
  commentary beyond the star meanings.

## 12. Other systems

- **Sang's "Xuan Kong"** (ch.6, pp.148–190) is a **紫白 dual-number system**: the house number = the Luoshu number of
  the sitting trigram (坎宅 → 1 in the centre), fixed forever; the annual number is overlaid; each sector reads (house,
  annual) with fixed good and bad numbers and his 9 × 9 table. No periods, no mountain or water stars. Use it only when
  the user follows Sang; otherwise the period chart above.
- **Goh's "Purple White" five-qi wealth sector** (2020 chunks 12–16): the house number in the centre, each palace named
  vibrant / grow / exhaust / **death (= wealth)** / killing by its phase against the centre. He names houses by their
  facing (non-standard) and then dismisses the method himself as "oversimplified" (chunk 16). Not used.
- **Erlewine's Annual / Natal Number** (pp.427–463): the year's nine-star number for men (as 九星氣學's 本命星), women =
  15 − male (unlike 九星氣學, which gives both sexes the same star), and a month star; read against the palace element.
  His own variant; 九星氣學 is not in the library.
- 邵's period / annual 五黃 only (§10).

---

## Sources

| Tag | Book | Library file (`.cache/text/fengshui/`) |
|---|---|---|
| 青囊奧語 | 《青囊奧語》 (楊筠松 tradition), zh.wikisource; public domain | `wikisource-青囊奧語.txt` |
| 青囊序 | 蔣大鴻《地理辨正》 (青囊經; 曾文辿 青囊序 with 蔣傳), zh.wikisource; public domain; cited by line | `wikisource-地理辨正.txt` |
| 天玉經 | 《天玉經》 (四庫全書本, verse with a 三合 commentary), zh.wikisource; public domain; cited by line | `wikisource-天玉經.txt` |
| Moran/Yu | Moran, Yu, Biktashev, *The Complete Idiot's Guide to Feng Shui* (part 1, chs.11–14) | `959210102-The-Complete-Idiot-s-Guide-to-Feng-Shui-1.txt` |
| Yu | Joseph Yu, *Feng Shui 101* | `634314470-fengshui-101.txt` |
| Han Module 1 | Master Han, *Feng Shui Disciple Course – Module 1* (pp.226–252) | `853922299-Master-Han-Feng-Shui-Teachings-Module-1.txt` |
| Han Module 4 | Master Han, *Feng Shui Practitioner Course – Module 4* (pp.146–147, 184–186, 201–217) | `853922284-Master-Han-Feng-Shui-Teachings-Module-4.txt` |
| 李 | 李居明《風水改運學》 (file titled 风水学入门), chs.2, 5–9 | `738901983-风水学入门.txt` |
| Diamond | Kartar Diamond, *The Feng Shui Matrix* | `474179483-FENG-SHUI-pdf.txt` |
| Sang | Larry Sang, *The Principles of Feng Shui* (ch.6) | `399934066-The-Principle-of-Fengshui-Larry-Sang.txt` |
| Goh 2022 | David Goh (Imperial Harvest), *Secrets of Millionaire Home Feng Shui*, 2022 ed. (81 pairs pp.34–59; product catalogue excluded) | `706616612-Imperial-Harvest-Secrets-of-Millionaire-Bazi.txt` |
| Goh 2020 | the same, 2020 booklet (sample chart, 2020 afflictions; products excluded) | `461012716-Secrets-of-Millionaire-Home-Feng-Shui-pdf.md.txt` |
| 白 | 白鶴鳴《圖解風水100例》 (cases) | `596415518-图解风水100例.md.txt` |
| 邵 | 邵偉華《風水規律學》 (ch.37, ch.39) | `832973199-風水規律學-完整版-邵偉華风水规律学-邵伟华.md.txt` |
| Zi | Alex Zi, *Practical Feng Shui 101* | `600103819-Practical-Feng-Shui-101.txt` |
| Erlewine | Michael Erlewine, *The Art of Feng Shui* | `37219326-The-Art-of-Feng-Shui.txt` |
| Shen | Zaihong Shen, *Feng Shui: Harmonizing Your Inner & Outer Space* | `854828880-Feng-Shui-Harmonizing-Your-Inner-Outer-Space-Shen-Zaihong-2001.md.txt` |
| Xu | Robyn Xu, *The Flow of Chi* | `960035914-21-the-Flow-of-Chi-A-Modern-Guide-to-Chinese-Feng-Shui-7-23-2025.txt` |
| Wikipedia | "Flying Star Feng Shui" printout (cross-check only) | `467244123-Flying-Star-Feng-Shui-Wikipedia-pdf.txt` |
| KEW | KEW Training Academy, *Feng Shui Foundation Course* (p.31 list) | `433891306-Feng-Shui-Course-PDF-2.txt` |
| VIP | *Feng Shui VIP Tips* (chunks) | `522239767-Feng-Shui-VIP-TIPS.txt` |
| Bose | Jayashree Bose, *#WFH Feng Shui Guide* (2021 example) | `511787607-WFH-Feng-Shui-Guide-Jayashree-Bose.txt` |
| 課件 | 《风水课件笔记版》 | `587622146-风水课件笔记版.txt` |
