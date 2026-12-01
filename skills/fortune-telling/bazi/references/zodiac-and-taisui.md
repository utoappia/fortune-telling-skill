# 生肖 and 太歲: year-only questions

Use this file for the quick questions that come with only a birth year, or with nothing at all: "I'm 屬馬, how is
2027 for me?", "Is this my 本命年?", "Do I 犯太歲?", "Are 鼠 and 馬 compatible?". It covers what the library says
about year-branch readings, how much weight they deserve, and how to move the user to a full chart. The 太歲 rules
for a full chart (日犯歲君, 歲運並臨, 晦氣, 征太歲 …) are in `luck-cycles.md` §6; pairings of two full charts are in
`compatibility.md`.

Contents: §1 what the books think of year-only readings · §2 getting the right 生肖 (立春) · §3 太歲 relations by year
branch · §4 how to answer "how is year X for me?" · §5 生肖 matching · §6 生肖 character notes · §7 安太歲 and other
customs · §8 pitfalls · Sources.

Page numbers are **PDF pages** of the extractions (as in `../../book-notes/bazi/INDEX.md`); 三命通會 is cited by
section and 3000-character chunk.

## 1. What the books think of year-only readings

- **History.** 《破繹八字》 (pp.19, 90–91) says year-based fortune-telling is the oldest layer: before the 唐, people
  were read from the 納音 element of the birth year alone ("甲子年出生者為金命"). It was dropped as too coarse
  because everyone born in a county in the same year shared one fate. 生肖論命, 納音合婚 and the temple custom of
  安太歲 are survivals of that year-based method. 八字 moved the centre to the **day** pillar (日主).
- **Resolution.** 陸致極 (p.45): 生肖 gives only 12 types, against more than 1.12 million 八字 combinations; a chart is
  already only a "fuzzy set" of a type of life. 破繹 (p.47) is blunter: predicting major life events from one signal
  in the year pillar is "荒謬到了極點".
- **The classics agree on the weight.** The 繼善篇 commentary reproduced in 培訓資料 (p.39) rejects 真太歲 read on its
  own: at 61 everyone meets their own year pillar again, at 67 it is clashed, "豈必六十一歲與六十七歲均多災咎乎";
  "論命以用神為重，年命非必為用神". 李峰 (淵海 pp.211, 419) says the same of 犯太歲: whether it hurts depends on
  whether the 太歲 or the clashed god is 喜 or 忌 in the chart ("冲喜為凶，冲凶則吉").
- **Two meanings of 太歲.** 三命 §2.15 (ch.18), 淵海 p.419 and 培訓資料 p.38 all name two: the **當生太歲** (本命太歲,
  年命: the birth-year pillar) and the **游行太歲** (行年太歲: the 流年). "犯太歲" in the books means trouble between
  the 流年 and the chart (mostly the day pillar), not only the year branch.

**Stance for replies.** Answer the year-branch question honestly with what the tradition says, label it a
year-branch reading, and say in one line that it puts everyone born in the same 12-year slot together. Then offer the
full chart (`bazi`), which the books treat as the real reading. Never present a year-branch result as a verdict.

## 2. Getting the right 生肖: 立春, not lunar New Year

- In 八字 the year changes at **立春** (about 4 February), for every book in the library (`GUIDE.md` §4). The popular
  生肖 follows lunar New Year (between about 21 January and 20 February). The two disagree for births between them.
- Examples (engine): born 1990-01-30 → lunar year 庚午 (馬) but year pillar **己巳 (蛇)**; born 2024-02-06 → lunar year
  still 癸卯 (兔) but year pillar **甲辰 (龍)**.
- **How to check.** `cn calendar --date YYYY-MM-DD --time HH:MM --tz <zone>` returns
  `pillars.year` (立春 boundary), `lunar.yearGanzhi` and `lunar.zodiacAnimal` (lunar New Year boundary) and
  `solarTerm.previous` / `next`. Without `--time` the engine uses 12:00, so on the 立春 day itself ask for the time
  (立春 2024 fell at 16:27 Beijing time).
