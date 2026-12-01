# 命宮, 命度, 身 and the rulers: 宮主, 度主, 身主

**Use this file when** you need to set the 命宮 and 命度 (and check the variants: 二至 rule, local sunrise, continuous 命度,
赤道命度), the 身宮 and 身度, the four 主 (命宮主, 命度主, 身宮主, 身度主) and how the books weight them (度主 before 宮主;
身主 first; 晝 命度主 / 夜 身度主), how to judge a 主's strength (得時 得地 得宮 得度, 朝陽, 得次 / 失次), the 宮主 of the
other palaces and where they "fly", the 經 / 絡 / 貫 / 串 / 守 / 沖 / 關 / 拱 vocabulary of 星度指南, the 掌 of 神煞 by
宮主 and 宿, and the old 三限 主 and 九事. The palace frame is in `chart-and-frames.md`; the palaces in `xiu-and-palaces.md`.

Contents: §1 安命 · §2 命度 · §3 variants and why the default is 卯 · §4 身 · §5 the four 主 and their weights ·
§6 judging a 主 · §7 the other palaces' 主: 飛, 互垣, 以輕易重 · §8 經, 絡, 頂 and the 命度 · §9 掌: who carries a 神煞 ·
§10 三限 主, 九事, 四元 · Sources.

## 1. 安命: the 命宮

