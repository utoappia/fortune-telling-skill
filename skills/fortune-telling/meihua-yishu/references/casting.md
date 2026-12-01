# 梅花易數 casting (起卦): every method, its numbers and its variants

**Use this file when** you need to turn a question into a hexagram: from the moment it was asked (年月日時), from a
number or count the person gives, from knocks, calls or sounds, from written or spoken characters, from a length, from
the trigram of a person, animal or object seen and the direction it is in (後天 端法), or from a date plus a surname. It
gives the book's exact arithmetic, the reductions, the 本 / 互 / 變 derivation and the 體 / 用 assignment, every
variant the text leaves open (with the default this skill uses), and each worked cast as a table row. Judging the cast
is in `judgement.md`; the trigram lists (which trigram a thing, colour or direction belongs to) are in `trigrams.md`;
the full worked cases are in `examples.md`.

Contents: §1 conventions · §2 reductions (mod 8, mod 6) · §3 本 / 變 / 互 and 體 / 用 · §4 time cast (年月日時) ·
§5 counts and sounds · §6 characters (字占) · §7 lengths · §8 date + surname (起卦加數例) · §9 後天 端法 (image +
direction) · §10 which cast to use; restrictions · §11 先天 vs 後天 · §12 choices the book leaves open.

Source: 《梅花易數》 (題 邵雍), zh.wikisource text of 卷一–三, cited as 梅 卷N 〈section〉. 卷四–五 of the five-卷
editions are not in the library (they hold mostly 測字 and miscellaneous tables, no casting rule).

## 1. Conventions

- **Trigram numbers (先天 order)**: 乾 1, 兌 2, 離 3, 震 4, 巽 5, 坎 6, 艮 7, 坤 8 (梅 卷一〈周易卦數〉; 附錄 "此先天橫圖八卦之定數也").
  They are used for **every** cast, 先天 and 後天 alike. The book names and rejects the 洛書 numbers (坎1 坤2 震3 巽4 中5
  乾6 兌7 艮8 離9) that "今人" use for 後天 casts: the 先天 order is the one born from 太極 → 兩儀 → 四象 → 八卦 (梅 卷二
  〈先天後天論〉; 卷三〈觀梅數訣序〉).
- **Directions** are the 後天 (文王) layout: 離 S, 坎 N, 震 E, 兌 W, 巽 SE, 乾 NW, 艮 NE, 坤 SW (附錄; 卷一〈八卦方位圖〉
  "離南坎北，震東兌西，人則介乎其中"; 卷二〈複明方卦之應〉).
- **Lines** count bottom-up: line 1 = 初, line 6 = 上. The **lower trigram** (下卦, 內卦) is lines 1–3, the **upper
  trigram** (上卦, 外卦) lines 4–6. A trigram is written below as three bits, bottom first (1 = yang): 乾 111, 兌 110,
  離 101, 震 100, 巽 011, 坎 010, 艮 001, 坤 000 (梅 卷一〈八卦象例〉: 乾三連，坤六斷，震仰盂，艮覆碗，離中虛，坎中滿，兌上缺，巽下斷).
- **Hexagram names**: upper image + lower image + name, e.g. 澤火革 = 兌 over 離 (the book's own usage: 觀梅 "澤火革",
  牡丹 "天風姤"). The 64 are in `hexagrams.md`.
- **Branch numbers**: 子 1, 丑 2, 寅 3, 卯 4, 辰 5, 巳 6, 午 7, 未 8, 申 9, 酉 10, 戌 11, 亥 12 (for the year and the 時辰).
  **Stem numbers**: 甲 1 … 癸 10 (附錄 "十幹則以甲起一數"; no worked example uses them).
- **時辰** (hour number H): 子 = 23:00–01:00 → 1, 丑 01–03 → 2, 寅 03–05 → 3, 卯 05–07 → 4, 辰 07–09 → 5, 巳 09–11 → 6,
  午 11–13 → 7, 未 13–15 → 8, 申 15–17 → 9, 酉 17–19 → 10, 戌 19–21 → 11, 亥 21–23 → 12.

