# 四餘: 紫炁, 月孛, 羅睺, 計都

**Use this file when** you need the four invisible "remainder" points: what each is astronomically (and which lunar node
is 羅 and which 計 — the books disagree), how the engine computes them, their motion and dignities, the 餘奴 doctrine
(a 四餘 as the "servant" of its 五星: 餘奴犯主, 余犯抗殺, 劃度), the 羅計 axis and 攔截 / 掩 / 蝕 / 截 / 漏 configurations, and
what each 餘 signifies. Their place in the 28 宿 grid and the 化名 by palace are in `stars.md` §5–6.

Contents: §1 what the 四餘 are · §2 astronomy and the node question · §3 motion and dignities · §4 the 餘奴 doctrine ·
§5 the 羅計 axis: 攔截, 掩, 蝕, 截, 漏 · §6 each 餘 in reading · §7 defaults and variants · Sources.

## 1. What the 四餘 are

| 餘 | Of which star (餘奴 of) | Element | Image |
|---|---|---|---|
| 紫炁 (紫氣, 炁) | 木 | 木 | 天乙, 景星, 老人星; "孤吉", the best of the stars, 僧道 |
| 月孛 (孛) | 水 ("亦為月之餘") | 水 | 太乙, 彗; 淫, 坎險; 鼓盆 (loss of the wife) |
| 羅睺 (羅) | 火 | 火 | 天首; 粗雄, 兵權, 躁 |
| 計都 (計) | 土 | 土 | 天尾 (地尾); 機巧, 狡 |

林 p.3; 張果 卷一 星曜行度 (GLXZ1 PDF 24–25); 入門圖示 pp.3–4, 88–89; 星度指南 第一篇 ("金 has no 餘", "上天好生之義"; 星學大成 卷十九–二十二:
"天乙紫炁星，續木之餘，吉祥之曜也，一名景星 … 又名道德之星"; "太乙月孛星，屬水之餘，天暗之宿也，一名彗星，一名妖星"; "羅㬋為天首星，配屬火之精，黃旛黃道之宿也，
一名蝕神"; "計都為天尾星，配屬土之精，豹尾黑道之宿也";
九紫辰: "孛其實有點金餘的用法"). The case books call them "餘奴", the servants (奴) of the 五星 (傳習錄 §1).

## 2. Astronomy and the node question

### 2.1 羅睺 and 計都 — which lunar node is which

