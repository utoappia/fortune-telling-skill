# 六爻 (納甲筮法, Liu Yao / Six Lines) — method guide

> `cn liuyao …` below = `cn liuyao …` (see `../SKILL.md`). The references are in `references/`.

**What the method is.** 六爻 casts one hexagram of the 周易 for a question — usually with three coins thrown six times — and
judges it line by line. Each line receives a branch by 納甲, and from the branch a **六親** (父母, 兄弟, 官鬼, 妻財, 子孫)
relative to the hexagram's **palace** (八宮); the palace also fixes the **世** (the asker) and **應** (the other side). The
line that stands for the question is the **用神**: a parent is 父母, money 妻財, a job 官鬼, a child 子孫, the asker the 世.
Its strength comes from the **month** (月建, by the solar 節) and the **day** (日辰) of the cast — 旺 or 休囚, 月破, 日破, 暗動,
旬空, 長生 / 墓 / 絕 — and from the **moving lines** (6 and 9): what helps it (原神) or harms it (忌神) moves, and what it
changes into (回頭生 / 克, 化進 / 退, 化空, 化墓 …). Whole-hexagram patterns (六沖, 六合, 反吟, 伏吟, 三合) colour the
verdict, the 六神 add the kind of person or event, and the **應期** rules turn branches into days, months or years. The
周易 texts themselves play no part in the 納甲 judgement; reading them (as 高島易斷 does) is a separate, optional step.

**Sources.** Seven works (`../book-notes/liuyao/`):
- **增刪** — 野鶴老人《增刪卜易》 (1690, 李文輝 增刪): the empirical Qing classic — 130 chapters, ~295 dated casts with full layouts,
  and an annotated 黃金策千金賦. Most of 劉's and 王's rules come from it; it names the old rules it drops (卦身, 世身, 沖散, 避空,
  most 神煞) and recasts when a chart is unclear. Voices: 野鶴 (author), 覺子 (= 李文輝, editor), 李我平 (commentator).
- **正宗** — 王洪緒《卜筮正宗》 (1709): the standard Qing manual — verse rules, 十八論, 辟諸書之謬, 十八問答 with 130 casts. Only
  the opening 卷 are in the library copy (the 黃金策 commentary is missing). It keeps the 卦身, accepts 避空 and rejects
  recasting.
- **劉** — 劉大鈞《納甲筮法》 (1995): the academic summary of the Ming–Qing method. It quotes 增刪卜易, 易冒, 黃金策 and 易林補遺,
  gives ~60 dated cases (many of them 增刪's), and is sceptical.
- **王** — 王虎應《六爻預測自修寶典》 (c. 2004): a practitioner's manual with explicit 用神, 原/忌 and timing lists (largely 增刪's),
  eleven topic chapters and 139 dated cases with printed charts.
- **易谷** — 易谷《六爻》 course handout (c. 2020): a beginners' summary with four fully dated software charts.
- **李** — 李鵬《六爻快速推斷法》 (1999): a heterodox school (梅花 number casts judged by 納甲, the 世 for everyone, 病藥, 神煞),
  used where labelled.
- **高島** — 高島吞象《高島易斷》上冊 (1901 / 1997): not 納甲; the source for reading a cast by its 爻辭 (`references/zhouyi-reading.md`).

