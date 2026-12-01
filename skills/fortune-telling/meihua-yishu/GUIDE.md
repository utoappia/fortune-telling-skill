# 梅花易數 (Mei Hua Yi Shu, Plum Blossom numerology) — method guide

> `cn X …` below = `cn X …` (see `../SKILL.md`); give the place as `--tz` and `--lon` (`astro geo --q "<city>"`
> looks them up). The references are in `references/`.

**What the method is.** 梅花易數 casts one hexagram of the 周易 from the **moment a question arises** (lunar year branch,
month, day and 時辰), or from **numbers** (a count, knocks, numbers the person gives), **written or spoken characters**
(strokes or tones), a **length**, or the **trigram of something seen** (a person, animal, object, colour, sound) and the
direction it is in. The hexagram is read mainly through its two trigrams: the still one is **體** (the asker), the one
with the moving line is **用** (the matter); the **互** trigrams show how the affair develops and the **變** trigram how it
ends. Each is judged by the five phases (生 / 克 / 比和) against the 體, weighted by the season (卦氣 旺 / 衰), confirmed
or reversed by omens at the moment (三要, 十應), and dated by the trigrams' numbers and branches (應期). The 周易 texts are
secondary colour, used first only for image-based (後天) casts.

**Source.** One book: 《梅花易數》 (題 邵雍 康節; a Ming compilation; zh.wikisource text of 卷一–三, with 黃宗羲's 序 and the
宋史 biography), plus the 周易 base text (jicheng.tw, 阮刻本 周易注疏) for hexagram names and texts. 卷四–五 of the five-卷
editions are **not in the library**: they held mostly 測字 (character dissection with 六神 brush rules), the five-grade
旺相休囚 table, the 64-hexagram order song and 渾天甲子. No casting rule is lost; the gaps are named where they matter (§9).
Book notes: `../book-notes/meihua-yishu/`.

## 1. When to use it

- **Use it for a question about a matter now**: yes / no ("will it work?", "will they come back?"), the outcome of a plan,
  deal, job, exam, meeting, trip, lawsuit, illness, birth; where a lost thing is; what someone will bring; tomorrow's
  weather; and **when** it will happen. It is a question method, like horary or 奇門 占斷: one question, one moment,
  one cast.
- **Not for a life reading.** It does not read a birth chart, character or the years ahead of a life; use 八字, 紫微 or
  Western for those (`../SKILL.md`). A birth moment can be cast only for the thing born (an animal's birth, a house
  begun, an object finished; `references/casting.md` §10).
- **Alongside the other question methods.** In a multi-method reading (`../SKILL.md` "Which methods?") it is a separate
  witness next to Western horary and 奇門; keep its reasoning in its own terms and report contradictions plainly.
- **Not for**: casting the same question again because the answer was unwelcome (the book: "不動不占，不因事不占"; 蒙's
  卦辭: "初筮告，再三瀆，瀆則不告"); casting for a herd, a river or a mountain (`casting.md` §10).

## 2. Intake

Ask once, briefly, for what is missing:
1. **The question**, in one sentence, and whose matter it is (the asker's own, or for someone else: 體 is always the asker's
   side). Decide the topic (`references/topics.md` §20).
2. **Which cast** (default: the time cast):
   - **Time of asking** (default): the date and clock time the question was asked (or "now") and the **time zone** of the
     place where the asker is. The lunar year branch, month, day and the 時辰 come from the calendar engine, never from
     memory: `cn calendar --date D --time T --tz Z` (add `--lon` if solar time is wanted). Echo the lunar date and 時辰
     used.
   - **Numbers the person gives**: one or two numbers (e.g. "pick two numbers"), or a count (knocks, birds, objects). Record
     the order and the moment (the hour enters the moving line).
   - **Characters**: what they wrote or said. For 1–3 characters ask for the stroke counts they make; for 4–10 the tones;
     11+ need only the count (`casting.md` §6).
   - **An object, a sound, a person or an omen** that struck them at the moment of the question, and the direction it was
     in or came from (後天 端法, `casting.md` §9), plus the time.
   - The person may always supply their own numbers; use them as given.
