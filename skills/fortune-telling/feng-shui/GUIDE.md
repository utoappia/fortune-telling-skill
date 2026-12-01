# 風水 Feng shui — method guide

> `cn X …` below = `cn X …` (see `../SKILL.md`). The references are in `references/`.

**What the method is.** Feng shui (風水, 堪輿) reads a **place**: a home, flat, office, shop or plot. It looks at what
surrounds it (form school, 巒頭: what stands behind and in front, water and roads, the shapes and sha nearby), at the
people who live there (八宅 Eight Mansions: each occupant's 命卦 and good directions), at the building in time (玄空飛星
Flying Stars: a chart from the building's period and facing, with the year's and month's stars), and at the rooms
(entrance, bed, desk, stove, toilet). The definition comes from 《葬書》: "氣乘風則散，界水則止 … 故謂之風水" (qi scatters in the
wind and stops at water). The engine computes the 玄空 chart and the 八宅 directions; the form and the floor plan are read
from what the user describes or shows.

**Sources.** 36 library books (`../book-notes/feng-shui/`) and five public-domain classics from Wikisource (《葬書》,
《撼龍經》/《疑龍經》, 《青囊奧語》, 《天玉經》 四庫本, 蔣大鴻《地理辨正》 卷一–二), the root texts the modern books interpret. The
mainstays: Moran / Yu / Biktashev (*Complete Idiot's Guide*, part 1), Joseph Yu (*Feng Shui 101*), Master Han (Modules 1
and 4), 李居明《風水改運學》, Larry Sang, Kartar Diamond, Alex Zi, 白鶴鳴《圖解風水100例》, 邵偉華《風水規律學》, Erlewine, Shen,
Tan, Lu; the popular and BTB books are used where they are the only source (selling a home, office maps) or flagged.
Every claim in `references/` is attributed by book and page; each file ends with its `## Sources` table.

## 1. What it covers here, and what not

- **A reading for a place**: where to put the bed, desk, stove; which rooms suit whom; what the surroundings mean; what
  the building's chart and this year's stars favour or warn about; whether a home to buy or rent looks good; how to
  present a home for sale; office layout; when to start renovations (which sectors to leave alone this year).
- **Not a person's fate.** Feng shui does not read character or a life; for that use 八字, 紫微 or Western
  (`../SKILL.md`). The person enters only through their 命卦 (birth year and sex) for directions.
- **With 八字** only where the books do it: matching the surroundings or colours to the owner's 用神 / 喜神 (Zi p.38; 邵
  ch.38, who uses 八字 instead of 八宅; Goh and 白 mention the occupants' 八字 without a method). If the user wants that,
  run `cn bazi` and read its 用神 with `../bazi/references/practical-elements.md`, and say it is those authors' practice.
- **Timing a move or works** is a date question: `../shared/zeri.md` or `best-time` for the day; this guide only says
  which sectors are afflicted in that year (`references/flying-stars.md` §10).
- **Graves** (陰宅): the classics are burial texts, but the skill reads homes and workplaces; for a grave say the books
  treat it separately (Han Module 4 pp.187–199) and give form principles only.
- **Not offered**: product recommendations, rituals, any claim that a layout treats or prevents an illness
  (`references/remedies.md` §5).

## 2. Schools and the defaults

| Question | Default (and why) | Alternatives in the library |
|---|---|---|
| Which map | **Compass**: directions from the centre of the plan by compass (Moran/Yu, Yu, Han, Sang, Diamond, all the Chinese books) | the **BTB / Black Hat** door-based map (Lin Yun; Ajmera, Ziegler, What-is): a separate modern Western school, used only when the user asks for it, never mixed (§5) |
| Order | **Form first**, then 八宅 for people, then the 玄空 chart, then the year (李 "巒頭勝理氣"; Tan; Han; 葬書 "以勢為難，而形次之，方又次之") | — |
| People's directions | **八宅** by 命卦 (Sang, Moran/Yu, Han, Lu after 八宅明鏡) | 邵: the owner's 八字 用神 instead; 課件: the house only, ignore the person |
| The building in time | **玄空飛星, 下卦 charts** (Moran/Yu, Han, 李, Diamond) | Sang's timeless 紫白 house-number system; 邵's 五黃 only; 三合 water formulas (`references/water-and-date-methods.md`) |
| Disagreements | state the default, give the other reading when it would change the advice | each reference file lists them with pages |

## 3. Intake

Ask once, briefly, for what is missing (the user is not expected to know the terms):

### 3.1 The question and the place
What they want to know (a whole home, one room, buying, selling, an office, this year), the kind of building (house,
flat, office, shop) and the floor for a flat.

### 3.2 The facing (向)
The facing of the **building** sets the chart; it is **not necessarily the front door** (Yu pp.9–10; VIP c8–12). How to
find it:
- **House**: the side it was built to face, which is usually the side with the main entrance, the road, the most light
  and windows, and the living rooms; the back has the garden, the kitchen and bathrooms, the drainpipes (VIP c8–12; Sang
  pp.80–81). Han (Module 1 pp.246–252) ranks: main door (90% of cases), then the most yang side (road, noise, people,
  open space), the most open wall, the longest side; a door in another wall still gives the facing if it lies in the same
  trigram. Unclear house: the brightest side, the foyer, the approach road (Yu p.10).
- **Flat — disagreement.** Yu (pp.13–15): the unit's own facing outranks the building's: the side with most windows or
  the balcony, then the road or garden side, then the building's facing; confirm against past events. Goh (2020 chunks
  13–14, 20): the balcony, or the main living-room window without one (and for some Singapore HDB types the corridor
  door). Tan (pp.54–55): the main window. 李 (pp.11–12, 124, 160–161): up to the 5th floor the building's facing at its
  door; in large estates the flat's own door; and 沈氏's rule, "the building first, then the door". The 課件 course
  (pp.37–38): by light and lower ground, never by the door; Wikipedia (pp.13–14): the building's. **Default: Yu's** (the
  flat's own window / balcony side when it is clear, otherwise the building's facing), and say so; when the two differ,
  read both charts and let the user check which fits the household's past.
