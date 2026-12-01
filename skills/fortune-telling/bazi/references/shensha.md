# 神煞 (auxiliary stars)

Use this file when a chart's `shensha` output needs explaining, when a user names a 神煞 from an app or a book, or
when you need the classical definition of one the engine does not compute. Read the chart by structure first (§1);
神煞 are colour, never the reason for a prediction.

Contents: §1 how much weight · §2 computed by the engine · §3 meanings · §4 variants in the library ·
§5 not computed (definitions) · §6 Sources.

Main sources: 陸 ch.8 "神煞的應用", 表8.1–8.7; 林 神殺篇; 培訓資料 ch.2 §6; 破繹 ch.5 "八字系統中的病毒: 神煞"; the
classics 淵海子平 (淵海, with 李峰's commentary), 子平真詮 and 三命通會 (三命).

## 1. How much weight
- 陸: 神煞 come from the older year-based method (古法) and from date selection; after the Song, as the day-stem
  method (今法) matured, serious practitioners "respected them from a distance". Today the lookups use the day stem or
  day branch instead of the year. He keeps a short list (below) for colour.
- 林: "推算命運, 運用五行生剋已經足夠" — he rarely uses 長生 or most 神煞 and prints them only as an appendix.
- 破繹: the rules changed from dynasty to dynasty, overlap the ten-god system, and did not hold up on their
  public-figure sample.
- The classics agree. 子平真詮 (pp.141–142): "格局既破，即使滿盤天德貴人，何以為功" — 財官 are like a person's looks, a
  貴人 like their clothes: fine clothes only show off good looks. 淵海's editor 李峰 (p.112): 神煞 "不符合陰陽五行生剋
  制化論命的基本原理，過於武斷，且自相矛盾"; his closing note (p.700) counts 神殺, 納音 and 外格 as later additions.
  He gives counter-cases: 張作霖 rose fastest in a decade the 喪門 / 吊客 rule marks as disastrous (p.418); a 癸卯 day
  sitting on its 貴人 stays obscure because the chart is flooded (p.283). Even 三命, which lists over a hundred 煞
  (ch.29), says a 福神 helps only when strong (生旺) and a 凶煞 harms only when strong — i.e. the 五行 decide.

Rule: read the chart by 五行, ten gods, strength and luck first. Mention a 神煞 only to illustrate something the
structure already says (e.g. 驛馬 next to a lot of 食傷 movement and a clashed month), never as the reason for a
prediction, and never to frighten. A 貴人 that is void, clashed, punished or weak is "雖有如無" (李峰 p.77).

## 2. Computed by the engine (`pillars[].shensha`, with `basis`)

**From the day stem (also the year stem where marked)** — searched in all four branches:

| Day stem | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 天乙貴人 | 丑未 | 子申 | 亥酉 | 亥酉 | 丑未 | 子申 | 丑未 | 午寅 | 巳卯 | 巳卯 | 日干 + 年干 |
| 文昌 | 巳 | 午 | 申 | 酉 | 申 | 酉 | 亥 | 子 | 寅 | 卯 | 日干 + 年干 |
| 祿神 (干祿) | 寅 | 卯 | 巳 | 午 | 巳 | 午 | 申 | 酉 | 亥 | 子 | 日干 |
| 羊刃 | 卯 | — | 午 | — | 午 | — | 酉 | — | 子 | — | 日干 (yang only) |
| 紅豔煞 | 午 | 午 | 寅 | 未 | 辰 | 辰 | 戌 | 酉 | 子 | 申 | 日干 |

Options (§4 has the sources): `--guiren rhyme` (庚 午寅 as 辛), `--guiren split` (only the 陽貴 甲未 乙申 丙酉 丁亥 戊未 己子
庚丑 辛寅 壬卯 癸巳 for 卯–申 births, the 陰貴 甲丑 乙子 丙亥 丁酉 戊丑 己申 庚未 辛午 壬巳 癸卯 otherwise; basis
"日干(晝貴)" …), `--hongyan sanming` (戊 子, 壬 巳).

**From the day branch and the year branch** — searched in the *other* pillars (by the 三合 group of the base
branch):

| Base branch group | 將星 | 華蓋 | 驛馬 | 桃花 (咸池) | 劫煞 | 亡神 |
|---|---|---|---|---|---|---|
| 申子辰 | 子 | 辰 | 寅 | 酉 | 巳 | 亥 |
| 寅午戌 | 午 | 戌 | 申 | 卯 | 亥 | 巳 |
| 巳酉丑 | 酉 | 丑 | 亥 | 午 | 寅 | 申 |
| 亥卯未 | 卯 | 未 | 巳 | 子 | 申 | 寅 |

**From the year branch** — searched in the month, day and hour branches:

| Year branch | 子 | 丑 | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 孤辰 | 寅 | 寅 | 巳 | 巳 | 巳 | 申 | 申 | 申 | 亥 | 亥 | 亥 | 寅 |
| 寡宿 | 戌 | 戌 | 丑 | 丑 | 丑 | 辰 | 辰 | 辰 | 未 | 未 | 未 | 戌 |
| 紅鸞 | 卯 | 寅 | 丑 | 子 | 亥 | 戌 | 酉 | 申 | 未 | 午 | 巳 | 辰 |
| 天喜 | 酉 | 申 | 未 | 午 | 巳 | 辰 | 卯 | 寅 | 丑 | 子 | 亥 | 戌 |

**From the month branch** — a stem (or, where noted, a branch) anywhere in the four pillars:

| Month branch | 子 | 丑 | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 天德貴人 | 巳 (branch) | 庚 | 丁 | 申 (branch) | 壬 | 辛 | 亥 (branch) | 甲 | 癸 | 寅 (branch) | 丙 | 乙 |
| 月德貴人 | 壬 | 庚 | 丙 | 甲 | 壬 | 庚 | 丙 | 甲 | 壬 | 庚 | 丙 | 甲 |

**From the day pillar**: 魁罡 = 庚辰, 壬辰, 庚戌, 戊戌 (陸 表8.7, 林; 淵海 p.286).

**空亡** is reported per pillar as `void` (day 旬) and `voidByYear` (year 旬); table and school variants in
`fundamentals.md` §9.

## 3. Meanings (陸's keynotes, 林's additions, classical refinements)

| 神煞 | Keynote | Notes |
|---|---|---|
| 天乙貴人 | intelligence, helpful people, protection in trouble | the strongest "benefactor" star in all books; 陸 shows it in 杜月笙's chart (patrons who raised him). 淵海 p.77: never on 辰戌 (魁罡); year and day stems that are each other's 貴人 count double ("尤貴"); void / clashed / weak = no effect |
| 文昌 | brightness, study, eloquence; eases difficulties | 林's 學堂 (the stem's 長生) is a related "study" star, not computed; 淵海 has a 納音 version (§4) |
| 祿神 | livelihood, salary; dislikes 空亡 and clashes | 林: a chart with 祿 does not want more 祿 in luck; a chart without it welcomes it |
| 羊刃 | intensity at its peak; boldness, accidents of temper | 陸 counts it a 凶煞 that needs control; 林: "煞刃兩停" (刃 balanced by 七殺) is a powerful structure; men with many 刃 strain the marriage — a tendency only |
| 紅豔煞 | romance, sensuality | old texts moralise heavily (三命: "女命最忌"); keep it neutral |
| 將星 | leadership, command | 三命 (§2.22 ch.20): works only with good stars beside it ("常欲吉星相扶") |
| 華蓋 | calm, reflective, artistic or spiritual leanings; some solitude | 三命 (ch.20): with 正印 → scholarly or official standing; alone → a solitary or religious bent. 林's 神殺篇 (pp.106–107, classical lines he prints without endorsing): many 華蓋 = solitude "縱貴不免"; a 辰戌丑未 hour "主子少"; for 壬癸 day masters loss of a son in old age; on the day, "剋妻"; for women a second-wife or widow's lot, and **in the hour "一生不產"** (no children); with 夾貴 it turns to 清貴. A pure 神煞 rule — weigh it under the children rules of `topics.md` §5 |
| 驛馬 | movement, travel, relocation, change of post | good or bad depending on the chart (陸) |
| 桃花 (咸池) | charm, popularity, romance | the 沐浴 branch of the 三合 group. 林 distinguishes "牆內" (year/month, within marriage) and "牆外" (day/hour) 桃花 and many named variants (倒插, 裸體, 滾浪); not computed. 三命 §2.23 calls it "非吉煞" (worst on the day or hour, and for 水命): when 生旺, good looks, drink and pleasure that scatter the family fortune; when 死絕, gambling and licentiousness; with 貴人 or 祿, money from the drink trade or through women, and "水厄、痨瘵之疾". Give that as 三命's reading of its era; modern books keep "charm, popularity" |
| 劫煞 | loss taken by others; disputes, financial loss | 三命 §7.2: also small-intestine, ear and throat trouble |
| 亡神 | loss from within; disputes, legal trouble | 三命: 將星 with 亡神 and good stars is read as a capable administrator |
| 孤辰 / 寡宿 | thin family ties; independence | old texts: 孤辰 for men, 寡宿 for women, traditionally read as a lonely marriage or widowhood |
| 紅鸞 / 天喜 | courtship, marriage, celebrations | most useful in timing: a 流年 branch equal to the natal 紅鸞 or 天喜 is a traditional marriage-window sign |
| 天德 / 月德貴人 | grace, protection, kindness; "逢凶化吉" | 陸: the most benign stars; often linked with religious or charitable leanings |
| 魁罡 | intelligence, decisiveness, strong will | needs strength (旺) to be good; dislikes 刑沖 and, for 庚辰/庚戌, 丙丁 財官 (林). 淵海 (p.286): more 魁罡 days in the chart and 身旺 luck are good, 財官 bring trouble; "臨事有斷" — decisive |
| 空亡 | what falls in it is weak or "empty" | relieves an unfavourable branch, weakens a favourable one; combinations and clashes modify it (陸); 陸 表8.5: 空亡 in three pillars is traditionally "反主大貴" |

