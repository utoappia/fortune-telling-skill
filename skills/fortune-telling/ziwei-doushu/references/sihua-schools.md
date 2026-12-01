# 四化 Methods & Schools (生年四化 · 宮干飛化 · 自化 · 來因宮 · 祿隨忌走)

**Use this file when** you need to go beyond "which stars sit in which palace" and reason with 四化 (化祿/化權/化科/化忌, the four transformations): stacking 生年/大限/流年 四化, computing 宮干 飛化 (palace-stem flying transformations), 自化, 忌沖, 祿隨忌走, 來因宮 — or when the user (or a book they quote) uses a particular school's vocabulary and you must translate, compare, or pick a method.
Timing mechanics live in `timing.md`; per-topic palace choices in `topics.md`.

## Contents
1. The two families of 斗數 and where 四化 sits in each
2. Core vocabulary (one table you can translate from)
3. 十干四化 tables and school variants (must-check)
4. Meanings of 祿/權/科/忌 — school by school
5. 生年四化 vs 宮干四化: roles
6. Algorithms: palace stems, 飛化, 自化, 向心/離心 (and their timing use), 忌沖, 轉化 chains, 來因宮 and its nine rules, 元神位, 河圖 pairings, 六內/六外
7. Reading rules by school (紫雲 · 欽天/雲中清 · 劉金府 · 梁若瑜 飛星 · 北派河洛 止觀錄 incl. 核心用神 and 解盤五段 · 自化/破象 notes · 飛星 化入 catalogue)
8. Comparison: 三合/中州 vs 紫雲 vs 飛星/四化派 vs 河洛 — when to use which
9. Synthesis rules and pitfalls
10. Sources

---

## 1. The two families

| Family | Also called | Core unit of meaning | 四化 used | Representative sources here |
|---|---|---|---|---|
| **南派 / 三合派** | 中州派 (王亭之), classical 全書 tradition, 紫雲 (三合 with heavy 四化 layering) | **star groups (星系)** in a palace and its 三方四正; brightness; 格局; 輔佐煞曜 | 生年 + 大限宮干 + 流年/月/日 (stem of the time layer) | 全書; 王亭之 初級/深造/安星推斷; 紫雲 series |
| **北派 / 四化派** | 飛星派 (梁若瑜), 欽天四化派 (雲中清, 劉金府), 北派河洛 (楚天雲闊《止觀錄》), modern 自化/破象 notes | **palaces linked by 四化 flows**: each palace's stem transforms a star somewhere → cause/effect between life areas | 生年 + **every palace's stem (宮干四化)** + 自化 + time layers | 梁若瑜; 欽天 雲中清; 劉金府; 止觀錄; 學習筆記 |

Both use the same chart (14 main stars, 12 palaces). The 北派 needs extra data: the stem of every palace and the exact positions of 左輔/右弼/文昌/文曲 (they receive 化科/化忌). 欽天 works with the "15 participating stars" — the 11 main stars that can transform (all except 天府, 天相, 七殺) plus 左輔/右弼/文昌/文曲 — and ignores most minor stars. (欽天 雲中清 第4講; 梁若瑜 uses ~18)

---

## 2. Core vocabulary

| Term | Meaning | Who uses it |
|---|---|---|
| 生年四化 (生年祿/權/科/忌; abbreviations A/B/C/D) | 四化 from the birth-year stem; "先天", the person's received 氣 | all (A/B/C/D shorthand: 欽天, 學習筆記) |
| 宮干 | stem of a palace, from 五虎遁 | all (三合 uses it only for the 大限 palace) |
| 宮干四化 / 飛化 / 飛星 | palace P's stem transforms star S located in palace Q → "P 化X 入 Q" | 北派 |
| 化出 / 化入 | P is the 化出宮 (cause, "因宮"), Q the 化入宮 (result, "果位") | 梁若瑜 |
| 自化 (離心自化, 離心力) | P's own stem transforms a star *inside P* — "自化祿/權/科/忌", drawn as an outward arrow | 梁 (自化), 欽天/河洛 (離心) |
| 向心 (向心力自化) | the stem of the **opposite** palace transforms a star in P — energy flowing into P along the 本對 line; drawn as inward arrow | 欽天, 河洛, 劉金府 |
| 忌入 / 忌沖 | the palace receiving 化忌 is "entered" (held, attached, owed); the palace opposite it is "struck" | 梁; 紫雲 (as 沖); 欽天 |
| 轉忌 / 忌轉忌 / 挾忌 | follow a 化忌 to the landing palace, then take *that* palace's stem 化忌, and so on | 梁 ("挾忌…轉忌"), 欽天 |
| 祿隨忌走 (and 忌隨祿走) | 祿 shows origin/opportunity, its paired 忌 shows where it ends up; the reverse flow is abnormal | 止觀錄, 劉金府, 欽天 |
| 來因宮 | the palace (寅…亥) whose stem equals the birth-year stem; source of 生年四化 | 欽天, 河洛, 劉金府, 學習筆記 |
| 元神位 / 元神宮 | the palace on the **birth-year branch** (生肖位; 道家 元辰宮; 欽天 also calls it 太歲宮). It pairs with 來因宮: stem = 氣, branch = 質 | 河洛 止觀錄, 欽天, 學習筆記 |
| 忌入 / 忌出 / 欠X債 | 生年忌 in a palace = attachment and effort owed to that area ("欠事業債"); a 忌 into the *opposite* palace = 忌出, giving out without keeping | 梁若瑜 |
| 共宗 / 一六共宗 | 河圖 pairing of palace numbers 1–6, 2–7, 3–8, 4–9, 5–10 | 欽天, 河洛, 劉金府; 梁 ("共宗六位") |
| 六內 / 六外 | "self" palaces 命 財 疾 官 田 福 vs "others" palaces 兄 夫 子 遷 友 父; 忌入六內 → 得, 六外 → 失 | 劉金府, 止觀錄 |
| 法象 / 回歸太極 | interpret a flight by referring it back to 生年四化 / to the natal meaning of the landing palace | 欽天 (法象生年), 梁 (回歸太極) |
| 立太極 / 宮位轉換 | treat any palace as a temporary 命 and derive "its 財帛, its 疾厄…" (劉金府 gives a full 12 × 12 table, pp.54–69; see `palaces.md`) | 梁, 河洛 (宮職轉換), 劉金府; **rejected by 王亭之** |
| 破象 | 生年X + 自化 of the same kind (or same group) on the related palace — damaging | 學習筆記, 河洛 |
| 疊 (叠祿, 叠權, 宮位重疊) | the same kind of 化/曜 stacked from two layers; or two layers' palaces superimposed | 中州 (叠祿), 欽天 (宮位重疊) |
| 重點宮位, 太歲入卦/入宮, 緣起緣滅, 連祿/連忌 | 紫雲's toolkit (see `timing.md` §5–7) | 紫雲 |

---

## 3. 十干四化 tables and school variants (must-check)

Agreement across all sources for 甲 乙 丙 丁 己 辛 癸:

| Stem | 化祿 | 化權 | 化科 | 化忌 |
|---|---|---|---|---|
| 甲 | 廉貞 | 破軍 | 武曲 | 太陽 |
| 乙 | 天機 | 天梁 | 紫微 | 太陰 |
| 丙 | 天同 | 天機 | 文昌 | 廉貞 |
| 丁 | 太陰 | 天同 | 天機 | 巨門 |
| 己 | 武曲 | 貪狼 | 天梁 | 文曲 |
| 辛 | 巨門 | 太陽 | 文曲 | 文昌 |
| 癸 | 破軍 | 巨門 | 太陰 | 貪狼 |

