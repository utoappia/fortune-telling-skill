# 用神 in daily life: colours, directions, numbers, places (culture only)

Use this file when a user asks "what colour / direction / number / industry / place is lucky for me?", or about
改運 (changing one's luck) by everyday choices. Everything here is **tradition**: the books' correspondences between
the five elements and colours, directions, seasons, numbers and places, and one course's list of "後天改命" methods.
Present it as culture. Never sell it, never use fear, never say a purchase or a colour will fix a fate.

Contents: §1 how to answer · §2 element tables · §3 industries · §4 where to live · §5 house, bed and desk ·
§6 the sixteen 改命 methods (培訓資料 ch.21) · §7 what the books themselves say about it · §8 Sources.

Main sources: 《八字培訓資料》(涵辰 school) pp.6–10, 63, 105–106, 145–147, 164–168; 三命 §1.1, §4.3, §7.1; 淵海 p.34;
子平真詮 / 子平易 p.56; 看病; 云博 pp.20–24, 159, 254–256; 林 pp.7, 198; 破繹 p.201. Page numbers are PDF pages, as in
the other reference files.

## 1. How to answer "what is lucky for me?"
1. **Run the chart**: `cn bazi --date … --time … --tz … --lon … --sex m|f`. There is no single `usefulGod` field;
   the engine gives candidates in `usefulGodCandidates`:
   - `fuyi.verdict`, `fuyi.favourable[]` / `fuyi.unfavourable[]` (each `{element, group}`), `fuyi.reason`;
   - `tiaohou.stems[]` (`stem`, `tenGod`, `present` 透干 / 藏支 / 無), `tiaohou.climate`, `tiaohou.climateScore`;
   - `tongguan` (`conflict`, `element`, `group`) — only when two big elements fight;
   - `bingyao` (`disease`, `share`, `medicine`, `medicineGroup`) — only when one element is over 40%;
   - `note` when a special structure is flagged (then check `strength.specialCandidates[]`: in 從 / 專旺 charts the
     favourable element follows the dominant force, `strength-and-useful-god.md` §5).
2. **Choose one 用神 element and one helper (喜神)** as `strength-and-useful-god.md` §6 describes, and say why. If the
   candidates disagree, give the element by each method and say which you used.
3. **Map it** with the tables in §2–§5, naming the book for each line and the disagreements.
4. **Frame it**: "In the tradition, your supportive element is X, so the books associate it with …". Add that these are
   customs, not causes, and that 破繹 and 林 warn against paying for them (§7). End with the reference-only reminder.

*Worked example* (engine run, `cn bazi --sex m --date 1990-03-15 --time 14:30 --tz Asia/Taipei`): 庚午 己卯 己卯 辛未,
己 day master, `fuyi.verdict` 身弱, `fuyi.favourable` = 火 (印) then 土 (比劫); `tongguan` = 火 (木剋土); `tiaohou`
stems 甲 癸 丙 all 無, climate 中和; `bingyao` disease 木 (43.8%), medicine 金. 扶抑 and 通關 agree on fire; 病藥's
metal would also drain the weak earth, so fire is the reasonable 用神 with earth as 喜. Traditional answer: south;
red (and yellow for earth); summer, 巳午 months and years; the numbers 2 and 7 by the 河圖 count (3 and 4 by 培訓資料's
count); hours 09:00–13:00 in 培訓資料's table — all as custom.

## 2. Element tables

| | 木 | 火 | 土 | 金 | 水 | Source |
|---|---|---|---|---|---|---|
| Direction | east | south | centre | west | north | 培訓資料 p.9; 三命 §7.1 (ch.48); 淵海 p.37; 云博 pp.20, 24 |
| Season | spring | summer | the last part of each season (四季) | autumn | winter | 培訓資料 pp.9–10, 105–106 |
| Branches (months, years) | 寅 卯 | 巳 午 | 辰 戌 丑 未 | 申 酉 | 亥 子 | 培訓資料 pp.9, 105–106 |
| Hours (course claim) | 03:00–07:00 | 09:00–13:00 | about 02, 08, 14, 20 o'clock | 15:00–19:00 | 21:00–01:00 | 培訓資料 pp.105–106 |
| Colour, classical | 青 (blue-green) | 赤 (red) | 黃 (yellow) | 白 (white) | 黑 (black) | 三命 §7.1 (ch.48); 培訓資料 p.6 |
| Colour, course | green, 青 | red | brown-yellow (棕黃) | white | black (ch.21 adds blue) | 培訓資料 pp.105–106, 166 |
| Numbers, 河圖 生成數 | 3, 8 | 2, 7 | 5 (10) | 4, 9 | 1, 6 | see below |
| Numbers, 培訓資料 | 1, 2 | 3, 4 | 5, 6 | 7, 8 | 9, 0 | 培訓資料 p.167 |
| Taste | sour | bitter | sweet | pungent | salty | 三命 §7.1; 培訓資料 p.6 |
| Virtue (五常) | 仁 | 禮 | 信 | 義 | 智 | 三命 §7.1; 淵海 pp.406–409 |
| Organs | liver, gall bladder | heart, small intestine | spleen, stomach | lungs, large intestine | kidneys, bladder | `topics.md` §6 |

- **Numbers — two systems in the library.** The 河圖 生成數: 淵海 (p.34) gives the generating numbers 水 1, 火 2, 木 3,
  金 4, 土 5; 三命 §1.1 (ch.5–6) adds 5 for the completing numbers — 水 6, 火 7, 木 8, 金 9 — and keeps 土 at 5 ("土常以
  五之生數不可至十"); 子平真詮's 原文 grounds the stem combinations in "河圖之數，以一二三四五配六七八九十" and its commentator
  spells out 一六 水, 二七 火, 三八 木, 四九 金, 五十 土 (子平易 p.56). 培訓資料's 數字改命法 (p.167) instead counts the stems in
  order (甲乙 = 1, 2 … 壬癸 = 9, 0). Neither book tests either system. Give both and say which is which.
- **Earth's direction is inconsistent inside 培訓資料**: centre / "本地" (p.7; ch.21 方向改命法: stay at the birthplace),
  but south with red and yellow at p.63, and the middle of the house at p.106.
- **Colours by stem** (看病's table): 甲 青藍, 乙 青綠, 丙 鮮紅, 丁 赤紅, 戊 亮黃, 己 暗黑 (as printed), 庚 黃白, 辛 純白,
  壬 淺黑, 癸 深黑.
- 培訓資料 (pp.105–106) also pairs each element with sports (metal: martial arts, gym; water: swimming, diving, skiing,
  fishing, skating; wood: golf, walks in parks and woods; fire: basketball, tennis, volleyball, cycling), with work
  "related to" the element, and with a health caution for that element's organs — the caution belongs with
  `topics.md` §6 and the see-a-doctor reminder.

## 3. Industries
The trade lists by 用神 element (培訓資料 pp.6–7, 云博 pp.254–255) and by the 用 ten god (陸 p.259; 云博 pp.255–256) are in
`topics.md` §2 and `ten-gods.md` §6. 破繹 prefers the ten-god profile to the element (`topics.md` §2).

## 4. Where to live
- **Direction from the birthplace** (培訓資料 ch.21 方向改命法, p.166, 涵辰): wood 用神 → seek one's fortune east of the
  birthplace; fire → south; earth → at the birthplace; metal → west; water → north.
- **Kind of place** (地理環境改命法, p.167): wood → temperate, green places with trees; fire → hot places, continental
  climates, near coal mines or power plants; earth → moderate climates, mountains or plains; metal → cool places rich
  in metals or minerals; water → cold places near rivers, lakes or the sea.
- Cases and disagreements: `topics.md` §8 (培訓資料's move to a fire-and-earth place; 林 p.198 on Australia as "south =
  fire"; 三命 §4.3 on regions; 云博 p.159 rejecting any effect of the birthplace).
- **Southern hemisphere.** 林's one remark treats Australia as "south", i.e. fire (p.198). No book in the library
  discusses reversing seasons or months for southern births (GUIDE §4). For directions, use the compass direction from
  the birthplace, as 培訓資料 states, and say that this is the course's rule.

## 5. House, bed and desk (培訓資料, three versions that do not agree)

| 用神 | House, p.63 | House, pp.105–106 | House, ch.21 p.166 | Bed head, p.63 / ch.21 p.167 | Desk, ch.21 p.167 | Desk, pp.105–106 |
|---|---|---|---|---|---|---|
| 木 | sits east, faces west | faces east; bedroom in the east | sits west, faces east | east | sit at the east, facing west | faces east |
| 火 | sits south, faces north | faces south; bedroom in the south | sits north, faces south | south | sit at the south, facing north | faces south |
| 土 | sits south, faces north | bedroom in the middle | sits north, faces south | south | sit at the south, facing north | in the middle of the house |
| 金 | sits west, faces east | faces west; bedroom in the west | sits south, faces north | west | sit at the west, facing east | faces west |
| 水 | sits north, faces south | faces north; bedroom in the north | sits south, faces north | north | sit at the north, facing south | faces north |

p.63 also suggests adding the element's radical to one's name; pp.105–106 add a bed of the element's material (metal
or water bed, wooden bed), clothes and car in the element's colour ("開白色車子較平安易發財" — the course's wording). The
house rules conflict (e.g. metal: facing east, west, or north), so present them as the course's varying customs, not as
instructions. 風水 proper is a separate art the library does not cover.

## 6. The sixteen 後天改命 methods (培訓資料 ch.21, pp.166–168)
The course bases all of them on the chart's 喜忌 ("主要是根據四柱上的喜忌來進行的"). Describe them when asked; the
skill does not prescribe, sell or schedule any of them.

| # | Method | What the course says | How to handle |
|---|---|---|---|
| 1 | 名字 | pick name characters whose element (by stroke count) is the 用神; "see 姓名學 books" | describe |
| 2 | 衣服顏色 | wear the 用神 colour (fire red; water black or blue) | describe (§2) |
| 3 | 用具 | furniture, bedding, wallpaper, floor tiles, stationery in the 用神 colour | describe |
| 4 | 方向 | develop one's career in the 用神 direction from the birthplace | describe (§4) |
| 5 | 住宅方位 | house orientation by 用神 | describe, note the conflicts (§5) |
| 6 | 睡眠方位 | sleep with the head toward the 用神 direction | describe (§5) |
| 7 | 工作學習坐向 | the sitting direction at work or study | describe (§5) |
| 8 | 地理環境 | the kind of place to live | describe (§4) |
| 9 | 飲食 | warm / hot / neutral / cool / cold foods and animal organs by element | describe only; no diet advice |
| 10 | 藥物 | warm / hot / neutral / cool / cold medicines by element | **do not pass on as advice**; health questions go to a doctor (`topics.md` §11) |
| 11 | 數字 | house, car, phone numbers, floor, staff number by the 用神 number (its 1–0 stem count) | describe; give both number systems (§2) |
| 12 | 職業 | work in the 用神 element's trades or ten-god roles | `topics.md` §2 |
| 13 | 選擇配偶 | choose a partner whose chart has one's favourable element | frame as compatibility, never as a pass / fail (`topics.md` §4) |
| 14 | 交友 | e.g. if fire or 比劫 is 忌, avoid business partnerships | describe |
| 15 | 修心養性 | qigong, calligraphy, painting, keeping birds, gardening, study — to change one's character | describe |
| 16 | 做善事 | "一善解百災": donations, helping the elderly and children's schooling, roads, blood donation, 放生 | describe |

The same course gives 化解 lists for marriage trouble: move toward the 用神 direction, live apart for a while, divorce,
or the "陰陽法" (p.145); and for a couple, step back in quarrels, burn incense and do good works, 放生, adjust the
home's 風水, adjust names (p.147). Describe them as the course's advice; do not urge any of them.

## 7. What the books themselves say about it
- 培訓資料 (ch.20 p.164): "四柱定應吉凶，風水定吉凶的程度" — the chart sets *what* happens, the surroundings only *how
  much*. Even on its own terms, colours and numbers adjust degree, not fate.
- 林 (自序 p.7): some practitioners "說什麼替你改運（改變命運），而騙你的金錢"; his remedy is to learn the method oneself.
- 破繹 (p.201) lists "五行與顏色、幸運數字配套法" among the popular methods it wants tested, and notes that every school of
  reading spawns its own 解煞 products ("開運金牌、斬桃花 …").
- 云博 (p.159) denies that the birthplace or the mother's surroundings at conception change the chart's elements.
- The skill's stance (`topics.md` §11, `../../SKILL.md` reading policy): give these as culture, with the source, only
  when asked; no fear-based selling, no "buy this to fix your fate"; health matters go to a doctor; money, legal and
  property decisions to a qualified adviser.

## 8. Sources

| Tag | Book | Local file |
|---|---|---|
| 培訓資料 | 《八字培訓資料》, 涵辰 school: pp.6–7 (五行之性, trades and directions, organs), pp.9–10 (干支 directions and seasons), p.63 (五行喜忌: direction, colour, house, bed, name), pp.105–106 (四柱的走運經典喜用), pp.145–147 (婚姻 化解), ch.20 pp.164–166 (風水與四柱), ch.21 pp.166–168 (後天改命十六法) (PDF page = printed + 2) | `976145575-八字培训资料-命局-大运-流年作用关系.pdf` |
| 三命 | 萬民英《三命通會》: §1.1 論五行生成 (ch.5–6), §4.3 時地分野 (ch.31–32), §7.1 性情相貌 (ch.48) | `526909208-三命通会-精美排版.doc` |
| 淵海 | 《淵海子平》原文 with 李峰 注譯: p.34 (五行生數), p.37 (directions), pp.406–409 (五常) (PDF page = printed + 32) | `852113884-渊海子平.pdf` |
| 子平易 | 《子平真詮》with 子平易's commentary: p.56 (河圖之數) | `917233168-子平真诠-原文精解子平易.pdf` |
| 看病 | 《八字看病方法》 (stem colours) | `828962731-八字看病方法.pdf` |
| 云博 | 云博《道家八字秘法》: pp.20, 24 (directions), p.159 (birthplace), pp.254–256 (trades) | `840892522-云博-道家八字秘法.pdf` |
| 林 | 林國雄《子平八字命理》: p.7 (自序, 改運 scams), p.198 (Australia) (PDF page = printed + 2) | `874058681-子平八字命理.pdf` |
| 破繹 | 《破繹八字》: p.201 | `980065450-破繹八字.pdf` |
| 陸 | 陸致極《八字命理學基礎教程》: p.259 (careers by ten god) | `906157510-八字命理学基础教程-陆致极.pdf` |
