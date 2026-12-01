# Choosing the 用神, and its 原神, 忌神 and 仇神

**Use this file when** you decide which line of a 六爻 chart stands for the question (the 用神), what to do when it appears
twice or not at all, and which lines help (原神) or harm it (忌神, 仇神). The topic-by-topic judgement rules are in
`topics.md`; strength in `strength.md`.

Contents: §1 the order of reading · §2 the full topic table · §3 self, others and proxies; 李's 世 rule · §4 what the 世
holds (持世) · §5 用神兩現 (two 用神) · §6 用神不上卦 (no 用神) · §7 原神, 忌神, 仇神 and whether they can act · §8 a 用神 too
weak or too strong · Sources

Citations: **增刪** 野鶴老人《增刪卜易》 (卷 / 章) · **正宗** 王洪緒《卜筮正宗》 (web 章 / section) · **劉** 劉大鈞《納甲筮法》
(printed page; quotes 增刪卜易) · **王** 王虎應《六爻預測自修寶典》 (PDF page) · **易谷**
易谷《六爻》講義 (PDF page) · **李** 李鵬《六爻快速推斷法》 (chunk).

## 1. The order of reading

"Find the 用神, then whether the 元神 moves to help and the 忌神 moves to harm, then everything else" (劉 p.19). The classics'
own lists: 增刪 卷一 用神章8 (by relation, with "一切庇護我身者" for 父母 and "一切拘束我身者" for 官鬼) and 正宗 用神分類定例第一,
世應論用神第二, 用神問答第三; rows below cite them where they add or differ. The 用神 is
"判斷的中心點" (王 p.16); the 六神, patterns and 卦身 only colour it. Choose by **role, not label**: a lost dog is 子孫 if it is
a pet, 妻財 if it is property, 父母 if it is a guide dog (易谷 p.40).

## 2. The full topic table

`--topic` on `cn liuyao` marks the 用神 and its 原 / 忌 / 仇 神 for these questions; `--yongshen 父母` etc. sets it directly. The
keys (`cn liuyao --help` has the current list): self, health, travel, contest; other, opponent, partner, proxy-illness (應);
parents, elders, teacher, house, vehicle, documents, school, rain (父母); exam, career, lawsuit, husband, illness, thief
(官鬼); head-wind (官鬼, 逆風); siblings, friends, brother-in-law (兄弟; 增刪 takes the 世 — the output names it); wife, money,
lost-item, employees (妻財); children, pets, medicine, fine-weather, tail-wind (子孫, 順風);
injury (the line that 克s the 世).