3. **Optional, only if offered**: their posture when the question arose (walking, sitting, standing, lying — for timing),
   what they saw or heard at that moment (omens), the weather and the place. Never invent omens; in a remote chat there are
   usually none, and the book then judges by 體用 and the season alone (〈靜占〉).

## 3. Reading workflow

1. **Cast.** Compute upper, lower and the moving line by the chosen method (`casting.md` §4–9). Check the boundaries the
   engine warns about (時辰 boundary, 子時 after 23:00, 立春–春節, leap month; `casting.md` §12).
2. **本卦, 體 / 用.** Name the hexagram (`references/hexagrams.md` §1). The trigram with the moving line is 用, the other 體
   (`casting.md` §3).
3. **互.** Lines 2–4 and 3–5 of the 本卦 (for 乾為天 / 坤為地, of the 變卦); mark 體之互 and 用之互.
4. **變.** Flip the moving line; the changed trigram is the 變 (the outcome).
5. **卦氣 by season.** The month branch (by 節) gives which trigrams are 旺 and 衰 (`references/trigrams.md` §2): is the 體
   strong? are the trigrams that 生 it strong, those that 克 it weak?
6. **體用生克.** Relate 用, both 互 and the 變 to the 體 (生體, 體克用, 比和 good; 體生用, 克體 bad), count 體黨 / 用黨, apply the
   second-order effects; read the time line 用 → 互 → 變 (`references/judgement.md` §2–6). Look up what each 生體 / 克體 trigram
   brings (`judgement.md` §5).
7. **Topic rules.** Apply the topic's row and extras (`topics.md`): what 用 stands for, and e.g. where to look for a lost
   thing (the 變 trigram), the child's sex, the partner's looks, the weather by trigram counts.
8. **三要 / 十應.** If the person reported omens (things seen or heard, their direction, the weather, the place, the day),
   read them against the 體 by element (`judgement.md` §7–8). Inner and outer together: both good = good; mixed = weigh.
9. **應期.** List the candidate dates (posture × cast number for 後天 casts; the 生體 / 克體 trigrams' branches, stems, 時序 and
   numbers for 先天 casts) and choose by the matter's scale (`judgement.md` §9).
10. **Hexagram texts as colour.** For a 後天 (image) cast read the moving line's 爻辭 first; for a 先天 cast use the 卦辭 /
    爻辭 and the 梅 性情 word only as colour (`hexagrams.md`; `judgement.md` §12).
11. **理 over 數.** Check the result against reason and the situation (`judgement.md` §1, §11): the book overrides the 生克
    count when the setting demands it (西林寺, 今日動靜).

## 4. Request → command → reference

| User says… | Cast | Read |
|---|---|---|
| "Will X happen? / yes or no?" | time cast now | `topics.md` §8 (求謀) or §2; `judgement.md` §3–6 |
| "Will I get the job / pass / be promoted?" | time cast | `topics.md` §9; `judgement.md` §9 for when |
| "Will the deal / sale / investment work?" | time cast | `topics.md` §10–11 |
| "Will we get together / marry?" | time cast | `topics.md` §5 |
| "When will they come back / reply?" | time cast | `topics.md` §13; `judgement.md` §9 |
| "Where is my lost …?" | time cast (or numbers) | `topics.md` §15 (the 變 trigram) |
| "Will the patient recover?" | time cast | `topics.md` §16 (policy: see a doctor) |
| "Will I win the case?" | time cast | `topics.md` §17 |
| "Will it rain tomorrow?" | time cast | `topics.md` §1 (no 體用) |
| "Here are two numbers: 3 and 8" | numbers + hour | `casting.md` §5, then the topic |
| "I heard 4 knocks / saw 3 crows" | count + hour | `casting.md` §5; `judgement.md` §7 for the omen |
| "I wrote the characters …" | strokes / tones | `casting.md` §6 |
| "An old man in red walked past from the south-east" | 後天: 乾 (or 離 by colour) over 巽, + hour | `casting.md` §9; `hexagrams.md` for the 爻辭 |
| "What's in the box?" | time or numbers | `judgement.md` §10; `trigrams.md` §12 |
| "Explain 體用 / 互卦 / 卦氣" | — | `casting.md` §3; `judgement.md` |
| "Show me how the book read 觀梅 / 牡丹" | — | `references/examples.md` |