## 2. Reductions

| Rule | Book | Formula |
|---|---|---|
| Trigram from a number | 梅 卷一〈卦以八除〉: "過八數即以八數遞除 … 以餘數作卦。如得八數整，即坤卦，更不必除也" | `trigram(n) = n mod 8`, remainder 0 → 8 (坤); n ≤ 8 is used as it is |
| Moving line from a number | 梅 卷一〈爻以六除〉: "以重卦總數除六，以餘數作動爻。如不滿六，止用此數為動爻" | `line(n) = n mod 6`, remainder 0 → 6 (上爻) |
| The hour goes into the line | 〈爻以六除〉 ends "取爻當以時加之"; 卷二〈先天後天論〉 "後天起卦定爻必加時而後可" | add H to the line total (except 字占 and 丈尺, §6–7) |

- **Remainder 0 for the line.** The book says only "除盡 … 以餘數作動爻". By analogy with the 坤 rule and by universal
  practice, 0 → line 6. None of the book's casts lands on 0.
- **Exactly one moving line.** It flips: yang → yin, yin → yang (〈爻以六除〉 "是陽爻則變陰爻，陰爻則變陽爻").

## 3. Deriving 本卦, 變卦, 互卦 and 體 / 用

1. **本卦** = upper trigram over lower trigram.
2. **變卦** (之卦, 附錄 "變者之卦也") = the 本卦 with the moving line flipped. Only the trigram holding the moving line
   changes.
3. **互卦** (梅 卷一〈互卦起例〉): drop lines 1 and 6; lines 2–4 = lower 互, lines 3–5 = upper 互. It is always taken from
   the 本卦 (the moving line does not affect it).
   - "互卦只用八卦，不必取六十四卦名": judge the two 互 trigrams, not a 互 hexagram. A display may name it.
   - **"乾坤無互，互其變卦"**: for 乾為天 and 坤為地 (whose 互 would repeat the hexagram) take the 互 from the 變卦. The book
     names only 乾 and 坤; apply it to those two only (既濟 / 未濟 also map into each other but are not named).
   - **體之互 / 用之互** (梅 卷三〈體用互變之訣〉): if 體 is the upper trigram, the upper 互 (lines 3–5) is 體's 互 and the
     lower 互 is 用's; if 體 is lower, the reverse. "體互最緊，用互次之".
4. **體 and 用** (附錄; 卷二〈體用總訣〉; 卷三〈變卦式八則〉 "動者為用，靜者為體"): the trigram holding the moving line is
   **用** (the matter, the other side); the other trigram is **體** (the asker, the subject). Line 1–3 moving → lower = 用,
   upper = 體; line 4–6 moving → upper = 用, lower = 體.

Worked derivation, 觀梅 (`examples.md` §1): 本 澤火革 = 兌 110 over 離 101 → lines 1–6 = 1 0 1 0 1 1 (bottom first:
離 101, then 兌 110). Line 1 moves → lower 離 101 → 艮 001 → 變 澤山咸. 互: lines 2–4 = 0 1 1 = 巽 (lower 互), lines 3–5 =
1 1 1 = 乾 (upper 互). Line 1 is in the lower trigram, so 離 = 用, 兌 = 體; 體 is upper, so 乾 is 體之互 and 巽 用之互.

## 4. 年月日時起卦 (time cast)

梅 卷一〈年月日時起例〉; 附錄 ("年月日之數為上卦，年月日加時之數為下卦，合年月日時之數，以六除之，餘為動爻").

```
Y = year branch number (子 1 … 亥 12)     M = lunar month (正月 1 … 十二月 12)
D = lunar day (初一 1 … 三十 30)          H = 時辰 number (子 1 … 亥 12)
upper = trigram(Y + M + D)    lower = trigram(Y + M + D + H)    line = line(Y + M + D + H)
```