| Source | 羅睺 | 計都 |
|---|---|---|
| 林容瑄 p.3 | 升交點 (ascending) — also confuses them with the equinoxes ("上交點為春分點(羅喉)") | 降交點 |
| 抱景 p.7–8 | 南交點 (descending) | 北交點, "又名地尾星" |
| 入門圖示 p.4 | "追尋古法，及用五行去驗證所得是：採用南交點為羅，北交點為計"; the confusion arose when 明 adopted 西法 | north |
| 用制考 p.75 | 清 books swapped the names: "看著羅計的名稱發音，不合想法，於是星曆將羅與計反轉。但民間又不習慣，仍用著南羅北交" | — |
| MOIRA (抱景's Gates chart; 入門圖示 settings "南羅北計") | south node | north node (true) |
| 曹仁麟's own 1886 chart (星度指南 第七篇) | south node (mean 333.55° = 危 1.7–2.0; book 危1) | north node (星7; book 星7) |
| 乾元秘旨 1680, 1711 (清, via 星度指南 第六篇 and 用制考 p.74–77) | **north** node | south node |
| 圖解's modern notes (PDF ~252) | "黃白道的北方交點" | — |
| 星學大成 卷十三 望斗經 注 (also 卷三十 天機淵微 "交初為羅㬋，交中為計都") | "九道當交之處，**交初為羅㬋，交中為計都**；自交初至交中，月在**黃道外**，名陽曆，乃背羅向計之處；自交中至交初，月在**黃道內**，名陰曆，乃背計向羅之處" — 黃道外 / 陽曆 is south of the ecliptic (內 = north, as "夏至日在赤道內"), so at 羅 the Moon passes **to the south: the descending node** | the ascending node (the Moon returns north) |
| Tests, 5 pre-清 charts (賈似道, 翁正春, 李廷機, 鄧以贊, 吳道南) | **descending** — node palaces match only this way | ascending |
| Tests, 傳習錄 131 statements | 119 match with 計 = ascending, 111 with 羅 = ascending | |

**Default: 計都 = the ascending (north) node, 羅睺 = the descending (south) node** — pre-清 practice, 九紫辰, 抱景, MOIRA,
曹仁麟, and now a classical definition: 星學大成's 望斗經 注 puts 羅 where the Moon goes outside (south of) the ecliptic. (The terms 交初 / 交中
alone, or 林's 交初 / 交終, would not settle it; the 陽曆 / 黃道外 clause does.) The 清 時憲曆 convention (羅 = north node; 乾元秘旨, 林容瑄) is the option `--nodes qing`. Every chart output names the
convention used (spec §5.1). Reading a 清 book's chart, swap the names before applying its 羅 / 計 rules.

**Mean or true node.** 林 says of 羅計 "其行度無伏順留逆" (p.98; the phrase is not in the 四庫 星學大成, whose 三辰通載 gives only uniform rates:
羅 "隱行於天 … 一宮一年半，十八年行一周天，逆行天道"; 總龜算法 "以六千七百九十四逆遊數除之 … 以九十三為一度"; 計 = "羅㬋定度加半周天數"): uniform
motion, so the **mean node** is the default. 張果's 算法 gives 羅 retrograde 5分37秒 a day (古度) ≈ 0.0554°/day, close to the modern mean node (0.05295°/day).
MOIRA uses the true node (its 計 寅 18°08′ = the true node 258.13°; the mean node is 259.47°). Palace-level tests cannot
tell them apart (spec §5.1).

### 2.2 月孛 — the lunar apogee

- **月孛 = the mean lunar apogee** (Black Moon Lilith, mean): 抱景 p.7 "月亮繞軌道之遠交點" (= Lilith, "約九個月行一宮"); 林 "其行度
  無伏見遲疾" (uniform); MOIRA's 孛 in the Gates chart = the mean apogee 265.81°. All nine testable 孛 placements match it (翁 申,
  李 戌, 鄧 戌, 吳 亥, 1680 卯 氐, 1711 申 昴, 傳習錄: 左 辰, 蔣 戌, 劉 子 危; spec §5.2).
- 張果's 算法: 11分29秒 a day ≈ 0.1132°/day (modern mean apogee 0.1114°/day), "以六十二為一度" (圖解 PDF ~234–268). The same in 星學大成 卷二十
  (總龜算法 "置積日加一千二百三十五，以三千二百三十五大數除之 … 用七因之 … 以六十二為一度"; "一日行十一分二十九秒，一宮住九箇月，九年行一周天，行道有黃赤之不同").
- Not used: 林's definition of 紫炁 and 月孛 as the two extreme-latitude points of the lunar orbit (林 p.3: "白道上離黃道最遠的兩個點")
  — no chart fits it. 入門圖示 p.4's "孛則是月交點" is a slip.

### 2.3 紫炁 — a uniform 28-year point

- No astronomical body: 九紫辰 "於現代天文講，似是不知從何來的。術數就是術數，這個可以不用管了" (入門圖示 p.4).
- Period: 張果's 算法 "(積日 − 1288) mod 10228 … 以二百八十為一度", 3分57秒 a day ≈ **28.0 years** (10228 days). 星學大成 卷十九 has the same
  總龜算法 ("置積日減一千二百八十八，以一萬二百二十八大數除之，不盡者為殘分，轉一當十，以二百八十為一度，二十八為一分") and "一日行三分五十七秒，一宮住二十八箇月，
  二十八年行一周天，行道有黃赤之不同"; its 卷一 table says 29 years. Round figures in
  the verses: 28 years (林, most); 29 (張果 卷一 verse "二十九日行一度，廿九月一宮，廿九年一周天"); 31 (抱景 "2 年 7 個月左右行一宮"
  — wrong).
