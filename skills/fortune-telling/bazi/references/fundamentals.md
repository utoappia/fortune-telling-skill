# 八字 fundamentals: 干支, 五行, seasons, hidden stems, 長生, interactions

Use this file when you need the raw building blocks behind a chart: what a stem or branch is, which stems a branch
hides and which one commands the month, the 十二長生 table, how stems and branches combine, clash and punish, and
where the books disagree on these rules. Tables marked "engine" are what `cn bazi` computes; everything else is
for reading by hand.

Contents: §1 stems and branches · §2 五行 relations · §3 seasonal strength · §4 hidden stems, 司令, 墓庫 ·
§5 十二長生, 祿, 刃 · §6 climate scores · §7 stem relations · §8 branch relations · §9 納音, 空亡, 胎元, 命宮 ·
§10 Sources.

Main sources: 陸, 林, 培訓資料 (a 李涵辰 "涵辰" school course — its rules are marked 涵辰 below and are one school's
practice, not consensus), 云博, and the classics 淵海子平 (淵海; commentary 淵海 李峰), 子平真詮 (commentary 子平易)
and 三命通會 (三命). Tags are explained in §10.

## 1. Stems and branches

| Stem | Element | 陰陽 | Image (陸 表5.2, paraphrased) |
|---|---|---|---|
| 甲 | 木 | 陽 | tall tree, roof beam: upright, active, can snap |
| 乙 | 木 | 陰 | grass, flowers, vines: soft, adaptable, resilient |
| 丙 | 火 | 陽 | the sun: open, generous, warms everything |
| 丁 | 火 | 陰 | lamp or candle: focused, refined, needs fuel (甲) |
| 戊 | 土 | 陽 | mountain, dyke: solid, dry, stops water |
| 己 | 土 | 陰 | field soil: moist, nurturing, can bury metal |
| 庚 | 金 | 陽 | axe, ore, weapon: hard, decisive, needs fire to be forged |
| 辛 | 金 | 陰 | jewel: refined, sensitive, fears being buried by earth |
| 壬 | 水 | 陽 | river, sea: moving, broad |
| 癸 | 水 | 陰 | rain, dew: moistening, quiet |

三命 (§1.6, §2.3–2.4, ch.7–16) has a second, weather-and-landscape image layer: stems 甲 thunder, 乙 wind, 丙 sun,
丁 stars, 戊 rosy clouds, 己 clouds, 庚 moon, 辛 frost, 壬 autumn dew, 癸 spring rain; branches 子 ink pond, 丑 willow
bank, 寅 wide valley, 卯 jade grove, 辰 marsh, 巳 post road, 午 beacon tower, 未 garden, 申 famous city, 酉 temple
bell, 戌 burnt plain, 亥 hanging river. Use it for colour only.

| Branch | Element | 陰陽 (by order) | Month (from its 節) | Hours | Season |
|---|---|---|---|---|---|
| 寅 | 木 | 陽 | 1 (立春) | 03–05 | spring |
| 卯 | 木 | 陰 | 2 (驚蟄) | 05–07 | spring |
| 辰 | 土 | 陽 | 3 (清明) | 07–09 | 季 (earth) |
| 巳 | 火 | 陰 | 4 (立夏) | 09–11 | summer |
| 午 | 火 | 陽 | 5 (芒種) | 11–13 | summer |
| 未 | 土 | 陰 | 6 (小暑) | 13–15 | 季 |
| 申 | 金 | 陽 | 7 (立秋) | 15–17 | autumn |
| 酉 | 金 | 陰 | 8 (白露) | 17–19 | autumn |
| 戌 | 土 | 陽 | 9 (寒露) | 19–21 | 季 |
| 亥 | 水 | 陰 | 10 (立冬) | 21–23 | winter |
| 子 | 水 | 陽 | 11 (大雪) | 23–01 | winter |
| 丑 | 土 | 陰 | 12 (小寒) | 01–03 | 季 |

陸 notes that by their hidden stems the 生 branches (寅申巳亥) are all yang, the 旺 branches (子午卯酉) all yin,
and the 墓 branches (辰戌丑未) hold yin auxiliaries, so the hidden stems describe a branch's polarity better than
its order. The engine reports the order-based 陰陽 and gives the hidden stems separately.

**Pillar construction** (all books): the year changes at 立春, the month at each 節 (month stems by 五虎遁:
甲己 → 丙寅, 乙庚 → 戊寅, 丙辛 → 庚寅, 丁壬 → 壬寅, 戊癸 → 甲寅), the day by the sexagenary count, hour stems by
五鼠遁 (甲己 → 甲子, 乙庚 → 丙子, 丙辛 → 戊子, 丁壬 → 庚子, 戊癸 → 壬子). 林 explains the rhymes: the month starts
from the stem that *generates* the pair's combination element, the hour from the stem that *controls* it (三命 ch.17
gives the same reason). Number of distinct charts: 破繹 counts 518,400 (12 hours); 陸 (pp.41, 44) counts early and
late 子 as two hours, 60 × 12 × 60 × 13 = 561,600, and doubles it for the sex-dependent luck direction (1,123,200).

