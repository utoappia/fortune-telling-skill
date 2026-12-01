# Reading a cast by the 周易 texts (爻辭), as 高島易斷 does

**Use this file when** someone wants the I Ching's own words on a cast — "what does the moving line say?" — beside or
instead of the 納甲 judgement; when a cast is read the way 高島吞象 reads his cases (the 爻辭 of the moving line applied to
the question); or when you need the rule for which text to read with several moving lines. This is **not 納甲**: no 六親,
世應, 月建 or 旬空 enter it. The hexagram texts themselves (周易, the jicheng.tw 阮刻本 text used by the 梅花 module and the engine's `meihua_text.ts`) are
not repeated here: the 卦辭 are in
`../../meihua-yishu/references/hexagrams.md` §2, and the engine prints each line's 爻辭 (§6).

Contents: §1 what 高島易斷 is · §2 casting for a 爻辭 reading · §3 which text to read · §4 how 高島 reads a cast · §5 timing
devices · §6 doing it in this skill · §7 beside the 納甲 chart · §8 高島's cases · §9 the same step in 梅花易數 · Sources

Citations: **正宗** 王洪緒《卜筮正宗》 (web 章 / section) · **高島** 高島吞象《高島易斷》上冊 (PDF page; 王治本's 1901 Chinese translation, 1997 reprint) · **李** 李鵬《六爻快速推斷法》
(chunk) · **劉** 劉大鈞《納甲筮法》 (printed page) · **王** 王虎應《六爻預測自修寶典》 (PDF page) · **梅** 《梅花易數》 (via the 梅花 module).

## 1. What 高島易斷 is

高島嘉右衛門 (吞象, 1832–1914), a Meiji merchant who read the 易 in prison (jailed 安政 6, 1859, for seven years), later in
railways and gas lighting in 横浜, cast for politicians, businessmen and friends from 明治 2 to 34 (1869–1901) and wrote a
commentary on every hexagram and line with his real casts (高島 PDF 6–7). This volume covers 乾 to 坎 (the 上經); 離 and the
下經 are in the 下冊, not in the library (`../../book-notes/MISSING-BOOKS.md`).

- **Not 納甲.** 王治本's preface sets it against 京房's coin method, which is "專以五行生克 … 於爻象爻辭，概不究論" (高島 PDF 24).
  劉 (p.20) and 王 (p.5) describe 納甲 as having grown out of the 爻辭 method and dropped it.
- Each hexagram has: 卦辭, 彖 and 象 with commentary; "以此卦擬人事" / "擬國家" essays; and for each line its 爻辭, 象傳,
  commentary, **【占】** — one-sentence answers by topic (問時運, 營商, 功名, 家宅, 婚姻, 疾病, 六甲 (the sex of an unborn
  child), 行人, 失物, 訟事, 戰征) — and **【占例】**, the dated casts "筮得X之Y", "爻辭曰", "斷曰", often with the outcome (高島 PDF
  35–451). About 29 × 7 × 8 ≈ 1,600 topic answers in this volume.

## 2. Casting for a 爻辭 reading

- **The editors' yarrow method** (高島 PDF 8): 49 stalks, three changes per line, 18 per hexagram (`casting.md` §3).
- **高島's own practice: one moving line.** 188 of his 190 casts "得X之Y" differ from their 之卦 in exactly one line (the
  other two are book or translation errors, §8). The 18-change yarrow method gives exactly one moving line only about 36% of
  the time (6 · ¼ · (¾)⁵), so 188 / 190 means a one-line procedure — the Japanese 略筮 / 中筮 practice of casting a trigram, a
  trigram and a line. **Inference**: the book never names it; the preface says only that he used paper slips for stalks and
  held his breath at the moment of dividing ("至誠無息", "全止息吸呼", 高島 PDF 19).
- Any cast in this skill can be read this way: coins or yarrow (several moving lines possible), or a one-line cast — 李's
  three numbers (`casting.md` §4) or the 梅花 time cast (`../../meihua-yishu/references/casting.md` §4), which match 高島's
  one-line shape.

## 3. Which text to read

| Moving lines | 高島 editors (PDF 8–9) | 朱熹《易學啟蒙》 (as summarised in the extraction; the book is not in the library) |
|---|---|---|
| 0 | the 本卦's text (卦辭) for the topic | the 本卦's 卦辭 |
| 1 | that line's 爻辭 | that line's 爻辭 |
| 2 | 本卦 main, 變卦 as reference | the two moving lines' texts, the upper one main |
| 3 | 本卦 and 變卦 together | both 卦辭 |
| 4 or 5 | 變卦 main, 本卦 as reference | the remaining static lines |
| 6 | the 變卦's text | 用九 / 用六 (乾 / 坤), otherwise the 之卦's 卦辭 |

Default (spec D17): 高島 editors' table, flagged as theirs, with 朱熹's choice named when it would read a different text. With
one moving line both agree, and 高島 himself always read one line.

## 4. How 高島 reads a cast

Every case follows the same steps (高島 PDF 35–451):
1. **The situation** from the 本卦's 卦德 and image.
2. **The moving line's 爻辭** ("爻辭曰：…"), with its 象傳.
3. **Its images applied to the question**: 乾 初九 "潛龍勿用" → wait; the line's change gives the 之卦 — "此爻變則為姤，姤以女壯"
   → use a woman's help in small matters (PDF 37).
4. **互卦** (28 mentions): "九三變而互卦見離之日 … 本年必旱" (PDF 42).
5. **內卦 / 外卦** as the two parties, or home and abroad; **二五相應** as ruler and minister; the line's 承乘比應 (its relation to
   the lines next to it and to its partner line).
