# 定盤 (定時辰): settling an uncertain birth hour

**Use this file when** the birth time is unknown, approximate ("around dawn", "after lunch"), near a 時辰 boundary, recorded under daylight-saving or wartime clocks, from a caesarean or induced birth, or when the chart plainly does not fit the person. In 紫微 the hour sets the 命宮 and 身宮, often the 五行局 (and so 紫微 and all 14 主星), the hour stars and every 大限, so a wrong hour gives a different chart, not a slightly different one.
Related files: `anxing-rules.md` §2.2–2.4 (閏月, clock correction, 早子/晚子, twins), §13.1 (天盤/地盤/人盤); `GUIDE.md` §1 (intake, `input.timeChecks`); `patterns.md` B.1 (check the time before reading); `timing.md` (the 大限/流年 used for event tests).

## Contents
1. What the hour changes (engine-checked)
2. What the books say, by school
3. Clock problems to clear first
4. Procedure with the engine
5. The tests: dated events, family facts, appearance, 天地人盤, twins
6. Reporting uncertainty
7. Pitfalls
8. Sources

---

## 1. What the hour changes (engine-checked)

Casting one date (1985-08-20, Hong Kong, male) at all twelve hours with `cn ziwei … --target 2026-06-01` gives:

| Changes with the hour | Does not change with the hour |
|---|---|
| 命宮 (moves one palace back per later 時辰) and 身宮 (one palace forward); so every palace label | The year stem and branch, so the **set** of 生年四化 stars and the branches of 祿存, 羊陀, 魁鉞 and the year-branch stars |
| 五行局 (from the 命宮's 干支): in the test it ran 水二, 木三, 木三, 金四, 金四, 土五, 土五, 火六, 火六, 土五, 土五, 水二 | Month stars (左輔, 右弼 …) and the day stars built on them (三台, 八座), as long as the date is the same |
| When the 局 changes, 紫微 and all 14 主星 move (here 紫微 sat at 卯, 寅, 子 or 丑) | Whether a 生年四化 star is on a given branch, **if** the 局 is unchanged |
| Hour stars: 文昌, 文曲, 地空, 地劫, 火星, 鈴星, 台輔, 封誥, and 恩光/天貴 (built on 昌曲); 天才/天壽, 天傷/天使, 命主 (default school), the 長生 cycle | The 流年 branch, 流年四化 and 流曜 (but the natal palace they fall in changes) |
| The 大限 start palace and age ranges (here 33–42, 34–43, 35–44, 36–45 or 42–51 for the decade covering 2026) | The 小限 branch (it follows year branch and sex), but again not its natal palace |
| 斗君 and so the 流月, 流日 and 流時 | The 大限 direction (sex and yin/yang year) |

Consequences: the 四化 of 昌曲 (丙 文昌科, 己 文曲忌, 辛 文曲科 文昌忌, and 壬 左輔科 in the default table is a month star) move with the hour; the other 生年四化 stars move only when the 局 changes, but the palace they land in is renamed by every change of 命宮. Two adjacent hours with the **same 局** share all 14 主星 positions and differ in palace labels, 身宮, the hour stars and the 大限 ranges; adjacent hours with **different 局** are different charts throughout.

---

## 2. What the books say, by school

| Source | Position |
|---|---|
| 王亭之 (中州) | "斗數最重定時": the hour is the hardest and most important input; correct to 洛陽 time and for DST, or the chart is simply wrong. His worst case had to move **two** 時辰 because a period of Hong Kong DST had run to the end of December. You may correct a chart from past facts ("if you are divorced and the chart shows no sign of it, the chart can be changed"), but **never from the question asked**: whether someone will pass an exam cannot be used to reject a chart (王亭之 談 pp.14–15) |
| 王亭之 初級 / 安星法 | Charts go wrong for two reasons: the time is misreported (most often the hour; his inferred hours were later confirmed by the hospital against the parents' insistence), or the birth falls where 天/地/人盤 apply. 中州 has a method of checking the chart by **build, face and physical marks**; "if in doubt, change the hour and cast another chart to compare" (初級 pp.3, 33–34; 安星法 p.5) |
| 陸斌兆 / 王亭之注 | 天盤, 地盤, 人盤 near a 時辰 edge (rough rule: first ~15 minutes 地盤, last ~15 minutes 人盤); it "cannot be divided mechanically", e.g. a 05:13 birth may still need the 天盤 and a 05:16 one the 地盤, so appearance decides (初級 pp.33–34; 陸斌兆 講義 pp.34–36; `anxing-rules.md` §13.1) |
| 全書 | 子 and 亥 are the hardest hours; 子時 is split between the night before and the new day; in bad weather check the hour with a 羅經 (p.104 §19). **定小兒生時訣** (p.103 §17) checks a newborn's hour by the crown whorl and lying posture (§5.3) |
| 紫雲 | The first step of any reading is "確認時辰的正確否" (紫雲 看盤 p.3). Test against **鐵定事實** (fixed past facts); looks, personality and ability are "見仁見智" and ambiguous (論命 p.26); one fact is not enough, match several (論命 p.42). For a doubtful record, cast the **上、中、下** three charts (the hour and its neighbours) and compare major events (論兄弟 p.55). If no hour fits, suspect the **date** (calendar errors) (論兄弟 pp.47, 55–56) |
| 河洛 止觀錄 (北派) | "一般識者，均以上下三時斷" (most practitioners test the hour and its neighbours), which the author says the 全書 states (the phrase is not found in the library's 全書 editions). He fixes the hour mainly by the **六親** (parents, siblings, spouse, children: facts that already exist), helped by other major events; he avoids personality, which "has too many sides" and only confuses. He once had to cast six charts for someone who knew only "the afternoon". In one case he added a 觸機 (omen-of-the-moment) technique to choose between 戌 and 亥 (止觀錄 pp.308–310) |
| 劉振羽 (modern) | Use local true solar time; mainland DST 1986–91 (dates given); caesarean = the first cry; near a boundary or unsure: "先排前後兩個時辰的盤，而後在解讀中確認" (劉振羽 pp.10–11) |
| 梁若瑜 (飛星) | Induced or caesarean births move the hour away from the natural one, so the chart "無法論準"; the natural birth time is needed (梁若瑜 p.181). This conflicts with 劉振羽's first-cry rule; give both |
| 學習筆記 | The 局 and 紫微's branch fix the possible lunar days, so a printed chart can be checked or a birth day recovered (p.13; `anxing-rules.md` §2.4) |

**Agreement and disagreement.** All schools cast the neighbouring hours and compare. They differ on the evidence: 中州 trusts appearance; 紫雲 and 河洛 trust dated events and family facts and distrust personality. The step-by-step scoring below is synthesis.

---

## 3. Clock problems to clear first

Most "wrong hours" are clock errors, not memory errors. Clear these before testing anything (details in `anxing-rules.md` §2.3).
1. **Time zone and DST.** Use the IANA zone of the birthplace (`--tz`); check `input.tzOffsetMinutes`. It applies Hong Kong and Taiwan DST and Tokyo time (1937–45), and mainland DST 1986–91 (e.g. a Shanghai birth on 1990-05-17 shows +540). Where 紫雲's Taiwan table and the zone data differ (a few edge days), cast both. His "錯了三十年的命盤": a 1950 birth just after 23:00 on the last day of DST was really about 22:30, 亥時 of the previous day (紫雲 論命 pp.33–40).
2. **Longitude / true solar time.** Always pass `--lon`; read `input.timeChecks` (`trueSolarTime`, `solarMinusClockMinutes`, `warnings`). If the offset exceeds ~30 minutes or a warning says the 時辰 may change, cast with and without `--true-solar` (`--time-mode true-solar`). Schools differ: 中州 corrects by longitude, 許銓仁 uses the local clock uncorrected, 劉振羽 uses local true solar time. For western China recorded in Beijing time, use `--tz Asia/Shanghai` with the local `--lon`, not a local zone name.
3. **23:00–01:00.** Cast both the default (子初換日: 23:00–24:00 counts as the next day) and `--late-zi` (same day, the 中州/全書/許銓仁/天紀 practice); the day change moves 紫微 and every day star.
4. **閏月 births** from the 16th on: cast `--leap-rule` variants and test both (紫雲 論命 pp.23–32; `anxing-rules.md` §2.2).
5. **The calendar itself.** 紫雲 found common 萬年曆 off by a day at some new moons (about 40 of the 86 years from 1913); one woman's chart was right only one day earlier, confirmed by her father's death year (紫雲 論兄弟 pp.47–56). If no hour fits, test the neighbouring **day** too.
6. **How was the time recorded?** Hospital certificate, family record, midwife, "at dawn"? 紫雲 met 04:00 written as 16:00 (寅 vs 申) and rural births timed by the light (論兄弟 p.55). Caesarean or induced: note both views (§2).
7. **Twins** in the same 時辰: 紫雲's convention (younger = 兄弟宮 as 命, `--twin younger`); twins an hour apart simply have different charts (`anxing-rules.md` §2.4).

---

## 4. Procedure with the engine

Steps 1–3 follow the books (cast neighbours, test against facts); the ranking in steps 4–6 is synthesis.

1. **Bound the window.** Turn the user's memory into a clock range (e.g. "between 6 and 9 am" → 卯 and 辰, perhaps 寅 if 06:00 is uncertain), widened for every unresolved item in §3.
2. **Cast each candidate.** For every 時辰 in the window: `cn ziwei --date YYYY-MM-DD --time HH:MM --tz … --lon … --gender … --target <today>` (mid-時辰 times, e.g. 06:00 for 卯). Add `--true-solar`, `--late-zi`, `--leap-rule` or `--plate di|ren` variants where §3 or §5.4 applies.
3. **List what differs** (§1) for each candidate: `mingPalace`, `bodyPalace`, `fiveElementsClass`, the major stars and their `sihua` in 命宮, 身宮, 父母, 兄弟, 夫妻, 子女; where the 生年四化 stars and 昌曲/空劫/火鈴 fall; `palaces[].decadal` ranges. Candidates that share a 局 differ less; say so.
4. **Ask for facts, then test** (§5): first dated events, then family facts, then appearance. Ask open questions ("What happened in your life around 1998–2001?") before showing any chart, so the answers are not shaped by it.
5. **Score each candidate** per fact: clearly shown / compatible / contradicted. A fact that every candidate shows equally (紫雲's 1982 marriage in the 胡先生 case) does not discriminate; drop it. A fact one chart shows and another contradicts carries the weight.
6. **Decide or keep it open.** If one candidate wins on several independent facts, use it and say why. If two stay close, read both and report what they share (§6). Re-test when the user supplies more events.

Quick comparison (one line per hour, using the JSON fields above):
```
for t in 05:00 07:00 09:00; do cn ziwei --date 1985-08-20 --time $t --tz Asia/Hong_Kong --lon 114.17 --gender male --target 2026-06-01 \
 | python3 -c "import json,sys; d=json.load(sys.stdin); m=[p for p in d['palaces'] if p['name']=='命宮'][0]; print(d['hour'], d['mingPalace'], d['bodyPalace'], d['fiveElementsClass'], [s['name'] for s in m['stars'] if s['type']=='major'], d['horoscope']['decadal']['range'])"; done
```

---

## 5. The tests

### 5.1 Dated events (紫雲, 河洛: the strongest evidence)
- **Which events.** Ones that happen once, are dated to the year, and are read from palaces the hour changes: marriage and divorce (夫妻), births of children (子女), a parent's or sibling's death or serious illness (父母, 兄弟, via their 太歲宮), property purchases (田宅), moves abroad (遷移), business start or collapse (官祿, 財帛), serious accidents or surgery (疾厄). 河洛 prefers the 六親 facts; 紫雲 used property purchases (論命 pp.26–32), marriage and a son's birth (論命 pp.42–43), and a father's death year (論兄弟 p.49).
- **How.** For each event year run every candidate with `--target <a date in that year>`; read the 大限 and 流年 palace of the topic (`horoscope.decadal.palaces`, `horoscope.yearly.palaces`), the decade and year `sihua`, and the 流曜 (`movingStars`), using `topics.md` for what each event looks like and `timing.md` §7 for 應期.
- **Worked case (紫雲 論命 pp.33–43).** 胡先生's recorded time made him 子時 (命 at 酉, 巨機 with 擎羊), which did not fit his looks or manner. The DST correction gave 亥時 (命 at 戌). His 1982 marriage was shown equally by both charts ("難分難解"); his son's birth in 1984 fitted only the 亥時 chart, where the 己丑 decade's 武曲化祿 and the 甲子 year's 廉貞化祿 both reached the natal 子女. Lesson: look for the event that separates the charts.
- **Family deaths.** A parent's death "理當都會在每一個人的命盤上" if the children's charts are right (紫雲 論兄弟 pp.91–93); 紫雲 chose between two charts a day apart because only one put decade and year 忌煞 on the father's 太歲宮 (亥) in his death year (p.49). Ask about this only if the user offers it.

### 5.2 Family facts (河洛's first choice)
Siblings (兄弟 and 天機 as 兄弟主), parents' situation and early losses (父母, 太陽/太陰 for father/mother, 全書 p.98), the spouse (夫妻), children (子女). Use the qualitative readings (`star-in-palace.md`, `topics.md` §5–§7): an eldest-acting sibling (破軍 in 兄弟), half-siblings or a large age gap (天相/破軍 rows), a distant or absent parent. 紫雲 and 王亭之 say sibling **counts** and birth order are not readable today (`topics.md` §6), so do not test those.

### 5.3 Appearance and build (中州)
王亭之: check 命宮 for the inborn form (face shape, height, nose and cheekbones, birthmarks, the eyes), 身宮 for later changes (weight, scars, complexion, eyesight), and 父母 (the old 相貌宮) for inherited features (初級 p.34). His star notes (初級 pp.34–37, condensed):

| 命 star | Build and face (中州) |
|---|---|
| 紫微 | long-round or lean face, full back and waist, medium height; 紫貪 a flatter face |
| 天機 | long-round, lean face; bright: tall and heavy, fallen: thin |
| 太陽 | full, round or long-round face; at 午 tall, fallen short |
| 武曲 | long-round, thin face; "形小聲高而量大" (small frame, loud voice) |
| 天同 | long-square face, plump, clear brows and eyes |
| 廉貞 | long, lean face, wide brows and mouth, high cheekbones; with 天府 heavy |
| 天府 | square or long-square face, slightly plump, medium-tall |
| 太陰 | round face, introvert, refined bearing |
| 貪狼 | long-round or bony face; bright: tall and heavy; fallen: small frame, loud voice |
| 巨門 | long-square face; usually slight or medium unless with a bright 太陽 |
| 天相 | square face, medium height, heavier after middle age, steady bearing |
| 天梁 | long-square face, straight nose, high cheekbones; at 午 short and stout, at 巳 tall and lean |
| 七殺 | long-square, often lean face, large eyes, commanding look |
| 破軍 | long-round face, thick back, wide brows; leans when sitting or walking |
| Others | 昌曲 freckles or moles; 火鈴 unusual hair; 羊陀 scars, uneven teeth; 空劫 narrow forehead or chin |

His own caveats: the classical 形性賦 describes single stars, not star groups, so it is limited; these are "only a basic tendency, not a verdict" (初級 pp.34–35). 紫雲 and 河洛 rank appearance and personality below events (§2). **全書 定小兒生時訣** (p.103 §17), for newborns only: a single crown whorl, or one a little to the left, for 子午卯酉; single and to the right for 寅申巳亥; a double whorl for 辰戌丑未; and the posture at birth, face up for 子午卯酉, on the side for 寅申巳亥, face down for 辰戌丑未. Report it as a classical rule only. (The 十八飛星 text in the library has a different version; it belongs to another system.)

### 5.4 天盤, 地盤, 人盤 (中州, births within ~15 minutes of an edge)
Cast `--plate di` (身宮 as 命) and `--plate ren` (福德 as 命); the `recast` field gives the 天盤 命宮 and 局. Only the 命 position and the 14 主星 change. Choose by appearance and events, as for neighbouring hours; 王亭之 gives no separate reading rules and the timing rule is rough. If 命 and 身 share a palace, 天盤 = 地盤 (`anxing-rules.md` §13.1).

### 5.5 When not to move the hour
- A natal palace that looks wrong may be explained by the periods. 紫雲's class wanted to move 林老闆's hour because his natal career palace looked poor for a business owner; the family record was firm, and the strong 大限 and the 生年太歲 palace meeting 身 explained the business (紫雲 論子女 pp.123–124).
- Do not move it to make a hoped-for future come out (王亭之 談 p.15).
- With a hospital-certified time, look at §3 (clock, calendar, DST) before doubting the hour (紫雲 論兄弟 p.55).

---

## 6. Reporting uncertainty

1. State the clock facts: recorded time, zone and offset used, true solar time, which 時辰 boundary is near, and the 子時/閏月 rule.
2. Name the candidates and the evidence for each (which facts fit, which contradict). Say which school's test you relied on.
3. **Split the reading** (synthesis):
   - *Holds under all candidates:* conclusions from star groups whose branches do not move (same 局), the 流年 and 流曜 for a given year, and anything drawn from the year stem alone. Phrase them by branch or star ("the 武曲化祿 star group"), not by palace name.
   - *Depends on the hour:* 命/身 character, which palace holds a given star group, 大限 ages, 昌曲/空劫/火鈴 effects, 流月 and daily timing. Give each candidate's version briefly, or read the leading candidate and mark the rest.
4. Confidence: "strong" when several independent dated events agree; "moderate" when one event or only family facts decide; "open" when nothing separates the charts. Invite more dated events.
5. End with the reference-only reminder.

Phrasing: "Your recorded 07:05 is 5 minutes into 辰時, and true solar time puts it in 卯時. Both charts share the same 局, so the star groups are the same; they differ in which palace is your 命. Your 2004 marriage and 2006 move fit the 卯時 chart (the 大限 夫妻 receives 化祿 that year); the 辰時 chart does not show them. I'll read 卯時 and mark where 辰時 would differ."

---

## 7. Pitfalls

- Testing an hour before clearing DST, zone, true solar time, 子時 and 閏月 (§3).
- Using personality or the question asked to choose the hour (紫雲, 河洛, 王亭之 談).
- Counting events that all candidates show; they prove nothing.
- Leading the user: show the chart after collecting facts, not before.
- Treating 天/地/人盤 as a second destiny; it is only a test near an edge.
- Forgetting that the 局 can change between neighbours, which moves every major star.
- Asking about family deaths or illnesses unprompted; let the user choose which facts to share.
- Over-confidence: one matching event is weak evidence.

---

## 8. Sources

| Tag | Book | Local file (`.cache/text-cn/ziwei/`) |
|---|---|---|
| 王亭之 談 | 《王亭之談紫微斗數》— 斗數最重定時, two-時辰 DST case, correct from past facts not from questions (pp.14–15) | `王亭之谈紫微斗数.txt` |
| 王亭之 初級 | 《中州派紫微斗數初級講義》— 定出生年月日時 (p.3); 鑒別 by appearance, 天地人盤 timing (pp.33–34); 形性賦 notes and 諸星形性 (pp.34–37); 天/地/人盤 construction (pp.112–113) | `503197062-王亭之-中州派紫微斗数初级讲义.txt` |
| 安星法 | 王亭之《安星法及推斷實例》— 定出生年月日時, 洛陽 time, HK DST table (pp.5–7) | `安星法及推断实例.txt` |
| 陸斌兆 講義 | 天/地/人三盤 with 王亭之注 (pp.34–36) | `664117184-紫微斗数讲义-星曜性质-陆斌兆-王亭之.txt` |
| 全書 | 定小兒生時訣 (p.103 §17); 論人生時要審的確 (p.104 §19); 先克 (p.98) | `紫微斗数全书 - 陈希夷.txt` |
| 紫雲 看盤 | 確認時辰 first (p.3) | `782030223-紫云派看盘方法-….txt` |
| 紫雲 論命 | 閏月 two charts (pp.23–32), 鐵定事實 (p.26), 錯了三十年的命盤 (pp.33–43) | `790406498-紫雲-斗數論命.txt` |
| 紫雲 論兄弟 | 月朔 calendar error and the father's death year (pp.47–56), 上中下 three charts (p.55), twins (pp.85–88), parents' deaths on children's charts (pp.91–93) | `879858896-紫云-斗数论兄弟.txt` |
| 紫雲 論子女 | a doubted hour kept (pp.123–124) | `949317376-紫云-斗数论子女.txt` |
| 止觀錄 | 時辰定準: 上下三時, 六親 over personality, six charts, 觸機 (pp.308–310) | `868751232-北派河洛紫微斗数止观录-简体版.txt` |
| 劉振羽 | true solar time, mainland DST, first cry, cast both hours (pp.10–11, 94–95) | `用紫微斗数经营重要关系.txt` |
| 梁若瑜 | 生辰問題: induced/caesarean births (p.181) | `724961021-梁若瑜-飞星紫微斗数-入门篇.txt` |
| 學習筆記 | back-calculating the day (p.13) | `900706512-紫微斗数学习参考笔记-1-347.txt` |

Gaps: no book in the library gives a full step-by-step rectification procedure or a scoring rule; 王亭之 promises a fuller appearance method by star groups but says his records are incomplete (初級 p.34); 河洛's 觸機 technique is not explained. Page numbers are PDF pages of the files above.