- **How to handle a mismatch.** Tell the user both animals and why. For 太歲 and 八字 questions use the 立春 animal
  (the 流年 also starts at 立春: `annual.months[0]`). If the user is following a temple or almanac that counts from
  New Year, say that custom uses the other animal; the library gives no ruling for the folk boundary.
- **The target year also starts at 立春.** "2027" for 太歲 purposes is 丁未, from 立春 2027 (4 February, 09:46 Beijing)
  to 立春 2028. January 2027 still belongs to 丙午.

## 3. 太歲 relations by year branch

**Which relations the books support.**

| Folk name | Year branch vs 流年 branch | What the library says |
|---|---|---|
| **值太歲 / 本命年** | same branch (every 12 years) | The books' version is **真太歲** (轉趾煞): the 流年 repeats the whole birth-year **干支** (once in 60 years). 三命 §2.15 (ch.18): good if luck and day master are in harmony with it, bad "若值刑沖破害，與太歲互相戰克". The 培訓資料 commentary (p.39) rejects it as a rule on its own (§1). The 12-year "same animal" 本命年 is not stated in any library book; it is folk custom. The 八字 rule that is stated is **日年相並**: the 流年 repeats the **day** pillar (`luck-cycles.md` §6) |
| **沖太歲** | opposite branch (子午, 丑未 …) | 三命 §2.15 names 刑沖破害 against the 太歲 as bad; 三命 §2.16: "若人遇克冲壓伏，皆為不詳之兆". The books' strong form is **征太歲**: the **day** pillar (or 大運) in 天剋地沖 with the 流年 (`luck-cycles.md` §6). 陸 (p.221): toward the 太歲, 剋 and 沖 are heavy, 合 and 同 lighter. 培訓資料's 合婚 case (p.147) warns a couple whose year branches are 寅 / 申 to take care in every 寅 and 申 year |
| **刑太歲** | 三刑 / 相刑 pair (寅巳申, 丑戌未, 子卯) | 三命 §2.25 (ch.21) makes the year the host of every 刑 ("凡命定其無刑，先論太歲") and judges it by 納音 (刑得入 / 不入); a 刑 can be good. 子平真詮 calls the meaning of 三刑 unclear (`fundamentals.md` §8) |
| **害太歲** | 六害 pair (子未, 丑午, 寅巳, 卯辰, 申亥, 酉戌) | 三命 §2.24 (ch.20) gives the 六害 in birth-year terms ("酉人見戌則凶，戌人見酉無災"); 李峰 (淵海 p.45) quotes 滴天髓: "刑既不足為憑，而害之義，尤為穿鑿" |
| **破太歲** | 六破 pair (子酉, 卯午, 辰丑, 未戌, 寅亥, 巳申) | No library book applies 破 to the 太歲 by name; 三命 §2.15 only lists 破 among 刑沖破害. Many readers ignore 破 (`fundamentals.md` §8) |
| 合太歲 | 六合 pair (or 三合) | Not a 犯 in the library. 陸 (p.221) counts 合 with the 太歲 as a lighter trouble, but he means the day stem (晦氣, `luck-cycles.md` §6) |

Other year-branch lore in the library, as colour only: 淵海 (p.419) names 病符 (the branch before the 太歲: a 子
person in a 亥 year, "犯者多疾病") and 死符 (the branch opposite 病符); 三命 §3.15 (ch.26) the 元辰 (大耗: the branch
next to the clash, by sex and yin/yang year). The 紫微 library places twelve 歲前神 (太歲, 晦氣, 喪門 … 歲破 … 病符)
from the year branch (王亭之《中州派紫微斗數初級講義》 p.27); that is 紫微 practice, not 八字.

**Lookup table** (flowing-year branch → 生肖 in each relation). Relations marked * are pairs that the books also call
something else (寅巳 is both 刑 and 害; 巳申 is 刑, 破 and 六合 at once), which shows how loose these labels are.