Disputed stems (戊, 庚, 壬):

| Stem | Source | 祿 權 科 忌 | Note |
|---|---|---|---|
| 戊 | 全書 (all editions) "戊貪月弼機" | 貪狼 太陰 **右弼** 天機 | |
| 戊 | 紫雲派 看盤 "戊貪陰右機"; 欽天; 梁若瑜; 學習筆記 | 貪狼 太陰 **右弼** 天機 | |
| 戊 | 王亭之 初級 & 安星推斷 (both print) "戊貪陰陽機" | 貪狼 太陰 **太陽** 天機 | printed identically in two independent extractions; verify against the engine's 中州 setting before relying on it |
| 庚 | 全書 (陳希夷 .md; 573250495 scan) "庚日武同陰" | 太陽 武曲 **天同 太陰** | i.e. 天同科, 太陰忌 |
| 庚 | 全書 原本, 必讀經典, docx (578585251) "庚日武陰同" | 太陽 武曲 **太陰 天同** | 太陰科, 天同忌 |
| 庚 | 王亭之 中州 "庚陽武府同" | 太陽 武曲 **天府 天同** | 天府科 |
| 庚 | 梁若瑜; 學習筆記 "陽武陰同"; 紫雲 cases use 天同忌 | 太陽 武曲 **太陰 天同** | 劉金府 calls "陽武同陰" a copying error |
| 壬 | 全書; 王亭之 "壬梁紫府武" | 天梁 紫微 **天府** 武曲 | |
| 壬 | 梁若瑜; 學習筆記 "梁紫左武" | 天梁 紫微 **左輔** 武曲 | standard in 飛星 practice |

