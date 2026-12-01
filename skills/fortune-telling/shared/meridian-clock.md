# The 子午流注 meridian clock (十二經納地支) and the "body clock"

Use this file to answer "which organ or channel is active now?", "is this a good hour for X?", "why do I wake at 3
a.m.?", or to give the 補瀉 timing of the 納子 method in plain words. It sets out what the classics and the 子午流注
books actually say about each 時辰. It also flags the popular claims that are **not** in these books. Use it only when
the user asks about the body clock or 子午流注 by name. This file is the skill's only 子午流注 material: the point-opening
methods (納甲, 靈龜八法) and their engine are not included, so offer no open-point timetables. For the 時辰 of a moment,
`cn calendar --date D --time T --tz Z --lon L --true-solar` gives it (`hourBranch`) in true solar time, the books'
standard (without `--true-solar`: clock time); the day starts at 子 (23:00).

How to frame answers: the clock is **a tradition**, not physiology. Say "the 子午流注 tradition assigns 01:00–03:00 to
the Liver channel", not "your liver detoxes at 1 a.m.". Persistent symptoms such as insomnia, night pain, waking with
palpitations or breathlessness go to a doctor. Points are reported as what the tradition uses. For a lay user, mention
only gentle pressing, never needling. Some points are pregnancy-cautioned (至陰 among those below): a pregnant user should ask a practitioner.

## Contents
1. The clock table
2. Where the clock comes from, and its critics
3. Each 時辰 in the tradition (what the books say; what they do not)
4. Day phases, sleep and waking in the 內經
5. The five 臟 and their times: 素問 22 藏氣法時論 and 李白清's 藏氣法時針法
6. 補瀉 timing in plain terms
7. Answering lay "body clock" questions: templates
8. Sources

---