**Old terminology for the same-element stems.** In 淵海's "five pairs" passage (p.122) a yang day master's *yang*
peer is called 羊刃 and a yin day master's yang peer 劫財; 論劫財 (p.272) calls 五陽見五陰 敗財 and 五陰見五陽 劫財.
When an old text says 刃 or 敗財 it may mean what the modern table calls 比肩 or 劫財 — check before quoting.

## 2. 五行 generation, control and excess
- Generation: 木→火→土→金→水→木. Control: 木剋土, 土剋水, 水剋火, 火剋金, 金剋木.
- 培訓資料 (涵辰): same-polarity generation or control is stronger than mixed-polarity ("同性作用力大，異性作用力小").
  The classical texts do not weight relations this way; use it only when reading in that school.
- Neither relation is absolute (林, 培訓資料 制化宜忌; the same list is the 原文 of 淵海 p.126):

| Relation | When it fails |
|---|---|
| 木 feeds 火 | too much wood smothers fire (木多火晦); a raging fire burns the wood (火多木焚) |
| 火 feeds 土 | fierce fire scorches earth (火多土焦); too much earth dims fire (土多火晦) |
| 土 feeds 金 | heavy earth buries metal (土多金埋); much metal thins the earth |
| 金 feeds 水 | much metal muddies water; floods sink metal (水多金沉) |
| 水 feeds 木 | flood sets wood adrift (水多木漂); much wood drinks the water dry |
| 木 controls 土 | thick earth snaps wood (土厚木折) |
| 土 controls 水 | strong water collapses the dyke (水盛土崩) |
| 水 controls 火 | strong fire boils water away (火烈水乾) |
| 火 controls 金 | much metal puts the fire out (金多火熄) |
| 金 controls 木 | strong wood breaks the blade (木強金斷) |

Useful images (培訓資料; 淵海 p.126 has the same set): metal needs fire to become a tool, fire needs water to be
balanced, water needs earth for banks, earth needs wood (or water) to be worked, wood needs metal to become timber.

**Drain the strong, bridge the attack** (淵海 pp.126–127, 原文). A very strong element is best handled by what it
produces, not by attacking it: 強金得水方挫其鋒, 強水得木方泄其勢, 強木得火方化其頑, 強火得土方止其焰, 強土得金方制其壅.
And "身弱遇鬼，得物以化之": a weak stem hit by its 七殺 is rescued by the element between them (甲 attacked by 庚 →
壬癸, or 申子辰 water). These two lines are the classical basis for 食傷洩秀 and for 通關.

## 3. Seasonal strength: 旺 相 休 囚 死
The element of the season is 旺; the element it generates is 相; the element that generated it is 休 (resting); the
element that controls it is 囚 (trapped, it spends itself attacking the strongest); the element it controls is 死
(陸 表3.1, 林, 培訓資料 — all agree).

| Season (month branch) | 木 | 火 | 土 | 金 | 水 |
|---|---|---|---|---|---|
| Spring 寅卯 | 旺 | 相 | 死 | 囚 | 休 |
| Summer 巳午 | 休 | 旺 | 相 | 死 | 囚 |
| 季 辰未戌丑 | 囚 | 休 | 旺 | 相 | 死 |
| Autumn 申酉 | 死 | 囚 | 休 | 旺 | 相 |
| Winter 亥子 | 相 | 死 | 囚 | 休 | 旺 |

Strictly, earth rules only the last 18 days before each 立 (陸 表3.2: 72 + 4×18 days; 淵海 p.124 says the same);
the engine, like most practice, treats the whole 辰未戌丑 month as earth's season and also outputs the 司令 stem (§4)
for finer work. Refinements:
- **Earth months carry the last season** (三命 §10.1 ch.72): "辰戌丑未各有三分餘氣" — moving from 午 into 未 keeps about
  30% fire, from 子 into 丑 about 30% water. Do not read an earth branch as pure earth.
- **二至** (淵海 p.128): after 冬至 (inside the 子 month) 木火 gain rising qi, after 夏至 (inside 午) 金水 do. 甲乙 born
  after 冬至 fare better than those born before it; 丙丁 after 冬至 fear water less; 庚辛 after 夏至 fear fire less.
  李峰: a tie-breaker only, for charts born near a solstice.
- The season itself cannot be "hurt": 子平易 (p.79) attacks the 涵辰 rule that counts how many times the 月令 is
  clashed or combined to lower its strength — clashes change what a branch does, not which season it is. 子平真詮
  (pp.46–47) adds "十干不論月令休囚，只要四柱有根，便能受財官食神而當傷官七殺": roots in the chart can outweigh an
  out-of-season month. Strength methods are in `strength-and-useful-god.md` §1 (涵辰 月令 rules, incl. 云博's
  "hurt three times" grading, contrasted with 子平真詮).