**庚 edition note (checked in all five 全書 texts here; 829052398 is partial and lacks the verse):** the split is by edition family. Family A (陳希夷 e-book; 周宣屹's 573本, which does not annotate the line) reads 武**同陰**. Family B (原本, 必讀, docx) reads 武**陰同**. Three further points:
- Indirect internal evidence: 全書's own §31 year tables list 天同 as troublesome for 庚-born natives ("天同庚生人不宜", "天同丁庚生人多災") and 太陰 as favourable for 庚壬 ("太陰庚壬生人發福生財"). That fits 天同 化忌 (family B) better than 太陰 化忌 (family A). This is an inference, not a statement in the text.
- 劉金府 (pp.232–234) calls "陽武同陰" a copying error and says case charts confirm 太陰科 for both 庚 and 癸. He presents his own reason (庚's 祿權忌 fall on three 北系 stars, so a 南系 star has to take the 科) as a personal view.
- 王亭之's 天府科 has no 全書 witness.

Practical rule: **always state which table you used**, and when an interpretation hinges on a disputed slot (戊科, 庚科/忌, 壬科), say so and give the alternative. 飛星 methods are especially sensitive: a different 庚忌 changes every 忌沖 chain from a 庚-stem palace.

Observations used by teachers:
- 天府, 天相 and 七殺 never transform (exception: in 王亭之's 中州 table 天府 takes 化科 for 庚 and 壬); 左輔/右弼 only 化科; 文昌/文曲 only 化科/化忌; 紫微 化權/化科; 巨門 never 化科 (紫雲派: "a big mouth is already famous"). (紫雲 看盤; 劉金府)
- 王亭之 notes 天府 cannot carry 化忌, which matters when reading 夾 around a 天府 palace (初級 例).

---

## 4. Meanings of 祿/權/科/忌 — school by school

| | 化祿 | 化權 | 化科 | 化忌 |
|---|---|---|---|---|
| 全書 | 福德之神 (土) | 掌判生殺之神 (木) | 上界應試、掌文墨之神 (水) | 多管之神 (水) — "小限逢之一年不足，大限十年悔吝" |
| 中州 (深造上) | 陰土, 財祿; loves 祿存 (叠祿) | 陽木, tall tree that "attracts wind"; 叠權 disliked; 叠權 struck by 忌 → power struggles | 陽水, wisdom & spreading → reputation | 陽水, like 科 spreads (rumour); 波折/損失/是非/嫉妒 |
| 紫雲派 看盤 | 順利、享受、得到 | 堅定、執著、權力 | 名聲、學問 (虛榮) | 困難、阻礙、不輕鬆 (變化、毀滅、辛苦) |
| 梁若瑜 (四象 = 四季) | 少陽 / spring / 木: joy, opportunity, ease; also laziness | 老陽 / summer / 火: drive, leadership, assertion; hardness | 少陰 / autumn / 金: name, 貴人, refinement; hesitation | 老陰 / winter / 水: holding, keeping, stubbornness, debt, worry, but also loyalty |
| 劉金府 / 止觀錄 (河洛) | 坎·少陽·西·金 — **緣起** (origin, many connections) | 乾·太陽·南·火 — **變化** | 離·少陰·東·木 — **情份** (attachment, sentiment) | 坤·太陰·北·水 — **收藏 / 得失** (holding, the ledger of gain and loss) |

Note the element clash: 梁 gives 祿=木, 科=金; 河洛/劉 give 祿=金, 科=木; 中州/全書 give 祿=土, 權=木, 科=水, 忌=水. These are teaching symbolisms — do not compute 五行 生剋 from 四化 unless you name the school.
- 梁 rejects the 河圖 assignment outright (科木 權火 祿金 忌水, used by 止觀錄, 欽天 and most books). His argument: 河圖 is 先天 體, while applied reading needs the 後天 洛書, and 祿 as autumn metal cannot carry the "growth, joy, hope" of 祿 (梁若瑜 p.172). Treat this as an open school disagreement.
- **欽天 化氣 (雲中清 pp.51–52):** the stem pairs give each 化 a seasonal "氣". 乙庚 → 祿 (autumn) and 丁壬 → 科 (spring) are comfortable and non-binding, **不定位**. 戊癸 → 權 (summer) and 丙辛 → 忌 (winter) assert control and claim, **定位**: they fix roles (e.g. a marriage title that brings jealousy).
- **欽天 "在數":** 生年四化 are a "存在論", what this life contains. They are permanent with a conserved total. The same 象 can appear as a house for one person and a child for another with the same chart (同盤不同命). 欽天 builds "避象" on this: meeting an indicated 象 in a harmless form, e.g. moving house in a year that shows an 意外 象. Present 避象 as a traditional belief, never as advice that prevents harm (雲中清 p.52).
- **科 vs 祿 as cushions (梁 p.175):** 科 softens trouble ("緩戾升祥"), but 祿 among 福德/遷移/疾厄 does more, making big trouble small. This holds whether it is a 生年祿 in 福德 or 遷移, or a flight between those palaces (遷↔福, 遷↔疾, 福↔疾). 科忌同宮 = indecision and entanglement.

Universal cautions from the books:
- "勿見祿而言善… 勿見忌而言凶": too many 祿 → aimless; a single 忌 can be "擇善固執", the reason for achievement. Many 權 → domineering; many 科 → indecisive. (梁若瑜)
- 化忌 in 命/疾/福/田 is often "real holding" (實得), its downside is mainly in relations with others. (劉金府)
- 全書 itself lists 化忌 exceptions that turn favourable (天同 in 戌 for 丁 years, 巨門 in 辰 for 辛, 太陽 化忌 in 寅–午, 太陰 化忌 in 酉–子). (全書 化忌)
- 王亭之: 格局 and star groups matter more than single 四化; the 四化 *activate* configurations. (初級; 紫雲 看盤 agrees: "格局…以四化星引動才算")

---

## 5. 生年四化 vs 宮干四化: roles

| Aspect | 生年四化 | 宮干四化 (incl. 自化) |
|---|---|---|
| Source | birth-year stem = 來因宮's stem | each palace's own stem |
| Nature (河洛) | **質** — innate, static "體", fixed for life | **量** — acquired, moving "用"; the mind's later changes (劉金府: "自化是人心後天之變化") |
| What it shows | what the person brings: the life's dominant 緣 (祿), drive (權), name/grace (科), attachment/debt (忌) | how each life area *acts upon* another: who gives, who takes, where effort goes, where things leak (自化) |
| Reading rule | read in place + 對宮 + 三方; 生年忌 always 沖 its opposite | must be **referred back to 生年** ("法象生年"; "飛宮遇生年其象必發生"): a flight that lands on a 生年-transformed star is the strongest signal |
| In 三合/中州 | used in full | used only for the 大限 palace (大限四化); 王亭之 explicitly rejects "各宮各有四化" and derived palaces like "父母宮之疾厄宮" as patchwork that breeds contradictions (安星推斷 推斷法前言) |
| In 紫雲 | used in full with 大限/流年/月/日/時 stems | 紫雲 mentions "大限本宮自化忌" etc., but **criticises the "化星追踪法" that makes 四化 fly all over the chart** (論田宅) |

Rule of thumb: **生年 = "what"; 宮干 = "how/through whom"; time-layer stems = "when".**

**中州 worked example of a birth 化 "transplanted" by a decade (深造上 pp.88–89).** In 中州 a natal 化 acts once a period strikes it, and the decade's own 化 is the main signal.
- Chart: 天同太陰 命 at 午, 丙 year (天同化祿). In the 丙申 decade (太陽巨門), the decade 事業 is the same 同陰 with 天同化祿 again, which means wealth built from nothing in that decade.
- Same chart: the natal 事業 機梁 has 天機化權. Reached again as a decade 事業 with 化權, it means money from planning. The person does better in a planning role than as the boss.
- Second chart: 太陽太陰 at 未, 庚 year (太陽祿). In the 乙酉 decade (機巨; 天機祿, 太陰忌), the plans make profit for the employer, not personal investment.

### 5.1 生年四化 in each palace — 飛星 quick readings (梁若瑜, paraphrased; his harder illness and death lines are in §7.6 and `topics.md` §8.3)

| Palace | 生年祿 | 生年權 | 生年科 | 生年忌 |
|---|---|---|---|---|
| 命 | easy-going, good-natured, well liked; little worry | self-assured, assertive; can lead or be headstrong | refined, gentle manner | persistent, holds on to things, worries; can be single-minded |
| 兄弟 | supportive siblings/peers; smooth finances & advancement (成就位) | accomplished siblings; achievement in work/money | (not listed) | modest income or high outgoings; frugal, steady, home-oriented |
| 夫妻 | warm romantic life; affectionate (watch 桃花 stars) | strong-minded partner; arguments possible; good work luck | refined partner; old ties linger | committed but hard-to-move partner or self; relationship needs patience |
| 子女 | warm bond with children; lively family ties | strong-willed children; parenting takes energy | gentle, well-behaved children | stubborn children / communication gaps; parenting is effortful |
| 財帛 | money comes readily (not necessarily self-earned) | capable earner; suits business development | modest but sufficient; easy small turnover | money earned through effort; salary or cash business suits |
| 疾厄 | comfortable, relaxed; watch sedentary habits | robust, active | "finds good doctors"; 科 eases 忌 | busy, dutiful, little rest |
| 遷移 | sociable, adaptable outside | energetic in the world | good public image (watch affectation) | straightforward, unpolished, doesn't court favour |
| 交友 | friendly, helped by friends | capable friends | gentlemanly long friendships | loyal and generous to friends; money slips out (沖兄弟 = 庫) |
| 官祿 | many work opportunities, smooth workplace | capable, adaptable, active at work | helpful patrons; steady, salaried, planning roles | long hours, hands-on, owner-operator style |
| 田宅 | warm family, comfortable home, family support | prominent family or self-made wealth; entrepreneurial | simple, calm home; bookish atmosphere | pressure of living costs; small/old home; frugal, family-minded |
| 福德 | contented, easy-going; may lack persistence | ambitious, spends to enjoy | calm, cultivated tastes | intense hobbies or spending; risk of over-absorption |
| 父母 | polite, good with elders; favours study, exams, public posts | sharp, can be uncompromising | courteous, cultured | emotions show; friction with elders; stubborn parents |

These are 飛星 single-象 readings; 梁 himself warns that collisions with other 化 can change them substantially.

**Second voice, 欽天 (劉金府 pp.70–84), where it differs from or adds to 梁:**
- 生年祿/科/忌 in 夫妻 = "I will marry", but **a same-gender star there (男命男星, 女命女星; star genders in `stars.md` §2.1) = 孤** (unfavourable to marriage). 生年權 there = a dominant partner, or a match arranged through parents or children.
- 生年忌 in 夫妻: a first love rarely ends in marriage, so a later marriage is advised.
- 生年權 in 遷移: the person does better away from the birthplace.
- 生年忌 in 命: suits thinking, technical or salaried work, or a cash-only business.
- 生年祿 in 福德: the brightest innate intelligence.
- 生年忌 in 田宅: frequent moves before buying, and title problems. 生年忌 in 父母: "do not stand guarantor".
- 生年權 anywhere also points to minor knocks (bumps, burns) and disputes.
- 生年忌 in 疾厄: weak in infancy (first 大限), with a risk of 水厄 (water accidents) and an inborn deficiency (p.83). 生年忌 in 福德: does not know how to enjoy good fortune, a gloomy outlook, prone to suicidal thoughts; he advises leaning on religion (p.84).
- **Timing of the gift (欽天 雲中清 p.54):** 生年四化 in **命 or 疾厄** (一六共宗) is "與生俱來", usable from youth, so a career built on that star can start early. 生年四化 in 財/官 needs the matching 大限 before it pays off.

### 5.2 Worked 飛化 arithmetic (hypothetical positions, for checking code only)
- Birth year 甲 → palace stems: 寅丙 卯丁 辰戊 巳己 午庚 未辛 申壬 酉癸 戌甲 亥乙 子丙 丑丁.
- Suppose 命宮 = 午 → 兄巳 夫辰 子卯 財寅 疾丑 遷子 友亥 官戌 田酉 福申 父未. 來因宮 (stem 甲) = 戌 = 官祿.
- 命宮 stem 庚. If 太陽 sits in 子 (遷移): "命化祿入遷移" — for 遷移 this is a 向心祿 from its opposite (欽天/河洛 term).
- 庚 化忌 = 天同 (梁/中州/原本) or 太陰 (全書 陳希夷 edition) — the table choice changes the result. With 天同 in 卯 (子女): "命忌入子女，沖田宅(酉)".
- 忌轉忌: 子女 stem 丁 → 丁化忌 巨門; if 巨門 is in 酉 (田宅): "子女忌入田宅，沖子女" — the chain returns to strike its own origin, a strong 子女–田宅 theme; 欽天 would look to 酉 (or its 沖 卯) years inside the active decade for timing.

---

## 6. Algorithms

### 6.1 Palace stems
五虎遁 from birth-year stem; 寅 gets 甲己→丙, 乙庚→戊, 丙辛→庚, 丁壬→壬, 戊癸→甲; continue forward to 亥, then 子 and 丑 repeat the stems of 寅 and 卯. (王亭之 安星推斷)

### 6.2 飛化 (palace-stem flying)
```
for P in 12 palaces:
    s = stem(P)
    for kind, star in SIHUA[school][s]:        # 祿, 權, 科, 忌
        Q = palace_of(star)
        if Q == P:            record "P 自化{kind}"            (= 離心自化)
        else:                 record "P 化{kind} 入 Q"         (P=化出/因, Q=化入/果)
        if Q == opposite(P):  record "Q 受 向心{kind} (from P)"  (欽天/河洛 term)
        if kind == 忌 and Q != P: record "沖 opposite(Q)"
```
Name the result in natal palace names (e.g. "財帛化忌入夫妻，沖官祿"). For 大限/流年 readings also name it in that layer's palace names (see `timing.md` §4 疊宮).

### 6.3 Chains (轉化)
- **忌轉忌 (挾忌):** start at P's 化忌 → lands Q. Take stem(Q)'s 化忌 → lands R. "P 忌入 Q，轉 Q 忌入 R". 梁: "命挾忌而飛忌入大限命，轉甲太陽忌入流命，業力一氣呵成." Stop when a 忌 lands on a 生年忌 star (double 忌) or returns to the chain, or after 2–3 hops.
- **祿轉忌 (祿隨忌走):** start at a 祿 (生年祿 or P's 化祿) landing in Q → take stem(Q)'s 化忌 → R = where that opportunity ends up. 止觀錄: "逢祿固然要看忌以觀去向，但逢忌仍然要看祿，以察來龍"; "禄忌言因言果，禄随忌走以判果". 劉金府's travel example: 忌隨祿走 = many returns; 祿隨忌走 = "goes out and seldom comes back".
- **Timing from a chain (欽天):** the branch of the palace where the 忌轉忌 lands names the year (e.g. lands in 亥 → a 巳 or 亥 year inside the active decade). (雲中清 例)
Variant note: schools differ in exactly which palace's 忌 to follow after a 祿; give your hop explicitly so the user can check.
- **Timing from 自化 direction (劉金府 菜鳥心經, pp.645–647):** a 向心 自化 gathers (聚) the 生年 化 it relates to, and a 離心 自化 scatters (散) it. So when a 大限 or 流年 reaches the **向心** palace the 生年 effect starts, and when it reaches the **離心** palace the effect ends. Second step: is the 自化 on the *same star* as a 生年 化? Same group (祿–忌, 權–科) → the matter closes there. Different group → it spreads. Different star → read it as one palace talking to another. 劉 calls this the "flat" first level, before 串聯/並聯 chains. It is mirrored in `timing.md` §7 point 7a.
- **Do not count a 自化 as an event (劉金府 p.19):** a 自化 is a **心象**, a leaning the person may or may not act on. "有其象必有其物" applies to 生年 象 only. He counts 414,720 full chart types (p.199) to argue that similar charts are common and identical lives are not.

### 6.4 來因宮
- **Algorithm:** find the palace among 寅…亥 whose stem equals the birth-year stem. Because 子/丑 repeat 寅/卯 stems, a duplicate occurs only for **壬 years (寅 & 子 both 壬)** and **辛 years (卯 & 丑 both 辛)**; 欽天 rule "子丑不做來因宮" picks 寅 / 卯. (雲中清 第(十)條 & 2720 ff.) One study-notes file instead lists both palaces as 來因 for 辛 years (學習筆記) — flag if it matters.
- Resulting table (birth stem → 來因 branch; derived from §6.1, checked against the worked examples in 雲中清 and 學習筆記): **甲→戌, 乙→酉, 丙→申, 丁→未, 戊→午, 己→巳, 庚→辰, 辛→卯 (also 丑), 壬→寅 (also 子), 癸→亥.** The 來因 *palace name* (命, 官祿 …) depends on where 命宮 falls.
- **Meaning:** 來因宮 = the "總太極" / life's frame: the life area through which the person's received 氣 (生年四化) enters; every matter is approached in that palace's mode (來因 in 夫妻 → love handled in the 夫妻 mode; in 交友 → through friends). (欽天; 止觀錄 第十二–十四章)
- **欽天's four framing palaces:** 來因宮, its 對宮, its 共宗宮 (河圖 partner), and that partner's 對宮 — "this life is framed by these four". Example: 來因 官祿(9) → 對宮 夫妻(3), 共宗 子女(4, since 4–9), 子女's 對宮 田宅(10). (雲中清)
- **止觀錄's nine rules for 來因宮 (第十四章, pp.97–101):**
  1. 來因宮 + the palace each 生年四化 lands in form a pair that trades 象 in both directions. Example: 來因 官祿 with 生年忌 in 命 → "業隨身": work is the person's whole life; self-reliant, conservative.
  2. Every trade between two palaces must be read back to the palace functions: 本義; the 本對 line; the derived (轉換) meaning; extended meaning; 河圖 partner (e.g. 財5–田10: money moving vs money at rest); 洛書 partner; 四正 = 體; 三合 = 用; and the palaces a topic needs.
  3. 來因 + the 生年 landing palaces = "來因宮十二因緣法", the fixed 布氣 of the life. Read it before any 自化.
  4. **男命取男星，女命取女星** (star genders: `stars.md` §2.1). A female star's 生年 象 in a man's 夫妻 = marriage 得位; in a woman's 夫妻 = 不得位. A female-star 象 in 父母 speaks of the mother, so the father is 不得位. This sorts out *people*; things and events ignore star gender.
  5. 來因 in a 體 palace (命 夫 疾 田 福 父) → its 象 tend to be concrete. In a 用 palace (兄 子 財 遷 友 官) → more 虛, though 自化 can change that. 第一本書 states the same 六體/六用 split.
  6. A 生年 象 plus a same-kind 自化 on the 來因 本對 line ("質能變") is read first.
  7. 有其象必有其物, and vice versa, subject to 破象.
  8. When a 大限 overlays the 來因宮, the innate 氣 transforms once more. Ignore this for the childhood decade.
  9. Adjust each 象 to the person, matter and time asked about.
- **元神位 (resolved; 止觀錄 第十五章 pp.102–104; 欽天 雲中清 p.52):** the palace on the native's birth-year branch. 止觀錄: 來因宮 comes from the year *stem* and carries 氣; 元神位 comes from the year *branch* and carries 質. Weigh them equally. Two people with the same 來因 and an otherwise similar chart but a different 元神位 can differ widely. A 生年 象 or 自化 sitting in the 元神位 is taken early in 用神 selection (§7.4). For 壬子 and 辛丑 natives the 子/丑 palace excluded from 來因 is their 元神位, so read it alongside 寅/卯 (p.92). 欽天 also allows re-laying the 12 palaces from the 元神 palace to study it. The construction is in `anxing-rules.md` §3.3; the engine outputs it as `yuanShen`.

### 6.5 河圖 numbering, 共宗, 六內/六外
- Number palaces in chart order: 命1 兄2 夫3 子4 財5 疾6 遷7 友8 官9 田10 福11(≡1) 父12(≡2).
- 河圖 pairs: 1–6 共宗, 2–7 同道, 3–8 為朋, 4–9 為友, 5–10 同途 → 命–疾, 兄–遷, 夫–友, 子–官, 財–田 (and 福≡1 with 疾, 父≡2 with 遷). (欽天; 止觀錄; 劉金府)
- 梁's "共宗六位" of X = the 6th palace counting from X = X's derived 疾厄 (疾厄 is 命's 共宗六位 = "body"; 田宅 is 財帛's 共宗六位 = "where money is stored"; 子女 is 福德's). (梁若瑜)
- 六內 (self): 命 財 官 (三合) + 疾 田 福; 六外 (others): 兄 夫 子 遷 友 父. 忌 entering 六內 = 得/keeping; entering 六外 = 失/paying out. (劉金府; 止觀錄)
- Adjacent pairs as one unit (欽天): 命兄, 夫子, 財疾, 遷友, 官田, 福父.

### 6.6 Strength ordering
- 自化/破象 strength (學習筆記): same palace > opposite palace > 三合 > 六內 > 河圖/洛書 positions.
- 三合 school flows (王亭之): 同宮 > 對宮 > 三合. (Consistent.)
- 梁's 忌 count: 1 忌 = holding/debt (judge by palace group); 雙忌 = start of breakdown; 三忌 = serious; 四忌 = crisis. Same star with 自化祿 + incoming 忌 (or 自化忌 + incoming 祿) = "祿忌成雙忌/雙祿", a contradiction that "easily breeds grudges".
- 第一本書 weighting: 祿 and 忌 on one theme (same palace, or the palace and its opposite) count as **雙忌**, with two exceptions where "the 祿 is still there": a flying 忌 meeting a **生年祿**, and a **生年祿 meeting a 自化忌** (第一本書 p.19 fn, p.58).

---

## 7. Reading rules by school

### 7.1 紫雲 (三合 base + heavy 四化 stacking)
- Three things to master: 星曜性質, 四化星的變化, 宮位的變化 — all three every time. (紫雲 看盤)
- Palaces show **attitude (意識型態)**, not outcomes; outcomes need **條件輸入** — other people's birth years (太歲入卦) and event years. 兄弟/子女/疾厄/交友/父母 are "naturally given"; 夫妻/財帛/遷移/官祿/福德 "chosen"; 田宅 given at birth but later chosen. (紫雲 看盤)
- 四化 are what make 格局 fire; stack 生年 + 大限 + 流年 (+月/日/時) and find the **重點宮位** (most triggered). 雙祿夾祿 / 三代忌 are the intensity markers. **連祿/連忌** across decades. **緣起緣滅**: 祿 marks the start, 忌 the end. (論命; 論名人; 看盤)
- Uses 大限本宮自化忌 and 忌祿沖 but warns against 化星追踪 (flying 四化 everywhere). (論命; 論田宅)
- Disagrees with 了無居士 (who uses only 祿 and 忌): 權 and 科 still matter. (紫雲 看盤)

### 7.2 欽天四化 (雲中清; 劉金府 is a related 欽天/象數心學 voice)
- Only participating stars count; every 化 is 象 (image) to be read with the palace.
- Each chart is framed by 來因宮 + its 3 related palaces (§6.4).
- **向心 vs 離心:** 離心自化 = the palace's own stem transforms its own star (outflow, self-driven); 向心 = the opposite palace's stem transforms this palace's star (inflow, "他力緣"). Both must be read **with 生年四化** ("自化不管是向心還是離心都要跟生年講").
- **飛宮遇生年，其象必發生.** 禄的平方 (生年祿 + 向心祿 on the same theme) must be balanced by 忌轉忌, which also sets the year. (雲中清 例: buying property out of town)
- 宮位重疊 in three layers (本盤/大限/流年; or 大限/流年/流月) — direct reading of overlays ("大遷疊田宅 + 生年祿 → 在外置產").
- 天干合化 (戊癸→權, 丙辛→忌, 丁壬→科, 乙庚→祿) and 地支六合 appear as secondary tools; treat as advanced/optional.
- 劉金府 adds: 四化 = 四象 (§4); 自化 = 後天人心, a 心象 rather than an event (§6.3); nine canonical 自化 situations (生年+離心, 生年+向心, both, both palaces of a 本對 line, 來因 cases…). He dismisses "化忌棋譜" catalogues (逆水忌, 順水忌, 反弓忌 …) as borrowed jargon of doubtful value.
- **劉金府 定象法 (pp.27–30, 48, 338):** classify the 象 type before flying anything. His ten types are 生年無自化; 生年 + same-kind 自化; 雙象陰陽顛倒; 生年 + different-kind 自化; 宮位物象倒回; 飛宮逢生年; 雙象自化; 雙象自化同類; 單象串連; 連環化忌. His 時空 methods: **過忌法** (a matter runs from entering the 忌's time-space until passing it), **誘殺(發)法**, and **行運法** (including the order of marriages and of children). Most worked detail is in his paid-course outline, so cite these names only.
- **十干 "原生對待" one-liners (劉金府 pp.203–250):**
  - 甲: 廉祿 and 武科 always sit in 三合 (steady accumulation); 破軍權 tempts a big gamble.
  - 丙: 天同祿 and 天機權 always in 三合; 祿權忌 never share a palace, so only 文昌科 can join them ("丙人 need study").
  - 庚: 祿權忌 fall on three consecutive 北系 stars (太陽 武曲 天同), and 太陰 is the only free piece.
  - 辛: both 太陽 and 巨門 transform, and both 昌曲.
  - 癸: all four are 南系 stars, with 貪狼 the only male.
  The anecdotes attached to these are playful; do not quote them as rules.
- **燕回巢 (雲中清 p.53, advanced):** a 化 lands in a palace whose 納音 局 element matches it under the 河圖 assignment: 化權 in a 火局 palace, 化祿 金, 化科 木, 化忌 水. Example: 命宮 化忌 when the chart is 水二局. An optional 欽天 marker.
- **生肖 from lines (雲中清 pp.22–26, 33; 止觀錄 pp.274–275):** the branches of the line where a 化 sits are taken to suggest the zodiac animal of the person involved. A partner shown on the 寅申 line may be a Tiger or a Monkey; 止觀錄 does the same for a father and siblings. This is a 北派 identification habit, so present it only as their claim.

### 7.3 梁若瑜 飛星 (入門篇)
- 命宮 is the absolute 太極: never ignore the 命宮's own 四化 in any question.
- Four 三方 groups: **命三方** (命 財 官) = how one acts/earns ("有為"); **田宅三方** (田 兄 疾) = background, family, savings, health — "收藏/守成"; **福德三方** (福 夫 遷) = temperament, 因緣, luck, marriage — "因果"; **交友三方** (友 父 子) = how one treats others, learning, morals.
- **體/用 and 回歸太極:** the palace you ask about is the 用; the palace its 化 lands in must be read with its *natal* meaning ("兄弟化忌入遷移" = the sibling is plain and straightforward — not "the sibling's 疾厄").
- **自化 = 出 = 消散/輕漫:** 自化祿 "money shown, easily robbed"; 自化忌 "self-dissolving, ends in nothing"; 自化權 "bluster"; 自化科 "drifting". Palace-specific 自化 tables exist for every palace (e.g. 財帛自化忌: cash rarely stays — prefer salary/fees over stock-holding business).
- Signature palace sets for questions (論事手法) — reproduced in `topics.md`.
- 少小看夫妻 / 有為仗遷移 / 晚景倚福德 (childhood via 夫妻, achievement via 遷移 as 果報位, old age via 福德 & 子女).
- **忌入 vs 忌出 (pp.170–171):** 生年忌 in a palace = attachment and effort, "欠X債". Examples: 欠事業債 = workaholic, owner-operator; 欠交友債 = loyal to friends at a cost. A 忌 landing in the *opposite* palace = **忌出**, giving out without keeping. 命忌入遷移 = blunt, unpretentious, not image-conscious. 財帛忌入福德 = spends on what pleases oneself. 夫妻忌入事業 = the spouse's feelings drift into work, so the marriage can become a matter of appearances. 自化忌 = "dissolving without principle"; the person does not learn from experience and repeats mistakes. 自化祿 = easy-going but careless with promises.
- **收藏星入收藏宮 (p.170):** a 忌 entering the 田宅三方 (田 兄 疾) is the one clearly good 忌 placement: effort that gets stored.
- **尽人事 vs 知天命 (p.171):** 命三方 + 田宅三方 are within one's control; 福德三方 + 交友三方 are not.
- **Judging a chart's level (pp.171–174):** use the **田宅三方 as 體** and the 命三方 as 用, because the 田宅三方 is the 共宗 of the 命三方 and the "verdict" position of a life. Great wealth also needs the **福德三方** (共宗 of the 田宅三方) plus 偏財 stars with 祿/權 (廉貞祿, 貪狼祿/權, 破軍祿/權). Example: 田宅 flies 祿 into 遷移 shining on 命, with a 權 from the 福德三方 = 君臣慶會.
- **命忌 vs 福德忌 (p.172):** 命 flying 忌 into a palace = willing attachment that does not feel like suffering. 福德 flying 忌 into a palace = possessive and intolerant love, "因愛成仇"; 梁 links it to crimes of passion. 福德忌 into 遷移 or 父母 = temper shown outwardly, and with 權, combative.
- **劳心 vs 劳力 (p.175):** 忌 into 命 = mental strain; 忌 into 疾厄 = physical strain. 事業忌入疾厄 = long or heavy work. 命忌入疾厄 = cannot sit still.
- **禄轉忌 / 忌轉忌 are required (p.173):** a 生年祿 in 交友 is read by where 交友's 忌 goes. Into the 命三方 = friends bring me benefit. Into the 田宅三方 = a wide, profitable network. With a 生年忌 in 交友: into the 命三方 = stubborn loyalty that keeps losing; into the 田宅三方 = bad company that collapses and leaves a mess.
- **Rejects brightness (pp.176–177):** 飛星 ignores 廟旺利陷 and the 長生 cycle. Its argument is that star "gravity" is always in balance, so there is no 得地/不得地, and 四化 already express the changes. This is why 飛星 readings never cite brightness.
- Bad-time warning: a chain of 忌 entering the 大限命 and then the 流年命 marks a year of rash moves — "吉凶休咎生乎動; 保守無動當無吉凶" (his 32-year-old case).

### 7.4 北派河洛 (楚天雲闊《止觀錄》)
- 宮·星·化 三位一體; **權/科/忌 are the 用神** (祿 is treated as origin).
- 河圖 numbers: 生數 (體) 忌1 權2 科3 祿4; 成數 (用) 忌6 權7 科8 祿9. Pairs: **祿忌一組 (金水)** — cause and effect, matter; **權科一組 (木火)** — change and continuity, spirit. Normal following: **祿隨忌走, 科隨權走**; reverse following (忌隨祿走, 權隨科走) occurs when a 生年 象 is doubled by a 自化 of the same kind (動引靜).
- 自化 split into 向心 (他力緣, 本對 line) and 離心 (自力緣); judge them relatively (聚散/盈虛), not absolutely.
- Principles: 象要依宮而立; 象言本對往來 (always read a palace with its opposite); 單象不成物，雙象成物對; 兩象數平衡.
- 來因宮 nine rules (§6.4); 來因宮 and **元神位 (the birth-year-branch palace, confirmed in 止觀錄 p.102 and 欽天 雲中清 p.52)** weighed equally (§6.4).
- **核心用神 selection (第伍篇 pp.264–272):** the 用神 here is the 象 that runs through the whole chart and points at the native.
  1. Gender first: a man takes male stars, a woman female stars (lists in `stars.md` §2.1). The same chart therefore reads differently for each sex, which a pure 飛宮 method cannot show.
  2. First choice: a 生年 象 plus a same-kind 自化 on the 來因 本對 line, especially a double 生年 象 that pairs a male and a female star. Example: a 己 year with 天梁科 + 文曲忌 at 巳, each 離心 自化. Men read 科 first, women 忌 first; both read the 科忌 pair.
  3. If the line holds only opposite-gender stars, switch to the same-group partner 象. A 癸 woman with 貪狼忌 on the line reads 破軍祿; a 癸 man with 破軍祿 reads 貪狼.
  4. Next: 自化 alone on the 來因 line; then a double 生年 象 elsewhere; then the **元神位**; then 命. If 命 is empty, use 遷移 ("定位在外").
  5. A 用神 in 六內 = the native has their own values. In 六外 = the native follows that palace's people (用神 in 交友: "gains and losses through friends").
  6. A 生年 pair that never moves (no 自化) is an idle 神 (閑神); prefer one that moves.
  7. A 用神 can be strong or weak, continuous or broken, and can change over life.
- **化象回路 八心要 (第陸篇 pp.276–295), very advanced:**
  - 內外: 六外→六內 = gain, 六內→六外 = loss. A 祿→忌 path is *broken* if a 離心忌 sits on the way (p.278).
  - 向離: 向心 = inner circuit, 離心 = outer circuit.
  - 分合: 串聯 = joining, 反背 = splitting; either can turn.
  - 順逆: the direction decides which 大限 the circuit runs through.
  - 前後: a 自化 that comes before the 生年 象 in time order = 前置, after it = 延後.
  - 遠近, 親疏, 主從.
  This is a 河洛-only method; cite it only to 河洛 practitioners.
- **解盤五段疊套法 (pp.296–322, a "storyboard" dissection):**
  1. 來因宮 and where the four 生年 象 land, on the bare chart.
  2. The innate positions of male and female stars (preparing the 用神).
  3. All 自化 (向心/離心), grouped by 類聚 and 反背, with each 象態 classified.
  4. Fix the question's theme and the native's core 用神 (宮·星·化 synthesis).
  5. Trace the 化象回路 to fix timing (時空) and the concrete things and people (物相).
  The book works three charts through this on pp.298–322.
- 20+ 自化 pattern types (同宮異向, 同干異向, 向性反背, 破象 …) — highly technical; cite only if the user is a 河洛 practitioner.

### 7.5 Modern 自化/破象 notes (學習筆記)
- **破象:** 生年X with a same-kind (or same-group) 自化 in a related palace damages that area; strength by distance (§6.6). Example: 生年科 in 財帛 + 官祿 自化科 → trouble/emotional drag on the 命 三合 matters.
- **自化 meeting a 生年 化 on the same star (pp.211–220):** the notes call a same-kind or same-group pairing "過之為病" (one is right, two is a sickness). Examples: 官祿 生年權 + 自化科 → demotion to a deputy; 生年祿 + 自化忌 → a pay cut. A same-star pair from different groups adds up instead ("質 + 能 = 量"): 生年權 + 自化祿 → conditions for a business. A linked (串聯) second 自化 can restore balance ("現象平衡論", p.13). This differs from 劉金府's "same group closes, different group spreads" (§6.3), so label which you use.
- **忌自化忌** (生年忌 + 自化忌 on the same star): in 六外 palaces, achievement is hard and a business tends to fail; in 六內, large swings of gain and loss (p.193). The notes' **"最禁忌"** (p.283): 忌自化忌 (especially in 六外); 忌 in 遷移 striking 命; 忌 in 父母 striking 疾厄. These mean "more hardship and setbacks in life". Their cases: a naval officer with 天同忌自化忌 in 官祿 who was frozen in rank for ten years with a marriage of long separations; a builder with it in 福德 who made and lost fortunes three times; a woman with 武曲忌自化忌 in 福德 who had nasal cancer.
- Uses 河圖 (1–6 …) and 洛書 (2–8 易位, 4–6 合天心, 6–8 為足) palace relations.
- Body-zone mapping of 忌沖 (upper/middle/lower body by palace) appears in these notes. It is a 學習筆記 convention; attribute it if you cite it.

### 7.6 飛星 化入 catalogue (梁若瑜 "十二宮六七二象", pp.22–169)
梁 gives short keyword readings for every ordered palace pair (化出 → 化入) and each of 祿/權/科/忌. The pages cover 生年四化 in each palace (pp.22–35; summarised in §5.1); pairs inside each triad (命三方 pp.36ff, 田宅三方, 福德三方, 交友三方); pairs between triads (to p.169); and a 自化 table for every palace. Use the book for the full set. Reading habits that apply to all of them: name the pair in natal palace names; read the 化入 palace with its *natal* meaning (回歸太極); and when a 祿 is met by 權 the opening widens, by 科 it lasts, and by 忌 it is "earned the hard way". Representative entries, paraphrased:

| Pair | 祿 (化祿入) | 忌 (化忌入) |
|---|---|---|
| 命 → 事業 | finds work one enjoys and enjoys working, but may lack drive or switch jobs; sociable spouse; with 桃花 stars, watch for an affair (p.36) | dedicated, focused, hard-working (p.38) |
| 事業 → 命 | lucky at work, easy openings and promotion; suits business or performance-linked pay (p.37) | overwork and pressure; "欠事業債" (p.39) |
| 命 → 財帛 / 財帛 → 命 | has an affinity with money (not necessarily rich) / income comes easily, not all self-earned (p.39) | loves money and calculates, works hard for it / "blood-and-sweat money" or thin margins; a fixed salary suits best (pp.40–41) |
| 財帛 ↔ 事業 | business flows and capital turns over fast (p.41) | avoid capital-heavy, slow-return trades; small, stock-free or service businesses suit (p.42) |
| 財帛 → 田宅 / 田宅 → 財帛 | steady income that benefits the household / family background eases cash, with little planning (p.76) | thrift and saving, the steady salaried pattern / leaks, debt and loan pressure (pp.77–78) |
| 田宅 ↔ 交友 | lively household and many visitors; friends with means (p.153) | outflow and loss of assets / bad company eating into wealth; secure the home against theft (p.154) |
| 命 → 夫妻 / 夫妻 → 命 | respects the partner, good communication, early romance / a good spouse, and things go smoothly after marriage (pp.89–90) | devoted to the partner; in a weak chart, infatuation that wrecks a family / a stubborn, interfering partner, or a marriage "owed" (p.91) |
| 夫妻 ↔ 福德 | the relationship brings happiness (p.46) | 福德忌入夫妻: possessive love that can turn to hatred; 夫妻忌入福德: an "ill-fated" match that brings pain (p.47) |
| 夫妻 → 財帛 / 財帛 → 夫妻 | partners don't quarrel over money; a harmonious match (p.95) | "貧賤夫妻百事哀" / a flat marriage, keep finances separate (p.96) |
| 命 → 疾厄 | sedentary, gains weight, little drive (p.74) | restless and hands-on, can't sit still (p.75) |
| 疾厄 → 命 | easy-going life without burdens (p.75) | busy and under pressure, "劳碌命" (p.76) |
| 疾厄 → 田宅 / 兄弟 | a peaceful home (p.56) | long-standing illness and low mood, a stay-at-home / weak constitution and lasting ailments that need steady care (pp.57–58) |
| 遷移 → 福德 | carefree, fond of travel (p.48) | odd fixations that trap the person; prone to accidents, illness and a shortened life; avoid gambling (p.49) |
| 子女 ↔ 遷移 | children are well liked and turn out well (p.151) | 子女忌入遷移: children far away or seldom at home, or "子息空虛" (p.152) |
| 子女 ↔ 交友 | gets on with the children's friends (p.63) | children fall in with bad company; partnerships that don't pay (p.64) |
| 疾厄 ↔ 子女 | — | 疾厄忌入子女: impatient and restless, a life of ups and downs, a family that splits up; watch for early ageing, and "容易死亡" when the 運限 is poor. 子女忌入疾厄: children cling, are sickly or restless when small but grow independent; accidents or "業力病" when 雙忌 or more; partnerships wear one out (p.169) |

These are 飛星 single-flight readings. As with §5.1, collisions with 生年 化 and 自化 can change them, so combine them with §6.6 and §7.3.

---

## 8. Comparison and when to use which

| Question type | Best primary method | Why | Add as second opinion |
|---|---|---|---|
| Personality, talents, overall life quality | 三合/中州 (星系 + 三方四正 + 格局 + brightness) | richest, best-attested star texts; engine-native | 生年四化 placement; 來因宮 as "life frame" |
| Decade/year forecast | 中州 mechanics (大限/流年 + 流曜) + 紫雲 四化 stacking | clear layer rules, tested cases | 飛星 overlays (疊宮) and 忌轉忌 for timing |
| Relationship with a specific person | 紫雲 太歲入卦 (needs their birth year) | only method that inputs the other person | 飛星 夫妻/交友/子女 flights |
| "Why does X keep happening between two life areas?" (money leaks into family; work drains health) | 飛星 宮干飛化 + 忌沖 + chains | designed for palace-to-palace causality | 中州 check: do the star groups agree? |
| Property buy/sell, partnership start/end | 紫雲 (重點宮位, 忌祿沖=sell, 緣起緣滅) | worked cases in 論田宅/論事業 | 欽天 疊宮 + 忌轉忌 for the year |
| Health questions | 中州 疾厄 groups (`star-in-palace.md`) + 紫雲 五行 凶格 with parents' data (`topics.md` §8) | the most detailed, best-attested disease material; timing via the 病星 method (`timing.md` §8) | 飛星 illness/death palace sets (梁 pp.16–17), 欽天 生年忌 in 疾厄/福德 (§5.1); label the school. Policy: report the books' readings; reference-only reminder and "consult a doctor"; no treatment advice |

Strengths & weaknesses:
- **三合/中州:** + deep, consistent star semantics; + 借星安宮, 星曜互涉, 見星尋偶 rules; − weaker at specifying *mechanism between areas*; 王亭之 opposes multiplying palace 四化. 
- **紫雲:** + empirical, case-heavy, anti-mystical; + people & event inputs; − depends on knowing others' birth years; method spread over many case books (OCR-heavy).
- **飛星/欽天:** + explicit causal arrows, crisp yes/no style rules; + timing via chains; ignores brightness and the 長生 cycle by design (梁若瑜 pp.176–177); − combinatorial explosion (12 palaces × 4 化 + chains + 3 layers), easy to find a story for anything; requires a 四化 table choice that changes results; − several teaching symbolisms conflict (§4).
- **河洛:** + elegant numerical theory (河圖) for 自化; − most abstract; least checkable; vocabulary heavy.

Default policy for this agent:
1. Base reading on 三合/中州 (the engine's native model) plus 生年/大限/流年 四化 stacking (shared by all schools).
2. Bring in 飛星/欽天 only when (a) the user asks, or (b) the question is about causal links between two areas and the engine supplies palace stems. **Label it**: "In the 飛星 (flying-star) method…".
3. Never merge contradictory conclusions silently; if 中州 says "supportive" and a 飛星 chain says "loss", report both with their mechanisms and weight the one with more layer agreement.
4. Keep 河洛/破象 vocabulary for users who already speak it.

---

## 9. Synthesis rules and pitfalls

Rules:
- **Start with 生年四化** (where are 祿/權/科/忌; what do they 沖?). This is common ground for every school.
- **One 化 = theme; agreement = event.** Prefer conclusions supported by two methods or two layers.
- **Always read 本對 (the opposite palace)** — 中州 (對宮 borrowing, 拱照), 紫雲 (忌沖), 河洛 (象言本對往來) all insist on it.
- **Translate everything back to plain life areas** (梁's 回歸太極): the user wants "work vs family", not "官祿忌入田宅沖子女".
- **State the table and school** whenever 戊/庚/壬 are involved.

Pitfalls:
- Reading a 自化 as automatically bad (it is "loosening/dispersal"; 自化祿 can be generosity or easy cash).
- Treating a 自化 as an event: 劉金府 calls it a 心象 (a leaning); only 生年 象 obey "有其象必有其物".
- Treating every 忌 as loss: 忌 in 六內 is often "keeping"; 忌 in 命 can be dedication.
- Infinite chains: cap at 2–3 hops; stop when you hit a 生年 化 (that's the signal).
- Double counting: 大限四化 *is* a 宮干四化 (of the 大限 palace) — don't add it twice when also running natal 飛化.
- Using derived palaces ("the spouse's 財帛 = my 疾厄") as if they were literal — useful hypotheses in 飛星, explicitly rejected by 中州.
- Mixing schools' body maps without labels: the 學習筆記 "權 = tumour, 祿 = blood, 忌 = necrosis" scheme (p.175) and 梁's 星曜 organ list are school-specific; say whose mapping a health reading uses (`topics.md` §8).

Example phrasing:
- "In the flying-star reading, your 財帛 palace's 化忌 lands in 夫妻 and strikes 官祿: money matters and the relationship are entangled, and work pays the price when they clash. The standard (中州) reading of the same chart doesn't show a strong conflict, so treat this as a pattern to watch, not a verdict."
- "Your 來因宮 is 官祿: by the 欽天 method, work is the frame through which most of life's opportunities and obligations arrive."

---

## 10. Sources

| Tag | Book | Local file (text extraction) |
|---|---|---|
| 全書 | 紫微斗數全書 (陳希夷) — 四化訣, 化祿/權/科/忌 entries; §31 year tables (庚 evidence); docx `578585251-紫微斗數全書.txt` (family B) | `text-zw/紫微斗数全书 - 陈希夷.md.txt`; editions: `紫微斗数全书（原本）.md.txt`, `紫微斗数全书（命理学必读经典）.md.txt`, `573250495-紫微斗数全书.pdf.txt` |
| 王亭之 初級 | 中州派紫微斗數初級講義 — 安四化星訣 | `text-zw/503197062-王亭之-中州派紫微斗数初级讲义.pdf.txt` |
| 王亭之 安星推斷 | 安星法及推斷實例 — 四化訣, 五虎遁宮干, 推斷法前言 (critique of 各宮四化) | `text-zw/安星法及推断实例.md.txt` |
| 王亭之 深造上 | 中州派深造講義上 — 四化五行, 叠祿/叠權, 移植 example pp.88–89 | `text-zw/910674556-王亭之-中州派紫微斗数深造讲义-上.pdf.txt` |
| 紫雲 看盤 | 紫雲派 斗數基礎技法講義 (看盤方法) | `text-zw/782030223-紫云派看盘方法-….pdf.txt` |
| 紫雲 論命 / 論田宅 / 論名人 | 紫雲《斗數論命》《斗數論田宅》《斗數論名人》 | `text-zw/790406498-紫雲-斗數論命.pdf.txt`, `773899826-紫云-斗数论田宅-….pdf.txt`, `744480828-509A紫云-斗数论名人.pdf.txt` |
| 欽天 雲中清 | 欽天紫微斗數基礎 (雲中清 lectures) — 來因宮, 向心/離心, 共宗, 宮位重疊, 忌轉忌 | `text-zw/757888899-钦天紫微斗数基础云中清老师讲义.pdf.txt` |
| 劉金府 | 劉金府《紫微斗數體系文檔》(欽天四化/象數心學) | `text-zw/824157104-刘金府-紫微斗数体系文档.pdf.txt` |
| 梁若瑜 | 梁若瑜《飛星紫微斗數 入門篇》 | `text-zw/724961021-梁若瑜-飞星紫微斗数-入门篇.pdf.txt` |
| 止觀錄 | 楚天雲闊《北派河洛紫微斗數止觀錄》 | `text-zw/868751232-北派河洛紫微斗数止观录-简体版.pdf.txt` |
| 學習筆記 | 《紫微斗數學習參考筆記》(modern 自化/破象) | `text-zw/900706512-紫微斗数学习参考笔记-1-347.pdf.txt` |
| 第一本書 | 許銓仁《紫微斗數第一本書》(飛星; 祿忌 = 雙忌 and its exceptions, p.19 fn, p.58; 六體/六用 p.24) | `text-cn/ziwei/708086865-紫微斗数第一本书-….txt` |

Page numbers cited in this file are PDF pages of the page-aware texts in `.cache/text-cn/ziwei/` (same basenames, `.txt`). 劉金府 = `824157104-…` (定象法 pp.27–30; 生年四化 × 12 palaces pp.70–84; 原生對待 pp.203–250; 菜鳥心經 pp.645–647). 止觀錄 = `868751232-…` (來因 nine rules pp.97–101; 元神位 pp.102–104; 核心用神 pp.264–272; 八心要 pp.276–295; 五段疊套法 pp.296–322). 梁若瑜 = `724961021-…` (化入 catalogue pp.22–169; essays pp.170–177). 雲中清 = `757888899-…` (化氣/在數 pp.51–52; 燕回巢 p.53; 命疾 gifts p.54).

Source notes: 雲中清's text is a transcription of audio lectures (colloquial, some garbling). 紫雲 PDFs interleave columns — rules quoted here come from readable runs. The 戊干 "陽" reading in 王亭之 appears in two independent extractions but conflicts with every other source; unverified against a print copy.
