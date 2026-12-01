# The 納甲 chart: 八宮, 世應, 納甲, 六親, 六神, 旬空, 伏神, 卦身

**Use this file when** you set up or check a 六爻 chart: which palace and 世/應 a hexagram has, which branch and 六親
sits on each line, which 六神 the day gives, which branches are 旬空, which 六親 is missing and where its 伏神 hides, and
the 卦身. The engine (`cn liuyao`) does all of this; the tables here let you read its output, check a chart printed in a
book, or set one up by hand from a cast that a person reports. Strength and judgement are in `strength.md`, moving lines
in `moving-lines.md`, whole-hexagram patterns in `patterns.md`.

Contents: §1 reading a printed chart · §2 elements · §3 納甲 · §4 八宮, 世 and 應 · §5 the 64 hexagrams by palace (full
table) · §6 六親 · §7 六神 · §8 旬空 · §9 伏神 and 飛神 · §10 卦身, 世身, 間爻 · §11 setting up a chart by hand · §12 worked
set-ups from the books · Sources

Citations: **劉** = 劉大鈞《納甲筮法》 (printed page; PDF = p.+7); **王** = 王虎應《六爻預測自修寶典》 (PDF page); **易谷** =
易谷《六爻》講義 (PDF page); **李** = 李鵬《六爻快速推斷法》 (3,000-character chunk); **增刪** = 野鶴老人《增刪卜易》 (卷 / 章);
**正宗** = 王洪緒《卜筮正宗》 (web 章 / section). All six give the same recipe for §3–§8 (納甲, 世應, 六親, 六神, 旬空; 增刪 卷一
章3–6, 18, 26; 正宗 07, 08, 17); the 295 printed layouts of 增刪 and 85 of the 130 in 正宗 equal it line for line
(`.cache/liuyao-extract/classics-cases.json`); where the books differ it is said.

## 1. Reading a printed chart

- Lines are printed **top to bottom** (上爻 first) but cast and counted **bottom up** (初爻 = line 1) (劉 p.20; 王 p.9–10).
- Marks: `′` or one dot = 少陽 (單); `〞` or two dots = 少陰 (拆); `○` = 老陽 (重, moving yang); `X` / `Ｘ` / `×` = 老陰 (交,
  moving yin) (劉 p.20; 王 p.9–12; 易谷 p.1).
- Each line shows its 六親, branch and element (王: "妻財未土〞世"), the 世 or 應 mark, and for a moving line the changed
  line's 六親 and branch beside it. A 伏神 is written to the left of its 飛神 ("父母子水（伏）妻財未土〞世", 王 p.12–13);
  the 六神 sit in a separate column (王) or before the line (李 chunk 4).
- 王 prints only the changed lines of the 變卦: "變卦的世應和其它爻可省去不寫" (王 p.12). 李 (chunk 4) and 易谷's software
  screenshots (p.48) print the whole 變卦 with its own 世/應.
- 本卦 = 主卦; the hexagram after the changes = 變卦 / 之卦. No moving line → no 變卦 (王 p.9–10).

## 2. Elements

| Item | 木 | 火 | 土 | 金 | 水 |
|---|---|---|---|---|---|
| Stems (劉 p.12) | 甲乙 | 丙丁 | 戊己 | 庚辛 | 壬癸 |
| Branches (劉 p.12) | 寅卯 | 巳午 | 辰戌丑未 | 申酉 | 亥子 |
| Palaces (劉 p.12; 王 p.9) | 震 巽 | 離 | 艮 坤 | 乾 兌 | 坎 |

生: 木→火→土→金→水→木. 克: 木→土→水→火→金→木. Yang trigrams 乾 震 坎 艮, yin trigrams 坤 巽 離 兌 (王 p.10).

## 3. 納甲 (stems and branches on the lines)

The lower trigram gives lines 1–3, the upper trigram lines 4–6 (劉 p.3–5, chart p.5; 王 p.10 納甲歌; 易谷 p.12–14).

| Trigram | as lower: 初 | 二 | 三 | as upper: 四 | 五 | 上 |
|---|---|---|---|---|---|---|
| 乾 | 甲子 | 甲寅 | 甲辰 | 壬午 | 壬申 | 壬戌 |
| 坎 | 戊寅 | 戊辰 | 戊午 | 戊申 | 戊戌 | 戊子 |
| 艮 | 丙辰 | 丙午 | 丙申 | 丙戌 | 丙子 | 丙寅 |
| 震 | 庚子 | 庚寅 | 庚辰 | 庚午 | 庚申 | 庚戌 |
| 巽 | 辛丑 | 辛亥 | 辛酉 | 辛未 | 辛巳 | 辛卯 |
| 離 | 己卯 | 己丑 | 己亥 | 己酉 | 己未 | 己巳 |
| 坤 | 乙未 | 乙巳 | 乙卯 | 癸丑 | 癸亥 | 癸酉 |
| 兌 | 丁巳 | 丁卯 | 丁丑 | 丁亥 | 丁酉 | 丁未 |

- **Rule form.** Yang trigrams run **forward** through the yang branches, two at a time: 乾 and 震 from 子, 坎 from 寅, 艮 from
  辰. Yin trigrams run **backward** through the yin branches: 坤 from 未, 巽 from 丑, 離 from 卯, 兌 from 巳 (劉 p.4–5; 王 p.10;
  易谷 p.12–14). The 納甲歌 (王 p.10): "乾金甲子外壬午，坎水戊寅外戊申。震木庚子外庚午，艮土丙辰外丙戌。坤土乙未外癸丑，巽木
  辛丑外辛未。離火己卯外己酉，兌金丁巳外丁亥".