## 4. Variants in the library

| Item | Engine | Variant |
|---|---|---|
| 天乙貴人 | 陸 表8.1 (庚 丑未, 辛 午寅); `--guiren rhyme` for the rhyme | **Correction**: the rhyme "甲戊兼牛羊，乙己鼠猴鄉，丙丁豬雞位，壬癸兔蛇藏，庚辛逢馬虎" *is* in the library — it is the 原文 of 淵海 論起玉堂天乙貴人 (p.76) and gives 庚 **and** 辛 午寅. The commentary (p.77) then derives the engine's table from 曹振圭 (協紀辨方): 陽貴 counts forward from 甲 at 未, 陰貴 backward from 甲 at 丑, 戊 follows 甲 — giving 庚 丑未, 辛 寅午. Some use only the day stem, some only the year stem, some both (淵海 p.77: day stem, checked in all branches; also year with day) |
| 天乙 day / night | not split by default; `--guiren split` (engine convention: 卯–申 時辰 = 晝) | the 陽貴 is the daytime 貴人, the 陰貴 the night-time one: 陽貴 甲未 乙申 丙酉 丁亥 戊未 己子 庚丑 辛寅 壬卯 癸巳; 陰貴 甲丑 乙子 丙亥 丁酉 戊丑 己申 庚未 辛午 壬巳 癸卯 (淵海 p.77). Day births use the day 貴人, night births the night one (淵海 日貴 p.283; 三命 ch.23 citing 壺中子). How to split day and night is itself disputed: 子後 / 午後, sunrise / sunset, or 三命's preference — 陽貴 after 冬至, 陰貴 after 夏至 |
| 文昌 | day stem and year stem | 陸's table is by day stem only |
| 羊刃 | yang stems only | 陸 表8.1 lists yin 刃 one step after 祿 (乙辰 丁未 己未 辛戌 癸丑) — the 原文 of 淵海 論羊刃 (p.112); 林 one step before (乙寅 …); 李峰: yin 刃 is rarely used |
| 紅豔煞 | 乙 → 午 (`--hongyan sanming` for 三命's table) | 林: 乙 → 申. 三命 (ch.28–29): 甲乙 午, 丙 寅, 丁 未, **戊 子**, 己 辰, 庚 戌, 辛 酉, **壬 巳**, 癸 申 (agrees with the engine on 乙 → 午, differs for 戊 and 壬) |
| 學堂 | not computed | 林: the day stem's 長生 branch. 淵海 (p.94): by the year's 納音 element — 金命 巳 (辛巳 best), 木命 亥 (己亥), 水命 申 (甲申), 土命 申 (戊申), 火命 寅 (丙寅); "主聰明、通達、登科" |
| 將星…亡神 | day branch and year branch | 陸's table uses the day branch; classical texts the year branch |
| 孤辰 / 寡宿 | from the year branch | 林: from the year *or* month branch, grouped by season (寅卯辰 → 孤巳 寡丑 …, same values) |
| 日貴 | not computed | 淵海 (p.283): 丁酉 丁亥 癸巳 癸卯 days; 三命 (ch.39) splits them: day births want 癸卯 / 丁亥, night births 癸巳 / 丁酉 |

## 5. Not computed (look up by hand if asked)
Present these as folklore attached to the chart; the traditional reading is given where the books state one.

| Name | Definition | Source |
|---|---|---|
| 飛刃 | the branch opposite the 羊刃: 甲 酉, 乙 戌, 丙 / 戊 子, 丁 / 己 丑, 庚 卯, 辛 辰, 壬 午, 癸 未 | 淵海 p.112 |
| 太極貴人 | by year stem: 甲乙 子午, 丙丁 卯酉, 戊己 辰戌丑未, 庚辛 寅亥, 壬癸 巳申 | 淵海 p.79 |
| 金輿 | 祿 + 2 branches: 甲 辰, 乙 巳, 丙 / 戊 未, 丁 / 己 申, 庚 戌, 辛 亥, 壬 丑, 癸 寅 | 淵海 p.96 |
| 暗祿 | the 六合 partner of the 祿: 甲 亥, 乙 戌, 丙 / 戊 申, 丁 / 己 未, 庚 巳, 辛 辰, 壬 寅, 癸 丑 (李峰: "依此而推，則世無賤命") | 淵海 p.100 |
| 夾祿 | both neighbours of the 祿 present: 甲 丑 + 卯, 乙 寅 + 辰 … | 淵海 p.100 |
| 拱祿 / 拱貴 | day and hour of the same stem whose branches flank the 祿 (丁巳–丁未 → 午, 己未–己巳, 戊辰–戊午 → 巳, 癸亥–癸丑 / 癸丑–癸亥 → 子) or the 天乙 branch (e.g. 甲寅–甲子, 壬辰–壬寅, 乙未–乙酉, 辛丑–辛卯); "填實則凶" — fails if the enclosed branch appears or is void. `--gongjia` lists such pairs (`virtualBranches`, with `labels`, `filled`, `void`) | 淵海 pp.97–100, 320–322; 培訓資料 pp.48–49 |
| 交祿 | two pillars each sitting on the other's 祿 (甲申 with 庚寅) | 淵海 pp.98–99 |
| 截路空亡 | by day stem, in the hour branch: 甲己 申酉, 乙庚 午未, 丙辛 辰巳, 丁壬 寅卯, 戊癸 子丑 ("以日取時") | 淵海 p.103 |
| 日貴 | 丁酉 丁亥 癸巳 癸卯 days (fear 刑沖, 空亡, 魁罡) | 淵海 p.283 |
| 日德 | 甲寅 戊辰 丙辰 庚辰 壬戌 days (kindness; fear 官 clash and 魁罡) — 李峰 calls it self-contradictory | 淵海 p.284 |
| 日刃 | 戊午 丙午 壬子 days (李峰: only 丙午, 壬子; 戊午 is an 印) | 淵海 p.285 |
| 金神 | 乙丑 己巳 癸酉 *hours*; wants fire to control it | 淵海 p.288 |
| 時墓 | the 財 or 官 store in the hour; wants 刑沖 to "open" it; "少年不發庫中人" (late bloomer) — see `fundamentals.md` §4 for the clash debate | 淵海 p.288 |
| 三奇 | 天上 甲戊庚, 地上 乙丙丁, 人中 壬癸辛 in order across the stems; day → month → year order (甲 day 戊 month 庚 year) = 貴, year → month → day = 富 | 陸 p.182; 淵海 p.80 |
| 八專 | 甲寅 乙卯 戊戌 己未 丁未 庚申 辛酉 癸丑, in day or hour; traditionally a 淫慾 煞 (day: an improper wife; hour: improper children) | 林 pp.95–96; 三命 ch.28 |
| 九醜 | 戊子 戊午 壬子 壬午 丁酉 丁卯 己酉 己卯 辛酉 辛卯, in day or hour; traditionally 妨害 — women "多產厄" (difficult births), men "不善終" | 林 pp.95–96 |
| 孤鸞 | 乙巳 丁巳 辛亥 戊申 甲寅 丙午 戊午 壬子 days; traditionally "男克妻，女克夫" | 三命 ch.28 |
| 陰陽差錯 | 丙子 丁丑 戊寅 辛卯 壬辰 癸巳 丙午 丁未 戊申 辛酉 壬戌 癸亥 days; traditionally poor relations with in-laws, little help from the spouse's family (heavier when repeated or on the day) | 三命 ch.28 |
| 四大空亡 | by 納音 of the 旬: 甲子 / 甲午 旬 lack water, 甲寅 / 甲申 旬 lack metal; 三命 (quoted): "主一生寒蹇" and early death; 李峰 rejects it with 顏回's chart | 淵海 p.105 |
| 十惡大敗 | 甲辰 乙巳 壬申 丙申 丁亥 庚辰 戊戌 癸亥 辛巳 + 乙丑 (this edition; most lists 己丑) — days whose 祿 falls in the 旬's 空亡; on the day pillar, "倉庫金銀化作塵" (wealth that does not stay) | 淵海 p.106 |
| 四廢 | spring 庚申, summer 壬子, autumn 甲寅, winter 丙午 (yin partners often added) | 淵海 p.107 |
| 天地轉殺 | spring 乙卯 / 辛卯, summer 丙午 / 戊午, autumn 辛酉 / 癸酉, winter 壬子 / 丙子 (李峰 rejects it with 韓信 and 李虎 charts) | 淵海 pp.108–109 |
| 天羅地網 | 戌亥 天羅 for 火命 (by 納音), 辰巳 地網 for 水 / 土命; 原文 also calls 辰 天羅, 戌 地網; traditionally obstruction, and with other 惡煞 in a weak chart early death (林); men fear 天羅, women 地網 — 林 (p.98): those who have it "多為變死，不得完天命", with further 惡煞 "輾死、縊死、溺死、刀傷亡". 三命 (ch.84 commentary): when the 用神 sits on them and the 歲運 coincide while hurting the day stem, "夭亡". Popularly a prison sign — 培訓資料 (p.126, 涵辰) denies that it or any 神煞 causes prison (`topics.md` §2) | 淵海 p.109; 林 p.96; 三命 |
| 喪門 / 吊客 / 官符 | annual 煞 from the year branch: 喪門 = +2, 吊客 = −2, 官符 = +5. Classical meaning: 喪門 / 吊客 with 歲運並臨 = mourning ("吊客喪門，歲運並臨方孝服", 三命 ch.115); 官符 = lawsuits (三命 §2.21: "多招刑獄，詞訟旁牽"; §7.2: lower back and leg trouble); 三命 §7.2 reads a parent's or spouse's grave illness from 孤辰, 寡宿, 喪門, 吊客 on the native's 命. 李峰 disproves them with 張作霖's rise (p.418) | 淵海 p.417; 三命 |
| 災煞 | the branch that clashes the 將星 of the 三合 group (申子辰 午, 寅午戌 子, 巳酉丑 卯, 亥卯未 酉); "主血光橫死" — by element: 水火 burning or drowning, 金木 weapons, 土 falls, and epidemics; with 官印 and good stars instead military authority | 三命 §3.17 (ch.27) |
| others | 天干桃花 (the stem's 沐浴), 進神, 懸針煞, 元辰 (大耗) | 林 |

**三命's death and mishap 煞 (§3.23 總論諸神煞, ch.28).** 三命 opens the section by calling the old list of 120 names
"穿鑿支離" and keeps these as "考驗有理"; its own §1 rule still applies (a 煞 harms only when strong and unrestrained).
Asked about one, give the definition, the book's reading and that rule.

| 煞 | Definition | 三命's reading |
|---|---|---|
| 自縊煞 | year branch → the paired branch: 戌↔巳, 辰↔亥, 寅↔未, 卯↔申, 午↔丑, 子↔酉 | with mutual 剋, a 墓 on the 天元, or 天中 / 官符 / 大耗 added: "定凶" — hanging (古歌: "一死懸梁") |
| 水溺煞 | 丙子, 癸未 or 癸丑 pillars carrying 咸池, 金刃 (金煞) or 羊刃 | with the 納音 attacking the native: "決不可免" — drowning |
| 掛劍煞 | 巳酉丑 (+申) complete, or 巳酉丑 repeated | with 官符, 元辰, 白虎, 金神 and 五行 hurting the 命: commits violence "或反為人所殺" |
| 天火煞 | 寅午戌 complete, 丙丁 in the stems, no water anywhere | fire disasters in years when fire is at its strongest; 萬民英's own chart (寅午戌, 癸 month, 戊午 luck → 戊癸 化火) suffered a fire in a 甲戌 year and month |
| 雷霆煞 | by birth month: months 1 / 7 → 子, 2 / 8 → 寅, 3 / 9 → 辰, 4 / 10 → 午, 5 / 11 → 申, 6 / 12 → 戌 | with 祿 or good stars: an exorcist, judge or saint; with 羊刃, 飛廉 etc.: death by lightning, tiger, epidemic, drowning or in prison |
| 天屠 / 天刑 / 日刑 / 流血 / 戟鋒 | hour or palace lookups (see the text) | maiming, punishment (日刑 in the 命宮: "主極刑"), abscesses, women's "產厄", exile |
| 病符 / 死符 | 病符 = the branch one behind the year branch (太歲後一辰); 死符 = its opposite | 病符: frequent illness (also as an annual year); 死符 in month, day or hour without 貴人: "凶惡短折" |
| 喪吊 (橫關煞) | 喪門 = native's branch +2, 吊客 = −2 | with 太歲 凶煞 on the luck: disaster; with a 羊刃 month: "不遭刑戮也傾危" |
| 返吟遇梟 (短壽煞) | 返吟 together with 偏印 | "傷妻子" |

Most of them are 納音 / year-branch lookups that the modern references (陸, 林, 李峰) do not use; 三命 itself reads
them after the 五行 picture. The engine does not compute them.

The named 外格 that use these ideas (拱祿格, 拱貴格, 夾丘, 飛天祿馬, 六乙鼠貴 …) and their classical verdicts belong
with the structures (`classical-patterns.md`), not here.

## 6. Sources

| Tag | Book | Local file |
|---|---|---|
| 陸 | 陸致極《八字命理學基礎教程》(PDF page = printed + 1) | `906157510-八字命理学基础教程-陆致极.pdf` |
| 林 | 林國雄《子平八字命理》神殺篇 (天羅地網 p.98, 華蓋 pp.106–107; PDF page = printed + 2) | `874058681-子平八字命理.pdf` |
| 培訓資料 | 《八字培訓資料》— course of the 李涵辰 "涵辰" school | `976145575-八字培训资料-命局-大运-流年作用关系.pdf` |
| 破繹 | 《破繹八字》 | `980065450-破繹八字.pdf` |
| 淵海, 李峰 | 《淵海子平》原文 with 李峰 注譯 (PDF page = printed + 32) | `852113884-渊海子平.pdf` |
| 子平真詮 | 沈孝瞻《子平真詮》with 子平易's commentary (PDF page = printed + 4) | `917233168-子平真诠-原文精解子平易.pdf` |
| 三命 | 萬民英《三命通會》(cited by 3000-character chunk "ch.N"; §2.21–2.23 合 / 咸池, §3.17 災煞 ch.27, §3.23 總論諸神煞 ch.28, §7.2 神煞 and illness, ch.84 天羅地網, ch.115) | `526909208-三命通会-精美排版.doc` |