- **Facing vs door**: the door's location decides which qi enters and its facing how much (Yu pp.9–10); read the door
  separately (`references/interior.md` §3).

### 3.3 The compass reading
- Degrees from **magnetic north**, taken on site: stand outside at the facing side, back to the building and parallel
  to it, away from cars, gates and metal, three readings (left, centre, right), keep the centre or the median (Moran/Yu
  pp.134–136; Sang pp.83–84; Diamond pp.49–50; KEW p.25). A phone compass is fine if set to **magnetic** north.
- **Declination**: no correction for a reading taken on site (Diamond p.49; Zi pp.10–11). A bearing from a map or a
  satellite view is true north: convert it to magnetic with the local declination before giving it to the engine (Zi
  p.11; declination can exceed a whole mountain, e.g. about 20° in Auckland). Say which was used.
- Within 3° of a mountain boundary the chart is 兼向 and uncertain (§7); ask for a second reading.
- Details: `references/foundations.md` §9.

### 3.4 The building's period
The year the building was **completed** (roof on) — the default (Moran/Yu p.146; 李 pp.161–162; Zi pp.7–8; Shen p.49;
Xu p.171) — or the year the current occupants **moved in** (Han Module 1 pp.232–236; Wikipedia pp.21–22); Goh wants
both. Ask for the completion year; if the two dates fall in different periods, read both charts and say which is which.
A gutted roof or a rebuild makes a new chart (Diamond pp.168–175; 李). Never guess the period from the style of a building.
Period 9 runs from 立春 2024 to 立春 2044 (`references/foundations.md` §8).

### 3.5 The floor plan
A sketch or photo with north marked, or a description: where the main door, bedrooms (whose), kitchen and stove,
bathrooms, stairs, study or desk, living room are; missing corners or extensions; what is in the centre. The engine does
not read plans; you lay the eight sectors over the plan from its centre (`references/interior.md` §2).

### 3.6 The occupants
For 八宅, each relevant person's **birth date, sex, and (for births 3–5 February) the birth time and place** — the 命卦 year
starts at the 立春 instant. Only what the question needs: the person whose bed or desk it is, or the household head and
spouse. Ask before reading a third party's directions.