| Case (梅 卷一) | Y | M | D | H | Y+M+D → upper | + H → lower | line | 本 → 變 | 互 (upper/lower) | 體 / 用 |
|---|---|---|---|---|---|---|---|---|---|---|
| 觀梅占 | 辰 5 | 十二月 12 | 十七 17 | 申 9 | 34 → 2 兌 | 43 → 3 離 | 43 → 1 | 澤火革 → 澤山咸 | 乾 / 巽 | 兌 金 / 離 火 |
| 牡丹占 | 巳 6 | 三月 3 | 十六 16 | 卯 4 | 25 → 1 乾 | 29 → 5 巽 | 29 → 5 | 天風姤 → 火風鼎 | 乾 / 乾 | 巽 木 / 乾 金 |

- **Year = the branch of the lunar year**, not a CE number and not the stem ("子年一數 … 亥年十二數"). 觀梅 is dated
  "辰年十二月十七日", a lunar date, so the year changes at 正月初一, not at 立春. From the engine: the branch of
  `lunar.yearGanzhi` (`cn calendar`), not `pillars.year`. Between 立春 and 春節 (or the reverse) the two differ; say which
  was used.
- **Month and day are lunar** (both cases). A leap month is not discussed in the book (see §12).
- **Hour**: the 時辰 of the moment of asking, by the local clock unless the user asks for solar time (§12).
- Example of today's moment, 2026-11-28 15:10 Asia/Taipei: `cn calendar --date 2026-11-28 --time 15:10 --tz Asia/Taipei`
  gives lunar 丙午年 十月二十, 申時. Y 午 7 + M 10 + D 20 = 37 → 5 巽 (upper); + H 9 = 46 → 6 坎 (lower); 46 → line 4. 本
  風水渙 → 變 天水訟; 互 艮 (upper) / 震 (lower); 體 坎 水 (lower), 用 巽 木. Month 亥 (by 節) = winter → 坎 旺.

## 5. Counts and sounds (物數, 聲音, 扣門, 鳥)

| Input | Rule (book) | Upper | Lower | Line |
|---|---|---|---|---|
| One count N (things counted, knocks, calls, birds) | 梅 卷一〈聲音占例〉 "數得幾數，起作上卦，加時數配作下卦" | trigram(N) | trigram(N + H) | line(N + H) |
| — variant reading | 〈物數占例〉 "以此數起作上卦，以時數配作下卦。即以卦數並時數總除六取動爻"; 附錄 "以所值之時數作下卦，併卦數時數總除取爻" | trigram(N) | trigram(H) | line(N + H) |
| Two counts A then B (knocks, a pause, more knocks) | 卷一〈鄰夜扣門借物占〉: 1 knock, then 5 | trigram(A) | trigram(B) | line(A + B + H) |
| Two numbers the person gives | by analogy with 扣門 (two counts) — the standard modern practice | trigram(A) | trigram(B) | line(A + B + H) |
| One number the person gives | as one count | trigram(N) | trigram(N + H) | line(N + H) |
| Bird calls / birds | 卷一〈鳥占〉: "一隻屬乾，二隻屬兌，三隻屬離"; also the calls, or the birds' direction | count as N | as one count | as one count |
| A sound by its kind | 卷一〈聽聲音占〉: voices and animal cries 兌; wood struck (鼓, 板, 槌) 震; metal (鐘, 磬, 鉦, 鐸) 乾; fire (烈焰, 爆竹) 離; earth (築基, 杵垣, 坡崩, 山裂) 坤 | the sound's trigram | its direction's trigram (§9) | line(num(up) + num(lo) + H) |

| Case | Inputs | Upper | Lower | Line | 本 → 變 | 互 | 體 / 用 |
|---|---|---|---|---|---|---|---|
| 鄰夜扣門借物占 (卷一) | 1 knock, then 5; 酉時 10 | 1 乾 | 5 巽 | 1 + 5 + 10 = 16 → 4 | 天風姤 → 巽為風 | 乾 / 乾 | 巽 / 乾 |

- **Default**: count + hour for the lower trigram (the 〈聲音〉 reading, also the standard one). Name the variant only if
  the person asks; the engine is to offer it as an option.
