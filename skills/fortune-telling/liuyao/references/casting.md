# Casting a 六爻 hexagram and fixing the moment

**Use this file when** you cast a hexagram for a question (three coins, yarrow, numbers, the 梅花 time cast, an image),
record a cast the person made themselves, take a hexagram given in a book case, or decide which moment, month and day
the chart uses. Setting up the 納甲 chart from the cast is in `chart.md`; the command lines are in §10.

Contents: §1 what a cast needs · §2 three coins · §3 yarrow (大衍) · §4 numbers (李) · §5 the 梅花 time cast and image
casts (梅起爻斷) · §6 a given hexagram · §7 who casts, and how · §8 the moment: 月建, 日辰, 子時, year and hour · §9 the
question · §10 commands · §11 choices and defaults · Sources

Citations: **增刪** 野鶴老人《增刪卜易》 (卷 / 章) · **正宗** 王洪緒《卜筮正宗》 (web 章 / section) · **劉** 劉大鈞《納甲筮法》
(printed page) · **王** 王虎應《六爻預測自修寶典》 (PDF page) · **易谷** 易谷《六爻》講義
(PDF page) · **李** 李鵬《六爻快速推斷法》 (chunk) · **高島** 高島吞象《高島易斷》上冊 (PDF page).

## 1. What a cast needs

| Item | Why | Source |
|---|---|---|
| Six line values, bottom up: 6 老陰 (moving), 7 少陽, 8 少陰, 9 老陽 (moving) | the 本卦 and, from the moving lines, the 變卦 | 劉 p.20–21; 王 p.9–10 |
| 月建: the month branch, by the solar 節 | strength of every line (旺相休囚, 月破) | 王 p.22; 劉 p.29–32 |
| 日辰: the day pillar (stem + branch) | strength (生克, 暗動, 日破), 六神 (stem), 旬空 (pillar) | 劉 p.15, 32–37; 王 p.12, 23–25 |
| The question, and whose matter it is | the 用神 (`yongshen.md`) | 劉 p.17–19; 王 p.15 |
| Year and hour pillars (optional) | 太歲 / 歲破 (rare); the hour for number casts and same-day timing | 劉 p.30; 易谷 p.27, 37–38 |

Classical cases give only pillars ("申月癸卯日"), so a cast may be set up from **explicit pillars** with no clock time
(劉's cases throughout; 王's cases give 月 + 日 only): `--month-branch 申 --day-pillar 癸卯`.

## 2. Three coins (all the 納甲 books)

**Procedure** (劉 p.20; 王 p.9–10; 易谷 p.37–38): shake three coins in closed hands, throw six times, record each throw as a
line **from the bottom up**. The character side is 面 / 字; the plain side is 背 / 花. Count the plain sides:

| Plain sides (背 / 花) | Line | Value | Mark | 正宗 05 | 劉 p.20 | 王 p.9 | 易谷 p.38 |
|---|---|---|---|---|---|---|---|
| 0 (three characters) | 老陰, moving yin | 6 | `X` 交 | 三字 交 | 三面 老陰 | 三字 老陰 | 三字 太陰 |
| 1 | 少陽 | 7 | `′` 單 | 一背 單 | 一背 少陽 | 一背兩字 少陽 | 兩字 少陽 |
| 2 | 少陰 | 8 | `〞` 拆 | 二背 拆 | 兩背 少陰 | 兩背一字 少陰 | 兩花 少陰 |
| 3 (three plain) | 老陽, moving yang | 9 | `○` 重 | 三背 重 | 三背 老陽 | 三背 老陽 | 三花 太陽 |

正宗 (05 以錢代蓍法): "兩背由來拆，雙眉本是單，渾眉交定位，總背是重安"; inner trigram first, then a second short prayer for
the outer three. 增刪 (subpage 2 占卦法) the same: "一個背，兩個字，稱作「單」". 增刪 prints the lines ⚊ ⚋ ○ ㄨ.