6. **The 【占】 sentence** for the topic as a ready verdict for that line.
7. **The outcome** recorded later ("後果如此占").

## 5. Timing devices

| Device | Rule | 高島's examples |
|---|---|---|
| One line per year | the situation moves up one line a year | "今年之氣運未亨，至明年，爻進九二" (PDF 38); "自二爻進之四爻，氣運一變，三年後必可升進" (PDF 265) |
| 十二消息 (辟) 卦 months | 復 子 (11th month), 臨 丑, 泰 寅, 大壯 卯, 夬 辰, 乾 巳, 姤 午, 遯 未, 否 申, 觀 酉, 剝 戌, 坤 亥 | "乾者純陽，四月之卦也，和議之成，其在明年四月乎" (PDF 40); 剝 = 九月; 臨 = 二月 (PDF 300, counted by the 周正, where 乾 = 四月 is 夏正) and "至于八月有凶" |
| Numbers in the text | 三歲, 十年 … taken literally | "三年後" (PDF 265) |

These belong to the 爻辭 reading only (spec §16 rule 18); the 納甲 應期 is in `timing.md`.

## 6. Doing it in this skill

1. Cast or take the cast (`casting.md`); name the 本卦, the moving lines and the 之卦.
2. Choose the text by §3.
3. Get the texts: `cn liuyao` prints a `zhouyi` panel with the 本卦's and 變卦's 卦辭, the 爻辭 of every moving line, and which of
   them §3's table reads (`zhouyi.read`). Without a 六爻 chart, `cn meihua --hexagram 乾 --moving 1` prints the 本卦's 卦辭
   (`benGua.text`) and one line's 爻辭 (`movingLine.text`), one moving line per call; the 卦辭 in brief are in
   `../../meihua-yishu/references/hexagrams.md` §2, the line labels (初九 … 上六, 用九, 用六) in §3.
4. 互卦: lines 2–4 and 3–5 of the 本卦 (`../../meihua-yishu/references/casting.md` §3).
5. Read the images against the question (§4); add 高島's timing only if asked when (§5).
6. Say it is a 周易 text reading, not the 納甲 judgement.

## 7. Beside the 納甲 chart

- **李's 梅爻合斷** (chunks 4–7, 37–49): cast by 梅花 numbers, judge with the 納甲 chart, and quote the 爻辭 beside it — e.g. 姤
  "包有魚 … 起凶" in his company-manager case (chunk 47); he also draws the 互, 錯 and 綜卦 of both hexagrams.
