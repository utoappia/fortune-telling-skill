# Topic playbooks, report template and stance

Use this file when a user asks about a life area (career, money, lawsuits, relationships, family, children and
pregnancy, health and accidents, study, moving and travel), when you need to time an event, and when writing up a
reading. Each playbook lists the star, palace and timing signals, the school differences that matter, and the books'
own outcome readings.

Contents: §1 missing or uncertain birth time (fixing the hour from events, folk rectification) · §2 career (incl.
lawsuits, 官災, prison) · §3 wealth (levels, 正財 / 偏財, loss and debt, timing) · §4 marriage (incl. 剋夫 / 剋妻, 女命 格,
describing the partner, early / late marriage, number of marriages) · §5 children, pregnancy, parents, siblings ·
§6 health, injury, accidents · §7 study and exams · §8 moving, travel, emigration · §9 timing checklist · §10 report
template · §11 stance · §12 Sources. Lifespan and death years: `luck-cycles.md` §9.1. Lucky colours, directions,
numbers and places (用神 in daily life, as culture): `practical-elements.md`.

Main sources: 陸 ch.11–13 (六親, 財官 network, wealth / rank / talent, marriage cases, health); 培訓資料 ch.4–18 (財運,
官運, 婚姻, 子女, 職業, 病傷殘, 事故 — a 涵辰-school course); 林 十神與六親 and 實例篇 cases; 看病; 程佩; 破繹 ch.5; 云博 ch.11, 14–18;
the classics 淵海子平 (淵海), 子平真詮 (with 子平易's commentary) and 三命通會 (三命). Old books phrase many outcomes as
fate (剋妻, 妻亡, 牢獄, 夭折); this file reports them attributed to their source, as the tradition reads them.

Every topic uses the same three steps: (1) the relevant star (ten god) — present? strong? favourable?; (2) the
relevant palace (pillar) — calm, combined, clashed, void?; (3) timing — which 大運 / 流年 bring or activate them.

## 1. Missing or uncertain birth time (三柱 reading, 定時辰)
With `--no-hour` the engine drops the hour pillar from all counts. Children (時柱) and later-life themes are weakly
supported; strength verdicts near a boundary may flip with the hour. Offer a reading from year, month and day, and if
the user wants, test candidate hours against known events (marriage year, children, moves) — 破繹 notes the hour is
the only pillar a date leaves open, and 培訓資料 uses "試斷" (checking past years) to settle doubtful structures.
If a recorded time sits near a 時辰 boundary, first check solar time and the 子時 rule (GUIDE §1) before calling the
hour unknown. Twins: GUIDE §5.

**What the books say about fixing the hour.** No book in the library gives a step-by-step 定時辰 method from life
events. The nearest statements:
- 陸 (pp.42–43): the birth moment is a fixed, objective fact, though many people do not know theirs; readings hold
  only statistically (he quotes 梁湘潤's "百分之六、七十的或然律"). In a worked case he keeps the hour 徐樂吾 chose for
  瞿鴻禨 (丁丑) because its clash with the 癸未 month explains why 瞿 never returned to office (p.266 note 6) — an hour
  accepted because it fits the life.
- 破繹 (p.5): practitioners who read celebrities "simulate" an hour from the person's behaviour; anyone fluent can find
  an hour "that matches the luck and the events". The authors read their 70,000 celebrities from three pillars only,
  arguing that year, month and day already carry most of the information. *Synthesis:* because some fit is easy to
  find, a fitted hour is a working hypothesis, not proof.
- 淵海 李峰 reads 趙匡胤 without his hour: "雖不知生時，前三柱已判定" his 驛馬 life (p.674).
- 三命 §7.4 (ch.52): the early and late parts of one 時辰 ("一時有八刻") give different outcomes — its twin rule.

**Procedure** (*synthesis* built from the books' 六親 and timing rules; tell the user it is a method, not a book rule):
1. Run `cn bazi --no-hour …` for the three-pillar base. Narrow the window if the user can ("morning" = 卯辰巳).
2. Run `cn bazi --time HH:MM …` once per candidate 時辰, at its middle (00:00 子, 02:00 丑, 04:00 寅 … 22:00 亥). A
   birth between 23:00 and 24:00 also changes the day under the default 子初換日: test both days, or use `--late-zi`.
3. Ask for three to six dated events with clear signals: marriage and divorce years; which parent died first and when;
   number and order of siblings; number, sex and birth years of children; big career changes; moves abroad;
   accidents or surgery.
4. Compare what the hour changes: (a) the hour pillar itself — children's star and the 長生 stage of the 子星 on the
   hour branch (§5), the spouse star "only in the hour = late marriage" (§4), the 培訓資料 folk rules (below);
   (b) the strength verdict and the 用神 when `strength.percent` sits near a grade boundary — this flips which 大運
   and 流年 count as good, so test the event years against each candidate's 喜忌; (c) natal interactions of the
   hour branch (clashing the day branch = spouse palace, or the month); (d) the 小運 (hour method) for childhood
   events. The 大運 and 流年 pillars do not change with the hour, and the 起運 age moves only by days.
5. Keep the candidate that explains the most events with the fewest special pleadings. Show the top one or two with
   the reasons, and keep hour-dependent topics (children, later life) hedged.

**Folk rectification.** 培訓資料 (pp.29–30) also lists folk rectification methods, claiming "90% 以上" accuracy
without data: the pregnancy number by hour group (子午卯酉 hours: a boy is the 1st / 4th / 7th pregnancy, a girl the 2nd / 5th / 8th; 辰戌丑未 and
寅申巳亥 shift by one — miscarriages and children who died count); face shape (子午卯酉 round, 寅申巳亥 long, 辰戌丑未
uneven); hair whorls; moles by day stem; siblings' order and number; little-finger length; posture at birth; build
and voice; and **which parent dies first**: each 時辰 is split into three 刻 (head, middle, end) and each 刻 is said to
mean "先剋母", "先剋父" or "父母在" (e.g. 子 hour: head — mother first, middle — both living, end — father first; 丑
hour: head — both living, middle — father first, end — mother first). Give these as the course's folk rules if asked;
checking past events with the user is more reliable.

## 2. Career and talents
- **Structure first**: the 格局 (`pattern`) and the dominant groups (`elementCounts.tenGodGroups`) describe how the
  person works: 官 = institutions, rules, rank; 殺 = pressure, competition, command, crisis work; 印 = learning,
  credentials, care, advisory roles; 食神 = craft, food, art, teaching; 傷官 = performance, innovation, critique,
  technical brilliance; 財 = business, management, money; 比劫 = partnerships, sales, self-employment.
- **Three domains** (陸 pp.244–245): economic (日主 ↔ 財), political (日主 ↔ 官殺: position, power) and knowledge
  (印 → 日主 → 食傷: absorbing, then releasing). Ask which domain the chart's weight sits in before naming a job.
- 陸's 財官 network (ch.12): money, authority and talent are read through 財, 官殺 and 食傷 and how they connect to
  the day master: 食傷生財 (talent turns into income), 財生官 (money supports position), 官印相生 (position backed by
  credentials), 殺印相生 or 食神制殺 (power under pressure).
- **Five 官殺 forms** (陸 pp.251–253): 官印相生 (weak day master, 用 印: integrity, office, academia, research);
  財官雙美 (strong day master, 用 財: business plus position); 殺印相生 (weak, 用 印: "殺主武，印主文" — military,
  police, judiciary, law rather than commerce); 財滋弱殺 (strong day master, light 殺, 用 財); 食神制殺 / 傷官駕殺
  (day master and 殺 evenly matched); 陽刃駕殺 for a 刃 chart. Both "scholar" and "officer" charts can be 官印相生:
  印-dominant leans to scholarship, 官-dominant to command (陸 pp.281–286).
- **By the ten god that is 用** (陸 p.259): 正印 → teachers, professors, civil servants, clergy, nurses; 偏印 →
  technical and freelance work, artists, doctors, journalists, editors, fortune tellers, counsellors; 食神 → teachers,
  scholars, doctors, consultants, writers, food, presenters; 傷官 → artists, designers, actors, craftspeople,
  lawyers, guides (the same list sits with the ten-god meanings in `ten-gods.md` §6).
- 培訓資料: if 官殺 outweigh 食傷 → institutional / public employment; if 食傷 dominate → freelance and independent work;
  正財 stronger → steady trade (shops); 偏財 stronger → active trade (sales, wholesale, production, agency);
  strong 傷官 + 偏財 with weak 官印 → business. It also says 官得財輔 or 財資七殺 help only when the 官殺 are favourable
  (pp.82–83).
- **Industries by element**: 培訓資料 and 云博 (pp.254–256) list trades for each element (metal: machinery,
  electronics, finance, vehicles, law enforcement; water: trade, transport, media, travel, hospitality; wood:
  education, publishing, culture, plants, furniture, civil service; fire: energy, electricity, restaurants, light,
  media; earth: real estate, construction, agriculture, storage). Use the **用神 element**, or — 云博's second route —
  a 忌 element that the chart firmly controls. 破繹 argues that the ten-god personality profile (like an aptitude
  test) is a better guide than the 用神 element; present both.
- **Timing**: 官 / 印 periods for promotion or exams, 財 / 食傷 periods for business; a clashed month pillar or 驛馬
  activation for job changes. 傷官 against a 正官 structure = conflict with authority.
- **Lawsuits, 官災 and prison** — one scale, all read from the 官殺 (培訓資料 ch.10 pp.124–127, 涵辰; 云博 ch.15
  pp.235–242): 官 as a strong, fed 用 → office; 官 as 用 and strong, or as a weak 忌 → a good job; 官 as a weak 用 or a
  strong 忌 → lawsuits; 官 as a weak 用 that is controlled, or a strong 忌 that is fed → prison. 培訓資料's prison
  configurations: 身弱 using 比劫 with 官殺 strong as 忌; 身弱 with 官殺混雜; 身旺 using a 官 that is hurt; 官 as 忌 in a
  從 or 化 chart; the time and length come from the luck. It also says 神煞 such as 天羅地網 do not cause prison, and that
  identical charts differ by 風水. 云博 (p.236) adds the kind of offence: 官 as 用 dissolved by 印 → political or
  document offences; 官 and 財 at odds → bribery, money or women; 官 as 用 attacked by 食傷 → offences of one's own
  doing (violence, robbery, rape); 官 and 比劫 at odds → being taken in by accomplices; a small harmful 官 → only
  litigation. 陸's 李師科 (`worked-examples.md` §12) is a robbery and execution read the same way.
- **Case lessons on arrest and release** (林 pp.150–155, 233–234): "犯官非、坐牢並不一定是什麼隔角煞，當走到忌神運之時，也會
  坐牢". A 身旺極 丙 using 庚辛 (辛巳 庚寅 丙午 甲午) was detained in 1994 甲戌 — 寅午戌 fire 局 plus 甲 clashing 庚 — and
  released after 39 days in the 戌 month ("火入庫"); 林 times the reinstatement by the 丙子 month (丙辛 化水, 子沖午) and
  the 乙亥 year, reads two helpers from the 天乙 branches (酉 = 財 = a businessman who paid, 亥 = 殺 = an official), and
  predicts renewed 官非 and danger to life in the 甲申 decade (天剋地沖 with the 庚寅 month). A cold 財多身弱 甲 (庚子 己丑
  甲子 甲子) entered a 癸 印 decade — "印旺財絕" — robbed, was jailed in 1991 辛未 and freed in 乙亥 1995 when 亥 clashed
  the 巳 of the luck. Pattern: arrest when the 忌 element peaks or the 用 is clashed; release when the 忌 goes into its
  store, is clashed or is combined away.
- **Relatives' 官災** (云博 ch.11 pp.179–181, 188–190): read from that relative's star — trouble when, as 用, it is
  controlled, or as 忌 it is fed or loses its restrainer. A 從弱 庚's mother (己 印, fed by 丙) was jailed in a 庚辰 year
  when 申子辰 bound the 申 that had held the 官 寅 back; a 丁's father (申 財 under 巳午 attack) was jailed in a 壬戌 year
  (戌 clashed the 辰 that drained 巳) and freed in 丁卯 when the 酉 decade bound 巳; a 庚 woman's husband (巳 官, held by
  子) was promoted in the years 巳 was restrained and jailed in 壬午, when 午 clashed 子 (p.190). Third-party readings:
  consent first (§11).
- **Being the victim** (云博): in a 從強 chart the 官殺 is a 忌; a 庚 year striking a 甲 woman's day stem directly in a 甲子
  decade is his reading of a rape on the way to school (pp.98–99, 127–128); a man's wife assaulted before marriage is read
  from his 財 (wife) darkened by an unrestrained 辰 (pp.172, 199). The offender side is the 官 as a hurt 用 (a 從弱 壬 whose
  戊 官 is drained by 申: a rape conviction, p.123). For a legal decision the user still needs a lawyer.

## 3. Wealth
Read in this order: (1) how the chart holds money (level, below); (2) how it earns (正財 / 偏財, 食傷生財, 官印 route);
(3) loss signals; (4) timing. Money questions get periods and tendencies, never sums or picks.

**3.1 Level (富 grades)**
培訓資料's grid (ch.8 pp.119–120, 涵辰; rephrased): wealth shows when 財 is favourable and strong and fed (by 食傷),
or when 財 is unfavourable but small and controlled; strain shows when favourable 財 is weak and attacked, or
unfavourable 財 is strong and fed. Its full list adds: a strong day master with no 財 = poor; a **weak** one with no 財 =
rich; "不論喜忌，只要財星對日干有利，有財". 從 structures: 從強 needs a faint 財 that is controlled ("從強格中財有根，
行財運時，窮至徹骨"); 從財 with the 財 in the day branch or combining the day master = great wealth, or 財 fed by 食傷;
從兒: "無財泄食傷為富", but poor when the 食傷 feed a 財 that is then controlled; 從官 wants a 財 feeding the 官; a
yang-stem 化格 is read as wealth. Grading (ch.23 p.168): a strong, fed 用 or a weak, controlled 忌 = a high 格局;
the course adds 先天風水 and face reading as further gauges (its school's claims).

Classical and modern rules (陸 pp.244–250; 三命 §6.46–6.53 ch.42–43; others as cited):
- **財 commanding the month** and rooted there ("何知其人富？財氣通門戶", 滴天髓 via 陸); 財 in the month = 得時, in
  the day = 得位, in the hour = 有成 (late, self-made); 財 only in the stems without branch support is "虛".
- **食傷生財** = self-made wealth through skill; 財旺生官 = wealth that leads to position ("因富致貴").
- **用財須身旺**: a strong day master (建祿, 專祿, 歸祿 help) can hold 財; a weak one is "富屋貧人" (handles money that
  is not his). A strong day master using 財 fears 比劫 and wants 官殺 as a guard; a weak one may use 比劫 (partnership,
  agency, intermediary or hands-on work). 刃 / 劫 facing 財 need 食傷 as the hinge; an 印 helping a weak day master
  must not block the 財 ("財印不相礙").
- **財宜藏**: 財 hidden in branches is steady, exposed 財 is spent or contested easily ("藏則豐厚，露則虛費"); 唐子培's
  財 sits in the branches with 傷官 above, so 比劫 luck could not seize it (陸 p.247). But when 比劫 are present 三命
  prefers the 財 exposed ("使人共見則不能奪"). **財來就我**: the 財 stem combining the day stem (葉澄衷, 陸 p.249).
- 偏財 = "money of the many" (trade, commissions); 劫 / 比 in the year or month = family money divided. All tendencies,
  never sums.
- 財庫: 辰戌丑未 storing the 財 element. 培訓資料 (涵辰) says a clash that opens it in luck can release money if 財 is
  favourable, and 三命 §6.61 keeps "財官入庫，不沖不發" for a store with nothing 透. 子平真詮 rejects the saying (pp.125–128):
  a clash moves the store's earth, not what it holds — it may help an earth 財, it harms a water 財 in 辰; the later
  compromise is "透怕沖，不透要沖". Details in `fundamentals.md` §4 and `strength-and-useful-god.md` §4.8 (which also
  has the disputed 墓 luck rule). 林 (p.91) gives a 財庫 table by day-stem element ("若要富財須藏庫") and a life-stage
  rhyme for 墓庫 luck: "少年墓庫，糊糊塗塗；中年墓庫，顛倒反覆；老年墓庫，發財發富" — "仍須看喜忌" (p.86).
- **子平真詮's 財格** (pp.87–88, 200): the 財格 is 成 by 財旺生官; by 財逢食生 with a strong day master helped by 比;
  or by 財格透印 with 財 and 印 placed so they do not clash; "財用煞印 … 格成富局". It is 敗 when 財 is light, 比劫 heavy
  and 七殺 exposed. 子平易 (pp.104–105): "成格者非富即貴，敗格者非貧即夭" — but a 成 格 of low quality is nearly 破,
  and how poor a 敗 格 ends up depends on the society.
- **淵海 論正財** (pp.252–254): "財要得時，不要財多"; a strong day master can carry it (俞大猷: 身旺任財, "富貴雙全"). An
  乙 day under five earths with luck against it was "貧薄無比" and became a thief. A 戊 facing strong water 財 was
  "破敗不已" until a 丙戌 印比 decade: "勃然而起，財富巨增". In a 從財 chart the reverse holds: help for the day master
  ruins, more 財 enriches.
- **Position = when** (三命 §6.51): 財 in the month = wealth young ("少年富貴"), but a weak hour plus 劫 = "先富後貧";
  財 only in day and hour, with no 劫 = "自家成立，中晚之年大發"; 財多身弱 rises when luck brings 印 / 比 or a 三合 that
  helps the day master. "月上偏財，無劫無敗，富甲人間".
- **破繹's test** (pp.147–150): billionaires' three-pillar charts (Buffett, Gates, Bezos, Slim, Ortega, Bloomberg,
  Ellison) are 比劫強 with 食傷生財, or 官印相生 — consistent with the tradition — but countless people share these
  structures, so the size of a fortune cannot be read ("多此一舉"). Every chart has 財; the structure says how a person
  earns: 食傷生財 = persist with your own ideas; 官印相生 = cultivate networks; 比劫強旺 = "財來財去", manage risk.
- Named 外格 (三命 §6.6 飛財, §6.7 破財): a chart without visible 財 whose strong day branch clashes the 財 out of
  the opposite branch "多能橫發取不意之財" — 破財 here means "breaking out" 財, not losing it. See `classical-patterns.md`
  for how the modern books treat such 格.

**3.2 How the money comes: 正財 vs 偏財**
- 培訓資料 (p.121): for an employee, 正財 = salary (set by grade and years, not daily effort) and 偏財 = income beside
  it (side jobs, extras, a manager's "grey" income, hospitality); for the self-employed, 正財 = the main line's
  income and 偏財 = a new or second line. 正財 stronger = steady shop trade; 偏財 stronger = sales, wholesale,
  production, agency (p.120).
- 云博 (p.222): 正財 = what honest work earns; 偏財 = money by irregular means, speculation or chance. "財在局中啟好作用為富，
  作用越大越富". His career list by the 用 ten god (p.255): 正財 → commerce, finance, accounting; 偏財 → many trades,
  speculation, stocks, property, trading, gambling.
- 三命 §6.51: 偏財 = "眾人之財": generous, fears 比劫 and 空亡, needs a 官 as guard; "偏財身旺，趁求商賈之人". 破繹
  (pp.76–77): 正財 = steady, frugal, earned; 偏財 = flowing, large but unstable, easily lost or taken; having no 財 star
  says nothing about how much money one will have.
- The books give no rule for choosing investments. Do not name instruments, sums or prices.

**3.3 Loss, 破財 and debt**
- 培訓資料 (p.121): 耗財 = spending in the 正財 line (the current work); 破財 = losses in the 偏財 line (new ventures).
- 云博 ch.13 (pp.225–229) reads each loss from the 財 (or its guard) hurt in that year: cheated (a 從強 己, where 財 is 忌: 午 bound
  the 寅 and 戌 that restrained the 丑 holding the hidden water 財 — 170,000 lost in 壬午; in 癸未 a friend, 未 比肩 clashing 丑, helped repay part
  of the debt); a lover who took money (a woman's 財 hurt in 庚辰); official fines and a bribe reported (偏財 feeding a 忌
  官); theft (two 未 binding the 財 午 — "未土為官為盜"); a spouse's illness; an injury year and a failed harvest.
- 淵海 (p.455, also p.192): a 丁 full of fire with 庚辛 財 exposed and rootless ran a factory well in water luck (官殺
  guarding the 財); in a 丙戌 decade and 丁卯 year (比劫 in both) "因盲目投資，致使工廠倒閉". A 丙 in a 壬辰 decade
  (剋泄交加) "負債累累" (p.271). 李小龍 (p.455): 財多身弱 甲 — rich and famous once the 寅 decade gave the day master its 祿.
- 林 (pp.110–112, 188): a weak day master cannot carry 財 — a 財 decade means loss ("身弱不能任財，行財運，破財").
  三命 §6.51: 比劫 in year or month = "破財貧薄"; 比劫 luck after a 財 decade = "退敗而身死者有之，遭官破敗者有之".
  `shensha.md` §5 has the 十惡大敗 day ("倉庫金銀化作塵") as colour only.

**3.4 Timing**
- A 大運 or 流年 that brings the favourable 財 or its feeder (食傷), or removes the robber (比劫), opens earning
  periods; one that brings 比劫 against an exposed 財, or feeds a 忌 財, marks loss (淵海 p.455; 云博 p.224: a 從強 癸 made
  money in the 丁丑 decade in 己卯, 庚辰, 壬午 — and spent heavily on houses in the years the 財 was bound).
- 身弱 財旺: money arrives with 印 / 比 luck (葉澄衷, 陸 p.249; 淵海 p.253). 培訓資料 (p.121): a 甲 born in the north-east
  who needed 己 earth prospered after moving to a fire-and-earth place in 1993, and in years when 己 was strong.
- 財庫 opened by clash and 墓 luck: disputed (above). Engine: `luck.pillars[].stemTenGod` / `branchTenGod` /
  `interactions`, `annual.interactions`; day windows with `--purpose money`.
- Do not give investment advice or predict sums; speak of periods that favour earning, saving or caution. End money
  answers with the reminder that the reading is for reference only and that a qualified financial adviser should be
  consulted before decisions.

## 4. Marriage and partnership
- **Stars**: men — 正財 (偏財 for a second partner or if 正財 is absent); women — 正官 (七殺 likewise).
  子平真詮 (p.290): the 妻星 is the 財 *in the stems*; both 正 and 偏 財 exposed = a complicated partnership picture.
- **Palace**: the day branch (夫妻宮). Its hidden stems describe the partner and the inner climate of the marriage.
  破繹 (pp.157–160) reads it psychologically: the day branch is the person's innermost quality, projected onto the
  partner.
- **Reading order** (子平易 pp.289–294): (1) the overall marriage picture from the 格局's 喜忌 for the palace, with the
  luck; (2) only then timing; (3) then the partner's traits. The palace outweighs the star: a 財 or 官 counts for
  marriage only when it is linked to the day branch.
- **The palace is judged by the 格, not by the god's name** (子平真詮 pp.289–290): 財 in the day branch is good, but
  bad for an 印格; 官 there is good, but bad for a 傷官格; 傷官 there helps a 財格 (feeds the 財) or a 殺格 (controls
  the 殺); a 刃 there supports a weak day master facing a heavy made 格. "其理不可執一".
- Supportive signs (陸 ch.11, 培訓資料): the spouse star favourable and close to the day master, or sitting in the
  day branch; the spouse palace combined with favourable elements; spouse star and palace in harmony.
- Strain signs: 比劫 heavy against 財 (men; rivals, money disputes), 傷官 heavy against 官 (women; criticism of the
  partner), the day branch clashed by month or hour (especially by a 刃), both 正 and 偏 stars mixed (官殺混雜,
  正偏財混), spouse star void or bound by another stem. Further signals (陸 pp.286–289; 淵海 pp.353–358): the spouse
  palace holding 劫財 instead of the spouse star; the palace combined by two branches (a man's 巳 day branch with two
  申); for women, 正官 and 七殺 both right beside the day stem; spouse stars only in year and hour forming a 刑 with the
  day branch (陸's 丑戌未 case). The old books read the strongest forms as 剋夫 / 剋妻 (separation or the partner's
  death); 子平易 (p.293) notes that a marriage-danger period shows as divorce, estrangement, or the partner's illness
  or death. 淵海 論劫財 (p.272): "男命見劫財多剋妻，女命見傷官多剋夫" (`ten-gods.md` §3.7).
- **培訓資料's grading** (ch.11 pp.127–138, 涵辰; women read the same way with 官 for 財): first-class marriage = the
  財 under the day master as 用, fed twice and combining the day master; second = a strong 用 財 a little further away;
  third = a 忌 財 that is weak and distant. Bad: "一等凶婚：財為忌在坐下兩次逢生、財合身，妻亡"; second = a 忌 財 fed once
  and close → divorce; third = a strong 忌 財 fairly close → constant quarrels. "只要在命局中有一點婚姻不吉的因素就會離婚";
  the luck decides when. 喪偶 is the same picture, only heavier (p.138). It also types marriages (美滿, 夫權, 妇權, 爭斗 …)
  by the balance of day master, spouse star and day branch (p.127).
- **Women's charts in the classics** (三命 §7.3 ch.50–51; 淵海 pp.368–371): "婦人從夫" — first the 夫星 (官 / 殺) for her
  standing, then the 子星 (食傷) for old age, both judged by how they land in the hour (歸宿); one kind of 夫星 is
  best; a day master that is too strong, hidden extra 夫星, 傷官, 七殺, 魁罡, heavy 羊刃 or many 合 are "不美". 三命's
  eight 格: 旺夫傷子 (夫星 strong at the hour, 子星 cut), 旺子傷夫, 傷夫剋子 (both fail — "夫子皆亡"), 安靜守分, 橫夭少年
  (weak day master under heavy 殺 with 刑沖, or a hurt 官 meeting 官 luck, or an uncontrolled 刃 combined in luck:
  "懸梁溺水、血產少亡、被人殺死"; it adds "不獨女命有之，男命亦同"), 福壽兩備, 正偏自處, and the 八法 moral labels (純 和
  清 貴 / 濁 濫 娼 淫; "日主旺相，奪夫權"). 淵海 p.370: 傷官見官 = "剋夫再嫁" (or illness), a 年上傷官 = "產厄帶疾". Quote
  the 格 with their source when asked; the 八法 labels are the moral judgements of their era (see
  `classical-patterns.md` §4). **Modern counterweight** — 破繹: the 傷官 and 七殺 that old books call bad for a woman's
  marriage are the drive behind modern careers; a strong female day master reads as independence. For men, heavy
  比劫 against 財 still shows as rivalry over money or partners.
- **剋夫 / divorce case lessons** (verified in the books; give the configuration, not the client's story):
  - 陸 case 34 (pp.288–289, quoting 禹沙音《命理知多少》): 庚寅 甲申 戊寅 丁巳 woman — the 七殺 夫星 甲寅 met by 庚申 食神 in
    天剋地沖, plus 寅巳申 三刑; the annotation reads "天沖地剋，夫星盡去，連剋七夫", the highest 剋夫 count 陸 has seen.
  - Divorce is timed by the year that **changes the balance** (林): all 殺 removed at once (戊戌 丙辰 壬申 甲辰: 1993 癸酉 —
    戊癸 合 and 酉 combining 戌 and both 辰 — the weak woman becomes strong and leaves, pp.203–204); a 傷官 局 that forms and
    is exposed in a year exposes an affair and brings the divorce request (癸卯 己未 癸未 丁巳: 乙亥 1995, pp.182–184);
    only an *intention* to divorce when star and palace are clashed but only 食神 shows and the 官 is hidden (己丑 丁卯 乙巳
    丁亥: two 亥 clash the 巳 palace, pp.218–219); divorced yet still meeting while the natal 丙辛 合 holds, until an 乙
    decade clashes the 辛 (乙未 己卯 辛巳 丙申, pp.241–243). 云博 (pp.195–196): in a 從強 chart the 官 as 忌 being fed =
    divorce, being controlled = marriage.
  - Affairs (林 pp.182–184, 213–216, 228–229, 235–238; 云博 pp.191–197): a strong day master meeting luck that combines it
    with 財 (men) or brings an extra 官殺 (women); combinations that untie two clashed 官殺 branches = two lovers; a
    偏官 that is fed while the 正官 stays close = an affair without divorce. A wife whose 用 is the 殺 (husband) leaves
    when that 殺 is controlled; 林 reads "no lover" because no 官殺 remains (pp.193–195). The consent rule applies (§11).
  - Spouse's death: 林 — a weak 丙 woman's husband died at a moment when luck, year, month, day and hour all stacked
    傷官 against the 官 (辛未 壬辰 丙申 戊子, pp.189–190); a 傷官 woman's husband died when the 亥 decade drained a 官 already
    controlled by the fire (p.196); 丑戌未 三刑 in the palace "非離即死" (pp.220–221, `luck-cycles.md` §9.1). 云博 ch.11:
    a 身弱 丁 with 壬癸 官殺 next to the day master — husband drowned in a 庚辰 year of the 丁卯 decade (寅卯辰 bound the 寅
    that drained 壬; 庚 fed it, pp.190–191); a man's wife died in the year the unrestrained 乙 財 combined his 庚 (p.201);
    two husbands killed in road accidents when the 辰 / 丑 restraining the 官 were bound ("辰丑 為車禍標志", pp.202–203).
**Describing the partner.** Read the asker's own chart only; the partner's own chart needs the partner's consent
(§11). 子平易 (p.293) puts traits last, after the overall marriage picture and the timing, and adds a helper god for
feelings: "男看食傷女看財". What the books say, by source:
- **Looks, height, ability, closeness** (培訓資料 ch.11 pp.128, 133, 涵辰; women read 官 for 財): the spouse star as a
  strong 用 or a weak 忌 = good-looking; as a weak 用 or a strong 忌 = plain. Height: a rooted 用 = tall, a rooted 忌 =
  short (also read from the year and luck branches). Ability: a 用 that is 旺相 = capable, 旺 and fed = has standing; a
  忌 that is 休囚 = capable, weak and controlled = has standing. Closeness: a 用 near the day stem or a 忌 far from it
  = a close bond; the reverse = distance. 云博 (pp.189, 194): the partner's ability is how much good the 財 / 官 does in
  the chart; a 正財 ruling a strong month = a good-looking wife.
- **Standing and fortune** (三命 §7.5 ch.52–53): a 妻星 on a 生旺庫祿馬貴人 branch, or fed, = a wife who is well-off,
  good-looking and able; on a void, punished, clashed or 死絕 branch = poor, plain, ill or worse ("產亡"); strong but
  clashed = long-lived but marked or poor. "日坐貴人，主妻有望族，或賢淑美麗"; "日坐命財 … 主得妻財，又主妻賢明";
  "財源得地，因妻致富成家". Balance of power: "男命財多身弱，妻語愜心"; "女命印旺官輕，夫權在手". For women
  (§7.3 ch.50–51): a 夫星 in season and strong = a husband who prospers (a 丁 woman with her 壬 夫星 at 臨官 in the hour
  and 長生 in the month: "夫聰秀富貴"); "若夫星不旺，或受剋制，必嫁夫遲，或嫁夫不明，或夫不濟事，或有外情". It also
  keeps a folk rule: men born on 子午卯酉 days marry wives of 子午卯酉 years.
- **Help or burden** (淵海 論妻妾 pp.353–358, 李峰's cases): "日下月下坐財者，主妻多內助，更得妻財" — 李峰: only when that
  財 is the 用 (張以誠, a poor scholar who married into a rich family); a 財 that is the chart's disease = burden from
  the wife's side (黃士俊, refused travel money by his father-in-law); 身旺財強 = help from in-laws (顧維鈞). "財衰敗墓絕，
  主妻有疾不賢，否則年高再嫁"; "財官並美，為人怕妻"; "財多身弱，妻反勝夫"; a void day branch "難為妻妾", but 李峰: a
  palace that is 用 still gives a good wife.
- **Day-branch keys** (培訓資料 pp.130–132, a list gathered from older sayings, folklore level): 子午卯酉 day branch =
  good-looking spouse, 辰戌丑未 = ordinary, 寅申巳亥 = steady and honest; 正官 there as 用 = dignified, gentle; 食神
  as 用 = stout, generous; 華蓋 = clever, artistic, drawn to philosophy or religion; 沐浴 = attractive (甲子 乙巳 庚午 辛亥
  甲午 庚子 癸亥 days are "日柱桃花", a romantic temperament, p.129); 羊刃 with a strong day master = a fierce temper, with
  a very weak one = a clever, very helpful spouse; 七殺 as 忌 = strong-willed, quarrels; the 財 on 天乙 as 用 = attractive,
  bright, from a well-off family; "財星自座長生，不遭沖，妻壽長", "財逢墓庫，妻有病或不賢". 林 (p.92): 金輿 = a
  supportive wife, kindness from her family. The library gives no fuller reading of the day master's 十二長生 stage on
  the day branch.
- **The partner's temperament from the star's element** (林 pp.108–113, 123–125): read the spouse star as a day master
  against the native's month. His case: an 乙 man's wife is a 己 born in winter, so she craves fire — devoted to her
  mother; when a 庚 decade combines 乙庚 into metal, she goes back to study and he stops deferring to her.
  陸 (pp.239–240), 戴安娜: the 七殺 exposed in the year and rooted = romance early; a strong 殺 fed by 財 = a husband of
  high standing.
- **Age** (培訓資料 pp.133–134, women's charts): a woman whose 夫星 appears early (year / month) but who marries late
  may marry a younger or less experienced man. An affair partner's age is read from what combines the 夫星: 比劫 =
  similar, 食傷 = younger, 印 = older; 財 = met through business; a 喜神 = better educated or richer. No other book in
  the library reads the partner's age.
- **Where met and background** (培訓資料 pp.129–130, 133, folklore level): spouse star in the year = someone from afar,
  a childhood friend, or a match arranged by elders; in the month = a neighbour, old friend or classmate, or someone
  introduced by family (stronger if it combines into the day pillar); in the day branch = same town or colleagues, a
  free choice; only in the hour = later marriage, someone from far away. A man's 驛馬 branch holding his 財, or a woman's
  holding her 官殺, = a partner from far away or abroad ("定嫁遠鄉或異國"); "財座驛馬，娶他鄉之女".

**Early or late marriage.**
- 培訓資料 (p.139): a spouse star in year or month = earlier, in day or hour = later; strong 食傷 in a woman's year /
  month or strong 比劫 in a man's = late. Its p.132 list: many 比劫, a prominent 傷官 (high standards), heavy 梟劫, or
  財官 not visible = late; "財衰印絕，早嫁" (p.137). Its own example (p.140) rejects an early date for a man because
  he lived in a city — social context counts.
- 三命 §7.5: "比劫重婚必遲"; §7.3: a weak or controlled 夫星 = "嫁夫遲". 淵海: "欲識男兒早娶，定是運合財鄉" (p.523);
  "妻宮有剋，少年無早娶之人" (p.551). 陸 (p.239): the 夫星 in the year pillar = love early.

**Number of marriages.**
- 培訓資料: "命局決定二婚" — the natal chart decides it, luck only times it (p.100). 正偏財 both exposed = two wives
  (p.132; 云博 p.125 warns that not every chart with both is a second marriage). Women (p.134): 傷官 and 七殺
  exposed without 正官 and the palace badly hit; 正官 then 七殺 in order with the palace hit; year and day 伏吟 with the
  palace clashed; the 夫星 repeated or combined away = more than one marriage.
- 三命 §7.5: a 日刑, or the day clashing the year, 羊刃, 劫煞, 空亡 on the day = "或三四娶，或無妻". 淵海 (p.148): a day
  branch in 空刑剋害 = "剋妻妾，不然重婚再娶，剋之輕者，主疾病". 子平易 (p.294): a palace that never turns good =
  "不是多婚就是難婚". The modern counterweight above (破繹) applies.

- **Timing**: a 大運 or 流年 bringing the spouse star, combining the day branch (六合 / 三合 — 子平易's cases: a 壬午 year
  for a 未 palace, p.294), or 紅鸞 / 天喜 years; 培訓資料 (p.139): most weddings fall in the year whose branch combines the
  spouse star into the palace (or completes a 三合 with it). Clashes of the day branch mark changes (move, renovation,
  tension) as often as separations.
- **Compatibility (合婚)**: for the full step-by-step 合婚 method (用神 exchange, branch rules and their escape clauses, luck alignment, a worked couple) see `compatibility.md`; for year-branch (生肖) matching and 犯太歲 questions see `zodiac-and-taisui.md`. In short: with consent, run both charts. Look for each one's 用神 present in the other's chart,
  supportive day-stem relations (五合, mutual generation), and the day branches not clashing. 培訓資料 warns against
  year pillars in 天剋地沖 (甲子 vs 庚午) but also notes couples who thrive anyway. 林 (pp.114–118) notes as a curiosity
  that a husband's chart re-read from his 財 star often resembles the wife's structure. Frame it as "how you
  complement and where you may rub", never as a pass/fail.

## 5. Children, parents and siblings
- **Children**: men — 官殺 (七殺 son, 正官 daughter); women — 食傷 (傷官 son, 食神 daughter); palace = hour pillar.
  The classics disagree on the sex convention (`ten-gods.md` §4.1). **Number of children**: the 長生 rhyme (子平真詮
  pp.294–295; quoted by 陸 p.233) counts by the 十二長生 stage of the yang 官殺 element (子平真詮) on the hour branch —
  "長生四子中旬半，沐浴一雙保吉康，冠帶臨官三子位，旺中五子自成行，衰中二子病中一，死中至老沒兒郎，除非養取他人子，入墓之時
  難保雙，受氣為絕一個子，胎中頭女有孤娘，養中三子只留二". Childlessness is the 死 stage ("死中至老沒兒郎", unless one
  adopts), and 徐樂吾 halves the count when the 子星's 司令 has passed ("中旬半"; his own chart gave two sons and two
  daughters, 陸 pp.233–234). The hour stem then grades them: a useful hour stem = distinguished children even at 死絕;
  a 子星 that breaks the 格 = "難為子息". Against it: 林 (p.246) calls the rhyme inaccurate; 子平易 (pp.295–296) says
  counts and a first child's sex cannot be read in an age of family planning, keeping three pictures — **絕** (no
  descendants, "even with the best medical means"), **寡**, **眾**.
- **培訓資料's child rules** (ch.7 pp.116–117, 涵辰): for both sexes the sex is read from 食傷 only, men too —
  男命 食神 = boy, 傷官 = girl; 女命 傷官 = boy, 食神 = girl; a chart whose 食神 works well and 傷官 not "全生男", the
  reverse "全生女"; charts that can have both take the sex from the luck and year of birth (favouring 食神 or 傷官).
  Children born in the parent's 用神 year do well; a 子星 that is a weak, controlled 用 or a strong, fed 忌 = "剋子女"; its
  list of conditions for 賢孝 children follows the same 用 / 忌 logic. 淵海 論子息 (p.364): "傷官見官，子孫凶頑；時上傷官
  及空亡，難為子息".
- **云博 ch.11 §4** (pp.204–208): men — 食神 son, 傷官 daughter; women — 傷官 son, 食神 daughter; having the star is not
  enough — which sex comes in a given year depends on which of the two the luck and year help or restrain (his cases: a
  year that feeds the 食神 gives a man a son; a year that binds a man's 子 食神 gives a daughter). "傷食在局中為用受制重或為忌
  力大時無子". A decade that binds the 食神 is a "剋子運": one son born with cerebral palsy and another lost at birth in a
  辛丑 decade (p.123). 林's own rule of experience: a girl when the parent is weak, a boy when strong (p.223). 林's 華蓋
  rhyme "女命時逢，一生不產" is in `shensha.md` §3.
- **Pregnancy — the baby's sex** (三命 §7.6 定婦人孕生男女, folklore): place the parents' ages (odd = a solid line, even = a
  broken line; father above, mother below) and the month of conception in the middle to form a trigram — 乾 坎 艮 震 =
  boy, 巽 離 坤 兌 = girl; a second method takes 49, adds the conception month, subtracts the mother's age: odd = boy,
  even = girl, and a result that contradicts the pattern "壽命不長久". 子平易 advises against predicting a first child's
  sex at all (p.295).
- **Infants** (三命 §7.4 論小兒): read the hour first, then 關煞, then the 格. A balanced chart with the day master rooted
  and the 印 unhurt is "易養長壽"; 煞重身輕, 財多身弱, piled 傷官 or 食神, or 刑沖破害 = "難養促壽". 關 = the 七殺 by stem
  with an age: 甲 seeing 庚 = a 9-year 關, 丁 seeing 癸 6, 戊 seeing 甲 3, 丙 seeing 壬 1, 壬 seeing 戊 5, 癸 seeing 己 half a year; a strong, 印-protected
  day master passes it. More signs: a 滿盤刃 "多養不成"; heavy 空亡 "驚顛失墜"; 孤辰 / 寡宿 = raised away from the
  parents. The same section has the twins rule (GUIDE §5).
- **Parents**: mother 印 (正印), father 偏財; palaces = month pillar (and year in modern use). Strong unfavourable 財
  attacking a favourable 印 is the classic picture of family pressure on the mother's side. 子平真詮 (p.289): parents
  are supportive when the month (提綱) works or the year stem is useful.
- **云博's parents rules** (ch.11 pp.176–187): 偏財 father, 正印 mother (正財 / 偏印 = step-parent or adoptive parent);
  a star that is 用 does well when fed, a 忌 star when controlled. Father an official when his star, as 忌, is
  controlled by the day master; parents divorce when the 印 is 忌 and no 財 controls it (one case: at 8 months); two 印
  both helping = two mothers (raised by adoptive parents); a parent's disability from the branch's body part (卯 father
  hit by 辛: right arm, p.183). A parent dies in the year the star loses its support (用) or its restraint (忌): 壬午
  binding a 戌 → father (p.184); a 戊戌 decade and 癸酉 year binding both day master and 申 → both parents in one year
  (p.186); 壬 clashing a 丙 印 in a 壬辰 decade, 丁亥 year → mother (p.187).
- **Siblings / peers**: 比劫; palace = month pillar. 云博 (p.189): sibling branches hit twice = "剋兄弟姐妹" (a case where
  ten of eleven children died young); 林 reads brothers from same-element characters (pp.169–170, three earths = three
  sons, one drowned — §6).
- **Whose help** (淵海 p.123): a 用神 in the month → help from parents; in the year → from ancestors and elders; in
  the hour → from children, and help comes late.
- **Reliability** (子平真詮 p.289; 淵海 p.344): readings of spouse, children and parents verify far better than of
  grandparents, siblings or in-laws — speak with less confidence the further the relation.
- **Life stage changes the referent** (子平易 p.290; 三命 §7.5): in childhood a 財 or 印 event usually concerns the
  parents; in adulthood the native's own money, credentials or home. Check the age before assigning an event.

## 6. Health, injury and accidents
The books read illness, injury and disability from the same 五行 balance as everything else and state their rules
with confidence ("細究興衰，萬不失一", 三命 §7.2). Report them as the books' readings, name the book, and end the reply
with the reminder to see a doctor (SKILL.md reading policy). Do not turn them into advice to delay or replace
treatment, or into remedies to take.

**Correspondences** (三命 §7.2 歌訣, also in 培訓資料 ch.13 pp.150–151; 陸 表13.1–13.2; 看病; 淵海 p.411):

| Stem | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 |
|---|---|---|---|---|---|---|---|---|---|---|
| Organ (內腑) | gall bladder | liver | small intestine | heart | stomach | spleen | large intestine | lungs | bladder (+三焦) | kidneys (+心包) |
| Body part (外肢: "甲頭乙頂丙肩求 …") | head | crown / neck | shoulders | heart area | ribs / flanks | abdomen | navel | thighs | shins | feet |

- Branches (三命 rhyme): 子 bladder, urinary tract, ears; 丑 belly, spleen; 寅 gall bladder, pulse, both hands; 卯 fingers,
  liver; 辰 skin, shoulders, chest; 巳 face, throat, teeth, anus; 午 spirit, eyes; 未 stomach, diaphragm, spine; 申 large
  intestine, lungs, meridians; 酉 essence and blood, small intestine; 戌 命門, legs, ankles, feet; 亥 head, kidneys,
  scrotum. A second rhyme maps the body outline (午 head, 巳未 shoulders, 辰申 arms, 卯酉 flanks, 寅戌 legs, 丑亥 feet,
  子 genitals). 淵海 (p.411) has its own branch list (丑 belly, 寅 arms, 卯 eyes / hands …; partly garbled in the OCR).
- Direction (三命): a fire 局 = illness in the upper body, water = lower, wood = left side, metal = right side, earth =
  spleen and stomach. Stems carry the 腑 (hollow organs), branches the 臟.
- 看病 (two-page table): each stem / branch is one meridian — 子 足少陽膽, 丑 足厥陰肝, 寅 手太陰肺, 卯 手陽明大腸, 辰 足陽明胃,
  巳 足太陰脾, 午 手少陰心, 未 手太陽小腸, 申 足太陽膀胱, 酉 足少陰腎, 戌 手厥陰心包, 亥 手少陽三焦 (the meridian-clock
  order). Its complaint columns (alignment partly lost in the text) — when a stem is weak and clashed: 甲 headache, nerves; 乙 sinews and bones; 丙 small
  intestine, throat; 丁 heart failure; 戊 weak stomach; 己 lower abdomen, spleen; 庚 large intestine, brain; 辛 chest,
  lungs, airways; 壬 reproductive; 癸 urinary; when the element is too strong and unchecked: wood — nerves, headaches, weak
  sinews; fire — blood, short sight, weak hearing; earth — poor digestion; metal — nose, bronchi, lungs; water —
  constipation, haemorrhoids, phlegm.

**Rules for reading it**
- **Which element is sick** (三命 §7.2, copied by 培訓資料): an element "受虧" (controlled or exhausted) shows its organ's
  illness — 甲乙 met by many 庚辛 申酉: liver and gall bladder, palpitations, numb limbs, aching sinews and bones,
  dizziness, facial palsy, hemiplegia, falls (with much fire and no water: coughing blood, stroke; women: miscarriage);
  丙丁 met by much water: heart pain, epilepsy, speech trouble, eye trouble up to blindness, urinary trouble; 戊己 met by
  much wood: spleen and stomach, vomiting, swelling, diarrhoea; 庚辛 met by much fire: haemorrhoids, blood in the stool,
  cough, asthma, coughing blood, skin trouble; 壬癸 met by much earth: emissions, night sweats, deafness, poor sight,
  lumbar and knee pain, cold. "筋骨疼痛，蓋因木被金傷；眼目暗昏，必是火遭水剋；土虛逢木旺之鄉，脾傷定論；金弱遇火炎之地，
  血疾無疑". Excess counts too ("五行太過不及，皆主疾"): 死絕 of an element and pairs that clash (金火, 土木, 金木, 水土)
  or feed each other each have their own list.
- **Disability** (三命 §7.2): read the day stem, then the month, then year and hour; 傷官 and heavy 殺 "主殘疾", by
  branch (亥 with 辛: blindness or deafness; 午: loss of sight; 申: lumbar and leg bones; 酉: mouth and teeth; 戌:
  bleeding haemorrhoids). "真沖氣散" or "真刑氣散" = 廢疾. 三命 also gives violent-death images (用神受制而被刑 → "亡於棒杖";
  上下逢鬼而無救 → hanging; 四柱重沖 → death far from home; 五行衰敗 → epidemic).
- **Body by element in the modern books**: 云博 ch.16 (p.243) — 木 sinews, limbs, liver, gall bladder, head, neck,
  joints, nerves; 火 small intestine, heart, shoulders, blood, menses, eyes; 土 the digestive system, back, flanks; 金 the
  respiratory system, large intestine, nose; 水 urinary system, blood, kidneys, bladder, shins, feet, lower back, ears,
  womb. 陸 ch.13 adds the yin / yang split of one element (戊 stomach vs 己 spleen).
- **Illness vs injury vs disability** (云博 p.242–243; 培訓資料 ch.13 p.154, 涵辰): a weak 用神 or a strong 忌神 =
  illness in that element's organs; a 用神 of metal or wood that is punished, clashed or combined hard = injury, severe
  = disability. 培訓資料: one's own illness is read from the **day branch**, a relative's from the branch under that
  relative's stem; injury and disability from the month and hour stems (a weak 用 controlled in luck, a strong 忌 fed);
  its shortcuts: 丑辰 dimming 丙丁 → heart trouble, high blood pressure, eye disease; water hurt as 用 or strong as 忌 →
  kidneys, blood pressure; metal as 忌 → skin (庚辛) or bowels (申酉); 戊己 as 忌 → thrombosis (戊 back, 己 chest).
- **Accidents** (云博 p.243): 甲乙寅卯 (limbs), 辰丑 (vehicles, abdomen) and 庚辛申酉 (bones) as a weak 用 or a strong 忌 =
  the traffic-accident signature; 培訓資料 ch.19 (p.164) times accidents by the same 用 / 忌 logic. 三命 §7.2: "金主刀刃
  相傷，水乃溺舟而死，木乃懸梁自縊，火則 … 燒焚，土乃山崩石壓" — the element that is hurt worst names the kind of mishap.
  Case lessons: 林 (pp.168–170) — a weak 戊 born in 亥 (辛亥 己亥 戊午 丙辰) entering the 丙申 decade in 1996 丙子 (丙辛 化水,
  亥子, 申子辰: "水旺土崩"): warned of drowning; of the three earths read as three brothers, the 己 sitting on 亥 had
  drowned years earlier. 林 (pp.140–143): a 庚 woman's 申 (brother) clashed by a 寅 (a 寅-year boyfriend) — both had crashes;
  two 丑 (metal's 墓) beside the 申 made him read a fatality, and a male victim because 寅 struck 申 (his claims of the
  body's direction and the speed are, he admits, unverifiable). 林 (pp.173–175): an 乙 woman's 寅 (elder brother) held in
  寅亥 wood against 巳酉 metal with only the 子 month to bridge them — the brother died in a road accident in the 午 month
  that clashed 子. 破繹's fire-局 burn case is in `luck-cycles.md` §8.
- **Method** (陸 ch.13): do the strength diagram per element; the element with the lowest weight that is also out of
  season and controlled by a strong, in-season element marks the most vulnerable system (his examples: a congenital
  heart condition with 火 = 0 against strong winter water; kidney disease with no water against season-ruling earth).
  `elementCounts.weightedPercent` and `monthCommand.elementStates` give the inputs. His cases 35–36 (pp.291–294): the
  heart-valve stenosis (operated 1990 and 2011); the kidney failure (failed transplant, then dialysis) in a 壬 born about
  14 days before 立秋 — inside the 18-day 土 period, so earth rules the month — with no water but the day stem; in the same
  chart 己 = 3 against 戊 = 0 (spleen excess, stomach deficient) led him to ask about, and confirm, years of stomach trouble. 李峰 (淵海 p.412): a balanced
  chart is the classical picture of health. 看病's grid method: put a mark under each stem and branch's organ, compare
  the cells of one element and of the controlling pair (wood marked, earth empty = earth weak), let a generating
  element soften a gap (water marked keeps empty wood from being "very weak"), then add the luck pillars the same way;
  it warns to weigh the whole chart, especially water and fire.
- **淵海 論疾病** (pp.410–414) gives the same per-element lists as 三命 (木 hurt by 金 → liver and gall bladder; 火 by 水 →
  heart, eyes, muteness; 土 by 木 → spleen and stomach; 金 by 火 → lungs, bowels, haemorrhoids, "血疾"; 水 by 土 → kidneys,
  bladder, ears, women's bleeding) and 李峰 adds verified cases: heavy metal hitting the 卯 day branch — ankle shattered in a
  car crash (乙亥 year, 卯 decade); three 癸亥 against a 戊午 hour — blind from childhood (午 = eyes); a 癸卯 year at age 3
  bringing out water against 午 — mute after a fever; 寅卯辰 wood over earth — stomach emergency in a 甲寅 decade; 丁 hidden
  and fed against 辛 — 30 years of haemorrhoids in the 未 (fire) decade; the 辛 用 controlled by a 丁卯 decade — died;
  癸 crushed by earth — dialysis in a 戊寅 decade (the same 甲辰 甲戌 甲午 丙寅 chart as 林's case below); a 癸亥 whose 亥 root is clashed by the 巳 month — renal failure and
  death at 68 in a 戌 decade.
- **林's health cases** (實例篇): a 甲 in a 寅午戌 fire chart (甲辰 甲戌 甲午 丙寅) whose last water was the 癸 in 辰 — the
  1994 甲戌 year (two 戌 clash 辰) brought kidney disease and daily dialysis; he warned of danger to life in 丁丑 1997
  (pp.191–192). A cold 辛 (乙亥 丁亥 辛丑 庚寅) in thirty years of southern fire luck — severe haemorrhoids (pp.178–181). A
  剋泄交集 甲 (丙午 丁酉 甲午 乙丑, 傷官見官) was admitted to a psychiatric hospital in 1995 乙亥, in a 甲午 伏吟 decade,
  when 亥 combined 午 and water held the fire back, freeing the metal to cut the wood (pp.244–245). A weak 己 (丁酉 壬子 己丑
  癸酉) whose only root 丑 was absorbed by 亥子丑 in 乙亥 1995 had brain-haemorrhage surgery in the 申 month — predicted two
  years earlier; she survived because 甲乙 exposed in year and month fed the 丁 用 (pp.210–212).
- **程佩 et al. 2023** (100+ clinical cases, using 陸's software): when the five 臟 are in balance the body is "康泰";
  a 臟 whose energy score is above 10 (too strong or too weak) is the likely site. Their four cases:
  liver and spleen weak, heart and lungs strong (辛酉 癸巳 丁酉 乙巳 man) — pancreatitis at 21, later stomach trouble,
  impotence and eye strain; water extreme (癸亥 丙辰 辛未 戊子 man, plus 丙辛 化水) — kidney stones at 32 and 38 in the
  壬子 decade, declining potency; lungs weakest (乙未 丁亥 壬辰 壬寅 woman) — asthma from middle age, worse in the 壬辰 /
  癸巳 water decades and the 甲午 / 乙未 wood decades, with heart disease and pneumonia; heart excessive and lungs
  deficient (己未 丙寅 丙午 戊子 man) — colon cancer at 41 (2020), though his genetic screening was low-risk.
- **Timing**: the illness falls in the 大運 / 流年 that further hurts the weakest element or feeds the excessive one
  (淵海 p.412 cases: a fracture in a year when strong metal hits the 卯 day branch; 程佩's water and wood decades;
  陸's 杜月笙 asthma 1948 and 洪丕謨 lung cancer 2005, `luck-cycles.md` §6–7). 三命: even when the 三命 lack qi and 祿 / 馬 are
  敗絕, a strong 祿財 or 命財 means "亦不至死".
- **Reliability, per the sources**: 程佩 et al. call the correspondence "粗略" and quote 袁樹珊 (if every illness is a 五行
  illness, the method explains everything and predicts nothing; old books listing all diseases are "牽強附會"); they
  restrict it to major 臟腑 illness, as 吳俊民 does; their software's output "still differs considerably from the
  clinical results" except when the imbalance is stark. 破繹: no clinical meaning. 培訓資料 claims high accuracy.
- **Relatives' illness**: 三命 reads a father's grave illness from the child's chart (孤辰, 寡宿, 喪門, 吊客 on the 命) and
  a spouse's likewise; 培訓資料 (p.115) reads a mother's heart disease from the branch under her star. Both are
  third-party readings: consent first.

## 7. Study and exams
印 (credentials, study), 食傷 (expression, skill), 文昌 / 學堂 (`shensha`), 官 (passing institutional tests). Exam years:
印 or 官 years, or years that combine favourably with the month pillar.

**Roles of the gods**
- 陸 (p.259): the "knowledge domain" runs 印 → 日主 → 食傷 — 印 is absorbing (a 用 印 = a higher level of education),
  食傷 is releasing (a strong, useful 食傷 = intelligence, talent, the ability to turn learning into one's own
  knowledge). 正印 leans to orthodox scholarship, 偏印 to unconventional fields; 食神 = inward, restrained talent, 傷官 =
  outward, many-sided, rule-breaking talent. A chart with no 食傷 lacks "泄秀的機制" (張學良, p.265).
- **傷官佩印** (陸 p.157): the 印 restrains the 傷官's pride while its intelligence works — a "貴格"; 傷官 using 財
  should not meet 印, 傷官 using 印 should not meet 財; "身旺者用財，身弱者用印". 子平真詮 (p.87): the 傷官格 is 成 by
  "傷官佩印而傷官旺，印有根"; its commentator (p.234): the 傷官 must stay strong and the day master slightly weak for it
  to be "秀氣"; luck (p.242): 官殺 and 印 luck good, 財 luck bad.
- **官** = the institution: 云博 (p.230) — grades from the 印; diplomas from how 官 and 印 work together; 官生印 as 用 = a
  qualification granted by an institution; 財生官 as 用 = a qualification "paid for"; 印 working with 食傷 = research
  output. Subject: 云博 and 培訓資料 say 正印 → sciences, 偏印 → humanities; 陸 says 正印 → orthodox scholarship, 偏印 →
  unconventional fields and arts. Use as colour.

**Credentials vs ability**
- 培訓資料 ch.12 (pp.148–150, 涵辰): university from the 印 (postgraduate study also from the 官): 用 印 旺相 or 忌 印
  weak = good results; 用 印 strong and fed = degree level; strong but unfed = college or vocational; weak or controlled
  = no qualification; 印 as 忌 but held by 財 = a bought diploma. **"天干印代表文憑、口才、氣質；地支印代表真才實學"** —
  stems = the certificate and the polish, branches = real learning. It also claims to read teachers' looks and the
  classroom floor from the chart — report as the course's claim if asked.
- 云博 (p.230): some have a high diploma and ability, some a diploma and ordinary ability, some no diploma but
  scientific results — "皆在命局組合中". Both books: if the natal chart has no university "information", good luck
  cannot get one in; if it has, bad luck only delays it ("運好即成", 培訓資料 p.148).

**Study stars**
- 文昌 (engine `shensha`, by day and year stem): "主聰明過人" (陸 p.180).
- 學堂 / 詞館 (not computed): 林 (p.92) gives 學堂 by day stem — 甲 亥, 乙 午, 丙 寅, 丁 酉, 戊 寅, 己 酉, 庚 巳, 辛 子, 壬 申,
  癸 卯 — "文學之星 … 女子有此最合教師之職". 三命 §3.9 (ch.25): 學堂 = the 長生 of the year's 納音 element (金命 辛巳),
  詞館 = its 臨官 (金命 壬申), with variants (學堂會祿, 官星學堂); it must not be void, clashed or controlled; "學堂如更朝
  驛馬，位極勳高壓天下" — yet "人命入格，合造化，又不在學堂詞館而得": structure counts first. 淵海's 納音 version is in
  `shensha.md` §4; 培訓資料 (pp.46–47) repeats the 學堂詞館 lines and adds 德秀貴人 (bright and well-mannered).

**Exam timing**
- 淵海 (p.254), 李春芳: a weak 丁 — exams went well in 寅卯 印 luck; passed the provincial exam in a 卯 year inside a 卯
  decade (three 卯 feeding 丁); then a draining 壬辰 decade brought "十餘年多次不第，非才也，乃命也"; topped the palace
  exam in a 丁未 year of the 巳 decade.
- 云博 (pp.231–234): a 從官 chart with no 印 "文憑必高" — entered university with a high score in a 壬午 year, the 甲 of
  the 甲辰 decade draining the 忌 壬; a college place in the year a 三合 bound the 忌 印. 培訓資料 (p.149) reads each subject from one stem of
  the chart and times the pass to the year that strengthens that stem (a 庚 whose 乙 stands for science: failed in
  甲戌, passed in 乙亥).
- Engine: `annual` for candidate years; `--days-from … --purpose exam` ranks days (印 / 官殺 + 文昌), inside the 大運 /
  流年 picture.

## 8. Moving, travel and emigration
The books read moves from three things: the 驛馬, clashes of the year / month / day branches, and whether the luck
of that time is favourable. Direction of a move comes from the 用神 element (a 改運 tradition, `practical-elements.md`
§4). A 驛馬 or a clash says *movement*; the 用神 says whether it helps.

**驛馬** (engine `pillars[].shensha` from the day and year branch; `--purpose travel|move` for day windows):
- 陸 (p.181): "主遷動" — good or bad by how it fits the chart. 淵海 李峰 (pp.90–91): a 驛馬 that is a favourable
  god = promotion or easy movement; an unfavourable one = toil and rushing about; a clash is "加鞭" (the horse is whipped on), a
  combination is a rein that holds it; "馬奔財鄉，發如猛虎". 林 (p.101) and 三命 §3.3 (ch.22–23): "貴人驛馬多升擢，常人
  驛馬主奔波"; a 庫馬 brings joy young, a 旺馬 in the prime of life, a 生馬 only late.
- 三命 §3.3: a 大運, 小運 or year reaching the 驛馬 — or combining it — "主得官及遷改之喜"; a 驛馬 on 長生 / 臨官 with 祿
  or 貴 is clear and strong, on 病 / 絕 / 空亡 "遇而不遇"; "馬財庫，主平生遊歷四方，廣得資財". Its twelve named horses
  (款段, 折足, 馱屍 …) are folklore.
- 培訓資料 (pp.46–47): frequent travellers, soldiers, diplomats and people who keep moving house "多帶馬星"; "馬星還為
  出國之標志"; a 驛馬 that is combined is held back. Partner abroad: §4 (a 驛馬 branch holding the spouse star).
- 林 (pp.91, 94): 孤辰 / 寡宿 or 桃花 with 驛馬 = "放蕩於他鄉" / "一生不免飄蓬"; 林 (p.101): a child's 驛馬 clashed = frights
  and falls, an old person's = back and leg pain.

**Clashes and leaving home**
- 淵海 李峰 (p.673, 飄蕩詩訣): three conditions for leaving the ancestral home to make one's own way — the year and month
  pillars clashed, a 忌神 in the year or month, and a 驛馬; a 偏財 fits the old verse only with one of these. His cases
  (p.674): 忽必烈 (驛馬 in the year, uncombined = "驛馬無繮", a life of campaigns); 趙匡胤 (read from three pillars);
  道光 (no 驛馬, 用神 in the month = inherited the family base).
- 陸 (p.232), 徐樂吾's self-reading: 辰戌 clashing in year and month = "祖基、門戶俱動搖不定". 三命 §7.5:
  "日逢背祿逐馬，多破祖離鄉之客"; "月中劫背絕財官，父終外土".
- 林 (p.126): a brother emigrated to Australia in a 未 decade that clashed the 丑 root of his wife's star — the couple
  then lived apart. Day-branch clashes in luck mark moves as often as separations (§4).

**Where to: the 用神 direction and the birthplace**
- 培訓資料 ch.21 方向改命法 (p.166, 涵辰): wood 用神 → go east of the birthplace, fire → south, earth → stay at the
  birthplace, metal → west, water → north; 地理環境改命法 (p.167): wood → temperate, green places; fire → hot places, near
  mines or power plants; earth → moderate climate, mountains or plains; metal → cool places rich in metal or minerals;
  water → cold places near rivers, lakes or the sea. Case (p.121): a 甲 born in the far north-east whose 用 was 己 earth
  prospered after moving south to Shandong, a fire-and-earth place for him, in 1993. The course also reads a job
  transfer's direction from the favoured stem (乙 = south-east, p.142), and says the place one lives (後天風水) shifts
  the year events fall (p.124) and their weight (p.139). Its 先天風水 (the mother's surroundings at conception) "決定了人一生富貴的層次"
  (ch.20 pp.164–166) — that school's claim.
- 林 (p.198): a 甲 woman whose chart dislikes fire "不應該去澳洲，因為 … 澳洲是南半球，南方屬火" — her mother died there.
- 三命 §4.3 (ch.31–32): an element is 得地 in different regions (wood in 兗青, fire in 徐揚, earth in 豫, metal in 荊梁,
  water in 冀雍), which is why identical charts differ. 云博 (p.159) rejects both ideas: "實際上地域不同的八字中的五行旺衰
  是相同的", and 先天風水 cannot matter since caesarean birth times read accurately.
- Home and property: the library gives no rule for "印 = home, 財 = asset" places; that reading is modern convention,
  not book-sourced. Say so if you use it.

**Timing a move** (*synthesis* from the rules above): a 大運 or 流年 that brings or combines the 驛馬, or clashes the
year, month or day branch (`luck.pillars[].interactions`, `annual.interactions`, `annual.flags` such as 沖太歲),
inside a period whose elements are favourable. A clash with unfavourable elements reads as a forced or difficult move.
For a specific moving or travel day, add `cn zeri` (`../../shared/zeri.md`) and `--purpose move|travel`.
Emigration, visas and contracts are legal matters: the reading is for reference only; suggest the user check with a
lawyer or immigration adviser before deciding.

## 9. Timing events (應期) — checklist
1. Which god or palace stands for the event? (marriage: spouse star + day branch, §4; job: 官 / 食傷 + month pillar;
   money: 財 / 食傷, 比劫 as the robber, 財庫, §3.4; exams: 印 / 官 + 文昌, §7; move or travel: 驛馬, clashes of the
   year, month or day branch, §8.)
2. Which 大運 brings or activates it? (`luck.pillars[].interactions`, ten gods.)
3. Which 流年 inside that 大運 completes the combination, clash or fills the void? (`annual` for each candidate year.)
4. Which 流月 is strongest for that element? (`annual.months`.)
5. Give a window and the competing signals.

## 10. Report template
1. **Chart** (pillars, day master, month, hour convention used; time caveats).
2. **Core nature**: day master image + season + strength + 格局 in plain words. Classical colour: the five-element
   temperament (淵海 pp.406–409: 木 仁, 火 禮, 土 信, 金 義, 水 智, each with a 太過 and a 不及 form — e.g. 金 太過
   combative, 不及 hesitant).
3. **Strengths and challenges**: the dominant ten gods, the 用神 you chose and why (with the runner-up). 破繹's
   **人生印記** frame (pp.140–142) fits here: name the chart's dominant ten-god relation as a recurring life theme and
   present it as something to work with — 比劫生傷官 = a creative drive; 官殺剋比肩 = constant pressure and
   competition (common in achievers); 財剋印 = reputation put at risk for money.
4. **The topic asked** (career / money / relationship / study / moving …) with 2–3 chart reasons each.
5. **Timing**: current 大運 (years), this 流年, key months; next turning point.
6. **Practical guidance**: what to lean into, what to manage. Lucky colours, directions or numbers only if asked, as
   culture (`practical-elements.md`).
7. Offer the technical tables on request.

## 11. Stance (follows the reading policy in `../SKILL.md`)
- **All topics are answered.** Death years, lifespan, 夭折, illness, injury, accidents, infertility and children,
  pregnancy, 剋夫 / 剋妻, lawsuits and prison are read with the books' own rules (§4–§6 here, `luck-cycles.md` §6–§9.1,
  `ten-gods.md` §3–4), stated as what that book or school says, with its conditions and its own confidence ("必死",
  "主夭折", "或殘疾" …), without softening it and without adding certainty it does not claim. Give the dissenting voices
  the files record (李峰, 子平易, 林, 破繹) beside the rule.
- Determinism is contested: 破繹's finding that identical charts lead very different lives is part of every honest
  reading. The classics agree: 三命 (§4.3 ch.32) says birthplace, weather and day / night at birth make identical 八字
  differ, so "貴賤壽夭難以八字拘"; 培訓資料 says the same of 風水.
- **Every reply ends** with a short reminder that the reading is for reference only; for health, lifespan, fertility,
  pregnancy or mental-health questions also say to consult a doctor; for legal or money decisions, a lawyer or financial
  adviser. One or two sentences, in the user's language.
- If the person seems to be in danger or at risk of harming themselves, that comes before the reading: point them to
  local emergency services or a crisis line.
- **Third parties** (partner, children, parents, employees): private matters such as their health, lifespan or fidelity
  only with their consent; frame compatibility around the asker's own experience. 林's device of reading a relative's
  star as a day master against the native's month (pp.108–113) gives that relative's strength, 喜忌 and climate in the
  native's luck.
- **Still excluded**: advice to delay or refuse medical treatment; prescribing medicines, herbs, foods or doses (培訓資料's
  改命 list includes 藥物 and 飲食 — describe the list, do not prescribe); choosing birth, induction or caesarean dates to
  obtain a "better" chart (林 pp.161–167 describes choosing 開刀產子 times — do not offer it); selling remedies.
- 改運 methods (培訓資料 ch.21 lists sixteen: names, colours, directions, house orientation …; tables and sources in
  `practical-elements.md`) are cultural practices: mention them if asked, never sell them or use fear to push them,
  never claim they guarantee anything.

## 12. Sources

| Tag | Book | Local file |
|---|---|---|
| 陸 | 陸致極《八字命理學基礎教程》pp.42–43 (birth time as fact; 梁湘潤's 60–70%); p.157 (傷官佩印); p.180–181 (文昌, 驛馬); ch.11–13 (p.232 徐樂吾's 辰戌 門戶; pp.233–234 徐樂吾's 六親 and 子女 reading; pp.239–240 戴安娜; pp.244–250 財 rules, 唐子培, 葉澄衷; p.259 印 / 食傷 and knowledge; p.265; p.266 note 6 瞿鴻禨's hour; pp.286–294 cases 32–36: marriages, 剋夫 count, heart and kidney cases) (PDF page = printed + 1) | `906157510-八字命理学基础教程-陆致极.pdf` |
| 林 | 林國雄《子平八字命理》十神與六親; 神殺篇 pp.86, 91–94, 101 (墓庫 luck, 財庫, 金輿, 學堂, 驛馬); 實例篇 cases pp.110–112, 123–126 (wife's star as a day master, brother's emigration), pp.140–245 (accidents, prison, illness, affairs, divorce, deaths; p.188 破財; p.198 Australia = south); p.223 (children's sex) (PDF page = printed + 2) | `874058681-子平八字命理.pdf` |
| 培訓資料 | 《八字培訓資料》— course of the 李涵辰 "涵辰" school: pp.29–30 (rectification folklore), pp.46–47 (學堂詞館, 驛馬), ch.7 子女 pp.116–117, ch.8 財運 pp.119–121, ch.10 牢獄 pp.124–127, ch.11 婚姻 pp.127–140 (spouse looks, ability, where met, early / late, second marriages, wedding years; p.142 direction of a transfer), ch.12 文憑 pp.148–150, ch.13 病傷殘 pp.150–155, ch.19 事故 p.164, ch.20 風水 pp.164–166, ch.21 改命十六法 pp.166–168, ch.23 格局高低 p.168 (PDF pages = printed + 2) | `976145575-八字培训资料-命局-大运-流年作用关系.pdf` |
| 云博 | 云博《道家八字秘法》: ch.11 六親 pp.176–208 (parents, siblings, marriage, 剋夫, children's sex); case notes pp.98–99, 123, 127–128, 172, 199; p.159 (rejects birthplace and 先天風水 effects), ch.13 財運 pp.221–229 (正財 / 偏財, wealth and loss cases), ch.14 學業 pp.230–234, ch.15 官災牢獄 pp.235–242, ch.16 病傷 pp.242–249, pp.254–256 (trades) | `840892522-云博-道家八字秘法.pdf` |
| 破繹 | 《破繹八字》: p.5 (three-pillar reading, fitted hours), pp.76–77 (正財 / 偏財), pp.147–150 (財富與事業: billionaires' charts) | `980065450-破繹八字.pdf` |
| 看病 | 《八字看病方法》 (2-page table and grid method) | `828962731-八字看病方法.pdf` |
| 程佩 | 程佩, 沈秋蓮, 史周薇, 胡素敏《從生辰八字看臟腑疾病》,《中國中醫藥現代遠程教育》21(6), 2023, pp.157–160 | `711619903-从生辰八字看脏腑疾病-大数据时代命理健康研究-程佩.pdf` |
| 淵海, 李峰 | 《淵海子平》原文 with 李峰 注譯: 驛馬 pp.90–91, 論妻妾 p.148, 論正財 pp.252–254, 論劫財 p.272, 負債 p.271, 六親 pp.342–364 (論妻妾 pp.353–358), 女命 pp.368–371, 論疾病 pp.410–414, 倒閉 / 李小龍 p.455, 早娶 pp.523, 551, 飄蕩詩訣 pp.673–674 (PDF page = printed + 32) | `852113884-渊海子平.pdf` |
| 子平真詮, 子平易 | 沈孝瞻《子平真詮》with 子平易's commentary: 財格 成敗 pp.87–88, 200; 成格 / 敗格 and society pp.104–105; 傷官佩印 pp.87, 234, 242; 妻子 pp.289–296 (PDF page = printed + 4) | `917233168-子平真诠-原文精解子平易.pdf` |
| 三命 | 萬民英《三命通會》(cited by section and 3000-character chunk "ch.N"): §3.3 驛馬 (ch.22–23), §3.9 學堂詞館 (ch.25), §4.3 時地分野 (ch.31–32), §6.6–6.7 飛財 / 破財 格 (ch.37–38), §6.46–6.53 財 (ch.42–43), §6.61 雜氣, §7.2 論疾病 (ch.49), §7.3 女命 (ch.50–51), §7.4 小兒 and twins (ch.51–52), §7.5 六親 (ch.52–53), §7.6 定孕 (ch.53) | `526909208-三命通会-精美排版.doc` |