- 老陽 changes to yin, 老陰 to yang; the result is the 變卦 (劉 p.20–21). 《易冒》's terms: 老陰 → 少陽 is 變 ("六變為七"),
  老陽 → 少陰 is 化 ("九化為八"); later books say 動 / 變 for both (劉 p.21). 增刪 (題頭總注) tested the old distinction (變 =
  "消亡而後長出", 化 = "生成而後敗") and dropped it: "各章所言變卽是化，化卽是變"; likewise 交 (future) v 重 (past) "間有驗者 …
  偶然之合" (千金賦).
- Probabilities: 6 and 9 one in eight each, 7 and 8 three in eight each. On average 1.5 moving lines; a static cast
  (no moving line) about one in six.
- **王's worked throw** (p.9–10), listed from the sixth throw down: 兩背一字, 三背, 三字, 一背兩字, 兩背一字, 一背兩字 → bottom up
  7 8 7 6 9 8 → 既濟 (坎 over 離) with lines 4 and 5 moving → 豐. As `--lines`: `787698`.
- 劉 prefers 漢 五銖 coins (p.20); 易谷 genuine old coins on a large wooden table (p.38); 王 says any coins do, and tested
  Japanese coins (p.48 weather case). None of the books makes the coin type decide anything.
- When the engine throws (`--coins`), it draws three fair coins six times; `--seed` makes the draw repeatable. Say that
  the engine made the throw.

## 3. Yarrow (大衍, 49 stalks) — 高島 PDF 8

正宗 (辨互卦): a yarrow cast is read by 體 / 用, 互卦 and 爻辭; the coin cast by 納甲 生克 — "耆演、錢卜斷法不同"; mixing them "不驗".
The engine still builds a 納甲 chart from a yarrow cast; say which reading is given (`zhouyi-reading.md`).

The 高島 editors' 〈占斷方法〉: take 49 stalks (or sticks, or 49 playing cards); divide in two; take one out; remove by fours;
the remainder with the one taken out comes to 5 or 9 on the first change, 4 or 8 on the second and third. 4 or 5 = 奇,
8 or 9 = 偶. Three changes make one line: **one 奇 → 少陽 (7); two 奇 → 少陰 (8); three 奇 → 老陽 (9); three 偶 → 老陰 (6)**.
Eighteen changes make the hexagram (十有八變而成卦), bottom up.

- Probabilities of the real division (standard, not printed in the book): **6: 1/16, 7: 5/16, 8: 7/16, 9: 3/16** — fewer
  moving lines than coins, and a moving yang three times as likely as a moving yin.
- 高島 himself almost certainly did not cast this way: all but two of his 190 recorded casts have exactly one moving line
  (`zhouyi-reading.md` §2). The procedure is the editors'.
- A yarrow cast feeds the 納甲 chart unchanged: record the six values and use `--lines`, or let the engine divide the stalks
  (`--yarrow`, repeatable with `--seed`).

## 4. Numbers (李 chunk 6)

李 prefers number and image casts ("梅起爻斷": cast as in 梅花易數, judge with the 納甲 chart) and claims more than 3,000 of
them (李 chunks 5–7).

- **Three numbers** from the asker: the first gives the **upper** trigram, the second the **lower** trigram, by the 先天
  numbers 乾 1 兌 2 離 3 震 4 巽 5 坎 6 艮 7 坤 8, each **mod 8** (0 → 8 = 坤); **the sum of all three, mod 6** (0 → 6), is the
  moving line. Example: 3, 8, 6 → 離 over 坤 = 晉; 3 + 8 + 6 = 17, 17 mod 6 = 5 → line 5 moves.
- **Page numbers**: open a book three times at random and take the last digit of each page: 123, 231, 242 → 3 = 離 above,
  1 = 乾 below, 3 + 1 + 2 = 6 → 火天大有, line 6 moves.
- Always exactly **one moving line**, which 李 counts as an advantage ("信息比較固定").
- The 先天 numbers and the mod-8 / mod-6 reductions are those of 梅花易數 (`../../meihua-yishu/references/casting.md` §1–§2).

## 5. The 梅花 time cast and image casts (梅起爻斷)