| 流年 branch | 值 | 沖 | 刑 | 害 | 破 | 六合 |
|---|---|---|---|---|---|---|
| 子 鼠 | 鼠 | 馬 | 兔 | 羊 | 雞 | 牛 |
| 丑 牛 | 牛 | 羊 | 狗, 羊 | 馬 | 龍 | 鼠 |
| 寅 虎 | 虎 | 猴 | 蛇*, 猴 | 蛇* | 豬* | 豬* |
| 卯 兔 | 兔 | 雞 | 鼠 | 龍 | 馬 | 狗 |
| 辰 龍 | 龍 (自刑) | 狗 | — | 兔 | 牛 | 雞 |
| 巳 蛇 | 蛇 | 豬 | 虎*, 猴* | 虎* | 猴* | 猴* |
| 午 馬 | 馬 (自刑) | 鼠 | — | 牛 | 兔 | 羊 |
| 未 羊 | 羊 | 牛 | 牛, 狗 | 鼠 | 狗 | 馬 |
| 申 猴 | 猴 | 虎 | 虎, 蛇* | 豬 | 蛇* | 蛇* |
| 酉 雞 | 雞 (自刑) | 兔 | — | 狗 | 鼠 | 龍 |
| 戌 狗 | 狗 | 龍 | 牛, 羊 | 雞 | 羊 | 兔 |
| 亥 豬 | 豬 (自刑) | 蛇 | — | 猴 | 虎* | 虎* |

**Engine.** Year-branch relations come out in three places:
- `cn bazi … --year Y`: `annual.ganzhi`; `annual.flags` carries **值太歲** and **沖太歲** (year branch only) beside the
  full-chart flags (日犯歲君, 歲運並臨, 晦氣 …); `annual.interactions` lists every relation, so look for entries whose
  `members` include both `年支` and `歲支` (`地支相刑`, `地支自刑`, `地支六害`, `地支六破`, `地支六合`, `地支半合` …).
  `--no-hour` works when the time is unknown.
- `cn zeri … --birth DATE --sex m|f`: `person.taiSui[]` = `{year, branch, relation}` with relation 值太歲 / 沖太歲 /
  刑太歲 / 害太歲 / none (first match only, in that order; 破 and 合 are not reported).
- With only a year: take the 流年 branch from `cn calendar --date <a date after 立春 of year Y>` (`pillars.year`) and
  use the table above.

## 4. Answering "I'm 屬X — how is year Y for me?"

1. **Check the animal** (§2). If the user gives a birth date near January–February, confirm it with `cn calendar`.
2. **Year-branch layer.** Find the relation (§3). Report it under its folk name, with what the books say about it and
   how weak the books consider it. Example for 2027 丁未: 羊 值太歲; 牛 沖 (and 刑); 狗 刑 and 破; 鼠 害; 馬 六合.
3. **Offer the full chart.** Say that the books judge a year by the 流年 against the whole chart and the current 大運:
   the 太歲 is good or bad depending on whether it is the chart's 用神 (`luck-cycles.md` §6; 淵海 pp.211–212, 李峰's
   靳雲鵬 case: years that 犯太歲 brought promotion when they struck a 忌神 and death when they struck the 喜用).
   Ask for the birth date, time and place and run `cn bazi … --year Y`.
4. **With the full chart**, read the year as `luck-cycles.md` says (§4–§6), and mention the year-branch relation as one
   minor signal. 三命 §2.15: "天沖地擊，柱中原有，流年再遇，亦無大咎" — a relation already in the natal chart is not
   much worsened by the year.
5. **Close** with the reference-only reminder (health → doctor; legal or money → a professional).

Phrasing that fits the books: "In folk custom 2027 is a 沖太歲 year for people born in a 牛 year. The classics treat
a clash with the 太歲 as a warning sign only when it hurts what your chart needs; on the year branch alone it says
little about you personally. If you like, give me your birth date and time and I'll look at your chart for 2027."

## 5. 生肖 matching ("Are 鼠 and 馬 compatible?")

What the library says about pairs of birth-year branches:

