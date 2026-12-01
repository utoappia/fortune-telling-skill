# 十神 (ten gods), their handling, 六親 and positions

Use this file when you name the ten gods in a chart, describe character, decide how a strong or awkward god is
handled (官殺 mixed, 傷官 meeting 官, 刃, 梟 and 食), or read relatives (六親) by star and palace. Strength and
the choice of 用神 are in `strength-and-useful-god.md`; how luck activates the gods is in `luck-cycles.md`.

Contents: 1 Derivation · 2 Character (day master, keynotes, elements, stems vs branches) · 3 Handling each god
(classical configurations) · 4 六親 stars · 5 六親 palaces · 6 Social roles and careers · 7 Positions and life
periods · 8 Counting in the engine · Sources

## 1. Derivation
Everything is measured from the day stem (日主, "me"):

| Relation to me | Same polarity | Opposite polarity | Group |
|---|---|---|---|
| Same element (同我) | 比肩 | 劫財 | 比劫 |
| I generate (我生) | 食神 | 傷官 | 食傷 |
| I control (我剋) | 偏財 | 正財 | 財 |
| Controls me (剋我) | 七殺 (偏官) | 正官 | 官殺 |
| Generates me (生我) | 偏印 (梟) | 正印 | 印 |

Cycle among the groups (林): 財 → 官殺 → 印 → 比劫 → 食傷 → 財 (each generates the next); 財剋印, 印剋食傷, 食傷剋官殺,
官殺剋比劫, 比劫剋財. Excluding 比肩/劫財 leaves "six gods" — hence the idiom 六神無主.

Engine table (`pillars[].tenGod`, `hiddenStems[].tenGod`):

| 日主 \ stem | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 |
|---|---|---|---|---|---|---|---|---|---|---|
| **甲** | 比肩 | 劫財 | 食神 | 傷官 | 偏財 | 正財 | 七殺 | 正官 | 偏印 | 正印 |
| **乙** | 劫財 | 比肩 | 傷官 | 食神 | 正財 | 偏財 | 正官 | 七殺 | 正印 | 偏印 |
| **丙** | 偏印 | 正印 | 比肩 | 劫財 | 食神 | 傷官 | 偏財 | 正財 | 七殺 | 正官 |
| **丁** | 正印 | 偏印 | 劫財 | 比肩 | 傷官 | 食神 | 正財 | 偏財 | 正官 | 七殺 |
| **戊** | 七殺 | 正官 | 偏印 | 正印 | 比肩 | 劫財 | 食神 | 傷官 | 偏財 | 正財 |
| **己** | 正官 | 七殺 | 正印 | 偏印 | 劫財 | 比肩 | 傷官 | 食神 | 正財 | 偏財 |
| **庚** | 偏財 | 正財 | 七殺 | 正官 | 偏印 | 正印 | 比肩 | 劫財 | 食神 | 傷官 |
| **辛** | 正財 | 偏財 | 正官 | 七殺 | 正印 | 偏印 | 劫財 | 比肩 | 傷官 | 食神 |
| **壬** | 食神 | 傷官 | 偏財 | 正財 | 七殺 | 正官 | 偏印 | 正印 | 比肩 | 劫財 |
| **癸** | 傷官 | 食神 | 正財 | 偏財 | 正官 | 七殺 | 正印 | 偏印 | 劫財 | 比肩 |

A branch's ten god is usually read from its 本氣 (`branchTenGod` in luck/annual output); its 中氣/餘氣 add weaker
shades. A ten god counts most when it shows in a stem (透干) *and* is rooted in a branch (通根). Visible stems are
also easier to remove or combine than gods hidden in the month branch (三命 官煞去留: "天干透者易去, 月支所藏者難去").

## 2. Character

### 2.1 The day master itself (陸 pp.270–271)
A first sketch from the day stem, before any ten god:

| 日主 | Tendency |
|---|---|
| 甲 | upright, forward-moving, kind; a natural leader; can be slow to adapt |
| 乙 | sensitive, aesthetic, outwardly modest and adaptable, inwardly possessive |
| 丙 | lively, generous, open, impatient; may lack staying power |
| 丁 | gentle, perceptive, sympathetic, self-sacrificing; courteous but wary |
| 戊 | steady, honest, values reputation; can be stolid |
| 己 | careful, versatile, many-sided ("雙重性格"), flexible; shrewd |
| 庚 | capable, hard, chivalrous, competitive, likes the limelight |
| 辛 | refined, sentimental, values face; can lack drive |
| 壬 | outgoing, optimistic, seizes chances; clever but wilful |
| 癸 | calm, gentle, imaginative, principled; patient under adversity |

### 2.2 Ten-god keynotes (林, with 陸 pp.271–275)
Each god has a constructive and a difficult side; which shows depends on whether the god is favourable (喜用) and in
balance. Use them as tendencies.