增刪卜易 and 卜筮正宗 are read directly; 火珠林, 易冒, 易林補遺, 易隱 and the 黃金策 itself (outside 增刪's annotated 千金賦) are known
only through quotations (§9). Every rule in `references/` is cited by book and page or chapter; each file ends with its
`## Sources` table.

## 1. When to use it — 六爻 beside 梅花易數, horary and 奇門

- **Use it for one question about a matter now**: will it happen, how it develops, who helps or hinders, and **when** —
  money, a deal, a job, an exam, a document, a match, a lawsuit, an illness (with the policy in §8), a birth, a trip,
  someone away, a lost thing, the weather, a contest. One question, one moment, one cast.
- **Not for a life reading** — no birth chart, character or life course; use 八字, 紫微 or Western for those (`../SKILL.md`).
  Not for recasting the same question because the answer was unwelcome (劉 p.157–158: "初筮告，再三瀆").
- **How it differs from the other question methods** (each is a separate witness in a multi-method reading; keep its
  reasoning in its own terms and report contradictions plainly, `../SKILL.md` "Which methods?"):

| | 六爻 (納甲) | 梅花易數 | Western horary | 奇門 占斷 |
|---|---|---|---|---|
| What is cast | six lines, usually by coins (or yarrow, or numbers) at the question | one hexagram with one moving line from the moment, numbers or an omen | the sky at the moment the question is understood | the 局 of the 時辰 (and day) of the question |
| The asker / the matter | 世 / 應, and a **line** for each person or thing by its 六親 (`references/yongshen.md`) | 體 (still trigram) / 用 (moving trigram) | the 1st house ruler / the ruler of the matter's house | the 日干 / the 用神 (時干, a 門, star or 神) |
| What decides | the 用神 line's strength by **month and day**, and what the moving lines do to it | 五行 生克 of the trigrams against the 體, by season | aspects between significators, dignity, reception | palace interactions: 門, 星, 神, stems; 生克 with the palace |
| Timing | branch days / months / years from the line states (19 rules, `references/timing.md`) | trigram numbers and branches | degrees to perfection, by sign and house mode | the palace's branch, 局 counts, 旬 |
| Strong at | relatives and multi-party questions (one line per person); dating to the day; documents, money, illness rules in detail | quick casts from anything, image and omen reading | detailed descriptions, yes/no by perfection, lost objects | directions and choosing a time to act (擇時擇方) |
| Needs | a cast **and** the month and day | the moment (or numbers) | moment and place | moment and place |

- **六爻 and 梅花 share the hexagram, not the judgement.** 梅花 reads two trigrams and their 五行; 六爻 reads six lines through
  納甲. A 梅花 time or number cast can be set up as a 納甲 chart and judged as 六爻 — 李's "梅起爻斷" (`references/casting.md`
  §4–§5) — but it is then a 六爻 reading of that cast; if both are given, give them separately.
- **六爻 and 奇門** both take their strength from the calendar of the moment: the same 月建 and 日辰 appear in both, but 奇門 reads
  them through a board of palaces and 六爻 through the lines; do not carry 奇門 symbols into the 六爻 chart.
- **With other question methods** (horary, 奇門, a 梅花 time cast for the moment) 六爻 needs a cast as well: the person throws coins, gives
  three numbers, or lets the engine throw (`--coins`); say which.

## 2. Intake

Ask once, briefly, for what is missing:
1. **The question**, in one sentence with its time frame, and **whose matter** it is: the asker's own, a relative's (which
   relation to the asker), or an unrelated person's. This fixes the 用神 (`references/yongshen.md` §2–§3).
2. **The moment and place**: date, clock time and time zone where the question is asked (or "now"). The month by 節, the
   day pillar, the 六神 and the 旬空 come from the engine, never from memory. For a book case, the pillars as printed.
3. **The cast** (default: coins):
   - **Coins the person throws**: six throws, bottom line first; for each throw, how many coins show the plain side (背 / 花)
     — 0, 1, 2 or 3 (`references/casting.md` §2). Turn them into `--lines` (0 → 6, 1 → 7, 2 → 8, 3 → 9).
   - **The engine throws** (`--coins`), when the person is happy for it to — say so in the reading.
   - **Three numbers** the person gives (李's cast, one moving line), or the **梅花 time cast** (`--time-cast`).
   - **A hexagram already cast** elsewhere: its name and the moving lines.
4. **Near or far**: should the answer come in days, or in months and years? (`references/timing.md` §1).

## 3. Reading workflow

1. **Cast and moment** (`references/casting.md`). Check a 節 day before the exact 節 moment (the month changes then) and
   a cast between 23:00 and 24:00 (the day pillar, the 六神 and the 旬空 may change).
2. **Chart** (`references/chart.md`): 本卦 and 變卦 with palaces, 世 / 應, each line's 納甲, 六親 (the 變卦's from the **本卦's**
   palace), 六神, 旬空, 伏神, 卦身. The engine does this; check its echo.
3. **用神** (`references/yongshen.md`): by the topic table; if it appears twice, choose (§5); if absent, the 日 / 月 or the 伏神
   (§6). Mark its 原神, 忌神, 仇神 (§7).