**Rule (all books):** "以生時加太陽宮，順數至卯，即是命宮" (林 p.5; 抱景 p.14; 張果 卷一 安命度法 GLXZ1 PDF 25: "以生時加太陽宮，順數遇卯，
卽是命宮也"; 九紫辰 "時加太陽數至卯，而卯必命", 用制考 p.46). Put the birth hour's branch on the Sun's palace, then count forward
(子 → 丑 → 寅 …) palace by palace and hour by hour until the hour 卯 is reached: that palace is 命. "蓋日出在卯故以卯為命宮"; a 卯-hour
birth has the Sun in 命.

**Formula:** 命 branch = (Sun's palace branch + (3 − hour branch)) mod 12, with 子 = 0 … 亥 = 11 and 卯 = 3 (spec §6.1).

| Check | Sun | Hour | 命 | Source |
|---|---|---|---|---|
| 張果's example | 子 | 酉 | 午 (酉子 戌丑 亥寅 子卯 丑辰 寅巳 卯午) | GLXZ1 PDF 25 |
| 入門圖示 | 子 | 子 | 卯 | p.6–7 |
| 入門圖示 | 子 | 丑 | 寅 | p.6–7 |
| 毛潤之 | 寅 | 辰 | 丑 ("時加太陽寅宮，數至卯，得丑為命宮") | 入門圖示 p.94 |
| 乾元秘旨 1680 | 午 | 亥 | 戌 | 星度指南 第六篇 |
| 乾元秘旨 1711 | 寅 | 寅 | 卯 | same |

The hour → Sun's palace shortcut (卯 → Sun in 命, 辰 → 相貌 … 寅 → 財) is in `xiu-and-palaces.md` §6. The 時辰 is local apparent
solar time; the year for every year-based item changes at 立春 (`chart-and-frames.md` §9).

**What it is astronomically.** The 卯 rule is a whole-palace "rising" point fixed by the Sun's hour angle on the equator,
independent of latitude: "時是天常赤道度 (協紀辨方書)", so "卯 stays 卯 at any latitude" (用制考 p.45–47). 六壬's 月將加時 and
星命's 時加太陽 are the same operation (p.58). It is not the local ascendant: "using the local horizon (rising sign) is a
different coordinate system" (p.45–47).

## 2. 命度

"以太陽之度，對著命宮之度" (林 p.11; 抱景 p.14; 星度指南 第一篇: "以太陽之度，對着命宮之度，卽為命度"): the 命度 is the point in the
命宮 at the **same palace degree as the Sun** (the same row of the 量天尺, "同絡").

| Example | Sun | 命度 | Source |
|---|---|---|---|
| 張果 | 子宮 虛 6 | 午宮 星 5 ("對着午宮星五度卽為命度") | GLXZ1 PDF 25 |
| 張果 | 女 3 | 柳 4 | same |
| 星度指南 丙戌命 | 卯 氐初 | 辰 軫 4 → 命度主 水 | 第一篇; 第七篇 |
| 入門圖示 | 子宮 5 度, 命 寅 | 寅 5 度 ≈ 尾 8 → 命度 尾 | p.7 |
| 入門圖示 2014-05-20 午時 | 酉 15° | 午 15° ≈ 星 5 | p.10–11 |
| 入門圖示 2014-06-20 巳時 | 申 14° | 午 14° = 星 4 | p.12 |
| 抱景 (MOIRA, Gates) | 卯 5°02′ | 未 5°02′, 井 0°20′ | p.57 |

In the unequal classical frame use the same fraction of the palace (RA-based); MOIRA uses exactly the Sun's palace degree
(spec §6.2). 星學大成 卷三〈起立命〉: "又看太陽躔第幾度，以量天尺對立命躔何宿第幾度"; 臺曆 calls it 對度. 萬民英's own chart (卷六 安命論): "余命
太陽在斗十九，對度是張一，當以張一度立命". The engine's same-degree rule puts Sun 斗 19 (丑 14.6) opposite 午 星 5.5, about 1.7 度 short of
張 1; the same fraction of the palace on 萬民英's unequal ecliptic plate (丑 27¾, 午 30 度; 卷二) gives about 張 0.5–1 (test case B12 in
`.cache/qizheng-extract/xingxue-dacheng-cases.md`).

## 3. Variants and why the default is 卯

| Variant | Source | Rule | Status |
|---|---|---|---|
| **卯, always** | 九紫辰 (用制考 p.41–47, 57–58); all pre-清 charts | as §1 | **default** |
| 二至 rule (真命度) | 果老 眉批 (抱景 p.14); 星學大成 卷六〈安命論〉 (萬民英's own view, not 耶律) and 卷一 ("太陽出入定刻 … 惟冬至出辰入申，夏至出寅入戌") | 眉批: "自冬至日起到小寒日止，以辰安命，蓋日出辰故也。又夏至日起到小暑日止，以寅安命，蓋日出寅故耳". 萬民英: the 卯 rule "舉大較也 … 此命之所以不準"; the Sun rises in 卯 "小寒至芒種，小暑至大雪", in 辰 (辰初初刻) "冬至後十九日", in 寅 (寅正四刻) "夏至後十五日"; "凡日出卯時則立命在卯，若出寅辰則立命當在寅辰" | not default; `--ming-rule solstice` |
| local sunrise | 林 p.5; its classical form is 萬民英's rule above (the hour of sunrise replaces 卯) | "凡近赤道者太陽皆出於卯，乃遇卯安命。有生於不同時、季、不同經緯度者…得看當地日出何時，也有辰時、寅時安命者" | not default |
| continuous 命度 | 林 p.2 ("七政四余是以地球自轉弧角每度四分鐘論算的") | 1° per 4 minutes of time from the middle of the 時辰 | not default |
| 赤道命度 | 抱景 p.15–16 | the equatorial ascendant (East Point; Morin / the "Meridian house" system) as the exact 命度, whole-palace houses — "西方人提出赤道命度就是果老命度準確化的位置" | not default |

**Why 卯:** every surviving pre-清 chart uses it — 鄭希誠's seven cases born in 子 or 午 months, 星平會海's 吳道南 (子 month), 文武星案
(用制考 p.46–47); 毛潤之 (born 26 December, after 冬至) has the 丑 命 of the 卯 rule in 傳習錄, not the 辰 rule's. The 二至 rule
appears only as a 眉批. The 卯 rule reproduced all 7 dated charts of 用制考 and 14 of 17 傳習錄 命宿 statements (the 3 misses lie
within 0.2–5 度 of a 宿 edge; spec §6.1).

## 4. 身: the Moon

- **身宮 = the Moon's palace; 身度 = the Moon's 宿 degree** ("月為身宮。即太陰所躔之宮，為身宮。宮主星即為身主星", 林 p.11; "月為身星，又
  月躔某度，卽身之度主也", GLXZ1 PDF 25). 命 and 身 are "一體二面" (入門圖示 p.7): 命 is the 魂, 身 the 魄, the 限 the 血氣 (談星奧論,
  古賦注 中 p.46).
- **身主** = the 宮主 of the 身宮; **身度主** = the 度主 of the Moon's 宿 (星度指南: "月躔虛日度，即以日為身主").
- **A second 身 rule** (星學大成 卷六〈論身宮主星歌〉 注, "余世家之學每每賴此"): "今之論星皆以太陰坐處即為身局，是為淺陋 … 命宮 … 以生時從太陽數至
  卯 … 胡不以太陰數至酉為身宮" — put the birth hour on the Moon's palace and count forward to 酉, as the 命 is counted from the Sun to 卯:
  身 = (Moon's branch + 9 − hour branch) mod 12. No chart in the library uses it; the default stays the Moon's palace. 天機淵微 (卷三十〈論身宮〉)
  keeps the Moon's palace and puts it first: "命宮為緩，身宮為急 … 凡推命宜先定於身躔".
- **晨昏度** (GLXZ1 PDF 24; 星度指南 第一篇): the old way of placing the Moon without an ephemeris — born 1st–15th of the lunar month,
  start at 酉 (昏度) one palace per double hour; 16th–30th, start at 卯 (晨度). "此爲安月度之法，今可不用": with an ephemeris the true
  Moon is used (曹's own chart shows both: "月躔子宮虛二度，實躔女八度").

## 5. The four 主 and their weights

| 主 | What it is | Source |
|---|---|---|
| 命宮主 (宮主) | the 宮主 of the 命宮 (子丑 土, 寅亥 木, 卯戌 火, 辰酉 金, 巳申 水, 午 日, 未 月) | 林 p.12; 張果 PDF 23 |
| 命度主 (度主, 命主 of the 果老 school) | the 度主 of the 命度's 宿 (角斗奎井 木 …) | 張果 PDF 25–26; 星度指南 |
| 身主 (身宮主) | the 宮主 of the Moon's palace | 林 p.11 |
| 身度主 | the 度主 of the Moon's 宿 | 張果 §1.4; 星度指南 |

**The weights the books state:**

| Statement | Source |
|---|---|
| "宮主者，州也；度主者，縣也" — "宮主者家衆也，度主者家主也"; judging by 宮 alone (琴堂) "多不應" | 張果 序 (韓擢 1593); 卷三 分金論; 古賦注 中 p.15 |
| "諸家以宮為主，果老以度為主" — the 命主 is the 命度主 | 星度指南 quoting 果老 |
| "以度主為先，以宮主為次"; for 官 福 田 財 妻 嗣 use the 宮主, for the 命 the 度主 | 古賦注 中 p.15 (四十二詳論 end), p.17 (談星奧論) |
| "第一重身主，第二重度主，第三看宮主" ("要知荣枯惟看月") | 張果 卷六 宮度主論 (圖解 PDF ~30) |
| "晝生看命度主，夜生看身度主"; "夜生重身度主" (old 注) | 卷六 (圖解 PDF ~30); 古賦注 中 p.17 (九紫辰 accepts it only partly); 林 pp.115–118 "須是以度主為要，宮主次之…夜生人重身度主，日生人重命度主" |
| "虛日坐命，度主是日，宮主是土 … 日為限度，土為限宮，二星皆是我之用神，豈可用一而廢一也" — both always count | 張果 卷一 偏正垣圖 (GLXZ1 PDF 36) |
| 看三主: "宮主度主身主是也。身主不傍鬼。不冥晦。宮度二主要得局。不泄氣。不遲留伏逆於惡地。極喜朝元升殿垣局。生我之度也。所以不怕三方忌星刑照…不必論恩援二星於失次。亦富貴論之" (verse: "宮身度主喜朝陽。三主高強福壽昌。恩援不須來輔助。也應富貴始終良") | 二十四秘法, 古賦注 中 p.1 |
| "若論五星無多訣，先從命主無多說" | quoted by 九紫辰, 古賦注 中 p.1 |
| "日生重太陽，夜生重太陰 … 男人重身，女人重命"; "身命二宮防惡曜之侵，陰陽二主忌凶星之入"; "十二宮中惟身命二主最為利害 … 主星如魚之水，木之根" | 星學大成 卷六 論身命宮歌 注, 論身命二主 |
| "命宮為緩，命主為急 … 命雖空亡而主領猶在" (殿駕經) | 星學大成 卷十一 十二宮安命論 (子宮) |

**Working default:** list all four; read the 命度主 first for the 命 and the 身主 / 身度主 for the 身 (weight the 身度主 up for a
night birth), the 宮主 for the other palaces; and read the 宮主 of the 命 as well — never one alone.

## 6. Judging a 主

| Test | Good | Bad | Source |
|---|---|---|---|
| 得時 | in season (春木 夏火 秋金 冬水 四季土); `stars.md` §4 | 失令 (春土 夏金 秋木 冬火): "彼無力我何施" | 星度指南 第二篇 結論; 二十四秘法〈怒失令〉 |
| 得地 | 升殿, 入垣 (居強坐實) | 失陷, 斷纏 | 星度指南; `stars.md` §3 |
| 得宮 | in a 長生 / 祿 / 貴 / 卦氣 palace; 朝陽登駕 | 敗宮, 死絕 ("命坐敗宮。身入死絕。縱吉亦貧") | 星度指南; 二十四秘法〈利生旺〉〈逢死絕〉 |
| 得度 | in a 恩 度 (官 躔 財度 …); the 命主 in the 天官 度 / 官祿主 度 or the reverse | in a 難 度 | 星度指南 第四篇 |
| 得次 / 失次 | "諸星躔恩度入喜宮為得次，躔難度入怕宮為失次" | 失次 | 林 p.7; 星度指南 第一篇 |
| 朝陽 | the 主 near the 太陽 (主星朝君 = 近貴; 陽引 / 陽從); 吉神 引從 → 富貴 | a 克我 star 朝陽 = 夭疾 (〈扶陽勢〉) | 古賦注 中 pp.6, 63 |
| Sect | the 主 in the 明 group for the birth (晝 日木土水炁計孛 / 夜 月火金羅) | 晦 (背曜) | `judgement.md` §3 |
| Motion | 順 | 遲留伏逆 in 惡地 (in 廟旺 / 君前 it can be good) | `chart-and-frames.md` §10 |
| Company | 恩 星 near, 夾 by 吉 | with 刃 劫 廉 雄; 受尅; 木炁 照尅; 太陽 西沉 失明 | 圖解 PDF ~30 |
| 不傍鬼 | the 身主 not beside its 克 star | "身星傍鬼 (夏金躔鬼, 秋木躔亢 = 暗金殺)" = 短壽 | 二十四秘法; 星度指南 第四篇 |

## 7. The other palaces' 主: 飛, 互垣, 以輕易重

- **"先看其宮，後看其主。凡宮為祖，起星為己"** (入門圖示 pp.52–75; 星度指南 第二篇): look at the palace, its 三方 and 對, then where its
  主 flies ("飛") — "無非資我者吉，傷我者凶". "各宮好主起不好，非為全吉".
- **互垣**: two palaces whose 主 sit in each other's palace (命財, 命田, 命嗣, 命妻, 命官, 命福, 財嗣, 妻財, 財祿, 財福, 田財, 田嗣, 田妻, 田祿,
  福田, 嗣祿, 妻嗣, 妻祿, 妻福, 福嗣, 官福 互垣) = 格 (張果 卷三 十一曜定格); "嗣位逢空 = 忌".
- **以輕易重 / 以重易輕** (星度指南 第三篇): 命 居 田, 田 入 命, 命 入 財, 財 入 命, 官 入 命, 命 入 官, 福 入 命, 命 守 福 → 富貴;
  the 命主 sitting in a 閑 / 殺 / 奴 palace → 貧賤 (主入六宮 = 貧賤, 第四篇).
- Cases (入門圖示 pp.52–75): 財主 入 官 / 官主 入 財 = finance office, accountant; 兄弟 入 官祿 被克 = police clerk; 命 入 田, 田 入 命
  相生 = 先貴後富; 土 命 with 木 (克) = 遷移主 → adopted out in the 命 限; 身田 入 奴僕 = poor peasant.
- **Classic 主 placements** (張果 卷三; 星度指南): 命主 in the 3rd palace (兄弟) = 僧道 sign; 主 居 六三 (奴, 兄) + 身 守 遷移 = 過房;
  主 前 殺 後 + 身命 受尅 + 八宮 惡星 = 殘疾 (先天心法, `patterns.md` §5).

## 8. 經, 絡, 頂 and the 命度 (星度指南 第二篇 pp.31–40)

| Term | Definition (果老 example: 子宮 斗21 命) |
|---|---|
| 經 | the four 同經 宿 of an element (日 房虛昴星 …): "雖在隔宮，在天同為一氣" |
| 絡 | the same palace degree in every palace ("每宮一度，貫通十二度"): for 斗21 in 子 the 絡 degrees are 箕初, 氐16, 角8, 翼8, 星4, 井26, 參7, 昴2, 奎9, 室8, 虛8 (the 1864 palace starts) — i.e. opposition, trines, sextiles and every 30° |
| 貫 | a star on the very 命度 ("命主與吉星同躔一度") |
| 串 | stars within 3 度 before or after the 命度 (虛4 命 → 虛 1–3, 5–7) |
| 守 | a star in the 命 palace (同度 better) |
| 沖 | a star in the opposite palace (對度 better) |
| 關 | stars in the 四正 (子命 → 卯 酉; 絡度 better) |
| 拱 | stars in the 三方 (午命 → 寅 戌; 絡度 better) |
| 填 (乾元秘旨) | a star in a palace whose branch is in the 四柱 |
| 拱夾 / 攔截 | stars 拱夾 the 命主 (日月 or 官魁 best); 計羅 or 日月 截出 one star |
| 明頂 / 暗頂 | a star on the same degree in the palace itself (明) / on the 同絡 degree in the 對宮 or 三方四正 (暗); 九紫辰 calls all of them 頂 ("頂由絡而來"; 入門圖示 p.17–18). 果老: "安命卯位行軫九，必觀女一畢五與奎初" |
| 飛來 / 釣起 | a star in the palace (飛來) / in its 對照 or 三方 (釣起) |

乾元秘旨's variant: 貫 = another star of the same element as both 命 and 度; 串 = a star in a 宿 of the 命度's element.

**星度指南's reading order** (第二篇 結論): (1) "看經絡第一法": which 吉凶 stars are tied to the 命度 by 經 or 絡 (命 軫4 — stars on 軫4 or
in 箕 畢 參, the same 水 經); (2) "看飛釣第二法": 飛來 / 釣起 to the 命 palace, 明頂 / 暗頂; (3) "看經緯第三法": where the 命主 star 躔 (緯)
and what sits on its 同經 degrees (經). Weigh 化曜 六神 first, then 宮主 roles, then 原 / 流 太歲 神煞; 正五行 for 生尅, 化曜 for 喜忌.
"凶 in front (前) = 背我, harmless; behind = 向我, dangerous" (reversed for the 限, which moves the other way).

## 9. 掌: who carries a 神煞

- A 神煞 sitting in a palace is "held" by that palace's 宮主 (宮主掌屬) and by its four 宿 (度屬掌屬) (入門圖示 pp.19–21; 星度指南 第一篇):
  甲年 祿 寅 → 木 = 祿主, 角斗奎井 = 祿度; 刃 卯 → 火 = 刃主, 尾室觜翼 = 刃度.
- 星度指南's 丙戌 chart: "土掌原太歲飛刃地雌" (丙 → 飛刃 子, 戌年 → 地雌 子 → 土), "日掌原太歲陽刃" (丙 → 刃 午), "水掌驛馬" (戌 → 馬 申).
- 原 and 流 神煞 that coincide reinforce each other: the 限 in 室 (a 刃度 for 甲) in an 乙 year (刃 辰, 飛刃 戌 → 火) = "原流並刃"; 丙戊 years
  make 午 (日) the 流刃, so 房虛昴星 are 刃度 that year (入門圖示 p.19–21).
- 九紫辰: "刃煞等和化曜不同源" — 神煞 and 化曜 come from different sources and should not be mixed (古賦注 上 p.18).

## 10. 三限 主, 九事, 四元 (通玄賦, 古賦注 上 p.3)

- **三限** (竹羅三限 — "竹羅乃山名", 星學大成 卷七; 古賦注 writes 竺羅; 初 / 中 / 末 主) by the 命宮's triad and day / night birth:

| 命宮 in | 晝生: 初 · 中 · 末 主 |
|---|---|
| 申子辰 | 土 · 水 · 木 |
| 寅午戌 | 日 · 木 · 土 |
| 巳酉丑 | 金 · 月 · 火 |
| 亥卯未 | 火 · 金 · 月 |

  Night births: the 中主 becomes the 初主 (星學大成 卷七〈起限〉: "寅午戌兮日木土，夜生木日土為強 … 己酉丑兮金月火，夜生月金火相當"; 晝 / 夜 by sunrise
  and sunset, "從出沒細推詳"). The 竹羅 限 years and counting are in `timing.md` §7; 入門圖示 p.15 does not use them, and the skill's 限 is the 洞微 大限.
- **九事** = 竹羅三限 + 四元 + 時 + 命. **四元** = 仁元, 壽元, 祿元, 馬元 ("馬元為貴祿，為祿仁元干配的無疑，壽元惟向納音取"). 時 = 令星 (the
  seasonal ruler); 命 = 命主.
- **崇勳 (祿勳)** = the year stem's 祿 branch (甲祿寅 → 寅; its 宮主 木 = 崇勳之主); **歲駕** = the year branch's palace (子年 → 子; 宮主 土 =
  駕主); 太歲 "眾殺之尊". **三元** = 天元, 地元, 人元 星 found "於命祿二宮以五虎遁法" — `shensha.md` §10.
- **壽元主** = the 納音 element of the birth year (甲子乙丑 海中金 → 金) (中 p.11, 四主咸屯).

## Sources

| Tag | Work and places used | Library file |
|---|---|---|
| 張果 | 《張果星宗》 序, 卷一 安命度法 / 十二宮例 / 偏正垣圖 (GLXZ1 PDF 2–3, 23–26, 36), 卷三 分金論 / 十一曜定格, 卷六 宮度主論 | `GLXZ1.pdf`; `898147418-曹仁麟-张果老-星度指南果老星宗合编.pdf` |
| 圖解 | 欧阳彦《圖解古代星象學：果老星宗》: 宮度主論 PDF ~30 | `779448489-图解古代星象学-果老星宗.pdf` |
| 星度指南 | 曹仁麟《星度指南》: 第一篇 (安命, 化曜, 神煞掌), 第二篇 pp.15–19, 31–40, 第三–四篇, 第六–七篇 | `898147418-曹仁麟-张果老-星度指南果老星宗合编.pdf` |
| 用制考 | 九紫辰《七政四余古今星制之别考》: pp.41–47, 57–58 | `924890297-七政四余排盘用制考.pdf` |
| 入門圖示 | 九紫辰《果老星宗入門圖示》: pp.6–12, 15, 17–21, 52–75, 94 | `733340774-果老星宗入门图示.pdf` |
| 古賦注 上 / 中 | 九紫辰《七政四余古賦注》: 上 pp.3, 18; 中 pp.1, 6, 11, 15, 17, 46, 63 | `924887061-七政四余古赋注-上册.pdf`, `924887056-七政四余古赋注-中.pdf` |
| 林 | 林容瑄《七政四余论命》: pp.2, 5, 7, 11–12, 115–118 | `825199977-七政四余.pdf` |
| 抱景 | 《抱景七政四余讲义1-3》: pp.14–16, 57 | `898161946-抱景七政四余讲义1-3.pdf` |
| 傳習錄 | 九紫辰《七政四余传习录》: 毛潤之 (p.13–14) | `924890294-七政四余案例传习录.pdf` |
| 星學大成 | 萬民英《星學大成》 (四庫全書本, Wikisource text): 卷一 (太陽出入定刻), 卷三 起立命, 卷六 安命論 / 論身宮主星歌 / 論身命宮歌 / 論身命二主, 卷七 竹羅三限 起限, 卷十一 十二宮安命論, 卷三十 論身宮 | `wikisource-星學大成.txt` |
| spec | the skill's engine spec (`.cache/qizheng-spec.md` §6–8); not a book | — |