- **Numbers the user supplies themselves** ("give me two numbers", or a number that came to them) are a count cast. The
  book has no section titled 報數, but its count casts cover it: any number "that can be counted" (〈物數占例〉) and two
  separate counts (扣門). Record which numbers came first.
- A sound's quality colours the reading (〈聽聲音占〉: laughter and good words = joy; weeping, complaints, cursing = not
  good); see `judgement.md` §7.

## 6. Characters (字占)

梅 卷一〈字占〉〈一字占至十一字占〉; 附錄. The person writes characters, a sign is seen, or a sentence is heard (卷一
〈為人占〉: "書寫來意 … 則以其字占之").

| Characters | Upper | Lower | Line | Book |
|---|---|---|---|---|
| 1 (太極) | the strokes "on the left" (陽畫) | the strokes "on the right" (陰畫) | all strokes | "以左為陽畫，右為陰畫 … 「彳」、「丿」，此為左者；「一」、「乙」、「、」此為右者"; 草書 cannot be cast ("混沌不明，不可得卦"), 楷書 only |
| 2 (兩儀) | strokes of the 1st | strokes of the 2nd | sum | 西林寺 |
| 3 (三才) | strokes of the 1st | strokes of the 2nd + 3rd | sum | "以一字為上卦，二字為下卦" |
| 4–10 | tone sum of the first half | tone sum of the second half | sum of both | "四字以上，不必數畫數，只以平仄聲音調之。平聲為一數，上聲為二數，去聲為三數，入聲為四數" |
| 11 to 100 | number of characters in the first half | in the second half | total characters | "十一字以上 … 止用字數" |

- **Odd numbers split "fewer above"**: "少一字為上卦，取天輕清之義，以多一字為下卦，取地重濁之義" — 5 → 2 + 3, 7 → 3 + 4,
  9 → 4 + 5, 11 → 5 + 6 (附錄: "數少者為上卦，數多者為下卦").
- **No hour** in either worked example (今日動靜如何: 8 + 5 = 13 → line 1; 西林寺: 7 + 8 = 15 → 3), and the sections say
  "合二卦總數取爻". Default: no hour. The general "取爻當以時加之" (§2) conflicts; adding the hour is a variant.
- **A heard sentence** (〈為人占〉): one sentence → split it by characters as above; two sentences → the first gives the
  upper trigram, the second the lower; more → use only the first or only the last sentence heard.

| Case (梅 卷一) | Input | Upper | Lower | Line | 本 → 變 | 互 | 體 / 用 |
|---|---|---|---|---|---|---|---|
| 今日動靜如何 | 今 平1 日 入4 動 去3 / 靜 去3 如 平1 何 平1 | 8 坤 | 5 巽 | 13 → 1 | 地風升 → 地天泰 | 震 / 兌 | 坤 / 巽 |
| 西林寺牌額占 | 西 7 strokes, 林 8 | 7 艮 | 8 坤 | 15 → 3 | 山地剝 → 艮為山 | 坤 / 坤 | 艮 / 坤 |
| 西林寺, 林 with its two hooks added | 西 7, 林 10 | 7 艮 | 10 → 2 兌 | 17 → 5 | 山澤損 → 風澤中孚 | 坤 / 震 | 兌 / 艮 |

**Stroke and tone data are the weak point — take them from the user where possible.**
- **Strokes.** The book's counts are 西 7, 林 8 (10 with the hooks), 王 4, 田 6, 韓 21; modern 康熙 / dictionary counts
  are 西 6, 田 5, 韓 17, and with those 田 and 韓 give different hexagrams (§8). Use the count the person makes, or say
  which basis was used. The book's own basis is not stated.
- **Tones.** 今日動靜如何 needs 動 = 去 and 靜 = 去. In 廣韻 / 平水韻 both are 上聲 (全濁上); the book follows the later
  (Ming 官話) shift 全濁上 → 去. With 平水韻 tones the same question gives 7 / 4 / 11 → 山雷頤 → 風雷益. So: classical
  tones with 全濁上 → 去, or the tones the person gives. Modern Mandarin has no 入聲 (日 is 4 in the book, 去 in Mandarin);
  never take Mandarin tones as the book's.
