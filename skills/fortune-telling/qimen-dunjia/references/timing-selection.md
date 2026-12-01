# Qi Men Dun Jia — Choosing Times and Directions (遁甲擇時 · 擇方)

> **Use this file when** the user wants a good time and/or direction for an action (a trip, a meeting, a launch,
> a move, signing, an exam, asking for help) and you can run the engine's `qimen` command over a range of hours.
> It turns the books' rules (急則從神緩從門, 三奇吉門, 四吉神, 避五不遇時/入墓/空亡/擊刑…) into an algorithmic
> checklist you can apply hour by hour, plus day-level filters and output wording.
> For reading a single question chart use `method.md`; topic 用神 are in `topics.md`.

## Contents
1. Principles from the books
2. Inputs and setup
3. Stage A — day filters (optional)
4. Stage B — hour-level filters (reject / penalise / bonus)
5. Stage C — palace (direction) scoring within each hour
6. Stage D — personalisation (日干, 年命)
7. Stage E — ranking and output
8. Emergency rule: 急則從神
9. Reference tables (五不遇時, 時墓, 天輔時 and the three 甲 hours, 玉女守門, 門 by purpose, 四吉神, compass sectors,
   day quality, hour-stem purpose fit, 四時通用八門, 孤虛, 刑德開闔, 外應 omen lore: 九星值時, 三奇到宮, 路應, 動應)
10. Worked illustration (唐頤 趨吉避凶 hour tables)
11. Variants and open issues
12. Pitfalls and ethics
13. Sources

---

## 1. Principles from the books

- **急則從神，緩從門** (烟波釣叟歌; 張志春; 唐頤 吉凶占斷): in an emergency, go toward the 值符; with time to
  plan, choose by the gates (and 奇, stars, deities).
- **Order of importance:** 吉門 first, then 吉星 and 三奇, deities as auxiliary support (張志春; 唐頤 吉凶占斷:
  "在門、星、神三者中，吉門最重要"). "Gate without 奇" (得門不得奇) is usable; "奇 without gate" (得奇不得門)
  is not; neither, but a 吉格 → usable; a 凶格 → not (張志春; 李羽宸).
- **First avoid bad hours, then pick the best direction** within an acceptable hour (張志春 缓從門 ①②).
- **Strength decides:** a good gate/奇 must be 得時得地 (旺相 by month and supported by its palace) to be "truly
  good" (張志春 ③).
- **Fit the act:** the "right" gate depends on the purpose — debt collection may use 傷門, funerals 死門
  (張志春; 李羽宸 八門使用).
- **主客:** acting first (客) suits 五陽時 and 反吟; waiting (主) suits 五陰時 and 伏吟 (法竅; 張志春 開悟). Other
  主客 signals that can disagree with this one: the three 甲 hours (§9.3), 刑德開闔 by the hour's star (§9.12).
- **Exact direction:** 法竅 例言: a 吉格 in 正東 means *due east*; 「若稍偏則非真正方位」. Advise the centre of the
  sector (§9.7), not its edge.
- **Relativity:** a good time raises odds; it doesn't guarantee results; preparation matters more (張志春 吉凶的
  相對性; 開悟 on 擇吉 as folk custom).

## 2. Inputs and setup

| Input | Notes |
|---|---|
| Purpose / activity | maps to a preferred gate (§9.5) and to 主/客 stance |
| Candidate window | e.g. "next 7 days, 08:00–20:00"; enumerate every 時辰 (2-hour block) |
| Location(s) | the starting point for directions (立太極 at where the person is when setting out, 李羽宸) and the time zone; local clock time (張志春 開悟) |
| Destination bearing (optional) | if the destination is fixed, check whether its sector is acceptable instead of choosing freely |
| Person(s) | 年命 (birth year) of the main actor(s); optionally gender for 陰盤 kinship rules |
| Hard constraints | business hours, travel schedules, medical/legal appointments — these always win |
| Engine settings | same 盤系 (陽/陰盤), 排盤法, 局 method, 子時 convention for every hour; report them |

Run the engine's `qimen` command once per 時辰 at the block's midpoint (巳時 runs 09:00–11:00 → cast 10:00), so
that clock rounding never lands you in the neighbouring hour. For each hour keep: four pillars, 遁/局, 旬首, 值符 (star + palace), 值使 (gate + palace), void
branches/palaces, 馬星 palace, and per palace: 天盤 star, 天盤 stem(s), 地盤 stem(s), gate, deity, engine-flagged
patterns.

## 3. Stage A — day filters (optional)

Apply only if the user can choose the day.
1. **Day 干支 quality** (張志春 開悟; 符應經 遁甲擇日, 全書 p.84): prefer 寶日 (stem generates branch, e.g. 甲午,
   戊申, 癸卯; 上吉), 義日 (branch generates stem, e.g. 甲子, 己巳, 癸酉; 次吉), 和日 (same element, e.g. 丙午, 壬子,
   庚申; 次吉); avoid 伐日 (branch 克 stem, e.g. 己卯, 丙子, 癸未, 壬辰; 凶). **CORRECTION:** 制日 (stem 克 branch, e.g.
   甲戌, 庚寅, 癸巳, 己亥) is only **中平** (neutral) in the Song 符應經, which lists 寶/義/制/和 as usable and 伐 as the
   one to avoid; 張 groups 制 with 伐. Default: neutral, mention 張's stricter view.
2. **Ground-breaking / building** (李羽宸): avoid the 太歲 direction for digging and days clashing the 太歲; avoid
   days whose stem 克s the year stem.
3. **陰盤 question-chart method** (李羽宸): if the user asked "which day?", cast the question chart, find the palace
   with the best combination for the purpose, and prefer days whose stem equals that palace's 天盤 stem (then its
   地盤 stem); avoid choosing the casting day itself.
4. **日家奇門 day board** (`cn qimen-select --scope day`, or `cn qimen --scope day` for one date). 法竅 論日奇法
   builds the board from the day pillar (符 follows the day stem, 使 the day branch; 冬至 → 陽 1/7/4, 夏至 → 陰
   9/3/6, one 元 = 4 terms) and says 「日有吉有凶，咸如時遁之法」: judge a day's directions exactly as an hour's
   (吉門 + 奇 + 吉神, no 迫/墓/刑/空). 全書 likewise: 「三吉門到方便出入行事吉」. The scan applies the stage C palace
   exclusions and scoring to each day and only the board-level day checks (伏吟/反吟, 值符擊刑); the hour-only
   filters (五不遇時, 天網, 天顯, 時墓, 玉女, 五陽/五陰) are not used. Then choose the 時辰 within the best day(s) with
   the normal hour scan — 「日吉不如時吉」: the hour decides, the day only tips a close call. The separate
   全書/唐頤 120-局 日家奇門 (休門 by 3-day blocks, nine stars 太乙…, 黃黑道, 喜神) is not computed, nor is the folk
   四時通用八門 daily 休門 table (§9.9).