- **Stems are not judged.** Only the branches enter 生克; the stem is kept for the 旬空 count and for numbers (劉 p.15; 王
  p.10). 易谷 (p.23–25) reads the 納音 of a line's 干支 as an image ("丁巳 沙中土 → the ID card lies near sand") — that
  course's habit only.
- Only 乾 and 震 share branches (子寅辰 inside, 午申戌 outside): that is why 伏吟 is a 乾↔震 change (`patterns.md` §4).
- 劉's objection (p.161): the three sons go 長中少 (震子, 坎寅, 艮辰) but the daughters 少中長 (兌巳, 離卯, 巽丑); by the sons'
  logic 巽 should start at 巳. He reports the system as received; the books all use the table above.

## 4. 八宮, 世 and 應

**Generation** (劉 p.8–9): from the pure hexagram of a palace change line 1 (一世), then lines 1–2 (二世) … lines 1–5 (五世);
line 6 (宗廟) never changes; the 7th hexagram changes line 4 back (游魂), the 8th restores the whole lower trigram (歸魂).
世 = the line last changed: 本宮 6, 一世…五世 = 1…5, 游魂 4, 歸魂 3. **應 = 世 ± 3** ("每隔兩爻即為應爻", 劉 p.9). 尚秉和:
世 = 我, 應 = 彼 (劉 p.8). 易谷's rhyme (p.9, 36): "八卦之首世六當，以下初爻輪上揚；游魂八位四爻立，歸魂八位三爻詳".

**Finding palace and 世 from any hexagram — the flip rule** (劉 p.10–11; 王 p.10–11 〈爻變法安世應尋宮訣〉): flip line 1 of
the cast hexagram, then line 2, and so on, keeping the earlier flips, until the two trigrams are equal. The last flipped
line is the 世 and the equal trigram is the palace. If the trigrams are still unequal after line 5, flip line 4 back:
equal now → 游魂, 世 4. Still unequal → flip lines 3, 2, 1 back → 歸魂, 世 3. 王's verse: "尋世從初往上輪，陰爻變陽陽變陰。
變至內外相同卦，該爻即為世所臨。若到五爻卦仍異，轉從四爻向下行。若到初爻方為止，歸魂世在三爻臨。內外相同勿須變，六爻安世為
八純。既得內外相同卦，原卦即以此為宮。若問應爻安何處，世隔兩爻即為應". Shortcut (王 p.11): if flipping line 5 alone makes the
trigrams equal, the hexagram is that palace's 歸魂.

Worked (spec check on 劉 p.25): 大畜 = 艮 over 乾. Flip line 1: lower 乾 111 → 011 巽 ≠ 艮. Flip line 2: → 001 艮 = upper →
**艮宮 二世**, 世 2, 應 5.