## 4. Hidden stems (藏干, 人元) and 人元司令
Engine table (淵海子平 地支藏遁歌, 陸 表3.4; identical in 培訓資料 and 云博). Order = 本氣, 中氣, 餘氣. For the four
墓 branches 陸 calls the second stem 餘氣 (left over from the previous season) and the third 墓氣 (the element
stored there); the engine labels them by position only.

| Branch | 子 | 丑 | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 本氣 | 癸 | 己 | 甲 | 乙 | 戊 | 丙 | 丁 | 己 | 庚 | 辛 | 戊 | 壬 |
| 中氣 | | 癸 | 丙 | | 乙 | 庚 | 己 | 丁 | 壬 | | 辛 | 甲 |
| 餘氣 | | 辛 | 戊 | | 癸 | 戊 | | 乙 | 戊 | | 丁 | |

**人元司令 (月令分日用事)** — which stem "rules" the month on a given day counted from the 節. Three versions are in
the library; the engine (`monthCommand.siling`) uses the first by default; `--siling sanming` uses 三命's table (艮土 /
坤土 shown as 戊 with a note) and `--siling rhyme` the 淵海 rhyme's 午 order below.

| Month | Engine: 淵海 分日用事 (陸 表3.3) | 三命 §2.6 人元司事 (ch.16) | 淵海 李峰 p.88 (commentary table) |
|---|---|---|---|
| 寅 | 戊 7, 丙 7, 甲 16 | 艮土 5, 丙 5, 甲 20 | 戊 5, 丙 5, 甲 20 |
| 卯 | 甲 10, 乙 20 | 甲 7, 乙 23 | same as 三命 |
| 辰 | 乙 9, 癸 3, 戊 18 | 乙 7, **壬** 5, 戊 18 | 乙 7, 癸 5, 戊 18 |
| 巳 | 戊 5, 庚 9, 丙 16 | 戊 7, 庚 5, 丙 18 | same as 三命 |
| 午 | 丙 10, 己 10, 丁 10 | 丙 7, 丁 23 (no 己) | same as 三命 |
| 未 | 丁 9, 乙 3, 己 18 | 丁 7, **甲** 5, 己 18 | 丁 7, 乙 5, 己 18 |
| 申 | 己 7, 戊 3, 壬 3, 庚 17 | 坤土 5, 壬 5, 庚 20 | 戊 5, 壬 5, 庚 20 |
| 酉 | 庚 10, 辛 20 | 庚 7, 辛 23 | same as 三命 |
| 戌 | 辛 9, 丁 3, 戊 18 | 辛 7, **丙** 5, 戊 18 | 辛 7, 丁 5, 戊 18 |
| 亥 | 戊 7, 甲 5, 壬 18 | 戊 5, 甲 5, 壬 20 | same as 三命 |
| 子 | 壬 10, 癸 20 | 壬 7, 癸 23 | same as 三命 |
| 丑 | 癸 9, 辛 3, 己 18 | 癸 7, **庚** 5, 己 18 | 癸 7, 辛 5, 己 18 |

- **午 in the 淵海 rhyme** (又論節氣歌, p.118): "午宮陽火屬上旬，丁火十日九日己" = 丙 10, then 丁 10, then 己 9 — the
  order 丙 → 丁 → 己, against the engine's 丙 → 己 → 丁. For a 午-month birth on days 11–20 the engine names 己, the
  rhyme 丁; on days 21–30 the engine names 丁, the rhyme 己. State which you use.
- **三命's 庫 stems are yang**: the stored stem of 辰 未 戌 丑 is given as 壬 甲 丙 庚 (the stem whose 墓 it is), not
  癸 乙 丁 辛; 寅 and 申 open with "艮土" and "坤土". Apps that print a 7/5/18 split follow this family of tables.
- **How much it matters**: 李峰 (p.88) says that in practice the 本氣 is read and the others only when they 透. 子平真詮
  does not use any 司令 table to choose the 格 — the commentary (p.92) notes at least two competing tables and says
  the book works by 透干會支 instead. Treat `siling` as a fine-tuning aid, never as the 格.

The 藏干 table is the engine split with same-element stems merged (陸): e.g. 卯 has 甲 10 + 乙 20 days but only 乙 is
listed as hidden.

**Roots: how much a branch gives a stem** (子平真詮 pp.47–48). "得一比肩，不如得支中一墓庫" (甲 in 未, 丙 in 戌 — but
乙 in 戌 and 丁 in 丑 do not count, the store holds no wood / fire); "得二比肩，不如得一餘氣" (乙 in 辰, 丁 in 未);
"得三比肩，不如得一長生祿刃" (甲 in 亥 寅 卯). A yin 長生 (乙 in 午, 丁 in 酉) counts only like a 餘氣. "干多不如根重".
A yang stem on its own store (壬辰, 丙戌) is a genuine root; seeking a clash to "open" it is called a fallacy.