## 5. Commands

`cn meihua` (`cn help` lists its flags). One cast per call; the
JSON shows the arithmetic, so echo it when the person asks how.

```
cn meihua --date 2026-11-28 --time 15:10 --tz Asia/Taipei [--lon 121.5]     # 年月日時 time cast (default; now if no --date)
cn meihua --numbers 3,8 --date 2026-11-28 --time 15:10 --tz Asia/Taipei     # one or two numbers the person gives (+ 時辰)
cn meihua --count 4 --hour 酉                                               # one count: knocks, calls, objects (+ 時辰)
cn meihua --count 1 --count2 5 --hour 酉                                    # two counts (扣門): A | B | A+B+H
cn meihua --strokes 7,8 [--chars 西林]                                      # 2-3 characters by strokes (no hour)
cn meihua --strokes 3,5 --chars 1                                           # one character: left, right strokes as given
cn meihua --chars 今日動靜如何 --tones 1,4,3,3,1,1                           # 4-10 characters by tones (平1 上2 去3 入4); 11+: --chars TEXT|N
cn meihua --length 2,3 | --length-chi 3,4 --hour 午                         # 丈尺 (no hour) / 尺寸 (+ 時辰)
cn meihua --object 老人 --direction 東南 --hour 卯 [--posture walking]       # 後天 端法: thing (trigram or core-table word) + direction + 時辰
cn meihua --add 6 --date … --time … --tz …                                 # 起卦加數例: surname strokes added (--add 4,6 for both surnames)
cn meihua --ymdh 辰,12,17,申                                                # time cast from given numbers (year branch, lunar month, day, 時辰)
cn meihua --hexagram 革 --moving 1 [--date … --tz …]                        # analyse a known hexagram and moving line
```

Options (each echoed in `input.options`, with its book source in `sources` / `notes`): `--hour 子…亥|1-12` (the 時辰 when no
clock time is given; otherwise the moment's, in standard time with DST removed), `--count-lower sum|hour` (count + hour
(default) or hour alone), `--add-hour` (字占 / 丈尺 with the hour), `--leap-month same|next`, `--zi-day same|next` (23:00–24:00:
the civil date's lunar day (default) or the next), `--season-basis jie|lunar` or `--month-branch 寅` (the season; without a
moment there is none unless given), `--number-system xiantian|luoshu` (`--object` only; luoshu = the numbers the book
rejects), `--posture walking|sitting|standing` (timing), and the usual `--time-mode`, `--lon`, `--true-solar`.

JSON: `input` (+ the moment echo and its `timeChecks.warnings`: 時辰 boundary, DST), `calendar` (lunar date, pillars, 時辰,
month branch), `cast` (terms, sums, remainders), `benGua` / `bianGua` (King Wen number, long name, trigrams, lines, 八宮,
卦辭), `movingLine` (label and 爻辭), `huGua` (marked 體之互 / 用之互; from the 變卦 for 乾為天 / 坤為地), `tiYong`, `relations`
(用, 體之互, 用之互, 變 against the 體, with 旺 / 衰 and which other trigrams 生 / 克 each), `counts` (生體, 克體 … 體黨, 用黨),
`season`, `dayResponse` (日應), `timing` (cast number with ½ / ×2 for posture, the 生體 / 克體 trigrams' numbers, stems,
branches, 時序 and next matching days, speed), `textWeight`, `notes` (variants used, leap month, 立春–春節, 子時), `sources`.
Topic verdicts (`references/topics.md`), omens (三要, 十應) and 理 stay with the reader.

## 6. Conventions and variants (tell the user when one changes the cast)