4. **Strength of the 用神** (`references/strength.md` §8 checklist): month grade and 月破; day relation, 暗動 or 日破; 旬空 and its
   kind; 長生 / 墓 / 絕. Keep month and day separate when they disagree.
5. **What moves** (`references/moving-lines.md`): does the 原神 move to help, the 忌神 to harm, and can they act (`yongshen.md`
   §7)? What does each moving line change into — 回頭生 / 克, 化進 / 退, 化空 / 破, 化墓 / 絕, 化沖? 獨發 or 獨靜?
6. **世 and 應, and the topic's signs** (`references/topics.md`): the books' rules for this kind of question; the 六神 for the
   kind of person or event (`references/symbols.md`).
7. **Patterns** (`references/patterns.md`): 六沖 / 六合 and their transitions, 反吟, 伏吟, 游魂 / 歸魂, 三合局 — secondary to steps 4–5.
8. **Verdict**: yes / no / partly, how it develops, what helps and what blocks it.
9. **When** (`references/timing.md`): list the candidate branches by the rules that fit the 用神's state, choose by the matter's
   scale, and give a window, not a single certain day.
10. **Optional: the 周易 text** of the moving line(s) as a second voice (`references/zhouyi-reading.md`), if the person wants
    the I Ching's words.

## 4. Request → command → reference

| User says… | Cast | Read |
|---|---|---|
| "Will I get the money / will the deal work?" | coins (or `--coins`) + now, `--topic money` | `yongshen.md` §2 (財); `topics.md` §3–§5; `timing.md` |
| "Will I get the job / pass / be promoted / transferred?" | coins + now | `topics.md` §9–§10 |
| "When will the contract / letter / visa / ID come?" | coins + now | `topics.md` §10 (documents = 父母); `timing.md` §3 |
| "Will we get together / marry / divorce?" | coins + now | `topics.md` §11 |
| "My father is ill — will he recover?" | coins + now, `--topic parents` | `topics.md` §13 (policy §8 below) |
| "When will he come back? / where did she go?" | coins + now | `topics.md` §7; `chart.md` §9 (伏) |
| "Where is my lost …? was it stolen?" | coins + now | `topics.md` §8 |
| "Who will win the match?" | coins + now | `topics.md` §2 (世 v. 應) |
| "Will it rain tomorrow?" | coins + now | `topics.md` §1 |
| "Here are three numbers: 3, 8, 6" | `--numbers 3,8,6` | `casting.md` §4 |
| "I threw the coins: 2, 1, 2, 0, 3, 2 plain sides" | `--lines 878698` (bottom first) | `casting.md` §2 |
| "What does the moving line say?" | the same cast | `zhouyi-reading.md` |
| "How did the books read cases like this?" | — | `examples.md` |
| "Explain 用神 / 世應 / 月破 / 旬空 / 伏神" | — | `yongshen.md`, `chart.md`, `strength.md` |

## 5. Commands