- **One character, left and right.** The text's examples (彳 丿 left; 一 乙 丶 right) can be read as stroke *kinds* or
  as the character's left and right *components* (most later manuals). Cast a single character only from left / right
  counts the person supplies, and say the rule is ambiguous.
- 測字 (character dissection with 六神 brush-stroke rules) was in 卷四, which the library lacks; only the stroke / tone
  casts above are available.

## 7. Lengths (丈尺, 尺寸)

| Kind | Upper | Lower | Line | Ignored | Book |
|---|---|---|---|---|---|
| 丈尺 (long things) | trigram(丈) | trigram(尺) | line(丈 + 尺) — no hour | 寸 | 梅 卷一〈丈尺占〉 |
| 尺寸 (short things) | trigram(尺) | trigram(寸) | line(尺 + 寸 + H) | 分 | 卷一〈尺寸占〉 "合尺寸之數加時取爻" |

No worked example. Traditional units (1 丈 = 10 尺 = 100 寸) are meant; with metric lengths, say the conversion used.

## 8. 起卦加數例: date + surname

梅 卷二〈起卦加數例〉: when several people ask at the same moment (three neighbouring houses begun 寅年十二月初一 午時),
add each one's surname stroke count S to the date sum so their casts differ.

```
upper = trigram(Y + M + D + S)    lower = trigram(Y + M + D + S + H)    line = line(Y + M + D + S + H)
```

| House | S (book) | Y+M+D+S → upper | + 午 7 → lower | line | 本 → 變 | 互 | 體 / 用 | Book's figure |
|---|---|---|---|---|---|---|---|---|
| 王 | 4 | 20 → 4 震 | 27 → 3 離 | 27 → 3 | 雷火豐 → 震為雷 | 兌 / 巽 | 震 / 離 | burns after 22 years |
| 田 | 6 | 22 → 6 坎 | 29 → 5 巽 | 29 → 5 | 水風井 → 地風升 | 離 / 兌 | 巽 / 坎 | falls after 29 years "全卦之成數" |
| 韓 | 21 | 37 → 5 巽 | 44 → 4 震 | 44 → 2 | 風雷益 → 風澤中孚 | 艮 / 坤 | 巽 / 震 | falls after 31 years, in a 申酉 year |

- The date sum is 寅 3 + 12 + 1 = 16.
- **Text error**: the book says of 王 "餘三為初爻"; remainder 3 is line 3 (三爻), which is also the only line that turns
  豐 into 震.
- With modern stroke counts (田 5, 韓 17) the 田 and 韓 casts become 風雷益 → 天雷无妄 and 天地否; the book's counts are
  needed to reproduce its cases.
- The same addition applies to 冠, 婚 and 葬 casts; for a marriage add **both** surnames. With no written surname count
  the syllables of the name; with no name, cast from whatever is at hand ("隨所寓").

## 9. 後天 端法: the trigram of a thing + its direction

梅 卷一〈物卦起例（端法後天起卦）〉 "以物為上卦，方位為下卦，合物卦之數與方卦之數加時數以取動爻"; 〈為人占〉; 〈占動物〉.

```
upper = trigram of the thing (person, animal, object, sound, colour, shape)
lower = trigram of the direction it is in, comes from or goes toward (後天 layout)
line  = line(number(upper) + number(lower) + H)          (先天 numbers; N = this total before mod 6)
```

**Where the thing's trigram comes from** (梅 卷一〈為人占〉; lists in `trigrams.md`):