- **Epoch:** 張果's 積日 has no stated 曆元, so the books cannot place 紫炁 by themselves. 星學大成 does not state it either, but its 總龜算法
  puts **all eleven bodies on the same 積日**, each with its own offset and period: 木 − 74 mod 398.8861, 火 + 222 mod 779.9296 (printed 769.9296), 土 − 264
  mod 378.0923, 金 + 376 mod 583.9027, 水 + 81 mod 115.8761, 日 − 2 mod 365.2550, 紫炁 − 1288 mod 10228, 孛 + 1235 mod 3235, 羅 + 560 mod 6794 (卷十四–二十二).
  The five planets' 合 (the cycles start at conjunction: "晨伏十七日 … 去日十三度"; 金 水 "夕伏") could fix the 積日 epoch, and 羅 / 孛 against the mean node and
  apogee the zero point of the 度; that would give a book-derived 紫炁 epoch to test against the MOIRA calibration below (engine follow-up; not done). The engine calibrates on MOIRA (抱景 p.57):
  紫炁 = 341.45° tropical (亥 11°27′) at JD 2435409.75 UT; λ(紫炁) = 341.45 + (360/10228)·(JD − 2435409.75) mod 360, the rate taken
  against the equinox (spec §5.4).
- Tests: 6 / 6 palace placements in the 明 / 清 charts (翁 辰, 李 申, 鄧 申, 吳 巳, 1680 酉, 1711 申) and 9 / 9 in 傳習錄 (左 丑, 胡林翼 丑,
  曾 丑, 袁 軫, 孫 寅, 張居正 辰, 胡宗憲 酉, 南懷瑾 辰, 金庸 丑). A star-fixed rate fails 2 of 6. 曹仁麟's 1886 chart puts 炁 at 張11
  (≈ λ 165°); the 1680 value (酉 胃) is about 5° off the uniform model (星度指南 extraction §4.2) — treat 紫炁 as accurate to a few degrees.

## 3. Motion and dignities

- **Uniform, no 留 逆 伏 遲** (林 p.94–102: 羅 "其行度無伏順留逆", 孛 "其行度無伏見遲疾", 紫 "其行度[無]伏見遲疾退留"; 張果).
- **Direction:** 炁 and 孛 move forward through the 宿 like the planets; 羅 and 計 "順行宮逆行度" — backwards through the 宿, forwards
  through the branch order (GLXZ1 PDF 25; 入門圖示 p.4: 羅計 clockwise on the chart, 女 → 牛 → 斗 …). 計 is always opposite 羅.
- **Speeds** (books): 羅 計 18 days a 度, 18 months a 宮, 18 years; 孛 9 days a 度, 9 years; 炁 29 days a 度, 28–29 years.

| Dignity | 炁 | 孛 | 羅 | 計 |
|---|---|---|---|---|
| 正廟 (宿) | 奎 11–15 (or 觜, or 牛) | 井 19–21; 柳 0–6 偏廟 | 星 3–5; 雙女 (巳) | 軫 13–16 (雙女); 壁 4–10 (雙魚) |
| 旺 | 室, 牛 | 胃 | 軫 12–15 正旺; 昴, 心 次旺 | 尾, 婁 |
| 樂 | 尾, 箕 | 虛, 危, 參 | 箕 | 昴, 心 |
| 入廟 (palace verse) | 申 | 未 | 寅, 午 | 巳, 亥 |
| 乘旺 | 申 | 寅 | 卯 | 卯 |
| 喜宮 | 戌 | 辰 | 午 (or 戌) | 子 |
| 殿垣 | 寅申 | 寅申 | 卯酉 | 卯酉 |
| 斷纏 | 酉 (昴) | 戌 (婁) | 酉 亥 (昴 壁) | 寅 亥 卯 |

