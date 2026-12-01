# Worked examples (book charts with engine output)

Use this file when you want to see how a book reads a chart against what `cn bazi` reports, or need a model case
for a technique (格局 quality, 調候 overriding the count, 強勢, a bound 用神, stems vs branches). Each case gives the
command, the engine's main output, the book's verdict and the lesson.

Contents: §1 起運 · §2 毛澤東 · §3 胡適 · §4 杜月笙 · §5 張作霖 · §6 南懷瑾 · §7 徐樂吾 (格局 quality) · §8 徐's
reordered chart · §9 林's frozen wood · §10 two 1981 charts · §11 梁啟超 (強勢) · §12 a bound 用神 · §13 林則徐 vs
曾國藩 · §14 more cases in the library · §15 reproducing · §16 Sources.

Charts from 陸致極《八字命理學基礎教程》 (陸), 林國雄《子平八字命理》 (林), 子平真詮 with 子平易's commentary and 淵海子平
(李峰's commentary), recomputed with `cn bazi`. The books print the pillars; the birth dates below were chosen to
reproduce them (all at UTC+8 clock time; "stand-in" dates are not the person's). Where a book checks its reading
against deaths, illnesses or family events, that is reported as the book's claim.

## 1. 陸's 大運 example (ch.9) — exact 起運
`cn bazi --date 2016-02-06 --time 10:00 --tz Asia/Shanghai --sex m --year 2026`

- Pillars 丙申 庚寅 戊午 丁巳 (book: same).
- Male, yang year → 順; next 節 驚蟄 2016-03-05 11:43:33 Beijing (book: 11:46).
  Engine `startOffset` 9 y 4 m 8 d 14 h; book "9年4個月7天16小時". The small gap is the 節 time (陸 quotes 11:46)
  and his rounding; both say "9歲起運", first 大運 辛卯 (engine `startYear` 2025).
- Female (`--sex f`): 逆 to 立春 2016-02-04 17:46; engine 0 y 6 m 21 d 4 h, book "6個月19天"; both "1歲起運", first
  大運 己丑.

## 2. 毛澤東 (陸 ch.6, 命例) — 七殺格
`cn bazi --date 1893-12-26 --time 08:00 --tz +08:00 --sex m --year 1949`

| Pillar | 年 | 月 | 日 | 時 |
|---|---|---|---|---|
| 干支 | 癸巳 | 甲子 | 丁酉 | 甲辰 |
| 十神 | 七殺 | 正印 | 日主 | 正印 |
| 藏干 | 丙劫 庚財 戊傷 | 癸殺 | 辛偏財 | 戊傷 乙梟 癸殺 |

- Engine: 子 month (water 旺, fire 死), weighted water 4.1, wood 2.3, metal 1.8, fire 1.6, earth 0.7; support
  37.14% → 弱 / 身弱; pattern 七殺格 (月令本氣癸透干); interactions 巳酉 半合金, 子辰 半合水, 酉辰 六合, 子酉 破.
  Climate −8 (寒濕); 調候 for 丁 in 子: 甲 (透) 庚 (藏). 扶抑: 印 (wood) first, then 比劫.
- Book: "稍弱"; both of 陸's methods (root lines and the dominant-force diagram) give 七殺格; he marks the same
  半金局 and 半水局. Agreement except one grade step. See §7 for the comparison 陸 builds on it.

## 3. 胡適 (陸 ch.3, 命例2) — choosing what the chart contains
`cn bazi --date 1891-12-17 --time 14:00 --tz +08:00 --sex m`

- Pillars 辛卯 庚子 丁丑 丁未. Engine 32.38% 弱; roots only 丁 in 未 (中氣); helper 丁 (時干比肩); pattern 七殺格
  (本氣癸未透); 扶抑 order 印 then 比劫 (官殺 is the heaviest opposing group).
- Book: 陸's six-step rule gives "中弱", his diagram "弱"; he takes **時干丁 (比肩)** as the 扶抑 用神 — "the best
  candidate inside the structure", a visible helper that nothing attacks. (The only 印 is 卯, a branch in the distant
  year pillar.)
- 陸 (p.86) uses the same chart as his model of **合能解沖**: 子丑 合 stands before 丑未 沖, binds 丑, and so protects
  the 未 that is the 丁's only root; 未 then joins 卯 in a half wood frame (`fundamentals.md` §8). The engine lists
  the 合 and the 沖 side by side without resolving them.
- Lesson: the engine's group order is a default; the 用神 is the element the chart can actually deliver.

## 4. 杜月笙 (陸 ch.7–9) — 正官格, rejected 化, stacked signals
`cn bazi --date 1888-08-22 --time 12:00 --tz +08:00 --sex m --year 1931`

- Pillars 戊子 庚申 乙丑 壬午. Engine: 41.43% 稍弱 / 身弱; pattern candidates 正官格 (本氣庚透), 正印格 (中氣壬透),
  正財格 (餘氣戊透), 正印格 again by 會支 (申子 water); 扶抑 印 first. 神煞: 天乙貴人 in 子 and 申, 文昌 + 紅豔 + 桃花 in 午, 亡神 in 申 — the set 陸
  lists — plus the engine's year-stem lookups (天乙 in 丑, 文昌 in 申) and 月德 on 午.
- Special candidate: **化金格** (乙庚 adjacent, autumn metal in command, no 丙丁).
- Book: 正官格, 官強身弱, 用神 壬 正印 (格局用神 = 扶抑 = 病藥: excess metal is the disease, water the medicine).
  No 化: 乙 is fed by 壬 and 子 (water), so the transforming stem is not weak — a condition the engine does not test.
- Engine 大運 順 from age 6 (nominal): 辛酉 1893, 壬戌 1903, 癸亥 1913, 甲子 1923, 乙丑 1933, 丙寅 1943 — the book's
  table starts "6歲 辛酉".
- Life arc (陸 pp.193–197): the western decades are hard, 辛酉 worst (a 七殺 decade that mixes 殺 into the 正官格, and
  a 干支同氣 pillar whose effect is undiluted); 癸亥 → 甲子 → 乙丑 is thirty years of support (water and wood for a
  weak 乙). The **sixth decade 丙寅** clashes the month 庚申 stem and branch (every sixth 大運 does — see
  `luck-cycles.md`) and is 傷官見官 for this 正官格. Inside it, 1948 戊子 repeats the year pillar (伏吟) and 天剋地沖
  the hour 壬午 (反吟); 1949 己丑 is 日犯歲君 (乙 day stem controlling the year's 己). 陸 reads the late period as
  loss of position and wealth. Lesson: signals stack — natal year–hour tension, a decade clashing the month, then
  years adding 伏吟 / 反吟 and 日犯歲君.

## 5. 張作霖 (陸 ch.10, 命例19) — chained clashes in 1928
`cn bazi --date 1875-03-19 --time 02:00 --tz +08:00 --sex m --year 1928`

- Pillars 乙亥 己卯 庚辰 丁丑. Engine 34.29% 弱; pattern 正財格 (本氣乙透); 病藥: wood 45% (財) → metal; 扶抑:
  比劫 first (財 is the heaviest opposing group); climate −11 (寒濕), 調候 丁 (透) 甲 丙 庚.
- 1928 (戊辰) inside 大運 甲戌 (1919–1928, nominal 45): annual flags `天剋地沖 (大運)`; interactions 運支戌 – 歲支辰
  六沖, 日支辰 – 歲支辰 自刑, 卯辰 害, 丑辰 破.
- Book: 弱, 正財格, 用比劫; 陸 reads his assassination year 1928 as natal, 大運 and 流年 locked in "連環刑沖".
- Counter-example to 神煞 (淵海 李峰 p.418): his fastest rise fell in years the 喪門 / 吊客 rule marks as disastrous —
  李峰's proof that the annual 煞 do not work (`shensha.md` §1).

## 6. 南懷瑾 (陸 ch.3, 命例1) — very strong, and the 從強 flag
`cn bazi --date 1918-03-18 --time 22:00 --tz +08:00 --sex m`

- Pillars 戊午 乙卯 甲子 乙亥. Engine 80.95% 極強; 得令 (卯, 旺); pattern 陽刃格; special candidate **從強格 (從比)**
  (no 官殺 at all); 扶抑 favours 官殺, 食傷, 財; 病藥 wood 60% → metal.
- Book: "很強" (one grade lower); 用神 = **年支午** (傷官) which drains the strong wood into 戊 財 (洩秀) — the
  mechanism the chart contains. It is not treated as a 從 structure: 戊 財 and 午 傷官 are real outlets.
- Lesson: a flagged 從強 candidate is a prompt to check whether outlets (食傷, 財) are functional; here they are.

## 7. 徐樂吾 (陸 pp.124–131) — judging the quality of a 格 and a 用神
`cn bazi --date 1886-04-06 --time 16:00 --tz +08:00 --sex m` (stand-in date reproducing the pillars)

- Pillars 丙戌 壬辰 丙申 丙申. Engine 38.1% 弱; roots only 丁 in 戌 (餘氣); pattern candidate **七殺格** ("月令餘氣癸:
  同五行壬透干" — the same-element rule; before it the engine matched only the exact hidden stem and said 食神格; no
  會支, because 申辰 lacks the 旺 子); `strength.monthVoid` (辰 is void for the 丙申 旬); climate +11
  (暖燥), 調候 壬 (透) 甲 (無); 扶抑 印 first; interactions 丙壬 沖 ×3, 辰戌 沖. `siling` 乙 (just after 清明).
- Book: 陸 reads **七殺格**: the 壬 殺 rooted in 辰 and in 申, with "申辰拱水" (徐's own words). 子平真詮's commentator
  calls it 雜氣殺 with 殺 and 印 both from the month (辰 holds 乙). 三命's 人元司事 table puts 壬 in 辰 outright
  (`fundamentals.md` §4).
- 陸 grades it against 毛澤東 (§2), both 七殺格 身弱: the 格 — 清 (one kind of dominant god) and 有力 (rooted in the
  month) — is good in both, slightly less pure in 徐's (a 正官 癸 hides in 辰). The 用神 must be 有力 (rooted, fed)
  and 有情 (helped by its neighbour, not attacked or combined): 毛's two 甲 印 sit on water and are fed by 癸 —
  strong and unhindered; 徐 has no 印 in the stems (only 乙 inside 辰), falls back on a 丙 比肩, and that 丙 is
  attacked by the 壬 next to it. 徐's own verdict: "壯不能用，老無能為".
- 六親 self-reading (陸 pp.231–234, quoting 徐): 辰戌 clash in year–month = an unsettled family base; the mother star
  乙 sits in the clashed 辰 → mother lost early; father star weak among heavy 比肩 → father died when he was 13 (己亥,
  天剋地沖 with the 癸巳 大運); the hour 丙申 repeating the day pillar (伏吟) with two 申 財 → two marriages; four 官殺
  = four children (he had two sons, two daughters), and by the 長生 rhyme "長生四子中旬半" the 申 長生 of the 壬 子星
  gives two sons; three 丙 = three brothers. Wife and children are 忌 elements → "妻、子皆不得力".
- Lesson: picking a 格 / 用神 is half the job; grade them by 清, 有力, 有情. The engine now accepts a same-element stem
  (壬 for 辰's 癸) and agrees with 陸 and 子平真詮 on 七殺.

## 8. The same eight characters in another order (子平真詮 p.135)
`cn bazi --date 2006-09-04 --time 08:00 --tz +08:00 --sex m` (stand-in date)

- Pillars 丙戌 丙申 丙申 壬辰 — 徐樂吾's own characters, with 申 as the month and 辰 as the hour. Engine 32.38% 弱;
  pattern candidate **七殺格** (中氣壬透); 扶抑 比劫 first (財 is the heaviest opposing group); interactions 丙壬 沖, 辰戌
  沖 (year–hour, not adjacent).
- Book: 子平易 contrasts it with §7: born in 申, the 殺 is produced by the month's 財 (財化殺) and the month holds no
  印; the 乙 in the hour's 辰 cannot reach, and 申辰 拱 water without clashing the 戌 root. The structure is far
  weaker than 徐's, where 殺 and 印 both come from the month; the relative died young (早夭), which 徐 had explained by
  the lack of wood in a 申 month.
- Lesson: the month decides the 格; position matters more than which characters are present. The engine's scores
  for §7 and §8 differ by only 6 points.

## 9. 林's "寒天冷水不生木" (林 pp.120–127) — 調候 overriding the count
`cn bazi --date 1949-11-21 --time 06:00 --tz +08:00 --sex m`

- Pillars 己丑 乙亥 乙卯 己卯 (book: male, 1949-11-21, lunar 十月初二, 卯 hour). Engine **74.29% 很強 / 身強**; 得令 (亥,
  相); roots 卯 ×2 (祿), 亥's 甲; pattern 月劫格 (會支: 亥卯 wood; without 會支 it would be 正印格, 本氣壬未透); 扶抑 favours 官殺 (metal), 食傷 (fire), 財 (earth);
  climate −16 (寒濕); 調候 丙 戊, both absent; interactions 亥卯 半合 ×2. 大運 逆 from age 4: 甲戌 1954, 癸酉, 壬申,
  辛未 1984, 庚午 1994.
- Book: by 得令, 得地, 得黨 the chart looks "100% strong", but 林 reads it **weak**: there is no fire at all, born a
  day before 小雪, and "cold water does not feed wood — it freezes it". The only usable help is the wood itself
  (比肩), and fire is the urgently missing element, so improvement must come from luck: 戌 (卯戌 合火, some warmth),
  the 未 half of 辛未 (亥卯未 wood frame and the southern direction), then the 庚午 decade, read as the best period.
- Lesson: the weighted count and the climate can point opposite ways; for a frozen or scorched chart the 調候 verdict
  leads. 林 also ties the native's asthma to the missing fire (cold, wet chart, water draining metal) and expects it
  to ease in fire and earth luck (p.127). Compare 陸's 王安石 example in `strength-and-useful-god.md`.

## 10. Two 1981 charts one character apart (子平真詮 p.250) — structure over counting
`cn bazi --date 1981-03-17 --time 06:00 --tz +08:00 --sex m` and `--date 1981-03-27`

| | 辛酉 辛卯 甲午 丁卯 | 辛酉 辛卯 甲辰 丁卯 |
|---|---|---|
| Engine strength | 47.62% 中和 | 53.33% 中和 |
| Pattern | 陽刃格 (月令卯) | 陽刃格 |
| Interactions | 酉卯 沖, 卯午 破 | 酉卯 沖, **辰酉 合**, **卯辰 害** |
| Climate | +7 暖燥 | −3 中和 |

- Book: 陽刃用官 — the 辛 官 controls the 刃; the 丁 傷官 removes one of the two 辛 and leaves the other (清格). The 午
  chart has no 財 to protect but northern luck guards the 官. The 辰 chart has a 財 (辰) and 辰 could bind 酉 and
  dissolve the 卯酉 clash — but the 卯 beside it 穿 (害) the 辰 and breaks that rescue, so it ranks lower.
- Lesson: the engine scores the 辰 chart slightly stronger and calmer; the structural reading ranks it lower.
  Resolve 合 / 沖 / 害 before trusting a score (`fundamentals.md` §8).

## 11. 梁啟超 (陸 pp.168–170) — a 強勢 chart is followed, not fought
`cn bazi --date 1873-02-23 --time 10:00 --tz +08:00 --sex m`

- Pillars 癸酉 甲寅 丙午 癸巳. Engine 60.48% 強 / 身強; pattern 偏印格 (甲透), then 月劫格 by 會支 (寅午 fire — the
  book's 木火 force); 扶抑 favours 財 (metal), 食傷 (earth),
  官殺 (water); climate +8 暖燥, 調候 壬 (無) 庚 (藏); interactions 寅午 半合, 酉巳 半合, 寅巳 刑 / 害.
- Book: 很強, with three heavy roots (寅 生, 巳 祿, 午 旺) and the 寅午 fire frame: 木火 form one strong force. It is not
  a special structure, but a 強勢: do not attack it with metal and water; take the 用神 inside the force — the month
  甲 feeding 丙. The year 癸, sitting on 酉 and feeding 甲 (and cooling), is a 喜神; the hour 癸 opposing the fire is
  the 病.
- Lesson: the same stem can be helpful in one position and harmful in another; and 扶抑's "drain the strong" default
  is wrong when the strength is one coherent force.

## 12. A 用神 that is bound away — 李師科 (陸 命例17, pp.170–173)
`cn bazi --date 1927-03-05 --time 16:00 --tz +08:00 --sex m`

- Pillars 丁卯 壬寅 戊戌 庚申. Engine 41.43% 稍弱; pattern 正印格 (月令中氣丙: 同五行丁透干 — the very 丁 the 壬 binds); 扶抑 印 (fire) first; interactions
  **丁壬 合**, 卯戌 合, 寅申 沖 / 刑; climate +9.
- Book: 身弱 under 剋 (wood in command) and 洩 (庚申) at once; the natural 用神 is the 丁 印 — but 丁 is combined by
  the 壬 beside it in a 寅 month where wood commands, so 丁壬 化木: the 印 disappears and feeds the 七殺 instead. Later
  luck forming 申酉戌 also takes away the 戌 root. 陸 links the failed 用神 to the man's history: in his bad decade he
  robbed a bank at gunpoint (Taiwan's first masked armed bank robbery) and was executed (1982).
- Lesson: before relying on a 用神, ask "is it bound or transformed?" — the engine reports the 合 but still lists 印
  first.

## 13. 林則徐 vs 曾國藩 (陸 pp.275–281) — stems show the outer face, branches the inner
`cn bazi --date 1785-08-30 --time 00:30 --tz +08:00 --sex m` and `--date 1811-11-26 --time 22:00`

- 林則徐 乙巳 甲申 癸酉 壬子: engine 71.43% 很強, 月劫格 by 會支 (申子 water; 本氣庚 正印 未透), climate −13. Book: 金水 strong and clear, 甲乙 above
  draining it into "秀木"; stems and branches tell the same story — "表裡俱澄澈", a straightforward person.
- 曾國藩 辛未 己亥 丙辰 己亥: engine 29.05% 很弱, 七殺格 (本氣壬), 丙辛 合, climate −19. Book: the stems run 辛 → 己 →
  丙 → 己, 傷官生財 — a worldly, accommodating outer manner ("圓"); the branches hold the 亥 七殺 with 甲 印 hidden
  inside — an uncompromising inner core ("方"). The 甲午 and 乙未 decades bring the hidden 印 out.
- Lesson: when stem layer and branch layer show different configurations, describe both faces; 陸 adds that strong
  day masters tend to show their nature directly, weak ones shape themselves to circumstances.

## 14. More cases in the library
Pillars verified with the engine (stand-in times where the book gives only the 時辰). Use for the lesson only.

| Case (source) | Pillars | Lesson |
|---|---|---|
| 戴笠 (陸 pp.144–147) | 丁酉 乙巳 丙戌 丁酉 (1897-05-28) | 建祿格: 用 the 酉 財 fed by 戌 食神; 巳酉 半合 restrains the month fire |
| 張學良 (陸 pp.234–236) | 辛丑 癸巳 壬子 庚子 (1901-06-03) | 偏印格; 印 in the year pillar = family backing (祖蔭); no 食傷 → impulsiveness (p.265) |
| 戴安娜 (陸 pp.237–240) | 辛丑 甲午 乙未 丙戌 (1961-07-01) | 傷官格 in a 暖燥 chart; husband stars only in year and hour, forming 丑戌未 with the day branch — use only as the marriage-strain pattern of `topics.md` §4 |
| 唐子培 (陸 pp.246–248) | 丁丑 己酉 丙午 己丑 (1877-09-30) | 財 commands the month and sits in the branches; the two 己 傷官 bridge 比劫 to 財, so 比劫 luck could not seize it ("財宜藏支") |
| 葉澄衷 (陸 pp.248–249) | 庚子 癸未 戊寅 壬子 (1840-07-18) | 財來就我 (戊癸 合); 財旺身弱, so the fortune came in 印 / 比 luck |
| 瞿鴻禨 (陸 pp.256–258) | 庚戌 癸未 乙亥 丁丑 (1850-07-23) | 官印相生; a 己丑 decade attacking the 癸 用 marks the setback |
| 張大千 (陸 pp.259–262) | 己亥 己巳 戊寅 辛酉 (1899-05-10) | 偏印 → 日主 → 傷官: absorbing and releasing — the "talent" domain |
| 蘇軾 (陸 p.263) | 丙子 辛丑 癸亥 乙卯 | water flowing into the 食神 乙卯 |
| 將軍 vs 教授 (陸 pp.281–286) | 將軍 癸巳 庚申 乙巳 己卯 | both 官印相生; 官-dominant with 真神得用 → command, 印-dominant → scholarship |
| 岳飛 (淵海 李峰 p.277) | 癸未 乙卯 甲子 己巳 | 刃 strong, 殺 controls 刃; the 辛 官 luck makes the career |
| 印格 that changes in luck (子平易 pp.218–220) | 戊戌 甲寅 丁卯 甲辰 | 甲 hitting the 戊 食傷 (梟神奪食) matches adoption soon after birth and the deaths of birth and adoptive mother in the 乙卯 decade; restored when 丙辰 luck brings out 寅's 丙; becomes 印格用財 in 申酉 luck ("局變格不變") |
| 官殺混雜 that still works (三命 §5.17 ch.36) | 壬辰 丙午 丙辰 癸巳; 丁亥 壬子 丁未 癸卯; 甲午 己巳 辛酉 甲午 | 官 taken by 戊癸 合; 丁壬 合 + 亥卯未; a strong 辛 with 巳酉 frame — "混雜" is not an automatic verdict |
| 李鴻章 (陸 pp.92–93) | 癸未 甲寅 乙亥 己卯 | combinations (寅亥, 亥卯未) raise 很強 to 極強 — see `fundamentals.md` §8 |
| 朱家寶 (淵海 李峰 p.416) | — | rose on entering a 寅 decade that the "接木" folklore calls dangerous: luck-change folklore does not hold |

## 15. Reproducing these
Run the commands above with `cn` as written.

## 16. Sources

| Tag | Book | Local file |
|---|---|---|
| 陸 | 陸致極《八字命理學基礎教程》(PDF page = printed + 1) | `906157510-八字命理学基础教程-陆致极.pdf` |
| 林 | 林國雄《子平八字命理》 | `874058681-子平八字命理.pdf` |
| 子平真詮, 子平易 | 沈孝瞻《子平真詮》with 子平易's commentary (PDF page = printed + 4) | `917233168-子平真诠-原文精解子平易.pdf` |
| 淵海, 李峰 | 《淵海子平》原文 with 李峰 注譯 (PDF page = printed + 32) | `852113884-渊海子平.pdf` |
| 三命 | 萬民英《三命通會》(cited by section and 3000-character chunk "ch.N") | `526909208-三命通会-精美排版.doc` |
