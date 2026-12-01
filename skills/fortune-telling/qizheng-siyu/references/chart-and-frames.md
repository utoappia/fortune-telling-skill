# 七政四餘 chart and frames (用制): which zodiac, which degrees, which hour

**Use this file when** you need to know how a 七政四餘 chart is built: the units (古度), the palace frame (the classical
star-fixed 授時 frame or the 清/民國 tropical 量天尺), why the skill defaults to the classical frame and the evidence for
it, how the 宿 degree of a point is measured in each frame, the hour and year conventions, the motion states (留 逆 伏
遲), the 岐 (boundary) warning, and what the engine computes versus what the reader judges. The 28 宿 and the twelve
palaces themselves are in `xiu-and-palaces.md`; 命宮 / 命度 / 身 in `rulers.md`; the 四餘's astronomy in `siyu.md`.

Contents: §1 what a chart holds · §2 units · §3 the frame question: what each book uses · §4 the evidence (chart tests) ·
§5 the default and why · §6 the classical frame in detail · §7 the tropical frame (量天尺) · §8 other frames ·
§9 hour, day / night and year · §10 留 逆 伏 遲 · §11 岐 (boundaries) · §12 engine vs reader · Sources.

## 1. What a chart holds

A 七政四餘 chart (星盤) is a wheel of twelve palaces (宮) named by the branches, each subdivided by the 28 lunar mansions
(宿, the "經" of the sky) and their degrees. On it sit the **eleven 曜** (the "緯"): the 七政 日 月 木 火 土 金 水 at their
real places, and the 四餘 紫炁 月孛 羅睺 計都 (`siyu.md`). The 命宮 is found from the Sun's palace and the birth hour, the
命度 from the Sun's palace degree; the twelve 人事宮 are counted backwards from 命 (`rulers.md`, `xiu-and-palaces.md`).
The year stem adds the 化曜 (`huayao.md`), the year branch and stem the 神煞 (`shensha.md`), and the 限 (大限, 小限, 月限,
流年) date the life (`timing.md`).

曹仁麟 builds it in nine rings (星度指南 第二篇〈星盤起法〉 pp.15–19): 9 分野; 5–6 the 量天尺 of the nearest epoch with the
28 宿 and their 初度 ("如同治生用同治尺，光緒生用光緒尺"); 3 the eleven positions with each star's 化曜 and 魁 / 文 / 爵 / 科名 /
壽元 marks; 1 the 命度 at the centre; 4 the twelve palaces; 7 each palace's 限 start age; 8 the four 長生 by the year
納音 and the 六甲值年 神煞; plus a 12 × 30 量天尺串度表 with each star and the 限 ages written on their degrees.

## 2. Units

| Unit | Value | Source |
|---|---|---|
| 周天 (circle) | 365.2575 古度 (授時); 星學大成 uses 365 度 20 分 50 秒 = 365.2050 ('歲必三百六十五日零三時而交春，是合周天之度') | 用制考 p.9; 星學大成 卷一 星曜吉凶圖例 |
| 1 古度 | 1/365.2575 of the circle = 0.98561° | (conversion) |
| 度 / 分 / 秒 | 1 度 = 100 分, 1 分 = 100 秒 ("百秒為一分百分為一度"); the books write "15度95分" = 15.95 | 張果 卷一〈度數所在過宮圖〉 GLXZ1 PDF 35; 用制考 p.12 |
| Modern 60-minute notation | MOIRA prints 360° circles with 60′ minutes; 用制考 warns the two notations differ (60′ ÷ 4 = 15′ per month in the 洞微 count) | 用制考 p.12 |
| 宮 (classical) | 30.4381 古度 of the **equator** ("½ of a 氣 × 2"); unequal on the ecliptic. 星學大成: 子 and 午 30度43分80秒, the other ten 30.4379 ("月必三十日零五時二刻而交節，是合一宮之度") | 用制考 p.10, p.32–33; 星學大成 卷一 |
| 宮 (清/民國) | 30° of tropical longitude (初度 … 二十九度) | 張果 卷一 量天尺 (GLXZ1 PDF 9–22) |

## 3. The frame question: what each book uses

The books disagree about the zodiac the palaces and 宿 belong to. This is the first decision of every chart.