| Item | Default | Alternatives |
|---|---|---|
| Trigram numbers | 先天 乾1 兌2 離3 震4 巽5 坎6 艮7 坤8 for every cast (梅 卷二〈先天後天論〉) | 洛書 numbers for 後天 casts — rejected by the book |
| Year | branch of the **lunar** year (觀梅 "辰年十二月"), changing at 正月初一 | — (between 立春 and 春節 the 八字 year differs; say which) |
| Month, day | lunar | — |
| Leap month | its own number (not in 梅) | the next month's number |
| 子時 23:00–24:00 | H = 1 with the civil date's lunar day (not in 梅) | the next lunar day |
| Clock / solar time | clock time | true or mean solar time with `--lon` |
| Count cast, lower trigram | count + hour (〈聲音占例〉) | hour alone (〈物數占例〉, 附錄) |
| 字占 | no hour (both worked examples) | add the hour ("取爻當以時加之") |
| Strokes, tones | the person's own count / the book's tones | 康熙 strokes, 平水韻 tones (both change the book's cases) |
| One character | only with left / right counts the person gives | — (the book's left / right rule is ambiguous) |
| Season | month branch by 節; two grades only (旺 / 衰) | lunar month; the five-grade table is in the lost 卷五 |
| Line remainder 0 | line 6 | — |
| House / object lifetime | the cast total (田 29 years) | the book's 王 22 and 韓 31 are unexplained |

## 7. Pitfalls

- **Wrong year number.** The year is the lunar year's **branch** (子 1 … 亥 12), not 2026, not the stem, not the 八字 year.
- **Wrong numbers.** Never use the 洛書 / 後天 numbers (坎1 坤2 …); the book rejects them. Directions, by contrast, are 後天.
- **Wrong 互.** The 互 comes from the 本卦, not the 變卦 (except 乾為天 / 坤為地); judge the two 互 trigrams, not a 互 hexagram.
- **體 and 用 swapped.** 用 holds the moving line; lines 1–3 → lower is 用.
- **Mandarin tones.** Mandarin has no 入聲; the book's tones are classical (with 全濁上 → 去). Prefer stroke or time casts.
- **Modern stroke counts** break the book's cases (西 6 vs 7, 田 5 vs 6, 韓 17 vs 21); use the person's count and say so.
- **Inventing omens.** 三要 / 十應 use only what the person actually reports. The AI sees nothing at the moment of asking.
- **Reading the same cast the same way every time.** The book warns that 革 is not always "a girl breaks flowers"; the
  question, the setting and the omens decide (`judgement.md` §1, §11).
- **Over-using the 爻辭.** For 先天 casts the trigrams decide; the texts colour.
- **Recasting.** One question, one cast. A second cast of the same question at once is not a second opinion.
- **One date.** 應期 gives candidates; present a window and its basis, not a single certain day.

## 8. Delivery, reading policy

- **Results, not technique** (`../SKILL.md` "Presenting the answer"): "yes, but it will take longer than you hope; expect
  movement around mid-December", not "體克用, 互 艮 克體, 變 乾 生體". No 體 / 用 / 卦 vocabulary, book names or citations unless
  the user asks how, or another method contradicts on something that matters. Echo the moment used (date, time, place,
  lunar date and 時辰) or the numbers / characters, and say when a variant would change the cast (a 時辰 boundary, a leap
  month, stroke counts).
- **Answer the question asked**: the outcome (yes / no / partly), how it develops (the 互), how it ends (the 變), when, and
  what the person can do (e.g. the direction, the kind of person or help the 生體 trigram points to; what to avoid from
  the 克體 trigram).
- **Reading policy** (`../SKILL.md`): illness, death, birth, lawsuits and money are answered from the book's rules at its
  own confidence — "斷無存日", "母難保", "死無疑" are the book's verdicts, reported as what the cast reads, neither softened nor
  made more certain. Every reply ends with a short reference-only reminder; health questions add: consult a doctor or a
  qualified medical professional; legal and financial decisions: a lawyer or financial adviser. The tradition's medicine
  types (熱藥, 冷藥, 溫補, 涼藥 by trigram) are reported as theory only: never self-medicate, never delay or replace treatment.
  The book's spirits (鬼神) by trigram are folk belief; give them only if the user wants the tradition's view. Crisis
  referral first if someone seems at risk. Another person's private matters (health, fidelity) need their consent. No
  fear-based selling of remedies.

## 9. Gaps

- **Missing books.** 卷四–五 of 《梅花易數》 (the 1925 文明書局 five-卷 edition): 測字 / 相字 with 六神 brush rules, 玄黃 songs, the
  five-grade 旺相休囚 table, 六十四卦次第歌, 渾天甲子 (納甲), 八卦 性情 and 取象 songs. No 六爻 classic (卜筮正宗, 增刪卜易) is in
  the library either (`../../TODO.md` §2). To be listed in `../book-notes/MISSING-BOOKS.md`.
- **Book ambiguities** (defaults in §6): line remainder 0, count-cast lower trigram, 字占 hour, one-character left / right
  strokes, stroke basis, tone basis, leap month, 子時, season basis.
- **Book errors** (`examples.md` §7): 王 house "初爻" for 三爻; 王 / 韓 lifetimes unexplained; 革 → 噬嗑 impossible; the 否 line-2
  互 taken from the 變卦; several loose 生克 sentences.
- **Remote asking.** The book assumes the diviner sees the asker; for chat questions only the time, numbers and characters
  are reliable, and the 方應 (the asker's direction from the diviner) is usually unavailable.
- **No English translation** of 梅花易數 in the library; the glosses in `hexagrams.md` are the skill's own.

## 10. Reference index

| File | Contents |
|---|---|
| `references/casting.md` | Conventions; mod 8 / mod 6; 本 / 變 / 互 and 體 / 用; time cast (年月日時) with 觀梅 and 牡丹; counts and sounds; characters by strokes, tones and count; lengths; date + surname (three houses); 後天 端法 (thing + direction) with the five cases; what may not be cast; 先天 vs 後天 as the book uses the words; every open choice with its default |
| `references/trigrams.md` | Core table (number, bits, element, direction, family, body, animal, colour, numbers, taste); 卦氣 旺 / 衰; 生克, stems, branches; 八宮; and the 萬物屬類 condensed by trigram: nature and timing, people and illness, animals, objects, food, houses and graves, affairs; shapes, colours, sounds; the diviner's eight directions; object guessing; 說卦傳 images |
| `references/judgement.md` | Order of judgement; roles of 體, 用, 互, 變; the five relations; counting (體黨, stacking, second-order, real vs apparent elements); what each trigram brings when it 生s or 克s the 體; 衰旺; 三要 omen catalogue; 十應, the ten 應 and the eleven outer classes, 動靜, 向背; 應期 (every timing rule); 射覆; the book's exceptions (理 over 數); the role of the hexagram texts |
| `references/topics.md` | The 18 topics (天時, 人事, 家宅, 屋舍, 婚姻, 生產, 飲食, 求謀, 求名, 求財, 交易, 出行, 行人, 謁見, 失物, 疾病, 官訟, 墳墓) with the 生克 grid, extras and timing; objects, livestock, plants; modern questions → topic |
| `references/hexagrams.md` | Lookup grid (lower × upper → King Wen); the 64 with 全名, trigrams, 卦辭 (brief), gist, 梅 性情; line labels; slips of the jicheng text; the 爻辭 the book quotes |
| `references/examples.md` | Every case of the book step by step (5 先天, 5 後天, 3 houses, the 否 illness dialogue, 2 object cases, 8 變卦式 schemata) with checks; a cast for today by the same rules; tally of the book's errors |

## 11. Sources

| Tag | Work | Local file |
|---|---|---|
| 梅 | 《梅花易數》 (題 邵雍; Ming compilation), zh.wikisource, 卷一–三 with 序 (黃宗羲) and 附錄 (宋史 邵雍傳, 季本, the method summary); cited as 梅 卷N 〈section〉 | `.cache/text-cn/meihua/wikisource-梅花易數.txt` (original `~/Desktop/newBooks/wikisource/wikisource-梅花易數.txt`; note `../book-notes/meihua-yishu/shao-yong-meihua-yishu-wikisource.md`) |
| 易 | 周易 (易經), jicheng.tw: 底本 阮刻本《周易注疏》 (中華書局 1936), collated with 黃忠天《周易程傳註評》; the 64 hexagrams, 繫辭, 說卦 | `.cache/text-cn/meihua/jicheng-易經.txt` (original `~/Documents/projects/books/jicheng/易經 (jicheng.tw).html`; note `../book-notes/meihua-yishu/zhouyi-jicheng.md`) |