**The 變卦 has its own palace and 世** (李 and 易谷 print them; 易谷 uses them for the 變卦's 卦身), **but its lines take their
六親 from the 本卦's palace** (王 p.12, worked 節→比; 易谷 p.30, 41: "一定記住，變爻五行和本卦比較"). Reading the 變卦's 世 as
the 本卦's is an error: 劉 p.133–134 shows an old diviner who did it (觀→剝, lawsuit).

## 5. The 64 hexagrams by palace

Lines are given 上 → 初 as on a printed chart (六親 + branch); **世** and 應 marked. 伏神 = the 六親 missing from the six
lines, taken from the palace's pure hexagram at that line (§9). 卦身 by the 月卦身 rule (§10); ✓ = the 卦身 branch is on one
of the six lines (上卦). 卦 = 六沖 / 六合 hexagram (`patterns.md` §1). Computed from §3–§4 and §6, and identical to the
八宮 lists of 劉 (p.7, 10), 王 (p.8–9) and 易谷 (p.9); every chart the books print agrees with it except the book errors
listed in `examples.md` §5. Abbreviations: 父 父母, 兄 兄弟, 官 官鬼, 財 妻財, 子 子孫.

| 宮 | 位 | KW 卦 (全名) | 世/應 | 上 | 五 | 四 | 三 | 二 | 初 | 伏神 (line: 六親支) | 卦身 | 卦 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 乾 金 | 本宮 | 1 乾 (乾為天) | 6/3 | 父戌 **世** | 兄申 | 官午 | 父辰 應 | 財寅 | 子子 | — | 巳 | 六沖 |
| 乾 金 | 一世 | 44 姤 (天風姤) | 1/4 | 父戌 | 兄申 | 官午 應 | 兄酉 | 子亥 | 父丑 **世** | 2 財寅 | 午 ✓ |  |
| 乾 金 | 二世 | 33 遯 (天山遯) | 2/5 | 父戌 | 兄申 應 | 官午 | 兄申 | 官午 **世** | 父辰 | 1 子子, 2 財寅 | 未 |  |
| 乾 金 | 三世 | 12 否 (天地否) | 3/6 | 父戌 應 | 兄申 | 官午 | 財卯 **世** | 官巳 | 父未 | 1 子子 | 申 ✓ | 六合 |
| 乾 金 | 四世 | 20 觀 (風地觀) | 4/1 | 財卯 | 官巳 | 父未 **世** | 財卯 | 官巳 | 父未 應 | 1 子子, 5 兄申 | 酉 |  |
| 乾 金 | 五世 | 23 剝 (山地剝) | 5/2 | 財寅 | 子子 **世** | 父戌 | 財卯 | 官巳 應 | 父未 | 5 兄申 | 戌 ✓ |  |
| 乾 金 | 游魂 | 35 晉 (火地晉) | 4/1 | 官巳 | 父未 | 兄酉 **世** | 財卯 | 官巳 | 父未 應 | 1 子子 | 卯 ✓ |  |
| 乾 金 | 歸魂 | 14 大有 (火天大有) | 3/6 | 官巳 應 | 父未 | 兄酉 | 父辰 **世** | 財寅 | 子子 | — | 寅 ✓ |  |
| 坎 水 | 本宮 | 29 坎 (坎為水) | 6/3 | 兄子 **世** | 官戌 | 父申 | 財午 應 | 官辰 | 子寅 | — | 亥 | 六沖 |
| 坎 水 | 一世 | 60 節 (水澤節) | 1/4 | 兄子 | 官戌 | 父申 應 | 官丑 | 子卯 | 財巳 **世** | — | 子 ✓ | 六合 |
| 坎 水 | 二世 | 3 屯 (水雷屯) | 2/5 | 兄子 | 官戌 應 | 父申 | 官辰 | 子寅 **世** | 兄子 | 3 財午 | 未 |  |
| 坎 水 | 三世 | 63 既濟 (水火既濟) | 3/6 | 兄子 應 | 官戌 | 父申 | 兄亥 **世** | 官丑 | 子卯 | 3 財午 | 寅 |  |
| 坎 水 | 四世 | 49 革 (澤火革) | 4/1 | 官未 | 父酉 | 兄亥 **世** | 兄亥 | 官丑 | 子卯 應 | 3 財午 | 卯 ✓ |  |
| 坎 水 | 五世 | 55 豐 (雷火豐) | 5/2 | 官戌 | 父申 **世** | 財午 | 兄亥 | 官丑 應 | 子卯 | — | 戌 ✓ |  |
| 坎 水 | 游魂 | 36 明夷 (地火明夷) | 4/1 | 父酉 | 兄亥 | 官丑 **世** | 兄亥 | 官丑 | 子卯 應 | 3 財午 | 酉 ✓ |  |
| 坎 水 | 歸魂 | 7 師 (地水師) | 3/6 | 父酉 應 | 兄亥 | 官丑 | 財午 **世** | 官辰 | 子寅 | — | 申 |  |
| 艮 土 | 本宮 | 52 艮 (艮為山) | 6/3 | 官寅 **世** | 財子 | 兄戌 | 子申 應 | 父午 | 兄辰 | — | 巳 | 六沖 |
| 艮 土 | 一世 | 22 賁 (山火賁) | 1/4 | 官寅 | 財子 | 兄戌 應 | 財亥 | 兄丑 | 官卯 **世** | 2 父午, 3 子申 | 子 ✓ | 六合 |
| 艮 土 | 二世 | 26 大畜 (山天大畜) | 2/5 | 官寅 | 財子 應 | 兄戌 | 兄辰 | 官寅 **世** | 財子 | 2 父午, 3 子申 | 丑 |  |
| 艮 土 | 三世 | 41 損 (山澤損) | 3/6 | 官寅 應 | 財子 | 兄戌 | 兄丑 **世** | 官卯 | 父巳 | 3 子申 | 申 |  |
| 艮 土 | 四世 | 38 睽 (火澤睽) | 4/1 | 父巳 | 兄未 | 子酉 **世** | 兄丑 | 官卯 | 父巳 應 | 5 財子 | 卯 ✓ |  |
| 艮 土 | 五世 | 10 履 (天澤履) | 5/2 | 兄戌 | 子申 **世** | 父午 | 兄丑 | 官卯 應 | 父巳 | 5 財子 | 辰 |  |
| 艮 土 | 游魂 | 61 中孚 (風澤中孚) | 4/1 | 官卯 | 父巳 | 兄未 **世** | 兄丑 | 官卯 | 父巳 應 | 3 子申, 5 財子 | 酉 |  |
| 艮 土 | 歸魂 | 53 漸 (風山漸) | 3/6 | 官卯 應 | 父巳 | 兄未 | 子申 **世** | 父午 | 兄辰 | 5 財子 | 寅 |  |
| 震 木 | 本宮 | 51 震 (震為雷) | 6/3 | 財戌 **世** | 官申 | 子午 | 財辰 應 | 兄寅 | 父子 | — | 亥 | 六沖 |
| 震 木 | 一世 | 16 豫 (雷地豫) | 1/4 | 財戌 | 官申 | 子午 應 | 兄卯 | 子巳 | 財未 **世** | 1 父子 | 午 ✓ | 六合 |
| 震 木 | 二世 | 40 解 (雷水解) | 2/5 | 財戌 | 官申 應 | 子午 | 子午 | 財辰 **世** | 兄寅 | 1 父子 | 丑 |  |
| 震 木 | 三世 | 32 恆 (雷風恆) | 3/6 | 財戌 應 | 官申 | 子午 | 官酉 **世** | 父亥 | 財丑 | 2 兄寅 | 寅 |  |
| 震 木 | 四世 | 46 升 (地風升) | 4/1 | 官酉 | 父亥 | 財丑 **世** | 官酉 | 父亥 | 財丑 應 | 2 兄寅, 4 子午 | 酉 ✓ |  |
| 震 木 | 五世 | 48 井 (水風井) | 5/2 | 父子 | 財戌 **世** | 官申 | 官酉 | 父亥 應 | 財丑 | 2 兄寅, 4 子午 | 辰 |  |
| 震 木 | 游魂 | 28 大過 (澤風大過) | 4/1 | 財未 | 官酉 | 父亥 **世** | 官酉 | 父亥 | 財丑 應 | 2 兄寅, 4 子午 | 卯 |  |
| 震 木 | 歸魂 | 17 隨 (澤雷隨) | 3/6 | 財未 應 | 官酉 | 父亥 | 財辰 **世** | 兄寅 | 父子 | 4 子午 | 申 |  |
| 巽 木 | 本宮 | 57 巽 (巽為風) | 6/3 | 兄卯 **世** | 子巳 | 財未 | 官酉 應 | 父亥 | 財丑 | — | 巳 ✓ | 六沖 |
| 巽 木 | 一世 | 9 小畜 (風天小畜) | 1/4 | 兄卯 | 子巳 | 財未 應 | 財辰 | 兄寅 | 父子 **世** | 3 官酉 | 子 ✓ |  |
| 巽 木 | 二世 | 37 家人 (風火家人) | 2/5 | 兄卯 | 子巳 應 | 財未 | 父亥 | 財丑 **世** | 兄卯 | 3 官酉 | 未 ✓ |  |
| 巽 木 | 三世 | 42 益 (風雷益) | 3/6 | 兄卯 應 | 子巳 | 財未 | 財辰 **世** | 兄寅 | 父子 | 3 官酉 | 申 |  |
| 巽 木 | 四世 | 25 無妄 (天雷無妄) | 4/1 | 財戌 | 官申 | 子午 **世** | 財辰 | 兄寅 | 父子 應 | — | 卯 | 六沖 |
| 巽 木 | 五世 | 21 噬嗑 (火雷噬嗑) | 5/2 | 子巳 | 財未 **世** | 官酉 | 財辰 | 兄寅 應 | 父子 | — | 戌 |  |
| 巽 木 | 游魂 | 27 頤 (山雷頤) | 4/1 | 兄寅 | 父子 | 財戌 **世** | 財辰 | 兄寅 | 父子 應 | 3 官酉, 5 子巳 | 酉 |  |
| 巽 木 | 歸魂 | 18 蠱 (山風蠱) | 3/6 | 兄寅 應 | 父子 | 財戌 | 官酉 **世** | 父亥 | 財丑 | 5 子巳 | 寅 ✓ |  |
| 離 火 | 本宮 | 30 離 (離為火) | 6/3 | 兄巳 **世** | 子未 | 財酉 | 官亥 應 | 子丑 | 父卯 | — | 巳 ✓ | 六沖 |
| 離 火 | 一世 | 56 旅 (火山旅) | 1/4 | 兄巳 | 子未 | 財酉 應 | 財申 | 兄午 | 子辰 **世** | 1 父卯, 3 官亥 | 午 ✓ | 六合 |
| 離 火 | 二世 | 50 鼎 (火風鼎) | 2/5 | 兄巳 | 子未 應 | 財酉 | 財酉 | 官亥 **世** | 子丑 | 1 父卯 | 丑 ✓ |  |
| 離 火 | 三世 | 64 未濟 (火水未濟) | 3/6 | 兄巳 應 | 子未 | 財酉 | 兄午 **世** | 子辰 | 父寅 | 3 官亥 | 申 |  |
| 離 火 | 四世 | 4 蒙 (山水蒙) | 4/1 | 父寅 | 官子 | 子戌 **世** | 兄午 | 子辰 | 父寅 應 | 4 財酉 | 酉 |  |
| 離 火 | 五世 | 59 渙 (風水渙) | 5/2 | 父卯 | 兄巳 **世** | 子未 | 兄午 | 子辰 應 | 父寅 | 3 官亥, 4 財酉 | 辰 ✓ |  |
| 離 火 | 游魂 | 6 訟 (天水訟) | 4/1 | 子戌 | 財申 | 兄午 **世** | 兄午 | 子辰 | 父寅 應 | 3 官亥 | 卯 |  |
| 離 火 | 歸魂 | 13 同人 (天火同人) | 3/6 | 子戌 應 | 財申 | 兄午 | 官亥 **世** | 子丑 | 父卯 | — | 寅 |  |
| 坤 土 | 本宮 | 2 坤 (坤為地) | 6/3 | 子酉 **世** | 財亥 | 兄丑 | 官卯 應 | 父巳 | 兄未 | — | 亥 ✓ | 六沖 |
| 坤 土 | 一世 | 24 復 (地雷復) | 1/4 | 子酉 | 財亥 | 兄丑 應 | 兄辰 | 官寅 | 財子 **世** | 2 父巳 | 子 ✓ | 六合 |
| 坤 土 | 二世 | 19 臨 (地澤臨) | 2/5 | 子酉 | 財亥 應 | 兄丑 | 兄丑 | 官卯 **世** | 父巳 | — | 丑 ✓ |  |
| 坤 土 | 三世 | 11 泰 (地天泰) | 3/6 | 子酉 應 | 財亥 | 兄丑 | 兄辰 **世** | 官寅 | 財子 | 2 父巳 | 寅 ✓ | 六合 |
| 坤 土 | 四世 | 34 大壯 (雷天大壯) | 4/1 | 兄戌 | 子申 | 父午 **世** | 兄辰 | 官寅 | 財子 應 | — | 卯 | 六沖 |
| 坤 土 | 五世 | 43 夬 (澤天夬) | 5/2 | 兄未 | 子酉 **世** | 財亥 | 兄辰 | 官寅 應 | 財子 | 2 父巳 | 辰 ✓ |  |
| 坤 土 | 游魂 | 5 需 (水天需) | 4/1 | 財子 | 兄戌 | 子申 **世** | 兄辰 | 官寅 | 財子 應 | 2 父巳 | 酉 |  |
| 坤 土 | 歸魂 | 8 比 (水地比) | 3/6 | 財子 應 | 兄戌 | 子申 | 官卯 **世** | 父巳 | 兄未 | — | 申 ✓ |  |
| 兌 金 | 本宮 | 58 兌 (兌為澤) | 6/3 | 父未 **世** | 兄酉 | 子亥 | 父丑 應 | 財卯 | 官巳 | — | 亥 ✓ | 六沖 |
| 兌 金 | 一世 | 47 困 (澤水困) | 1/4 | 父未 | 兄酉 | 子亥 應 | 官午 | 父辰 | 財寅 **世** | — | 午 ✓ | 六合 |
| 兌 金 | 二世 | 45 萃 (澤地萃) | 2/5 | 父未 | 兄酉 應 | 子亥 | 財卯 | 官巳 **世** | 父未 | — | 未 ✓ |  |
| 兌 金 | 三世 | 31 咸 (澤山咸) | 3/6 | 父未 應 | 兄酉 | 子亥 | 兄申 **世** | 官午 | 父辰 | 2 財卯 | 寅 |  |
| 兌 金 | 四世 | 39 蹇 (水山蹇) | 4/1 | 子子 | 父戌 | 兄申 **世** | 兄申 | 官午 | 父辰 應 | 2 財卯 | 酉 |  |
| 兌 金 | 五世 | 15 謙 (地山謙) | 5/2 | 兄酉 | 子亥 **世** | 父丑 | 兄申 | 官午 應 | 父辰 | 2 財卯 | 戌 |  |
| 兌 金 | 游魂 | 62 小過 (雷山小過) | 4/1 | 父戌 | 兄申 | 官午 **世** | 兄申 | 官午 | 父辰 應 | 2 財卯, 4 子亥 | 卯 |  |
| 兌 金 | 歸魂 | 54 歸妹 (雷澤歸妹) | 3/6 | 父戌 應 | 兄申 | 官午 | 父丑 **世** | 財卯 | 官巳 | 4 子亥 | 申 ✓ |  |

Counts (易谷 p.10, checked): all five 六親 appear in the 8 pure hexagrams and in 12 others — 師 比 同人 大有 臨 噬嗑 無妄 大壯
萃 困 豐 節; two are missing in 觀 賁 大畜 頤 大過 遯 升 井 旅 渙 中孚 小過; one in the remaining 32.

Element of each palace: 乾 兌 金, 坎 水, 艮 坤 土, 震 巽 木, 離 火. 游魂: 晉 明夷 中孚 大過 頤 訟 需 小過. 歸魂: 大有 師 漸 隨 蠱
同人 比 歸妹 (王 p.35–36).

## 6. 六親

Compare the **line branch's element (B)** with the **palace element (P)** (劉 p.14; 王 p.11–12; 易谷 p.28–30):

| Relation | 六親 | Abbrev. |
|---|---|---|
| B = P | 兄弟 | 兄 |
| B 生 P | 父母 | 父 |
| P 生 B | 子孫 | 子 |
| P 克 B | 妻財 | 財 (王: 才) |
| B 克 P | 官鬼 | 官 / 鬼 |

| Palace element ↓ / line branch → | 子亥 水 | 寅卯 木 | 巳午 火 | 辰戌丑未 土 | 申酉 金 |
|---|---|---|---|---|---|
| 金 (乾 兌) | 子孫 | 妻財 | 官鬼 | 父母 | 兄弟 |
| 水 (坎) | 兄弟 | 子孫 | 妻財 | 官鬼 | 父母 |
| 木 (震 巽) | 父母 | 兄弟 | 子孫 | 妻財 | 官鬼 |
| 火 (離) | 官鬼 | 父母 | 兄弟 | 子孫 | 妻財 |
| 土 (艮 坤) | 妻財 | 官鬼 | 父母 | 兄弟 | 子孫 |

- 六親 among themselves (王 p.13): 生 子→財→官→父→兄→子; 克 子克官, 官克兄, 兄克財, 財克父, 父克子.
- Changed lines take the **本卦's** palace (§4).
- Worked (劉 p.14): 大有, 乾宮 (金) 歸魂: 上 官鬼巳 應 / 父母未 / 兄弟酉 / 父母辰 世 / 妻財寅 / 子孫子.
- What each 六親 stands for: `symbols.md` §1; which one is the 用神 for a question: `yongshen.md` §2.

## 7. 六神

By the **day stem** of the cast day, from line 1 upward in the fixed order 青龍 → 朱雀 → 勾陳 → 螣蛇 → 白虎 → 玄武 (劉 p.15–16;
王 p.12–13; 易谷 p.32–33 "甲乙起青龍"; 李's charts). All five books agree (spec D2).

| Day stem | 初 | 二 | 三 | 四 | 五 | 上 |
|---|---|---|---|---|---|---|
| 甲 乙 | 青龍 | 朱雀 | 勾陳 | 螣蛇 | 白虎 | 玄武 |
| 丙 丁 | 朱雀 | 勾陳 | 螣蛇 | 白虎 | 玄武 | 青龍 |
| 戊 | 勾陳 | 螣蛇 | 白虎 | 玄武 | 青龍 | 朱雀 |
| 己 | 螣蛇 | 白虎 | 玄武 | 青龍 | 朱雀 | 勾陳 |
| 庚 辛 | 白虎 | 玄武 | 青龍 | 朱雀 | 勾陳 | 螣蛇 |
| 壬 癸 | 玄武 | 青龍 | 朱雀 | 勾陳 | 螣蛇 | 白虎 |

- Elements: 青龍 木, 朱雀 火, 勾陳 土, 螣蛇 土, 白虎 金, 玄武 水 (劉 p.16; 易谷 p.32 with directions 東 南 中 中 西 北) — but
  "相互之間無須看生剋" (王 p.12).
- **They do not decide 吉凶.** They show kind, cause and character (王 p.12: 六神 "不參與吉凶的判斷"); "若用爻吉，雖虎不凶；
  用爻衰，遇龍不吉" (劉 p.16). Meanings: `symbols.md` §2.
- The day stem changes with the day pillar; for a cast between 23:00 and 24:00 the 子時 day rule decides which stem applies
  (`casting.md` §8).

## 8. 旬空 (空亡)

From the **day pillar** (all books; 劉 p.34–37; 王 p.24–25; 易谷 p.12, 40). The day's 旬 is named after its 甲 day; the two
branches the 旬 does not reach are 空.

| 旬 | Its ten days | 空 |
|---|---|---|
| 甲子旬 | 甲子 乙丑 丙寅 丁卯 戊辰 己巳 庚午 辛未 壬申 癸酉 | 戌 亥 |
| 甲戌旬 | 甲戌 乙亥 丙子 丁丑 戊寅 己卯 庚辰 辛巳 壬午 癸未 | 申 酉 |
| 甲申旬 | 甲申 乙酉 丙戌 丁亥 戊子 己丑 庚寅 辛卯 壬辰 癸巳 | 午 未 |
| 甲午旬 | 甲午 乙未 丙申 丁酉 戊戌 己亥 庚子 辛丑 壬寅 癸卯 | 辰 巳 |
| 甲辰旬 | 甲辰 乙巳 丙午 丁未 戊申 己酉 庚戌 辛亥 壬子 癸丑 | 寅 卯 |
| 甲寅旬 | 甲寅 乙卯 丙辰 丁巳 戊午 己未 庚申 辛酉 壬戌 癸亥 | 子 丑 |

- Hand method (劉 p.37; 易谷 p.40): count from the day branch forward while counting the stems on to 癸; the next two
  branches are 空. 丁未 → 未(丁) 申(戊) 酉(己) 戌(庚) 亥(辛) 子(壬) 丑(癸) → 寅卯 空. Formula: x = (branch index − stem
  index) mod 12; 空 = x+10, x+11 (子 = 0).
- 李 writes the 旬 beside the date: "(甲申局)" = the day is in 甲申旬, so 午未 空 (李 chunk 4).
- 空 applies to the 本卦 lines, the changed lines and the 伏神. Whether a 空 line is "really" empty, and what it means:
  `strength.md` §6.

## 9. 伏神 and 飛神

**When.** A 用神 whose 六親 is not on any of the six lines is "不上卦". **First look at the day and the month: if the day or
month branch is that 六親, use it** ("日月 用神", no 伏神 needed; 增刪 月將章, 飛伏神章; 劉 p.39). **Then the changed lines**: 正宗
(用神不上卦訣) and the 黃金策 (quoted in 增刪 飛伏神章) look for it on a changed line before taking a 伏神 (`yongshen.md` §6).
Otherwise take the **palace's pure hexagram** ("本宮首卦，父子財官六親俱全", 增刪 飛伏神章; 正宗 伏神正傳; 劉 p.39); the line at the same position that carries the missing 六親 is the **伏神**;
the cast line above it is its **飛神** (劉 p.39–40; 王 p.17; 易谷 p.9–11). Never look for 伏神 in the 變卦 (易谷 p.10) or in another palace (正宗 啟蒙節要 against 易林補遺's 乾坤來往 and its 歸魂 → 第四卦
scheme; 增刪 飛伏神章 against the same: "何必如此 … 為何不再占一卦合斷"). 正宗's 八宮 tables (18–25) print 伏神 only for a missing
六親. The
table in §5 lists every hexagram's 伏神; a hexagram missing two 六親 has two (井: 兄寅 under line 2, 子午 under line 4).

**飛 and 伏** (王 p.17; 易谷 p.11 image; 劉 p.40):

| Relation | Name | Reading |
|---|---|---|
| 飛 生 伏 | 飛來生伏, 得長生 | good: the 伏神 is nourished (姤 占財: 亥 生 伏 寅 財, 劉 p.40) |
| 伏 生 飛 | 洩氣 | bad: the 伏神 is drained |
| 伏 克 飛 | 出暴 | good: the 伏神 can break out |
| 飛 克 伏 | 傷身 (易谷 反傷身) | worst: the 伏神 is pinned (遯 占子孫: 辰 克 伏 子, 劉 p.40) |

**It comes out** (can act, 吉 for a 用神) when (增刪 卷二 飛伏神章, "伏神有用者有六" = 劉 p.41–42; 正宗 第09問 the same in four;
王 p.17–18): (1) 日 or 月 生 it; (2) it is 旺相; (3) the 飛神 生
it; (4) a moving line 生 it; (5) 日, 月 or a moving line 沖 (or 克) the 飛神 — 王: unless the 飛神 is the 伏神's own 原神;
(6) the 飛神 is 空, 破, 休囚, 墓 or 絕 ("飛破之伏" comes out easily, 劉 p.40). 黃金策: "**空下伏神，易於引拔**" — a 伏神 under
an empty 飛神 is easily drawn out (劉 p.43). 易谷 (p.11): a 伏神 that is clashed can be helped by clashing its 飛神.

**It never comes out** (增刪 飛伏神章 "終不得出者有五" = 劉 p.42; 正宗 第09問; 王 p.18) when it is (1) 休囚 and without help; (2) 沖 or 克 by 日 or 月; (3) 克 by a 旺相
飛神; (4) in 墓 or 絕 on the cast day or month; (5) 空 or 破. 劉's addition (p.27): a 伏神's 長生/旺/墓/絕 on the day are not
real when its 飛神 is 空 or 破.

The 黃金策's "**伏居空地，事與心違**" (a 伏神 in 空 fails): 野鶴 — "非此論也。凡用神旺相而遇旬空，出空之日則出矣" (增刪 飛伏神章; 千金賦:
the 舊注's 丙申日 文書 cast failed by 寅巳申 三刑, not by the 空). "伏無提挈終徒爾，飛不沖開亦枉然" (千金賦): a 伏神 needs 日 / 月 to clash
the 飛神 or to 生 it. 正宗 第09問: "凡用神旺相如遇旬空，出空之日則出矣".

Cases: 賁, 卯月壬辰日, when will the document come — 父 午 伏 under 丑, 午 空 → came on 甲午日, when it left 空 (增刪 飛伏神章; 劉
p.42–43). 升, 酉月丙辰日, son's illness — 子 午 伏 under 丑, the 飛神 丑 空 → "空下伏神易於引拔" → up on a 午 day (增刪 飛伏神章; 劉
p.43). 正宗 第09問, a runaway servant — the 財 卯 伏 under 午 and 洩 into it, the 世 申 克s it → caught on a 子日 (it clashes the 飛神
午) at a smith's.
旅→艮, 辰月乙酉日, wife asks when her husband comes back — 官 亥 伏 under 申 at line 3 → back on a 亥日 at 亥時 (王 p.45).
Timing rules for a 伏 用神: `timing.md` rule 15.

**伏神 read even when the 六親 is present.** Several of 劉's old cases (噬嗑 p.73–74 when both 財 lines are damaged; 需 p.84;
the marriage and office cases p.111–125) read the 本宮 lines under the 世 and 應 as 伏神 too. 劉 calls this "筮無定法" and
questions it; default: look for 伏神 only for a missing 六親, and mention it as an alternative when both present lines are
ruined.