| God | Constructive | Difficult |
|---|---|---|
| 正印 | kind, tolerant, steady; values learning, reputation, principle; protective | dependent, passive, idealistic; keeps up appearances |
| 偏印 (梟) | original, perceptive, alert, keeps confidences; suited to research, art, investigation, unusual fields | moody, secretive, fickle; starts much, finishes little; solitary |
| 正官 | upright, responsible, law-abiding, self-disciplined; leadership by example | rigid, over-cautious, hesitant at the decisive moment |
| 七殺 | bold, decisive, persevering under pressure; protects the weak; pioneering | domineering, rash, suspicious, vengeful when uncontrolled |
| 正財 | diligent, thrifty, dependable; earns by steady work; responsible to family | stingy, inflexible, lacking boldness; starts warm, ends cold |
| 偏財 | generous, sociable, quick, opportunistic in a good sense; many chances | spendthrift, showy; gains and losses in money and romance come easily |
| 比肩 | self-reliant, firm, confident; stays the course | stubborn, self-centred, compares with others |
| 劫財 | quick, adaptable, persuasive, socially sharp | jealous, restless, careless with money; friction with partner over friends/siblings |
| 食神 | gentle, refined, artistic; enjoys life, food, music | dreamy, unworldly, fussy |
| 傷官 | brilliant, versatile, articulate, challenges authority, innovates | arrogant, sharp-tongued, scattered, rule-breaking; "雖巧卻貧" without 財 |

**Which keynotes dominate** (陸 p.275): (1) the strongest god in the chart, (2) the month-branch 本氣, (3) gods
standing next to the day stem. A 喜 god shows mostly its strengths, a 忌 god mostly its faults. Many 合 in a chart →
compliant, conciliatory; many 沖/剋 → forceful, combative.

### 2.3 Element temperament (三命 §7.1 論性情; also 淵海 pp.406–409)
Read at the day master and the dominant element; 太過 (excess) and 不及 (deficiency) each distort:

| Element (五常) | 旺相 / balanced | 太過 | 不及 |
|---|---|---|---|
| 木 仁 | kind, generous, compassionate | rigid, obstinate | envious, narrow, indecisive |
| 火 禮 | courteous, quick, clear-minded | restless, hasty | devious, inconstant |
| 土 信 | reliable, tolerant, methodical | stubborn, clumsy | unreliable, petty, mean |
| 金 義 | decisive, principled, resolute | reckless, combative | hesitant, stingy, harsh |
| 水 智 | resourceful, far-sighted, quick | restless, fickle | timid, inconsistent |

### 2.4 Stems = outer face, branches = inner self
陸 (pp.278–281, 林則徐 vs 曾國藩): the stems are 陽, what shows; the branches 陰, what is held inside. When the stem
layer and the branch layer show different configurations, the person shows one face and holds another (曾國藩:
stems 丙 → 己 → 辛 = 傷官生財, worldly and accommodating "圓"; branches 亥 七殺 with 印 = uncompromising "方"). 身強
charts tend to be "本色" (what you see is what you get); weak ones shape themselves more to circumstance.
培訓資料 (涵辰 school, 內外環境論 p.96) uses the same split for events: stems = outside world (employer, other units,
abroad, money and office), branches = inside (home, body, workload, family).

## 3. Handling each god — classical configurations
**Principle** (子平真詮 吉神破格 / 凶神成格, pp.129–132): 財 官 印 食 are "善" — protect them (順用); 殺 傷 梟 刃 are
"不善" — restrain or use them (逆用). 陸 stresses these are working labels: "吉凶喜忌, 全在是否合於需要, 不因名稱而
有分別". So a good god can break a 格 and a bad god can make one:

| Good god breaking a 格 | Bad god completing a 格 |
|---|---|
| 食神帶煞 (食 controls a 殺) + exposed 財 → 財 drains the 食 and feeds the 殺 | 印綬根輕 + 殺 → the 殺 feeds the weak 印 |
| 春木 with 月劫 using 食傷 (fire) + 官 → 傷官見官 | 財逢比劫 + 傷官 → 傷官 turns 劫 into 財 |
| 煞逢食制 + 印 → 印 removes the 食 and protects the 殺 | 財逢七煞 + 刃 → the 刃 shoulders the 殺 |
| 財旺生官 + exposed 食 → 食 hurts the 官 | 食神帶煞 with a 梟 (when the 食 overwhelms the 殺) |

Classic warnings (淵海 rhyme quoted by 陸; 淵海 p.438 "官怕傷, 財怕劫, 印綬見財"): a 官 used as 用神 must not be hurt (by
傷官); 財 must not be robbed (by 比劫); 印 must not be broken (by 財); 食神 must not meet 梟 (梟神奪食). Each has the
exceptions below.