林 pp.91–102 (= 張果 卷七–八 總論, 圖解 PDF 206–268; from 星學大成 卷十九–二十二, whose 羅 行度 gives "天首在陽宮星宿三度及箕四度以前為正廟 … 在陰宮昴心為旺，
入軫十二度至十五度 … 三品" and 計 "璧宿 … 四度以前至十度 … 正廟"); 喜宮歌 (圖解 PDF 282–285); 二十四秘法〈忌斷纏〉 (古賦注 中 p.3). The 化曜 notes in
林: 紫氣 "癸人見之減力，六辛人為天祿"; 孛 "六丁人為囚星，六乙人為天祿"; 羅 "六乙人為囚星，六癸人為天祿"; 計 "六甲人為囚星，六壬人為天祿" — all match
the 化曜 table (`huayao.md` §1).

## 4. The 餘奴 doctrine

| Rule | Statement | Source |
|---|---|---|
| The 餘 is its 五星's servant | 炁 → 木, 孛 → 水, 羅 → 火, 計 → 土; "不宜與身主度主及命主共躔…若得四余獨行…則美" | 古賦注 中 p.10–12; 傳習錄 §1 |
| 餘奴犯主 | a 餘 "犯" its 主 when in the same palace or degree, in its 三方, or opposite; 犯垣 (孛 in 申 / 巳) is minor, **犯殿** (孛 in a 水 宿) serious, especially when the 限 is there | 入門圖示 pp.27–29; 躔次喜忌 (木 見炁, 水 見孛 = 餘奴犯主; 炁 in 寅亥, 孛 in 巳申, 羅 in 卯戌 = 奴犯主) |
| 余犯抗殺 | when the 餘 fights the 主's enemy it helps: 炁 in 戌 with 計 holds 計 off 土 | 入門圖示 p.28 |
| "寧五星犯余，莫余犯五星" | the planet entering the 餘's place is lighter than the 餘 entering the planet's | 傳習錄 §4 |
| 比助 | 炁 with a 木 命 can be 比助之功 (胡林翼, 傳習錄 p.4–5); 余星得用 → 兵權 (胡宗憲 羅 in 奎, p.19–20) | 傳習錄 |
| 餘奴犯主 needs the Sun | "得侍君行，奴為我用" — rescued when the 太陽 is with them | 星度指南 第三篇 |
| 餘奴反居正位 | 木 in 辰酉 or in a 金 度 while 炁 sits in 寅亥 = 貧賤 sign | 星度指南 第四篇 |
| 四餘代用 | "若五星本壞，將四餘代用，但吉凶則減半論" | 星度指南 第二篇 結論 |
| 劃度 / 剗度 | a 餘 passing through the 限度 of its own 主 (炁 over a 木 限): "正劃一般多凶"; 皇太極, 胃土 命, 1643 限 in 斗木 (殺度), 炁 crossing 斗 that year → "命限兩失倒限而去" | 入門圖示 pp.28–29; 星度指南 第六篇 剗度論 (餘奴剗度) — `timing.md` §8 |
| 餘奴傷主 (限) | 當令 星 不怕尅 只怕洩; "一星為禍，諸星皆助，定倒限"; 日度 with 羅計木炁 → 倒限 | 星度指南 第六篇; 張果 卷九 |
| "諸余星皆作煞，唯化祿有其吉" | 大成, quoted from memory | 入門圖示 p.33 |

## 5. The 羅計 axis: 攔截, 掩, 蝕, 截, 漏

**Axis names** (入門圖示 pp.25–27; 通玄賦 注, 古賦注 上 p.7–8):

| 羅計 in | 入門圖示 | 通玄賦 |
|---|---|---|
| 子午 / 卯酉 | 陰陽居正 | 陰陽居正 / 中分橫截 |
| 丑未 / 辰戌 (四庫) | 首尾橫天 | 首尾橫天 |
| 寅申 | 陰陽兩關 | 出乾入坤 |
| 巳亥 | 乾坤定位 | 出乾入坤 |

"自人之安命而觀，雖四維亦謂之四正" (古賦注 上 p.7–8). 羅睺 子午 中分 = 吉 (躔次喜忌).

| Term | Definition | Source |
|---|---|---|
| 分 (攔截) | 羅計 split the stars into two groups: 文武兩班 (七政 vs 四餘), 文東武西, 日月並明, 官福分出 | 張果 PDF 27; 入門圖示 p.25 |
| 一星獨用 | 截出 one star alone: good if that star is good; **the 太陽 截出 alone = 為君無輔 / 孤君無輔, 奔波** (bad) | 入門圖示 p.26; 圖解 PDF 98–101 |
| 暗天無星 | a 命 on the empty side of the axis | 入門圖示 p.26 |
| 羅計截斷 半天星 | 截 on one side and the 限 on the other = 反背; 晝生 with the stars in 卯–申 and the 限 in 酉–寅 empty (or the reverse) = 升沉不同, 不合格; 漏出 用星 (晝 東南, 夜 西北) = 大貴 | 圖解 PDF 98–101 |
| 截 / 漏 | 截 = 羅計 攔截 (諸星 in the SE for a day birth, NW for a night birth; 文東武西); 漏 = a good star left outside: 晝 漏 日木土水炁計孛 in 陽宮陽度, 夜 漏 月火羅金 in 陰宮陰度; 漏出 無用星 = 賤. 星度指南: 漏官 (值時令 不空陷) = 上品, 漏福 = 厚福, 漏恩 = 封賞, 漏殺 有制 = 無危, 田財 漏出 = 虛花 | 張果 PDF 27–28; 星度指南 第三篇 |
| 截 (身命) | 羅計 before and after 身命 | 古賦注 上 p.4–5 |
| 掩 | 羅計 cover the stars: 晝 in the NW, 夜 in the SE (林: "羅計 晝掩諸星於西北，夜蔽於東南") | 入門字義, 林 p.11–17; 張果 PDF 27 |
| 蝕 | 日 or 月 with 羅計 (朔 晝生 / 望 夜生): "忌坐命安身於日月度"; 朔日晝生 忌羅計, 望月夜生 怕計羅; a 命 on the 日 / 月 degree at an exact 朔 / 望 is feared, within 3 度 with good 引從 夾輔 the reverse | 張果 PDF 27; 古賦注 上 p.4–5; 忌躔歌 |
| 日月剝蝕 | 朔 逢 木炁, 望 逢 土計 同度, with the 命 on the 日 / 月 degree = 夭折 愚魯 (and death when the 限 runs the 日 / 月 degree again) | 星度指南 第四篇 |
| 陽計陰羅 | 計 with the 日, 羅 with the 月 = 晝夜晦蝕 — spoils 天官釣月貫陽 | 星度指南 第三篇 |

## 6. Each 餘 in reading

| 餘 | Good | Bad | Notes |
|---|---|---|---|
| 炁 | 慈善 好道; 照身命 with 木月 = 輔弼; 解厄 (in 疾厄 = 安榮 要津); 炁 in 命 = 印星 天乙 有益, 多子 (攔駕經); 祥雲拱月 (炁 in front of the 月 = 扶月) | 坐命 / 三方 = 孤 妻子 (星度指南: 炁 守命 = 孤, 僧道); 近太陽 掩光; 犯太陰 晦滯; 蔽月 (炁 behind the 月) | 僧命: 炁 照身宮 火 居命位 (張果 卷三 後天口訣); 炁 "與木同斷，偏於孤" |
| 孛 | 居命 = 詭怪 權謀; 亥 = 孛掛朱衣 ("十二宮中皆脫裸，卻來亥上著朱衣"; 亥 命 主貴); 太乙抱蟾 (孛 with a waxing / full Moon in 未); 木孛 符印 (未); 孛 in 命 = 廉潔心清 (攔駕經) | 女命 孛 當頭 = 克夫害子; 遷移 遇孛 = 漂泊; 五宮 逢孛 = 子虛花; 孛 隨 火 後 2–3 度 (四火 命) = 夭; 金孛騎馬坐花 = 淫蕩; 孛 in 男女 = "十生九死" | "孛星者…多推有淫之一字" (入門圖示 p.88) |
| 羅 | 福德 宮 = **最吉** (攔駕經); 羅 入命 + 刑殺星高 = 武將 (先天心法); 木羅會舍 (寅; 古賦注: 戌 奎); 金羅相會 閫外司權 (冬金); 羅 計 "直入火土乃為英" | 性急燥暴; 羅 照命 for a night-born woman = 自縊 勞刑 貧; 對照逢羅 = 婚姻反掌; 官祿 逢羅 = 粗豪健訟; + 金 + 飛廉 = 干戈暴死 | 羅 "禮之小者" |
| 計 | 丑 躔 斗 = 朝斗 必貴 (獨行); 計 in 祿宮 + 井 = 提兵百萬 (林 計 井) | 計 入 火命 = 十殺 (攔駕經); 寅巳 遇 計 = 風疾 (星度指南); 計 + 孛 = 夜行偷 (林 計 虛); 喪弔 計 in 妻宮 = 尅妻 | 計 "信之小者" |

General (攔駕經 general verses, 圖解 PDF 193–197): "孛羅計 in a palace = 剛強 威風, 換妻, 異姓兄弟 — good only 廟旺 with 吉星 押之";
"炁 (景星) good everywhere, 空陷 = 僧道, 解厄". 九紫辰's 羅計 reading: "若反致之象，若前世今生。若以世間為陽，則羅計所主為陰" (入門圖示 p.89).

## 7. Defaults and variants

| Issue | Default | Variant | Option |
|---|---|---|---|
| 羅 / 計 naming | 計 = north node, 羅 = south node (pre-清; `--nodes ming`) | 羅 = north node (清 時憲曆, 乾元秘旨, 林) | `--nodes qing` |
| Node | mean | true (MOIRA) | `--node true` |
| 月孛 | mean lunar apogee | — (林's extreme-latitude point: not used) | — |
| 紫炁 | 10228-day uniform cycle, MOIRA epoch | 29-year verse, 31-year (抱景) | — |

## Sources

| Tag | Work and places used | Library file |
|---|---|---|
| 張果 | 《張果星宗》 卷一 (GLXZ1 PDF 24–28), 卷三 後天口訣, 卷七–八 算法 / 總論, 卷九 (合編; 圖解 text) | `GLXZ1.pdf`; `898147418-曹仁麟-张果老-星度指南果老星宗合编.pdf` |
| 圖解 | 欧阳彦《圖解古代星象學：果老星宗》: PDF 98–101, 183–197, 206–268, 282–285 | `779448489-图解古代星象学-果老星宗.pdf` |
| 林 | 林容瑄《七政四余论命》: pp.3, 91–104 | `825199977-七政四余.pdf` |
| 抱景 | 《抱景七政四余讲义1-3》: pp.7–8, 57 (MOIRA chart) | `898161946-抱景七政四余讲义1-3.pdf` |
| 入門圖示 | 九紫辰《果老星宗入門圖示》: pp.3–4, 25–29, 33, 88–89 | `733340774-果老星宗入门图示.pdf` |
| 用制考 | 九紫辰《七政四余古今星制之别考》: pp.74–77 | `924890297-七政四余排盘用制考.pdf` |
| 傳習錄 | 九紫辰《七政四余传习录》: §1, §4 (餘奴 cases) | `924890294-七政四余案例传习录.pdf` |
| 古賦注 上 / 中 | 九紫辰《七政四余古賦注》: 上 pp.4–8; 中 pp.3, 10–12, 64, 67 | `924887061-七政四余古赋注-上册.pdf`, `924887056-七政四余古赋注-中.pdf` |
| 星度指南 | 曹仁麟《星度指南》: 第二–四篇, 第六–七篇 | `898147418-曹仁麟-张果老-星度指南果老星宗合编.pdf` |
| 星學大成 | 萬民英《星學大成》 (四庫全書本, Wikisource text): 卷一 (定十一曜周天行度之數), 卷十三 望斗經 注 (交初 / 交中, 陽曆 / 陰曆), 卷十四–二十二 三辰通載 總龜算法 and 紫炁 / 月孛 / 羅㬋 / 計都 論, 卷三十 天機淵微 (二交) | `wikisource-星學大成.txt` |
| spec | the skill's engine spec and tests (`.cache/qizheng-spec.md` §5, §11); not a book | — |