| Basis | Book's examples |
|---|---|
| 人品 (who the person is) | 老人 乾, 少女 兌 (少年 艮 in the cases) |
| 身 (a part of the body that moves) | head 乾, foot 震, eye 離 |
| 物 (what they hold) | gold, jade, round things 乾; earth, tiles, square things 坤 |
| 服色 (colour of clothes) | blue-green 震, red 離 (〈驗色占〉: 青 震, 紅紫赤 離, 黃 坤, 白 兌, 黑 坎) |
| 外物 seen at the moment | water 坎, fire 離 |
| shape (〈形物占〉) | round 乾, hard 兌, square 坤, soft or long 巽, facing up 震, facing down 艮, hard inside / soft outside 坎, soft inside / hard outside 離, dry or withered 離, patterned 離, broken 兌 |
| sound (〈聽聲音占〉) | §5 |
| wind (〈風覺占〉) | 巽 above, the direction the wind comes from below: from the south 風火家人, from the east 風雷益 (no line given; add H) |
| none of these | a time cast (§4) or the characters they write (§6) |

| Case (梅 卷一) | Day, hour | Thing → upper | Direction → lower | N = up + lo + H | line | 本 → 變 | 互 | 體 / 用 |
|---|---|---|---|---|---|---|---|---|
| 老人有憂色占 | 己丑 卯 4 | 老人 乾 1 | going toward 巽 (SE) 5 | 10 | 4 | 天風姤 → 巽為風 | 乾 / 乾 | 巽 / 乾 |
| 少年有喜色占 | 壬申 午 7 | 少年 艮 7 | from 離 (S) 3 | 17 | 5 | 山火賁 → 風火家人 | 震 / 坎 | 離 / 艮 |
| 牛哀鳴占 | 癸卯 午 7 | 牛 坤 8 | in 坎 (N) 6 | 21 | 3 | 地水師 → 地風升 | 坤 / 震 | 坤 / 坎 |
| 雞悲鳴占 | 甲申 卯 4 | 雞 巽 5 | in 乾 (NW) 1 | 10 | 4 | 風天小畜 → 乾為天 | 離 / 兌 | 乾 / 巽 |
| 枯枝墜地占 | 戊子 辰 5 | 槁木 離 3 | fell toward 兌 (W) 2 | 10 | 4 | 火澤睽 → 山澤損 | 坎 / 離 | 兌 / 離 |

- The day 干支 are given but play no part in the arithmetic. N also gives the timing (`judgement.md` §9).
- The direction is the one the thing is in or moving toward / coming from, as seen by the diviner (老人 "往巽方", 少年
  "從離方來", 牛 "鳴於坎方", 枯枝 "墜地於兌方").

## 10. Which cast to use; what may not be cast

- **For another person** (梅 卷一〈為人占〉, "其例不一"): their voice (§6, sentences), who they are, a moving body part,
  what they hold, their clothes' colour, an outside thing seen at that moment (§9), the time (§4), or what they write (§6).
- **For yourself** (〈自己占〉): the time, a sound heard, or an outside thing that strikes you; same methods.
- **Animals** (〈占動物〉): never cast for a moving herd or flock ("凡占群物之動，不可起卦"); cast for one animal — its
  trigram above, its direction below, plus the hour. An animal can also be cast from its birth moment or the moment it
  was bought (time cast).
- **Still things** (〈占靜物〉): rivers, mountains and rocks cannot be cast. A house is cast from the moment building
  started, a tree from its planting, a made object (pillow, chair) from when it was finished. Otherwise cast only when
  something happens: "不動不占，不因事不占" (觀梅; 卷二〈動靜〉) — the sparrows fell (觀梅), someone asked (牡丹), a branch
  fell by itself.
- **A silent room** (卷二〈靜占〉): nothing seen or heard → no outer omens; judge by 體用 and the season only.
- **Several askers at one moment**: add their surnames (§8).

For this skill: the person's question at a moment → **time cast** by default (it needs only the moment and the place's
time zone); numbers, a count, characters or an omen when the person offers them or asks for that method. All casts of
the same question at the same moment should not be mixed; use one and say which.

## 11. 先天 and 後天 as this book defines them