### 3.1 正官 and 官殺混雜
- **One 官 is best.** 官 likes to be exposed (官露, 淵海: "官喜露, 露則清高") and supported by 財 and 印 ("有官無印即非
  真官"). **官多為殺**: several 正官 with no control act like 七殺 on the day master; 李峰 rejects the 原文 claim "官多
  無妨" with a case (淵海 p.126).
- **What counts as 混雜** (子平真詮 pp.144–145): only in the stems. 甲 with 辛 and 庚 both exposed = 混; 辛 with 申 is not
  (申 is 辛's root, "a prefect who also holds a seal"); two 辛 = "官犯重", but two 酉 are not. 子平易 adds: a 官 and 殺
  that are not both beside the day stem, or sit in year and month only, are read as 殺, not 混.
- **去留** (三命 §5.20; 淵海 p.126, pp.168–179): with both 官 and 殺 exposed, whichever is removed decides the reading —
  removed 殺 → read as 正官 (去殺留官, "當論貴"); removed 官 → read as 偏官 (去官留殺, "主威權"). By polarity:

| Day master | Its 食神 | Its 傷官 |
|---|---|---|
| Yang (e.g. 甲: 官 辛, 殺 庚) | removes the 殺 and combines-keeps the 官 (丙 controls 庚, 丙辛 合) → 去殺留官 | removes the 官 (丁 hurts 辛) but cannot keep the 殺; needs the 刃 to combine it (乙庚 合) → 去官留殺 |
| Yin (e.g. 乙: 官 庚, 殺 辛) | removes the 殺 (丁 hurts 辛); the day stem itself combines the 官 (乙庚) → 去殺留官 | removes the 官 and combines the 殺 (丙 hurts 庚, 丙辛 合) → 去官留殺 |

  The remover must be strong and plentiful enough; first judge which of 官 and 殺 is heavier. Unresolved = 混雜.
- **混雜 is not automatically low** (三命 §5.17): with a strong day master and a 印 局 or other control it can still be
  noble (cases 壬辰 丙午 丙辰 癸巳; 甲午 己巳 辛酉 甲午). 子平易 holds the stricter line: 混雜 that cannot be resolved is
  always a low 格.
- **VARIANT (涵辰 school, 培訓資料 p.96 混雜論)**: if 官 is the 用神, 官殺 mixing is *good*, if 忌, bad; the same for 正/偏財,
  正/偏印, 比/劫, 食/傷 mixing; mixing in luck counts even if the chart lacks one of the pair. This reverses the classical
  rule — use only with a user who follows that school.

### 3.2 七殺
- **有殺先論殺, 無殺始論用** (陸 p.151): with a 殺 present, settle its handling before anything else.
- **Handling by balance** (淵海 pp.294–303, 李峰):

| Situation | Wants (natal or luck) |
|---|---|
| 身旺殺淺 (strong self, weak 殺) | 財 to feed the 殺 (財滋弱殺), or 殺 luck |
| 身弱殺強 | 印 to convert the 殺 (殺印相生), or 比劫 |
| 殺重制輕 (too little 食傷) | more 制 (食傷) |
| 制過 (殺輕制重) | more 殺 |
| 身殺兩停 (both strong) | 食神制殺 |

- 月上偏官 (殺 in the month) fears clashes; 時上偏官 does not (淵海 p.300). **時上一位貴**: a single 殺 exposed at the hour,
  none elsewhere, with a strong day master — needs control, but too much control (two or three 制) spoils it (三命 §5.15).
  It is one of the named 格 every author keeps (`classical-patterns.md` §2).
- Classical pairing with 刃: "殺無刃不威, 刃無殺不顯" (淵海 p.295; 三命 has the halves reversed, "煞無刃不顯, 刃無煞不威")
  — see 3.8.

### 3.3 傷官
- **傷官見官 by element** (三命 §6.63 經云; 淵海 pp.268–272; 子平真詮 p.114):

| Day master → 傷官 | Rule | Reason |
|---|---|---|
| 火 → 土 | 宜傷盡: should see no 官 (水) at all | 水 官 is blocked by the earth; nothing gained |
| 土 → 金 | 官去反成官: the 官 (木) should be gone | 金 cuts 木 |
| 金 → 水 | **要見官**: welcomes 官 (火) | cold metal and water need warmth — 調候 overrides the clash (皇太極 case, 淵海 p.270) |
| 木 → 火 | 官要旺: tolerates a strong 官 (金) | metal "made into a vessel" by fire |
| 水 → 木 | 財官兩見始為歡: wants both 財 (火) and 官 (土) | earth stops the "floating wood" |

- **Severity**: a natal 官 met by 傷官 weighs more than one that comes only in luck ("元有者重, 元無者輕", 淵海 p.438); a
  year-stem 傷官 weighs heaviest. 子平真詮: "傷官見官, 為禍百端, 而金水見之, 反為秀氣" — 調候 decides.
- **The classical outcome readings**: 三命 §6.63 — when the 傷官 is not 傷盡 and a 官 arrives in luck with 刑沖, 刃 or 殺
  and a weak day master facing strong 財, "必主徒流死亡，五行有救，亦殘疾"; with no 官 but heavy 傷 and 殺, a 官 luck and year
  bring eye disease or disaster. 淵海 p.272: a 財 in the chart softens it ("有財化解災輕"), a hidden 官 is lighter than a
  bare exposed one; 李峰's cases — a man who nearly died of illness in a 庚午 year (51) but kept his post because a 己 財
  was exposed, and 崇禎 (庚 官 exposed, 丙 傷 hidden in 寅), who hanged himself in the 甲申 year of his 丙戌 luck "官星虛透，
  又無救神". 女命 (淵海 p.370): 傷官見官 = "剋夫再嫁" (or illness), 年上傷官 = "產厄帶疾" (see `topics.md` §4).
- **傷官 wants 財**: "傷官無財可倚, 雖巧必貧"; "傷官用財者富, 傷官劫財者貧" (淵海 p.438). Strong day master → 傷官用財 (傷官
  生財); weak → 傷官用印 (傷官佩印).
- **用財 vs 用印 — disagreement**: 淵海 (p.477 "傷官用財不宜印鄉") and 陸 (p.157 "傷官用財不宜見印, 用印不宜見財") keep
  them apart both ways; 三命 resolves the older 天玄賦 conflict asymmetrically — 用印 must lose the 財 to prosper, 用財
  "不論印亦主亨通". Default: 用印 + 財 is the real danger; 用財 + 印 is a milder drag.
- **傷官佩印 does not fear 官殺** (三命, 子平真詮 傷官取運) — do not call it 傷官見官.
- **Palace sayings** ("年上傷官, 富貴不久; 月上傷官, 父母不完; 日上傷官, 難為妻妾; 時上傷官, 子孫無傳", 淵海 p.439; the
  年上 rhyme on p.131 adds "剋祖或傷祖業") hold only when the
  傷官 is a 忌神; as 喜/用 the same position reads the opposite (年 傷官 用 → an honoured family: 明孝宗, 李峰 p.270).
  破繹 tested the sayings on public figures and found them unreliable — use as questions, not statements.

### 3.4 食神 and 倒食
- **One strong 食神 is best**: "食神生旺, 勝似財官" (strong 食神 + strong day master); "食神只宜一位, 恐竊本元之氣";
  too many 食神 act as 傷官 (三命 §6.64; 淵海 p.261).
- **暗合**: "陽日食神暗合官星, 陰日食神暗合印綬" (三命 §5 奧旨賦; §6.64 一行) — 甲's 丙 combines 辛 (甲's 官); 乙's 丁 combines
  壬 (乙's 印). An unobstructed 食神 quietly brings rank or support.
- 用食 does not want 官 (the 食 hurts it, 淵海 p.261); a 財 exposed beside the 食 shields it from the 梟.
- **倒食 / 吞啗煞** = 偏印 against 食神; it is called that only when 食 (or the 財 it feeds) is the 用 (淵海 pp.263–264).
  Neutralised when the 梟 is itself restrained or combined (三命: 甲 with 壬辰 / 壬戌, 乙 with 癸丑 / 癸未 …) or when a
  strong day master has no 食 to lose — then it is simply 偏印.
- **Outcome reading** (淵海 pp.257–258, 李峰): a strong 甲 using 丙 食神 lost office and money in 庚申 / 辛酉 (傷官見官 in
  the stems), had "死喪合家" in the 壬 (梟) decade, and died in a 壬辰 year of the 亥 decade, when the 梟 stem took its
  祿 and 亥 clashed the 巳 that held the 食 — "用為食神不可梟". Timing rule: the year the 梟 is strongest and the 食's
  root is clashed (`luck-cycles.md` §9.1).

### 3.5 財
- **財要得時, 不要財多** (淵海 p.252): 財 is useful only if the day master can carry it; 財多身弱 = "富屋貧人".
- **Hidden or exposed**: "財宜藏" — hidden 財 is solid, exposed 財 floats (淵海 p.458 "財要藏, 藏則豐厚"). But when 比劫
  are present, an exposed 財 that "all can see" is harder to steal (三命 §6.46 獨步 "使人共見則不能奪"; 六神篇 "一馬在
  廄, 人不敢逐; 一馬在野, 人共逐之").
- **偏財 = 眾人之財**: it needs a 官 to guard it from 比劫; without 官 and with 劫 → losses (淵海 p.258). 背祿逐馬 = both
  官 and 財 broken.
- **Position** (三命 §6.51): 財 in the month = 得時, in the day = 得位, in the hour = 有成 (descending weight); 財 only in
  stems with no branch root is 虛. A year 偏財 with support suggests inheritance or help from the father's side.
- **Order of 財 and 印** (三命 獨步): "先財後印, 反成其福; 先印後財, 反成其辱" — reading year → hour, 財 first then 印 is
  acceptable; 印 then 財 (the 財 arriving later breaks the 印) is the problem.

### 3.6 印
- **印 wants 官**: "有官無印, 即非真官; 有印無官, 反成其福" (淵海 p.245); 印 with 官 = 厚福 (三命). 印格 with 身旺 and no 官
  → "清高藝術": scholarship, crafts, the arts rather than rank (淵海 p.250; 陸 p.155).
- **印 and 財**: 印 fears 財, most when the 印 is converting a 殺 (財 breaks the 印 and the 殺 hits the day master, 陸
  p.155). But a rooted 印 can meet 財 ("印綬有根, 喜遇財星", 三命 §6.56), and **身旺印多** makes 財 the medicine — a 財
  luck can then bring a sudden rise (陸 p.155; 棄印就財 for strong 偏印格, 陸 p.156).
- **Excess by element** (三命): many 金 or 木 印 are fine; many 火 印 (火燥土烈), 水 印 (水泛木浮) or 土 印 (土重金埋) are
  not.
- 印 with 天德 → kindness, charitable or religious leanings (三命 "素食慈心, 印綬喜逢於天德").
- **Outcome readings when the 印 is the 用** (淵海): luck or a year at the 印's 死絕 or controlled place, or something that
  steals it, "即入黃泉，不可疑也" (p.247; 李峰: "輕者是非迭起，重則喪命", with his table of those places and a cancer death
  in a 丙子 decade / 丙寅 year for a 壬 using 辛); "印綬怕行財運，主惡死或血疾" (p.471); a 財 decade means "宜退身避位，不然
  必遭降謫徒配" (p.174). 李峰's limits: only when the day master is weak and needs the 印 — a 身旺印多 chart welcomes 財
  (above) — and he re-reads one of the 原文's execution cases as the 官 losing its root, not the 印 (pp.156–157). Details
  and timing: `luck-cycles.md` §9.1.

### 3.7 比劫
- Siblings and peers; their value depends on 喜忌 (see 4.4). A strong 比劫 group robs 財 unless 官殺 guard the 財 or 食傷
  turn 劫 into 財 (子平真詮 財逢比劫, 傷官可解).
- Old terminology: some texts use 羊刃 / 敗財 for what modern books call 比肩 / 劫財 — check the definition before quoting
  an old rule (`fundamentals.md` §1). 淵海 論劫財 (p.272): "五陽見五陰為敗財，主剋妻害子；五陰見五陽為劫財，主破耗，防小人，
  不剋妻" — a yang day master's yin peer is the one the 原文 blames for the wife and children, a yin day master's yang peer
  only for losses; and "男命見劫財多剋妻，女命見傷官多剋夫，此極論也" (the extreme case). 李峰 judges 比劫 by 喜忌 (4.4).

### 3.8 刃 (羊刃 / 陽刃)
- **Three kinds** (三命 §6.72):

| Kind | Example (甲) | Effect |
|---|---|---|
| 劫財刃 | 甲 with 乙 in a stem | harms charts built on 財 / 官 |
| 護祿刃 | 甲 with 卯 | helps 歸祿 charts |
| 背祿刃 | 乙 with 丙 (a 傷官 acting like a 刃: hurts 乙's 官 庚, combines its 殺 辛) | helps 去官留殺 |

- 刃 wants 七殺 / 官 to control it, or 印; it fears 刑沖, a 三合 that gathers it, 反吟 / 伏吟 (淵海 pp.274–277, 285).
- **The dangerous luck is the 財 that clashes the 刃**, not 財 in general: 戊 刃 午 vs 子 luck, 壬 刃 子 vs 午, 庚 刃 酉 vs 卯
  (淵海 p.285; 三命 §6.72). For 甲 (刃 卯) the clashing branch is 酉 = 官, so 財 luck is fine and 酉 luck is the one to
  watch; for 丙 (刃 午) the clash is 子 = 官.
- **"日干無氣, 時逢陽刃不為凶"** (三命): for a weak day master facing heavy 財官 (or 食傷), the 刃 is a helper.
- 戊 born in 午: "勿作刃看; 歲時火多, 卻為印綬" (淵海 喜忌篇, p.276) — read 午 as 印.
- **Classical character and family readings** (三命 §6.72): a 刃 at the hour is the heaviest; "命中既逢陽刃，傷妻破財，
  災殃已胚胎矣"; a 刃 chart's person is bold and hard-hearted, "多帶宿疾 … 偏生庶出，離祖過房，克父傷妻"; with 三刑 or a
  魁罡 day, "發跡邊疆" (a military career) — but "有救神，貴不可言". 淵海 p.285 gives the same picture for 日刃 (戊午 丙午 壬子
  days; 李峰 drops 戊午).
- 陽刃 and 太歲 (luck timing; "陽刃沖合歲君，勃然禍至") → `luck-cycles.md` §6.

## 4. 六親 (family) — stars
陸 derives relatives with two rules: "the child comes from the mother" (what generates me is my mother) and
"husband and wife are the yang that controls-and-combines the yin". His default tables (表11.3–11.4) agree with 林:

| Relative | Man's chart | Woman's chart |
|---|---|---|
| Mother | 正印 (偏印 if absent) | 正印 (陸's derivation gives 偏印 for a yin day master; use whichever is present) |
| Father | 偏財 | 偏財 |
| Spouse | 正財 = wife (偏財 = lover / second partner) | 正官 = husband (七殺 = lover / second partner) |
| Children | 七殺 = son, 正官 = daughter | 傷官 = son, 食神 = daughter |
| Siblings | 比肩, 劫財 | 比肩, 劫財 |
| In-laws (三命 §7.5) | — | 生我夫者為姑: the god that generates the 官 = mother-in-law (甲 woman: 己); 剋我姑者為公: father-in-law (甲); the 官's sibling stem = husband's siblings (辛) |
| Further (林) | 劫財 daughter-in-law, 食神 grandson / son-in-law, 傷官 grandmother / granddaughter, 偏印 grandfather | 偏財 mother-in-law, 劫財 father-in-law's side, 正印 grandfather / son-in-law |

### 4.1 Variants and caveats
- **Children's sex — the classics disagree; give the rule and its rivals.** 淵海 六親總論 (p.342) gives a woman 食神 = son, 傷官 =
  daughter (by 陽 = male); its own 論子息 (p.364) and the table above give 傷官 = son, 食神 = daughter. 子平真詮 (pp.294–295)
  takes the yang 官殺 element as "son" for both yang and yin day masters (甲 and 乙 both: 庚 son, 辛 daughter). 淵海 論子息
  (p.364) adds an order-of-birth rule: "陽日陽時男見重，陽日陰時先男後女；陰日陰時女見重，陰日陽時先女後男", and
  "傷官見官，子孫凶頑；時上傷官及空亡，難為子息". 三命 §7.6 has a separate pregnancy method for the baby's sex (see
  `topics.md` §5). 培訓資料 (涵辰, p.117) reads sex from 食傷 for men too (男命 食神 = boy, 傷官 = girl). State which
  convention a reading uses.
- **Number of children**: 子平真詮's 原文 (pp.294–295) counts by the 十二長生 stage of the yang 官殺 element on the hour
  branch (the rhyme "長生四子中旬半 …", quoted in full in `topics.md` §5), then grades by the hour stem (a useful hour
  stem = distinguished children even at 死絕; a 子星 that breaks the 格 = "難為子息"). 徐樂吾 applied it to his own chart
  (陸 p.233: 長生 → two sons, two daughters, "奇驗"). Against it: 林 (p.246) calls the rhyme inaccurate, and 子平易 (p.295)
  says exact counts and a first child's sex cannot be read today (family planning, abortion; 康熙's fifty children);
  it keeps only three pictures — **絕** (no descendants, "even with the best medical means"), **寡** (few), **眾** (many)
  (p.296).
- **Parents' loss** (陸 p.233, reading 徐樂吾): a mother star 印 that is clashed and controlled = "非生離死別" — 徐's mother
  died early; his father star (偏財, in the 庫) was stronger, and the father died when he was 13, in the 己亥 year that was
  天剋地沖 with his 癸巳 luck. 培訓資料 (涵辰, p.32): "財旺破印主剋母，自己也有病"; a heavy 偏印 "小時剋母，長大剋妻".
  The timing method is in `luck-cycles.md` §9.
- **偏財 = father is disputed.** 滴天髓 rejects it (it would make the father and the daughter-in-law share a star) and reads
  both parents from 印. 李峰 (淵海 pp.342–343) keeps the 子平 rule but reads 偏財 as the father before the native marries
  and as a second partner after; he judges the father mainly from the **month palace**: 月令 as 用 / 喜 → a supportive
  father; 月令 clashed or 忌 → strain (more so if 偏財 itself sits in the month).
- **印 has three family meanings** (陸 p.236): mother; family backing (祖蔭), above all when 印 is 用 and sits in the year
  pillar (張學良: 正印 in the year stem, rooted); parents in general. A year–hour 反吟 or 伏吟 (杜月笙, 戴笠) = little 祖蔭.
- **Missing star**: "明干有時明干取, 明干無時暗中求" (三命 §7.5) — take the visible 正 star, else the visible 偏 or a hidden
  one (甲 with no 癸: take 壬 as mother; 戊 stays the father). 陸: no 正印 does not mean no mother — read a thinner bond.
- **Elder vs younger sibling**: of two 比劫, the **stronger** is the elder, not the earlier pillar (三命).
- Older variant (三命): year = father, 胎元 = mother. Mention only if asked.
- 涵辰 school (培訓資料 p.100) assigns 正 / 偏 relatives by the month and hour stems (month stem = first job / main
  partner, hour stem = second); flag as that school's convention.

### 4.2 作合 — a relative's star combined (淵海 p.344, pp.354–356)
- A relative's star combined with another stem shows that relative's attention pulled elsewhere (甲 man: 偏財 戊 with a
  癸 → the 戊 is "drawn away"). The 原文 (p.344) reads it as that relative's impropriety: "正印作合母不正，(正)財作合妻不正，
  偏財作合妾不正，比肩作合姐妹不正，傷官作合祖母不正，食神作合孫女不正"; 李峰 (p.505) reads a 偏財 combined with other stems,
  above all with a 偏印, as a philandering father. Give it as the book's reading; modern readers (and 李峰 elsewhere) also
  read it as divided attention or distance.
- A 正財 that combines the day master itself (甲–己) shows a close, devoted bond (李峰's case: 己 正財 beside 甲, no 偏財,
  a 70-year marriage).

### 4.3 Spouse-star placement (淵海 pp.355–357)
- 財 in the day or month branch next to the day master: as 用 → a supportive partner or help from the partner's family
  (張以誠 p.355); as 忌 → trouble that comes through the partner's money.
- "偏財得位, 妾勝於妻; 正財自旺, 妻不容妾": the stronger and nearer of 正 / 偏財 dominates the man's relationship picture.
- 財官並美, or 財多身弱 ("妻反勝夫") → a dominant partner. 財有氣 and 身強 → harmony and help from the partner.
- 子平真詮 (p.291): the 妻星 is the 財 **in the stems**; 正 and 偏財 both exposed = a complicated partnership pattern.

### 4.4 Siblings (淵海 pp.359–361)
官殺 "hurting" 比劫 matter only when 比劫 are 用 (weak day master). In charts where 比劫 are 忌, the 官殺 that restrain them do
not mean sibling trouble; in 專旺 charts (比劫 = 喜) siblings are close and mutually supportive. 劫財 combining the 七殺 is
fine when it does 合殺留官 or helps a weak day master.

### 4.5 How reliable — confidence rule
"與自己關係愈近者愈驗" (淵海 p.344; 子平真詮 p.289): spouse, children and parents verify; grandparents, uncles, siblings and
in-laws hardly. Parents are supportive when the month (提綱) works for the chart or the year stem is useful. Always read
star + palace + 喜忌 together ("決無一理").

## 5. 六親 — palaces
宮位 (陸 圖11.5, after 徐子平):

| Pillar | Stem | Branch | Life period (common practice) |
|---|---|---|---|
| Year | grandparents (father's side); family backing (祖蔭) | grandmother; also parents in modern use | childhood |
| Month | father; elder siblings | mother; younger siblings | youth, family background, the "career environment" |
| Day | self | spouse (夫妻宮) | adult life, marriage |
| Hour | sons | daughters | children, later life |

Read a relative by **star + palace**: e.g. the wife = 正財 *and* the day branch. A favourable star in a clashed palace,
or a missing star with a calm palace, gives mixed pictures. 陸 notes some writers reject giving the stems and
branches separate relatives; treat the split as a refinement.

**The spouse palace is judged by the 格, not by the god's name** (子平真詮 pp.290–291): 財 in the day branch is good in
general but bad for an 印格 (it breaks the 印); 官 there is bad for a 傷官格; a 傷官 there helps a 財格 (feeds the 財) or
a 殺格 (controls the 殺); a 刃 there supports a weak day master facing an already-made 財 / 官 / 殺 格. "其理不可執一".
A spouse star that completes the 格 means help from the partner even if the palace is plain; one that breaks the 格
means friction even if the palace is good; a good star with a clashed palace = a good partner but a strained union.

**Relatives as day masters** (林 pp.108–113, 一個八字的無限): place a relative's star as a day master against the
*native's* month (丙 man born 亥: wife 辛 → 傷官格, son 壬 → 建祿, mother 乙 → 正印格, father 庚 → 食神格) and read its
strength and 喜忌; the native's luck then acts as that relative's climate. Use it only to frame "how is the relationship
with X"; for that relative's health, lifespan or other private matters, follow the consent rule in `../SKILL.md`. 林 (pp.114–118) also shows a husband's chart re-read from his
財 star resembling the wife's real structure — a curiosity for 合婚 conversations, not a rule.

## 6. Social roles and careers

| God | Social reading |
|---|---|
| 正官 | superiors, employer, law, title |
| 七殺 | rivals, pressure, harsh bosses, authority under threat |
| 正印 | mentors, protectors, qualifications, documents |
| 偏印 | unconventional help, unexpected support, specialised knowledge |
| 比肩 / 劫財 | peers, colleagues, competitors, friends |
| 食神 / 傷官 | students, juniors, subordinates; output, expression, products |
| 正財 / 偏財 | money, property, clients; for men also women in their life |

Careers suggested when the god is the **用神** (陸 p.259): 正印 → teaching, academia, civil service, religion, nursing;
偏印 → technical and freelance work, art, medicine, journalism, editing, fortune telling, counselling; 食神 → teaching,
scholarship, medicine, consulting, writing, food, presenting; 傷官 → art, design, acting, crafts, law, guiding. 正印 /
食神 lean to orthodox learning, 偏印 / 傷官 to unconventional. More career mapping in `topics.md` §2.

## 7. Ten gods in pillars (positions and life periods)
- A god's meaning is coloured by its position: 年/月 matter early in life and for family background, 日支 for the
  spouse and inner life, 時 for children and later years. The hour is the chart's "歸宿": a 喜神 strong there improves
  the outcome (`strength-and-useful-god.md` §1; 三命 §7.3 uses the hour the same way for a woman's 夫 and 子 stars).
- **四柱運限 ages** (陸 p.191): classical — 15 years per pillar (年 1–15, 月 16–30, 日 31–45, 時 46+); 陸 uses 16
  (1–16, 17–32, 33–48, 49+), "only approximate". 子平易 cites another saying (年 and 月 8 years each, 日 to 60, 時 after
  60). Useful mainly before the first 大運 has begun or as background colour; the 大運 overrides.
- Palace sayings about a god in a pillar (3.3) depend on 喜忌; test, don't assert.
- 培訓資料 treats the visible stems as "real" (實) and what is only hidden as "virtual" (虛); a god that appears only
  hidden or only in a luck pillar acts more weakly or only when activated (combined, clashed). (Its 虛實 luck rule is
  in `luck-cycles.md` §5.)

## 8. Counting in the engine
`elementCounts.tenGodGroups` gives the weighted total of each group (day master excluded); `strength.helperStems` lists
比劫/印 stems; `pattern.monthMainTenGod` is the 本氣 of the month branch. These are counts, not meanings — a single
well-placed stem can outweigh a pile of hidden ones. The engine does not judge 官殺去留, 傷官見官 by element or 刃
handling; do these by hand from §3.

## Sources

| Tag | Work | Local file |
|---|---|---|
| 林 | 林國雄《子平八字命理》(進階篇: definitions, traits, 六親; 一個八字的無限 pp.108–118; 子息新論 p.246) | `books/874058681-子平八字命理.pdf` |
| 陸 | 陸致極《八字命理學基礎教程》ch.6–7, 11 (p.233 徐樂吾's 六親 self-reading), 13 (PDF page = printed + 1) | `books/906157510-八字命理学基础教程-陆致极.pdf` |
| 培訓資料 | 《八字培訓資料》(十神 notes p.32, p.100) — course notes of the 涵辰 (李涵辰) school; its rules are that school's | `books/976145575-八字培训资料-命局-大运-流年作用关系.pdf` |
| 破繹 | Aaron et al.《破繹八字》ch.4–5 | `books/980065450-破繹八字.pdf` |
| 淵海 / 李峰 | 徐升《淵海子平》(原文) with 李峰's modern commentary (海南 2002): 傷官 pp.131, 268–272, 439; 論劫財 p.272; 日刃 p.285; 印 pp.156–157, 174, 247–248, 471; 食神 / 梟 pp.257–258; 六親 pp.342–364, 505; 女命 p.370; PDF pages (printed + 32) | `new_references/852113884-渊海子平.pdf` |
| 三命 | 萬民英《三命通會》(cited by section number; §6.63 傷官, §6.72 陽刃, §7.5 六親, §7.6 定孕) | `new_references/526909208-三命通会-精美排版.doc` |
| 子平真詮 / 子平易 | 沈孝瞻《子平真詮》with 子平易's commentary (妻子 pp.289–296; PDF page = printed + 4) | `new_references/917233168-子平真诠-原文精解子平易.pdf` |

(`books/` = `~/Documents/projects/books/`; `new_references/` = `~/Documents/projects/WuYunLiuQi_expo/new_references/`.)
