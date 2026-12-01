# 奇門遁甲 Symbols — 九宮 · 八門 · 九星 · 八神 · 三奇六儀 · 地支 · 長生

> **Use this file when** you need the meaning, element, strength or 類象 (symbolic correspondences) of any
> component on a 奇門 chart: a palace, gate, star, deity, stem or branch. It gives you the "vocabulary".
> For the *grammar* (what a combination means: 十干克應, 八門克應, 吉格/凶格 and their exact conditions)
> see `patterns.md`. All tables are for **時家奇門, 轉盤 (rotating plate)** unless marked. Where 飛盤 or
> the Taiwanese 陰盤 school differ, this is flagged.

## Contents
1. The four layers and how to read a palace
2. 九宮 (Nine Palaces): 洛書, 卦, direction, 五行, branches, season, people, body, objects; §2.4 body zones and
   李聖湘's palace-with-四害 lists (health, fertility, death, prison)
3. 五行 strength (旺相休囚死) by month
4. 八門 (Eight Gates): nature, 五行, 吉凶, seasonal strength, gate-in-palace table (伏吟/反吟/入墓/迫/制/和/義),
   法竅 gate-in-palace verdicts (主客), uses, 類象; §4.5 arrivals, occupations, family, weather, the four corner doors
5. 九星 (Nine Stars): nature, 吉凶 schemes, the 烟波 旺相休囚廢 rule and its variants, 類象; §5.4 stars as people
6. 八神 (Eight Deities) and the 九神 variant; §6.3 what "值符" and "天乙" mean in the books
7. 十天干: 三奇六儀, 遁甲, 旬空, titles, body, people/things 類象, 合/沖; §7.5 other stem layers (quick reading,
   roles, kin variant, 六儀所主, weather, 分野)
8. 十二地支: 類象 (with deity modifiers), 六情, 刑沖合害
9. 長生十二宮 (twelve life stages) of the stems in each palace
10. How to weigh and synthesize; pitfalls
11. Reading stark symbols (death, illness, prison) — policy
12. Sources

---

## 1. The four layers and how to read a palace

| Layer | Name | Moves? | What it stands for | Main reading use |
|---|---|---|---|---|
| 地盤 (earth plate) | 九宮 + 地盤 三奇六儀 | Palaces fixed; the 地盤 stems fixed for the whole 局 (60 hours) | 地利, place, the *host* (主), the static/inner situation | Direction, 主客 (地盤 = 主) |
| 天盤 (heaven plate) | 九星 + 天盤 三奇六儀 | Rotates each hour (值符 follows the 時干) | 天時, the *guest* (客), the active/outer factor, temperament | "大事看星"; personality of the person signified |
| 人盤 (human plate) | 八門 | Rotates (值使 follows the hour) | 人事, action, the "door" through which the matter happens | "緩從門": choose action/direction by gate |
| 神盤 (deity plate) | 八神 (or 九神) | Rotates with 值符 (陽順陰逆) | Hidden/supernatural helpers or hindrances, mood, method | "急則從神": in emergencies follow the 值符 |

(張 神奇 ch.2 §7, ch.6; 唐頤 吉凶 ch.4 §1)

- **"A 加 B"** always means *A on the upper (moving) plate sitting over B on the lower plate in the same palace*.
  Upper = 客 (guest, the active side), lower = 主 (host). (張 神奇 ch.6 §3; 全書 主客歌)
- **甲 is never shown**: each 甲 hides under its 六儀 (甲子→戊, 甲戌→己, 甲申→庚, 甲午→辛, 甲辰→壬,
  甲寅→癸). When a 年/月/日/時 stem is 甲, read the 儀 of that pillar's 旬 (e.g. 甲申日 → its stem is
  read as 庚). (全書 伏干格 example; 唐頤 吉凶 §5 奇儀)