- **Time cast.** The 梅花 年月日時 numbers (lunar year branch + month + day → upper; + 時辰 → lower; the total mod 6 → the
  moving line) give a hexagram with one moving line, which can be set up as a 納甲 chart unchanged (spec §2.3;
  `../../meihua-yishu/references/casting.md` §4). 李 does not use it himself ("時間起卦太慢", chunk 6) but does not forbid it.
  The 六爻 strength still comes from the solar 月建 and the day pillar, not from the lunar numbers.
- **Image cast** (李 chunk 6, = 梅花 後天): the trigram of what is seen above, the trigram of its motion or direction
  below, the moving line from an outer number (three people entering → 3; seeing 酉 = 10 → 10 mod 6 = 4; the minute on the
  clock). Use the 梅花 object and direction tables (`../../meihua-yishu/references/casting.md` §9,
  `../../meihua-yishu/references/trigrams.md`). Example (李): a middle-aged woman walks past — woman 離 above, walking 震 below.
- A cast made by 梅花 rules is a 梅花 cast too; if both readings are given, keep them apart (`../../meihua-yishu/GUIDE.md`).

## 6. A given hexagram

From a book case, from another method's cast, or from a person who cast elsewhere: name the 本卦 and the moving lines
(`--hexagram 師 --moving 1,2,3`), plus the moment or the pillars. Check the person's lines against the names: a mismatch
(for example 師之萃 with one line, 高島 PDF 140) means one of them is wrong; ask.

## 7. Who casts, and how

- Either the asker or the diviner may throw; no ritual is needed, but the question must be meant (王 p.9). 易谷 (p.38)
  recommends a quiet private room, washed hands, optional incense; 高島's preface stresses sincerity and holding the breath
  at the moment of dividing (高島 PDF 19).
- **Remote asking.** 王 casts for people on the telephone (p.60, 82: "我搖") and for students' questions in class (p.51);
  the diviner may throw for an absent asker. Use the moment the question is put to the diviner.
- **One question, one cast.** **Recasting** divides the books (spec D16): 劉 rejects it with 蒙's 卦辭 "初筮告，再三瀆"
  (p.157–158); a later cast on the same matter shows only a change, and for a chronic illness the first cast stays the basis.
  正宗 agrees (卦有驗不驗論: "一事而今日占之，明日又占之，或一人連占四五卦，是再三瀆則不告，不驗也") and mocks 李文輝's "秘法" of casting
  until the 用神 holds the 世 (辟增刪卜易之謬). **增刪** makes recasting a method (多占之法): when the 用神 is 空 or missing, many lines
  move, or the verdict is doubtful, the asker casts again — the same day or the next — and the casts are read together ("合而
  決之"; 旬空章, 飛伏神章, 獨發章, 兩現章, 應期總注 "倘遇卦之不明，再占是一法"); a cast that repeats is taken as confirmed (大有 → 大壯
  four times before a journey, 千金賦). 李 allows it freely ("凡遇卦有恍惚 … 皆可再三占，多占無不益", chunk 6). Default: do not recast
  because an answer is unwelcome; a new cast on the same matter later is a separate chart, read as the situation now; if the
  person casts again as 增刪 does, show both charts and read them together, saying so.
- **One matter per cast, from the one who asks** (增刪 千金賦 "占勿二念", "我事不可命人"; 正宗 卦有驗不驗論): a mind holding two
  questions gets an answer to the wrong one (隨 → 否 and 蹇, 辰月乙丑日: the wealth cast answered the father-in-law's illness);
  a proxy should be told the relation; casting is allowed at any hour and on 子 days ("筮必誠心，子日不忌"). The cast may answer a
  graver unasked matter ("占此應彼", "占遠應近").
- **Mis-written casts.** 李 reads a wrongly written hexagram as it stands ("錯卦錯斷", chunks 4–5; 恆→豐, chunk 72). Default:
  correct a recording error when the person notices it before the reading.

## 8. The moment: 月建, 日辰, 子時, year and hour

- **月建 = the month branch by the solar 節**, not the lunar month: 立春 寅 … 小寒 丑 (正宗 17 月破定例: "立春正月節建寅破申 …
  小寒臘月節建丑破未"), "**一交節令後就成了下一個月，一分鐘也不能含糊**" (王 p.22). A cast on a 節 day before the exact moment belongs to the previous month (王 p.38's 2004-05-05 case
  falls on 立夏; its 巳 month needs a time after the 節). 王's shortcut (p.22): Western month ≈ branch (January 丑,
  February 寅 …) — only away from the 節 dates.