| Relation | Pairs | What the books say |
|---|---|---|
| 六合 | 鼠牛, 虎豬, 兔狗, 龍雞, 蛇猴, 馬羊 | 培訓資料 (p.143) counts a 六合 / 三合 between the two people's day or month branches as 有緣; its case (p.146) calls 雞 and 牛 (酉丑, half of 巳酉丑) "相合為吉" |
| 三合 | 猴鼠龍, 豬兔羊, 虎馬狗, 蛇雞牛 | 培訓資料 (p.144): "喜男女時支兩人成互合或年支三合" |
| 六沖 | 鼠馬, 牛羊, 虎猴, 兔雞, 龍狗, 蛇豬 | 培訓資料 (p.144): 生肖 should not 刑 / 沖 / 剋 / 害 (e.g. 酉 and 卯 clash); but (p.144) the year branch weighs less than the month, day and hour branches, so a year-branch clash with a good rest of the pair still counts as a good match. 三命 §1.5 (ch.10) reads some clashing year pillars by 納音 as complementary (丙午 with 壬子, 丁巳 with 癸亥: "水火相濟…有夫婦配合之理"), though the same passage elsewhere calls such pairs 受傷 |
| 六害 | 鼠羊, 牛馬, 虎蛇, 兔龍, 猴豬, 雞狗 | The 合婚大忌歌 (淵海 p.44: "子鼠未羊頭，午馬怕青牛，蛇虎如刀刺，龍兔淚交流，雞狗兩相鬥，豬猴不到頭"; 培訓資料 p.144 has a variant: "從來白馬怕青牛，羊鼠相逢一旦休…"). 李峰 calls the song a copy of the 六害 theory and, with 滴天髓, rejects 害 as "穿鑿". 三命 §3.15 (ch.26) says the 鼠忌羊頭歌 "未分男女，不足憑也" (it is a 元辰 rule, which depends on sex). 培訓資料 (p.144) still says "六害犯者莫婚" |
| 三刑 / 相刑 | 虎蛇猴, 牛狗羊, 鼠兔 | 培訓資料 (p.144) lists 刑 among the relations to avoid; 三命 §2.25 judges 刑 by 納音 and says it can be good |
| 破 | 鼠雞, 兔馬, 龍牛, 羊狗, 虎豬, 蛇猴 | No library book applies 破 to 生肖 matching |
| 剋 (element of the two branches) | e.g. 卯 木 and 丑 土 | 培訓資料 (p.144) lists it too, except "男生肖五行克女生肖" (the man's branch controlling the woman's is allowed) |

**How much it is worth.** The same course that gives the song puts 生肖 first in a list of ten methods and then
weighs the 用神, day pillars and luck far more heavily (`compatibility.md` §3); it also says the year branch is the
weakest of the four. 三命 and 李峰 dismiss the song. 《破繹八字》 counts 納音合婚 among the year-based relics (§1).
`topics.md` §4 already treats the full charts as the real test. So:
1. Give the relation and the books' views in two or three lines, with the dissent.
2. Say that one in twelve people shares each animal; a year branch says almost nothing about two individuals.
3. Offer the full-chart comparison (`compatibility.md`) if both people agree to share their birth data.
4. Never say "you are incompatible" or "you should not marry" on a year branch.

## 6. 生肖 character notes

The library gives **no personality profiles by 生肖**. What it has:
- why each animal was assigned to its branch: odd / even claws and hooves (yang / yin), and images such as the rat
  hiding (子, the depth of yin), the horse running (午, full yang), the ox licking its calf, the lamb kneeling to suckle
  (淵海 p.48, quoting 《七修類纂》; 三命 §2.5 ch.16);
- 三命 §2.5's own critique of reasoning from the animals' elements: by the five elements the rat (水) should chase the
  horse (火) and the rooster (金) peck the hare (木), yet they do not; "十二辰之禽以氣性相剋則尤不相應";
- 陸 (p.45): 生肖, like blood types and sun signs, gives only 12 types.

If a user wants animal personality traits, say the library's 八字 books do not give them, describe the day master
instead (`fundamentals.md`, `topics.md` §9 report template), or say clearly that any animal traits are popular lore
outside these books.

