# Qi Men Dun Jia — Life (Birth-Time) Charts, 行年 and Yearly Charts

> **Use this file when** someone asks a 奇門 question about a whole life ("what am I suited for?", "what does my
> birth chart say?"), about the next few years, or about the year ahead for one person. It covers the classical
> 占人生貴賤 reading of a birth-time chart (陽盤, annotated by 張志春), the 陰盤 終生盤 of 李聖湘, year-by-year tracking,
> 行年, the personal yearly chart cast at the start of the year (年運局), and the natal "luck period" schemes, each
> with its school. Read §1 first: these are minority uses of 奇門, and every author who teaches them limits them.
> Question charts are in `method.md`; the communal 年家 board is `method.md` §19; for a full life reading, 八字
> (`bazi/`) and 紫微 (`ziwei-doushu/`) are the dedicated systems.

## Contents
1. Scope, limits and policy
2. Which chart for which question
3. Casting
4. Birth chart, 陽盤: 占人生貴賤 (張志春's reading); §4.7 family, health and lifespan lines
5. Birth chart, 陰盤: 終生盤 (李聖湘)
6. Life periods and 大運-type schemes, by school; §6.1 道家 大限關口 (danger ages)
7. Year by year on a birth chart (incl. illness and death dating)
8. "How will the next few years go?" without a birth time
9. The personal yearly chart (年運局)
10. Phrasing and policy checklist
11. Sources

---

## 1. Scope, limits and policy

- **奇門 is mainly a question-and-timing art.** Life reading is a side use. 張志春 says a birth chart "can show a lot
  but its limits are large; students must not exaggerate it". He gives twins as the proof: same chart, different
  temperaments, partners and lives (開悟 p.391). He also says the classical verse is one-sided and absolute and
  "can only be consulted, not followed rigidly" (神奇之門 p.398). He claims only that 奇門 is quicker and more direct
  than 四柱, not that it replaces it.
- **What it is for**, in 張's framing (神奇之門 p.395–396): seeing innate strengths and the kind of opportunities
  that suit a person, "to develop strengths and avoid weaknesses" through their own effort. Read it as **tendencies,
  aptitudes and favourable conditions**, never as fixed fate.
- **Grave lines are included, with attribution** (skill reading policy, `../../SKILL.md`). The classical verse and
  its commentaries read a parent's early death, childlessness, a spouse's illness or death, poverty, and danger ages;
  the books also count lifespans. They are in §4.7 (verse lines), §5 (李聖湘 童子命), §6.1 (道家 大限關口), §7
  (dating illness and death year by year), §8 (秘笈 占人年命吉凶) and `topics.md` §4.7 (占壽, 占人壽夭). Give them
  with book and rule, at the book's confidence, alongside 張's own limits above and his drowning case (§4.7), and end
  with the reference-only reminder (plus "see a doctor" for health).
- **Grades are the verse's, not a judgement of worth.** Quote the verse's grades (「極賤極貧」, 「下等平人」) as its
  verdict on fortune and say so; modernise the occupations and never present one kind of life as worth less.

## 2. Which chart for which question

| Question | Chart | Anchor | Source |
|---|---|---|---|
| Innate aptitudes, long-run themes | **birth-time chart** (終身局 / 終生盤), cast for the birth moment | 日干 (+ 年命) | 經典版 卷二十一 p.78 「取本命年月日時演布」; 張志春 神奇之門 p.396; 法竅 占終身 p.120; 李聖湘 p.308 |
| Recent luck, the next few years (no birth time needed) | **asking-time chart**, as for any question | 日干 + 年命, 時干/值使 for affairs; also the asker's seat palace | 張志春 神奇之門 p.396; 開悟 p.366–368; 經典版 占人年命吉凶 p.40 |
| One person's year ahead | **年運局**: a 時家 chart cast at the start of the year | 日干 | 張志春 開悟 p.380–384; 道家陰盤 p.153 |
| A year's general climate and good directions (same for everyone) | **年家** board (`--scope year`) | year pillar, 年命 palace | `method.md` §19 |
| Year-by-year on a known life | the birth chart, re-read each year | year stem + year branch | 張志春 開悟 p.391–401 |

If the user wants a full life reading and has a birth time, say plainly that 八字/紫微 are the main tools for that
and offer them. Use 奇門 as a second view or when the user specifically asks for it.

## 3. Casting

- **Birth chart:** run `cn qimen --date <birth date> --time <birth time> --tz <birth-place zone>`. The default is
  轉盤 + 拆補 時家; 張志春 explicitly prefers 拆補 to the verse's 超神接氣 (開悟 p.159). For the 陰盤 終生盤 add
  `--system yin` (李聖湘). Pass `--lon` for the birth place and report any `timeChecks` warning. If the birth hour
  straddles a 時辰 boundary, the chart (and so the reading) changes; read both or say it is uncertain.
- **Unknown birth time:** do not guess a birth chart. Use the asking-time route (§8).
- **年命:** the birth-year stem on the 天盤 (甲 years → their 旬首儀, but keep the branch for 刑/墓, `method.md`
  §3.3). **行年:** the age-advancing 干支 (`method.md` §3.3 table: 全書 「男順寅，女逆申，皆起五虎」, or 張's
  by-旬 variant). `cn qimen … --birth-year Y --sex m|f` locates the 本命 and both 行年 on the board (`nianMing`; the
  虛歲 is counted from the chart's 立春 year). The engine computes no life periods (大運 etc.); derive those by hand.
- **Year chart:** see §9 for the moment to cast.

## 4. Birth chart, 陽盤: 占人生貴賤 (張志春's reading)

The classical text is 占人生貴賤 (秘笈 p.36; 經典版 卷九 p.36–37). 張志春 quotes it in full in 神奇之門 p.396–398 and
annotates it passage by passage in 開悟之門 ch.5 (p.159–180). The steps below follow that order.

### 4.1 Roles
| Symbol | Family | Society (張志春) |
|---|---|---|
| 年干 | parents: 年干 = father, its 合干 = mother; 乾 / 坤 palaces as a second view | top leadership, institutions |
| 值符 / 值使 | — | direct superior / their deputy |
| 月干 | siblings | colleagues, peers, competitors |
| 日干 | **self** | self |
| 時干 | children | subordinates, the public |
| 乙 / 丁 (for a man) | wife / another partner | |
| 庚 / 丙 (for a woman) | husband / another partner | |
| 日干's 合干 | spouse (either sex; use for same-sex couples instead of the 乙/庚 scheme) | |

- **Layers** (神奇之門 p.396): 九星 = 天時 (timing, climate), 八門 = 人事 (conduct, career), 九宮 = 地理 (place,
  footing), 八神 = natural or hidden forces. Grade each by month and palace 旺衰 (`method.md` §5), then by 格 and
  生克 with the 日干 palace.
- **Three life stages** (法竅 占終身 p.120): the governing **star** shows youth, the **gate** the middle years and
  the **palace** later life; the star weighs most. Read the three by their strength.
- 「旺相得奇，且富且貴」: the deciding question is whether the 日干 and its key symbols are strong and well supported.
  張 reads this as 三奇 together with good stars, gates, deities and 格 (開悟 p.161). Weak and unsupported means a
  harder road, not a lesser person.

### 4.2 First check: 孤虛 and 旺衰 (「未布局先看孤虛旺相」)
- **孤** = the 日干 (or another 用神) sits in the void palace. **虛** = it sits in the palace opposite the void.
- Then 旺衰 twice: by 十二長生 at the palace, and by the month (開悟 p.161). Then the 天時 / 地利 / 人和 / 神助 of the
  日干 palace (`method.md` §4).
- Tendencies (開悟 p.164), phrased gently:
  - 日干 孤 + 時干 虛 → 「少年無依」, no support in childhood.
  - 時干 孤 + 日干 虛 → 「老後鰥獨」, alone in old age without care from children.
  - 年命 palace 冲克ed by the 生門, 日干 or 時干 palace → 「乞食道路」, rootless and drifting, at worst begging.
  - 日干 in its 墓/絕 → 「難釋愁眉」, a life of worry and frustration.

### 4.3 生門: livelihood, property and roots
生門 is property, livelihood and also one's birthplace and family base; it is best strong and with a 奇
(開悟 p.163–164). The verse decides inside versus outside by the 內外盤 (`method.md` §10):
| 日干 | 生門 | Tendency |
|---|---|---|
| inner | outer | prospers after moving away |
| outer | inner | does not stay with the family base |
| inner | inner | comfortable near home, supported by family |
| outer | outer | builds a life far from where they started |

- 生門 with 庚 冲克ing the 日干 palace → leaves home to make a living.
- 日干 冲克ing the 生門 + 庚 palace → lets go of inherited property.

### 4.4 Vocation and temperament
Read with the 日干: the star or gate in the 日干 palace, or the one that strongly generates it (開悟 p.165–172; 秘笈
verse). **Strong** means 旺相, with 奇 or a good 格 (合局). **Weak** means 死囚墓絕 or 失局. The verse also has a
middle grade, 「稍有氣」, which 張 glosses as 休, 衰, 病, 胎 or 養.

**By gate**
| Gate (+ condition) | Strong / 合局 | Modern reading |
|---|---|---|
| 開 + 奇 | civil office | administration, management, public posts |
| 傷 得令 | military | armed forces, police, competitive sport |
| 生 + 奇 | wealth | business, property |
| 景 合局 | letters | culture, media, science (張) |
| 驚 入式 | debaters | diplomat, lawyer, teacher, singer (張) |
| 休 + 奇 | protocol chief | hospitality, office management |
| 杜 得地 | security | security, police, confidential or technical work |
| 死 + 奇 | justice | courts, enforcement, corrections |

**By star**
| Star | Strong | Weak (the verse's "lower" version, modernised) |
|---|---|---|
| 天輔 | scholarship, education | modest scholar, artist, monastic life |
| 天冲 | leadership in military or sport | driving, transport, travel trades |
| 天禽 (centre) | top leadership | — |
| 天英 | statesman, prominent figure | rash or impatient temperament |
| 天柱 | censor; today oversight, inspection, law, debate (張) | performer, entertainer |
| 天心 | medicine, a leader in it | itinerant healer or diviner |
| 天任 | agriculture, land administration | farm work |
| 天芮 | forceful, domineering when strong | menial work |
| 天蓬 | a rebel when strong (「叛君之賊」) | soldier or thief (「軍卒賊人」, verse) |

The verse pairs each gate with a star of the same element: 開/心 金 · 休/蓬 水 · 生/任 土 · 傷/冲 木 · 杜/輔 木 ·
景/英 火 · 死/芮 土 · 驚/柱 金.
- If they are 稍有氣 (some strength), a skilled or professional version: 開/心 → doctor or diviner, 休/蓬 → clerk or
  NCO, 傷/冲 → squad leader, 杜/輔 → modest scholar, 景/英 → commanding presence, 死/芮 → head of a clan, 驚/柱 →
  adviser or teacher.
- If they are 死囚, a manual or junior version.

Translate all of this into fields and working styles. The verse's verdict 「合局者豪富豪貴，失局者下等平人」 is about
fortune, not worth; say "conditions are more / less favourable".

### 4.5 Formations on the 日干 palace (開悟 p.172–176; 秘笈 verse)
| On the 日干 | Classical reading → modern tendency |
|---|---|
| 青龍返首 (戊+丙) | top of the class → stands out in study and exams |
| 飛鳥跌穴 (丙+戊) | wealth and fame |
| 青龍轉光 (丁+戊) / 戊+丁 | local office / prosperity and honour |
| 虎猖狂 (辛+乙) | rough, aggressive temperament |
| 龍逃走 (乙+辛) | timid; fortunes turn on the spouse |
| 雀投江 (丁+癸) | clerk, scribe; 張: today legal or mediation work |
| 蛇夭矯 (癸+丁) | spiteful streak, to watch in oneself |
| 白入熒 (庚+丙) | poor first, better later |
| 熒入白 (丙+庚) | holdings decline if passive |
| 庚+戊 / 戊+庚 | many ups and downs; better away from home |
| 大格 (庚+癸) | wanders widely |
| 小格 (庚+壬) | temporary shortage of money |
| 辛 (天獄) / 壬 (地牢) on the 日干 | frustrated, held back |
| 癸 | high palace → 華蓋, distinguished; low → 天網, isolated |

- Partnership lines for a man: 乙 above → harmony with the wife; 丁 over 乙 → favours another partner. Mention only
  if asked, and as a tendency.
- 「諸格忌落空亡」: a void weakens every 格, good or bad. 反吟 and 伏吟 count as unfavourable in a life chart.

### 4.6 Worked outline (張志春 開悟 p.391–393, a published public figure)
The chart is 吕玉蘭 (b. 1940-02-06 子時): 陽遁8局, 甲子時 天顯時, so the 伏吟 is "not bad".
- 日干 己 in 離9 under 天英 (相) and 景門, 臨官, with 六合: all four conditions met, so "合局".
- 生門 is inner (艮8) and the 日干 outer (離9): she left her birthplace to develop; the 日干 palace generates the 生門,
  so she would not lack means.
- 開門 is void in 乾6 but 克ed by the strong 日干 palace: career rises when the void is filled.
- 休門 (family) in 坎1 冲克s the 日干 palace with 庚: late marriage.

The year-by-year check is in §7. 張 also reads her health (§4.7: 天芮 + 死門/白虎 → serious once ill) and dates her
strokes and death (§7).

### 4.7 Family, health and lifespan lines of the verse
The verse and 張's commentary contain these lines; report them with their source when asked, at the strength the text
gives, with 張's caveat that the old lines are "one-sided and absolute … to be consulted, not followed rigidly"
(神奇之門 p.398).
| Line (秘笈 verse, as in 神奇之門 pp.396–398) | 張志春's gloss (開悟) |
|---|---|
| 「太白入乾坤，父母早年淪沒」 | 庚 in 乾 → the father died early; in 坤 → the mother died young; 天盤 or 地盤 both count, 天盤 more reliable (p.162). A case: 「庚落坤宮母早亡」 + 「值符逢空，年命不保」 → the mother died before the father (p.387) |
| 「若臨兄弟宮位，手足竟是仇敵」 | 庚 in the 月干's palace → estranged siblings, even like enemies (p.162) |
| 「日奇被刑，莊生嗟嘆」 | 乙+庚 or 庚+乙 in one palace (乙 = the wife): the wife often ill, at worst dies early (p.162) |
| 「時干逢之，鄧通無兒」 | 庚 over the 時干 or the 時干 over 庚: no heirs, especially no son, however rich (p.162) |
| 「日值孤，時值虛，少年無依；時落孤，日落虛，老後鰥獨」 | 日干 void + 時干 opposite the void → no support in childhood; the reverse → alone in old age, no care from children (p.164) |
| 「命被冲克，乞食道路」 | the 年命 palace 冲克ed by the 生門, 日干 or 時干 palace → rootless, drifting, "may even beg on the road" (p.164) |
| 「日臨墓絕，難釋愁眉」 | the 日干 in its 墓/絕 → a life of frustration and worry (p.164) |
| 「旺相得奇，且富且貴；死囚墓絕，極賤極貧」 | strong 用神 with 奇/吉 → rich and honoured; 死囚墓絕 with 凶 symbols → "extremely base and poor" (p.161) |
| 「太白逢星，妻室常病」 | 庚+乙 / 乙+庚 → the wife often ill (p.174) |
| 「星逢太白，帷薄醜聲」 | 丁+庚 / 庚+丁 → an affair, a scandal at home (p.174) |
| 「乙奇入墓，妻不生子」; 「且忌玉女守門，妻隨人行」 | 乙 in its tomb → the wife bears no son; 玉女守門 → the wife leaves with another (verse, 神奇之門 p.398) |
| 「朱雀投江…失時者目盲耳聾，乘氣者火焚傷身」 | 丁+癸 weak → eye trouble; 癸+丁 weak → deafness; either very strong → injury by fire or flood (p.173) |
| 「青龍逃走，懦弱之人，更主因妻成敗，而且駝背駝身」 | 乙+辛 for a man → fortunes turn on the wife; "a hunched back" from never standing up for himself (p.173) |
| 「天芮…失天時，牧隸庸工」; 「蓬星…失地利，軍卒賊人」; 「若臨墓絕之地，無告窮民」 | weak 天芮 → menial labour; weak 天蓬 → soldier or thief; any 格 in 墓絕 → the destitute (verse p.397–398) |

Further rules from 張's birth-chart cases (開悟):
- 死門, 驚門 and 傷門 palaces none 克ing the 日干 palace → no major injury, disaster or lawsuit in life (p.393; again p.397).
- 天芮 with 辛/丁 (heart, lungs; vessels when outer) together with 死門 and 白虎 → "once ill, likely serious" (p.393).
- The 時干 (children) palace with 天芮 and 死門 → some children "die along the way" (p.397); the number of children
  from the symbols in the 時干 palace, fewer if 時干 sits with 死門 or a tomb ("a miscarriage", p.388).
- Spouse: 庚 (husband) void, 辛 with 死門 + 天芮, 庚+辛 → "hard to grow old together — parted in life or by death"
  (p.386–387).

**張's own counter-example** (神奇之門 pp.407–409, 實例四 驗測早夭女命): a girl's birth chart showed 年命 with 死門 and
白虎 and a water-dominated 11th year; she drowned at eleven. 張 concludes that bad signs in a birth chart are "only a
possibility" — many people share the chart and not all drowned; care or a helper can avert it, just as good signs
need effort. Quote this whenever a birth-chart line predicts death or loss.

## 5. Birth chart, 陰盤: 終生盤 (李聖湘 pp.308–310)

李聖湘 casts the birth moment on the 陰盤 board (`--system yin`) and treats it as a person's lifelong "field". He
also reads it like a question chart, with 四害, shared symbols and 隱干 (`method.md` §16.1).

| Palace | Shows |
|---|---|
| 日干 palace | the person in detail |
| 年命 palace | overall fortune; the entry point when something goes wrong |
| 值符 palace | career overall |
| 六合 palace | love life overall, recurring relationship issues |
| 天芮 palace | lifelong health overall (disease images: `topics.md` §4.3) |
| 馬星 palace | the current state, why they came |
| void / 擊刑 / 門迫 palaces | weak points, recurring mistakes |
| void palace **without** 擊刑/門迫 | hobbies, talents, what they love |

- **A strong chart** is not judged by counting 四害. What matters is that the 時干, 值符 and 馬星 palaces generate or
  support the 日干 or 年命 palace. If those palaces 克 them, the chart is harder.
- **Wealth:** the 開門 and 生門 palaces support the 日干 or 年命 palace.
- **Choosing study or career:** start from whichever of the 日干 and 年命 palaces is stronger. If both are weak,
  start from the strongest palace in the chart.
- **Problems:** start from whichever of the two palaces carries 四害, and work on the worst 害 first (門迫 > 擊刑).
- **The worst pattern** (p.308): 庚 or 白虎 in 艮 with 四害, or 艮 holding 庚/白虎/值符/馬星 or the 平台宮 with 四害 →
  "a life of upheavals and major events, or has been through life and death" (經歷過生死).
- **童子命** (a folk notion of a "child-deity's fate", p.308): any of the 四綱 (年/月/日/時干) with 庚 or 白虎 in 艮
  under 擊刑 or 門迫; or 庚, 白虎 or 開門 in 坤 with 四害 (隱干 not counted). The book gives no further reading here.
  李聖湘's remedies (拆宮 etc.) are traditional practice only.

## 6. Life periods and 大運-type schemes, by school

None of these is standard. State the school, and don't combine them.

| Scheme | Rule | Source | Notes |
|---|---|---|---|
| Three stages | star → youth, gate → middle years, palace → later life (star weighs most) | 法竅 占終身 p.120 | simplest; classical |
| Year-by-year | each calendar year's stem and branch read against the birth chart (§7) | 張志春 開悟 p.391–401 | the most worked-out method in the library |
| 行年 | the age-advancing 干支 (`method.md` §3.3) read with the 年命 on a chart | 全書 p.21–22; 張志春 開悟 p.115 (method 2) | 張 calls it optional. 秘笈's 掌中金 verse (p.87) also starts 甲子 from the 本命 palace and reads 「命與行年隨宮斷」, but gives no workable rule |
| 陰盤 palace periods | the first period is the **地盤** palace of the 儀 of the birth year's 旬 (丙辰 → 甲寅旬 → 地盤 癸), then the 地盤 戊, 己, 庚, 辛, 壬 palaces in turn. 坎/震/離/兌 last 9 years each, 艮/巽/坤/乾 18 years each | 李聖湘 p.309 | ⚠ underspecified: no rule if a 儀 sits in 中5, and the book's own case instead reads an 八字-style 大運 pillar (乙卯: first 5 years at 乙's palace, last 5 at 卯's). Flag it if used |

For decade luck periods proper, use 八字 大運 (`bazi/`) or 紫微 大限 (`ziwei-doushu/`).

### 6.1 道家陰盤: 大限關口 — danger ages (pp.185–188)
- **Rule as printed** (p.187): note the palace of the birth-year animal (屬相宮); count from it **both forward and
  backward**, five years per stem/step; the 關口 ages fall where the count reaches the **白虎** palace and the palace
  opposite 白虎. "Give a range, not a specific year." Examples: born a 雞 year → 兌, 白虎 in 艮 → 關口 at 30–40 (p.188);
  born an 牛 year → 艮, 白虎's opposite is 坤 → 45–60, matched to a television host's death from lymphoma at 48
  (p.187). "Of the two (forward and backward) one can pass only one 關口; get through the first and the other is very
  hard" (p.188).
- **The 死門 stem** (same chapter, p.186): the stem on 死門 read as a 十神 of the 日干 points to the illness (case: a 庚
  day with 丙 on 死門 = 七殺 attacking 金 → lung disease). 道家's 生命短板 section (pp.189–190) then gives palace and
  stem organ tables. Its remedies are the 天官賜福 charm and the 北斗延壽陣 (`topics.md` §11.3).
- ⚠ Underspecified: the book does not say how to step through 中5, which plate's 白虎, or how 「一个干五岁」 maps to
  palaces; its worked charts are images and its cases are celebrities matched after the fact. Say so, give the
  range only, and cite the book.

## 7. Year by year on a birth chart (張志春 開悟 p.391–401)

For each year:
1. Locate the year **stem** on the 天盤 (甲 → its 旬首儀) and the palace of the year **branch** (corner palaces:
   `method.md` §7.1).
2. **Favourable signs:**
   - a good gate, a 奇 or the 值符 at either place;
   - the year branch clashing or filling the 開門 palace;
   - the year branch being, or clashing, the 馬星;
   - the 日干's own stem year, or a year whose branch is the 日干's 長生/帝旺.
3. **Harder signs:** 庚 冲克ing the 日干 palace; 死門 or 白虎 at the year's places (吕玉蘭: criticism, removal from
   office). 張 also dates illness and death this way:
   - the year 庚 冲克s the 日干 palace while the branch is the 日干's own strong branch → her first stroke (1990, 開悟
     p.395); the year stem forming 天網四張 (癸+癸) on 杜門, the branch on 驚門/玄武, the year 天克地冲 with the day
     pillar → the year she died (1993, p.395);
   - a year stem landing on the 天芮 + 死門 palace → a major illness that year; the year stem on 生門 + 白虎 with a 悖格
     and the branch on 杜門 + 九地 → the year of death (毛澤東 chart, pp.398–399).
   - Spouse's death: the palace of the spouse's symbol with 死門 + 天芮 dates it by that palace's branches (乾 → 戌/亥
     years); 張 first missed by a year because a branch straddles two palaces by 節氣 (pp.386–387; `method.md` §12.6).
4. **Dating by the void:** a void palace becomes active in its branch years (開門 void in 乾 → career moves in 戌/亥
   years). Widen corner palaces to the neighbouring branch (`method.md` §12.6, 張's one-year miss).
- **Example** (吕玉蘭, §4.6):
  - 乙未 1955: 乙奇, and 未 clashes the 馬星/生門/值符 palace → first post at sixteen.
  - 戊戌 1958: 戊 with 生門 and 值符, 戌 fills the void 開門 → promotion.
  - 辛丑/壬寅 1961–62: the stems on 死門/白虎 and 傷門/螣蛇 → criticism; but 丑/寅 sit on 生門 + 值符 in 艮 → position kept.
  - 丙午 1966: 丙 with 開門, and 午 is 己's strong branch → top honours.
  張 shows the method this way on several public figures. Keep the technique and leave out the political commentary.
- **年命 against the 太歲** (開悟 p.366–368, the student 石建國's route): if the 年命 palace 克s or clashes the palace
  of a year's branch, that year is hard. 張 says the usual 日干/時干/值使 reading reaches the same result by another
  path. The same case compares children's 年命 palaces with each parent's to see who they stay close to. Treat that
  as a family-dynamics hint at most.

## 8. "How will the next few years go?" without a birth time

Use an ordinary asking-time chart (神奇之門 p.396: 日干 = the person, plus the 年命 palace and, optionally, the seat
palace).

**張志春's standard route**, from his correction of a student (開悟 p.368):
1. Global layer: 八門伏吟 → stagnation, losses.
2. 日干 palace → the person (its 格, gate and deity).
3. 時干 and 值使 palaces → affairs and business.
4. Topic 用神 → for example 六合 with a void → strain in the marriage, dated to the years that clash or fill the void.
5. The count: the 值使 palace's 先天 number (離 = 3) → "about three difficult years".

**Classical seed** (經典版 占人年命吉凶 p.40; 秘笈 p.39): combine the palace of the direction the person came from with
their 年命 palace. Both with good 格 and strong → a good period, even a windfall; in a 地盤 tomb → dull, confused; void
→ nothing succeeds. The **gate** on the 年命 decides the kind of year: **死門 → death; 傷門 → illness**; 驚門 → quarrels
and lawsuits; 景門 → bloodshed or fire; 杜門 → worry; 開門 → meeting the powerful; 休門 → an audience; 生門 → money and
joy. Generally a 奇門 is 吉; a 凶門 克ing the 年命 → 凶, not 克ing → slightly 凶.

Give a window and the rule (`method.md` §12.7). Never say that a bad patch is fixed.

## 9. The personal yearly chart (年運局)

- **When to cast:** at the start of the year.
  - 張志春's student 王瑞民 cast 1996-02-04 10:00. That was 立春 day but before the 節 moment, so the pillars still
    read 乙亥年 己丑月. He cast 1997 on 1 February (開悟 p.379–383).
  - 道家陰盤 (p.153): on the morning of 立春, or at any time before the 15th of the first lunar month, as the year's
    first chart.
  - The default is to cast at the 立春 moment, so that the year pillar is the new year. State the moment you used,
    and that schools differ.
- **Reading** (開悟 p.380–383):
  - **Keynote:** the 日干 palace. 王瑞民 calls it "the most important". 日干 on 死門 → a contentious year, and
    「占年運日干臨死門防孝服」 — guard against a death in the family (開悟 p.383).
  - **Domains:** 開門 = work; 生門 = money and housing; 休門 / 六合 = family and marriage; 乙/庚 = the couple; 天芮 =
    health. Parents: 乾 = father, the 年干 = a parent.
  - **王瑞民's 1997 chart** (開悟 pp.382–383): for himself, 天芮 in a void 乾 → "no illness to speak of"; for his
    father, the same void 乾 (father) with 天芮, and the 年干 丙 (parent) with 傷門, 門迫 and 白虎, 景門 克ing its palace
    → "very unfavourable for the father; brain-vessel illness". The father died in the month of the 太歲 丙's palace
    (坤, 丁未月), on the day that filled the void 乾 — 「占病年命空了就危險」 (his father's 年命 癸 also sat in 乾).
  - **Where trouble comes from:** the palace that 克s the 日干 palace.
  - **Months:** read through the palace of each month's branch. Events cluster when a void is filled or a palace is
    clashed (王瑞民's 1997 events fell in the months that filled the void 乾).
  - **陰盤 practice** (道家): read each month's palace for 四害, and treat months flagged in advance. Remedies are
    traditional practice only.
- **What it is for** (張志春 開悟 p.384): a **self-check and learning tool**. Read the year's chart, then compare it
  with what actually happens. Don't sell it as a forecast service. 王瑞民's own example shows that a chart flags
  areas (health, work, home) without fixing their size.
- **Not the 年家 board:** 年家 (`--scope year`) is one board for everyone that year. The 年運局 is a 時家 chart read
  for one person through their 日干.

## 10. Phrasing and policy checklist

- Open with the limits (§1) whenever you read a birth or year chart. Recommend 八字/紫微 for depth.
- Name the school and the scheme (陽盤 verse / 陰盤 終生盤 / 道家 大限關口 / 行年 / palace periods) in every claim.
- Questions about death, lifespan, serious illness, infertility, a parent's or spouse's death, prison or children's
  fate: answer from the rules in §4.7, §5, §6.1, §7–9 and `topics.md` §4.7, quoting the line and its source at the
  text's own strength ("the verse reads 庚 in 乾 as 'the father died early'"). Add 張's caveats where they apply —
  the lines are one-sided (神奇之門 p.398), twins share a chart (開悟 p.391), a bad sign is a possibility that care
  can avert (the drowning case, §4.7) — and end with the reference-only reminder, plus "see a doctor" for health.
- Don't harden a range into a date the book doesn't give (道家: "a range, not a year"); give the window and the rule
  (`method.md` §12.7).
- Reading someone else's birth chart for health, lifespan or fidelity needs their consent (`topics.md` §16).
- Occupation and "wealth" grades are the verse's verdict on fortune, not on a person's worth. Modernise old jobs.
- Remedies (化解, 拆宮, 布局, 延壽陣) are cultural practice: describe when asked, never as a fix and never as something
  to buy.

## 11. Sources

| Tag | Book | Local file (`.cache/text-cn/qimen/`, paged; p.N = PDF page) |
|---|---|---|
| 張志春 神奇之門 | 張志春《神奇之門》(c. 1998–99), ch.16 人生機遇預測 p.395–398 (verse p.396–398); 早夭女命 case p.407–409; accuracy p.427–430 (PDF = printed + 11) | 张志春-神奇之门.txt |
| 張志春 開悟 | 張志春《開悟之門》(c. 2003): 年命/行年 p.115; ch.5 人生命運古文詳解 p.159–180 (太白入乾坤 etc. p.161–164, 172–174); 年運 cases p.366–393 (王瑞民 1997 p.382–383; 蘇女士 p.385–388); 吕玉蘭 p.391–395; 毛澤東 p.395–399 (PDF = printed + 28) | 张志春-开悟之门.txt |
| 秘笈 | 奇門遁甲秘笈大全: 占人生貴賤 p.36; 占人年命吉凶 + 占人壽夭 p.39; 掌中金 p.87 | 奇门遁甲秘笈大全.txt |
| 經典版 | 奇門遁甲（經典版）: 卷九 占人生貴賤 p.36–37; 卷十 占人年命吉凶 + 占人壽夭 p.40; 卷二十一 作用妙法 p.77–78 | 奇门遁甲（经典版）.txt |
| 全書 | 奇門遁甲全書, 遁甲神機賦 (本命行年) p.21–22 | 奇门遁甲全书.txt |
| 法竅 | 錫孟樨《奇門法竅》, 占終身 p.120 | 奇门法窍-飞盘奇门要诀秘法.txt |
| 李聖湘 | 李聖湘《陰盤道法奇門》 ch.37 終生盤 p.308–310 (worst pattern, 童子命 p.308) | 李圣湘阴盘道法奇门.txt |
| 道家陰盤 | 子辰《道家陰盤奇門遁甲理論與化解應用》 流年盤 p.153; ch.34 奇門終身局: 大限關口 pp.185–188, 死門 stem p.186, 延壽陣 + 生命短板 pp.189–190 (PDF ≈ printed + 6) | 道家阴盘奇门遁甲理论与化解应用.txt |