- **Center (中五)**: in 轉盤 the 天禽 star and the 中宮 地盤 stem are lodged (寄) in another palace, so one
  palace shows **two 天盤 stems / two stars**. Default 寄坤二 (張 神奇, 開悟; validated engine). 法竅 飛盤
  draws 陽遁 寄艮八 / 陰遁 寄坤二; some authors argue 寄四維. Read *both* stems of a doubled palace.
  (MANIFEST #7, #12)

---

## 2. 九宮 — the Nine Palaces

### 2.1 Core table

| 宮 | 卦 | 後天數 / 先天數 | Direction | 五行 | Branches in palace | 45-day season (八節) | Home star | Home gate | Family | Body (卦 / 九宮位) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 坎 ☵ | 1 / 6 | N | 水 | 子 | 冬至–大寒 (11th month) | 天蓬 | 休門 | 中男 | 腎、膀胱、耳、血、泌尿生殖 / — |
| 2 | 坤 ☷ | 2 / 8 | SW | 土 | 未、申 | 立秋–白露 (6–7th) | 天芮 | 死門 | 母、老婦 | 腹、脾胃、肌肉 / 右肩 |
| 3 | 震 ☳ | 3 / 4 | E | 木 | 卯 | 春分–穀雨 (2nd) | 天沖 | 傷門 | 長男 | 足、肝膽 / 左脅 |
| 4 | 巽 ☴ | 4 / 5 | SE | 木 | 辰、巳 | 立夏–芒種 (3–4th) | 天輔 | 杜門 | 長女 | 股、膽、氣管、神經 / 左肩 |
| 5 | 中 | 5 | Center | 土 | (戊己) | — | 天禽 (寄) | (none) | — | — |
| 6 | 乾 ☰ | 6 / 1 | NW | 金 | 戌、亥 | 立冬–大雪 (9–10th) | 天心 | 開門 | 父、老翁 | 頭、肺、骨 / 右腿 |
| 7 | 兌 ☱ | 7 / 2 | W | 金 | 酉 | 秋分–霜降 (8th) | 天柱 | 驚門 | 少女 | 口、舌、牙、咽喉 / 右脅 |
| 8 | 艮 ☶ | 8 / 7 | NE | 土 | 丑、寅 | 立春–驚蟄 (12th–1st) | 天任 | 生門 | 少男 | 手指、鼻、背、關節 / 左腿 |
| 9 | 離 ☲ | 9 / 3 | S | 火 | 午 | 夏至–大暑 (5th) | 天英 | 景門 | 中女 | 眼、心、小腸 / 頭 |

(張 神奇 ch.4 §1; 唐頤 吉凶 ch.3 §1; 李羽宸 陰盤 ch.2) — "九宮位" body: 洛書「戴九履一，左三右七，
二四為肩，六八為足」 laid on the body (head at 9). Both the 卦 body and the 九宮位 body are used; for an
injury/side question prefer the 九宮位 (left/right), for an organ question prefer the 卦 (張 神奇 ch.4).

**Pitfall — two numbering systems.** 後天 (King Wen, Luoshu) numbers are the palace numbers; 先天 numbers
(乾1 兌2 離3 震4 巽5 坎6 艮7 坤8) appear in 數 (quantity/timing) readings. 五行 numbers (水1·6, 火2·7,
木3·8, 金4·9, 土5·10) are a third set. Say which one you use. (張 神奇 ch.4)

### 2.2 類象 per palace (people, places, objects) — condensed

| 宮 | People (social) | Places | Objects | Weather / misc |
|---|---|---|---|---|
| 乾6 | Head of state/organisation, father, elder, official, famous person | Capital, big city, high ground, government office | Metal, jewels, round/hard things, mirrors, hats | Ice/hail; colours white/deep red; taste pungent |
| 坤2 | Mother, wife of a leader, the masses/staff, rural folk, timid or stingy people | Fields, countryside, flat ground, lowest floor | Earthenware, cement, grain, cloth, square/soft things, cooking pots, big vehicles | Overcast, fog; yellow/black; sweet |
| 震3 | Eldest son, second-in-command, drivers, athletes, police/military, activists | Factories, stations, airports, concert/dance halls, markets, forests | Wood/bamboo, musical instruments, phones, vehicles, fireworks, clocks | Thunder, earthquakes; green; sour |
| 巽4 | Eldest daughter, teachers, technicians, merchants, craftspeople, clergy, freelancers | Post office, pipes/lines, corridors, temples, grassland | Timber, fibre, rope, fans, aircraft/balloons, incense, feathers | Wind/typhoon; green/blue |
| 坎1 | Middle son, sailors, doctors, lawyers, thieves/fugitives, drinkers, labourers | Rivers, lakes, wells, sewers, bars, baths, basements, dark rooms | Oil, wine, vinegar, drinks, medicine, wheels, refrigeration | Rain, frost, dew; black; salty |
| 離9 | Middle daughter, beauties, writers, artists, actors, editors, inspectors | Sunny/famous places, cinemas, TV stations, libraries, print shops | Documents, contracts, letters, books, screens, cameras, cosmetics, lamps | Sunny, heat, drought, rainbows; red/purple; bitter |
| 艮8 | Youngest son, children, builders, guards/doorkeepers, miners, jailers, bankers | Mountains, embankments, houses, warehouses, prisons, banks, tombs, temples | Rocks, walls, steps, doors, tables, beds, steles | Cloud, mist; yellow/brown; sweet |
| 兌7 | Youngest daughter, speakers, lecturers, translators, singers, diviners, matchmakers, dentists/surgeons | Marshes, ponds, valleys, meeting rooms, restaurants, ruins, holes | Mouth-shaped vessels, knives/scissors, toys, broken things | Drizzle, low pressure; white/red; pungent |

(Condensed from 張 神奇 ch.4 §1; 唐頤 吉凶 ch.3 §1.) Use them for "who/what/where" in a 用神's palace.

### 2.3 Other palace attributes
- **內盤/外盤 (inner/outer)**: 陽遁 — 1, 8, 3, 4 are 內 (near, fast); 9, 2, 7, 6 are 外 (far, slow). 陰遁
  reversed. Used for distance/speed and 應期 (timing). (張 神奇 ch.6 §4)
- **Palace strength**: a palace is strong in its own season (e.g. 坎 in winter) — standard 五行 rule, §3.
  李羽宸 states it as 生我為旺, 比和為相 for palaces (a school variant of the wording). (李羽宸 陰盤 ch.5 §5)
- **Branch in palace** drives 擊刑 (§7), 入墓 (§9), 驛馬 and 空亡 (the 旬空 branches fall in palaces:
  戌亥→乾6, 申酉→坤2/兌7, 午未→離9/坤2, 辰巳→巽4, 寅卯→艮8/震3, 子丑→坎1/艮8).

### 2.4 Palaces in health questions — body zones and the 陰盤 palace lists
**Body zones** (張 神奇 pp.176–177; 秘笈 占何病症 pp.32–33; the full disease reading is `topics.md` §4.3): 離 head,
eyes, face / heart, brain vessels · 坤 right ear/arm, skin / spleen, stomach · 巽 left ear/arm, hair / liver,
gallbladder, vessels · 震 left flank, feet / liver, left lung · 兌 right flank, mouth, teeth / lungs, trachea · 艮 left
leg, nose / stomach, intestines · 乾 right leg, head / spine, bones, large intestine · 坎 genitals / kidneys,
bladder, endocrine. 李聖湘 (p.181) also groups 巽/離/坤 as "the head" (戊 in 巽 = left cheek, in 坤 = right; 癸 in 巽 =
left eye) and lets the whole board stand for one organ when the question is about that organ.

**[陰] 李聖湘's palace-with-四害 associations** (陰盤道法奇門 pp.122–124): what a palace means when it carries 四害.
One teacher's free association (he builds some on sound puns); label it and don't merge it into the classical
palace table.
| 宮 (typical symbols) | Love / family | Health | Other |
|---|---|---|---|
| 巽4 (輔 杜 乙 蛇 丁) | 壬/癸: men's passion, women's tears; early romance | nervous system (乙, 蛇, 杜); blood, infection, lymph, thyroid (壬, 癸, 辛 = virus); "possession", poor sleep (蛇) | 文昌: a rebellious child; problems at ages 1, 4, 7 → "look at the ancestral grave"; 風水, clothes, crafts |
| 離9 (英 景 丙 丁 辛 休) | divorce, separation | kidney weakness/stones (休+辛); hospital stays (elderly heart/brain, eyes) | renovation; job transfer; **death**, leaving, flight, fugitives |
| 坤2 (芮 死 己 符 癸 傷 杜) | marriage and family, mother-in-law tensions | the **fertility palace**: infertility, gynaecological illness, miscarriage ("因果"); the mother or family ill; heart/brain, tumours, diabetes, stomach, head | the second-in-command; many/old/long; 己 + 死 = a grave site; a messy place |
| 兌7 (柱 驚 辛 景) | petty marital quarrels; 桃花 | lungs, mouth, teeth, throat | temper; drink-driving; gossip and money loss |
| 乾6 (心 開 庚 乙 丙 戊 景) | the father | heart/brain vessels, head, lungs, large intestine | banks, loans (乾 or 戊); career and money problems |
| 坎1 (蓬 休 壬 癸 生 死) | 桃花, pleasure | the second **fertility palace**: pregnancy; gynaecological illness, fibroids, urinary tract, kidney stones, cold constitution, diabetes, prostate; with 庚 + void + 四害 → spreading, **death information**; miscarriage | confusion at work; being conned; petty theft |
| 艮8 (任 生 丁 己 庚 傷 杜) | — | road accidents, injuries, accidents; **malignant illness**; dumbness or stammer; stomach | gangs, fights, prison and lawsuits; profit and interest; students, children |
| 震3 (冲 傷 戊 驚 開 甲) | — | men's liver, stomach | career, fame, graft, fights, lawsuits and **prison** (also check the 太歲); a hyperactive son (a daughter → 巽) |

---

## 3. 五行 strength (旺相休囚死) by month

Standard rule (used for **gates, stems, palaces**): 當令者旺, 令生者相 (season produces it),
生令者休 (it produces the season), 克令者囚 (it controls the season), 令克者死 (season controls it).

| Month branch (season) | 木 | 火 | 土 | 金 | 水 |
|---|---|---|---|---|---|
| 寅卯 (spring) | 旺 | 相 | 死 | 囚 | 休 |
| 巳午 (summer) | 休 | 旺 | 相 | 死 | 囚 |
| 辰未戌丑 (四季 earth months) | 囚 | 休 | 旺 | 相 | 死 |
| 申酉 (autumn) | 死 | 囚 | 休 | 旺 | 相 |
| 亥子 (winter) | 相 | 死 | 囚 | 休 | 旺 |

(張 神奇 ch.4 §3 gate list; 唐頤 吉凶 ch.2 §2) **Stars use a different rule** — see §5.3.

---

## 4. 八門 — the Eight Gates (人盤)

### 4.1 Summary

| Gate | Home | 五行 | Tone | Classical "use" (八門用事歌) | Core meaning |
|---|---|---|---|---|---|
| 休門 | 坎1 | 水 | 吉 | 休門見貴最為良 — meet superiors/VIPs | Rest, recuperation, leisure, family/relationships, retirees, civil servants |
| 生門 | 艮8 | 土 | 大吉 | 欲求財利往生方 — profit/business | Growth, profit, property/real estate, livelihood, "being alive" |
| 傷門 | 震3 | 木 | 凶 | 傷門搏鬥能捉賊 — fighting, catching thieves, debt collecting | Injury, damage, conflict, competition, vehicles, gambling |
| 杜門 | 巽4 | 木 | 小凶/中平 | 杜門無事好逃藏 — hiding, avoiding trouble | Blockage, closure, secrecy, technical/specialist work, security services |
| 景門 | 離9 | 火 | 小吉/中平 | 景門飲酒好思量 — banquets, planning | Brightness, documents/exams, plans, publicity, banquets, blood-light (血光) |
| 死門 | 坤2 | 土 | 凶 | 葬獵須知死路強 — funerals, hunting | Ending, stagnation, land/graves, fixed assets, the inert |
| 驚門 | 兌7 | 金 | 凶 | 驚門官訟是非多 — lawsuits, quarrels | Alarm, fright, disputes, litigation, speech, lawyers/teachers |
| 開門 | 乾6 | 金 | 大吉 | 征戰遠行開門吉 — campaigns, travel | Opening, job/workplace, public matters, starting, surgery (開刀), promotion |

Classical tiers: 開休生 = 三吉門; 死驚傷 = 三凶門; 杜景 = 中平 (張 神奇 ch.4 §3; 唐頤 吉凶 ch.3 §2; 秘笈 烟波
「八門若遇開休生，諸事逢之皆稱情」). 張 rewrote the 八門執事歌 slightly; the version above is his.

### 4.2 Seasonal strength of the gates

| Gate (五行) | 旺 | 相 | 休 | 囚 | 死 |
|---|---|---|---|---|---|
| 休 (水) | 冬 (esp. 子月) | 秋 | 春 | 夏 | 四季月 |
| 生 / 死 (土) | 四季月 (生: esp. 丑寅; 死: esp. 未申) | 夏 | 秋 | 冬 | 春 |
| 傷 / 杜 (木) | 春 (傷: esp. 卯; 杜: esp. 辰巳) | 冬 | 夏 | 四季月 | 秋 |
| 景 (火) | 夏 (esp. 午) | 春 | 四季月 | 秋 | 冬 |
| 驚 / 開 (金) | 秋 (驚: esp. 酉; 開: esp. 戌亥) | 四季月 | 冬 | 春 | 夏 |

(張 神奇 ch.4 §3; 唐頤 吉凶 ch.3 §2.) The "esp." month is the gate's own 八節 window — some practitioners
weight a gate most strongly in its home 45-day period. **OCR/text note:** 張's 死門 line reads 旺於秋季 —
an error; 唐頤 (same text) reads 旺於四季月, which matches the rule. 李羽宸 applies the same 旺相休囚死
both to the month (time) and to the palace element (space). (李羽宸 陰盤 ch.5 §3)
**Variant (法竅 論生死二門 p.91, quoting 奇門大成):** 「生旺於春，死旺於秋冬」 — the two earth gates peak in different
seasons. 法竅's own gate essays (p.62, 64) still say both are 旺 in the 四季 months, so the book is split; default
to the table above and mention the variant when 生/死 strength decides a reading.

### 4.3 Gate-in-palace table (門 vs 宮)

Definitions (烟波「宮制其門不為迫，門制其宮是迫雄」; 張 神奇 ch.5 §4; 經典 迫制和義格):
**迫** = gate's element controls the palace (門克宮) · **制** = palace controls the gate (宮克門, "受制/受克") ·
**和** = gate produces palace (門生宮, a drain on the gate) · **義** = palace produces gate (宮生門, gate is fed) ·
**伏吟** = gate in its home palace · **反吟** = gate in the opposite palace · **入墓** = palace holds the
gate-element's 墓 branch (水土墓辰→巽4, 木墓未→坤2, 火墓戌→乾6, 金墓丑→艮8).

| Gate ↓ / Palace → | 坎1 水 | 坤2 土 | 震3 木 | 巽4 木 | 乾6 金 | 兌7 金 | 艮8 土 | 離9 火 |
|---|---|---|---|---|---|---|---|---|
| 休 水 | 伏吟 | 制 | 和 | 和·入墓 | 義 | 義 | 制 | **迫**·反吟 |
| 生 土 | **迫** | 比和·反吟 | 制 | 制·入墓 | 和 | 和 | 伏吟 | 義 |
| 傷 木 | 義 | **迫**·入墓 | 伏吟 | 比和 | 制 | 制·反吟 | **迫** | 和 |
| 杜 木 | 義 | **迫**·入墓 | 比和 | 伏吟 | 制·反吟 | 制 | **迫** | 和 |
| 景 火 | 制·反吟 | 和 | 義 | 義 | **迫**·入墓 | **迫** | 和 | 伏吟 |
| 死 土 | **迫** | 伏吟 | 制 | 制·入墓 | 和 | 和 | 比和·反吟 | 義 |
| 驚 金 | 和 | 義 | **迫**·反吟 | **迫** | 比和 | 伏吟 | 義·入墓 | 制 |
| 開 金 | 和 | 義 | **迫** | **迫**·反吟 | 伏吟 | 比和 | 義·入墓 | 制 |

This reproduces 張's per-gate notes (e.g. 開門 居乾伏吟, 巽反吟, 艮入墓, 離受制, 坤大吉, 兌旺相, 坎次吉,
震為迫). The 門迫 mnemonic: 「驚開三四休臨九，傷杜還歸二八宮，生死排來居第一，景門六七總相同」
(經典 門迫歌; 全書). Gates never stand in 中五.