## 7. 安太歲, 化太歲 and other customs (culture only)

- **What it is.** At lunar New Year many people go to a temple to register with or make offerings to the year's 太歲
  deity, especially in a 值 or 沖 year. 破繹 (p.91) describes it as a survival of year-based fortune-telling; no 八字
  book in the library prescribes it.
- **In the library.** 培訓資料 lists sixteen 改運 practices (names, colours, directions, house orientation …; ch.21)
  and, for marriage trouble, moving toward the 用神 direction, living apart for a while, divorce, and "陰陽法"
  (p.145); its couple case adds incense, charity, releasing animals, 風水 and names (p.146). Its trick for a chart
  without 天乙貴人: seek help from someone whose 生肖 is your 貴人 branch (p.44). 破繹 (p.201) notes that every
  神煞 rule breeds a matching cure (開運金牌, 斬桃花 …).
- **How to talk about it.** Describe the custom if asked, as culture: what people do, where it comes from. Do not
  recommend it as protection, do not say a year is dangerous without it, do not sell or name products, and do not
  imply that skipping it brings harm. Practical guidance belongs to the full-chart reading (`topics.md` §9–§10).

## 8. Pitfalls

- Using the lunar New Year animal for an 八字 question (§2), or the calendar year instead of the 立春 year.
- Calling a 值太歲 year "your bad year". The books' 真太歲 is a 60-year return and even that is disputed (§1).
- Mixing up the year-branch 沖太歲 with the books' 征太歲 / 反吟 (day pillar against the 流年), which is a full-chart
  signal (`luck-cycles.md` §6).
- Stacking 刑, 害 and 破 labels on one pair (巳申 is 刑, 破 and 合) as if each added weight.
- Fear language, or a 安太歲 / 化解 recommendation as a remedy (§7).
- Reading a third person's year (partner, boss) for private matters without their consent.
- Forgetting the closing reminder: reference only; health → doctor; legal or money decisions → a professional.

## Sources

| Tag | Book and places used | Local file (`.cache/text-cn/bazi/`) |
|---|---|---|
| 三命 | 萬民英《三命通會》: §1.5 納音取象 (ch.10), §2.5 地支屬相 (ch.16), §2.15 太歲 and §2.16 總論歲運 (ch.18), §2.24 六害 (ch.20), §2.25 三刑 (ch.20–21), §3.15 元辰 (ch.26) | `526909208-三命通会-精美排版.txt` |
| 淵海, 李峰 | 《淵海子平》 with 李峰's commentary: 六害 and 合婚大忌歌 pp.44–45, 生肖 p.48, 太歲 comment and 靳雲鵬 case pp.211–212, 論太歲吉凶 (病符, 死符) p.419 | `852113884-渊海子平.txt` |
| 培訓資料 | 《八字培訓資料》 (涵辰 school): 十二支配生肖 p.9, 太歲 (繼善篇 with commentary) pp.38–39, 貴人 by 生肖 p.44, 緣分 and 合婚 pp.143–147 | `976145575-八字培训资料-命局-大运-流年作用关系.txt` |
| 陸 | 陸致極《八字命理學基礎教程》: p.45 (12 生肖 vs 1.12 million charts), p.221 (剋沖合同 toward the 太歲) | `906157510-八字命理学基础教程-陆致极.txt` |
| 破繹 | 《破繹八字》: pp.19, 90–91 (year-based methods, 安太歲), p.47, p.201 | `980065450-破繹八字.txt` |
| 王亭之 | 《中州派紫微斗數初級講義》 p.27 (歲前十二神; 紫微 library) | `../ziwei/503197062-王亭之-中州派紫微斗数初级讲义.txt` |

Gaps: no library book states the 12-year 本命年 rule, 破太歲 or 合太歲 by name, 生肖 personality profiles, or the
modern 安太歲 ritual beyond 破繹's one sentence. The 立春 vs New Year question for folk 生肖 is not ruled on.