- **日辰 = the day pillar.** Its stem sets the 六神, its 旬 the 旬空, its branch the day's 生克 and 沖.
- **子時 (23:00–24:00).** The books do not say whether the day changes at 23:00 or at midnight (spec D18). Default: the
  八字 setting of the calendar engine (子初換日, 23:00), shown in the output; say when a cast falls in that hour, because
  the day stem (六神), the 旬空 and the day branch all change.
- **Time zone and clock.** Use the local civil time of the place where the question is asked, in that zone. The month by
  節 changes at the same instant everywhere; the day changes at local midnight (or 23:00).
- **Year (太歲 / 歲君).** Weaker than day and month and rarely used (劉 p.30): a line clashing the year branch = 歲破, a line
  combining with it = support. 易谷 (p.27) ignores year and hour for strength; 李 uses the 太歲 often. Years still serve as
  應期 for far matters (`timing.md`).
- **Hour.** Only for timing within the day (王 p.39 "近則以日時"; 劉 p.73 渙: "within the day 巳 or 酉 時") and for 李's casts.

## 9. The question

- **One concrete question per cast**, with its time frame ("will the contract be signed this month?"). The question
  selects the 用神 (`yongshen.md` §2).
- **Whose matter.** The asker's own matter → the 世 or the asker's 六親 for the thing; someone else's → that person's 六親
  (parents 父母, spouse 財 / 官, child 子孫 …) or the 應 for an unrelated person (`yongshen.md` §3). Record who asks: a
  wife asking about her husband uses 官鬼; a husband asking about his wife 妻財.
- **Near or far.** Decide whether the answer is wanted in days or in months and years; it decides how timing branches are
  read (`timing.md` §1).

## 10. Commands