**墓庫 behaviour — school views.**
- **涵辰 school** (培訓資料 ch.3 §2): 辰丑 are wet earth (they dim fire, store water, feed metal; in a watery chart
  count them as water); 未戌 are dry earth (they control metal and water, support 戊己, count as fire in a fiery
  chart). A yang day master born in its own 墓 month (甲未, 丙戌, 戊戌, 庚丑, 壬辰) is weak there, but a 墓 in the
  year, day or hour branch is a root (丙戌, 壬辰, 癸丑, 丁未 are "self-storage" roots). 辰戌 and 丑未 clashes weaken
  both earths. 子平易 (p.127) calls the slogan "辰丑土不剋水晦火，未戌土不洩火脆金" a 涵辰 invention (the wet / dry
  earth idea goes back to 任鐵樵's 滴天髓 notes) and explains the same cases by activation instead (next bullet).
- **What is activated decides** (淵海 p.125 with 李峰; 子平真詮 p.145): a store is read as earth or as its stored
  element according to what 透 and what it combines with — 辰 with 子 or 申 is water, 辰 with 戊 透 is earth. 李峰
  rejects the 原文 rule that 辰 as 丙丁's 官庫 "needs 木 to be clean", with two charts. Whether 辰 controls water
  depends on whether its 戊 or its water has been moved by 透 / 合 / 沖.
- **Does a clash open the store?** 三命 (雜氣, §6.61 ch.45): with nothing 透, a little 刑沖 plus a strong day master
  "opens the lock"; an earth stem sitting on the store keeps it shut ("財官鎖閉，少年不發墓中人" — a late-bloomer
  picture, also 淵海's 時墓). 子平真詮 (pp.123–127) disagrees: a clash moves the store's earth, not the stored stem —
  it can help when the 財 / 官 is earth, but harms when it is water in 辰 (己 born 辰 with 壬 透: a 戌 clash stirs the
  劫). The later compromise is "透怕沖，不透要沖" (子平易 pp.123, 128). Default: say what the clash moves, and give 三命's
  "opens the store" as 三命's claim beside 子平真詮's rejection rather than as a certainty.

## 5. 十二長生 (天干十二運)
Engine rule: yang stems run forward, yin stems backward (陽順陰逆); 戊 shares 丙's cycle and 己 shares 丁's (火土同宮).
This matches 林's table, 培訓資料 and lunar-javascript.

| Stage | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 |
|---|---|---|---|---|---|---|---|---|---|---|
| 長生 | 亥 | 午 | 寅 | 酉 | 寅 | 酉 | 巳 | 子 | 申 | 卯 |
| 沐浴 | 子 | 巳 | 卯 | 申 | 卯 | 申 | 午 | 亥 | 酉 | 寅 |
| 冠帶 | 丑 | 辰 | 辰 | 未 | 辰 | 未 | 未 | 戌 | 戌 | 丑 |
| 臨官 (祿) | 寅 | 卯 | 巳 | 午 | 巳 | 午 | 申 | 酉 | 亥 | 子 |
| 帝旺 | 卯 | 寅 | 午 | 巳 | 午 | 巳 | 酉 | 申 | 子 | 亥 |
| 衰 | 辰 | 丑 | 未 | 辰 | 未 | 辰 | 戌 | 未 | 丑 | 戌 |
| 病 | 巳 | 子 | 申 | 卯 | 申 | 卯 | 亥 | 午 | 寅 | 酉 |
| 死 | 午 | 亥 | 酉 | 寅 | 酉 | 寅 | 子 | 巳 | 卯 | 申 |
| 墓 | 未 | 戌 | 戌 | 丑 | 戌 | 丑 | 丑 | 辰 | 辰 | 未 |
| 絕 | 申 | 酉 | 亥 | 子 | 亥 | 子 | 寅 | 卯 | 巳 | 午 |
| 胎 | 酉 | 申 | 子 | 亥 | 子 | 亥 | 卯 | 寅 | 午 | 巳 |
| 養 | 戌 | 未 | 丑 | 戌 | 丑 | 戌 | 辰 | 丑 | 未 | 辰 |

**Variant — 陰陽同生同死** (淵海 p.124). The 原文 of 淵海子平 uses one cycle per *element*: 金生巳, 木生亥, 水生申,
火生寅, earth "lodging with its mother" (戊 with 巳, 己 with 午); its next section calls the 陰生陽死 rule (乙 born
where 甲 dies) unreliable — "推命十有九失，又非的法也". 李峰: 陽順陰逆 "於五行生死之理不合，後之推命者多棄之". Under
this scheme 乙 shares 甲's row (長生 亥 … 墓 未), 丁 shares 丙's, and so on. When a book or user speaks of 乙 長生
in 亥 or 辛 墓 in 丑, it is using this scheme, not making an error. The engine keeps 陽順陰逆 by default;
`--changsheng tongsheng` puts every stem on its yang partner's row (乙 = 甲, 丁 = 丙, 己 = 戊 = 丙, 辛 = 庚, 癸 = 壬) for
all `lifeStage` fields. (The 原文's "戊在巳，己在午" for earth is the 祿 position; under the option 己 follows 戊.)

Views:
- 陸 keeps only six stages per element (生, 祿, 旺, 餘氣, 墓, 絕) because the "陰生陽死" rule has long been disputed;
  for strength he looks at whether the stem's element is actually in the branch.
- 林 lists the full table as an appendix and says he hardly uses it; 破繹 found no support for reading 十二運 alone.
- 培訓資料 quotes 三命通會: 生 / 旺 is not automatically good nor 死 / 絕 bad — too much life needs restraint, too
  little needs support. 淵海 (pp.124–125) gives the cases: 丙 on 亥 is 絕, yet 亥's 甲 feeds it ("丙日亥時乃多貴格");
  戊 on 巳 is 祿, yet 巳 生金 and hurts 戊's 官 ("戊日巳時，官終不顯"); 庚's 長生 巳 holds the 丙 that attacks it.
- **絕處逢生** (李峰 pp.124–125, 447): a stem on its 絕 branch is not helpless when the branch holds the stem's 印 at
  its 長生 — 甲 on 申 (申 holds 壬), 壬 on 巳 (巳 holds 庚), 丁 on 亥 (亥 holds 甲). Tradition reads "先蹇滯而後貴顯",
  a slow start that improves, provided the chart is balanced.

**祿 and 刃** (陸 表7.4, 林):

| Day stem | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 |
|---|---|---|---|---|---|---|---|---|---|---|
| 祿 (臨官) | 寅 | 卯 | 巳 | 午 | 巳 | 午 | 申 | 酉 | 亥 | 子 |
| 陽刃 (engine) | 卯 | — | 午 | — | 午 | — | 酉 | — | 子 | — |
| 林: yin 刃 | | 寅 | | 巳 | | 巳 | | 申 | | 亥 |
| 陸 表8.1 / 淵海: yin 刃 | | 辰 | | 未 | | 未 | | 戌 | | 丑 |

陸 (ch.3, ch.7) and 子平真詮 hold that yin stems have no 刃. The "one step *after* the 祿" yin 刃 of 陸 表8.1 comes
from the 原文 of 淵海 論羊刃 (p.112), which also defines 飛刃 (the branch opposite the 刃; see `shensha.md`); 李峰
notes that the "刃 = 祿前一位" logic would put the yin 刃 one step *before* (林's version) and that the yin 刃 is
rarely used. 戊's 刃 in 午 is disputed because 午 holds 丁 (an 印): 喜忌篇, quoted in 淵海 (pp.170, 276), says
"戊日午月，勿作刃看；歲時火多，卻為印綬"; 李峰 (p.285) likewise keeps only 丙午 and 壬子 as 日刃 days.

## 6. 寒暖燥濕 (climate) scores — 陸 表5.4–5.6 (engine `tiaohou.climateScore`)
陸 built these as a beginner's yardstick: warm/dry positive, cold/wet negative.

| Stem | 甲 | 乙 | 丙 | 丁 | 戊 | 己 | 庚 | 辛 | 壬 | 癸 |
|---|---|---|---|---|---|---|---|---|---|---|
| Score | +3 | +1 | +6 | +4 | +5 | −4 | −1 | −3 | −5 | −6 |

| Branch | 寅 | 卯 | 辰 | 巳 | 午 | 未 | 申 | 酉 | 戌 | 亥 | 子 | 丑 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Score | +3 | +1 | −4 | +5 | +6 | +3 | −2 | −3 | +4 | −5 | −6 | −4 |
| Month bonus | 0 | +1 | +2 | +3 | +4 | +3 | 0 | −1 | −2 | −3 | −4 | −4 |

Sum the eight characters plus the month bonus. Between −6 and +6 the chart is balanced (中和); above +6 暖燥 (needs
癸 to moisten), below −6 寒濕 (needs 丙 to warm). 戊/未/戌 are dry earth (stop water, cannot dim fire); 己/辰/丑 are
wet earth (dim fire, cannot stop water).

## 7. Stem relations
- **天干五合**: 甲己 土, 乙庚 金, 丙辛 水, 丁壬 木, 戊癸 火. Each pair is a yang stem and the yin stem that it
  controls (a "marriage", 培訓資料). A combination *binds* both stems (合絆): each works less in its own role.
  子平易 (pp.60–62): most combinations are only 合絆; a true 化 is rare, and a 合 can bind, release or transform
  differently as luck adds or removes roots.
- **What a 合 does** (子平真詮 pp.58–70):
  1. **合去** — a stem combined by another stem stops serving the day master: 甲 using 辛 官 with a 丙 present → "官非其
     官"; 甲's 己 財 taken by another 甲. A harmful stem combined is neutralised (甲's 庚 殺 bound by 乙; 丁 傷 by 壬;
     壬 梟 by 丁).
  2. **合而不合** — a stem standing between the pair and controlling one of them blocks it (甲 庚 己: 庚 cuts 甲 off
     from 己; 甲 乙 己: 乙 is in the way).
  3. **隔位太遠** — year stem with hour stem is only a half combination, "得十之二三" (子平易 objects that a 合 either
     happens or not; 徐樂吾: judge by the 格局).
  4. **本身之合** — the day stem's own 合 with its 財 (yang day) or 官 (yin day) is not "合去": the god stays the
     native's and the bond is close (乙 with 庚 官; a 丁 woman with 壬 夫星). But if another stem of the day master's
     kind combines it first (月干 乙 takes 年干 庚), the god is lost to a "sibling".
  5. **爭合 / 妒合** — two 辛 for one 丙, two 丁 for one 壬: they still combine but "情不專". Two to one with the day
     stem between them = no rivalry (庚午 乙酉 甲子 乙亥: 合殺留官 still works).
- **化 (transformation)** needs more than the pair. Conditions summarised from 林 and 培訓資料:
  1. the two stems are adjacent (月干-日干 or 日干-時干 for a 化氣格; 培訓資料 (涵辰): "隔干不作用", stems further apart
     barely act on each other — 子平易 p.136 calls 相鄰作用、隔不作用 the base law of the 涵辰 school and "too rigid";
     子平真詮 lets distant stems act through 合 and lets a year–hour 合 count by half);
  2. the transformed element (化神) is strong, ideally commanding the month (化神得令) — 林: "化氣失提" otherwise;
     三命 (§2.19 ch.19) gives each pair its months plus a secondary one: 甲己 辰戌丑未 (also 午), 乙庚 巳酉丑 (also 申),
     丙辛 申子辰 (also 亥), 丁壬 亥卯未 (also 寅), 戊癸 寅午戌 (also 巳);
  3. nothing in the chart controls the 化神 (or it is itself neutralised), and the stems that change nature are
     weak; 三命 names the stem that spoils each pair (妒合): 戊 for 甲己, 甲 for 乙庚, 丁 for 丙辛, 丙 for 丁壬, 己 for
     戊癸 — the other stem that would court the same partner (for 甲己 only when the 戊 stands between them). 李峰's list
     (淵海 p.430) differs: the 比劫 of either partner (乙 for 甲己; 丁 or 庚 for 丙辛 …) but never a stem of the 化神's own
     element, so 戊 does not spoil 甲己 化土 — both lists are compared in `strength-and-useful-god.md` §5;
  4. older texts add that the 化神 should show in a stem and that 辰 ("the dragon") must be present; 培訓資料 drops
     the 辰 rule as unreliable (辰 even dims fire in 戊癸化火).
  - **座下自化** (三命 ch.19): 壬午, 丁亥, 戊子, 甲午, 辛巳, 癸巳 — the stem combines with a hidden stem of its own
    branch (壬 with 午's 丁, 丁 with 亥's 壬 …). Folklore colour, not a 化氣格.
- **Luck pillars**: 培訓資料 (涵辰): luck stems that combine with natal stems do not transform them, and 六親 keep their
  original stems after 化 (the mother is still the original 印). Other authors do transform in luck — 林 (p.124)
  reads an 乙 day master in a 庚 大運 as metal for the decade, 破繹 (p.111) reads 丁壬 and 戊癸 in luck as 化. Default:
  check whether a luck stem *binds* a natal stem (合絆) before reading its ten god; treat 化 in luck as a minority view.
- **天干相沖** (engine): 甲庚, 乙辛, 丙壬, 丁癸 — each is also a control. Some texts add 戊己 clashes or treat any
  same-polarity control as a clash; the engine lists only the four. 陸 (p.94 note): 丙庚 and 丁辛 are 剋, not 沖
  (south and west are not opposite); 戊己 have no clash (centre).

## 8. Branch relations (engine `interactions`)

| Relation | Pairs / sets | Notes |
|---|---|---|
| 六合 | 子丑 土, 寅亥 木, 卯戌 火, 辰酉 金, 巳申 水, 午未 土 (日月合; some say 火) | binding; transformation needs support as with stems |
| 三合 (局) | 申子辰 水, 亥卯未 木, 寅午戌 火, 巳酉丑 金 (生 – 旺 – 墓) | strong combination; the 旺 branch is the core |
| 半合 | 生+旺 or 旺+墓 (申子, 子辰, 亥卯, 卯未, 寅午, 午戌, 巳酉, 酉丑) | needs the middle (旺) branch; 生+墓 without it (申辰 …) is only 拱 (`--gongjia` when the two pillars share a stem) |
| 三會 (方) | 寅卯辰 木, 巳午未 火, 申酉戌 金, 亥子丑 水 | a whole season; strongest when complete |
| 土局 | 辰戌丑未 all four | 陸 p.85: counts as an earth combination |
| 六沖 | 子午, 丑未, 寅申, 卯酉, 辰戌, 巳亥 | opposite branches; strongest disruption |
| 三刑 | 寅巳申 (無恩之刑), 丑戌未 (恃勢之刑) | any two of a set count as 相刑; all three = full 三刑 |
| 相刑 | 子卯 (無禮之刑) | |
| 自刑 | 辰辰, 午午, 酉酉, 亥亥 | |
| 六害 (穿) | 子未, 丑午, 寅巳, 卯辰, 申亥, 酉戌 | each spoils the other's 六合 |
| 六破 | 子酉, 卯午, 辰丑, 未戌, 寅亥, 巳申 | weakest; many readers ignore it |

**Ranking of combinations** (陸 p.85): 三會方 > 三合局 > 六合 > 半合局. 子平真詮 (p.76) shows the same in practice: a
三合 pulls a branch out of its 六合.

How to weigh them (陸 ch.4, 培訓資料, 子平真詮 pp.74–77):
- Adjacent pillars act strongly; distant ones weakly (`adjacent` flag). 培訓資料 (涵辰): stems act on stems and
  branches on branches; a stem over a branch it controls (蓋頭) or a branch under a stem it controls (截腳) is weak.
- **Combination resolves clash** (會合解沖): 甲 born 酉 with a 卯: a 戌 binds 卯, a 辰 binds 酉, 亥未 or 巳丑 draw them
  into a 三合 → no clash; the same works for 刑 (丙 born 子 with 卯: 戌, 丑, 亥未 or 申辰 resolve it). 陸's model case
  (p.86, 胡適 辛卯 庚子 丁丑 丁未): 子丑 合 stands *before* 丑未 沖, binds 丑, and so protects the 未 that is the only
  root of the 丁 用神; 未 then joins 卯 in a half wood frame.
- **二不沖一, 二不刑一** (子平真詮 p.75): two 卯 do not punish one 子. But if a third branch binds one of the pair, the
  remaining one acts ("因解而反得刑沖").
- **A combination can fail to resolve**: 子年 午月 with 丑 day binds 子 and saves 午 — until 巳酉 in the hour pull 丑
  into 巳酉丑, and 子 clashes 午 again.
- **以刑沖解刑沖**: a clash elsewhere can absorb one aimed at the month (甲 born 酉, 卯 day, 子 hour: 子 刑 卯, so 卯
  clashes 酉 weakly; the month's 官 survives).
- **Order of resolution** (子平易 pp.76–77): settle year–month first, then let the day act on that state, then the
  hour; luck and years are applied afterwards in the same way. This stops endless loops of "A clashes B but C binds
  A …". `--resolve` lists the relations step by step in this order and, for each 沖 / 刑, the combinations that bind
  one of its members; it does not pick a winner, because the books' rankings disagree (陸 p.85 puts 六合 above 半合,
  while 子平真詮's 子午 + 丑 + 巳酉 case and 子平易's "三合大於六合" let a half frame pull a branch out of a 六合; 子平易's
  "二不合一" conflicts with 真詮's 戌 binding one of two 卯).
- **干支有別** (子平真詮 pp.143–145): stems act; branches "wait" (支主地，靜以待用). A branch's hidden god acts only when
  moved by 會 / 合: 午 does not hurt a 酉 官 by itself, but with 寅 or 戌 forming a fire frame it does; equally 午 only
  controls a 申 殺 when 寅 / 戌 activate it. 子平易 adds that luck or a year can also move it.
- In a 刑 or 沖 the stronger side loses less (培訓資料); a clash breaks a combination and a combination can resolve a
  clash; count all parties and their strength.
- 土 clashes (辰戌, 丑未) disturb the stores — see §4 for what is actually released.
- **Re-grade after combinations**: a full 三合 or 三會 can change how support is counted (申子辰 turns 辰 into water). 陸
  (pp.92–93, 李鴻章 癸未 甲寅 乙亥 己卯): by counting the day master is 很強; adding 寅亥 合 and 亥卯未 makes it 極強
  and pushes the chart into a special structure. Grade strength only after combinations are settled.
- **三刑 nuance**: 子平真詮 (p.74) admits the meaning of 三刑 is unclear ("取義姑且闕疑"). 三命 (§2.25 ch.21) judges a
  刑 with the year as host and the other pillars as guests, by the 納音 of the pillars involved: a 刑 whose 納音
  controls the other "gets in" (刑得入), same-element 納音 is harmful, mutually generating 納音 does not count; host
  punishing guest and getting in is good, a guest punishing the host is better when it does *not* get in. Do not
  present a 刑 as automatically bad.
- **拱 and 夾** (`--gongjia` → `virtualBranches`; 陸 pp.207–208, 132): two adjacent pillars with the *same stem* whose branches are the
  two ends of a 三合 "拱" the missing middle (庚申 + 庚辰 → 子); branches one apart "夾" the branch between (庚申 +
  庚戌 → 酉). "向實尋虛，從無取有": classical texts give the virtual branch real weight (陸's 洪丕謨 chart, already
  −18 寒濕, becomes colder with the 拱 子). Definitions of 拱祿 / 拱貴 / 夾祿 are in `shensha.md` §5; the 外格 built on them in `classical-patterns.md`.

## 9. 納音, 空亡, 胎元 and 命宮
- 納音: each pair of sexagenary pillars carries a sound-element name (甲子乙丑 海中金 …), used in older year-based
  methods and in compatibility lore; it does not enter strength. Output per pillar as `nayin`.
- 空亡 (旬空): each 旬 of ten pillars leaves two branches unused (甲子旬: 戌亥; 甲戌: 申酉; 甲申: 午未; 甲午: 辰巳;
  甲辰: 寅卯; 甲寅: 子丑). The engine flags branches void for the day's 旬 (`void`) and the year's 旬 (`voidByYear`).
  陸 (表8.5): a void favourable branch is weakened, a void unfavourable one is harmless; a void branch that
  combines is not affected, and a clash involving a void branch is defused. 李峰 (淵海 p.103) sets 空亡 apart from
  the other 神煞: it comes from the 干支 count itself and deserves careful use. See `shensha.md`.
- **Variant — 月令空亡 (涵辰 school; 培訓資料 p.94, 云博 pp.61, 89, 128–129).** Void is checked from the day pillar; the
  year branch is never void ("太歲不能空"). If the month branch is void, the year branch takes over the month's
  share of the strength judgement (培訓資料: "決定日干旺衰的 50% 以年支定"); worked case 乙酉 戊寅 庚戌 丁亥 — with 寅
  void the 庚 day master is read as strong, not 從弱. A void hour branch is ignored for strength. The two books
  differ on details: 培訓資料 treats a void branch as absent and lets year and day branches act on each other when the
  month is void; 云博 still reads a void branch as present-but-weak and says year and day branches do *not* interact;
  培訓資料 lets a luck branch be void (then each 流年 fills it in turn), 云博 says a luck branch is never void unless it
  repeats a void natal branch. Both: a 流年 or 大運 that 刑 / 沖 / 合 a void natal branch "fills" it. The engine's
  default strength ignores void but flags `strength.monthVoid`; `--strength hanchen` applies the variant's weights. Use
  it only when reading in that school, and say so (strength treatment: `strength-and-useful-god.md` §1).
- **胎元 and 命宮** (not computed). 胎元: the common rule (淵海 p.75, after 游藝錄) takes the birth month's stem +1 and
  branch +3 (己巳 month → 庚申); 三命 (§2.11 ch.17–18) instead takes the day about 300 days before birth with the same
  干支 as the birth day — 李峰 notes this always equals the day pillar and prefers the first rule. 命宮 (三命 §2.12
  ch.18; 培訓資料 p.40): count the lunar birth month backwards from 子 (正月 子, 二月 亥 …), then the birth hour forwards
  from there; the palace is where 卯 falls; its stem by 五虎遁 from the year stem (甲子 year, 三月, 戌 hour → 丁卯).
  Both are minor auxiliaries; mention only if a user brings them from an app.

## 10. Sources

| Tag | Book | Local file |
|---|---|---|
| 陸 | 陸致極《八字命理學基礎教程》(PDF page = printed + 1) | `906157510-八字命理学基础教程-陆致极.pdf` |
| 林 | 林國雄《子平八字命理》 | `874058681-子平八字命理.pdf` |
| 培訓資料 | 《八字培訓資料》— course of the 李涵辰 "涵辰八字預測體系" (pp.93–99) | `976145575-八字培训资料-命局-大运-流年作用关系.pdf` |
| 云博 | 云博《道家八字秘法》 | `840892522-云博-道家八字秘法.pdf` |
| 淵海, 淵海 李峰 | 《淵海子平》原文 with 李峰 注譯 (PDF page = printed + 32) | `852113884-渊海子平.pdf` |
| 子平真詮, 子平易 | 沈孝瞻《子平真詮》原文 with 子平易's commentary 《子平真詮原文精解》(PDF page = printed + 4) | `917233168-子平真诠-原文精解子平易.pdf` |
| 三命 | 萬民英《三命通會》(cited by section and 3000-character chunk "ch.N") | `526909208-三命通会-精美排版.doc` |
| 破繹 | 《破繹八字》 | `980065450-破繹八字.pdf` |