| Book | Frame | Notes |
|---|---|---|
| 九紫辰《古今星制之別考》 (用制考) | **star-fixed, equatorial** ("赤道恆星制", MOIRA "鄭氏恆星制"): 12 宮 = equal 30.4381-度 arcs of the equator fixed to the 宿 (授時 宮界, 大統法原), "converted" to the ecliptic (推變黃道) | p.2–10, 24–34, 61–66; the tropical habit "dates from the 清 時憲曆" (1645) |
| 九紫辰《傳習錄》, 《入門圖示》 | the same (MOIRA 鄭氏恆星制, 南羅北計, 命 corrected by hand to the 卯 rule) | 傳習錄 throughout; 入門圖示 p.10 |
| 張果星宗 卷一 (民國 edition) | **both**: the 明 授時 宮界 verse 〈度數所在〉 (辰 軫10, 卯 氐1, 寅 尾3, 丑 斗4, 子 女2, 亥 危12, 戌 奎1, 酉 胃3, 申 畢6, 未 井8, 午 柳3, 巳 張15) **and** the 清/民國 tropical 量天尺 tables (1700–1926) | GLXZ1 PDF 9–23, 35 |
| 曹仁麟《星度指南》 | tropical 量天尺 of 1864 + precession | 第一篇 p.5 |
| 林容瑄《七政四余論命》 | tropical (Sun in 戌 from 21 March), modern ecliptic 宿 | 林 p.4, 8–9 |
| 抱景《講義》 | tropical; admits the 宿 are a sidereal structure | 抱景 p.9–12 |
| 萬民英《星學大成》 (明; 四庫 text) | **star-fixed**: the palaces stay with the 宿 while the seasons move ("今以歲差考之，每年差一分五十秒，七十年差一度 … 堯曆立春日在箕四度 … 今授時曆孟春日在虛一"); the 過宮 verse gives the 授時 boundaries in integers (§6.2); 萬民英's own plate has unequal ecliptic palaces (§6.2) | 卷一 約二十八宿過宮度數歌; 卷二 論干神妙用; 卷二十三 總龜條議 |
| MOIRA (the program in the books' screenshots) | offers 鄭氏恆星制 (star-fixed), 黃道今制 (tropical + ecliptic 宿 of date), 回歸古宿, 調整歲差 | 用制考 p.24–26, 54, 61–65 |

用制考 lists the systems it distinguishes (p.24–26, 37, 54, 61–65):

| System | 宮 | 宿 (量天尺) | Sun at the March equinox |
|---|---|---|---|
| 赤道恆星制 ("天赤"; MOIRA 鄭氏恆星制) | fixed to the stars, equatorial; boundaries at fixed 宿 degrees | 赤道 28 宿 (古宿, 授時) | moves with precession: in 亥 (室 / 壁) today |
| 黃道恆星 | sidereal ecliptic signs | ecliptic | 亥 |
| 黃道回歸 現制 (MOIRA 黃道今制) | tropical, 戌 0° = equinox | ecliptic 28 宿 of the date ("今宿") | 戌 0°, 宿 室 |
| 回歸古宿制 | tropical | the 古 (equatorial) 宿 laid onto tropical signs | 戌 0°, 宿 奎 |
| 調整歲差的黃道回歸制 | tropical | 赤道 古宿 shifted as a whole by precession | 戌 0° |

"從大制上來講，就只是黃赤，而細化到尺天 28 星宿度，才會產生如此多變化" (p.65): the three tropical variants put every
planet in the same palace and degree and differ only in the 宿. The author's last word (p.64, p.78): "都是可用的。別爭" —
any system can be used, but one must know which one a book's charts were cast in.

**The historical argument (用制考 p.2–3, 27–30, 37–40).** The 漢 palaces were tied to the 節氣 (中氣 in mid-palace); 虞喜
and 一行 (《大衍曆議》 "天自為天，歲自為歲") separated the stars from the seasons, the four central 宿 (房 虛 昴 星) fixing the
四正; equal equatorial palaces were then converted to unequal ecliptic ones. 邢雲路《古今律曆考》 (quoted p.3) insists the
ecliptic 宮界 must be re-derived from the equatorial ones whenever the solstice has moved (授時 → 萬曆己亥 1599: the 冬至
日躔 had moved about 5 度, and 大統, still using 授時's ecliptic boundaries, got palace ingresses up to 80 刻 wrong). The
明 calendar reform (徐光啟 / 李天經: 360° circle, 96 刻 day, 中氣過宮 "宮無定宿") brought the tropical palaces; 乾元秘旨
(清) complains that the old methods then hit "十不及一" (p.21–24) — the author blames the calendar change.

**The 明 equinox fell in 亥, not at 戌 0°** (用制考 p.37–40): 明 立法 puts the Sun at 立春 on 虛 1; one 節 = 15.2188 度, so
three 節 later (春分) the Sun is at 室 18.32 + 2.3863 = **壁 2.39** ("壁宿 2–3 度間"); 壁 belongs to 亥 (戌 starts at 奎 1.6).
張果 卷一〈太陽行度〉 (GLXZ1 PDF 23) agrees: 春分 壁3, 冬至 箕4, while 丑 starts at 斗4 — "palaces are not tied to 中氣" in
the 明 frame. 星學大成 卷一〈約太陽行度法歌〉 keeps an older (宋) table of the Sun's 宿 at each 節氣 — 立春 虛4, 驚蟄 室9, **春分 壁6**,
立夏 胃11, 夏至 井1, 立秋 柳12, 秋分 軫, 立冬 氐5, **冬至 箕6**, 小寒 斗13, 大寒 牛5 — with the 明 note "我朝立法多在虛一度立春": about 3 度 of
precession between the two. In both, the March equinox is in 亥.

## 4. The evidence: chart tests

The skill's engine spec (`.cache/qizheng-spec.md` §2.2, §11) recomputed every dated chart the books print with a modern
ephemeris (geocentric apparent positions, mean node, mean lunar apogee, the 28-year 紫炁; the birth dates resolved from
the printed 八字, local mean time at the hometown, middle of the 時辰). The tests split the books' charts by period:

| Chart set | Source | Classical star-fixed frame | Tropical frame | Other |
|---|---|---|---|---|
| 5 pre-清 charts: 賈似道 1213, 翁正春 1553, 李廷機 1542, 鄧以贊 1542, 吳道南 1550 (42 palace placements) | 星學大成 / 星平會海 via 用制考 p.65–74 | **41 / 42** (the miss: 吳道南's 水, 0.6° from a boundary); 命 5 / 5 | 33 / 42 | a constant sidereal offset fits best at A(J2000) ≈ 12–14°; Lahiri (≈ 24°) fails |
| 18 傳習錄 cases, 131 star / 宿 statements | 傳習錄 §2 | **119 / 131** (all misses within ~2 度 of a palace or 宿 edge) | 96 / 131 | Lahiri-like: 90 |
| 2 清 charts: 乾元秘旨 1680, 1711 (宿 degrees given) | 用制考 p.74–77; 星度指南 第六篇 | fail | **every placement**, with 羅 = north node | — |
| 曹仁麟 1886 (full chart) | 星度指南 第七篇 | — | 命, 命度 and most stars within 1–2° in the 1864 量天尺 | 金 impossible as printed |
| Bill Gates 1955 (MOIRA 黃道今制 screenshot) | 抱景 p.57 | — | every palace degree within 2′; 宿 within ~10′ except 星 | calibrates 紫炁 |
| 宋 sky statements in 星學大成 (no birth chart): 統元經's Jupiter ingresses 1147–48; 紹興甲寅 1134 and 嘉定辛未 1211 合朔; 1007, 1168, 1186 massings | 星學大成 卷二十三 總龜 (青龍用事, 日月合璧, 五星連珠 注), 卷三十 論星聚 | Jupiter: **4 / 5** month-dated ingresses (未 in 1147 VIII, back to 申, 未 again 1148 IV, back to 未 XII; miss: 午 "閏九月"); the Sun enters 子 on 嘉定 XII/28 as stated | Jupiter 1–2 / 5 | the 1186 "五星同在雙女" lies mostly in 辰 in every frame; 1168's 土 is in 子, not 丑; details in `.cache/qizheng-extract/xingxue-dacheng-cases.md` §A |

Two discriminating details: 康有為's 命 is 箕 (傳習錄 p.22) only with RA-based 宿; with ecliptic-longitude 宿 it is 尾.
蔣介石 (命 丑 牛 2.1), 梁啟超 (婁 命) and 康有為 put 命 in a different palace or 宿 in a tropical frame (蔣 子 牛 5.0, 梁 酉 婁
2.4, 康 寅 尾 14.6): the book's statements only fit the star-fixed frame (傳習錄 extraction §5).

So the charts are in two frames: **明 and earlier = star-fixed 授時 frame; 清 (時憲曆) and 民國 = tropical**.

## 5. The default and why

| Choice | Default | Reason | Variant |
|---|---|---|---|
| Frame | **classical: 授時 star-fixed equatorial frame** (`astro qizheng` default) | the 果老 rules (廟旺 by 宿, the 宮界 verse, the 洞微 rows) were written in it; 鄭氏星案 and every pre-清 chart were cast in it (41/42); 九紫辰's three books argue for it; MOIRA's 鄭氏恆星制, which the modern practitioners in these books use, is a software rendering of it | `--frame zheng` (MOIRA 鄭氏恆星制), `--frame tropical` (黃道今制: 林容瑄, 抱景), `--frame liangtian` (民國 量天新尺: 星度指南) |
| 宿 degree | classical: by right ascension (赤道宿度) | the 授時 宿 are equatorial; reproduces 康有為's 箕 命 | tropical: ecliptic longitude of the 距星 of date (MOIRA 黃道今制) |
| Not supported | Lahiri / "恆星黃道" | no book uses it | — |

**The four engine frames** (`astro qizheng --frame …`):

| `--frame` | Palaces | 宿 | Source |
|---|---|---|---|
| `classical` (default) | the 授時 equatorial 宮界 (§6.2), by the body's right ascension of date; unequal on the ecliptic | by right ascension from the 距星, in 古度 | 用制考 p.10; 張果 卷一 〈度數所在〉 |
| `zheng` | MOIRA's 鄭氏恆星制 as reconstructed from the books' screenshots: equal 30° sidereal ecliptic palaces (戌 0° = tropical 13.766° at J2000, moving 50.29″ a year), calibrated on 用制考 p.12 | the 授時 宿 (宮界 at the 授時 宿 degrees), in 古度 | 入門圖示 p.10; 傳習錄; 用制考 p.12 |
| `tropical` | 30° tropical signs (戌 = 0–30°) | ecliptic longitude of each 距星 of date (黃道今制) | 林; 抱景; MOIRA |
| `liangtian` | 30° tropical signs | the 民國 量天新尺: 1864 列宿積度表 + 52″ a year to 1912, 50.3″ after | 張果 民國 ed. (GLXZ1 PDF 21–22); 星度指南 第一篇 |

`classical` and `zheng` differ only near boundaries (up to ~2°); `tropical` and `liangtian` differ only in the 宿. A 清 chart from
乾元秘旨 or 星度指南 is checked in `tropical` / `liangtian` with `--nodes qing` (乾元秘旨) or the default nodes (曹仁麟's own chart).

**Tell the user the frame** whenever it matters: a star or the 命度 within ~2° of a palace or 宿 boundary changes palace
between frames; a reading from a 清 or 民國 book (星度指南, 林容瑄) should be compared in the tropical frame.

## 6. The classical frame in detail

### 6.1 授時 赤道 宿 widths (元史 / 明史; 用制考 p.9), 古度

| 宿 | 度 | 宿 | 度 | 宿 | 度 | 宿 | 度 |
|---|---|---|---|---|---|---|---|
| 角 | 12.10 | 斗 | 25.20 | 奎 | 16.60 | 井 | 33.30 |
| 亢 | 9.20 | 牛 | 7.20 | 婁 | 11.80 | 鬼 | 2.20 |
| 氐 | 16.30 | 女 | 11.35 | 胃 | 15.60 | 柳 | 13.30 |
| 房 | 5.60 | 虛 | 8.9575 | 昴 | 11.30 | 星 | 6.30 |
| 心 | 6.50 | 危 | 15.40 | 畢 | 17.40 | 張 | 17.25 |
| 尾 | 19.10 | 室 | 17.10 | 觜 | 0.05 | 翼 | 18.75 |
| 箕 | 10.40 | 壁 | 8.60 | 參 | 11.10 | 軫 | 17.30 |

Sum 365.2575. The 距星 (determinative stars) precessed back to 1281 reproduce every width within ±0.2 度 if 參's 距星 is
δ Ori (spec §3.1). 觜 is only 0.05 度 wide and λ Ori / δ Ori swap order in RA with the epoch: a point "in 觜 beyond 0.05" is
read as 參.

### 6.2 授時 赤道 十二宮界 (大統法原; 用制考 p.10)

Each palace = 30.4381 度 of the equator, beginning at a fixed 宿 degree. 張果 卷一〈度數所在〉 (GLXZ1 PDF 23, 35) and 星學大成 卷一
〈約二十八宿過宮度數歌〉 ("氐一過卯尾三寅，斗三度兮丑中陳，女至一度方過子，危十二度亥中陳，奎一入戌胃三酉，畢六度兮移過申，井八過未柳三午，
張十四巳軫九辰。以上度數特其槩耳，其詳具於三辰通載") give the same boundaries as integers, each within about one 度 of the 授時 values.

| 宮 (次) | starts at | ends at | 張果 verse | 星學大成 verse |
|---|---|---|---|---|
| 子 玄枵 | 女 2.1309 | 危 12.2614 | 女2 | 女1 |
| 亥 娵訾 | 危 12.2615 | 奎 1.5995 | 危12 | 危12 |
| 戌 降婁 | 奎 1.5996 | 胃 3.6377 | 奎1 | 奎1 |
| 酉 大梁 | 胃 3.6378 | 畢 7.1758 | 胃3 | 胃3 |
| 申 實沈 | 畢 7.1759 | 井 9.0639 | 畢6 | 畢6 |
| 未 鶉首 | 井 9.064 | 柳 4.002 | 井8 | 井8 |
| 午 鶉火 | 柳 4.0021 | 張 14.8402 | 柳3 | 柳3 |
| 巳 鶉尾 | 張 14.8403 | 軫 9.2783 | 張15 | 張14 |
| 辰 壽星 | 軫 9.2784 | 氐 1.1164 | 軫10 | 軫9 |
| 卯 大火 | 氐 1.1165 | 尾 3.1545 | 氐1 | 氐1 |
| 寅 析木 | 尾 3.1546 | 斗 4.0927 | 尾3 | 尾3 |
| 丑 星紀 | 斗 4.0928 | 女 2.1308 | 斗4 | 斗3 |

"宮垣是由星群決定的，而不是反著來" (用制考 p.51): the 宿 that decide each palace are 角亢 辰, 房心 卯, 尾箕 寅, 南斗 丑, 女虛 子,
危室壁 亥, 奎婁 戌, 胃昴 酉, 觜參 申, 井鬼 未, 柳星 午, 翼張 巳.

**How the engine places a body (spec §3.2).** At the birth epoch each boundary's right ascension = RA of date of its 距星 +
the boundary's 宿 offset × 360/365.2575. A body's palace is the interval holding its **RA of date**; its 宿 is the 距星 with
the largest RA not above the body's RA, and its 宿 degree = (RA_body − RA_距星) × 365.2575/360. In 1281 these boundaries
were spaced 30.0° ± 0.3° of RA and the 戌 boundary lay at RA ≈ 4°, i.e. the equinox about 4° before 戌, inside 亥.

**Ecliptic display (推變黃道 / 極黃經).** The classical "黃道" degree of a 宿 is the projection of its equatorial arc onto the
ecliptic along hour circles (極黃經; 用制考 p.79), which differs from true ecliptic longitude by up to 7–8° for 距星 far from
the ecliptic. The three classical conversions (用制考 p.4–9) agree within ~0.1 度:

| Method | Rule | Worked numbers |
|---|---|---|
| 進退法 (張衡 → 乾象 → 皇極 → 大衍) | quadrants from the 分 / 至 points; from an equinox towards a solstice the ecliptic arc **gains**, from a solstice towards an equinox it **loses**. 乾象: ¼ 度 per 4 赤道度 (4.4.4.3), max 3 度 at 45 度 (modern 2.5°); 大衍: 5-度 steps with increments 12/24, 11/24, 10/24 … | 大衍: 赤道 5 → 黃道 5.5; 赤道 10 → 10 + 23/24 = 10.96 |
| 姚舜輔 紀天曆 formula (also 大明, 庚午曆) | 黃赤道差 = C/1000 × (101 − C), C = 赤道度 from the nearest 分 or 至; add from an equinox, subtract from a solstice | C = 10 → 0.91 → 黃道 10.91 (from 分) or 9.09 (from 至); 春分 at 壁 0: 壁 黃道 9.3946, 奎 黃道 17.7156 |
| 授時曆 (勾股 + 沈括 會圓術 = spherical trigonometry; 明史 大統法原 "黃赤道率") | table | 春分 at 壁 6: 奎 黃道 17.8752; the 授時 table gives 17.87 |

The engine uses the exact hour-circle projection: λ_polar = atan2(sin RA, cos RA · cos ε) (spec §3.2). The ecliptic
palaces are therefore unequal: 用制考's figures (100-分 notation, pp.32–33, computed from the 授時 黃道 宿 widths and called
"星學大成's"; the 四庫 text of 星學大成 has no such table) give 子 玄枵 **31.7653**, 亥 娵訾
**32.6972**, 申 實沈 **29.4989** 度 of ecliptic. 星平會海 instead gives the Sun's days per palace (子 30 度 / 31 日; 亥 32.06 度 /
32 日 6 時; 申 27.08 度 / 29 日 8 時; "此亦有空白，故日多而度少" — the 空白日 are days the Sun was not advanced); with a real
ephemeris no 空白日 are needed (p.38). 萬民英 gives his own plate's palace widths (星學大成 卷二〈論干神妙用〉, where he marks a 干 or
維 at every palace border and reads the two halves of each palace): 子 31½, 丑 27¾, 寅 28½, 卯 29½, 辰 30¾, 巳 30, 午 30, 未 27½, 申 28,
酉 27½, 戌 32, 亥 32½ — the same pattern (wide 戌 亥 子, narrow 丑 未 酉), though the copy sums to 355½ and is corrupt somewhere.

### 6.3 A quick approximation (not used for charts)

A constant sidereal offset A(J2000) ≈ 14.2° (range 11.6–16.5° by palace) approximates the classical palaces; it misplaces
points within ~2° of a boundary (spec §3.2). Use it only to explain why a "sidereal" chart differs from a tropical one.

## 7. The tropical frame (清 / 民國 量天尺)

- **Palaces:** 30° tropical signs. 子宮 = the Sun from 大寒 to 雨水 (300–330°), 丑 = 冬至–大寒 (270–300°), 寅 240–270°, 卯
  210–240°, 辰 180–210°, 巳 150–180°, 午 120–150°, 未 90–120°, 申 60–90°, 酉 30–60°, 戌 = 春分–穀雨 (0–30°), 亥 330–360°
  (張果 卷一 量天尺; 林 p.4 gives the Sun's dates: 戌 21 Mar–20 Apr … 亥 20 Feb–20 Mar, "有時會差一兩度，以星曆為主").
- **宿:** the 量天尺 lists for every palace degree which 宿 degree it holds; the 宿 slide forward by precession. The books
  print tables for 康熙庚辰 1700, 乾隆庚辰 1760, 嘉慶庚申 1800, 道光庚寅 1830, 道光庚子 1840, 咸豐, 光緒戊子 1888 (integer 宿度,
  "宮度與宿度混合不記分數"), then 童光韞's new tables (中央觀象臺) for 1864, 1875, 1887, 1902, 1912 and 1926 with minutes
  (GLXZ1 PDF 9–22).
- **The 1864 anchor and widths** (〈附列宿積度表〉, GLXZ1 PDF 21, read from the page image; the widths close to exactly
  360°00′): 丑宮初度 = 箕 0°37′ in 1864.

| 宿 | width | 宿 | width | 宿 | width | 宿 | width |
|---|---|---|---|---|---|---|---|
| 角 | 10°40′ | 斗 | 23°54′ | 奎 | 11°31′ | 井 | 30°28′ |
| 亢 | 10°36′ | 牛 | 7°40′ | 婁 | 12°58′ | 鬼 | 4°34′ |
| 氐 | 17°50′ | 女 | 11°41′ | 胃 | 12°30′ | 柳 | 16°59′ |
| 房 | 4°52′ | 虛 | 9°58′ | 昴 | 9°03′ | 星 | 8°26′ |
| 心 | 8°15′ | 危 | 20°04′ | 畢 | 15°13′ | 張 | 18°03′ |
| 尾 | 15°11′ | 室 | 15°41′ | 觜 | 0°59′ | 翼 | 16°59′ |
| 箕 | 8°56′ | 壁 | 13°17′ | 參 | 10°36′ | 軫 | 13°06′ |

- **1864 palace starts** (computed from the widths and the anchor; = 曹仁麟's 〈同治甲子黃道新尺歌〉, 星度指南 第一篇 p.5):
  戌 室8°24′, 酉 奎9°26′, 申 昴2°27′, 未 參7°12′, 午 井26°36′, 巳 星4°35′, 辰 翼8°06′, 卯 角8°01′, 寅 氐16°45′, 丑 箕0°37′,
  子 斗21°41′, 亥 虛8°26′. The book's own checks all follow: 辰初 = 翼8 in 1864, 翼7 by 1875; 卯初 = 角8 (1864), 角7 (1875);
  丑初 = 箕初 in 1902, 尾15 by 1912; 尾14°55′ in 1926; 尾14°45′ in 1938.
- **Precession rule** (GLXZ1 PDF 22): 52″ a year for the 1864–1912 tables (道光甲辰 1844 實測, "以免與前清七政經緯曆書不符"),
  50.3″ for 1926 ("約十二年弱差十分"); "星度之計算至七十年差一度". 曹: "按各宿度，歷數十年而有差移。但未滿一度，無關出入。若歲月積久，
  則須改用新尺".
- **Modern equivalent:** MOIRA's 黃道今制 takes each 宿 from the ecliptic longitude of its 距星 of date (e.g. 井 from μ Gem);
  it reproduces 抱景's Bill Gates chart to the arc-minute except 星 (spec §11.4). This is what `--frame tropical` does;
  `--frame liangtian` uses the 1864 table instead.
- **Rounded widths:** 星度指南 uses integers (角11 亢10 氐18 房5 心8 尾15 箕9 斗24 牛8 女12 虛10 危20 室15 壁14 奎11 婁13 胃13 昴9
  畢15 觜1 參10 井31 鬼4 柳17 星9 張18 翼17 軫13 = 360), rounded from the 1864 table.
- **星學大成's width verse** (卷一〈約二十八宿度數歌〉: 室18, 奎17½, 婁13, 胃14½, 昴11, 畢16, 觜½, 參9, 井30, 鬼2, 柳14, 星7, 張 翼 19, 軫18½,
  角13, 亢9, 氐16, 房 心 5, 尾17, 箕10, 斗24, 牛7, 女11½, 虛 "無十度", 危16) gives rounded **黃道** widths (compare the 授時 row below); a
  mnemonic, not for computing.
- **Other width sets in 張果星宗:** the verse〈角木蛟十二…〉 (approximate 古度, "以節氣推或前或後差一二度有之，此舉大約而已"; do not
  compute with it) and the 〈諸曆黃道宿度〉 table for 統天 / 開禧 / 會天 / 授時 (授時 row: 角 12.87, 亢 9.56, 氐 16.40, 房 5.48,
  心 6.27, 尾 17.95, 箕 9.59, 斗 23.47, 牛 6.90, 女 11.12, 虛 9.0075, 危 15.95, 室 18.32, 壁 9.34, 奎 17.87, 婁 12.36, 胃 15.81
  (printed "十二度三十六", a misprint), 昴 11, 畢 16.50, 觜 0.05 (printed 0.25), 參 10.28, 井 31.03, 鬼 2.11, 柳 13.00, 星 6.31
  (printed 6.21), 張 17.79, 翼 20.09, 軫 18.75; GLXZ1 PDF 39).

## 8. Other frames

- 林容瑄 lays the 宿 on the tropical signs without degrees (昴畢觜參 begin in 申, 井 未, 鬼柳星 午, 張翼 巳, 軫角 辰, 亢氐 卯,
  房心尾 寅, 箕斗 丑, 牛女虛 子, 危室 亥, 壁奎 戌, 婁胃 酉; 林 p.8–9) — the 黃道今制 layout.
- 回歸古宿 and 調整歲差 (MOIRA options) mix tropical palaces with equatorial 宿; no book's chart was cast in them.
- Uranus, Neptune, Pluto ("三王") and the asteroids Juno / Ceres / Pallas / Vesta ("四星") in 林 and 抱景 are modern
  additions with no classical rule; the skill does not use them.

## 9. Hour, day / night and year

| Item | Default | Variant / note |
|---|---|---|
| Hour (時辰) | **local apparent (true) solar time**: the 12 hours are 天常赤道度 (協紀辨方書), so 卯 stays 卯 at any latitude (用制考 p.45–47); 抱景 p.15 also converts to 真太陽時 | clock time is wrong near a 時辰 boundary; the engine converts |
| 子 hour | 23:00–01:00 | — |
| Year | changes at **立春** for 太歲, 神煞, 化曜 and 限 (用制考 p.44: software that changes on 1 January puts 丑-month births in the wrong 太歲) | never 1 January, never 春節 |
| Month (for 月限, 值難, 斗杓, 月建 stars) | the 節 month | — |
| 晝 / 夜 (day or night birth) | by the hour: **寅–未 時 = 晝, 申–丑 時 = 夜** (星度指南 第一篇, for 卦氣; 林 "日在東 宜寅–未時") | the Sun above / below the horizon; both differ only near sunrise and sunset — say so when they disagree |

## 10. 留 逆 伏 遲 (motion states)

- **From the ephemeris** (spec §12): 逆 = the planet's speed is negative; 留 = speed below ~10% of the mean (stationary);
  遲 = below the mean speed (MOIRA marks 速 / 遲); 伏 = within the Sun's rays (same 宿 or within ~15°, Mercury and Venus
  combust).
- **The classical schematic** (二十四秘法〈推遲留〉, 古賦注 中 p.2 = 林 p.119; the same in 星學大成 卷三〈論留順伏逆〉, 劉少白: "五星者臣下也，太陽者
  君象也 … 近太陽則伏，對太陽則逆，三合見太陽則留"; its 注 adds that 留順伏逆 must be read with 強弱先後 — "強者伏，弱者逆，則強亦不能作福而弱者
  反興禍矣"): "五星近太陽則遲 … 五星三方見太陽則留 … 五星太陽同行
  則伏 … 五星對照見太陽則逆" (verse: "五星遇日須當伏。三合逢陽便是留。要識對宮為逆度。不逢陽處順行周"). It explains *why* (the
  Sun is the 君, the planets 臣 "見君則讓於禮") — the outer planets are stationary near the trines and retrograde at
  opposition. 九紫辰: it "會和現在的電腦軟件排的多少有點不完全相等。那就各自為用了" — use the ephemeris, keep the schematic as
  the reason.
- **Judgement (〈考伏逆〉, 古賦注 中 p.3):** 留伏逆 in 廟旺 / 受生 / 恩度 and "在君前" (ahead of the Sun) = can be good
  ("遲留廟旺在君前。富貴雙全發少年"); in 克泄 / 死絕 and "君後" = very bad. "順則優游。逆則退縮。留則拘系抑鬱。伏則韜晦無光".
  The 通玄賦 注 warns that 順 is not automatically good nor 逆 bad: it decides which way a star "faces" for 向背 and 拱夾
  (古賦注 上 p.4–5).
- **Moon:** 疾 / 平 / 遲 = 14½ / 13½ / 12½ 度 a day (張果 卷一 星曜行度, GLXZ1 PDF 24).
- **四餘:** no 留 逆 伏 (林 p.98, 張果: "其行度無伏順留逆") — `siyu.md` §2.
- **Direction on the chart** (GLXZ1 PDF 25): "日月木火土金水炁孛九星順行度逆行宮也，惟羅計二星順行宮逆行度" — the nine move forward
  through the 宿 (角 → 亢 → 氐 …) and backwards through the branch order (子 → 亥 → 戌 …); 羅 計 the reverse.

## 11. 岐 (兩岐隔界): points on a boundary

- 岐 = a point at the border of two palaces or two 宿: "尾二在卯，尾三過寅，乃隔宮同度岐界也；又如子上虛九與危初度，是同宮隔度岐界也"
  (入門字義, 林 p.11–17 = 張果 卷一 入門看法 GLXZ1 PDF 26–28).
- "凡身命坐度宜深，不宜坐兩岐之間" — a 命 or 身 on a 岐 means 隸卒, 偏生庶出, 遷移, 過房, unless 祿貴 拱夾 (通玄賦 注, 古賦注 上
  p.4–5). "身命官福等星坐度宜深，不宜躔兩岐隔界之度" (張果 PDF 28). 刃劫 首尾 交界 兩岐 立命 = 夭 (星度指南 第四篇).
- The engine flags points within ~1 度 of a 宮界 or a 宿 boundary. 孫中山's "命交兩歧而角木立命" (傳習錄 p.9–10) is such a
  case: the recomputed 命 is 軫 14.0, at the end of 軫.

## 12. Engine vs reader

| Computed by `astro qizheng` | Left to the reader |
|---|---|
| each 政 / 餘 in 宮 and 宿度, with 留 / 逆 and 廟旺 marks; 命宮, 命度, 身宮; the 12 宮 and their 主; 化曜 by year stem; 恩用仇難; 神煞; the 大限 table; with `--year`, the current 小限, 月限 and 限度 | season and sect (論時, 晝夜), the weight of the 主, 格局 (`patterns.md`), the 古賦 rules by topic (`topics.md`), 限 judgements (`timing.md`), and 理 over 數 |

## Sources

| Tag | Work and places used | Library file |
|---|---|---|
| 用制考 | 九紫辰《七政四余古今星制之别考》 (file title 七政四余排盘用制考): pp.2–12 (宮法原, 推變黃道, 宿 widths, 宮界, 洞微), 21–34, 37–40, 44–51, 54–66, 74–81 | `924890297-七政四余排盘用制考.pdf` |
| 傳習錄 | 九紫辰《七政四余传习录》: the 25 cases (frame statements) | `924890294-七政四余案例传习录.pdf` |
| 入門圖示 | 九紫辰《果老星宗入門圖示》: p.4, p.10 (MOIRA 鄭氏恆星制, 南羅北計) | `733340774-果老星宗入门图示.pdf` |
| 古賦注 上 / 中 | 九紫辰《七政四余古賦注》 上 pp.4–5 (通玄賦 注), 中 pp.2–3 (二十四秘法 推遲留, 考伏逆) | `924887061-七政四余古赋注-上册.pdf`, `924887056-七政四余古赋注-中.pdf` |
| 張果 | 《張果星宗》 (題 張果, 陸位 輯 1593), 民國 集文書局 edition, 卷一: GLXZ1 PDF 9–28, 35, 39 (量天尺, 列宿積度表, 度數所在, 太陽行度, 星曜行度, 入門看法) | `GLXZ1.pdf` |
| 星度指南 | 曹仁麟《星度指南》 (1940), bound with 張果星宗 as 星度指南果老星宗合編: 第一篇 p.5, 第二篇 pp.15–19, 第六–七篇 | `898147418-曹仁麟-张果老-星度指南果老星宗合编.pdf` |
| 林 | 林容瑄《七政四余论命》: pp.3–9, 98, 119 | `825199977-七政四余.pdf` |
| 抱景 | 《抱景七政四余讲义1-3》: pp.7–17, 57 | `898161946-抱景七政四余讲义1-3.pdf` |
| 星學大成 | 萬民英《星學大成》 (四庫全書本, Wikisource text): 卷一 星曜吉凶圖例, 約太陽行度法歌, 約二十八宿度數歌, 約二十八宿過宮度數歌; 卷二 論干神妙用; 卷三 論留順伏逆; 卷二十三 總龜條議 and the 注 to 日月合璧, 五星連珠, 青龍用事; 卷三十 論星聚 | `wikisource-星學大成.txt` |
| spec | the skill's engine spec and chart tests (`.cache/qizheng-spec.md` §2–3, §11–12); not a book | — |