## 10. 卦身, 世身, 間爻

**卦身 (月卦身)** (劉 p.51–52; 易谷 p.34–35): if the 世 line is yang, start 子 at line 1; if yin, start 午; count up to the 世
line; the branch reached is the 卦身. "陽世從子數，陰世從午數，數到世爻位，即為其卦身" (易谷 p.34).

| 世 on line | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 世 yang | 子 | 丑 | 寅 | 卯 | 辰 | 巳 |
| 世 yin | 午 | 未 | 申 | 酉 | 戌 | 亥 |

- 乾 (世 上九, yang) → 巳; 坤 (世 上六, yin) → 亥 (劉 p.51–52).
- Use (劉 p.52–53): the 卦身 is "一卦之體" — static and unchanged = the matter is straightforward; 合 = to one's liking;
  空/破 = hesitation; moving or clashed = alarm; 卦身 clashed away with a distracted asker = a sudden change. 易谷 (p.37):
  卦身 上卦 (its branch on one of the lines) = the matter has substance; only in the 變卦 = it comes later; the 卦身 branch
  gives the month. 易谷 computes it **also for the 變卦** (with the 變卦's own 世).
- **The classics split.** 正宗 keeps it: 安月卦身訣 ("陰世則從午月起，陽世還從子月生，欲得識其卦中意，從初數至世方真" — the rule
  above) and "卦身之爻為所占事之主，若無卦身則事無頭緒，倘卦身有傷，其事難成"; 卦身喜忌訣 (14): 卦身 with 子孫 and no 官 = worry turns
  to joy; with the 原 / 用神 and 青龍 = a happy event; on 驛馬 and moving = travel and plans succeed; in 空, 刑, 破, 絕 = stay put.
  增刪 drops it: the 千金賦 line "最要者身位，喜扶而不喜傷" becomes "**不驗者身位，宜刪而不宜存** … 予用世爻，百發無不百中"
  (千金賦), and "身" in the book means the 世 (題頭總注). 王 and 李 do not use 卦身 at all. Default (spec D1): compute 月卦身 for 本卦
  and 變卦; treat it as secondary and say that 增刪 rejects it.
- 易谷's p.49 chart prints 辰 as 謙's 卦身; the rule gives 戌 (世 5 yin: 午未申酉戌) — a slip or another software rule.

**世身** (劉 p.52, 安身訣; from 卜筮全書): "子午持世身居初，丑未持世身居二，寅申三，卯酉四，辰戌五，巳亥六". **Both classics reject it**:
正宗 (辟卜筮全書世身之謬) — the 卜筮全書 let the 身 line stand in for an empty or broken 世; "如占自己吉凶，理當推世"; 增刪 —
"古以身為卦身、身世，予試之不驗" (題頭總注), and a 世身 in 空 did not stop a 旺 世 recovering (隨鬼入墓章, 恆, 申月己丑日). 空 = doubt, moving = confusion,
月破 = failure, clashed = change; always secondary to the 世 (劉 p.53). **BOOK ERROR** in 劉's prose (p.52): "丑未為世爻則世身
在三爻" contradicts his own verse (二). Used by no other book here; optional.

**間爻** (劉 p.53; 正宗 10 定間爻歌; 增刪 千金賦 "事阻隔兮間發"): the two lines between 世 and 應 (乾: lines 4 and 5; 復: 2 and 3).
A moving 間爻 = an obstruction or a go-between; a 間爻 官鬼, especially moving, is bad; 正宗: "忌神發動莫相交 … 元辰與用當中動，
生世扶身事事高". 覺子 (增刪): use it only for two-party matters — the matchmaker (marriage), the witness (lawsuit), the broker
(trade), the guarantor (a loan), the carrier (a boat), the midwife (a birth). 王 reads it as the matchmaker, companion or middleman (trade p.58–61,
travel p.61–64, marriage p.77–80).

## 11. Setting up a chart by hand

1. Write the six line values bottom up (6, 7, 8, 9; `casting.md` §2) → 本卦; flip the 6s and 9s → 變卦.
2. Name both hexagrams (`../../meihua-yishu/references/hexagrams.md` §1, lower × upper grid).
3. Palace, kind, 世, 應 of the 本卦 (§4, or read §5). Note the 變卦's palace and 世 as well.
4. Branches by 納甲 (§3); 六親 against the **本卦** palace element (§6), for the changed lines too.
5. 六神 by the day stem (§7); 旬空 by the day pillar (§8).
6. Missing 六親 → 伏神 from the palace's pure hexagram (§9); first check whether the day or month is that 六親.
7. 卦身 of 本卦 and 變卦 (§10); 間爻.
8. Month branch (月建, by the solar 節) and day branch (日辰) for strength (`strength.md`).

## 12. Worked set-ups from the books

Each was re-derived with §3–§10 and matches the printed chart (spec §17).

1. **劉 p.25 (易冒), 巳月癸未日, wife's illness, 大畜 → 蒙** (lines 1, 3). 艮宮 二世, 世 2 寅 官, 應 5 子 財. Lower 乾 → 坎:
   line 1 子 → 寅 (官), line 3 辰 → 午 (父). 旬空 (癸未, 甲戌旬) 申酉. 六神 (癸) 初 玄武. 伏神: 父 午 under line 2, 子 申
   under line 3.
2. **劉 p.70, 庚寅年己卯月丁亥日, wealth, 謙 → 小過** (line 4). 兌宮 五世, 世 5 亥 子, 應 2 午 官. 財 is missing → 兌 line 2
   卯 財 伏 under 午 (the 飛神 午 is a 官鬼, 空 in 甲申旬 午未). Line 4 丑 → 午 官. The book: got the money on 辛卯日.
3. **易谷 PDF 49, 己亥年庚午月甲午日己巳時 (2019-06-26), should the child change school, 旅 → 謙** (lines 4, 6). 離宮 一世,
   世 1 辰 子, 應 4 酉 財; 父 missing → 離 line 1 卯 伏 under 辰 (printed), 官 missing → 離 line 3 亥 under 申 (not printed);
   六神 甲日 初 青龍 … 上 玄武; 旬空 辰巳; 卦身 午 (世 1 yin). Line 4 酉 → 丑 子, line 6 巳 → 酉 財.
4. **易谷 PDF 48, 庚子年己卯月乙卯日 (2020-03-13), 既濟 → 咸** (lines 1, 4). 坎宮 三世, 世 3 亥 兄, 應 6 子 兄; 財 伏 at
   line 3 午 under 亥; line 1 卯 → 辰 官, line 4 申 → 亥 兄; 卦身 寅 for both (世 3 yang in each).
5. **李 chunk 4, 己卯年辛未月辛未日癸巳時 (1999-07-18 09:00), proposal of marriage, 乾 → 大有** (line 5 only: 乾 → 離 above). 六神 辛日:
   初 白虎 … 上 螣蛇; line 5 申 兄 → 未 父; 旬空 (辛未, 甲子旬) 戌亥. 李 prints 大有 in full with its own 世 3, 應 6 (its upper
   lines 酉 未 巳 differ from 乾's 午 申 戌 although only line 5 moves: the branches follow the new trigram). The spec's
   "lines 2 and 5" (`.cache/liuyao-spec.md` §17 item 8) is a slip: the printed chart marks line 5 alone.
6. **劉 p.14, 大有** — the 六親 demonstration in §6.

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| 增刪 | 野鶴老人《增刪卜易》, cited by 卷 / 章: 卷一 八宮圖3, 渾天甲子4, 六親歌5, 世應6, 動變7, 六神18, 旬空26, 題頭總注又26; 卷二 飛伏神章28, 隨鬼入墓章30, 千金賦34 (身位, 伏居空地, 伏無提挈, 間發) | `.cache/text-cn/liuyao/wikisource-增刪卜易.txt` (original `~/Desktop/newBooks/wikisource/wikisource-增刪卜易.txt`) |
| 正宗 | 王洪緒《卜筮正宗》, cited by web 章 / section: 07 納甲裝卦歌, 安世應訣; 08 六獸; 09 安月卦身訣; 10 定間爻歌; 14 卦身喜忌訣, 飛伏生克吉凶歌; 15 用神不上卦訣; 17 旬空起例; 18–25 八宮 飛伏; 伏神正傳 (十八論); 啟蒙節要, 辟卜筮全書世身之謬 (辟諸書之謬); 第09問 | `.cache/text-cn/liuyao/quanxue-卜筮正宗.txt` (original `~/Desktop/newBooks/quanxue-卜筮正宗.txt`) |
| 劉 | 劉大鈞《納甲筮法》 (齊魯書社 1995): 納甲 p.3–6; 八宮 and 世應 p.6–11; elements and 六親 p.12–15; 六神 p.15–16; 旬空 p.34–37; 飛伏 p.39–43; 卦身, 世身, 間爻 p.51–53; cases p.25, 70, 73–74, 84, 111–125, 133–134; objections p.161 (printed pages; PDF = +7) | `.cache/text-cn/liuyao/667006961-刘大钧-纳甲筮法.ocr.txt` (original `~/Desktop/newBooks/六爻/667006961-刘大钧-纳甲筮法.pdf`) |
| 王 | 王虎應《六爻預測自修寶典》: chart marks p.9–12; 八宮 p.8–9; 納甲歌, 尋宮訣, 六親, 六神 p.10–13; 生克 of the 六親 p.13; 伏神 p.17–18; 旬空 p.24–25; 游魂/歸魂 p.35–36; case p.45 (PDF pages) | `.cache/text-cn/liuyao/522854944-六爻預測自修寶典.txt` (original `~/Desktop/newBooks/六爻/522854944-六爻預測自修寶典.pdf`) |
| 易谷 | 易谷《六爻》講義: marks p.1; 世 rhyme p.9, 36; 伏神 p.9–11; 旬空 p.12, 40; 納甲 p.12–14; 納音 p.23–25; 六親 p.28–30, 41; 六神 p.32–33; 卦身 p.34–37; charts p.48–49 (PDF pages) | `.cache/text-cn/liuyao/742438446-六爻.txt` (original `~/Desktop/newBooks/六爻/742438446-六爻.pdf`) |
| 李 | 李鵬《六爻快速推斷法》函授教程 (1999): chart layout and the 乾→大有 case, chunk 4 | `.cache/text-cn/liuyao/549851990-六爻快速推断法-函授教程.txt` (original `~/Desktop/newBooks/六爻/549851990-六爻快速推断法-函授教程.doc`) |
| spec | `.cache/liuyao-spec.md` §3–§9, §17 (the merged recipe and its checks against the printed charts; not a book) | `.cache/liuyao-spec.md` |