How to weigh (張 神奇 ch.4 §3, ch.5 §4; 李羽宸 陰盤 ch.5 §3):
- 「吉門被迫吉不就，凶門被迫祸重重」: an auspicious gate that controls its palace fails to deliver;
  an inauspicious gate that controls its palace is worse.
- 「吉門受制吉不就，凶門受制凶不起」: palace-controlling-gate weakens *whatever* the gate brings —
  bad for 吉門, *good* for 凶門.
- Generation is not automatically good: a 凶門 that is fed (義) or in season becomes *more* harmful.
- 李羽宸's 陰盤 school counts **門迫** as one of the 四害 (with 擊刑, 入墓, 空亡) and largely ignores 門制
  (but notes it still slows things). Their "energy %" figures (迫 −50%, 墓 −80%) are a school heuristic, not
  classical.

**法竅 八門臨時斷訣 (p.65–69): a verdict for every gate in every palace.** Each cell names the hexagram (gate's
trigram over the palace's) and which side it favours: 主 = host/defender/waiting side, 客 = guest/initiator,
both = 主客俱利. Every entry then says: with 三奇/吉格 → better; with 凶格 → defend, things go wrong.

| Gate ↓ / Palace → | 坎1 | 坤2 | 震3 | 巽4 | 乾6 | 兌7 | 艮8 | 離9 |
|---|---|---|---|---|---|---|---|---|
| 開 | 訟: helpers, gains | 否: 客, losses | 無妄: 客 | 姤: 客 (反吟) | 伏吟 | 履: both | 遯: 客, slow, losses | 同人: 主; fame, lawsuits good |
| 休 | 伏吟 | 比: 主 | 屯: 主 | 井: 客 | 需: 客; kindness first | 節: 客; slow but good | 蹇: 主; hard then easy | 既濟: 客 (反吟) |
| 生 | 蒙: 主; plan first | 剝: (反吟) | 頤: 主 | 蠱: 主; good then risky | 大畜: 主 | 損: 主; "the opponent sues for peace" | 伏吟 | 賁: 客; win by inducement |
| 傷 | 解: 客; act first | 豫: 主 | 伏吟 | 恆: both | 大壯: 主 | 歸妹: (反吟) | 小過: 客 | 豐: 主; the other side yields |
| 杜 | 渙: 客 | 觀: 客 | 益: both | 伏吟 | 小畜: (反吟) | 中孚: 主 | 漸: 客; hard then easy | 家人: both |
| 景 | 未濟: 主 (反吟) | 晉: 主 | 噬嗑: 客 | 鼎: 客 | 大有: 客 | 睽: 客; slow but complete | 旅: 主 | 伏吟 |
| 死 | 師: 客 | 伏吟 | 復: 主 | 升: 主 | 泰: 主 | 臨: 主 | 謙: (反吟; book misprints 伏吟) | 明夷: 客 |
| 驚 | 困: 主 | 萃: 客 | 隨: 客 (反吟) | 大過: 客 | 夬: both | 伏吟 | 咸: 客 | 革: 主; hard then good |

The 伏吟/反吟 cells apply when the gate's home star stands there too, and then have narrow uses (all "otherwise
keep still"): 伏吟 — 開 seek teachers, store grain and goods, defend; 休 fish ponds, brewing, storing grain;
生 farming, walls, filling wells, stockpiling; 傷 debt collection, games, stocking goods, arrests; 杜 storing
valuables, hiding, gardens; 景 plans, envoys, finding a teacher; 死 farming, roads, storing grain; 驚 arrests,
buying goods. 反吟 — disband, reward, relocate, demolish (開 move camp; 休 open channels; 生 break ground; 傷 fell
timber, sell goods; 杜 withdraw, release; 景 dismantle stoves; 死 dig wells and canals; 驚 go into the hills).
These are military-era verdicts; translate 主/客 as "who should move first" and never as a battle outcome.

### 4.4 Gate details and 類象

- **休門 (水, 坎)** — rest/recovery, the place of hibernation. Favours: meeting superiors, taking office,
  marriage, moving house, business, building; disfavours executions/trials. People: civil servants,
  retirees, VIPs, lovers. Things: family, romance, leisure, transport/flow, beauty/health care.
  (張; 唐頤; 李羽宸 adds 休止/倦怠 — rest can mean inertia.)
- **生門 (土, 艮)** — spring revival; "the profit door". Best for money, real estate, farming/breeding,
  travel, marriage, building; bad for burials. People: business owners, producers, students, children,
  pregnant women. Things: profit, interest, houses (陽宅), livelihood, what is alive. In health questions
  it is "the living" (生氣). (張; 李羽宸)
- **傷門 (木, 震)** — 甲木 at peak breaks; motion breeds injury. Bad for trade, travel, office, building,
  marriage; good for debt collection, arrests, hunting, competitive or physical action. People: police,
  hunters, drivers, athletes, the injured. Things: injury site, vehicles/boats, damage, gambling.
- **杜門 (木, 巽)** — the closed door opposite 開門. Good only for hiding, avoiding disaster, arrests,
  flood works, secret judgements. People: military/police/security, investigators, technical specialists,
  prisoners. Things: blockage, secrecy, concealment, thrombosis/stroke imagery. (張; 李羽宸)
- **景門 (火, 離)** — brightness and display. Good for proposals, recommending talent, appointments,
  envoys, fire attacks; beware quarrels and 血光. People: performers, designers, writers, advertisers.
  Things: documents, exam papers, plans, publicity, banquets, inflammation. 張: "景門多主文書".
- **死門 (土, 坤)** — autumn death opposite 生門. Only for funerals, mourning, executions, hunting,
  slaughter. People: undertakers, butchers. Things: land, graves, scars, locks, the inert or stuck. **In illness
  questions 死門 is the "death" pole of 生/死** (天芮 or the patient's 日干/年干 on 死門 → "dies" / "hard to cure", 秘笈
  pp.28, 33; 唐頤 p.481); with 天芮 and 庚 in one palace it is 張's rough cancer sign (開悟 p.407). On the 日干 of a
  yearly chart → 「防孝服」, a death in the family (開悟 p.383). In crime questions = an unidentified body (張 神奇
  p.333); in burial questions = the grave (秘笈 p.34).
- **驚門 (金, 兌)** — autumn chill; mouth; breakage. Good for litigation, arresting thieves, sowing
  doubt, setting ambushes, gambling; otherwise unfavourable. People: lawyers, teachers, diplomats,
  singers, salespeople. Things: lawsuits, quarrels, alarm, sound/music, pain.
- **開門 (金, 乾)** — the opening; the head of the 八卦. Good for opening business, travel, exams, army
  enlistment, marriage, moving, trade, adding family members, medical treatment. People: officials,
  leaders, judges, founders, public figures. Things: the job/workplace/shop front, public exposure,
  surgery, beginnings. (張 神奇 ch.4 §3; 李羽宸 陰盤 ch.3 §5)

張's 用神 shorthand for gates in modern questions (神奇 ch.6): 開 = public post / employer / shop;
休 = retiree, leisure, staff; 生 = businessman, house, interest, the living; 傷 = police, creditor,
rival, car, injury; 杜 = army/security, hiding place, blockage, stroke; 景 = exam paper, plan, indictment,
banquet, firearms, blood; 死 = corpse, land, grave, scar, lock; 驚 = lawsuit, lawyer, diplomat, teacher, gossip.

### 4.5 Gates as arrivals, occupations, family and weather

| Gate | 「來此門者」 — someone arriving from this gate's direction brings (法竅 p.62–64) | Occupation when on the asker's palace (道家陰盤 p.21) | Family role in marriage questions (秘笈 婚姻占) | Weather (秘笈 晴雨占) |
|---|---|---|---|---|
| 休 | Good news, celebrations | Leisure, tourism | Middle son | White clouds, drizzle, cold |
| 生 | Gifts, people joining you, good news | Shop/trade, real estate | Youngest son | Sandy gales |
| 傷 | Quarrels, harm | Vehicles, timber | Eldest son | Thunderstorm |
| 杜 | Blockage, losses, a search for someone | Technical specialist | Eldest daughter | Rainbow, lightning |
| 景 | Petitions, debt demands, marriage disputes, lawsuits | Electronics, beauty | Middle daughter | Heat, red sun |
| 死 | Grudges, ambush, quarrels | Funerals, land development | Mother / mother-in-law | Cold, frost |
| 驚 | Flight, deceit, false alarms | Teaching, law, talking trades | Youngest daughter | Gales, thunder |
| 開 | Rewards, requests, appointments | Shop, factory, metals | Father | Coloured clouds |

Use the arrivals column for "someone is coming to see me from the north — what about?"; the occupation column only
as a quick lead in personal readings (the 陰盤 school's shorthand). For weather questions see `topics.md` too.

**Why the corner gates are where they are** (唐頤 吉凶 p.364): 天門 戌亥 (開門 — closed turning open, autumn into
winter), 地戶 辰巳 (杜門 — open turning shut), 人門 未申 (死門 — "completed, then dies"), 鬼戶 丑寅 (生門 — "dies
and is reborn"). The cardinal gates follow the Dipper handle: east moves (傷), west is even (驚), south takes office
(景), north hides (休).

---

## 5. 九星 — the Nine Stars (天盤)

### 5.1 Summary

| Star | Home | 五行 | 陰陽 (烟波) | 北斗 alias (張/法竅) | Tone (烟波 / 張) | Core meaning |
|---|---|---|---|---|---|---|
| 天蓬 | 坎1 | 水 | 陽 | 貪狼 | 大凶 / 凶 | Boldness, risk, greed, thieves, large-scale schemes, sexual charm; "盜星" |
| 天芮 | 坤2 | 土 | 陰 | 巨門 | 大凶 / 凶 | Illness (病星), problems, students/learning, followers, the masses |
| 天沖 | 震3 | 木 | 陽 | 祿存 | 小吉 / 次吉 | Impulse, action, speed, military/sport, sudden moves |
| 天輔 | 巽4 | 木 | 陽 | 文曲 | 上吉 / 吉 | Culture, education, teachers, assistance (輔佐), courtesy |
| 天禽 | 中5 | 土 | 陽 | 廉貞 | 上吉 / 吉 | Centre, stability, the leader's seat; "百事皆宜" |
| 天心 | 乾6 | 金 | 陰 | 武曲 | 上吉 / 吉 | Strategy, leadership, medicine/doctors, calculation |
| 天柱 | 兌7 | 金 | 陰 | 破軍 | 小凶 / 凶 | Destruction, alarm, speech/argument, the "pillar" (stubborn, holds firm) |
| 天任 | 艮8 | 土 | 陽 | 左輔 | 小吉 / 吉 | Bearing burdens, reliability, property, steady effort, slowness |
| 天英 | 離9 | 火 | 陰 | 右弼 | 小凶 / 中平 | Brilliance, fame, beauty, display, temper, blood-light |

Two grading schemes — **flag this when quoting**:
- 烟波釣叟歌 (秘笈/全書): 輔禽心 = 上吉; 沖任 = 小吉 (未全亨); 蓬芮 = 大凶; 英柱 = 小凶.
  Rule of thumb in the same song: 「小凶無氣變為吉，大凶無氣卻平平；吉宿更能逢旺相，萬舉萬全必成功」.
- 張 神奇: 心任禽輔 = 四吉星; 沖 = 次吉; 蓬芮柱 = 三凶星; 英 = 中平/小凶. 唐頤 吉凶 (九星與人事) lumps
  沖輔禽心任 as 吉, 蓬芮柱英 as 凶.
- **北斗 mapping conflict**: 唐頤 吉凶 gives a different Big-Dipper mapping (e.g. 天英 = 天樞/貪狼,
  天蓬 = 右弼) from 張 and 法竅 九星執事 (蓬 = 貪狼 … 英 = 右弼). The latter is standard in 奇門 texts;
  treat 唐頤's as an outlier. (唐頤 吉凶 ch.3 §3 vs 張 神奇 ch.4 §4; 法竅 卷六)
- **陰盤 (李羽宸)** works with eight stars on the ring (蓬任沖輔英芮柱心), 天禽 riding with 天芮.

### 5.2 Star details and 類象

- **天蓬 (水)** — cold, dark, hidden; thieves and plunder. Good for border pacification, fortifying,
  building dykes, holding ground; bad for trade/travel (theft, loss, illness). 類象: bold risk-takers,
  gang bosses, big traders, generals, the sexually magnetic; kidney/bladder/reproductive organs, ears.
  For a robbery question 天蓬 = the robber (張 神奇 ch.6). Needs 生門 + 三奇 to turn prosperous (唐頤).
- **天芮 (土)** — linked to 死門; the illness star and the standard 用神 for disease. Good for studying
  under a teacher, making friends, holding position; bad for war, marriage, litigation, moving, building.
  類象: patients, students, followers, farmers, low-level staff, religious practice; stomach/abdomen.
  In pregnancy questions = the mother (張). Strength reading (烟波 rule): in 乾/兌 in autumn it is 旺
  (illness strong — 秘笈 「不能治」); in 震/巽 it is 囚 (classically 「不藥而愈」); in 離/中5 lingering; in 坎
  treatable. With 生門 → lives, with 死門 → dies (秘笈 占病吉凶 p.33). A "loaded" 用神: the stronger, the worse (海天).
  陰盤 (李聖湘 p.180): 天芮 is the overall health picture and counts as illness only with 門迫/擊刑/入墓/空亡; in a
  終生盤 its palace = lifelong health (p.308). (張; 唐頤; 李羽宸)
- **天沖 (木)** — compassionate creative force tied to farming in older texts; martial in use. Good for
  sending out troops, attacking, drums and banners; otherwise average. 類象: soldiers, police, firefighters,
  athletes, drivers, impatient people; liver/tendons, left hand.
- **天輔 (木)** — the 文曲 star: education and culture. 百事皆宜, especially exams and education. 類象:
  teachers, schools, assistants/secretaries, nurses, cultural workers; liver/gall, thighs, left shoulder.
  For exam questions = the school/teacher (李羽宸).
- **天禽 (土)** — the centre where the 值符 general resides; 百事皆宜, 四時皆吉. In 轉盤 it is lodged in
  the 寄 palace and travels with 天芮 (張 開悟, MANIFEST #8). Read it together with the star it rides with.
  法竅 (p.63): 天禽 = 廉貞 (豫州分野); in palaces 3–4 it favours the guest, in palace 1 the host.
- **天心 (金)** — leadership, planning, military command, medicine. Good for treatment and prescribing;
  autumn/winter favour marriage, war, office, trade (唐頤 says unfavourable in spring/summer). 類象: doctors,
  leaders, strategists, accountants; head/lungs. **The usual 用神 for the doctor** (張; 李羽宸); 李聖湘: 天心 =
  Western medicine, 乙 = Chinese medicine (p.182). A doctor whose palace 克s 天芮's succeeds (秘笈 p.32).
- **天柱 (金)** — autumn killing; destruction, alarm, the strange. Good for fortifying, training troops,
  hiding; bad for battle, trade, long travel (accidents, loss). 唐頤 allows marriage/building/ritual. 類象:
  lawyers, prosecutors, teachers, salespeople, speakers; throat, neck, right hand; quarrels.
- **天任 (土)** — earth giving birth in early spring; reliable and burden-bearing. Good for founding,
  settling people, meeting officials, trade, marriage; 百事皆吉. 類象: porters, farmers, miners, the
  dutiful but unromantic; stomach, back, spine, left leg.
- **天英 (火)** — blazing light; quick temper and 血光. Good for strategy, audiences with the powerful
  (張); for socialising and entertainment (唐頤); bad for exams/office seeking (張), marriage, moving,
  building. 類象: entertainers, PR, fashion, electronics, beautiful/attention-seeking people; eyes, heart.

Personality reading: because stars are "天時", the star with a person's 用神 describes their temperament
("以所臨九星的性質來判斷人的個性特征") (張 神奇 ch.4 §4; 唐頤 吉凶).

### 5.3 Star strength — the 烟波 rule (旺 相 休 囚 廢)

烟波釣叟歌: 「與我同行即為相，我生之月誠為旺，廢於父母休於財，囚於鬼兮真不妄」 — i.e.
**旺 = the season the star produces; 相 = same element; 休 = the season the star controls;
囚 = the season that controls the star; 廢 = the season that produces the star.** Stars are never "死".
Worked example in the song: 天蓬 (水) 相 in 10th–11th months, 旺 in 1st–2nd, 休 in 4th–5th.

| Star (五行) | 旺 | 相 | 休 | 囚 | 廢 |
|---|---|---|---|---|---|
| 天蓬 (水) | 春 寅卯 | 冬 亥子 | 夏 巳午 | 四季 辰未戌丑 | 秋 申酉 |
| 天沖·天輔 (木) | 夏 | 春 | 四季 | 秋 | 冬 |
| 天英 (火) | 四季 | 夏 | 秋 | 冬 | 春 |
| 天芮·天禽·天任 (土) | 秋 | 四季 | 冬 | 春 | 夏 |
| 天心·天柱 (金) | 冬 | 秋 | 春 | 夏 | 四季 |

(烟波 as printed in 秘笈 and 全書 p.11; 張 神奇 ch.4 §4 explains the logic: a star is "strongest" when it nourishes
the ground; 唐頤 吉凶 reproduces the per-star tables.) **Disagreement:** 張 notes some books apply the ordinary
旺相休囚死 to the stars; he and 唐頤 follow 烟波. 李羽宸 (陰盤) also uses 烟波 and applies it both to the
month and to the palace the star sits in. If the engine reports a star "strength", check which rule it uses
(e.g. 天沖 in an 丑 month: 烟波 → 休; ordinary rule → 囚).

**CORRECTION — 全書 holds more than one version.** 全書 prints the 烟波 song (p.11) but its own 九星休旺 commentary and
table (p.44–45) **swap 旺 and 相**: 旺 = 同類 (天蓬 旺 in 亥子), 相 = 我生 (天蓬 相 in 寅卯). Its prose then gives 休
生我 / 囚 官鬼 / 死 妻財, while its table gives 廢 生我 / 休 妻財 / 囚 官鬼. 符應經 (全書 p.79, quoting 三元經) follows the
烟波 order (旺 我生, 相 同類) but calls the 生我 season 死. Default: the 烟波 table above; when a source says "天蓬 旺
in winter", it is using the 全書 commentary version. On what 旺 does to a *bad* star, see `patterns.md` §10 item 15.

### 5.4 Stars as people — quick layers
| Star | On the asker's palace (道家陰盤 p.20–21) | Traditional appearance (經典 卷十四; 秘笈 婚姻占) | Team role (經典 卷十一 兵占) |
|---|---|---|---|
| 天蓬 | Bold, risk-taking, opportunistic | Dark, short | Bold |
| 天任 | Diligent and persistent, but rigid | Plain, homely | Steady |
| 天沖 | Fast, decisive starter; short on strategy | Tall, thin, loud voice | Fighter |
| 天輔 | Cultured, helpful | Well-off, talented, good-looking | Scholar-general |
| 天英 | Image- and reputation-conscious, impatient | Ruddy, loud voice | Fierce |
| 天芮 | Has a problem — or likes study and finding problems | Freckled or sallow, broad waist | Obstinate |
| 天禽 | (not used in 陰盤) | Regular, upright features | Loyal |
| 天柱 | Holds the line under pressure; prone to alarms and quarrels | Lean, sharp voice | Hero |
| 天心 | Manager, strategist, adaptable | Pleasant and capable | Strategist |

Use the appearance column only to describe a person the user is looking for (a match, a missing person), never to
label or judge a real person; drop anything unkind.

---

## 6. 八神 — the Eight Deities (神盤)

### 6.1 Sets and order
- **轉盤 八神** (張 神奇; 唐頤 吉凶; 李羽宸 陰盤): 值符 → 螣蛇 → 太陰 → 六合 → 白虎 → 玄武 → 九地 → 九天,
  starting at the 值符's palace, **陽遁 clockwise (順), 陰遁 counter-clockwise (逆)** (李羽宸 mnemonic
  「符蛇陰六白玄地天」).
- **勾陳/朱雀 variant**: 唐頤 吉凶 says 陽遁 uses 勾陳 and 朱雀 in place of 白虎 and 玄武, 陰遁 uses
  白虎/玄武. 張 always uses 白虎/玄武 and says 勾陳 "hides under" 白虎 and 朱雀 under 玄武. Treat
  白虎≈勾陳, 玄武≈朱雀 positionally, but their meanings differ (below). 張's reading rule (開悟 p.407): write only
  白虎/玄武 on a 轉盤, but when judging, let the hidden 勾陳 (land, lawsuits, delay) colour 白虎 and the hidden 朱雀
  (documents, gossip) colour 玄武.
- **天盤八神 vs 地盤八神**: following the 天盤 值符 star (most modern books, 張, 唐頤) or the 地盤 旬首
  (e.g. 劉廣斌, cited by 張). The classical 三詐/五假 wording 「下臨地盤太陰宮」 (經典) presupposes a
  地盤 deity — see `patterns.md` §6.4.
- **九神 (飛盤)**: 唐頤 轉運換命 charts and 法竅 use a nine-deity set including 勾陳, 太常, 朱雀
  (陽遁: 值符 螣蛇 太陰 六合 勾陳 太常 朱雀 九地 九天 — MANIFEST #4). 法竅 卷六 describes ten deities
  (adds 元武=玄武, 白虎). 太常 = feasting, wine and food (經典 地遁 note). Exact set per 遁 = per engine.

### 6.2 Meanings

| Deity | 五行 (張/唐頤) | Tone | Nature (classical) | Modern 類象 (李羽宸 and others) |
|---|---|---|---|---|
| 值符 | 土 (經典 九神章: 火; 李羽宸: 木/土) | 大吉 | Leader of the deities, 天乙貴神; "where it goes, evils scatter"; even 庚 under it 「消形入墓」. Fears 庚 and 入墓 (經典) | Boss, VIP, benefactor, the genuine/high-end article, banks, luxury goods |
| 螣蛇 | 火 (經典: 丁火之氣, 實屬陰土) | 凶 (小凶) | God of deceit; fright, weird events, falsehood, nightmares | Entanglement, clinginess, lies, fakes, insomnia, neurosis, coiled/long things |
| 太陰 | 金 (陰) | 吉 (次吉) | Sheltering god; secrecy; plotting, hiding troops, refuge | Hidden help, private dealings, planning, women, affairs, pregnancy |
| 六合 | 木 | 吉 (次吉) | Protector; marriage, trade, mediation; good for negotiations | Partners, matchmakers, brokers, witnesses, teams, weddings, many/grouped things |
| 白虎 | 金 | 凶 | Killing god; war, violence, illness, death, accidents | Injury, surgery, police/military, roads, accidents, mourning, hard tech skills; 血光神 in childbirth (fast delivery, 唐頤 p.483); with 庚 + 天芮 = cancer (李聖湘 p.184); on 六合 = divorce (李聖湘 p.165); 道家: the 大限關口 marker in a birth chart (p.187) |
| 玄武 | 水 | 凶 | God of petty theft and slander; robbery, fugitives, gossip | Theft, cheating, affairs, bribery, confusion, strange illnesses; "偷生" — on a newborn's hour stem with 休廢, "cannot be raised" (秘笈 p.37); in illness = coma or a hidden condition (張 神奇 pp.183, 185) |
| 九地 | 土 | 吉 (次吉) | Firm, receptive, mother of things; holding ground, planting, storing | Slow/steady, underground, old, long-standing, local, real estate |
| 九天 | 金 | 吉 (次吉) | Fierce and active; deploying troops, attack, flight | High places, travel abroad, aviation, publicity, competition, imports |
| 勾陳 | 土 | 凶 | Stubborn; land, litigation; 「牽滯之神」 (法竅) | Delay, land disputes, jail matters |
| 朱雀 | 火 | 凶/中 | Quarrels, slander, lawsuits; 「文明之神」 in 法竅 — documents/seals when well placed | Gossip, written/legal matters, arts and writing |

(張 神奇 ch.4 §5; 唐頤 吉凶 ch.3 §4 incl. 八神配九宮吉凶表; 經典 九神主論章; 法竅 直符十神執事;
李羽宸 陰盤 ch.3 §3.) 唐頤's table: every deity is 凶 in 中五 (where it never actually sits in 轉盤).

Classical tactics (烟波): 「九天之上好揚兵，九地潛藏可立營，伏兵但向太陰位，若逢六合利逃形」 —
九天 = attack / be the guest; 九地 = defend / be the host; 太陰 = ambush / secret work; 六合 = escape.
「急則從神」: in an emergency head toward the 值符's palace (天盤 or 地盤). (張 神奇 ch.6)
Deities are usually **not** compared by element with the palace (張 神奇 ch.6 §4); 李羽宸 instead derives
a deity's strength from the star sitting with it.

**法竅 refinements (八神吉凶主斷 p.80–81)** — gate combinations and plate:
- 玄武 on the **天盤** = trouble from far away; on the **地盤** = local, hidden theft (guard locally).
- 螣蛇: 生 relation → hidden gain, 克 → hidden harm; with 景門 → fire hazard, with 驚門 → harm.
- 太陰: 生/合 → help from women, 克 → trouble from women. 六合 + 景門 → feasting; artists, clergy.
- 九天 needs a 奇 or 門 to deliver and fears 凶/墓; 九地 fears 克 and 墓; 白虎 with 死/驚 → serious; 直符 (法竅: 木)
  fears 庚 and 墓.

**Quick personal reading — deity on the asker's palace** (道家陰盤 p.20): 值符 backing; 螣蛇 indecisive or
changeable; 太陰 careful planner (or someone scheming behind); 六合 sociable, a partner; 白虎 capable but under
pressure; 玄武 tricky ideas, or being fooled; 九地 slow, conservative; 九天 ambitious, perhaps unrealistic.
**Weather** (秘笈 晴雨占): 值符/九天 clear; 螣蛇 thunder, rainbows; 太陰 frost, snow, overcast; 六合 mild breeze;
勾陳/白虎 fog, gales, downpours; 朱雀/玄武 thunder, dense cloud, drizzle; 九地 overcast cold.

### 6.3 What "值符" and "天乙" mean in the books
張 (開悟 p.402–403) lists the senses the classics mix: 值符 = the 六甲 值符 (旬首儀), the 九星 值符 (star), or the
八神 值符 (小值符). 天乙 has at least six senses: (1) the 六甲 值符, (2) the 九星 值符, (3) the 八神 值符, (4) the 值使,
(5) the **地盤 star under the 值符's landing palace**, (6) 戊 (as in 天乙飛宮 戊+庚, 天乙伏宮 庚+戊). 張's normalisation:
"值符" alone = the 八神 值符; say 六甲值符 / 九星值符 in full; 天乙 = sense (5) only, used for debts and lawsuits.
When a book says 天乙, decide which sense from context before reading it.

---

## 7. 十天干 — 三奇六儀

### 7.1 遁甲 structure
- **三奇**: 乙 = 日奇, 丙 = 月奇, 丁 = 星奇 (丁 also 玉女). **六儀**: 戊己庚辛壬癸, each concealing one
  甲 (甲子戊, 甲戌己, 甲申庚, 甲午辛, 甲辰壬, 甲寅癸). Military image: 甲 is the commander who fears
  庚 (metal cuts wood); 乙 is married off to 庚 (乙庚合), 丙 and 丁 are 甲's children who melt 庚 — hence
  the three "奇" are protectors. (唐頤 吉凶 ch.3 §5; 張 神奇)
- **旬首 and 旬空** (needed for 值符 and 空亡):

| 旬 (hidden 甲 → 儀) | 甲子→戊 | 甲戌→己 | 甲申→庚 | 甲午→辛 | 甲辰→壬 | 甲寅→癸 |
|---|---|---|---|---|---|---|
| 旬空 branches | 戌亥 | 申酉 | 午未 | 辰巳 | 寅卯 | 子丑 |

- **陽時 / 陰時**: hours with stems 甲乙丙丁戊 favour the guest (act first, 利客); 己庚辛壬癸 favour the
  host (wait, 利主). (張 神奇 ch.4 §2, ch.6 §3)
- **合 and 沖**: 甲己 (中正之合), 乙庚 (仁義), 丙辛 (威權), 丁壬 (淫慝/淫蕩), 戊癸 (無情). 沖 = same
  polarity controlling: 甲庚, 乙辛, 丙壬, 丁癸 (戊己 have no 沖). (張 神奇 ch.4 §2)

### 7.2 Stem table

| 干 | 五行 | 奇/儀 | Classical title (張) | Organ / surface body | Classical people & roles in 奇門 | Modern 類象 (李羽宸 陰盤, condensed) |
|---|---|---|---|---|---|---|
| 甲 | 陽木 | hidden (值符) | 天福 | 膽 / head | The commander; the 值符 | Boss, number one, famous brand, the real thing, tall/straight things, timber, shells |
| 乙 | 陰木 | 日奇 | 天德 | 肝 / neck, shoulders | Doctor, woman, **wife** | Deputy, artist, curved/winding things, herbs, a roundabout opportunity, a lover |
| 丙 | 陽火 | 月奇 | 天威 | 小腸 / shoulder, forehead | Person with authority; the **male third party** in a marriage | Power, fame, heat, electronics, also trouble/chaos ("機會中帶亂子") |
| 丁 | 陰火 | 星奇 | 太陰 / 玉女 | 心 / chest, tongue | 玉女; the **female third party**; documents | News, hope, the most direct chance, lamps, needles, small sharp things, religion/metaphysics |
| 戊 | 陽土 | 儀 (甲子) | 天武 | 胃 / ribs, nose | 天門; **capital, money** | Assets, real estate, finance, brokers, slow and solid things |
| 己 | 陰土 | 儀 (甲戌) | 六合 / 明堂 | 脾 / belly, face | 地戶; graves; private matters | Desires, schemes, planning, dirt/clutter, hollow or bent things |
| 庚 | 陽金 | 儀 (甲申) | 天獄 / 天刑 | 大腸 / navel, tendons | Thief, **husband**, enemy, police; the obstacle | Blockage, rival, accidents, roads, vehicles, metal, surgeons, force |
| 辛 | 陰金 | 儀 (甲午) | 天庭 | 肺 / chest, thigh | Offender, someone who erred | Mistakes, reform/innovation, jewellery, small grains, rumours, prison |
| 壬 | 陽水 | 儀 (甲辰) | 天牢 | 膀胱、三焦 / calves | Things that flow and move | Travel, logistics, water trades, entanglement (天羅), pregnancy, danger |
| 癸 | 陰水 | 儀 (甲寅) | 天藏 / 天網 | 腎、心包 / feet | Women, sexual/private matters | Net (天網), hidden things, tears, dirt, secrets, smuggling, small changes |

(張 神奇 ch.4 §2; 唐頤 吉凶 ch.3 §5; 李羽宸 陰盤 ch.3 §1.) The modern 類象 are one school's teaching
devices (including Chinese homophones); present them as "commonly read as", not as fact.

### 7.3 Stems as 用神 for people (張 神奇 ch.6 §3; widely shared)

| Stem on the chart | Represents |
|---|---|
| 年干 | Parents, elders, top leadership; also the year's events |
| 月干 | Siblings, peers, colleagues, middle management |
| **日干** | **The querent** (when asking for oneself) |
| **時干** | **The matter asked about**; also children, subordinates |
| Birth-year 干 (年命) | The person concerned — 張 and 遁甲演義 stress always checking it |
| 乙 / 庚 | Wife / husband (marriage questions); 庚 also the rival or obstacle |
| 丙 / 丁 | The male / female third party in a relationship question |

秘笈's 身命占 maps kin to stems differently (甲 father, 乙 sisters, 丙 sons, 丁 daughters, 己 wife, 庚 grandfather,
辛 grandmother, 壬/癸 mother — §7.5). Default to the table above; name the variant if you use it.

Always locate each relevant stem on the **天盤** (where it has moved this hour) and read its palace: 門,
星, 神, 地盤 stem underneath (→ 十干克應), strength (§3, §9) and 空亡/墓/擊刑. For a stem that is 甲, use
the hidden 儀 of its 旬 (§1).

### 7.4 Ten-stem hour-departure verse (folk lore)
張 records the 出行歌 (甲 hours: meet nobles; 乙: meet a bald clerk; 丙: meet archers/riders; 丁: meet
officials; 戊己: two women in blue; 庚辛壬: the worst; 癸: hermits) and says it is "for reference only".
Use only as colour, never as a verdict. (張 神奇 ch.4 §2)

### 7.5 Other stem layers

| 干 | On the asker's palace (道家陰盤 p.20) | Team role (經典 卷十一) | Kin — VARIANT to §7.3 (秘笈 身命占 十干) | Weather (秘笈 晴雨占) | 分野 (秘笈 p.27) |
|---|---|---|---|---|---|
| 甲 | Helpers, backing | Commander | Father, elder brother, teacher | Sunrise, valley wind | Frontier / abroad |
| 乙 | Hesitant, or deliberate | Deputy | Sisters, aunts | Mild wind, fair | East |
| 丙 | Trouble, a mess to sort out | Vanguard | Sons, nephews | New moon, lightning | 楚 (central south) |
| 丁 | Bright ideas, the unexpected win | Negotiator | Daughters, grandchildren | Bright stars, fair clouds | 江淮 (south) |
| 戊 | Money matters | Main body | Concubine, runner (classical) | Frost, haze, mist | Central plain |
| 己 | Scheming; planning a bright future | Logistics | Wife, maids | — | Central plain |
| 庚 | A strong obstacle | Strong enemy | Grandfather, commander | Hard frost (autumn/winter), downpour (spring/summer) | 秦 (west) |
| 辛 | A mistake, something irregular | Scouts | Grandmother | — | 晉/華 |
| 壬 | Recurring problems | Cavalry | Mother | Gales, downpour | 燕趙 (north) |
| 癸 | A hidden, bigger problem | Natural barrier | Mother, maternal aunt | Drizzle, ice, rainbow | 常山 (far north) |

**六儀所主 (法竅 p.81) — 類象 by the 旬首 branch, not the 儀's own element:** 甲子(戊) a 陽 person; fish, salt, tea,
wine, rivers, black things, rats/snakes (water imagery, from 子) · 甲戌(己) a 陰 person; fields, house plots,
earthenware, yellow, dogs; 生 → grain comes in, 克 → goes out · 甲申(庚) metal, blades, coins, white; trouble with
discipline · 甲午(辛) fire, documents, stoves, red, jewellery · 甲辰(壬) high ground, roads, earthenware, yellow; "in
heaven rain, on earth water"; confinement · 甲寅(癸) plants, forests, vegetables, blue; nets. A variant to §7.2: use
it when a 儀 stands for an object and the 儀's own element gives no clear picture.

---

## 8. 十二地支

| 支 | 五行 / polarity | Palace | Hour | Classical 類象 (張) — places · people · things · with 吉神 / with 凶神 |
|---|---|---|---|---|
| 子 | 水 + | 坎1 | 23–01 | Ponds, ditches; women, thieves; bats, sweet potatoes · clever and lucky / lewd |
| 丑 | 土 − | 艮8 | 01–03 | Mulberry fields, bridges, halls, tombs; nobles, elders, deities; keys, jewellery, shoes · promotion / lawsuits, illness, exile |
| 寅 | 木 + | 艮8 | 03–05 | Forest, bridges; husband, son-in-law, honest officials; documents, receipts, coffins · paperwork, money, news / loss, illness, legal trouble |
| 卯 | 木 − | 震3 | 05–07 | Streets, roads; brothers, girls, artisans, thieves; boats, vehicles, doors · safe travel / accidents, quarrels |
| 辰 | 土 + | 巽4 | 07–09 | Ridges, fields, tombs, temples; monks, women; pottery, vats, furs · doctors, medicine / butchers, disputes |
| 巳 | 火 − | 巽4 | 09–11 | Women, girls, beggars; snakes, worms; calligraphy, flowers, tiles · documents, tickets / epidemics, nightmares |
| 午 | 火 + | 離9 | 11–13 | Halls, cinemas; riders, secretaries, envoys; TVs, electronics, clothes, flags · news, writing / alarm, quarrels |
| 未 | 土 − | 坤2 | 13–15 | Courtyards, walls, tombs; old people, widows, shamans; clothes, medicine, food, wine vessels · feasts / illness, mourning, legal trouble |
| 申 | 金 + | 坤2 | 15–17 | Shrines; travellers, soldiers, rough people; bicycles, cars, trains, blades, metal · good news / road losses, illness |
| 酉 | 金 − | 兌7 | 17–19 | Women, girls, wine sellers; gold, jewellery, blades, fur, fruit · pleasant talks / illness, separation |
| 戌 | 土 + | 乾6 | 19–21 | Hills, temples, tombs, toilets, prisons; elders, monks; dogs; tiles, medicine, bones, keys · smooth affairs / fraud, fights, jail |
| 亥 | 水 − | 乾6 | 21–23 | Rivers, warehouses, temples, toilets; children, beggars, drunks, criminals; fish, hair, cloth, ink · marriage, requests / fights, difficult birth |

(張 神奇 ch.4 §2(三); 李羽宸 陰盤 ch.3 §2 has much longer modern lists.)

**Branch + deity people images (法竅 地支克應 p.79–80, secondary):** 子 + 玄武 thieves, water; 子 + 螣蛇 a flighty
woman · 午 + 青龍 officials, + 勾陳 a military officer · 申 + 勾陳 police, catchers; + 白虎 hunters · 酉 + 玄武
entertainment/tavern staff; + 白虎 mourners · 辰 + 白虎 labourers, + 勾陳 vats · 亥 + 玄武 umbrellas, raincoats.
Use them to describe *who or what* is involved, not to accuse anyone.

**六情 (emotional colouring of a branch, 唐頤 吉凶 p.362):** 喜 joy 巳酉 · 怒 anger 亥卯 · 哀 sorrow 丑戌 · 樂 pleasure
辰未 · 好 liking 申子 · 惡 aversion 寅午. A light layer for the mood of the palace whose branch is in play.

**Relations** (張 神奇 ch.4 §2(四); 李羽宸 ch.1 §3):
- **刑**: 子卯 (無禮); 寅巳申 and 丑未戌 — 張 labels 寅巳申 無恩 / 丑未戌 恃勢, while 李羽宸 (quoting
  三車一覽) labels 寅巳申 恃勢 / 丑戌未 無恩 (label swap only; the pairs are the same); 辰午酉亥 自刑.
  Drives **六儀擊刑** (`patterns.md`).
- **沖**: 子午, 丑未, 寅申, 卯酉, 辰戌, 巳亥 — the basis of 反吟. 「吉事逢沖不吉，凶事逢沖不凶」.
- **害**: 子未, 丑午, 寅巳, 卯辰, 申亥, 酉戌 — in marriage questions often a third party (張).
- **合**: 六合 子丑, 寅亥, 卯戌, 辰酉, 巳申, 午未 (a 合 with 生 improves; a 合 with 克 starts warm and
  cools, 張); 三合 申子辰 水, 亥卯未 木, 寅午戌 火, 巳酉丑 金; 三會 寅卯辰 木, 巳午未 火, 申酉戌 金, 亥子丑 水.
- 六甲's hidden branches (子戌申午辰寅) interact with palace branches — this is how 擊刑 and 反吟 of the
  值符 arise, and 應期 (timing) rules use 沖/合/填實 of these branches (張 神奇 ch.6 §5).
- **驛馬** (by 時支 in 陰盤; by 日支 in the classical 神煞 list): 申子辰→寅, 寅午戌→申, 巳酉丑→亥,
  亥卯未→巳. The 馬星 palace = what is moving now (李羽宸 ch.3 §8).

---

## 9. 長生十二宮 — the stems' life stages in each palace

Order: 長生 → 沐浴 → 冠帶 → 臨官 → 帝旺 → 衰 → 病 → 死 → 墓 → 絕 → 胎 → 養. 陽干 run forward through the
branches, 陰干 backward (陽死陰生). 戊 follows 丙, 己 follows 丁 (火土同宮). (張 神奇 ch.4 §2; 李羽宸 ch.1;
judge layer of the user's earlier app uses the same table.)

### 9.1 Starting points and key stages

| 干 | 長生 | 帝旺 | 死 | 墓 | 絕 |
|---|---|---|---|---|---|
| 甲 | 亥 | 卯 | 午 | 未 | 申 |
| 乙 | 午 | 寅 | 亥 | 戌 | 酉 |
| 丙·戊 | 寅 | 午 | 酉 | 戌 | 亥 |
| 丁·己 | 酉 | 巳 | 寅 | 丑 | 子 |
| 庚 | 巳 | 酉 | 子 | 丑 | 寅 |
| 辛 | 子 | 申 | 巳 | 辰 | 卯 |
| 壬 | 申 | 子 | 卯 | 辰 | 巳 |
| 癸 | 卯 | 亥 | 申 | 未 | 午 |

辰戌丑未 are the four 墓庫: 辰 = 壬·辛 墓; 戌 = 丙·戊·乙 墓; 丑 = 庚·丁·己 墓; 未 = 甲·癸 墓 (張).

### 9.2 Stage of each stem by palace (corner palaces list both branches)

| 干 \ 宮 | 坎1 子 | 坤2 未 / 申 | 震3 卯 | 巽4 辰 / 巳 | 乾6 戌 / 亥 | 兌7 酉 | 艮8 丑 / 寅 | 離9 午 |
|---|---|---|---|---|---|---|---|---|
| 甲 | 沐浴 | 墓 / 絕 | 帝旺 | 衰 / 病 | 養 / 長生 | 胎 | 冠帶 / 臨官 | 死 |
| 乙 | 病 | 養 / 胎 | 臨官 | 冠帶 / 沐浴 | 墓 / 死 | 絕 | 衰 / 帝旺 | 長生 |
| 丙·戊 | 胎 | 衰 / 病 | 沐浴 | 冠帶 / 臨官 | 墓 / 絕 | 死 | 養 / 長生 | 帝旺 |
| 丁·己 | 絕 | 冠帶 / 沐浴 | 病 | 衰 / 帝旺 | 養 / 胎 | 長生 | 墓 / 死 | 臨官 |
| 庚 | 死 | 冠帶 / 臨官 | 胎 | 養 / 長生 | 衰 / 病 | 帝旺 | 墓 / 絕 | 沐浴 |
| 辛 | 長生 | 衰 / 帝旺 | 絕 | 墓 / 死 | 冠帶 / 沐浴 | 臨官 | 養 / 胎 | 病 |
| 壬 | 帝旺 | 養 / 長生 | 死 | 墓 / 絕 | 冠帶 / 臨官 | 沐浴 | 衰 / 病 | 胎 |
| 癸 | 臨官 | 墓 / 死 | 長生 | 養 / 胎 | 衰 / 帝旺 | 病 | 冠帶 / 沐浴 | 絕 |

**Which branch in a corner palace?** Sources differ:
- 李羽宸 (陰盤): pick the branch whose polarity matches the **hour branch** (陽時 → 寅/申/辰/戌, 陰時 →
  丑/未/巳/亥). E.g. 戊 in 乾: 墓 (戌) or 絕 (亥).
- 法竅 (同宮兩支 p.91): match the polarity of the **stem** sitting there — 「陽與陽比，陰與陰比」 (陽干 → 寅/辰/申/戌,
  陰干 → 丑/巳/未/亥) when a single branch is needed.
- Classical 入墓 rules take one fixed palace per stem (乙→坤 未, 丙→乾 戌, 丁→艮 丑; see `patterns.md` §7.3),
  i.e. they simply treat the palace as containing the tomb.
- Most software lists both stages. When the two disagree, say so and lean on the one supported by other
  layers (gate, season).

### 9.3 Reading the stages (李羽宸 陰盤 ch.5 §1; 張 神奇 ch.6 §4)
- 長生, 冠帶, 臨官, 帝旺 = "above ground", capable; 沐浴, 衰, 病 = weak/unstable; 死, 墓, 絕 = hard to
  achieve; 胎, 養 = only ideas/planning, no action yet.
- **Weight**: 李羽宸 weights the palace stage (space) above the month (time) for long-term matters, and the
  month above the palace for short-term matters. A stem weak by stage but in season is "not yet bad";
  strong by stage but out of season "will come good when the season arrives".
- 張 uses stems' 長生 stages together with the 月令 and with the 十干克應 in the same palace.

---

## 10. How to weigh and synthesize

1. **Pick the 用神 first** (張 神奇 ch.6 §3): 日干 = querent, 時干 = the matter, plus topic symbols
   (生門 for money, 開門 for job, 天芮 for illness, 天心/乙 for doctor/medicine, 景門 for exams/documents,
   六合 for marriage broker/partner, 乙/庚 for wife/husband, 天輔 for school, 杜門 for hiding/blockage).
   Use the topic table in the engine's interpretation layer if available; don't read all 9 palaces equally.
2. **Read each 用神 palace vertically** (竪看): 天盤 star vs palace (主客), gate vs palace (迫/制/和/義,
   §4.3), 天盤 stem over 地盤 stem (十干克應, `patterns.md`), deity, 長生 stage, 空亡/入墓/擊刑.
3. **Then horizontally** (橫看): element of the querent's palace vs the matter's palace (生/克/比和).
   張: 「日干克時干」 means the 日干's *palace* controls the 時干's *palace*.
4. **Strength decides intensity, not direction**: a 吉 symbol out of season is weak; a 凶 symbol out of
   season can't do much (烟波「大凶無氣卻平平」). Use §3 for gates/stems, §5.3 for stars.
5. **Priority of layers for choosing action** (張 神奇 ch.6): 吉門 > 三奇 ≈ 吉星 > 吉神. 「得門不得奇」 is
   still usable; 「得奇不得門」 is not (法竅 奇神保應章 disagrees: "得奇不得門可用，得門不得奇不可用" —
   flag this classical disagreement). Situational exceptions: 傷門 for debt collection, 死門 for funerals.
6. **主客**: 天盤 = 客, 地盤 = 主. Star produces palace → 利主; palace produces star → 利客; star controls
   palace → 利客; palace controls star → 利主 (張 quoting 奇門一得).
7. **伏吟 = slow/static; 反吟 = fast/reversing** (張; 李羽宸) — colours timing.

**Pitfalls**
- Confusing the gate's *home* palace with where it *is*: every reading uses current positions.
- Forgetting the 寄 palace's second star/stem, or reading 甲 literally.
- Treating 吉/凶 labels as verdicts. 張 explicitly warns that beginners over-fixate on 凶格 and that most
  situations are mixed (「吉凶的相對性」).
- Applying the ordinary 五行 table to stars (or vice versa) without saying so.
- 陰盤 (李羽宸) 類象 and "energy %" are a modern school's conventions; label them.

---

## 11. Reading stark symbols (death, illness, prison) — policy

Many symbols carry stark names (死門, 天芮 "illness star", 白虎 "killing god", 玄武 "thief", 辛 天獄, 壬 天牢, 癸 天網).
The skill's reading policy (`../../SKILL.md`) applies: when a topic recipe gives them a death, illness, birth or
prison meaning, report that meaning with its book, at the book's confidence, and end with the reference-only reminder
(plus "consult a doctor" for health). Don't stretch a symbol beyond its recipe: 死門 is 'death' in an illness recipe,
'land' in a property one.
- Balance from the books: 張 (神奇 ch.6 §5; 開悟 p.405) stresses that 吉凶 are relative and the old lines one-sided,
  and urges effort ("盡人事"); 張's own cases read 天心/乙 as "find a good doctor". Quote this alongside a grim reading,
  not instead of it.
- Never use a symbol to advise delaying or refusing treatment, and never to accuse a real person (玄武 = "thief" is a
  role in a recipe, not evidence).
- 化解/轉運 (remedies, placing objects, rituals — prominent in the 陰盤 books) are traditional beliefs; mention them
  only as such when asked, never as guaranteed, and never as a paid upsell.

---

## 12. Sources

| Tag | Book | Local file (text-qm/) |
|---|---|---|
| 張 神奇 | 張志春《神奇之門》(c. 1998–99; prefaces dated Sept 1998), 中編 ch.2–6 (symbols, 克應, 格局, application); 下編 疾病 pp.176–185, 刑事 p.333 | `张志春-神奇之门.md.txt` (+ `.pdf.txt`) |
| 張 開悟 | 張志春《開悟之門》(c. 2003): 寄坤二/禽隨芮 (via MANIFEST); 答疑 p.402–403 (值符/天乙 senses), p.407 (勾陳/朱雀 under 白虎/玄武); p.383 (死門 on 日干 = 防孝服), p.405, p.407 (cancer sign) | `张志春-开悟之门.md.txt`; paged `text-cn/qimen/张志春-开悟之门.txt` |
| 唐頤 吉凶 | 唐頤《奇門遁甲大全：吉凶占斷》ch.3 決策參數詳解, ch.5 占斷; 六情 (p.362), 八門定位 (p.364); 疾病 p.481, 胎孕 p.483 | `奇门遁甲大全：吉凶占断.md.txt` |
| 秘笈 | [明] 劉伯溫(托名)《奇門遁甲秘笈大全》incl. 烟波釣叟歌, 十干克應訣; 分野 (p.27), 晴雨占 (p.44), 身命占 十干 (p.46), 婚姻占 (p.50–53); 占病何日愈 p.28, 占請醫/占何病症 pp.32–33, 占病吉凶 p.33, 占墳墓 p.34, 占生男女長命 p.37 | `奇门遁甲秘笈大全.md.txt` |
| 經典 | 《奇門遁甲（經典版）》(parallel canon), 卷五–六, 九神主論章, 卷十一 兵占 roles (p.41), 卷十四 star appearance | `奇门遁甲（经典版）.md.txt` |
| 全書 | 《奇門遁甲全書》incl. 遁甲神機賦, 烟波釣叟歌 (p.11), 九星休旺 commentary + table (p.44–45), 符應經 (p.74–94), quotations of 王璋/葛洪/三元經 | `奇门遁甲全书.md.txt` |
| 法竅 | 錫孟樨《奇門法竅》(1870, 飛盤) 卷三 八門九星克應 (p.62–64), 八門臨時斷訣 (p.65–69), 地支克應 (p.79–80), 八神吉凶主斷 / 六儀所主 (p.80–81); 卷四 生死二門, 同宮兩支 (p.91); 卷六 八門/九星/直符十神執事 | `奇门法窍-飞盘奇门要诀秘法.md.txt`; paged `.txt` (PDF = printed + 19) |
| 李羽宸 陰盤 | 李羽宸·黃恆堉《陰盤奇門遁甲》ch.1–5 象意, 四害, 旺衰 | `李羽宸-黄恒堉-阴盘奇门遁甲.md.txt` |
| 李聖湘 | 李聖湘《陰盤道法奇門》palace-with-四害 象意 (pp.122–124), 疾病 (pp.180–184), 婚姻 (p.165), 終生盤 (p.308) | paged `text-cn/qimen/李圣湘阴盘道法奇门.txt` (PDF = printed + 9) |
| 海天 | 海天《奇門遁神》用神 polarity (pp.117–118) | paged `text-cn/qimen/奇门遁神印刷版.txt` |
| 道家陰盤 | 子辰《道家陰盤奇門遁甲理論與化解應用》預測直接判斷思維模式 (p.20–21: stem/deity/star/gate on the asker's palace); 大限關口 (p.187) | `道家阴盘奇门遁甲理论与化解应用.md.txt` |
| 烟波 | 烟波釣叟歌, as printed in 秘笈 and 全書 | (same files) |
| MANIFEST | User's book manifest + validation notes (寄宮, 九神, 陰盤 ≡ 轉盤 board) | `~/Documents/projects/qiMenDunJia/referenceBooks/MANIFEST.md` |

OCR notes: 張's OCR has 十千 for 十干, 大盤 for 天盤, 天矯 for 夭矯; 唐頤's 九星 tables carry garbled star
"full names" (ignore them); 死門 旺季 misprint noted in §4.2. 唐頤 吉凶 largely re-presents 張's text, so
treat them as one witness, not two independent ones. Page numbers given as "p.N" in newer entries are PDF pages of
the paged texts in `.cache/text-cn/qimen/`. 法竅 八門臨時斷訣 misprints 死加艮 as 伏吟 (it is 反吟).