- **正宗** (辨互卦, in 辟諸書之謬): yarrow casting was read by 體 / 用 (the 世's trigram against the 應's), 互卦 and 爻辭 — 否: inner
  坤 體, outer 乾 用, "體去生用不吉"; 互 艮 and 巽 — while the coin method (鬼谷子's 以錢代蓍) reads 六親 生克; "耆演、錢卜斷法不同",
  and using the 互 / 爻辭 reading on a coin cast "則不驗". 增刪 (千金賦 "德入卦") likewise judges by branches only, never by stems
  or 爻辭.
- Default: the 納甲 chart gives the verdict and the timing; the 爻辭 is a second voice in its own terms. When the two disagree
  (a lucky 爻辭 on a chart whose 用神 is broken), say so plainly; do not average them.

## 8. 高島's cases

190 casts, mostly "占氣運" for a person, a company or the state, many cast at 冬至 for the coming year (明治 N = 1867 + N).
Selected cases with stated outcomes (PDF page; the line is computed from the pair):

| PDF | Question (abridged) | Cast | Line | Outcome as the book gives it |
|---|---|---|---|---|
| 59 | 明治 19 (1886), a friend's fortune | 坤之謙 | 六三 | given editing work for a bureau for five years, very hard work |
| 61 | 明治 12 (1879), 五代友厚's trade this year | 坤之豫 | 六四 | traded only a little against the omen; still made a loss |
| 62 | 明治 22 (1889), a dignitary's fortune | 坤之比 | 六五 | attacked and killed by an assassin on the day the constitution was promulgated |
| 65 | 冬至 明治 17 (1884), next year's harvest | 坤之剝 | 上六 | floods, a cool summer, 70% of a normal harvest |
| 78 | 明治 18 (1885), an official's plan | 屯之既濟 | 六三 | ignored the omen, resigned; in office again in 明治 25, nine years on |
| 90 | a relative's dissolute brother put in 高島's care | 蒙之損 | 初六 | after a year he repented |
| 109 | 明治 27 (1894), war with 清 | 需之節 | 九三 | read on to 上六 "有不速之客三人來，敬之終吉": three powers' ministers came to mediate |
| 116 | 明治 22 (1889), a friend's wife with stomach cancer: life or death | 需之小畜 | 上六 | "後不日果歿" |
| 124 | a dismissed official wants to plead his case | 訟之否 | 九二 | appointed 伊豆島司 soon after |
| 137 | 明治 25 (1892), the fifth Diet | 師之坤 | 九二 | the Diet was suspended, then dissolved: "王三錫命" |
| 142 | 明治 18 (1885), who goes as envoy to 清 | 師之坎 | 六五 | 伊藤 was sent |
| 144 | a gravely ill veteran of the Restoration: will he get his honour | 師之蒙 | 上六 | made a baron six days later |
| 152 | a joint venture with a friend | 比之蹇 | 六三 | "比之匪人"; the partner was later convicted of a grave crime |
| 167 | 明治 5 (1872), a dignitary's fortune | 小畜之中孚 | 九三 (book: 六四) | slightly wounded by assailants at 赤坂 |
| 177 | a burglary at a dignitary's house: will the thief be caught | 履之無妄 | 九二 | caught five months later |
| 228 | a former minister gravely ill | 同人之離 | 九五 | slowly recovered |
| 239 | 浅野侯爵's grave illness | 大有之睽 | 九三 | recovered quickly |
| 248 | a prefectural ranch with American cattle | 謙之明夷 | 初六 | "卑以自牧": worked beside the farm and succeeded |
| 254 | 明治 10 (1877), the nation's year | 謙之蹇 | 六五 | the 西南 rebellion that year |
| 269 | a maidservant of about forty, given up by the doctors | 豫之萃 | 六五 | recovered; alive in 明治 32 |
| 309 | a bond sale for a foreign firm | 臨之節 | 六五 | a 40-million-yen contract reported the next day |
| 324 | 明治 7 (1874), a dignitary's mission to 清 | 觀之否 | 六四 | completed the mission with honour |
| 341 | 明治 32 (1899), a first birth overdue | 噬嗑之震 | 上九 | long labour; delivered as the doctor prepared to operate |
| 373 | buying a carriage horse | 復之坤 | 初九 | a gentle horse, well suited to the carriage |
| 390 | 明治 15 (1882), whether his brother should have an operation | 無妄之噬嗑 | 九五 | the book: no operation, recovered in three weeks (policy: the skill never uses a cast for a treatment decision; 劉 p.93–94 warns against exactly this) |
| 433 | two rival companies | 大過之井 | 九四 | "甲興乙仆" |
| 447 | 明治 30 (1897), relations with Korea | 坎之困 | 六四 | the king took refuge in the Russian legation (the book's claim) |

**Flags** (the book's label or 之卦 name disagrees with the pair): PDF 139 師之升 quotes 六三's text under "六二" (the case says
"今得三爻"); PDF 140 師之萃 quotes 六四, which gives 解; PDF 167 小畜之中孚 quotes 六四, which gives 乾 (中孚 is 九三, right at PDF
165); PDF 195 泰之大壯 labels 九二, quotes 九三, while 泰之大壯 is 六四; PDF 240 大有之家人 quotes 九四, which gives 大畜; PDF 379
困之大過 quotes 九二, which gives 萃 (大過 is 六三); PDF 432 大過之困 labels 九二 for 九三. The 1997 editors flag "個別不妥提法" in
the political cases (中日甲午戰爭 and others); they are reported as the book's claims.

## 9. The same step in 梅花易數

梅花 always produces one moving line and reads it like 高島: 梅 卷二 puts the **爻辭 first** for an image (後天) cast, then 體用,
then 克應 (`../../meihua-yishu/references/judgement.md` §1, §12). Each 高島 case is a 梅花-shaped cast (本卦 + one moving line →
體, 用, 互, 變), so his readings show the 爻辭 step on real questions with outcomes; his 體用 is never used, so a 梅花 verdict on
the same cast may differ. The 梅花 cases with their 爻辭: `../../meihua-yishu/references/examples.md` §2.

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| 正宗 | 王洪緒《卜筮正宗》: 辨互卦 (辟諸書之謬) | `.cache/text-cn/liuyao/quanxue-卜筮正宗.txt` (original `~/Desktop/newBooks/quanxue-卜筮正宗.txt`) |
| 增刪 | 野鶴老人《增刪卜易》: 卷二 千金賦34 ("德入卦無謀不遂") | `.cache/text-cn/liuyao/wikisource-增刪卜易.txt` (original `~/Desktop/newBooks/wikisource/wikisource-增刪卜易.txt`) |
| 高島 | 高島吞象《高島易斷》上冊 (北京圖書館出版社 1997; 王治本 translation 1901): 出版說明 and 小傳 PDF 6–7; 〈占斷方法〉 PDF 8–9; preface PDF 19, 24; commentary and 【占例】 PDF 35–451 (cases cited by page in §8) (PDF pages) | `.cache/text-cn/liuyao/682330441-高岛易断易经活解活断800例-上.ocr.txt` (original `~/Desktop/newBooks/六爻/682330441-高岛易断易经活解活断800例-上.pdf`) |
| 李 | 李鵬《六爻快速推斷法》函授教程: 梅爻合斷 chunks 4–7; 互/錯/綜 and 爻辭 beside the chart chunks 37–49 | `.cache/text-cn/liuyao/549851990-六爻快速推断法-函授教程.txt` (original `~/Desktop/newBooks/六爻/549851990-六爻快速推断法-函授教程.doc`) |
| 劉 | 劉大鈞《納甲筮法》: 納甲 and the 爻辭 method p.20; the warning on treatment p.93–94 (printed pages) | `.cache/text-cn/liuyao/667006961-刘大钧-纳甲筮法.ocr.txt` (original `~/Desktop/newBooks/六爻/667006961-刘大钧-纳甲筮法.pdf`) |
| 王 | 王虎應《六爻預測自修寶典》: history of the method p.5 (PDF page) | `.cache/text-cn/liuyao/522854944-六爻預測自修寶典.txt` (original `~/Desktop/newBooks/六爻/522854944-六爻預測自修寶典.pdf`) |