5. Folk almanac systems (通書, 黃道/黑道) are outside 奇門; 李羽宸 suggests combining them, 張志春 cautions that
   almanac lore is partly spurious. Mention only if the user asks. If a user cites a 通書 conflict (太歲, 三煞 …),
   法竅 (論選擇神煞 p.91–92, quoting 奇門大成) says 奇門 selection need not fear them when a 吉門 and a **天盤** 奇 are
   present (a 地盤 奇 does not carry that weight). Present this as the tradition's own claim.
6. **Not 奇門 rules:** 唐頤 轉運 ch.2 (p.63–66) prints an 八節 神煞 cycle (太歲, 獨火, 喪門, 勾陳, 官符 … run by 五虎遁)
   and 七星值日 忌時 as "推斷方法". They are almanac lore; don't add them to the scan or treat them as book rules.

## 4. Stage B — hour-level filters

For each candidate hour, compute flags. **R = reject, P = penalise, B = bonus.**

| # | Check | How to compute | Flag | Source |
|---|---|---|---|---|
| B1 | **五不遇時** | hour stem 克s day stem with the same polarity (table §9.1) | **R** — "even with 奇門 do not use" | 張志春; 法竅; 唐頤; 全書 |
| B2 | **時墓 (時干入墓 hour)** | hour pillar ∈ {丙戌, 戊戌, 丁丑, 己丑, 壬辰, 癸未} | P (strong) | 全書 lists 戊戌 壬辰 丙戌 癸未 丁丑; 唐頤 adds 己丑; 法竅 gives "墓開" exceptions |
| B3 | 時干入墓 on the board | 天盤 hour stem sits in its 墓 palace (`method.md` §7.3) | P | 張志春 |
| B4 | **伏吟** (stars/gates home) | engine flag; every 六甲 hour in 轉盤 | P — avoid initiatives; OK for collecting, staying, defence | 張志春; 李聖湘 |
| B5 | **反吟** | engine flag | P for long-term/stable matters; acceptable for quick, active (客) moves | 張志春; 李聖湘 |
| B6 | **天輔時 / 天顯時** | table §9.3 | **B**, and cancels the B4 伏吟 penalty — **except the 仲甲 hours** (B12) | 法竅; 唐頤; 張志春 |
| B7 | 天網 | 六癸 hours (癸酉 癸未 癸巳 癸卯 癸丑 癸亥) per 法竅 (defined on its flying board); **天網四張** = 癸亥 hour of the 甲寅 旬 (張志春: only 癸加癸) | P; 天網四張 → R | 法竅; 張志春; 唐頤 (variant) |
| B8 | 值符 擊刑 | 天盤 值符儀 lands in its 刑 palace (`method.md` §7.4) | P (strong) | 法竅; 張志春 |
| B9 | 伏干/飛干格 | 天盤 庚 over 地盤 日干 (伏干/日格), or 天盤 日干 over 地盤 庚 (飛干) | P (strong) — the actor is "under the blade"; 法竅: not a reject when a 三吉門 and 旺相 palace are present | 張志春; 唐頤 轉運換命; 法竅 論庚丙格 |
| B10 | 時格 / 歲格 / 月格 | 天盤 庚 over 地盤 時/年/月 stem | P (same 法竅 softening) | 張志春; 法竅 |
| B11 | 五陽時 vs 五陰時 | hour stem ∈ {甲乙丙丁戊} = 陽 | for active/客 purposes B to 陽, P to 陰; for defensive/waiting purposes the reverse | 法竅; 張志春 開悟; 唐頤 |
| B12 | **The three 甲 hours** (仲/孟/季甲; 三甲合) | the 甲 hour that 合s the day stem (§9.3). **仲甲** = 甲子 on 甲/己 days, 甲午 on 丙/辛 days; **孟甲** = 甲寅 on 戊/癸, 甲申 on 乙/庚; **季甲** = 甲辰 on 丁/壬, 甲戌 on 甲/己 | **CORRECTION.** 仲甲: no bonus; P for initiatives, B only for withdrawal/escape (符應經 「關格刑德在門…利以逃亡」; 唐頤's tables print it on these hours). 孟甲: B for defensive/主 purposes. 季甲: B for active/客 purposes. 法竅 論三甲合 instead calls the 甲/己-day 甲子 hour good for everything — mention it as the minority view | 符應經 (全書 p.81); 唐頤 趨吉/轉運; 法竅 p.45 |
| B13 | 玉女守門 | table §9.4 (值使 gate lands on 地盤 丁) | B for celebrations, romance, private agreements | 張志春; 法竅 |
| B14 | 威德之時 | 六丙 (威) and 六甲 (德) hours | B for acting as 客 | 法竅 |
| B15 | Hour-stem purpose fit (時加六X) | table §9.10 | soft P/B by purpose | 全書 p.42–44; 法竅 p.78–79 |

**Which plate supplies the 三奇** (法竅 論五陽時/五陰時): in a 陽 hour use the 天盤 三奇 with the 吉門; in a 陰
hour use the 地盤 三奇. Most modern books (張志春, 唐頤) simply use the 天盤 奇 — record which convention you used.

**Whole-hour "stay put" outcomes** (唐頤 趨吉避凶 hour tables): many hours carry 「宜守戶不出」 (better to stay in)
or 「無奇門可出」 (no 奇+門 direction at all); others carry 「天輔釋罪時」 or notes on whether the 值符 star and hour stem
are 吉/凶 (「宿凶干吉」). Report the first two as named hour outcomes when no palace survives Stage C.

## 5. Stage C — palace (direction) scoring within each hour

Score each of the 8 outer palaces (中5 has no direction; ignore it — its symbols are lodged per the engine).

### 5.1 Exclusions (any → palace unusable)
- Palace void (旬空 of the hour; in corner palaces both branches count unless you apply 陽與陽比/陰與陰比 —
  `method.md` §7.1). 法竅 adds that travel especially fears 空亡.
- **門迫**: the gate 克s the palace (開/驚 at 3,4; 休 at 9; 生/死 at 1; 傷/杜 at 2,8; 景 at 6,7). "A good gate
  that 迫s cannot succeed."
- **三奇入墓**: the only 奇 present is in its tomb (乙 at 坤2 or 乾6; 丙 at 乾6; 丁 at 艮8 — `method.md` §7.3) —
  法竅: even with a 吉門, do not use.
- **擊刑** on the 天盤 儀 in that palace (`method.md` §7.4).
- **Severe 凶格** in the palace: 伏宮格 (庚 over the 地盤 值符儀), 飛宮格 (值符 over 地盤 庚), 大格 (庚+癸),
  刑格 (庚+己), 太白入熒 (庚+丙), 熒入太白 (丙+庚), 青龍逃走 (乙+辛), 白虎猖狂 (辛+乙), 朱雀投江 (丁+癸),
  螣蛇夭矫 (癸+丁) (張志春; 唐頤 轉運換命; 李羽宸). For "catching/stopping" purposes 庚 patterns are allowed
  (`method.md` §7.6).

### 5.2 Scoring (agent heuristic built from the books' priority order)
| Component | Points | Notes |
|---|---|---|
| Gate = 開/休/生 | +4 | 三吉門 |
| Gate = the purpose's own gate (§9.5) if not 開休生 | +3 | e.g. 景門 for exams/publicity, 傷門 for debt collection |
| Gate = 杜/景 (中平) not matching purpose | 0 | |
| Gate = 傷/驚/死 not matching purpose | −4 | |
| 奇 present (乙/丙/丁 on the plate per §4 convention) | +2 | with a 吉門 it's the classic "合" (唐頤: 開與日合 = 開+乙, 休與月合 = 休+丙, 生與星合 = 生+丁) |
| 吉格 in palace (青龍返首 戊+丙, 飛鳥跌穴 丙+戊, 九遁, 三詐, 奇儀相合 with 吉門, 三奇升殿, 奇遊祿位, 欢怡/相佐) | +2 each (cap +4) | 張志春 吉格 list; 法竅 |
| 吉神 (太陰, 六合, 九地, 九天; 值符) | +1 | match tactic (§9.6) for +1 more |
| 凶神 (白虎, 玄武, 螣蛇) | −1 | 李羽宸 lists them among things to avoid |
| 吉星 (天心, 天任, 天輔, 天禽; 天冲 lesser) | +1 | big matters weigh stars more ("大事看星", 張志春) → +2 |
| 凶星 (天蓬, 天芮, 天柱; 天英 minor) | −1 | |
| Gate 旺相 by month (`method.md` §5.1) | +1; 休囚死 −1 | "得時" |
| Palace generates gate (宮生門) | +1 | "得地"; 門生宮 also acceptable (張志春 門宮和義) |
| Palace 克s gate (受制) | −1 | good gate weakened (but 唐頤's tables still list such palaces as 吉方) |
| 馬星 in palace | +1 for travel/speed | 張志春 |
| 3 吉 of a kind together: 奇 + 吉門 + 吉神 (三奇之靈) | +2 | 張志春 |
| 奇 by palace (三奇臨宮, `patterns.md` §6.8) | +1 升殿/祿/旺 palace; −1 損/折足/投江 palace | 法竅; 全書 |
| 奇 by time of day | tie-break: 乙 a daytime 奇, 丙 a night 奇, 丁 both | 法竅 論三奇旺衰 p.91 (p.92 says 乙 「尤利於夜」 — the book contradicts itself; keep it a tie-break) |

**Minimum to recommend:** a 吉門 or purpose gate, no exclusion, total ≥ 6 (tune per use). Mark "得門不得奇" vs
"門奇俱得".

## 6. Stage D — personalisation

For each surviving (hour, palace):
1. **Relation to the actor** (秘笈 占出行; 張志春 ch.7): compare the palace element with the 日干 palace (or, for a
   chosen future day, the stem of *that* day on the hour's chart) and the 年命 palace:
   - palace generates the actor's palace, or 比和 → +2;
   - actor's palace 克s the palace → +0 (workable with effort);
   - palace 克s the actor's palace → −3 (and → reject if the palace also has a bad gate/格: "大凶").
2. **Actor's own palace health:** if the 日干 or 年命 palace is void, tombed, punished, or under 伏干/飛干格 at that
   hour → penalise the whole hour for that person (李羽宸: avoid hours where the 日干 palace holds 白虎/螣蛇/玄武;
   遁甲演義 via 張志春: a bad 年命 palace spoils even good gates).
   The engine applies items 1–2 when `qimen-select` gets `--birth DATE … --sex m|f` (or `--birth-year Y --sex`):
   日干 +2 / −3 and 年命 +1 / −2 for the relation, 克 + 凶門 → excluded; palace health 空亡/入墓/擊刑 −2, 門迫 −1,
   吉門 +1 / 凶門 −1, 日干 with 白虎/螣蛇/玄武 −1; the 行年 (全書 rule) only 空亡/入墓 −1. 擊刑 uses the native's own
   branch (張志春 開悟 pp.122–123: 丁丑日 丁 in 坤 → 丑未刑), which equals the 六儀擊刑 for 甲 natives (開悟 pp.404–405).
   Book check: 秘笈 占出行 p.31 「有吉門、吉格來生日干之宮者，往必大利…與日干比和者，亦利…凶門、凶格來沖克日干者，大凶。若臨空亡、
   入墓之方，或日干年命刑、墓、空亡方位者，不利」; 李羽宸 用事時辰擇吉 (printed p.143): 「忌諱日干宮內與白虎、腾蛇、玄武三大凶神同宮」;
   全書 遁甲神機賦 p.21–22: 「若命入囚死刑克之宮，而又加以惡星，雖所謀事合生開吉門，終不為美」.
3. **Several people:** score per person; prefer hours acceptable for all main actors (李羽宸 for moving house: the
   heads of household's 年命 palaces must be clean and mutually generating).
4. **Fixed destination:** if the destination's compass sector is fixed, only that palace matters; if it is bad,
   李羽宸's "行為風水" tradition suggests first setting out briefly toward a good-gate direction — present only as a
   folk practice (see `topics.md` §11).

## 7. Stage E — ranking and output

1. Drop rejected hours; rank remaining hours by (best palace score + hour bonuses − hour penalties).
2. Report the top 3–5 options, each with: date and 時辰 range (local time), direction(s) with compass sector,
   the reason codes (gate, 奇, 格, deity, strength, relation to the person), and any caveats (e.g. "伏吟 hour —
   fine for quiet tasks").
3. Give one fallback (the best hour that fits the user's hard constraints even if mediocre) and say why it is weaker.
4. If no hour passes: say so plainly — 唐頤's tables label such hours "宜守戶不出" (better to stay put) — and suggest
   widening the window, or applying 急則從神 if urgent.

Pseudo-code:
```
for hour in window_hours:
    chart = qimen(hour_midpoint, settings)
    hflags = hour_filters(chart, day_pillar)          # §4
    if "R" in hflags: continue
    best = []
    for p in chart.palaces where p.position != 5:
        if excluded(p, chart): continue              # §5.1
        s = palace_score(p, purpose, month_branch)   # §5.2
        s += person_adjust(p, chart, actors)         # §6
        best.append((s, p))
    total = max(best).score + hour_bonus(hflags) - hour_penalty(hflags)
    candidates.append(hour, total, top palaces, reasons)
return top_k(candidates)
```

## 8. Emergency rule — 急則從神

When there is no time to choose (sudden danger, must leave now): move toward the palace of the **天盤 值符** (the
值符 star's current palace) or the **地盤 值符** (the palace holding the hour's 旬首儀) (烟波; 張志春; 唐頤).
唐頤 轉運換命 also lists the 值使 palace among "noble" directions.
Example (張志春 開悟): 2001-08-29 甲子日 丙寅時, 處暑上元 陰1局, 甲子旬 值符 天蓬; 丙 sits in 3 → 天盤 值符 to
震3 (east); 地盤 戊 in 1 (north) → flee east or north.
Safety note for the agent: real emergencies go to emergency services and the safest exit; mention 急則從神 only as
tradition and never in place of practical safety advice.

## 9. Reference tables

### 9.1 五不遇時 (hour stem 克s day stem, same polarity)
| Day stem | Hour | | Day stem | Hour |
|---|---|---|---|---|
| 甲 | 庚午 | | 己 | 乙丑 |
| 乙 | 辛巳 | | 庚 | 丙子 |
| 丙 | 壬辰 | | 辛 | 丁酉 |
| 丁 | 癸卯 | | 壬 | 戊申 |
| 戊 | 甲寅 | | 癸 | 己未 |
(張志春 神奇之門, 開悟; 唐頤 吉凶占斷 derivation. 唐頤 轉運換命's printed list has errors — "甲日遇庚辛時" and "辛日
遇丁丑時"; 丁丑 cannot occur on a 辛 day, so use 丁酉. Rule check: hour stems of a 甲/己 day run 甲子…乙亥, etc.)
Algorithm: hour stem 克 day stem AND both 陽 or both 陰.

### 9.2 時墓 hours
丙戌, 戊戌 (火/土 墓 戌) · 丁丑, 己丑 (墓 丑) · 壬辰 (墓 辰) · 癸未 (墓 未).
(全書 omits 己丑; 唐頤 includes it.) 法竅 "墓開": e.g. a 丙戌 hour whose 天盤 丙 reaches 巽 (辰 clashes 戌) is
considered opened; also opened in a 辰 month/day — treat as a reduced penalty.

### 9.3 天輔時 / 天顯時 (good even though 伏吟) and the three 甲 hours
| Day stems | 法竅 論天輔時 | 唐頤 轉運換命 天輔時 | 張志春 天顯時格 | 符應經 三甲 |
|---|---|---|---|---|
| 甲, 己 | 己巳 and 甲子 | 己巳 | 甲子, 甲戌 | 甲子 = 仲甲 (刑德在門); 甲戌 = 季甲 (利客) |
| 乙, 庚 | 甲申 | 甲申 | 甲申 | 孟甲 (利主) |
| 丙, 辛 | 甲午 | 甲午 | 甲午 | 仲甲 (刑德在門) |
| 丁, 壬 | 甲辰 | "甲戌" (impossible on a 丁/壬 day — misprint for 甲辰) | 甲辰 | 季甲 (利客) |
| 戊, 癸 | 甲寅 | 甲寅 | 甲寅 | 孟甲 (利主) |
Good for taking office, audiences, money, travel, moving, marriage; "even the guilty find pardon" (法竅).
Consensus hours: 乙庚→甲申, 丙辛→甲午, 丁壬→甲辰, 戊癸→甲寅; for 甲己 days the sources split (己巳 / 甲子 /
甲戌).
**The same 甲 hours under 符應經 (全書 p.81):** 仲甲 = 「關格，刑德在門」 — whoever moves first loses, don't go out,
good only for escape; 孟甲 = 陽氣在內 — hold and defend (利主); 季甲 = 陽氣在外 — move (利客). 唐頤's 陰遁 and 陽遁 hour
tables print 「刑德在門，主客不利，利以逃亡」 on exactly the 甲子 and 甲午 hours (e.g. 趨吉 p.39, 陰9 甲子). 經典 卷一
swaps the labels (「孟甲刑門…仲甲陽內」), and 經典 卷十一 splits each 甲 by 陽星/陰星 (開闔).
**Default scoring:** 甲申, 甲寅, 甲辰, 甲戌 and 己巳 on their days → bonus (孟 for defensive, 季 for active purposes);
甲子 on 甲/己 days and 甲午 on 丙/辛 days → **no bonus**, quiet or withdrawal purposes only, and say that 張/法竅
would rate them good. The engine's `qimen-select` follows this default: +2 天顯 (and no 伏吟 penalty) for the 孟/季甲
hours with a `0 孟甲 利主` / `0 季甲 利客` hint; `0 刑德在門 (仲甲)` and the 伏吟 penalty for the 仲甲 hours, except with
`--purpose hide`, which keeps the +2. `qimen` lists the class in `globalPatterns` after 「天顯時格」.

### 9.4 玉女守門 hours (值使 lands on 地盤 丁)
甲子旬 庚午 · 甲戌旬 己卯 · 甲申旬 戊子 · 甲午旬 丁酉 · 甲辰旬 丙午 · 甲寅旬 乙卯 (張志春; 法竅 gives the same
hours for 冬至上元). Good for celebrations, romance, private agreements. Confirm on the board (值使 palace has 地盤
丁) because 局/board type can matter. 法竅 論玉女守門 states it as a rule of the board: at these six hours of
冬至上元 the 值使, counted through the nine palaces, reaches the 地盤 丁 palace (兌7) — the engine's 法竅飛盤 reproduces all
six (`paipan-rules.md` §5.3).

### 9.5 Gate by purpose
| Gate | Use for | Avoid for |
|---|---|---|
| 開門 | travel, expeditions, opening a business/office, job seeking, taking up a post, visiting superiors, public announcements | secret or concealed matters (李羽宸) |
| 休門 | meeting benefactors/officials, requests, marriage/relationships, rest and leisure, informal business | executing judgments (張志春) |
| 生門 | money, investment, negotiation of deals, property, job seeking, seeing a doctor, planting | — |
| 景門 | exams, interviews, publicity, performances, contracts, visas, banquets, meetings | — |
| 杜門 | hiding, privacy, avoiding pursuers, technical study | most other things |
| 傷門 | debt collection, competition/sport, hunting, negotiation (陰盤), recovering a vehicle | — (prone to conflict) |
| 驚門 | speeches, legal matters | most other things |
| 死門 | funerals, mourning, hunting | everything else |
(烟波 "欲求財利往生方，葬獵須知死路強，征戰遠行開門吉，休門見貴最為良", via 張志春; 李羽宸 八門使用方法;
李羽宸 八門擇吉: opening ceremonies → 開門 (or 景門 for entertainment/services), requests → 休門 or 值符, lawsuits →
驚門/開門, secret planning → 杜門, banquets/large events → 景門, debt/negotiation → 傷門, moving → 生門, weddings
→ 六合's palace, burial → 死門.)
**Classical variants (經典 卷二十 八門斷訣 p.75):** trade → 生門; long journeys and seeing officials → 開門; audiences
with the ruler → 休門; debt → 傷門; hiding → 杜門; arrests and lawsuits → 驚門 (arrests also 死門); proposals and
banquets → 景門. Lines that differ from the table: **休門 for seeking money** (「求財覓利奔休求」), **景門 for finding
people** (「尋人覓故須逢景」), **生門 for escaping danger and seeking office** (「避難求官生上去」). Offer them as variants.

### 9.6 四吉神 tactics (烟波; 唐頤 趨吉避凶)
| Deity | Tactic | Use |
|---|---|---|
| 九天 | 利於出擊 | take the initiative, launch, publicise |
| 九地 | 利於駐防 | hold ground, store, consolidate |
| 太陰 | 利於潛伏 | confidential plans, discreet approaches |
| 六合 | 利於撤逃 | withdraw, mediate, exit gracefully |
| 值符 | noble protection | emergencies, seeking backing |

### 9.7 Compass sectors (from the starting point)
| Palace | Direction | Bearing (°) | 24 山 |
|---|---|---|---|
| 坎1 | N | 337.5–22.5 | 壬 子 癸 |
| 艮8 | NE | 22.5–67.5 | 丑 艮 寅 |
| 震3 | E | 67.5–112.5 | 甲 卯 乙 |
| 巽4 | SE | 112.5–157.5 | 辰 巽 巳 |
| 離9 | S | 157.5–202.5 | 丙 午 丁 |
| 坤2 | SW | 202.5–247.5 | 未 坤 申 |
| 兌7 | W | 247.5–292.5 | 庚 酉 辛 |
| 乾6 | NW | 292.5–337.5 | 戌 乾 亥 |
(Each 山 = 15°, 3 per palace — 李羽宸 二十四山.) The direction is the first leg/bearing of setting out from where the
person is; for a distant destination the books use the destination's bearing.

### 9.8 Day-pillar quality examples (張志春 開悟; 符應經)
寶日 (干生支, 上吉): 甲午, 戊申, 癸卯 … · 義日 (支生干, 次吉): 甲子, 己巳, 癸酉 … · 和日 (比和, 次吉): 丙午, 壬子,
庚申 … · 制日 (干克支, **中平** per 符應經; 張 avoids): 甲戌, 庚寅, 癸巳, 己亥 … · 伐日 (支克干, 凶): 己卯, 丙子,
癸未, 壬辰 ….

### 9.9 四時通用八門 — a folk daily 休門 table (not computed; label it as such)
Independent of the 局 (唐頤 吉凶 「四時通用八門捷法」 p.428–429; 秘笈 「每日出行八門捷訣」 p.77 gives the same as a verse).
休門 sits in one palace for a block of days by day pillar:

| Days | 休門 | Days | 休門 |
|---|---|---|---|
| 甲子–丙寅 | 乾6 | 甲午–丙申 | 離9 |
| 丁卯–己巳 | 離9 | 丁酉–己亥 | 艮8 |
| 庚午–壬申 | 艮8 | 庚子–乙巳 (6 days) | 震3 |
| 癸酉–乙亥 | 震3 | 丙午–戊申 | 兌7 |
| 丙子–戊寅 | 艮8 | 己酉–辛亥 | 坤2 |
| 己卯–辛巳 | 兌7 | 壬子–甲寅 | 坎1 |
| 壬午–甲申 | 坤2 | 乙卯–丁巳 | 巽4 |
| 乙酉–丁亥 | 坎1 | 戊午–庚申 | 乾6 |
| 戊子–庚寅 | 巽4 | 辛酉–癸亥 | 離9 |

For an everyday outing, the books say go out by 開/休/生. They give only the 休門 position; don't derive the other
gates from it. This is a different system from the engine's `--scope day` board and from the 全書 3-day 日家 rule.

### 9.10 Hour-stem purpose fit (時加六X; full phrases in `patterns.md` §7.15)
A soft filter (B15) that complements B11: 乙, 丙, 丁, 戊 hours → small bonus for travel, office, trade, moving,
marriage; 己 hours → only private or discreet purposes; 庚, 辛, 壬 hours → penalise travel, office, lawsuits, marriage;
癸 hours → withdrawal and hiding only; 甲 hours → depends on the star on the hour (陽星 open, 陰星 closed) and on B12.
`qimen-select --factors hourstem` scores it ±1: +1 for 乙丙丁戊 hours with travel/job/exam/business/money/move/romance;
己 +1 hide, −1 publicity/job/exam/romance; 庚辛壬 −1 travel/job/exam/legal/romance; 癸 +1 hide, −1 active purposes;
甲 ±1 by the 值符 star (陽星 蓬任沖輔禽 / 陰星), not for hide.

### 9.11 孤虛 — sitting position for competitive purposes (traditional preference only)
經典 卷二十 孤虛法 (p.75; also 唐頤 吉凶): sit at (or approach from) the 孤 — the two void branches of the hour's 旬 —
and face the 虛, the opposite branches (甲子旬: 孤 戌亥 → sit NW, face 辰巳 SE). Scale: hour 孤 for ten people, day
for a hundred, month for a thousand, year for ten thousand; 「惟有時孤最驗」. Strength multipliers: 旺 ×10, 相 ×5, 休
×1, 囚 less, 死 half. Offer it only for `competition`-type purposes (games, debates, matches) as a tradition, and never
as an edge in gambling. `qimen-select --purpose competition --factors guxu` gives +1 to the palace holding the 虛
branches (the 孤 palace is already excluded as 空亡); the strength multipliers are not applied.

### 9.12 刑德開闔 — another 主客 signal (法竅 論陰陽刑德開闔 p.47)
- 開/闔 by the star on the hour: a 陽星 (蓬任沖輔禽) → 開 → act as 主; a 陰星 (英芮柱心) → 闔 → act as 客.
- 德 palace (sit there) and 刑 (strike toward), by 八節 triad: 冬至–大寒 德 坎, 卯刑酉 · 立春–驚蟄 德 艮, 辰刑戌 ·
  春分–穀雨 德 震, 午刑子 · 立夏–芒種 德 巽, 未刑丑 · 夏至–大暑 德 離, 酉刑卯 · 立秋–白露 德 坤, 戌刑辰 · 秋分–霜降
  德 兌, 子刑午 · 立冬–大雪 德 乾, 丑刑未.
- It can contradict B11 (五陽/五陰時). Record as a variant; use only when the user follows 法竅.

### 9.13 外應 omen lore — what the books say to watch for at the chosen hour
**Use when** a user asks what sign confirms a chosen hour, or asks about one of these classical omen entries. This is
folk omen lore. It does **not** feed Stages A–E: never pick or reject an hour by it. If someone asks, quote the entry
as the book's text and attribute it, grave outcomes included (deaths, suicides, miscarriage, fire), at the book's own
confidence (most entries are flat "主…"), and label it as omen lore.

**How the books use it**
- **九星值時** = the star that is **值符** for the hour, read against the hour's branch (唐頤 吉凶 p.133; 海天 p.104 「九星臨值符宮，輪值掌控權柄」).
  Each entry has two parts: a sign that appears **while you act** (為應: sounds, passers-by, animals, weather), and
  what follows **after acting** (作用後 in 經典版/秘笈; 造葬後 in 全書, which files the lists as building and burial
  hours) within 7, 20, 40, 60 or 100 days, or 1, 3 or 12 years. There are four witnesses of one text:
  經典版 卷二–三 pp.9–13 (prose) and 卷十七–十八 pp.64–69 (7-character verse, the same entries); 秘笈 pp.10–15 (prose,
  天蓬 missing) and pp.65–70 (verse); 全書 pp.48–56 (by hour, 「九星子時克應」…); 海天 pp.94–103 (a full modern copy).
  Small numeric variants exist (天蓬值戌: windfall in 10 / 60 / 80 days).
- **海天's method** (pp.104–105, 115): the omen tells you whether the chosen hour has "fired". If the 為應 sign shows,
  the outcome after acting is "certain"; if not, the hour stayed inert. He decodes signs by the star and trigram
  (天蓬 = thief/quarrel → a dog or rooster; 坎 = mouth and tongue → a quarrel; 坎's broken line → a harelip) and says
  to translate them into modern equivalents (the asker suddenly drinking water counts as a water sign). He uses 九星
  omens first and 八門 omens second, and ignores the rest. He also complains that the classics give the lists but
  never the method (「傳書不傳訣」).
- **Which omen class applies** (《奇門一得》 in 法竅 論克應, PDF p.89): the star in season for that hour leads. With
  good stars and the gate and palace generating each other, the omen people are distinguished and the objects new and
  fine. With 凶格, gate–palace 克 or 干支 clashes, they are ordinary or irregular people, clergy, the sick or disabled,
  or thieves, and the objects are broken, old or useless.
- **The sceptical line:** 唐頤 吉凶占斷 p.44 (following 張志春's framing) calls the 動應 lists "唯心": chance oddities
  strung together (e.g. 「驚門出者，三十里逢鳥雀噪」) with no basis in 奇門 theory. 唐頤 轉運換命 p.68 calls the 三奇 omens
  "old observations, not obviously reasoned, but worth savouring". When you quote an entry, give this position as well.
- **Per-star 宜忌 verses** (秘笈 pp.10–14; 經典版 pp.10–13): 天輔 "good for long journeys, building, burial, taking
  office"; 天任 「事皆通」 (sacrifice, office, marriage, trade, building, burial); 天禽 travel, trade, audiences;
  天心 「求仙合藥」, trade and reburial; 天芮 "worst for travel or any undertaking; building or burial brings
  unforeseeable harm"; 天冲 "marriage or burial: a fright in childbirth; travel and moving meet disaster"; 天英
  "bad for marriage; office and trade 「凶敗死」". 天芮值子 is "good in autumn and winter, bad in spring and summer".

**九星值時 — representative entries** (海天 pp.94–103 wording, checked against 經典版/秘笈/全書; "→" = after acting)
| Star (tone) | Hour: sign while acting → outcome |
|---|---|
| 天蓬 (mixed, many 凶) | 子: cocks crow, dogs bark, roosting birds stir → a harelipped visitor; 60 days lawsuits and loss · 午: someone carries a blade up the hill, a woman with a child in blue → **40 days the head of the house dies**; 60 days "a dog speaks", strange events · 申: someone fetching water, children beating drums in the west → 20 days a snake in the henhouse; **100 days a young wife hangs herself**, a lawsuit over lust · 酉: a horse from the west, crows → 100 days a noble son is born |
| 天芮 (凶 verse) | 子: birds fighting, fire to the SW, two people chasing → in spring/summer **a woman hangs herself within 60 days**; in autumn/winter gain and a happy event · 寅: a thin pregnant woman → with 奇門 and strength, 60 days an ox walks in, office, descendants prosper · 卯: a woman in colours bringing gifts, two dogs fighting → a dog bites a child; **within 3 years a woman has a difficult birth** · 未: a hunter, a monk with tea → within a year an epidemic, the house burns · 申 → within a year the head of the house falls ill |
| 天冲 | 子: cranes call, a bell → crops double within a year, but **the new bride dies** · 寅: a noble in a sedan → a hen crows, misfortune for the head of the house · 辰: "a fish up a tree" → 40 days found gold; 70 days the head of the house breaks a bone · 戌: people searching for something → within a year a child is trampled by an ox |
| 天輔 (吉) | 子: someone in red shouting from the west → promotion, a noble son, 12 good years · 寅: a clerk with iron tools → 60 days land deeds · 午: a monk with an object, a woman in red → within a year a widow's property · 戌 → a child hurt by an ox |
| 天禽 (吉) | 子: a pregnant woman, someone in purple → within 3 years office through the military · 丑: a woman in mourning with tin ware, clapping children → gain from gambling or a buried hoard · 巳: flocks of white-necked crows → 70 days a noble son |
| 天心 | 寅: water birds, bells, a girl in blue with a basket → **a small child is burned**; 60 days an official matter; 100 days gold · 辰: clouds from the NW, someone bringing fish → a noble son within 3 days, later exam success · 申: clergy, drums, a woman in a red skirt bringing wine → within 3 years "the widow runs the house" · 亥 → a stranger stays the night and leaves wealth behind |
| 天柱 (mostly 凶) | 子: wind and rain, fire in the east, a harelipped person → 60 days snake or dog bites, knife wounds · 寅: oxen and horses noisy, clergy with umbrellas, thunder → drawn into a theft case, lawsuits, **a woman dies in miscarriage** · 卯 → **within a year a young wife dies** · 申: a hawk takes a bird → within 3 years fire destroys the house · 戌: a woman with white cloth, drums in the NW → 60 days snakes and scorpions, **deaths by epidemic** · 亥 → gain from fighting a fire |
| 天任 (吉 verse) | 子: wind and rain, a cock by the water, someone with a blade in the SE → 100 days a couple separates, later "the men thieves and the women harlots" · 寅: women in a line with torches, a laughing child → 60 days the steamer "sings", **the old man dies**; then livestock and goods · 午: yellow birds from the west → 40 days a noble's gift, a noble grandson · 戌: a woman with cloth, drums, a tree falling on someone → 60 days a snake bite; **"if an old man and a child arrive together, the harm turns to good"** |
| 天英 (凶 verse) | 子: gongs from the NW, people with torches cutting wood → within a year a sick or disabled person ruins the household; **within 3 years a suicide by the blade**, a child scalded · 丑: shamans and clergy, gongs → a fire within a month; within a year "a hundred oddities", **deaths**, ruin · 午: someone in red from the south → 60 days **killed by wood or stone, a hanging, a homicide case** · 未: a pregnant woman passes, drums in the NW → **90 days the head of the house drowns**; an epidemic within a year · 卯: a lantern carrier, thunder → 60 days money from a woman |

**三奇到宮 — two textual traditions** (the books don't say which plate; the 符應經 example counts from the 值符
palace, see `method.md` §12.1 for the within-hour timing)
- *經典版 卷四 p.14 / 秘笈 卷四 pp.15–16* (乙/丙/丁 奇 by palace): sign → outcome, often with an "if you hear…"
  trigger in which **news of someone else's calamity marks your windfall** (a death in childbirth, a hanging, a suicide).
- *符應經 三奇應靜* (全書 pp.85–87; 唐頤 轉運換命 pp.66–71 with 白話; 法竅 三奇靜應 PDF p.69 gives the signs only):
  日奇/月奇/星奇 = 乙/丙/丁, with 「…時發」 triggers ("it fires when you see X"). The witnesses disagree in detail. At
  乾, 法竅 and 全書 give 月奇 "a cloaked person, birds in pairs" and 星奇 "axes, horned livestock", and 唐頤 swaps them.

| 奇 → palace | Sign → outcome | Source |
|---|---|---|
| 乙 → 乾 | someone in yellow, or carrying coins → 60 days money (all witnesses) | 經典版 p.14; 秘笈 p.15; 法竅; 全書 p.85 |
| 乙 → 震 | fishermen or hunters, two children → 7 days treasure; "if you hear of a death in childbirth to the east, great fortune" | 經典版 p.14; 秘笈 p.15 |
| 乙 → 巽 | a rider in white, children playing → a noble son within 3 years; hearing of a fire or **a hanging** in the east → great fortune | same |
| 乙 → 離 | someone in colours → 30 days windfall; hearing of **a suicide by the blade** in the east → great fortune | same |
| 丙 → 坎 | a blind person, birds from the north → wealth through water or fire within 100 days or a year | 經典版 p.14; 秘笈 p.16 |
| 丁 → 坎 | someone carrying a child, rain clouds in the south → a wedding within 100 days (符應經/唐頤: wailing in the NW "at a death from illness" triggers it) | 經典版; 秘笈 p.16; 唐頤 p.67 |
| 丁 → 巽 | a child on horseback, clouds in the south and rain in the north → **within a year someone drowns and a woman dies in childbirth** (凶); 符應經/唐頤 make drowning and a death in childbirth the trigger instead | 經典版; 秘笈 p.16; 唐頤 p.69 |
| 丁 → 坤 | a woman in blue with a monk, a black ox pulling a cart → 70 days ruin through water | 經典版; 秘笈 p.16 |
| 丁 → 兌 | someone carrying documents or ledgers, herded livestock → 60 days land and houses | same |

**Smaller omen lists**
- **三奇路應** (road omens when a 奇 meets a 吉門; 法竅 PDF p.69; 全書 p.87): 乙 + 生門 → two rats fighting · 乙 + 開
  → someone in red, an official · 丙 + 開 → an old man with a staff, or **weeping and a funeral** · 丙 + 休 → drums
  50 里 out · 丁 + 休 → someone in black.
- **十天干克應法** (經典版 p.14; 秘笈 p.16), by 六X (read it with the hour's 時加六X, §9.10): 六甲 天福 → a man in
  blue (陽日), office within 3 days · 六丁 玉女 → a woman (陽日 grown, 陰日 young), an antique in 27 days · 六庚
  天刑/天獄 → soldiers or officials (陽日) or mourners (陰日), papers or an official matter within 49 days · 六癸 天藏
  → fishermen or hunters (陽日) or a pregnant woman (陰日), a bronze mirror in 60 days.
- **八門動應** (海天 pp.112–115; 唐頤 吉凶 pp.390–401): on leaving through a gate, read as 門加門. The distance is the
  number of the palace the gate sits in: N or 10+N 里 (開加開: 6 or 60). Examples: 開加死 (2/12 里) an old person
  weeping, or a burial · 生加死 mourners weeping · 死加死 a woman weeping, 凶 · 驚加傷 a quarrel, a child beaten:
  "go back; pressing on brings a broken cart and a dead horse". 海天: 靜應 (`patterns.md` §5) is for questions and
  動應 for chosen hours and departures, and beginners may skip both.
- **七星值日 忌時** (唐頤 轉運換命 pp.65–66, almanac lore, not computed): 太陽 day → 子/寅/酉 hours "犯"; 太陰 → 午;
  火 → 丑/卯/戌; 水 → 未; 木 → 辰/亥; 金 → 申; 土 → 巳.
- **Omens in reading a question** (as opposed to choosing an hour): 張志春's student read a heavily pregnant visitor
  as the 外應 that fixed the topic as childbirth (神奇之門 p.206). For the omen count that picks an hour, see
  `method.md` §2.2.

## 10. Worked illustration (唐頤 趨吉避凶, 陰遁九局, 甲/己 day)

From the book's hour tables (paraphrased):
- **甲子時** — 值符 天英 and 值使 景門 both at 離9 (伏吟). Only 休門 + 乙 (dual) at 坎1 → "north favourable"; the
  book prints 「刑德在門，客主不利，利以逃亡」 (p.39). Our algorithm: 伏吟 penalty and, as a 仲甲 hour, no 天顯 bonus
  (B12) → usable only for withdrawal or a quiet move north. 張/法竅 would rate it a 天顯/三甲合 hour — say so.
- **乙丑時** — "己日不用": on a 己 day this is 五不遇 (乙 克 己) → reject on 己 days, usable on 甲 days. 吉方:
  生門 + 丁 at 兌7 (W), 開門 + 乙 at 離9 (S). Note 開門 (金) at 離 (火) is 受制 (palace 克s gate) yet listed as 吉方.
- **丙寅時** — 吉方: 生門 + 丁 at 巽4 (SE; 丁 得使) and 開門 + 乙 at 艮8 (NE). 景門 + 丙 at 兌7 is 門迫 (fire 克
  metal) → excluded. Hour also shows 白虎猖狂, 朱雀入江, 熒入太白 in other palaces — irrelevant to the chosen
  directions unless they fall in them. Four deities: 九天 兌7 (attack), 九地 乾6 (defend), 太陰 巽4 (conceal), 六合
  震3 (withdraw) → SE combines 生門 + 丁 + 太陰: ideal for discreet money matters.
- **庚午時** — on a 甲 day this is 五不遇 → reject; the book: "宜守戶不出".
- **己巳時** — 休門 + 丁 at 乾6 listed as NW 吉方, but the book itself marks 丁 入墓 there (its 五行-tomb convention)
  and the hour has 大格 → by our exclusions, prefer another hour.
Lesson: the book's 吉方 lines are mechanical "吉門 + 奇" matches; apply the exclusions (門迫, 入墓, 五不遇) yourself.

## 11. Variants and open issues

| Issue | Variants | Default |
|---|---|---|
| 三奇 plate by hour polarity | 法竅: 陽時 天盤 奇, 陰時 地盤 奇; others: always 天盤 | 天盤; mention 法竅 |
| 天輔時 for 甲/己 days | 己巳 / 甲子 / 甲戌 | §9.3 |
| The three 甲 hours | 仲甲 刑德在門 (符應經, 唐頤 tables) vs 三甲合/天顯 吉 (法竅, 張) vs 經典 卷一 (孟甲 刑門) | 仲甲 no bonus; 孟 → 主, 季 → 客 (B12) |
| Day quality | 制日 中平 (符應經) vs avoid (張) | neutral |
| Gate by purpose | 烟波/張/李羽宸 table vs 經典 八門斷訣 (休 for money, 景 for finding people, 生 for escape) | table; mention 經典 |
| 主客 signal | 五陽/五陰時 (B11) vs 孟/季甲 (B12) vs 刑德開闔 by star (§9.12) | B11, with B12 on 甲 hours |
| Almanac 神煞 | 法竅: ignorable with 吉門 + 天上奇; 唐頤 轉運 prints 八節神煞 / 七星值日 as rules | not 奇門; out of scope |
| 天網 / 天網四張 | 六癸 hours on 法竅's flying board; 癸亥 only (張志春); 天盤 癸 by palace "height" 1–4 low, 6–9 high (唐頤; but 法竅 and others disagree which is passable) | penalise 癸 hours lightly; reject 甲寅旬 癸亥 |
| 丁奇入墓 | 艮8 vs 乾6 (唐頤 tables) | 艮8, note 乾6 |
| 游三避五 | popular: go toward 震3 (生氣), avoid 中5; 法竅: refers to the 紫白 flying stars (三碧/五黃), not palaces | don't use the popular version; out of scope |
| 天三門 · 地四戶 · 地私門 · 太冲天馬 | 六壬-derived methods quoted in 烟波 (need 月將) | 張志春 and 唐頤 call them non-奇門 / minor — skip unless asked. If ever implemented, the spec is 秘笈 p.59–61 (月將 by the month's 中氣, e.g. after 雨水 = 亥 登明, placed on the hour branch; 太冲/小吉/從魁 = 天三門; 建除 除/危/定/開 from the 月建 = 地四戶; a 12 × 12 太冲天馬 table) and 法竅 論地將 p.48 (月將 by 中氣) |
| Corner-palace 空亡 | whole palace vs one branch by polarity | treat whole palace as void for exclusion; note nuance |
| Board for scanning | 轉盤 (張志春, 唐頤) vs 法竅 真飛盤 (`--plate fajiao`: a different 八門 layout, center closed) | 轉盤; use `--plate fajiao` only when the user follows 法竅 |
| Choosing a day | 法竅 日家 board (`--scope day`) vs almanac day quality (§3.1) vs 120-局 日家 (not computed) | `--scope day` + §3.1 as a tie-break |
| Hour boundaries | each 時辰 = 2 h; 子時 day change (早/晚子時); 節氣 change can switch 局 mid-day | use mid-hour; flag hours on a 節氣 boundary |

## 12. Pitfalls and ethics

- Don't let a "good hour" override safety, legal deadlines, medical scheduling, or common sense; never suggest
  delaying medical care or emergency action for a better hour.
- Present selections as traditional preferences ("traditionally favoured"), not guarantees.
- Don't recommend purchases or rituals as part of a selection; 行為風水 walks are folk practice, optional.
- Report the settings used (陽/陰盤, 局 method, time zone) so the user can reproduce the result.
- If the user's window contains no acceptable hour, say so rather than inflating a weak option.

## 13. Sources

| Tag | Book | Local file (`.cache/text-qm/`) |
|---|---|---|
| 烟波 / 全書 | 烟波釣叟歌 in 奇門遁甲全書; 九星值時 克應 (遁甲神機賦, pp.48–56); 符應經 三奇應靜 and 奇門路應 (pp.85–87) | 奇门遁甲全书.md.txt (paged .txt for pages) |
| 法竅 | 錫孟樨《奇門法竅》— 三奇靜應 and 三奇路應 (PDF p.69), 論克應 quoting 《奇門一得》 (PDF p.89); 例言 (exact direction, p.4–5), 論五陽時/五陰時, 論陰陽刑德開闔 (p.47), 論庚丙格/龍鳥格/奇墓 (p.48–49), 論天輔時, 論天網時, 論五不遇時, 論三甲合 (p.45), 論玉女守門, 論游三避五, 論空亡, 十干吉凶斷 (p.78–79), 論三奇旺衰 / 論選擇神煞 (p.91–92) | 奇门法窍-飞盘奇门要诀秘法.md.txt (paged .txt: PDF = printed + 19) |
| 張志春 | 《神奇之門》(c. 1998–99) 中編 ch.5 吉凶格, ch.6 應用概述 (急則從神緩從門, 主客) | 张志春-神奇之门.md.txt |
| 符應經 | 《遁甲符應經》(Song) in 全書 p.74–94: 三甲 (p.81), 遁甲擇日 寶/義/制/和/伐日 (p.84) | 奇门遁甲全书.md.txt |
| 經典 / 經典版 | 《奇門遁甲（經典版）》卷一 (三甲, p.2), 卷二–三 九星值時 (pp.9–13), 卷四 三奇到宮 and 十天干克應法 (p.14), 卷十一 三甲開闔 (p.41), 卷十七–十八 九星值時 verse (pp.64–69), 卷二十 八門斷訣 / 孤虛法 (p.75) | 奇门遁甲（经典版）.md.txt |
| 張志春 開悟 | 《開悟之門》第五節 預測之後的決策 (選日/選時/擇方) | 张志春-开悟之门.md.txt |
| 唐頤 吉凶占斷 | 《奇門遁甲大全：吉凶占斷》§3 趨避原則; 動應 critique (p.44); 九星值時 definition (p.133); 出行動應 (pp.390–401); 四時通用八門 (p.428–429), 孤虛法 | 奇门遁甲大全：吉凶占断.md.txt |
| 唐頤 趨吉避凶 | 《奇門遁甲大全：趨吉避凶》陰遁 540 hour tables (符使宮位/三奇方位/四吉方位/諸局格象; 刑德在門, 宜守戶不出, 無奇門可出) | 奇门遁甲大全：趋吉避凶.md.txt |
| 唐頤 轉運換命 | 《奇門遁甲大全：轉運換命》ch.2 諸格 (天輔時, 時墓, 奇墓, 五不遇, 天網, 宮迫; 八節神煞 p.63–66 = almanac lore; 七星值日 忌時 pp.65–66; 三奇到宮 omens pp.66–71) | 奇门遁甲大全：转运换命.md.txt |
| 李羽宸 | 《陰盤奇門遁甲》第陸章 擇吉擇日 | 李羽宸-黄恒堉-阴盘奇门遁甲.md.txt |
| 秘笈 | 奇門遁甲秘笈大全 九星值時 and star 宜忌 verses (pp.10–15; verse form pp.65–70), 三奇到宮 and 十天干克應法 (pp.15–16); 占出行, 占遷移; 太冲天馬方 (p.59–61); 每日出行八門捷訣 (p.77) | 奇门遁甲秘笈大全.md.txt |
| 海天 | 海天《奇門遁神》(印刷版) 3.3 克應: 九星值時 (pp.94–105), 八門動應 (pp.112–115) (PDF = printed + 10) | `.cache/text-cn/qimen/奇门遁神印刷版.txt` |
| 張志春 神奇之門 (cases) | pregnant visitor as 外應 (p.206) | 张志春-神奇之门.txt |

Page numbers ("p.N") in newer entries are PDF pages of the paged texts in `.cache/text-cn/qimen/`.