### 3.7 The surroundings
What is behind, left, right (as seen from the door looking out) and in front: taller buildings, hills, open space,
water, roads (and where they come from and go, inside or outside a bend, fast or quiet), junctions pointing at the
building, sharp corners, gaps between towers, neighbours such as hospitals, substations, places of worship. A map link or
photos help (`references/form-school.md` §11).

## 4. Reading workflow

1. **Form** (`references/form-school.md`): the four animals or their city stand-ins, the 明堂, water and roads, shapes,
   sha, missing corners, neighbours. Note what the books warn about and what they suggest.
2. **People: 八宅** (`references/eight-mansions.md`): `cn bazhai` for each person (and `--sitting` for the house): 命卦,
   group, the eight directions; person–house match; door, bed head, desk and stove directions.
3. **The building: 玄空 chart** (`references/flying-stars.md`): `cn xuankong` with the facing and the period: the formation
   (旺山旺向, 上山下水, 雙星到向 / 到坐 and the special patterns), the timely stars in period 9 (9, then 1, 2; 8 retiring), where
   the timely mountain star wants height and the timely water star wants water or openness, how the form found in step 1
   meets the chart, the door's palace, the 零神 / 正神 sides.
4. **The year and month**: add `--year` (or `--month`): annual stars over the house stars (李's 生入 … 勞死), 五黃 and 二黑,
   太歲, 歲破, 三煞: which sectors to keep quiet, where not to dig or renovate.
5. **Rooms** (`references/interior.md`): each room the question is about, with the form rules (command position, beams,
   doors in line) first, then the person's directions and the room's stars.
6. **Remedies** (`references/remedies.md`): move or change use first; element remedies only where a book prescribes them;
   contested cures flagged; excluded advice never given.
7. **Check**: where the methods disagree (a good 八宅 direction in a bad star palace; a form problem in a good sector),
   say so (§6). Form outranks the compass.

### 4.1 A question about the world (a year or month for everyone)

The books read places, not world events: no library book forecasts a year's politics, economy or disasters from the
flying stars, and none offers period-9 social commentary (`references/flying-stars.md` §11). So in a world reading 風水
gives only what holds for every building that year, with no facing needed:
- **The year's board** (`cn xuankong --year Y`, from 立春; `references/flying-stars.md` §9–10): the centre star, where
  五黃 and 二黑 fall, the timely 8, 9, 1 and 4, and 太歲, 歲破, 三煞: the directions where no digging, demolition or
  major building work should start that year, and which sectors to keep quiet. For a month, `cn xuankong --month
  YYYY-MM` adds the monthly star the same way. Add `--tz` for local start and end times.
- **The period**: period 9 (立春 2024 to 立春 2044), 離 and fire (Xu p.171); 9 ruling, 8 retiring, 1 and 2 coming (§11).
- Phrase it as practical direction advice for homes and building work. Give no events or forecasts from it, and say the
  books stop there. If the user names a building (or their home) and gives its facing, read it with §4 steps 3–4.

## 5. Which map to say you are using

Always state the map when giving sector advice: "by compass direction (classical)" or "by the door-based BTB map". If a
user asks for "the wealth corner" or "the relationship corner", ask which they follow, or explain that the classical
methods have no fixed wealth corner (wealth goes with the timely water star, the 零神 side, or the person's 生氣), while
the BTB map puts it at the far left from the door. Never lay both maps on one plan (KEW p.43). BTB details and the books'
positions: `references/interior.md` §13.

## 6. Presenting the result

Follow `../SKILL.md` "Presenting the answer": results, not technique.
- Say what to do and why it matters in plain words: "keep the bed against the solid wall opposite the door, head toward
  the north-west; the north-west room suits you best for sleep", "the south side of the flat is the one to keep open and
  bright this period", "avoid drilling or renovating in the north this year". No star numbers, palace or formation names
  unless the user asks how.
- Order: what is good about the place; the main issues (at most three or four); concrete changes room by room; the
  year's cautions with dates (the year runs from 立春: quote the engine's `start` / `end`).
- Echo the inputs: facing in degrees and as a direction, which side was taken as the facing and why, the period and
  which date fixed it, the 命卦 and the birth data used, and any uncertainty (a reading near a mountain boundary, a flat
  whose facing is unclear, a birth near 立春).
- When schools contradict on something that matters (e.g. 八宅 says the north-east bedroom suits you, the building's chart
  marks it for this year's illness star), name them plainly and let the user weigh it.
- The books' warnings about illness, accidents, fertility or money from a star, a sha or a missing corner are reported
  at their confidence as what the tradition associates ("the books link this combination to quarrels at home"), never
  as a forecast of what will happen. Every reply ends with the reference-only reminder; health worries add: consult a
  doctor; legal or financial decisions about a property: a lawyer, surveyor or financial adviser.

## 7. What to recommend, and what never

**Recommend** (attributed to the tradition, offered, not pressed):
- placement and use: bed, desk, sofa, stove; which room for whom; which door to use; what to keep quiet this year;
- form fixes: hedges, fences, walls, curtains, planting, a curved path, double glazing, lighting, decluttering, repairs;
- colours and materials by the books, with their school (the five-phase mediator, `references/foundations.md` §3;
  room colours, `references/interior.md` §12); real elements over symbols;
- water and height by the chart and period (`references/flying-stars.md` §6, §8);
- a professional on-site survey for a purchase decision, alongside the ordinary surveys a buyer needs.

**Never** (`../SKILL.md` reading policy; `references/remedies.md` §5):
- product or shop recommendations, "you need to buy …", paid rituals, red-envelope "cures", 生基 services;
- fear ("this house will make you ill"), or presenting a sha or star as a threat only a purchase can avert;
- any claim that a layout, object or colour treats, prevents or replaces treatment of an illness or infertility; advice
  that delays medical, legal or financial help; health symptoms go to a doctor;
- advice meant to harm a neighbour or a family member (mirrors aimed at others; Diamond's case, pp.171–173);
- Vastu or other non-feng-shui systems presented as feng shui; gambling numbers.

## 8. Commands

`cn xuankong` and `cn bazhai` (`cn help` lists their flags). JSON out; the engine cites its rules and sources.

```
cn xuankong --facing 195 --date 2008-06-01 --date-is completion            # period from the completion date (default basis)
cn xuankong --facing 195 --date 2025-03-10 --date-is move-in               # the move-in chart, as a second reading
cn xuankong --facing 午 --period 9                                         # by mountain (or 子山午向, 坐子向午, N1…NW3) and period
cn xuankong --year 2027 --tz America/Vancouver                             # no building: the year's board alone (a world reading, §4.1)
cn xuankong --facing 195 --period 8 --year 2027                             # + the 2027 annual stars (立春 to 立春), 五黃, 二黑, 太歲, 歲破, 三煞
cn xuankong --facing 195 --period 8 --month 2027-03                         # + the solar month (from its 節) whose 節 falls in March 2027
cn xuankong --facing 195 --period 9 --heshi pair                            # 合十 as 山 + 向 = 10 (default yun: 李's 運 + 山/向)
cn bazhai --date 1985-11-02 --sex f                                         # 命卦, group, the eight directions
cn bazhai --date 1990-02-04 --time 10:00 --tz Asia/Taipei --sex m           # birth near 立春: the time decides the year
cn bazhai --date 1985-11-02 --sex f --sitting 子                             # + the house 宅卦 (sitting: degrees, mountain, trigram, N…NW) and the match
cn bazhai --date 1985-11-02 --sex m --year-boundary feb4                    # the books' fixed 4 / 5 Feb boundaries (default lichun)
```

`cn xuankong` JSON: `input`; `period` (number, 元, trigram, `start` / `end` at 立春, the date basis and a `dateNote` on the
completion vs move-in disagreement); `periodTable`; `facing` (degrees, mountain, palace, direction, `offset` in the
mountain, `position` 正向 / 兼向 / 出卦 / 出線 with a note) and `sitting`; `flight` (運 / 山 / 向 centre stars, 順 / 逆 and why);
`palaces` (each palace's 運星, 山星, 向星, their timeliness, the year / month star); `grid` (south at the top);
`formations` (each pattern, present or not, with its rule and source); `centre` (入囚 locks and when they apply);
`stars` (timeliness of 1–9 by 李, Moran/Yu and Sang); `annual` / `monthly` (star, dates, 五黃, 二黑, 太歲, 歲破, 三煞);
`mountains` (the 24 with degrees, 元龍, 陰陽); `notResolved` (替卦, daily / hourly stars, 城門訣 and water formulas: text
guidance only); `notes`; `sources`.

`cn bazhai` JSON: `input`; `year` (the 命卦 year by the 立春 instant, with the 4 / 5 Feb alternatives and a warning when
they differ); `kua` (number, trigram, element, group, the arithmetic); `directions` (the eight stars with direction,
trigram, mountains, degrees, Dipper star, element, good / bad, Yap's score, Sang's letter); `house` and `match` with
`--sitting`; `rankings` (the books' four orders: none is the engine's); `rules`; `sources`.

Not computed (text guidance): form, the floor plan, 替卦 (兼向) charts, 城門訣, the 三合 and 玄空大卦 water and date formulas,
日照山 (`references/water-and-date-methods.md`), daily and hourly stars.

## 9. Pitfalls

- **Compass map vs BTB map.** State which; never mix (§5). The life-area "compass map" (wealth SE, love SW) is the popular
  compass version of BTB's aspirations, not 八宅 or 玄空.
- **Facing vs door.** The building's facing, not the door's, sets the chart (Yu); a flat's facing is disputed (§3.2).
- **Sitting names the house.** 子山午向 sits 子 and faces 午; Goh names houses by their facing (non-standard).
- **立春 boundary.** The 命卦 year, the period start, the annual star and the 三煞 all change at the 立春 instant (about
  4 February), not on 1 January and not at the lunar New Year (Shen's lunar table and VIP's "before 7 Feb" are wrong);
  months change at each 節, not on the 1st. Let the engine compute them.
- **Magnetic vs true north**: site readings are magnetic; map bearings must be converted (§3.3).
- **兼向 and 替卦.** Within 3° of a mountain boundary the books call for a replacement-star chart that no library book
  gives (the 青囊奧語 verse states only four of the groups); the engine gives the 下卦 chart and flags it. On a trigram line
  (出卦) say the reading is uncertain and re-measure.
- **Period 9** began at 立春 2024 in every book that names it (Shen's 2004–2025 for period 8 is the outlier); the 玄空大卦
  卦運 calendar (period 9 from 2017) is a different system. Most library books were written for periods 7 and 8: their
  "lucky 8" and period-8 water and facing lists (KEW p.31, Diamond, 李) must be re-read for period 9, not copied. Under
  下卦 rules period 9 has no 旺山旺向 at all (`references/flying-stars.md` §4).
- **Completion vs move-in** for the period (§3.4); say which.
- **Fixed vs period meanings of stars**: Sang's and the popular books' "7 is always bad, 8 always good" is the 紫白
  annual view; in 玄空 timeliness changes with the period.
- **Errors in the books** to avoid repeating: Erlewine's 坎 生氣 = NE (it is SE); McMathews' and PLR's Kua formula without
  the 2000+ correction; 李's period-dependent 命卦; 邵's 7運 子山午向 chart; Goh's missing-sector tables; the dragon / tiger
  reversal in What-is; Han Module 4's 三合 rewrite of the 青囊奧語 opening quoted as the original; misattributed "classical"
  quotations (e.g. "入山尋水口" is not in 葬書; Erlewine's "qi circulates through wind" inverts it).
- **Health lore** in the star and sha tables is the books' reading, never a diagnosis.
- **Southern hemisphere**: compass methods unchanged; only Tan's sunlight rules swap north and south.

## 10. Gaps

- **Not in the library**: **沈氏玄空學** (沈竹礽; the modern 玄空 standard: 替卦 table, 城門訣, 七星打劫 in full), **宅運新案**,
  **八宅明鏡** (known only through Lu's description and images), 地理辨正 卷三–五 (蔣's commentary on 天玉經 and 青囊奧語),
  Moran/Yu's chapters 15–26 (chart reading, cases), Han Modules 2–3, 李's 《風水之道》 (his 81 verses), the classical
  《水龍經》, 《陽宅十書》, 《陽宅三要》, 《雪心賦》 (quoted by Zi only), and any 九星氣學 book. For `../book-notes/MISSING-BOOKS.md`.
- **Not computed**: 替卦, 城門訣, the water formulas, 玄空大卦, daily / hourly stars, floor-plan reading.
- **Thin**: period-9 interpretation (no library book was written in period 9); flats in high-rises (the 課件 course doubts
  玄空 above six floors); offices beyond Ajmera's BTB book and a few pages in Shen, VIP and 李.

## 11. Reference index

| File | Contents |
|---|---|
| `references/foundations.md` | The root texts (葬書, 青囊經, 撼龍經, 青囊奧語 / 青囊序, 天玉經); yin and yang of a site; five phases with the mediator table and correspondences; 先天 / 後天 trigrams, family members, East / West groups; Luoshu, flight path, the nine stars; the 24 mountains with degrees, 元龍 and polarity; 正向 / 兼向 / 空亡 boundaries; 三元九運 periods with dates and the period-9 disagreements; compass practice and magnetic declination |
| `references/form-school.md` | 葬書 and 撼龍經 principles; the four animals and 明堂 (dragon vs tiger height); hill and building shapes, 撼龍經's nine star shapes, Han's building formations; water; roads as water (Tan's dissent); site, plot, house shape, conformity; neighbours to avoid; the 煞 catalogue with city forms; missing corners; 金鎖玉關, 五音姓利; how to read a city site |
| `references/eight-mansions.md` | 命卦 formula, 立春 boundary, variants and errors; East / West groups; the eight 遊星 (lines, table, meanings, action years); the ranking disagreement; 宅卦 from the sitting; person–house match; door, bedroom, bed, desk, stove, toilet placement; sleeping direction; couples; 課件 variants; 文昌, 桃花, 福元, door by branch, Diamond's branch formulas; the Life Palace in a 玄空 chart |
| `references/flying-stars.md` | Classical roots and the 替卦 caveat; the period date (completion vs move-in); chart construction as the engine does it; formations with period 7, 8 and 9 lists; star timeliness and meanings; 李's reading rules; 李's verses, Goh's 81 pairs, Sang's and Han's combinations; 零神 / 正神 / 照神 by period, 城門訣; annual (2024–2032 table) and monthly stars; 太歲, 歲破, 三煞, 五黃, 二黑; period 9 notes; Sang's and Goh's 紫白 systems |
| `references/interior.md` | Command position, chi map, light; plan centre and sectors (wedges vs grid), doors in line; entrance, living, dining, kitchen and stove, bedroom and bed, bathroom, office and desk, stairs, beams, windows, the centre; mirrors, water, plants indoors; colours, materials, clutter; the BTB map and where the books stand; selling a home (Ziegler) |
| `references/remedies.md` | Principles and order; structural remedies; element remedies by star; the contested cures (bagua mirror, mirrors, chimes, flutes, crystals, water features, fish, red, candles, figures, screens, smudging) with the default; everything excluded (products, paid rituals, medical claims, fear, gambling, Vastu); how to phrase |
| `references/water-and-date-methods.md` | Reference only (not computed): 三合 十二長生水; 邵偉華's sitting-based 長生 water; 黃泉; Han's 三元水法 and 龍門八局; 水龍經 exits, building a water dragon, 五鬼運財; 玄空大卦 numbers, 卦運, its own periods, door hexagram, date selection; 魯班尺; 日照山, 太陽太陰五星, Zi's 擇日 |

## Sources

| Tag | Work | Library file (`.cache/text/fengshui/`) |
|---|---|---|
| 葬書 | 《葬書》 (題 郭璞), zh.wikisource; public domain | `wikisource-葬書.txt` |
| 撼龍經 | 《撼龍經》 / 《疑龍經》 (題 楊筠松), zh.wikisource; public domain | `wikisource-撼龍經.txt` |
| 青囊奧語 | 《青囊奧語》 (題 楊筠松), zh.wikisource; public domain | `wikisource-青囊奧語.txt` |
| 天玉經 | 《天玉經》 (四庫全書本), zh.wikisource; public domain | `wikisource-天玉經.txt` |
| 地理辨正 | 蔣大鴻《地理辨正》 卷一–二 (青囊經, 青囊序), zh.wikisource; public domain | `wikisource-地理辨正.txt` |
| Moran/Yu | Moran, Yu, Biktashev, *The Complete Idiot's Guide to Feng Shui*, 3rd ed., part 1 | `959210102-The-Complete-Idiot-s-Guide-to-Feng-Shui-1.txt` |
| Yu | Joseph Yu, *Feng Shui 101* | `634314470-fengshui-101.txt` |
| Han Module 1 / 4 | Master Han, *Feng Shui Disciple Course – Module 1*; *Practitioner Course – Module 4* | `853922299-Master-Han-Feng-Shui-Teachings-Module-1.txt`; `853922284-Master-Han-Feng-Shui-Teachings-Module-4.txt` |
| 李 | 李居明《風水改運學》 (file titled 风水学入门) | `738901983-风水学入门.txt` |
| Sang | Larry Sang, *The Principles of Feng Shui* | `399934066-The-Principle-of-Fengshui-Larry-Sang.txt` |
| Diamond | Kartar Diamond, *The Feng Shui Matrix* | `474179483-FENG-SHUI-pdf.txt` |
| Zi | Alex Zi, *Practical Feng Shui 101* | `600103819-Practical-Feng-Shui-101.txt` |
| 白 | 白鶴鳴《圖解風水100例》 | `596415518-图解风水100例.md.txt` |
| 邵 | 邵偉華《風水規律學》 | `832973199-風水規律學-完整版-邵偉華风水规律学-邵伟华.md.txt` |
| 課件 | 《风水课件笔记版》 | `587622146-风水课件笔记版.txt` |
| Lu | Su-Ju Lu, *Dialogue with Feng Shui* | `683477083-251352-Dialogue-With-Fengshui.txt` |
| Erlewine | Michael Erlewine, *The Art of Feng Shui* | `37219326-The-Art-of-Feng-Shui.txt` |
| Shen | Zaihong Shen, *Feng Shui: Harmonizing Your Inner & Outer Space* | `854828880-Feng-Shui-Harmonizing-Your-Inner-Outer-Space-Shen-Zaihong-2001.md.txt` |
| Tan | Cliff Tan, *Feng Shui Modern* | `feng-shui-modern-9781526639998-9781526640000-9781526645951.txt` |
| Xu | Robyn Xu, *The Flow of Chi* | `960035914-21-the-Flow-of-Chi-A-Modern-Guide-to-Chinese-Feng-Shui-7-23-2025.txt` |
| Goh 2020 / 2022 | David Goh, *Secrets of Millionaire Home Feng Shui* (products excluded) | `461012716-Secrets-of-Millionaire-Home-Feng-Shui-pdf.md.txt`; `706616612-Imperial-Harvest-Secrets-of-Millionaire-Bazi.txt` |
| Wikipedia | "Flying Star Feng Shui" printout (cross-check only) | `467244123-Flying-Star-Feng-Shui-Wikipedia-pdf.txt` |
| Ajmera | Aroon Ajmera, *Feng Shui and Your Office* (BTB) | `819570885-feng-shui-your-office-ebook.txt` |
| Ziegler | Holly Ziegler, *Sell Your Home Faster with Feng Shui* | `252748764-Holly-Ziegler-Sell-Your-Home-Faster-With-Feng-Shui.md.txt` |
| KEW | KEW Training Academy, *Feng Shui Foundation Course* | `433891306-Feng-Shui-Course-PDF-2.txt` |
| VIP | *Feng Shui VIP Tips* (chunks) | `522239767-Feng-Shui-VIP-TIPS.txt` |
| Bose | Jayashree Bose, *#WFH Feng Shui Guide* | `511787607-WFH-Feng-Shui-Guide-Jayashree-Bose.txt` |
| What-is | *What is Feng Shui?* (chunks) | `527650295-What-is-Feng-Shui.txt` |