## 1. The clock table
Hours are local **true solar** time (創新's standard), and the day starts at 子 (23:00). The channel routes and the
"多氣少血" notes are from 大成 卷五 pp.113–115. The 天象 names are from 創新 表1-1 p.7 and 單 表17 p.51. The 補/瀉 points
are from 單 表33 p.75 and 大成 pp.113–115.

| 時辰 | Clock | 天象 | Channel (經) | 氣血 (大成) | Route (起 → 終) | 瀉 (this hour) | 補 (next hour) | 本穴 | 原 |
|---|---|---|---|---|---|---|---|---|---|
| 寅 | 03–05 | 平旦 | 手太陰肺 | 多氣少血 | 中府 LU1 → 少商 LU11 | 尺澤 LU5 | 太淵 LU9 @卯 | 經渠 LU8 | 太淵 LU9 |
| 卯 | 05–07 | 日出 | 手陽明大腸 | 氣血俱多 | 商陽 LI1 → 迎香 LI20 | 二間 LI2 | 曲池 LI11 @辰 | 商陽 LI1 | 合谷 LI4 |
| 辰 | 07–09 | 食時 | 足陽明胃 | 氣血俱多 | 頭維 ST8 (大成) → 厲兌 ST45 | 厲兌 ST45 | 解溪 ST41 @巳 | 足三里 ST36 | 衝陽 ST42 |
| 巳 | 09–11 | 隅中 | 足太陰脾 | 多氣少血 | 隱白 SP1 → 大包 SP21 | 商丘 SP5 | 大都 SP2 @午 | 太白 SP3 | 太白 SP3 |
| 午 | 11–13 | 日中 | 手少陰心 | 多氣少血 | 極泉 HT1 → 少衝 HT9 | 神門 HT7 | 少衝 HT9 @未 | 少府 HT8 | 神門 HT7 |
| 未 | 13–15 | 日昳 | 手太陽小腸 | 多血少氣 | 少澤 SI1 → 聽宮 SI19 | 小海 SI8 | 後溪 SI3 @申 | 陽谷 SI5 | 腕骨 SI4 |
| 申 | 15–17 | 晡時 | 足太陽膀胱 | 多血少氣 | 睛明 BL1 → 至陰 BL67 | 束骨 BL65 | 至陰 BL67 @酉 | 足通谷 BL66 | 京骨 BL64 |
| 酉 | 17–19 | 日入 | 足少陰腎 | 多氣少血 | 湧泉 KI1 → 俞府 KI27 | 湧泉 KI1 | 復溜 KI7 @戌 | 陰谷 KI10 | 太溪 KI3 |
| 戌 | 19–21 | 黃昏 | 手厥陰心包 | 多血少氣 | 天池 PC1 → 中衝 PC9 | 大陵 PC7 | 中衝 PC9 @亥 | 勞宮 PC8 | 大陵 PC7 |
| 亥 | 21–23 | 人定 | 手少陽三焦 | 多氣少血 | 關衝 TE1 → 耳門 TE21 | 天井 TE10 | 中渚 TE3 @子 | 支溝 TE6 | 陽池 TE4 |
| 子 | 23–01 | 夜半 | 足少陽膽 | 多氣少血 | 瞳子髎 GB1 → 足竅陰 GB44 | 陽輔 GB38 | 俠溪 GB43 @丑 | 足臨泣 GB41 | 丘墟 GB40 |
| 丑 | 01–03 | 雞鳴 | 足厥陰肝 | 多血少氣 | 大敦 LR1 → 期門 LR14 | 行間 LR2 | 曲泉 LR8 @寅 | 大敦 LR1 | 太衝 LR3 |

Mnemonic (大成 p.104): 肺寅大卯胃辰宮，脾巳心午小未中，申胱酉腎心包戌，亥焦子膽丑肝通.

Channels 12 hours apart (子 膽 ↔ 午 心, 丑 肝 ↔ 未 小腸, 寅 肺 ↔ 申 膀胱 …) are **not** 表裏 pairs. Modern charts that
pair them as "opposite organs" go beyond these books. The 表裏 pairs are adjacent in the flow (肺→大腸, 胃→脾, 心→小腸,
膀胱→腎, 心包→三焦, 膽→肝).

## 2. Where the clock comes from, and its critics
- **Source text**: 靈樞 16 營氣 gives the order 肺 → 大腸 → 胃 → 脾 → 心 → 小腸 → 膀胱 → 腎 → 心包 → 三焦 → 膽 → 肝 → 肺, with a
  督/任 branch. 滑伯仁 十四經發揮 adds 「其氣常以平旦為紀，以漏水下百刻，晝夜流行，與天同度」, and 楊繼洲 glosses
  平旦 as 寅. That is why 肺 = 寅 (單 p.50). 滑壽 says it himself in 發揮 卷上: 「營氣，常以平旦之寅時為紀，由中焦而始注手太陰」,
  and adds that the 50 circuits a day 「不因漏刻而有盈縮」: however long or short the day, the circuit does not stretch (useful
  when a user asks whether the 時辰 shift with the seasons; the books' answer is no). 難經 1 (丁德用 注) ties 平旦 to the best
  pulse-taking time.
- **Oldest library use for 補瀉**: 竇漢卿's 指南 古法流注 (1295) already drains and tonifies, by 迎隨, the 五輸 of the channel
  whose qi is flourishing, and its last page gives the branch map 寅肺 … 丑肝. 高武 turned this into the point-by-point 補瀉
  table (聚英 卷二, 1529).
- **The song** 「肺寅大卯胃辰宮，脾巳心午小未中。膀申腎酉心包戌，亥三子膽丑肝通」 is printed in 問對 卷下 (十二經納支幹歌), 圖翼 卷三
  (十二經流注時序歌) and 金鑑 卷一 (地支十二經流注歌), as in 大成.
- **吳棹仙's reading** (說難 p.57): the slow 「精專之營」 goes round once a day, starting at 寅 (肺) and ending at 丑 (肝
  and 督). It is a different current from the 50-circuit 營 that runs with 衛.
- **Critics**:
  - 馬蒔 says the 內經 never fixes 肺 to 寅 alone, and that 50 circuits a day cannot fit one-channel-per-時辰 (創新 pp.49–51).
  - **張景岳, in his own words** (圖翼 卷三 十二經流注時序歌, 1624): he prints the song, traces it to 「子午流注等書，及張世賢等註釋」
    (張世賢's 圖註難經, 1510), and objects: 「其以十二時分配十二經，似乎近理；然而經之長短，穴之多寡，大相懸絕，又安能按時分配？且失五十周於
    身之義」. He keeps it only 「以俟辨正」. In the same 卷 he accepts the 寅 start of the 營 flow and the 十四經發揮 order; it is
    the one-channel-per-hour timing he doubts. (The phrase 「失經旨也遠矣」, quoted for 張 by 創新, is from 類經, which the library
    lacks.)
  - 李盛卿 objects that 督/任 are left out (創新). Modern authors call the branch numbering arbitrary (創新).
  - Not critics of the clock: 汪機 prints the song without comment (問對 卷下); his objection is to 何若愚's point-opening
    methods. 高武, who built the 納子 table, says timing by the clock is right but that treating the
    channel's 虛實 also works off the hour (聚英 卷四下 附辨).
  Give the user this context when they ask "is it real?".
- **What the books use it for**: (a) "which channel is in flow", (b) 納子 補母瀉子 timing, (c) booking a patient for the
  sick channel's hour (擇時取穴: 創新 p.23 books a 脾虛 patient at 午 for 大都 SP2). (d) In the case of 虛實夾雜, or when
  the time has passed, use the 本穴 and the 原 at the channel's hour (創新 p.23).

## 3. Each 時辰 in the tradition
For each period: the day phase (§4), the channel's 是動/所生病 headline from 靈樞 10 經脈 (via 大成 pp.113–115 and 針經
pp.7–12), any 素問 22 statement, and the **not in the books** flags. The modern "organ clock" sayings (such as "3–5
lung, so wake to breathe" or "1–3 liver detox") are not found in this library.

| 時辰 | Channel | Classical headline (經脈 是動/所生病, condensed) | 素問 22 and 內經 time notes | Not in these books |
|---|---|---|---|---|
| 寅 03–05 | 肺 | 是動: 肺脹滿, 喘咳, 缺盆中痛. 所生: 咳嗽上氣, 喘渴煩心, 胸滿, 臂內前廉痛, 掌中熱 | 平旦: 人氣始生, 病氣衰, 故旦慧 (靈樞 44). 肝病 平旦慧 (素問 22). 鷄鳴至平旦 = 陰中之陽 (素問 4) | "waking 3–5 a.m. = grief/lung" |
| 卯 05–07 | 大腸 | 齒痛頸腫; 目黃口乾, 鼽衄, 喉痹, 肩前臑痛 | 日出: 脾病 日出甚 (素問 22) | "best time to move the bowels" |
| 辰 07–09 | 胃 | 振寒善伸數欠, 惡人與火, 聞木音則惕然驚; 狂, 腹脹 | 食時 (the name means mealtime) | "breakfast is best digested now" (the 時辰 name is old; the dietary rule is modern) |
| 巳 09–11 | 脾 | 舌本強, 食則嘔, 胃脘痛, 腹脹善噫; 身體皆重 | 隅中 | "best time for mental work" |
| 午 11–13 | 心 | 嗌乾心痛, 渴而欲飲; 目黃脅痛, 臂內後廉痛, 掌中熱 | 日中: 人氣長, 長則勝邪, 故安 (靈樞 44). 心病 日中慧 / 肺病 日中甚 (素問 22). 午時一刻一陰生 (大成 p.109) | "nap at noon for the heart" |
| 未 13–15 | 小腸 | 嗌痛頷腫, 不可回顧; 耳聾目黃, 頰腫 | 日昳: 脾病 日昳慧 (素問 22) | — |
| 申 15–17 | 膀胱 | 頭痛目似脫, 項似拔, 脊痛腰似折; 痔, 瘧, 狂癲 | 晡時/下晡: 肝病 下晡甚, 肺病 下晡慧, 脾病 and 腎病 下晡靜 (素問 22). 日西 陽氣已虛, 氣門乃閉 (素問 3) | "drink water now" |
| 酉 17–19 | 腎 | 飢不欲食, 面黑, 咳唾有血, 喘; 心如懸; 嗜臥, 足下熱痛 | 日入 → 秋: 人氣始衰, 邪氣始生, 故加 (靈樞 44) | "kidney energy storage" |
| 戌 19–21 | 心包 | 手心熱, 肘臂攣急, 腋腫, 胸脅支滿, 心中憺憺大動, 喜笑不休; 煩心心痛 | 黃昏: 日中至黃昏 = 陽中之陰 (素問 4) | — |
| 亥 21–23 | 三焦 | 耳聾渾渾焞焞, 嗌腫喉痹; 汗出, 目銳眥痛, 頰痛, 耳後肩臑肘臂外痛 | 人定: 暮而收拒, 無擾筋骨, 無見霧露 (素問 3) | "must be asleep by 11 p.m." (the books give the 暮而收拒 principle, not a bedtime) |
| 子 23–01 | 膽 | 口苦善太息, 心脅痛不能轉側, 面微有塵; 頭痛, 頷痛, 缺盆腫, 馬刀俠癭, 瘧 | 夜半: 人氣入藏, 邪氣獨居於身, 故甚 (靈樞 44). 夜半 = 合陰, 大會 (靈樞 18). 子時一刻一陽生 (大成 p.109). 肝病, 肺病 夜半靜; 心病 夜半甚; 腎病 夜半慧 (素問 22) | — |
| 丑 01–03 | 肝 | 腰痛不可俯仰, 丈夫㿉疝, 婦人少腹腫, 嗌乾面塵; 胸滿嘔逆, 飧泄狐疝, 遺溺閉癃 | 雞鳴: 合夜至雞鳴 = 陰中之陰 (素問 4) | "waking 1–3 a.m. = liver detox / anger" |

### 3b. 單玉堂's uses of the 納子 母/子 points (單 講稿 pp.79–83; practitioner material, reported)
The ebook keeps only entries 7 (part) to 11. Entries 1–6 (肺 … 小腸) and 12 (肝) are missing from both the PDF and the
OCR.

| Channel | 補 母穴, next hour: the conditions 單 names | 瀉 子穴, own hour: the conditions 單 names |
|---|---|---|
| 膀胱 | 至陰 (BL67) at 酉: cold-type tearing, 目翳, nasal block, cold feet. Moxa for enuresis and difficult labour (practitioner and obstetric context only; 至陰 is pregnancy-cautioned). 補井當補合 → add 委中 (BL40) | 束骨 (BL65) at 申: damp-heat 淋, occipital headache, stiff neck and back of 太陽 type, some boils |
| 腎 | 復溜 (KI7) at 戌: night sweats, oedema, numb legs, blood-streaked cough, dim sight; 陽虛 and 陰虛 patterns | 湧泉 (KI1) at 酉: 腎 heat, febrile convulsion in children (an emergency → doctor), loss of voice, 喉痹, fainting |
| 心包 | 中衝 (PC9) at 亥: 心血不足, 虛煩, sudden heart pain with cold limbs, a 表證 that cannot sweat. Add 曲澤 (PC3) | 大陵 (PC7) at 戌: 心火, mental agitation, 掌中熱, chest-rib pain, red eyes, some skin sores |
| 三焦 | 中渚 (TE3) at 子: tinnitus, deafness, dizziness, finger stiffness, 元氣 weakness | 天井 (TE10) at 亥: 癲狂, sudden loss of voice, outer-arm and post-auricular pain, itching rashes |
| 膽 | 俠溪 (GB43) at 丑: tinnitus, deafness, dizziness, sighing, numb lateral leg | 陽輔 (GB38) at 子: one-sided headache, 缺盆 swelling, ear pain, rib-side, hip, knee and lateral-shin pain |

Why the "not in the books" column matters. Users often bring these claims. The honest answer is that the 子午流注
classics assign the hour to the channel and time the needling by it. They do not say that waking at that hour means
that organ is diseased.

## 4. Day phases, sleep and waking in the 內經
- **靈樞 44 順氣一日分為四時**: 「以一日分為四時，朝則為春，日中為夏，日入為秋，夜半為冬」. Most illnesses are
  旦慧，晝安，夕加，夜甚: the patient is clearer in the morning, steady by day, worse at dusk and worst at night. This
  is the classic's general statement on daily rhythm of symptoms.
- **素問 3 生氣通天論**: 「平旦人氣生，日中而陽氣隆，日西而陽氣已虛，氣門乃閉。是故暮而收拒，無擾筋骨，無見霧露」.
  Settle down in the evening.
- **素問 4 金匱真言論**: 平旦至日中 is 陽中之陽, 日中至黃昏 陽中之陰, 合夜至雞鳴 陰中之陰, and 雞鳴至平旦 陰中之陽.
- **靈樞 18 營衛生會**: 衛 runs 25 circuits in the yang and 25 in the yin. 夜半而大會，萬民皆臥，命曰合陰; 平旦陰盡而陽受氣.
  The young 晝精而夜瞑. The old 「晝不精，夜不瞑」, because their 營氣衰少而衛氣內伐. 大成 p.19 quotes 難經 46 to the
  same effect: 老人卧而不寐.
- **靈樞 28 口問** (§28.6): 「陽氣盡，陰氣盛，則目瞑；陰氣盡而陽氣盛，則寤矣」. For frequent yawning it prescribes
  「瀉足少陰，補足太陽」.
- **靈樞 80 大惑論** (§80.10): sleeplessness is 「衛氣不得入於陰，常留於陽…陽蹻盛…故目不瞑」.
- **單**'s clinical notes on sleeplessness (attributed; practitioner material): 大陵 (PC7) + 太溪 (KI3) for 虛煩不眠, as
  心腎相交 (p.50, p.78). For 心腎不交 / 陰虛火旺 insomnia, the 心經 滎 and 輸 plus 然谷 (KI2) and 太溪 (p.121). 神門 (HT7)
  lists 失眠 (p.140), and so does 太溪 (p.146).
- What this means for a lay "I wake at 3 a.m." question: the 內經 explains waking by 衛 failing to stay in the yin. It
  does not tie the hour of waking to a named organ. The 時辰 → channel mapping is the 子午流注 overlay.

## 5. The five 臟 and their times

### 5.1 素問 22 藏氣法時論 (the classical "organ timetable")

| 臟 | Rules (主) | 主治 channels | 起 (recovers) | 愈 (gets better) | 加/甚 (worsens) | 持 (holds) | Day of the illness: 慧 / 甚 / 靜 |
|---|---|---|---|---|---|---|---|
| 肝 | spring, 甲乙 | 足厥陰, 少陽 | 春, 甲乙 | 夏, 丙丁 | 秋, 庚辛 | 冬, 壬癸 | 平旦 (寅) / 下晡 (申–酉) / 夜半 (子) |
| 心 | summer, 丙丁 | 手少陰, 太陽 | 夏, 丙丁 | 長夏, 戊己 | 冬, 壬癸 | 春, 甲乙 | 日中 (午) / 夜半 (子) / 平旦 (寅) |
| 脾 | 長夏, 戊己 | 足太陰, 陽明 | 長夏, 戊己 | 秋, 庚辛 | 春, 甲乙 | 夏, 丙丁 | 日昳 (未) / 日出 (卯) / 下晡 (申–酉) |
| 肺 | autumn, 庚辛 | 手太陰, 陽明 | 秋, 庚辛 | 冬, 壬癸 | 夏, 丙丁 | 長夏, 戊己 | 下晡 (申–酉) / 日中 (午) / 夜半 (子) |
| 腎 | winter, 壬癸 | 足少陰, 太陽 | 冬, 壬癸 | 春, 甲乙 | 長夏, 戊己 | 秋, 庚辛 | 夜半 (子) / 四季 (辰戌丑未) / 下晡 (申–酉) |

The general law (素問 22): 「邪氣之客於身也，以勝相加，至其所生而愈，至其所不勝而甚，至於所生而持，自得其位而起」. The
patterns repeat by season, by day stem and by hour. The chapter also says the five 臟 「間甚之時，死生之期」 can be fixed.
Its prognostic death-day statements belong to the clinical tradition and are reported as such. The mapping from the
named day-phases to 時辰 is the usual reading (下晡 is late afternoon, around 申/酉), not a statement of the text.

### 5.2 李白清's 藏氣法時針法 (淵藪 pp.37–39, 55–56; a modern proposal)

| 臟 | Day | Hour (its 慧 time) | Main points | Add |
|---|---|---|---|---|
| 肝 | 甲乙 (spring best) | 平旦 | 太衝 LR3 (原) + 光明 GB37 (膽 絡) | 章門 LR13 (臟會) |
| 肺 | 庚辛 | 下晡 | 太淵 LU9 + 偏歷 LI6 | 章門 |
| 腎 | 壬癸 | 夜半 | 太溪 KI3 + 飛揚 BL58 | 章門 |
| 心 (心血管 section) | 丙丁 | 日中: 實 in the first half of 午 (迎而奪之), 虛 in the second half (隨而濟之) | 神門 HT7, 支正 SI7, 公孫 SP4, 內關 PC6 | — |
| 脾 | (戊己, 日昳 by the same logic) | — | (太白 + 豐隆 by the same logic) | — |

The 心 and 脾 subsections of ch.3 are missing in the library ebook. The 脾 row follows the stated logic (the 原 of the 臟 +
the 絡 of the paired 腑) and is marked as inferred. The author allows other days at the same hour ("其他日干…亦可"), with
the organ's own season and days best.

## 6. 補瀉 timing in plain terms
- **迎 and 隨** (靈樞 1 九針十二原: 「迎而奪之者瀉也，隨而濟之者補也」; 針經 p.3 「迎隨逆順，須曉氣血而升沉」): draining
  meets the qi as it arrives, so it is done during the channel's hour. Tonifying follows the qi after it has passed, so it
  is done in the next hour (單 p.73; 大成 pp.113–115). 高武, the author of the table, explains it with 肺 and 大腸: at 寅
  the qi enters 肺 and at 卯 大腸, so they are drained then; at 卯 the qi has left 肺 and at 辰 大腸, so they are tonified
  then (聚英 卷四下 附辨).
- **Moxa by the clock** (practitioner information; lay users: no moxa): 千金's rule 「正午以後。乃可灸」 (no needling or moxa
  in the early morning, 「穀氣虛。令人癲眩」; emergencies excepted) is quoted in 聚英 卷三 相天時 and 資生 卷二. 高武 comments that
  at 午 the qi is in the 心 channel and at 未 in the 小腸, so the noon rule fits only their points (極泉 … 少衝, 少澤 … 腕骨);
  every other channel has its own hour, and he doubts that the noon rule is really 孫思邈's (聚英 卷三 相天時).
- **Inside the hour**: the first half drains and the second half tonifies (單 p.73 for 肺 寅時; 淵藪 p.55 for 心 午時).
- **The moon and weather** (素問 26 八正神明論, via 單 p.192): 「天寒無刺，天溫無疑，月生無瀉，月滿無補，月郭空無治」.
- **Season and depth** (針經 p.3; 玉龍經 p.27): 春夏刺淺, 秋冬刺深. Thin people get shallow needling and heavy people deep.
- **Twirling numbers and sex/forenoon rules** (說難 p.57; 針經 p.3: 「男子左瀉右補，女子右瀉左補」): these are
  practitioner technique, not for lay users.
- For lay users all of this reduces to "the tradition presses or treats the channel's point during its hour to drain,
  and just after to tonify". The user should not attempt needling.

## 7. Answering lay "body clock" questions: templates
1. **"Which organ is active now?"** Convert the time to local true solar time (or say you are using clock time). Name the
   時辰 and the channel. Add one classical line from §3, and the 納子 points (瀉 now, the previous channel's 補 now).
   Close with: "This is the 子午流注 tradition's view, not a medical measurement."
2. **"I wake at 1–3 / 3–5 a.m. — is it my liver / lungs?"** Say three things.
   - The tradition assigns 丑 (01–03) to 肝 and 寅 (03–05) to 肺.
   - The classics explain waking by 衛氣 not staying in the yin (靈樞 80, 28) and by age (靈樞 18). They do not say
     that waking at a given hour diagnoses that organ.
   - Persistent insomnia should be checked by a doctor (sleep apnoea, depression, thyroid, medication and pain are
     common causes).
   If asked what the tradition does: 單 uses 大陵 (PC7) + 太溪 (KI3) for 虛煩不眠, and lists 神門 (HT7) and 太溪 for
   失眠. Gentle pressing only for a lay user.
3. **"When should I eat / exercise / sleep?"** The books give no meal or exercise timetable. You can quote the 天象 name
   食時 (07–09) for 辰 and 素問 3's "settle in the evening, avoid exertion and night mist". Label anything more specific
   as modern advice.
4. **"Best time to treat my X?"** For an organ (臟) illness: its own channel hour (納子), its 藏氣法時 「慧」 time and
   days (§5). A practitioner would book the patient then. For acute or
   serious symptoms there is no waiting: 李梴 「急病不拘開闔」. See a doctor.
5. **"Is the body clock scientifically proven?"** Report the tradition, its critics (§2) and 創新's position (more
   research is needed; the 10-day rhythm has no counterpart in chronobiology). Do not claim proof either way.
6. **Time-zone traps**: daylight-saving time, and living far from the zone meridian, can move the 時辰 by an hour or
   more. Take daylight saving off the clock (午時 = 12:00–14:00 on a summer clock), or use `cn calendar … --true-solar
   --lon L`, which handles both. With true solar time, 子時 (and the new 干支 day) begins at 23:00 *local sun time*.

## 8. Sources

| Tag | Book | Local text |
|---|---|---|
| 大成 | 針灸大成 卷五 (十二經病井滎輸經合補虛瀉實 pp.113–115; 納地支歌 p.104; 論子午流注法 p.109) | `.cache/text-cn/ziwu/针灸大成.pdf.txt` |
| 單 | 單玉堂子午流注與靈龜八法講稿 (納子法 pp.73–83; 表17 p.51; 表33 p.75) | `.cache/text-cn/ziwu/单玉堂子午流注与灵龟八法讲稿.pdf.txt` |
| 創新 | 子午流注創新與應用 (表1-1 p.7; 納子 pp.23–24; critiques pp.49–52) | `.cache/text-cn/ziwu/子午流注创新与应用.pdf.txt` |
| 說難 | 子午流注說難 (營 p.57) | `.cache/text-cn/ziwu/子午流注说难（图文版）.pdf.txt` |
| 淵藪 | 子午流注針法理論淵藪 (藏氣法時針法 pp.37–39, 55–56) | `.cache/text-cn/ziwu/子午流注针法理论渊薮.pdf.txt` |
| 針經 | 子午流注針經 (賦 p.3; channel pages pp.7–12) | `.cache/text-cn/ziwu/子午流注针经.pdf.txt` |
| 玉龍經 | 扁鵲神應針灸玉龍經 (p.27) | `.cache/text-cn/ziwu/扁鹊神应针灸玉龙经.pdf.txt` |
| 靈樞 | 黃帝內經靈樞 ch.1, 10, 16, 18, 28, 44, 80 (+ 難經 1, 46) | `.cache/text-cn/ziwu/黃帝內經靈樞-{I,II,III}.md.txt` |
| 素問 | 黃帝內經素問 ch.3 生氣通天論, 4 金匱真言論, 22 藏氣法時論, 26 八正神明論 | `.cache/text-cn/wuyun/黃帝內經素問-I.txt` (ch.22 at L24305ff.) |
| 聚英 | 高武《針灸聚英》 (明, 1529), 中醫笈成 text (卷二 補瀉 table; 卷三 相天時; 卷四下 附辨) | `.cache/text-cn/jicheng/針灸聚英.txt` (original `…/jicheng/針灸聚英 (jicheng.tw).html`, https://jicheng.tw/tcm/book/針灸聚英/index.html) |
| 指南 | 竇漢卿 (竇傑)《針經指南》 (元, 1295), 中醫笈成 text (古法流注) | `.cache/text-cn/jicheng/針經指南.txt` (original `…/jicheng/針經指南 (jicheng.tw).html`, https://jicheng.tw/tcm/book/針經指南/index.html) |
| 發揮 | 滑壽《十四經發揮》 (元, 1341), 中醫笈成 text (卷上) | `.cache/text-cn/jicheng/十四經發揮.txt` (original `…/jicheng/十四經發揮 (jicheng.tw).html`, https://jicheng.tw/tcm/book/十四經發揮/index.html) |
| 圖翼 | 張介賓 (張景岳)《類經圖翼》 with 《類經附翼》 (明, 1624), 中醫笈成 text (卷三 十二經流注時序歌) | `.cache/text-cn/jicheng/類經圖翼.txt` (original `…/jicheng/類經圖翼 (jicheng.tw).html`, https://jicheng.tw/tcm/book/類經圖翼/index.html) |
| 問對 | 汪機《針灸問對》 (明, 1530), 中醫笈成 text (卷下 十二經納支幹歌) | `.cache/text-cn/jicheng/針灸問對.txt` (original `…/jicheng/針灸問對 (jicheng.tw).html`, https://jicheng.tw/tcm/book/針灸問對/index.html) |
| 金鑑 | 吳謙 等《醫宗金鑑·刺灸心法要訣》 (清, 1742), 中醫笈成 text (卷一 地支十二經流注歌) | `.cache/text-cn/jicheng/醫宗金鑑·刺灸心法要訣.txt` (original `…/jicheng/醫宗金鑑·刺灸心法要訣 (jicheng.tw).html`, https://jicheng.tw/tcm/book/醫宗金鑑/刺灸心法要訣/index.html) |
| 資生 | 王執中《針灸資生經》 (南宋, 1220), 中醫笈成 text (卷二) | `.cache/text-cn/jicheng/針灸資生經.txt` (original `…/jicheng/針灸資生經 (jicheng.tw).html`, https://jicheng.tw/tcm/book/針灸資生經/index.html) |

`…` = `~/Documents/projects/ChronoAcupuncture/referenceBooks`. The jicheng texts have no pages; they are cited by
卷 and heading.