`cn liuyao` (the Chinese engine's `cn liuyao`; `cn liuyao --help` lists every flag and topic key). One cast per call; the
JSON and text show both hexagrams, every line's 納甲, 六親, 六神, 旬空, the 月/日 effects, the moving-line relations, 伏神,
卦身 and the whole-hexagram patterns (`chart.md`, `strength.md`, `moving-lines.md`, `patterns.md`).

```
cn liuyao --lines 787698 --date 2026-11-28 --time 15:10 --tz Asia/Taipei      # six values 6/7/8/9, bottom line first
cn liuyao --coins --seed 7 --date 2026-11-28 --time 15:10 --tz Asia/Taipei    # the engine throws three coins six times
cn liuyao --hexagram 師 --moving 1,2,3 --date 2026-11-28 --time 15:10 --tz Asia/Taipei   # a given hexagram and moving lines
cn liuyao --numbers 3,8,6 --date 2026-11-28 --time 15:10 --tz Asia/Taipei     # 李's three-number cast (one moving line)
cn liuyao --time-cast --date 2026-11-28 --time 15:10 --tz Asia/Taipei         # the 梅花 年月日時 cast, judged by 納甲
cn liuyao --yarrow --seed 7 --date 2026-11-28 --time 15:10 --tz Asia/Taipei   # the engine simulates the 49-stalk division
cn liuyao --hexagram 謙 --moving 4 --month-branch 卯 --day-pillar 丁亥            # a book case given only by its pillars
cn liuyao --lines 787698 --topic money                                        # mark the 用神 and its 原/忌/仇 (now if no --date)
cn liuyao --lines 787698 --yongshen 父母                                      # choose the 用神's 六親 directly
cn liuyao --lines 787698 --text                                               # the printed-layout text form instead of JSON
```

The moment defaults to now. A yarrow cast or a cast the person made is entered with `--lines`; `--yarrow` lets the engine
divide 49 stalks itself. A book case dated only by pillars takes `--month-branch` and `--day-pillar` (with `--year-pillar`
and `--hour` if given) instead of the moment. Options named after the book disagreements (`../GUIDE.md` §5–§6) change only
what the output marks, never the cast.

## 11. Choices and defaults

| Item | Default | Alternatives |
|---|---|---|
| Cast | three coins (all 納甲 books) | yarrow (高島 editors), numbers or 梅花 time / image (李) |
| Coin key | count the plain sides: 0 → 6, 1 → 7, 2 → 8, 3 → 9 | — (all books agree, both classics included) |
| Recast | no automatic recast; the first cast stands (劉, 正宗) | 增刪: recast when unclear and read the casts together; 李: freely |
| Month | by the exact 節 moment | — (王 p.22) |
| 子時 day | the engine's 八字 setting (23:00), shown | midnight |
| Year, hour | not used for strength | 太歲 / 歲破 as a minor factor (劉 p.30; 李) |
| Mis-recorded cast | correct it before reading | 李: read it as it stands |

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| 增刪 | 野鶴老人《增刪卜易》, cited by 卷 / 章: subpage 2 占卦法; 卷一 旬空章26, 題頭總注 and 應期總注 (又26); 卷二 飛伏神章28, 獨發章31, 兩現章32, 千金賦34 (占勿二念, 我事不可命人, 筮必誠心, 占此應彼, 交重) | `.cache/text-cn/liuyao/wikisource-增刪卜易.txt` (original `~/Desktop/newBooks/wikisource/wikisource-增刪卜易.txt`) |
| 正宗 | 王洪緒《卜筮正宗》, cited by web 章 / section: 05 以錢代蓍法; 17 月破定例; 卦有驗不驗論 (十八論); 辟增刪卜易之謬, 辨互卦 (辟諸書之謬) | `.cache/text-cn/liuyao/quanxue-卜筮正宗.txt` (original `~/Desktop/newBooks/quanxue-卜筮正宗.txt`) |
| 劉 | 劉大鈞《納甲筮法》: casting and marks p.20–21; 易冒's 變/化 p.21; 歲君 p.30; recasting p.157–158; 渙 timing case p.73 (printed pages) | `.cache/text-cn/liuyao/667006961-刘大钧-纳甲筮法.ocr.txt` (original `~/Desktop/newBooks/六爻/667006961-刘大钧-纳甲筮法.pdf`) |
| 王 | 王虎應《六爻預測自修寶典》: casting p.9–10 with the 既濟→豐 throw; 月建 by 節 p.22; remote and class casts p.48, 51, 60, 82; 應期 scale p.39 (PDF pages) | `.cache/text-cn/liuyao/522854944-六爻預測自修寶典.txt` (original `~/Desktop/newBooks/六爻/522854944-六爻預測自修寶典.pdf`) |
| 易谷 | 易谷《六爻》講義: 四值 and casting p.37–38; year and hour ignored p.27 (PDF pages) | `.cache/text-cn/liuyao/742438446-六爻.txt` (original `~/Desktop/newBooks/六爻/742438446-六爻.pdf`) |
| 李 | 李鵬《六爻快速推斷法》函授教程: 梅起爻斷, number, page-number and image casts, recasting, chunks 4–7; 錯卦錯斷 chunks 4–5, 72 | `.cache/text-cn/liuyao/549851990-六爻快速推断法-函授教程.txt` (original `~/Desktop/newBooks/六爻/549851990-六爻快速推断法-函授教程.doc`) |
| 高島 | 高島吞象《高島易斷》上冊: editors' 〈占斷方法〉 (yarrow) PDF 8; preface PDF 19; case PDF 140 (PDF pages) | `.cache/text-cn/liuyao/682330441-高岛易断易经活解活断800例-上.ocr.txt` (original `~/Desktop/newBooks/六爻/682330441-高岛易断易经活解活断800例-上.pdf`) |
| 梅 | 梅花易數 casting rules reused for §4–§5 (via `../../meihua-yishu/references/casting.md`) | `.cache/text-cn/meihua/wikisource-梅花易數.txt` |