| | 先天 | 後天 |
|---|---|---|
| Order | the number comes first, the hexagram from it ("未得卦先得數，以數起卦") | the hexagram comes first, from images, the number from it ("未得數先得卦，以卦起數") |
| Casts | time, counts, sounds counted, characters, lengths, surnames | 端法: thing + direction (+ hour) |
| Judged by | the trigrams (體用 生克) only, "不甚用《易》之爻辭" — "辭前之《易》" | the trigrams **and** the 爻辭 / 卦辭 — "辭後之《易》" |
| Timing | the 卦氣 of the trigrams (stems / branches / 時序) | the cast number N with the asker's posture |

Sources: 序 (黃宗羲); 附錄; 梅 卷二〈先天後天論〉. Note that this is the book's own use of the words, not the 先天 / 後天
arrangements of the trigrams (both casts use the 先天 numbers and the 後天 directions).

## 12. Choices the book leaves open (this skill's defaults)

| Question | Book | Default | Alternatives (name them when they change the cast) |
|---|---|---|---|
| Line remainder 0 | silent | line 6 | — |
| Count cast, lower trigram | 〈聲音占例〉 count + hour vs 〈物數占例〉 / 附錄 hour alone | count + hour | hour alone |
| 字占 and the hour | examples add no hour | no hour | add the hour |
| Year boundary | lunar year (觀梅 "辰年十二月") | 正月初一 (lunar year branch) | — (flag the 立春–春節 window) |
| Leap month | silent | the month's own number (閏四月 = 4) — common practice, not in 梅 | the next month's number |
| 子時 23:00–24:00 | silent | H = 1 with the civil date's lunar day | the next day's lunar day (`lunarForZiHour` of `cn calendar`) |
| Clock or solar time | silent | local clock time (as the other CN methods) | true / mean solar time (`--lon`) when the 時辰 changes |
| Season for 卦氣 | branch months (寅卯 … 辰戌丑未, 卷二〈複明時令之應〉) | month branch by 節 (`pillars.month`) | lunar month |
| Strokes | book's counts differ from modern | the person's own count | 康熙 dictionary count (state it) |
| Tones (4–10 characters) | Ming 官話 tones (全濁上 → 去) | the book's tones or the person's | 平水韻 |
| One character | left / right ambiguous | only with counts the person gives | — |
| 互 of 乾 / 坤 | "乾坤無互，互其變卦" | from the 變卦, for 乾為天 / 坤為地 only | — |
| 洛書 numbers for 後天 casts | rejected by the book | never | (a modern variant only; name it as not the book's) |

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| 梅 | 《梅花易數》 (題 邵雍; zh.wikisource, 卷一–三): 序, 附錄 (chunk 1); 卷一〈周易卦數〉〈八卦象例〉〈卦以八除〉〈爻以六除〉〈互卦起例〉〈年月日時起例〉〈物數占例〉〈聲音占例〉〈字占〉〈一字占至十一字占〉 (chunk 2), 〈丈尺占〉〈尺寸占〉〈為人占〉〈自己占〉〈占動物〉〈占靜物〉〈物卦起例〉〈八卦方位圖〉 and the 先天 cases (chunk 3), the 後天 cases, 〈風覺占〉〈鳥占〉〈聽聲音占〉〈形物占〉〈驗色占〉 (chunk 4); 卷二〈先天後天論〉 (7), 〈靜占〉〈動靜〉 (11), 〈起卦加數例〉 (11–12); 卷三〈觀梅數訣序〉〈變卦式八則〉〈體用互變之訣〉 (12) | `.cache/text-cn/meihua/wikisource-梅花易數.txt` (from `~/Desktop/newBooks/wikisource/wikisource-梅花易數.txt`) |
| 易 | 周易 (jicheng.tw, 阮刻本 周易注疏): hexagram names, upper / lower trigrams | `.cache/text-cn/meihua/jicheng-易經.txt` (from `~/Documents/projects/books/jicheng/易經 (jicheng.tw).html`) |
| cn calendar | the skill's calendar engine (lunar date, 時辰, month branch); not a book | `../../shared/cn-engine/` |