`cn liuyao` (the Chinese engine's `cn liuyao`; `cn liuyao --help` lists every flag and the topic keys). One cast per call;
JSON plus a text form. The output shows both hexagrams (names, palace, 世 / 應), and for each line its 納甲 干支, element,
六親, 六神, moving or still, the changed line's 干支 and 六親, and the moving-line relation (回頭生 / 克, 進 / 退, 化空 / 墓 / 絕);
the 伏神 and 旬空; the 月建 and 日辰 effects on each line (旺相休囚死, 月破, 日破, 暗動, 沖 / 合); and the whole-hexagram
patterns (六沖 / 六合, 反吟 / 伏吟, 三合局).

```
cn liuyao --lines 787698 --date 2026-11-28 --time 15:10 --tz Asia/Taipei      # six values 6/7/8/9, bottom line first
cn liuyao --coins --seed 7 --date 2026-11-28 --time 15:10 --tz Asia/Taipei    # the engine throws three coins six times
cn liuyao --hexagram 師 --moving 1,2,3 --date 2026-11-28 --time 15:10 --tz Asia/Taipei   # a known hexagram and moving lines
cn liuyao --numbers 3,8,6 --date 2026-11-28 --time 15:10 --tz Asia/Taipei     # 李's number cast (one moving line)
cn liuyao --time-cast --date 2026-11-28 --time 15:10 --tz Asia/Taipei         # the 梅花 年月日時 cast, judged by 納甲
cn liuyao --yarrow --seed 7 --date 2026-11-28 --time 15:10 --tz Asia/Taipei   # the engine simulates the 49-stalk division
cn liuyao --hexagram 謙 --moving 4 --month-branch 卯 --day-pillar 丁亥            # a book case given only by its pillars
cn liuyao --lines 787698 --topic money                                        # mark the 用神 and its 原/忌/仇 神 (now if no --date)
cn liuyao --lines 787698 --yongshen 父母                                      # choose the 用神's 六親 directly
cn liuyao --lines 787698 --text                                               # the printed-layout text form instead of JSON
```

The output also carries a `zhouyi` panel: the 卦辭 of 本卦 and 變卦 and the 爻辭 of each moving line, with the 高島 editors' rule for
which to read (`references/zhouyi-reading.md`). Also useful: `cn calendar --date D --time T --tz Z` (the pillars of a date, to
find a branch day or month for timing). Options named after the book disagreements (§6) change only what the output marks:
`--guashen month|none` (D1), `--fushen missing|all` (伏神 only for a missing 六親, or the pure hexagram's line under every line that differs, as in 劉's
old cases),
`--ripo on|off` (D4), `--chongsan no|yes` (D5), `--kong-rule zengshan|old|wang` (D6), `--liangxian wang|liu|zengshan` (D7),
`--yongshen-rule liuqin|li` (D8), `--sanhe static|moving` (D10), `--jintui eight|sizheng` (D12); `--late-zi` for the 子時 day (D18).

## 6. Conventions and variants (tell the user when one changes the reading)

| # | Item | Default | Alternatives |
|---|---|---|---|
| — | Cast | three coins; plain sides 0/1/2/3 → 6/7/8/9 (all books; 正宗 05 "一背為單，二背為拆，三背為重，三字為交") | yarrow (高島 editors; 正宗: yarrow casts are read by 互卦 and 爻辭, not 納甲); numbers, 梅花 time / image (李) |
| D16 | Recasting | none; the first cast stands (劉; 正宗 卦有驗不驗論: "再三瀆則不告") | 增刪: recast whenever 空, a missing 用神 or many moving lines leave it unclear, and read the casts together (多占之法); 李 freely |
| D18 | 子時 (23:00–24:00) | the engine's 八字 setting (子初換日), shown | midnight (no book discusses it) |
| — | Month | by the exact 節 moment (王 p.22; 正宗 17 月破定例 "立春正月節建寅") | — |
| D1 | 卦身 | 月卦身 for 本卦 and 變卦 (正宗 09 安月卦身訣, 14 卦身喜忌訣; 劉, 易谷), secondary; the output notes that 增刪 rejects it | none (增刪: "不驗者身位，宜刪" — 身 = the 世; 王, 李); 世身 (卜筮全書, refuted by 正宗 and 增刪; shown with that label) |
| D2 | 六神 | by the day stem: 甲乙 青龍, 丙丁 朱雀, 戊 勾陳, 己 螣蛇, 庚辛 白虎, 壬癸 玄武 | — (all books agree, both classics included) |
| D3 | Day v. month | both shown, not combined (增刪 日辰章: "與月建同功"; 正宗 第01問: 月克日生 "匹也"; 王) | 劉 p.27: the day weighs more; 易谷: the month decides |
| D4 | 日破 | yes: a static 休囚 line clashed by the day; 旺相 → 暗動 (增刪 日辰章, 暗動章; 王's test) | 正宗 calls only the month's clash 破 |
| D5 | 日沖 a moving line | not scattered (增刪 動散章: "千百中之一二"; 劉, 王) | 易冒's 沖散 (one 正宗 cast still says 沖散) |
| D6 | 旬空 under a 旺 month | still 空 until it leaves the 旬 (增刪 月將章 "在旬內者畢竟為空"; 正宗 refutes 易林補遺's "月建不作旬空"), with 增刪 旬空章's reading on each 空 line (`kongNote`): 旺相 / moving / 日建 or a moving line helping / 化空 / 伏而旺相 = acts when it leaves 空; 月破, 真空, 反伏 + 克, static 休囚 = 到底空 | "逢空不空" (易林補遺, older books; `--kong-rule old`); 正宗 旬空論's 真空 test (= 王's; `--kong-rule wang`) |
| D7 | Two 用神 | 王's order (moving > 空 / 破 > 沖 / 合 > 世 / 應 > nearer); the other two schools' picks are shown | 正宗 第17問: 持世 > 日月 > 月破 > 旬空 (`--liangxian liu`, 劉 adds 動); 增刪 兩現章: take the 空 one and the 破 one, else the 古法's 旺相 > 動 > undamaged (`--liangxian zengshan`; 野鶴 himself once takes the 旺 one, 乾 → 小畜) |
| D8 | 用神 for others | their 六親; the 應 for an unrelated person (正宗 辨易林補遺應為他人之謬) | 李: always the 世; 易林補遺: the 應 for every proxy cast; 增刪: a brother-in-law = the 世 |
| D9 | No 用神 on the lines | the 日 / 月 first (增刪 月將章, 飛伏章), then a changed line carrying it (正宗 用神不上卦訣; 黃金策 via 增刪 飛伏神章: 觀 → 萃 "亥月卽見子"), then the 伏神 | 增刪: recast rather than use the 伏神 |
| D10 | 三合 with a static line | forms, and acts on the static line's day (增刪 六合章 "兩爻動一爻不動亦成合局"; 正宗 第04問 乾 → 需: "須寅日遞呈"; 劉); 明動 + 暗動 count as two moving (增刪) | 王: does not (`--sanhe moving`) |
| D11 | 卦反吟 | both: 後天 pairs (正宗 反吟卦定例 = 劉) and 先天 pairs (王; 增刪's one example is 乾→坤) | — |
| D12 | 進 / 退 | eight pairs incl. 土 (正宗 變出進退神論; 劉, 王) | 增刪 lists seven (no 戌 ↔ 丑); 易谷: only into / out of 子午卯酉 |
| D13 | 三刑 | a flag only, labelled secondary (增刪: one confirmed cast in decades; 正宗 第14問: only with a damaged 用神; 六害 never) | 王 keeps it (secondary); 劉 rejects it |
| D14 | 長生 stages | all twelve shown; 長生, 帝旺, 墓, 絕 weigh (增刪 "只驗生旺墓絕"); 隨鬼入墓 only in 增刪's 三墓 (日墓, 動墓, 化墓) and only for a 休囚, 克 世 / 用神 whose 墓 is not 破 (增刪 隨鬼入墓章) | 正宗: 長生, 墓, 絕 only; 王: 長生, 墓, 絕, 死; 劉, 王 flag 隨鬼入墓 without the conditions |
| D15 | 六沖 in wealth | a note only | old books: no wealth |
| D17 | Several moving lines, 周易 text | 高島 editors' table | 朱熹 啟蒙 |
| D19 | 化退 for lost things / people | it comes back (王, from 增刪's 行人 casts) | — |
| — | 進 / 退 kinds | 增刪's four 進 and four 退 (`jinTuiTiming`, the reading): 屯 → 節 申月乙卯日 and 臨 → 泰 丑月癸卯日 are 進 (增刪 進神退神章) | 易冒's 大進 / 不進 / 不能進, 實退 / 不退 / 不及退 (`jinTuiKind`, shown labelled "rejected by 增刪"; 劉 p.57–58 prefers them; 增刪 rejects them with twelve casts) |
| — | 旺衰 grades | 旺相休囚死 (劉, 易谷) shown, and the classics' two grades 旺 / 相 / 休囚 (`classicGrade`; 增刪 四時旺相章, 正宗 旺相休囚論); 余氣 marked: 未月 火, 丑月 水 (增刪), 辰月 木 (劉) | — |
| — | 卦化克 | a trigram changing into one that 克s it is flagged "凶 whatever the 用神" (增刪 卦變生克墓絕章; 正宗 第02問); 化生 flagged too | — |
| — | 避空 | none: with the 忌神 moving, a 空 用神 is hit when it leaves 空 (增刪); a new illness heals on that day (the output notes the dispute) | 正宗 原忌仇神論: 避空 = escaped |

## 7. Pitfalls

- **The 變卦's own palace for its 六親.** Changed lines take the **本卦's** palace (王 p.12; 易谷 p.30, 41). The 變卦's 世 is not
  the cast's 世 (劉 p.133–134 shows an old diviner who used it).
- **The lunar month for 月建.** The month is the solar 節 month; a cast on a 節 day before the exact moment is still last month.
- **The 子時 day.** Between 23:00 and 24:00 the day stem (六神), the 旬空 and the day branch can all change; say which applies.
- **Patterns before strength.** 六沖, 反吟, 游魂 never decide alone (劉 p.47–48, 65; 王 p.36).
- **A changed line acting on other lines.** It acts only on its own moving line; only 日 and 月 reach it (劉 p.53–54).
- **A static line acting on a moving one.** It cannot (劉 p.53).
- **The wrong 用神 for a relative.** It is the relation **to the asker** (the asker's wife = 妻財), not to the diviner.
- **伏神 from the 變卦.** Never; always from the palace's pure hexagram (易谷 p.10).
- **One date.** Give candidates and a window; several old cases fit their rule only after the event (劉 p.159–160).
- **Recasting** to get another answer. One question, one cast.
- **李's rules as the standard.** His 世-for-everyone, 病藥 and 神煞 are his school's; label them.

## 8. Delivery, reading policy

- **Results, not technique** (`../SKILL.md` "Presenting the answer"): "yes, but slowly — the money is there, it is held up
  for now, and the likeliest days are the next 辰 days", not "財 旬空, 原神 動 化進". No 用神 / 世應 / 卦 vocabulary, book names or
  citations unless the user asks how, or another method contradicts on something that matters. Echo the moment used (date,
  time, place), the cast (the six values or the numbers) and the pillars, and say when a variant would change the reading (a
  節 or 子時 boundary, a two-用神 choice).
- **Answer the question asked**: the outcome, how it develops (what the moving lines do), who helps or hinders (the 原神 / 忌神
  as people or things, the 應), and when.
- **Reading policy** (`../SKILL.md`): illness, death, birth, lawsuits and money are answered from the books' rules at their
  own confidence — "果於本日死", "必被革職", "後於亥月生一男孩" are the books' verdicts, reported as what the cast reads, neither
  softened nor made more certain. Every reply ends with a short reference-only reminder; health questions add: consult a
  doctor or a qualified medical professional; legal and financial decisions: a lawyer or financial adviser. **A cast never
  chooses or delays treatment**: 劉 (p.93–94) tells how his grandfather drank decoctions chosen by the cast's 五行 until he had
  to be operated on, and warns against it; the old "官 金 → moxa, 官 木 → acupuncture …" rule is theory only. 王's remedies
  (化解, p.4) and 李's 策劃解化 (chunks 30–36) are recorded as their claims; the skill does not prescribe remedies. Crisis
  referral first if someone seems at risk. Another person's private matters (health, fidelity) need their consent.

## 9. Gaps

- **Missing classics**: the 黃金策 千金賦 直解 and topic 卷 of 卜筮正宗 (the library copy has only its opening 卷), 《火珠林》,
  《黃金策》 / 《斷易天機》 as a separate text, 《易冒》, 《易林補遺》, 《易隱》, 《卜筮全書》, 京房《京氏易傳》, 尚秉和《周易古筮考》,
  朱熹《易學啟蒙》, and 高島易斷 下冊 (離 → 未濟). The positions of 易冒, 易林補遺 and 卜筮全書 are known through 增刪 (李我平's notes),
  正宗 (辟諸書之謬) and 劉 (`../book-notes/MISSING-BOOKS.md`).
- **Classic texts are web transcriptions** without page images (增刪 from Wikisource, 正宗 from quanxue.cn in simplified
  characters); their doubtful readings are listed in the two book notes and in the case notes of
  `.cache/liuyao-extract/classics-cases.json`.
- **Proposed completions**: the five-grade 旺相休囚死 (both classics grade only 旺相 against 休囚), its 季月 row
  (`references/strength.md` §2) and the 六合卦 list (computed; 劉 lists none) are derived, not printed.
- **Scepticism in the main source**: 劉 ends with four objections to the system (p.159–163: verdicts against the weight of the
  factors, an inconsistent 納甲 order, a mechanical branch → element scheme, contradictions such as 巳申 both 刑 and 合) and
  "占之而時有不驗是絕對的，占之而能得驗只是相對的" (p.170). Practitioners' books (增刪, 正宗, 王, 李) report almost every case as
  fulfilled; 增刪 at least prints its own misreadings (開煤 家人→益: no coal for years) and drops rules it could not confirm.
- **Disagreements** D1–D19 (§6): defaults chosen, alternatives exposed.
- **Book errors** found while checking the charts: `references/examples.md` §5.

## 10. Reference index

| File | Contents |
|---|---|
| `references/casting.md` | What a cast needs; three coins (key, probabilities, 王's worked throw); yarrow; 李's three numbers and page numbers; the 梅花 time and image casts (梅起爻斷); a given hexagram; who casts, remote asking, recasting; 月建 by 節, 日辰, 子時, year and hour; the question; commands; defaults |
| `references/chart.md` | Reading a printed chart; elements; the 納甲 table; 八宮, 世 and 應 with the flip rule; **the 64 hexagrams by palace** (lines, 世應, 伏神, 卦身, 六沖 / 六合); 六親 table; 六神 table; 旬空 table; 伏神 and 飛神 (relations, coming out); 卦身, 世身, 間爻; setting up by hand; worked set-ups |
| `references/strength.md` | Order of judgement; day v. month; 旺相休囚死 by month; 月建, 月合, 月破 (真破, 實破, 合破); the day: 合起, 絆住, 暗動 v. 日破, 沖散; year and hour; 旬空 and its kinds; the twelve stages, 墓 (增刪's 三墓), 絕, the cautions, 絕處逢生, 避空; a strength checklist |
| `references/moving-lines.md` | Who acts on whom; 回頭生 / 克; 化進 / 化退 with 增刪's four kinds and 易冒's three; 化長生 / 旺 / 墓 / 絕 / 空 / 破; 化沖 (爻反吟, only 巽 ↔ 坤), 伏吟, 化合; the five 爻沖 and four 爻合; one 六親 turning into another (by topic); several moving lines; 獨發, 獨靜 |
| `references/patterns.md` | 六沖卦 and 六合卦, transitions, 合冲; 反吟 (爻 and 卦, both schools); 伏吟 (full list, book error); 游魂 / 歸魂; 三合局 (who may join); 三刑, 六害; line-level 合 / 沖; 內卦 v. 外卦; disagreements |
| `references/yongshen.md` | Order of reading; **the full topic → 用神 table**; self, others, proxies, 李's 世 rule; 持世; 用神兩現 (both orders, cases); no 用神 → 日月 or 伏神; 原神 / 忌神 / 仇神 with can / cannot lists; too weak, too strong |
| `references/topics.md` | The books' rules for weather, contests, wealth, ways of seeking money, trade, travel, someone away, lost things and theft, exams, work and office, marriage (with 六神 character), lawsuits, illness (policy first), birth, the household (何知 verses), markets |
| `references/timing.md` | Scale (near by day and hour, far by month and year); 王's 19 rules with their cases; 劉's timing rules; 增刪's 進 / 退 timing; choosing among candidates; 李's 病藥 timing |
| `references/symbols.md` | 六親 and 六神 meanings; line positions (people, body, places); trigrams and palaces as places, dangers, organs, directions; 四庫, 四敗, 四馬, 桃花; 李's 神煞 table; 納音 |
| `references/examples.md` | Twelve book cases step by step (exam, office, hidden money, two 用神, documents, a parcel, a returning husband, deaths, a birth, a lost ID, weather); ~65 more cases by topic with outcomes and 15 from the classics; 李's casts; book errors; the test set |
| `references/zhouyi-reading.md` | Reading a cast by the 爻辭 as 高島易斷 does: what the book is; casting (yarrow; his one-line practice); which text by number of moving lines (高島 editors v. 朱熹); his reading steps; timing by line and 消息卦; doing it with the 梅花 module's texts; beside the 納甲 chart; 27 cases with outcomes and the book's flags |

## 11. Sources

| Tag | Work | Local file |
|---|---|---|
| 增刪 | 野鶴老人《增刪卜易》 (1690; 李文輝 增刪), Wikisource transcription, cited by 卷 / 章: 月將章16 and 日辰章17 (D3, D4, D6), 動散章23 (D5), 三刑章21 (D13), 生旺墓絕章又26 (D14), 題頭總注又26 (身 = 世, D1), 應期總注又26 (再占), 飛伏神章28 (D9), 進神退神章29 (D12, kinds), 兩現章32 (D7), 千金賦34 (卦身 "不驗者身位", 避空), 用神章8 (D8), 六合章19 (D10), 反伏章25 (D11), 旬空章26 (多占, D16) | `.cache/text-cn/liuyao/wikisource-增刪卜易.txt` (original `~/Desktop/newBooks/wikisource/wikisource-增刪卜易.txt`; note `../book-notes/liuyao/yehe-laoren-zengshan-buyi.md`) |
| 正宗 | 王洪緒《卜筮正宗》 (1709), quanxue.cn transcription (opening 卷 only), cited by web 章 / section: 以錢代蓍法 05; 安月卦身訣 09, 卦身喜忌訣 14 (D1); 月破定例 17; 十八論 (反吟卦定例 D11, 變出進退神論 D12, 旬空論 D6, 原忌仇神論 避空, 卦有驗不驗論 D16); 辟諸書之謬 (世身, 應為他人 D8, 月破旬空 D6, 互卦); 十八問答 第01問 (D3), 第04問 (D10), 第14問 (D13), 第17問 (D7) | `.cache/text-cn/liuyao/quanxue-卜筮正宗.txt` (original `~/Desktop/newBooks/quanxue-卜筮正宗.txt`; note `../book-notes/liuyao/wang-hongxu-bushi-zhengzong.md`) |
| 劉 | 劉大鈞《納甲筮法》 (齊魯書社 1995); printed pages (PDF = +7): recasting p.157–158; 變卦 世 error p.133–134; interaction p.53–54; patterns p.47–48, 65; treatment warning p.93–94; objections p.159–163, 170 | `.cache/text-cn/liuyao/667006961-刘大钧-纳甲筮法.ocr.txt` (original `~/Desktop/newBooks/六爻/667006961-刘大钧-纳甲筮法.pdf`; note `../book-notes/liuyao/liu-dajun-najia-shifa.md`) |
| 王 | 王虎應《六爻預測自修寶典》 (c. 2004); PDF pages: remedies p.4; 六親 of the 變卦 p.12; month by 節 p.22; 游歸 p.36 | `.cache/text-cn/liuyao/522854944-六爻預測自修寶典.txt` (original `~/Desktop/newBooks/六爻/522854944-六爻預測自修寶典.pdf`; note `../book-notes/liuyao/wang-huying-liuyao-yuce-zixiu-baodian.md`) |
| 易谷 | 易谷《六爻》講義 (course notes, c. 2020); PDF pages: 伏神 p.10; 六親 p.30, 41 | `.cache/text-cn/liuyao/742438446-六爻.txt` (original `~/Desktop/newBooks/六爻/742438446-六爻.pdf`; note `../book-notes/liuyao/yigu-liuyao-jiangyi.md`) |
| 李 | 李鵬《六爻快速推斷法》函授教程 (1999); chunks: 梅起爻斷 4–7; 世 rule 12–14; 策劃解化 30–36 | `.cache/text-cn/liuyao/549851990-六爻快速推断法-函授教程.txt` (original `~/Desktop/newBooks/六爻/549851990-六爻快速推断法-函授教程.doc`; note `../book-notes/liuyao/li-peng-liuyao-kuaisu-tuiduanfa.md`) |
| 高島 | 高島吞象《高島易斷》上冊 (北京圖書館出版社 1997; 王治本 translation 1901); PDF pages | `.cache/text-cn/liuyao/682330441-高岛易断易经活解活断800例-上.ocr.txt` (original `~/Desktop/newBooks/六爻/682330441-高岛易断易经活解活断800例-上.pdf`; note `../book-notes/liuyao/gaodao-tunxiang-gaodao-yiduan-shang.md`) |
| spec | `.cache/liuyao-spec.md` (the merged recipe, disagreements D1–D19, checks against the printed charts; not a book) | `.cache/liuyao-spec.md` |