| Question / person / thing | 用神 | Read with it | Source |
|---|---|---|---|
| **Oneself**: own health, safety, luck, lifespan, travel, own side in a contest | **世** | the 六親 on the 世; the 官 (illness) | 王 p.15, 40, 61; 劉 p.89 (or the 身) |
| A stranger, an unrelated person, neighbour, opponent, enemy, partner, the other party; the destination of a trip | **應** | 世 against 應 | 王 p.15, 50, 61 |
| Illness of someone unrelated, asked by proxy (代占) | **應** | the 官 | 劉 p.89; 王 p.15 |
| Parents, grandparents, uncles and aunts, parents-in-law, teachers, elders, guardians — "一切庇護我身者"; a servant asking about the master | **父母** | | 增刪 用神章; 正宗 用神分類定例, 用神問答; 劉 p.17; 王 p.13; 易谷 p.28–29 |
| Houses, buildings, land, walls, graves; vehicles (bicycle to aircraft), boats; clothes, umbrellas, raincoats | **父母** | | 劉 p.17; 王 p.13, 34, 38, 69 |
| Documents, contracts, letters, news, reports, certificates, an ID card, school, an admission letter, exam marks; an appointment document | **父母** | 官 for rank | 劉 p.17, 117, 126; 王 p.13, 21, 40; 易谷 p.41 |
| Rain, snow | **父母** | `topics.md` §1 | 王 p.47 |
| Rank, office, a job, work, promotion, an exam's result | **官鬼** | 父 (documents, marks) | 劉 p.17, 117; 王 p.13, 72, 75 |
| A husband or boyfriend (a woman asking) — "一切拘我身者" | **官鬼** | 應 = his side | 劉 p.17; 王 p.77 |
| The illness itself, a thief, a ghost, disaster, danger, worry; thunder, fog; a corpse; a head wind (逆風) | **官鬼** | 子孫 = medicine, the police | 正宗 用神分類定例; 劉 p.17, 89; 王 p.13, 68 |
| A husband's brothers and friends (a woman asking) | **官鬼** ("與夫同輩") | | 正宗 用神分類定例, 用神問答 |
| A lawsuit | **世** v. **應**; 官 = the court | `topics.md` §12 | 劉 p.130 |
| Siblings, cousins, brothers-in-law, sworn brothers, friends, colleagues, classmates | **兄弟** | | 正宗 用神分類定例; 劉 p.17; 王 p.13; 易谷 p.29 |
| A sister's husband (姊丈, 妹夫) | **兄弟** (正宗); **世** (增刪 用神章: "予屢得驗") | | |
| Loss, robbery, competition, an obstacle; wind and cloud | (兄弟 as the 忌神 of money) | | 劉 p.17; 王 p.13, 47 |
| A wife or girlfriend (a man asking); a brother's wife, a wife's sisters, a friend's wife | **妻財** | 應 = her side | 正宗 用神分類定例, 用神問答; 劉 p.17; 王 p.77 |
| Money, wages, goods, prices, property, valuables, food; a lost object | **妻財** | 子孫 = the source, 兄弟 = the loss | 劉 p.17, 130; 王 p.13, 54 |
| Employees, servants, subordinates | **妻財** (王, 易谷); 劉 prefers **子孫** ("更為近實") | | 劉 p.17; 王 p.13 |
| Children, grandchildren, sons-in-law, nephews, students, juniors; clients (易谷) | **子孫** | | 劉 p.17; 王 p.13; 易谷 p.29 |
| A birth, a pregnancy (the child) | **子孫** | | 王 p.41, 43 |
| Medicine, doctors, a cure, monks, qigong masters; joy, relief from worry ("子孫為解憂之神") | **子孫** | 官 = the illness | 劉 p.17, 92; 王 p.13, 44 |
| Pets, livestock, animals | **子孫** (as property: 妻財) | | 劉 p.17; 王 p.13; 易谷 p.40 |
| Fine weather: sun, moon, stars; a following wind (順風) | **子孫** (妻財 = fine, 晴明) | | 正宗 用神分類定例, 用神問答; 增刪 天時章; 王 p.47 |
| An injury ("what will hurt me?") | **the line that 克s the 世** | | 王 p.16 |
| A sports match or contest | **世** = the side asked about, **應** = the opponent | | 王 p.50 |
| A grave site | own land: **世** = the site, **應** = the facing hill (對案); land to buy: **應** = the site, **世** = my family | | 正宗 世應論用神 |
| A missing person | their **六親** (or 應 if unrelated) | `topics.md` §7 | 劉 p.127 |
| A job transfer | **父母** (the 調令) | 官 | 劉 p.126 |
| Trade, a deal, buying and selling | **妻財** and the **應** (the other party) | | 王 p.58 |
| A loan | **妻財**; 應 = the lender | 兄 static | 劉 p.75–89 |
| Money from work or skill | **官鬼** (旺動 生合 世) | 財 | 劉 p.75 |

Combined readings: a wealth question also reads 子孫 (the source) and 兄弟 (the loss); an exam reads 官鬼 (rank) and 父母
(marks) together (王 p.72); office reads 父母 (the appointment), 世 (the official, 臣) and 應 (the sovereign, 君) (劉 p.117).

## 3. Self, others and proxies; 李's 世 rule

