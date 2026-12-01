# 八宅 Eight Mansions: 命卦, East/West groups, the eight 遊星, house 宅卦, placement

> **Use this file when** you work out a person's 命卦 (Ming Gua, Kua number) and their good and bad directions, the
> house's 宅卦 from its sitting, whether person and house match, and where the door, bedroom, bed head, desk, stove
> and toilet should go for each occupant; also for the other "personal direction" formulas the books add (文昌,
> 桃花, 福元, door by year branch). The engine command is `cn bazhai` (`../GUIDE.md` §8). The building's time chart is
> `flying-stars.md`; form always comes first (`form-school.md`).

## Contents
1. [What 八宅 is, and the sources](#1-what-it-is)
2. [命卦: the formula and the 立春 boundary](#2-ming-gua)
3. [East and West groups](#3-groups)
4. [The eight 遊星: derivation, table, meanings](#4-the-eight-stars)
5. [Ranking: where the books disagree](#5-ranking)
6. [The house: 宅卦 from the sitting](#6-the-house)
7. [Person and house](#7-person-and-house)
8. [Placement: door, bedroom, bed, desk, stove, toilet](#8-placement)
9. [Couples and families](#9-couples-and-families)
10. [Door-based and course variants](#10-variants)
11. [Other personal-direction formulas](#11-other-formulas)
12. [八宅 inside a 玄空 chart](#12-inside-a-xuankong-chart)
13. [Sources](#sources)

Page key as in `foundations.md`. The 遊星 meanings include illness and death statements from the books: give them
at the books' confidence (reading policy, `../../SKILL.md`), never as a diagnosis.

---

## 1. What it is

八宅 (Eight Houses, "East/West system") gives each person a trigram from their birth year and sex (命卦), each house a
trigram from its sitting (宅卦), and lays out eight "wandering stars" (遊星) over the eight directions from each. It is
timeless: no periods, no years (李 p.121 calls it a "five-minute" method for this reason). Its classic,
**《八宅明鏡》** (若冠道人, ed. 顧吾廬 1790), **is not in the library**; Lu (PDF 129–149) describes it and reproduces
its diagrams as images, and the modern books (Sang, Moran/Yu, Han, Erlewine, Yu, Diamond, 課件) give the full tables,
which all agree (checked against each other and against the line-change rule; VIP c31–32 and PLR pp.28–29 also
match). Sources named by Lu: 《黃帝宅經》, 《八宅經》, 《陽宅十書》, 《金光斗臨經》, 《陽宅三要》, 《八宅明鏡》.

Schools that reject it: 邵 (ch.38 §2: assigning rooms by 命卦 "has caused major errors"; he uses the owner's 八字 用神
instead), the 課件 course (p.71: 東西四命 matching "完全行不通，可以忽略"; it keeps the house's stars but drops the
person), 李 (p.121). Moran/Yu, Sang, Han, Diamond, Lu and Erlewine use it. Default: use it for **people** (who sleeps,
works and cooks where), with 玄空 for the **building** (Moran/Yu's division, p.12–13), and say it is one school.

## 2. Ming Gua

**Year**: the Chinese solar year beginning at **立春** (about 4 February). Births from 1 January to the day before
立春 belong to the previous year (Moran/Yu pp.85–87: "born 3–5 Feb: check the exact 立春"; Han Module 1 p.205; Sang
p.65; Bose pp.17–19; Erlewine p.428 for his annual number, to the minute). **The engine uses the 立春 instant; a birth
on 3–5 February needs the birth time and place.**

**Formula** (Moran/Yu pp.85–86; Han Module 1 pp.205–206; Sang pp.66–68; Diamond pp.25–27): Y = the solar year.
- **Male**: reduce the digits of Y to one digit d (repeat the digit sum); 命卦 = 11 − d; a result of 10 → 1. Equivalent:
  (11 − Y) mod 9, with 0 → 9.
- **Female**: d + 4, reduced to one digit. Equivalent: (Y + 4) mod 9, with 0 → 9.
- **5** has no trigram: **male 5 → 坤 2, female 5 → 艮 8** (all the books above).
- Checks: Moran/Yu 1954 male → 1 坎; 1961 female → 3 震; Han 1990 M 1 F 8, 2000 M 9 F 6, 1967 M 6 F 9; Sang 1940 male
  → 6 乾; 課件 2017 boy 坎, girl 艮.

| Number | Trigram | Phase | Group |
|---|---|---|---|
| 1 | 坎 | water | East |
| 2 | 坤 | earth | West |
| 3 | 震 | wood | East |
| 4 | 巽 | wood | East |
| 6 | 乾 | metal | West |
| 7 | 兌 | metal | West |
| 8 | 艮 | earth | West |
| 9 | 離 | fire | East |

**Variants and errors in the library (do not follow):**
- Year boundary at the **lunar** New Year (Shen pp.174–175, 181; she also gives no rule for 5, for results over 9 or for
  remainder 0); "before 7 Feb" (VIP c31); a fixed 4 Feb (Diamond, Han, McMathews, What-is) or 5 Feb (Sang p.65, whose
  own example treats 4 Feb 1951 as 1950); no boundary (PLR p.26). The default is the true 立春.
- Two-digit shortcuts (10 − n, 5 + n) need the 2000+ adjustment (9 − n, 6 + n; VIP c31); McMathews (p.44) and PLR
  (p.26) omit it (McMathews' "2014 male = 5" should be 4).
- 李 (pp.146–150) prints a quick method that makes the 命卦 depend on the current period: wrong, a 命卦 never changes;
  he also gives 2007 male as 3 (it is 2).
- Erlewine's 60-year tables (pp.188–190) pair years 60 apart, but the 命卦 repeats every 9 years: use the formula.
- Bose (pp.17–19): 1931 female printed 1, should be 9. Egyedy's chart (VIP c99) shifts five years. Lu's tables (PDF
  139) are scrambled by OCR.
- The 課件 rhyme (p.87) is the same rule as a count: 上元甲子 males start at 1, 中元 at 4, 下元 at 7 counting down;
  females at 5, 2, 8 counting up; "男中寄坤，女中寄艮".

Moran/Yu (p.88) warn that a person's colours come from their Four Pillars, not from the 命卦; the 命卦 element only
colours the gua personality and compatibility chapters (pp.88–93).

## 3. Groups

East four 坎 離 震 巽 (1, 9, 3, 4): good directions N, S, E, SE. West four 乾 坤 艮 兌 (6, 2, 8, 7): good directions NW,
SW, NE, W (Sang p.128; Han Module 1 p.202; Lu PDF 136–137). A person's four good directions are always the four
directions of their group; the four bad ones those of the other group. McMathews (p.46) omits NE from the West group;
an error.

## 4. The eight stars

**Derivation by changing lines** of the person's (or the house's) trigram, lines counted from the bottom (Sang
pp.99–106; Moran/Yu pp.94–96; Lu PDF 142–143, after 《八宅明鏡》, stated as which lines differ):

| Star | Dipper name | Phase | Lines changed | Meaning (Moran/Yu p.94; Sang pp.94–97; Han Module 1 pp.207–210; Erlewine pp.205–213; Diamond) |
|---|---|---|---|---|
| 生氣 Sheng Qi | 貪狼 | wood | top | vitality, prosperity, fame, business success; best to face for work |
| 天醫 Tian Yi | 巨門 | earth | bottom + middle | health and recovery, helpful people, steady income |
| 延年 Yan Nian | 武曲 | metal | all three | longevity, relationships, marriage, harmony |
| 伏位 Fu Wei | 輔弼 | wood | none | peace, stability, clear mind, study, sleep |
| 禍害 Huo Hai | 祿存 | earth | bottom | mishaps, quarrels, small losses, lawsuits |
| 六煞 Liu Sha | 文曲 | water | bottom + top | scandals, failed relationships, quarrels with authority |
| 五鬼 Wu Gui | 廉貞 | fire | middle + top | fire, theft, betrayal, accidents, lawsuits |
| 絕命 Jue Ming | 破軍 | metal | middle | serious illness, bankruptcy, the worst; Lu: "total loss of descendants"; Sang and Erlewine: "incurable disease" |

The 課件 hand rule (大遊年 翻卦掌, "上起下落，下起上落，中起中落，邊起邊落", pp.70–71) walks the same changes in the order
生 五 延 六 禍 天 絕 伏. Han Module 4's 小遊星 (pp.11–14) pairs the lines differently (巨門 ↔ 廉貞, 武曲 ↔ 祿存 swapped): it is a
separate 三合 貪狼 system for mountains and water; **never use it for 八宅** (`water-and-date-methods.md` §6).

**Directions by 命卦 (or by 宅卦)** — identical in Moran/Yu p.98, Han Module 1 pp.211–218, Sang pp.86–93, Lu PDF
143–145, VIP c31–32, PLR pp.28–29, 課件 pp.92–93:

| 命卦 | 生氣 | 天醫 | 延年 | 伏位 | 禍害 | 六煞 | 五鬼 | 絕命 |
|---|---|---|---|---|---|---|---|---|
| 1 坎 | SE | E | S | N | W | NW | NE | SW |
| 2 坤 | NE | W | NW | SW | E | S | SE | N |
| 3 震 | S | N | SE | E | SW | NE | NW | W |
| 4 巽 | N | S | E | SE | NW | W | SW | NE |
| 6 乾 | W | NE | SW | NW | SE | N | E | S |
| 7 兌 | NW | SW | NE | W | N | SE | S | E |
| 8 艮 | SW | NW | W | NE | S | E | N | SE |
| 9 離 | E | SE | N | S | NE | SW | W | NW |

- Errors to avoid: Erlewine p.194 prints 坎 生氣 as NE (it is SE; NE is 坎's 五鬼); McMathews' love / health / success
  table (p.45) swaps 天醫 and 生氣 for six of the eight trigrams.
- **Plain-language names** (Diamond pp.25, 77–123): 生氣 "personal wealth", 天醫 "benefactors", 延年 "public and private
  harmony", 伏位 "meditation and sleep", 禍害 "argumentative", 五鬼 + 六煞 "accidents, mishaps, illness", 絕命 "personal
  setbacks and poor finances". Bose's "2021 auspicious direction" (p.20) is simply each 命卦's 延年.
- **When a star acts** (課件 pp.64–65, a course claim): 生氣 in 亥卯未 / 寅午戌 years, 天醫 寅午戌, 延年 巳酉丑, 伏位
  亥卯未 / 寅午戌, 禍害 寅午戌, 六煞 申子辰, 五鬼 寅午戌, 絕命 巳酉丑.

## 5. Ranking

All agree that 生氣 is best and 絕命 worst. The middle is disputed:

| Book | Good, best first | Bad, least bad first |
|---|---|---|
| Sang (pp.94–97: A–H) | 生氣, 天醫, 延年, 伏位 | 禍害, 六煞, 五鬼, 絕命 |
| Han Module 1 (Yap Cheng Hai's scores, pp.207–210) | 生氣 +90, 天醫 +80, 延年 +70, 伏位 +60 | 禍害 −60, 五鬼 −70, 六煞 −80, 絕命 −90 |
| Erlewine (pp.203–213) | 生氣, 天醫, 延年, 伏位 | 禍害, 五鬼, 六煞, 絕命 |
| Moran/Yu (p.94: F1–F4, H1–H4) | 生氣, **延年, 天醫**, 伏位 | 禍害, 六煞, 五鬼, 絕命 |
| Yu (p.24) | 生氣; 天醫 ≈ 延年 "depending on the requirement"; 伏位 | 禍害, 六煞, 五鬼, 絕命 |

**Default: 生氣 > 天醫 > 延年 > 伏位 and 禍害 < 六煞 < 五鬼 < 絕命** (the good side as Sang, Han and Erlewine; the bad
side as Sang, Moran/Yu and Yu). Better still, follow Yu: choose the star whose meaning fits the need (延年 for a
relationship, 天醫 for recovery, 生氣 for work) and say the order is disputed when it changes the advice. 八宅明鏡's own
order cannot be checked (not in the library).

## 6. The house

- **宅卦 = the trigram of the sitting side** (Sang p.71; Moran/Yu p.138; Yu p.23; Erlewine pp.234–245; Lu PDF 140;
  課件 pp.62–75). A house that faces south sits north: 坎宅. Goh (2020 chunks 13–16) names houses by their facing; do
  not follow.
- Facing degrees by house (VIP c12–13; Yu p.23):

| 宅卦 | Sits | Faces | Facing range |
|---|---|---|---|
| 坎 | N | S | 157.5–202.5 |
| 艮 | NE | SW | 202.5–247.5 |
| 震 | E | W | 247.5–292.5 |
| 巽 | SE | NW | 292.5–337.5 |
| 離 | S | N | 337.5–22.5 |
| 坤 | SW | NE | 22.5–67.5 |
| 兌 | W | E | 67.5–112.5 |
| 乾 | NW | SE | 112.5–157.5 |

- The house's eight stars are laid out from the 宅卦 with the same table (§4): e.g. a 坎宅 has 生氣 in the SE, 絕命 in
  the SW (課件 pp.92–93). East houses (坎 離 震 巽) and West houses (乾 坤 艮 兌) (Diamond p.187).
- **Which side is the sitting** follows from the facing, and finding the facing is the hard part (`../GUIDE.md` §3.2).
  For 八宅, Lu (PDF 140) and most manuals take the sitting opposite the main entrance; Sang (pp.80–81) uses the
  facing side (main entrance, traffic, living rooms in front) with exceptions; the 課件 course uses light and lower
  ground (pp.37–38); VIP (c8–12) says 八宅 weighs the sitting and the door together. Use the same facing as for the
  玄空 chart, and say so.
- **Plan division**: lay the eight sectors from the centre of the plan, the same as for 玄空 (`interior.md` §2); Sang
  (pp.115–128) writes the house letters and each occupant's letters in every sector of a 3 × 3 grid.

## 7. Person and house

- **Same group = good fit** (Sang p.128; Lu PDF 147–148, after 《八宅明鏡》 p.15; Diamond p.124: compatibility also by
  element). A West-group person in an East house is the classic mismatch. When they don't match: adjust doors and
  bedrooms to the person's good directions (Lu), use a side door in a good sector (Sang: a 兌 house whose door sits in
  its 絕命 E can use a NE door instead), and orient the bed and desk to the person (Sang pp.122–124).
- **House or person first?** Sang (p.121): the sitting (house trigram) matters more than the door, and the house trigram
  cannot change while the door can. Erlewine (p.248, citing Joey Yap): a good palace with a poor personal facing beats
  a bad palace with a good personal facing; shared rooms (kitchen, living room, bathrooms) follow the house gua, a
  single person's bedroom or study may follow the personal gua, a couple's bedroom the house gua (pp.247–248, 298,
  326). Lu: the householder's 命卦 decides the master bedroom; the others by their own.
- **Default:** house stars for shared rooms and the door; each person's stars for their own bed, desk and seat; say
  where they conflict and give both readings.

## 8. Placement

Han's list (Module 1 pp.219–223) is the fullest; the others agree except where noted:

| Item | Where (palace) | Which way it faces / points |
|---|---|---|
| Main door | a good palace (Sang p.125: best in 生氣: 震宅 S, 巽宅 N, 離宅 E, 坎宅 SE, 坤宅 NE, 兌宅 NW, 乾宅 W, 艮宅 SW; never in the four bad) | facing a good direction (from inside looking out, Han p.96) |
| Kitchen | a bad palace (Han; Sang pp.143–146; Lu; Erlewine p.297; Yu p.24) | kitchen door facing a good direction |
| Stove | sited in a bad palace of the room (it "burns off" the bad qi) | its **fire mouth** (the side the fuel or power comes from) facing a good direction (Han; Sang; Lu); Sang: a 天醫-facing stove "makes herbal medicine work better" (his claim) |
| Bedroom | a good palace (Han; Erlewine p.326); Sang (p.128): best in 伏位, then 延年, 天醫, 生氣 | its door facing a good direction |
| Bed | in a good palace of the room | **crown of the head** toward a good direction (Sang; Han; VIP c30); see below for which |
| Desk, study | a good palace | **facing** a good direction (Han; Moran/Yu p.97: 生氣, then 延年, 天醫) |
| Toilet, bathroom | a bad palace (all) | door facing a bad direction (Han); Erlewine p.327: a toilet in the 生氣 palace wastes the best room |
| Stairs, back door, altar | good palaces (Han); altar in 天醫 (課件 pp.90–91) | altar facing a good direction |
| Storage, laundry | bad palaces (Lu PDF 147–148; Yu p.24) | — |
| Fireplace | a bad palace (Han) | — |

**Sleeping direction — disagreement:**
- Moran/Yu (p.97; also Diamond p.25): head toward **伏位** for the most peaceful sleep, then 天醫, 延年; 生氣 can cause
  insomnia. Diamond allows 生氣 for "wealth luck, not sounder sleep".
- VIP (c30) and many popular books: head toward the person's best direction (生氣).
- Sang (p.128): bedroom best in 伏位, then down the list; bed toward any good direction.
- **Default:** for sleep, 伏位 first (Moran/Yu, Diamond, and Sang's bedroom order agree); offer 生氣 only when the
  person asks about career and sleeps well.

**Facing vs back:** Diamond (p.79): when concentrating alone, sit with your **back** to a good direction; when dealing
with others, **face** it. Moran/Yu (p.97) and Han face it at the desk. Default: face a good direction at a desk; Diamond's
rule as an option for solitary concentration.

**Form overrides direction.** Never seat someone with their back to the door or put a bed under a beam for the sake
of a good direction (李 p.58; Moran/Yu pp.118–121; Tan pp.33–36): check `interior.md` first, then pick the best
remaining direction.

**Suppressed palaces** (Han Module 1 pp.224–225): a toilet or kitchen over a good palace "suppresses" it (over 生氣:
infertility, miscarriage, few or dull children; over 天醫: weak health, low income; over 延年: short life, divorce; over
伏位: short life, no money for medicine); over a bad palace it suppresses the bad (no disaster, riches). These are
Han's statements, given at his confidence with the health reminder.

## 9. Couples and families

- **Spouses in different groups** (Sang pp.122–124): separate bedrooms, or a bedroom good for one and the bed's crown
  direction set for the other. VIP (c30): a direction good for both; otherwise the head of the family's. Erlewine: a
  couple's bedroom follows the house gua.
- **Children**: Shen (pp.34–37) puts each child's bedroom in the sector of their trigram's family member (eldest son E,
  eldest daughter SE …), near the parents; this is her family-member rule, not 八宅. Under 八宅, each child by their own
  命卦.
- Diamond's 命卦 compatibility by phase (p.124): 坎 and 離 compatible but controlling.

## 10. Variants

- **宅性 by the door** (課件 p.73, "以星定宅性"): fix the 宅卦 by the sitting, then lay 伏位 on the door's trigram and see
  which star falls on the sitting palace: a 坎宅 with a 震 door gets 天醫 on 坎 = "天醫宅" (good); with a 兌 door
  禍害 = "禍害宅". The course's own; not in the other books. Also: the door belongs to the man of the house, the stove to
  the woman (p.73).
- **樓層五行** (課件 pp.75–83): floors given elements from the 八宅 star on the facing palace, ascending by production
  with some floors doubled; from 11 floors up by the 河圖 last digit (1/6 water, 2/7 fire, 3/8 wood, 4/9 metal, 5/0
  earth). The course's own scheme; other schools use the 河圖 digit for every floor.
- **財位** (課件 pp.90–91): 生氣 first, 天醫 second. Shen (p.143) puts a business's wealth corner in the SE or diagonally
  opposite the entrance; Goh (2020 chunk 12) describes and rejects the diagonal corner. The diagonal "wealth corner" is
  BTB practice (`interior.md` §13).
- **文昌位 by house** (課件 p.91): 坎 NE, 離 S, 震 NW, 巽 SE, 兌 SW, 乾 E, 艮 N, 坤 W (the position of 4 when the 宅卦's
  number is flown into the centre).

## 11. Other formulas

The books add several person-direction formulas from 八字 shensha and branch relations. They are not 八宅; give them as
the named book's practice.

- **文昌 by birth year** (Yu p.33; year from 立春), by the last digit of the year (= the year stem's 文昌): 0 NW, 1 N,
  2 NE, 3 E, 4 SE, 5 S, 6 SW, 7 W, 8 SW, 9 W. A desk there, or the SE palace (star 4) as an alternative (p.34).
- **桃花 (peach blossom)** by year branch (or day branch, the newer practice): 寅午戌 → 卯 E; 亥卯未 → 子 N; 申子辰 → 酉 W;
  巳酉丑 → 午 S (Yu pp.30–32; Zi p.85; Diamond p.114 with vase colours). Fresh flowers in clean water there, for single
  people only (Yu: married people should not activate it; Diamond: stop once in a relationship). Zi (p.85): in the year
  or month = happy marriage, in the day or hour = affairs (his claim).
- **福元** (李 pp.56–58): the two other branches of the birth-year animal's 三合 group are good for the door and bed
  (午 → 寅, 戌); avoid the one that clashes with the current year. He calls it the street-level 三合 method, inferior to
  三元.
- **Door by the owner's branch** (Zi pp.51–55): from the centre of the unit, a door on the owner's year-branch 三合 or
  六合 partners, or on the day stem's 天乙貴人 branches (甲戊庚 丑未, 乙己 子申, 丙丁 亥酉, 壬癸 卯巳, 辛 午寅), is good; on the
  六沖 branch bad; on 刑, 害, 破 milder.
- Diamond's branch formulas (pp.85–130; year from 4 Feb): creativity direction by year branch; draining direction =
  the clashing branch (avoid entering or sleeping toward it); "lucky money spot" = the year stem's 祿 branch (her 乙 → "E3"
  is an error for E2); 孤辰 / 寡宿 "lonely" sleeping directions; a "no marriage" house sitting on the branch after one's own
  ("no remedy", her claim).
- 五音姓利 by surname (Lu): historical only (`form-school.md` §10).

## 12. Inside a 玄空 chart

Han (Module 4 pp.184–186): a person's **伏位 palace** (the palace of their 命卦 trigram) is their "Life Palace" in the
house's flying-star chart: its mountain star shows their health and family support, its water star their wealth and
career. 李 (pp.146–150) reads the person's 命卦 star against the chart's centre pair (a 二黑 person in a 7運 壬山丙向
house, centre 3-2: wood controls earth = bad). These are the only bridges between 八宅 and 玄空 in the library.

---

## Sources

| Tag | Book | Library file (`.cache/text/fengshui/`) |
|---|---|---|
| Moran/Yu | Moran, Yu, Biktashev, *The Complete Idiot's Guide to Feng Shui* (part 1) | `959210102-The-Complete-Idiot-s-Guide-to-Feng-Shui-1.txt` |
| Yu | Joseph Yu, *Feng Shui 101* | `634314470-fengshui-101.txt` |
| Sang | Larry Sang, *The Principles of Feng Shui* (Book One) | `399934066-The-Principle-of-Fengshui-Larry-Sang.txt` |
| Han Module 1 / 4 | Master Han, *Feng Shui Disciple Course – Module 1*; *Practitioner Course – Module 4* | `853922299-Master-Han-Feng-Shui-Teachings-Module-1.txt`; `853922284-Master-Han-Feng-Shui-Teachings-Module-4.txt` |
| Lu | Su-Ju Lu, *Dialogue with Feng Shui* (witness to 《八宅明鏡》) | `683477083-251352-Dialogue-With-Fengshui.txt` |
| Erlewine | Michael Erlewine, *The Art of Feng Shui* | `37219326-The-Art-of-Feng-Shui.txt` |
| Diamond | Kartar Diamond, *The Feng Shui Matrix* | `474179483-FENG-SHUI-pdf.txt` |
| 課件 | 《风水课件笔记版》 | `587622146-风水课件笔记版.txt` |
| 李 | 李居明《風水改運學》 (file titled 风水学入门) | `738901983-风水学入门.txt` |
| 邵 | 邵偉華《風水規律學》 | `832973199-風水規律學-完整版-邵偉華风水规律学-邵伟华.md.txt` |
| Zi | Alex Zi, *Practical Feng Shui 101* | `600103819-Practical-Feng-Shui-101.txt` |
| Shen | Zaihong Shen, *Feng Shui: Harmonizing Your Inner & Outer Space* | `854828880-Feng-Shui-Harmonizing-Your-Inner-Outer-Space-Shen-Zaihong-2001.md.txt` |
| Goh 2020 | David Goh, *Secrets of Millionaire Home Feng Shui* (2020) | `461012716-Secrets-of-Millionaire-Home-Feng-Shui-pdf.md.txt` |
| Tan | Cliff Tan, *Feng Shui Modern* | `feng-shui-modern-9781526639998-9781526640000-9781526645951.txt` |
| VIP | *Feng Shui VIP Tips* (chunks; 八宅 table and Kua formula only) | `522239767-Feng-Shui-VIP-TIPS.txt` |
| Bose | Jayashree Bose, *#WFH Feng Shui Guide* | `511787607-WFH-Feng-Shui-Guide-Jayashree-Bose.txt` |
| PLR | *Feng Shui Made Simple* (PLR Niche Club; tables only) | `867098519-feng-shui-made-simple-plr-niche-club.txt` |
| McMathews | Joline McMathews, *Feng Shui: From Beginner to Expert* (errors only) | `987705100-Feng-Shui-From-Beginner-to-Expert-Illustrated-Version-Start-Using-Feng-Shui-Today-to-Attract-Happiness-and-Success-Feng-Joline-McMathews.txt` |
| What-is | *What is Feng Shui?* (Kua table, as a check) | `527650295-What-is-Feng-Shui.txt` |