- **Self**: the 世. **Someone else**: their 六親 relative to the **asker** (the asker's wife = 妻財, the asker's father = 父母,
  the asker's friend = 兄弟); an **unrelated** person: the 應 (王 p.15; 劉 p.89). The diviner who throws for an absent asker
  takes the asker's relations, not his own.
- 劉's order for illness (p.89): 自占 the 世 (or the 身); 代占 the 應; relatives by their 六親. The "代占 = 應" is 易林補遺's (張星元:
  "代卜他人看應爻"); 正宗 (辨易林補遺應為他人之謬) refutes it — the 應 only for "交疏之常人" (無尊卑之稱呼、未曾深交之朋友、九流術士、
  仇人、敵國) and for a named place; a relative, friend, servant or a friend of one's father by their 六親. 增刪 takes the 應 as the
  doctor in a 延醫 cast (延醫章), as 正宗 does (辨天醫星之謬).
- **Who asks** (增刪 千金賦 "我事不可命人", "他事由他動念"): the cast answers the thought of the one who asked for it. A servant
  sent to ask about the master's danger got the master's own answer (比 → 咸, 卯月戊戌日: read by the 世, 子孫 克世 = relief); a
  son of fifteen casting at his father's bidding got his father's answer (萃 → 遯, 午月辛酉日: the 父 moving against the 子 → the
  son died in a 未 year). "功名須要親占，代占難取用神" (卦變章). 正宗 (卦有驗不驗論): a proxy must state the relation, or the 用神 is
  wrong.
- **李's school** (chunks 12–14; spec D8): "凡自占代占，盡可取世爻為用神人" — the 世 stands for whoever the cast is about, and the
  matter is read from the 六親 around it (財 for business, 子 the source of money, 兄 costs). He claims 100% on 3,000 casts.
  Every other book here contradicts it. Default: the 六親; 李's rule only when the person asks for that school.

## 4. What the 世 holds (持世)

| On the 世 | Reading | Source |
|---|---|---|
| 子孫 | worry: 無憂; good for trade, travel, worry; bad for exams, office, a woman's marriage; office: wait | 增刪 序 and 八宮圖第三 (= 劉 p.16); 正宗 13 諸爻持世訣; 王 p.14–15 |
| 官鬼 | worry: 憂疑難解; good for office ("成名"); bad for illness ("病不離身，身不離藥" in a self-cast; in a proxy cast only worry, removed on a 子孫 day) | 增刪 序, 疾病章; 正宗 諸爻持世訣; 劉 p.16, 104–105; 王 p.14–15 |
| 妻財 | wealth: 必得; bad for parents and exams | 劉 p.16; 王 p.14–15 |
| 兄弟 | wealth: 難求; loss; a man's marriage: bad | 增刪 序; 正宗 諸爻持世訣; 劉 p.16; 王 p.14–15, 77–80 |
| 父母 | toil; good for documents; few children | 正宗 諸爻持世訣 ("父母持世主身勞，求嗣妾眾也難招"); 王 p.14–15 |

A 忌神 on the 世 blocks the matter ("忌臨身而多阻無成"), but 野鶴 saw a 兄 持世 化 財 bring money on the 財 day (未濟 → 鼎, 巳月丙申日)
and a 財 持世 化 父 bring the father home — "非教後人之法" (增刪 千金賦).

## 5. 用神兩現 (the 用神's 六親 appears twice)

| Book | Order of preference |
|---|---|
| **王** p.16 (default) | (1) the **moving** one; if both or neither move, (2) the one in **旬空 or 月破**; then (3) the one **clashed or combined**; then (4) the one on the **世 or 應**; then (5) the one **nearer** the 世 / 應; with the same branch, (6) by **爻位 or 六神**. "但此也不是死法": one 空 and one 破, or one moving and one 空, may both be read |
| **正宗** 第17問 | "予屢驗者，舍其閑爻而用持世，舍其無權而用月日，舍其不破而用月破，舍用不空而用旬空" — the one on the 世; on 日 / 月; 月破; 旬空 |
| **劉** p.63–65 | the same list with a fifth item, "去其安靜之爻而用動爻", given as "一般來講" with 增刪's cases — it is 正宗's list, not 增刪's |
| **增刪** 卷二 兩現章 | the 古法 is "捨其休囚，用其旺相，捨其靜爻，而用動爻，捨其月破，而用不破，捨其旬空，用其不空，捨其被傷，用其不傷"; 野鶴: "得其驗者，應乎旬空月破，捨其不空而用旬空，捨其不破而用月破" — the damaged one dates the matter. His cases: 小畜 (空 over the 月建), 師 → 渙 (two 官, one 空, one 破 → promoted in the 辰 year, 實空), 豫 → 歸妹 (the 月破 巳 lines over the 午 on the day). Not rigid: 乾 → 小畜 (辰月戊申日, father's illness) — of three 父 he takes the 辰 on the 月建, "擇其旺者而用之", over the 戌 that holds the 世 but is 月破 |
| older books (增刪's 古法; 劉 p.64) | "舍其有傷，取其無傷" — the undamaged one |
| 易谷 p.31, 41 | prefer the moving one; the 六神 can decide |

Default (spec D7): 王's order, since it is complete; show both lines and the reason, and the other schools' picks when they differ
(`--liangxian liu` = 正宗 第17問 with 劉's 動; `--liangxian zengshan` = 增刪 兩現章: the 空 or 破 one, else the 古法's 旺相 > 動 >
undamaged).
Why the damaged one is preferred: it dates the matter — it happens when the 空 is filled or the 破 is repaired.

Cases: 未月庚子日, wealth, 小畜 — 未 財 on the 月建 against 辰 財 in 空 → take the 空 one → money came on a 辰 day (增刪 兩現章;
劉 p.63–64). 亥月丙午日, a mother asks when her son will get out of trouble, 豫 → 歸妹 — 巳 子孫 月破 but 化回頭生, against 午 子孫 on
the day → take the 破 one → out in a 巳 year (增刪 兩現章, read with two earlier casts that also pointed to 巳; 劉 p.64). 巳月乙卯日, a wife's illness, 夬 → 需 — 亥 財 moving and 月破, 子 財 空:
both read; she recovered in the 午 month (王 p.16, 23). 辰月癸未日, father's illness, 萃 — two 父 未 lines, take the one with
白虎 (illness) (王 p.16). 卯月戊子日, 復 → 坤 — two 財, take the moving 子 (王 p.46). 庚子年庚辰月癸卯日, a lost ID card, 睽 →
未濟 — two 父 巳, take the moving one (易谷 p.41).

## 6. 用神不上卦 (no line carries the 用神)

1. **The day or month carries it**: use the 日 or 月 as the 用神 ("日月 用神") — no 伏神 needed (增刪 月將章: "卦無用神卽以月建為
   用神，不必尋伏神"; 飛伏神章: "若用神不現，卽以日月為用神"; 疾病章: "用臨日月休尋伏"; 劉 p.39, 105).
2. **A changed line carries it** (正宗 用神不上卦訣 "正卦如無變又無，就將首卦六親攻"; 啟蒙節要 in 辟諸書之謬; 黃金策 quoted in 增刪
   飛伏神章: "飛爻變爻俱無用神者，始尋伏神"): read the changed line before looking for a 伏神.
3. Otherwise the **伏神** from the palace's pure hexagram (`chart.md` §9), judged by its 飛神 and by whether it can come out —
   never from another palace (正宗 refutes 易林補遺's 乾坤來往 and "歸魂 from the palace's 4th hexagram").
4. **增刪's preference**: "予於用神不現，卽有伏神亦不用之，再占兩卦用神必現" — cast again for the same matter until the 用神 shows (復,
   卯月丙辰日, a father's illness: the 父 伏; a second cast (損) showed it 旺 → recovers now; the second son, the patient and his wife
   then each cast 漸 → 巽 with 亥 回頭克 the 父 / 世 / husband → died in the 亥 month). 正宗 rejects recasting (`casting.md` §7).
5. 劉's "四不危" (p.102–103) include "the hexagram lacks the 用神 but 日 / 月 is it"; 劉 p.103: 午月戊寅日, a wife's illness,
   既濟 — no 財 on the lines, but the month 午 is the 財 and the day 寅 its 原神 → recovered within the month.

Default (spec D9): 日 / 月 first, then a changed line that carries the 用神 (the classics' step 2; its branch dates it, 觀 → 萃
"亥月卽見子"), then the 伏神. When both exist, 劉's cases read the 伏神 and count the 日 / 月 as its help (p.70
謙 → 小過: the 卯 month is 財 and the 伏 卯 財 is read, money on 辛卯日; p.74 噬嗑: the 伏 丑 財 on the 丑 月建 is used, money on
甲辰日).

## 7. 原神, 忌神, 仇神 and whether they can act

**Definitions** (劉 p.18–19, diagram with 用神 金; 王 p.19): 原神 (元神) = what 生s the 用神; 忌神 = what 克s it; 仇神 = what 克s
the 原神 and 生s the 忌神.

| 用神 | 原神 | 忌神 | 仇神 |
|---|---|---|---|
| 父母 | 官鬼 | 妻財 | 子孫 |
| 兄弟 | 父母 | 官鬼 | 妻財 |
| 子孫 | 兄弟 | 父母 | 官鬼 |
| 妻財 | 子孫 | 兄弟 | 父母 |
| 官鬼 | 妻財 | 子孫 | 兄弟 |

By element: 用 金 → 原 土, 忌 火, 仇 木; 用 木 → 水, 金, 土; 用 水 → 金, 土, 火; 用 火 → 木, 水, 金; 用 土 → 火, 木, 水. When the 用神 is
the 世 or 應, use the 六親 that line carries in this cast.

**Can the 原神 生?** (王 p.19–22, from 增刪 卷一 元神忌神衰旺章's five 有力 and six 無力 conditions; 增刪 also names "旺 moving
in 空 or 化空" and "長生 / 帝旺 on the day" as 有力, and does not have 王's 月合 and 化合 / 合住 items)

| Can | Cannot |
|---|---|
| 日 / 月 比扶 it | it is 休囚 and static |
| it moves and 化回頭生 or 化進 | it is 休囚, moving, but 克 by another line |
| 日 / 月 生 it, or it is at 長生 on 日 / 月 | it is 休囚 and 化退 |
| 原神 and 忌神 both move (連續相生) | it is 休囚 and 化絕 or meets 絕 |
| the month 合s it (合旺) | it is 休囚 and in 墓 |
| it is 空 or 化空 but 旺 | it is 月破 or 日破 and static |
| | it is 休囚 and 化合 or 合住 |

**Can the 忌神 克?** (王 p.19–22; 增刪 元神忌神衰旺章's five and seven conditions — 增刪 adds "旺 moving in 空" as able and "化絕,
化破, 化克, 化散" as unable)

| Can | Cannot |
|---|---|
| 日 / 月 生扶 or 比扶 it | it is 休囚 and static |
| it 化進 | it is 克 by both 日 and 月 |
| it 化回頭生 | it is 休囚 and 空 or 破 |
| 忌神 and 仇神 both move | it is 休囚 and 化退 |
| 日 / 月 is its 長生 | it is 休囚 and 絕 or 化絕 |
| | it is 休囚 and in 墓 |
| | 忌神 and 原神 both move (the harm passes through the 原神) |

"倘若用神無根 … 元神有力亦難生，忌神無力何足喜" (增刪 there): 大過 → 鼎, 巳月乙未日, self-cast illness — the 忌神 未 and 元神 酉 both
move (接續相生), but the 世 亥 is 月破 and 克 by the day → died on 癸卯日, the day that clashed the 元神. 正宗 (原忌仇神論): a moving 忌神
that 化回頭克 or is clashed by 日 / 月 is "賊欲害我，是賊先受害". Mirror rules for the 仇神. Moving 原神 / 忌神 matter most: "用神 and 元神 宜變回頭之生 … 忌神 and 仇神 宜變回頭之克" (劉 p.53).
增刪's 二生 (= 忌 and 原 both moving) and 兩病 (= 原 and 仇 both moving) in illness: 劉 p.100–101.

## 8. A 用神 too weak or too strong

- **No root**: "若用神休囚空破，元神再旺也難以生扶它" — a 用神 that is 休囚 and 空 or 破 cannot be helped (王 p.19).
- **Too strong (太過)**: "太過者損之斯成" (千金賦; 野鶴: or "用爻重疊，喜墓庫以收藏" — it comes on the 墓 day; 覺子: "易理貴乎中庸，
  過猶不及"); 日 and 月 both its element or 生ing it, plus two more helpers, or many 用神 and no 忌神 — 凶 in illness
  (王 p.80–81); in money, "too many 財" is dated by their 墓 (劉 p.74; `timing.md` rule 3). 王 p.40: 需 → 復, father's illness,
  the 用神 overstrong → died on a 丁卯日.
- **Weak but rescued**: 絕處逢生 (`strength.md` §7); a moving 原神; 日 / 月 help. 劉's 四不死 (p.100–101): the 用神 on 日 / 月 with
  no 官 and no 財 in the hexagram; 身空命空; the 用神 生旺; no 用神 but the 元神 moves.

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| 增刪 | 野鶴老人《增刪卜易》, cited by 卷 / 章: 序; 卷一 八宮圖第三, 用神章8, 元神忌神衰旺章10, 月將章16, 卦變章24; 卷二 飛伏神章28, 兩現章32, 千金賦34 (我事不可命人, 他事由他動念, 忌臨身, 太過); 卷四 醫卜往治章104, 疾病章99 | `.cache/text-cn/liuyao/wikisource-增刪卜易.txt` (original `~/Desktop/newBooks/wikisource/wikisource-增刪卜易.txt`) |
| 正宗 | 王洪緒《卜筮正宗》, cited by web 章 / section: 13 諸爻持世訣; 15 用神不上卦訣; 用神分類定例, 世應論用神, 用神問答, 原忌仇神論, 卦有驗不驗論 (十八論); 啟蒙節要 and 辨易林補遺應為他人之謬 (辟諸書之謬); 第17問 | `.cache/text-cn/liuyao/quanxue-卜筮正宗.txt` (original `~/Desktop/newBooks/quanxue-卜筮正宗.txt`) |
| 劉 | 劉大鈞《納甲筮法》: 持世 p.16; 用神 by topic p.17–18; 元/忌/仇 p.18–19; 伏 and 日月 用神 p.39; 回頭生/克 p.53; 用神兩現 p.63–65; wealth p.74–89; illness p.89, 92, 100–105; office p.117; transfer p.126; missing persons p.127; lost things and lawsuits p.130 (printed pages) | `.cache/text-cn/liuyao/667006961-刘大钧-纳甲筮法.ocr.txt` (original `~/Desktop/newBooks/六爻/667006961-刘大钧-纳甲筮法.pdf`) |
| 王 | 王虎應《六爻預測自修寶典》: 六親 p.13; 持世 p.14–15; 用神 p.15–16; 用神兩現 p.16–17; 原/忌/仇 p.19–22; cases p.21, 23, 34, 38, 40, 41, 43, 44, 46, 69; topic chapters p.47–83 (PDF pages) | `.cache/text-cn/liuyao/522854944-六爻預測自修寶典.txt` (original `~/Desktop/newBooks/六爻/522854944-六爻預測自修寶典.pdf`) |
| 易谷 | 易谷《六爻》講義: 用神 p.28–29, 39–40; 六神 deciding p.31; the ID-card case p.41 (PDF pages) | `.cache/text-cn/liuyao/742438446-六爻.txt` (original `~/Desktop/newBooks/六爻/742438446-六爻.pdf`) |
| 李 | 李鵬《六爻快速推斷法》函授教程: 用神演義 and "自占代占盡取世爻為用神", chunks 9–14 | `.cache/text-cn/liuyao/549851990-六爻快速推断法-函授教程.txt` (original `~/Desktop/newBooks/六爻/549851990-六爻快速推断法-函授教程.doc`) |
