# 太乙命法 (nativity): what can be computed for a person, and what the book says it means

**Use this file when** someone asks for a 太乙 reading of a birth, or you need the 命法 parts the engine computes with
`cn taiyi --ming`: the 命宮 and 身宮 and the twelve palaces, the 算和 grades for character, the 掩 … 對 conditions read
for a person, the 百六 and 陽九 life periods (大限, 小限), the life hexagrams (出身卦, 流年卦, 月卦, 日卦), and 飛祿 / 飛馬.
It also says plainly what cannot be computed (the placement of the sixteen stars in the palaces). 太乙's main use is the
state (`../GUIDE.md` §1); for a person 八字 and 紫微 are the primary methods.

Contents: §1 scope and the open questions · §2 命宮, 身宮, the twelve palaces · §3 the 算 for a birth (grades, 三才) ·
§4 the conditions for a person · §5 百六 and 陽九 periods · §6 卦限: 出身卦, 流年卦, 月卦, 日卦 · §7 飛祿, 飛馬 · §8 the
sixteen stars (not computable) and the palace readings · §9 the 附錄 (not 太乙).

Source: 《太乙神數》 卷六 命法 元集 / 亨部 / 利部 (統宗 PDF 198–214), quoting a 《太乙命書》. Policy: the book's verdicts
(early death, prison, childbirth danger, "絕嗣") are reported as the book states them, as tradition, never as a
prediction about the person's health; health questions go to a doctor (`../../SKILL.md` "Reading policy").

## 1. Scope and the open questions

- **Which 計 is the person's plate?** The 命法 defines its conditions on **小游** (= 太乙) and closes: "以上掩、迫、關、囚、擊、
  格、對, 所主流年災變之事, 須詳: 當生日計身命, 次詳所生日、時之宮以定之為準" (PDF 201): the birth **day** 計 for the person,
  then the day's and hour's palaces. The 算和 section does not say which 算. Default: the birth-day 日計 plate (with the
  open day anchor, `computation.md` §4); the engine also prints the birth's 年計 and 時計 plates. Say which was used.
- **Star placement is not computable.** The sixteen stars (五福, 君基, 臣基, 民基, 小游, 文昌, 主大, 主參, 計神, 始擊, 客大, 客參,
  四神, 天乙, 地乙, 值符, and 飛符 in places) are read in the twelve palaces, but the book never says which 計 places them
  nor how a palace number (1–9) becomes a branch; 飛符 has no rule at all. The engine does not place them; neither should a
  reading.

## 2. 命宮, 身宮 and the twelve palaces (PDF 201)

"凡求命宮, 以所生之月進加當生之年[支], 當生之時其下即為[命]宮; 求身宮, 所加亦同, 視日之所到即為身宮也. 而陽男陰女順行, 陰男陽女
逆行." Put the birth month's branch on the year's branch; the hour branch then falls on the 命宮, the day branch on the 身宮:

- 陽男 / 陰女: 命 = 年支 + (時支 − 月支); 身 = 年支 + (日支 − 月支).
- 陰男 / 陽女: 命 = 年支 − (時支 − 月支); 身 = 年支 − (日支 − 月支).

Book examples: 陽男 甲子年 正月 (寅) 申時 → 寅 on 子, 申 falls on **午** = 命宮 (身宮 printed 酉, which needs a 亥 day); 陰男 乙丑年
正月 申時, day 丙午 → 命宮 **未**, 身宮 **酉** ✓.

The twelve palaces run from the 命宮 **in the same direction** as the count: 1 命宮, 2 兄弟, 3 妻妾, 4 子孫, 5 財帛, 6 田宅, 7 官祿,
8 奴僕, 9 疾厄, 10 福德 (福祿), 11 相貌 (冬相), 12 父母 (臘父). 陽男 example: 命 午, 兄 未, 妻 申, 子 酉, 財 戌, 田 亥, 官 子, 奴 丑,
疾 寅, 福 卯, 相 辰, 父 巳; 陰男: 命 未, 兄 午, 妻 巳 … 父 申 (PDF 201). (Unlike 紫微, where the palaces always run 逆.)

## 3. The 算 for a birth (明太乙奇偶之數 PDF 198–199)

"太乙在陽宮算得偶, 在陰宮算得奇 … 為算和之數也, 和則為吉"; the reverse "陰陽相亢 … 主凶" (`judgement.md` §2.1).

| 算 | Book's portrait |
|---|---|
| **上和** 14 | "天地慶會, 陰陽交通, 士人高第, 宦者顯官, 庶民則財帛豐足, 田產廣益" |
| **中和** 23 29 32 36 | "福祿遷榮, 災咎不作" |
| **下和** 12 16 21 27 34 38 | "一生幽雅, 財祿蕃實而少災"; all three 和: "雖陽九百六凶災之限, 則反凶而成吉" |
| **雜重陽** 13 19 30 (太乙 / 文昌 on 地主 和德 高叢 大炅) | "窮寒駁雜之人"; in 陽九 / 百六 periods: confinement, prison, epidemic, "卒中風邪暴亡" |
| **雜重陰** 24 28 (on 大威 太簇 陰德) | "飄流駁雜之人": family scattered, money lost, hidden misfortune, "甚則虧損致命" |
| **陰中重陽** 11 17 (in 2 7 6 1) | "多經險阻", with 囚 / 迫 "風狂之輩", prison; women: "產厄、血崩"; in 陽九 / 百六 periods inescapable |
| **純陽** 33 39 (in 8 3 4 9) | "太過剛狠, 乃陽之過": sudden misfortune, loss, grief, "重則絕滅" |
| **純陰** 21 26 (in 2 7 6 1) | "不及柔懦, 乃陰之過": punishment, exile, early death; women "不正、越禮, 而遭賊盜所害" |

(The printed page interleaves two columns; the 純陽 and 純陰 portraits are assigned by sense.) The lists overlap the 和
lists (21 is both 下和 and 純陰); the parity rule decides.

**三才無算** (PDF 199): **無天** (算 1–9): "少年喪父, 破家失業 … 幼不立禮, 長不守正"; **無地**: "少年喪母, 破產, 廢田宅, 陰人不利而
損妻"; **無人**: "有家不立, 有官不正, 失人所望, 訟獄刑責, 金寶蕩散". Two missing: even a 命宮 with a 福星 cannot avoid "刑囚之災,
或常患瘡毒、疾病、瘟痢之厄"; all missing with 囚: "災禍尤重". With 掩 / 擊 / 囚 and star clashes: harm to the six relations,
ruin.

## 4. The conditions for a person (明太乙掩迫關囚擊格對 PDF 199–201)

Defined on **小游** (= 太乙). Each has a reading for when it meets the year (太歲), a life period (限), the age group and
women; quoted from 《太乙命書》:

| Condition (on 小游) | Book's reading |
|---|---|
| **掩**: 始擊 with 小游 | 太歲: father and son parted, scandal and weeping; in a 陽九 period: alarms in the house, epidemic, deaths; in a 百六 period: robbers, or prison; the young: drink and lust; the old: illness and death; middle age: madness and ruin; children: dysentery, sores; women: "傷胎, 哭子, 血崩氣疾" |
| **迫**: 文昌 beside 小游 (左 外, 右 內) | 太歲: disaster; in a 限: money scattered, relatives lost; the young: ruin by lust; the old: weakness; officials lose power or are imprisoned; women: grave illness. 宮迫 slow, 辰迫 quick |
| **關**: 文昌 with a 客 將 (客關主); a 主 將 with 始擊 (關客); 主 and 客 將 together | (read as in `judgement.md` §1) |
| **囚**: 小游 with 文昌 or any 將 | in a 陽九 period on a 純陽 place with 大炅: madness; with 三才 defects: wife and children lost, epidemic, lawsuits; "風狂卒身"; women: childbirth danger, bleeding, sores |
| **擊**: 始擊 beside 小游 (前 外, 後 內) | 太歲: alarms in the house, wind illness, robbers, scandal; with 三才 defects "此年必卒"; in a 限: officials lose their posts. 宮擊 slow, 辰擊 quick |
| **格**: 始擊 or a 客 將 opposite 小游 | in the 命: disaster to the person; in a 限: punishment; on the day: the wife; on the hour: the children; with 三才 defects: exile; the old: "限之終" |
| **對**: 文昌 or a 主 將 opposite 小游 | 太歲: movement brings alarm; with 三才 defects "歲中卒死", else illness; avoid drink and lust; 陽九: prison |

Where a condition falls in the twelve palaces: father's palace → elders suffer; 田宅 → alarms and damage at home; 妻妾 → the
family uneasy; 奴僕 → servants hurt; 官祿 → loss of office (PDF 200). The star pairs of PDF 201 (君基 or 小游 with 始擊 or 飛符
in the 身 / 命 / day / hour palaces: heart illness, sores, blood, eye and lung illness) need the star placement (§1).

## 5. 百六 and 陽九 periods

### 5.1 百六限 (明行百六之限術 PDF 203)

1. **生成數**: 水 7 (1 + 6), 火 9 (2 + 7), 木 11 (3 + 8), 金 13 (4 + 9), 土 15 (5 + 10). Stems and branches by element (甲乙 寅卯
   木, 丙丁 巳午 火, 戊己 辰戌丑未 土, 庚辛 申酉 金, 壬癸 亥子 水); a 納音 by its element.
2. Add the 生成數 of the **day** stem, branch and 納音 and the **hour** stem, branch and 納音; add 55 (天地之數); mod 60 = n.
3. Count n **backwards** from the birth day's 干支 (the day itself = 1): that 干支 is the **受氣**.
4. The 受氣 stem's 化氣 gives the start branch and the first period's length: 甲己 土 5 午; 乙庚 金 4 巳; 丙辛 水 1 申; 丁壬 木 3 亥;
   戊癸 火 2 寅.
5. **大限** 10 years each from the start branch (after the first N years), 男 順 女 逆; **小限** 1 year each, 男 逆 女 順.

Book example (PDF 203): 甲子日 (甲 11 + 子 7 + 海中金 13 = 31), 丙寅時 (丙 9 + 寅 11 + 爐中火 9 = 29) → 60 + 55 = 115 → 55; 55
back from 甲子 → **庚午** = 受氣; 乙庚 化金 4, 起巳. 小限: age 4 at 巳, 男 逆 → age 31 at **寅** ✓. 大限 (男 順): 巳 to age 4, 午
5–14, 未 15–24, 申 25–34 … — the book's "百六大限已行至於[未]上、及六年" for age 21 and its use of 申 for age 30 (§6) both fit
this reading.

### 5.2 陽九限 (明行陽九之限術 PDF 202–203)

The same 化氣 starts (甲己 5 午, 乙庚 4 巳, 丙辛 1 申, 丁壬 3 亥, 戊癸 2 寅): the first 限 runs to age N, then 10 years per palace,
"不論陰陽, 只取男順女逆" (example: 甲己 → ages 1–5 in 午, then 未 …). **Which stem** is open: the text says "取當生之月, 以上化氣
五行" (the birth month's stem, the default); the alternative is the 受氣 stem as for 百六 (`../GUIDE.md` §6).

### 5.3 三限 (明陽九百六三限所生災祥術 PDF 203–204)

初限 1–25, 中限 26–50 (printed "十六"), 末限 51–75. A 陽九 period that falls in a palace with good stars = 福 (early wealth, mid-life
honour, a rich old age); in a palace with 關 / 囚 / 掩 / 擊 / 格 / 對 / 迫 and bad stars = early loss of the inheritance, mid-life
injury, broken marriage, loss of heirs, late-life punishment and "豈能享高壽而善終". Needs the star placement for the 吉 / 凶
star part.

## 6. 卦限: the life hexagrams (明百六數八卦限數, 流年卦限 PDF 204–205)

| Hexagram | Rule | 動 line |
|---|---|---|
| **出身卦** (birth) | 生成數 of all **four** pillars (stem + branch + 納音 each) + 55, mod 64 → the 卦 in the **文王 order** (乾 1 … 未濟 64) | from the **受氣** branch: a 陽 branch counts the yang lines from the bottom (子 丑 寅 … up to the branch, cycling); a 陰 branch counts the yin lines from the top |
| Life periods | from the 動 line upwards: each yang line **9 years**, each yin line **6**; then the 變卦 (the 動 line changed) = 立業之限, from the changed line upwards | — |
| **流年卦** (a year of life) | 出身卦 number + age (行年), mod 64 | from the 百六 **大限** branch, same counting |
| **月卦** | 流年卦 number + 2 (天地盈差) + month number (正月 1 … 十二月 12), mod 64 | 陽 month: yang lines up; 陰 month: yin lines down |
| **日卦** | 月卦 number + the day's 干支 number (甲子 1, 甲戌 11, 甲申 21 …), mod 64 | by the day branch |

Book example (PDF 204–205): 甲戌年 (甲 11 + 戌 15 + 山頭火 9 = 35), 辛未月 (辛 13 + 未 15 + 路旁土 15 = 43; printed once 癸未),
甲子日 (31; printed once 39), 丙寅時 (29): 138 + 55 = 193 → mod 64 = 1 = **乾**. 受氣 庚午 (午 陽) → count the yang lines from 初:
子 初, 丑 二 … 巳 上, 午 初 → **初九** 動. 初九 to 上九 at 9 years each = ages 1–54; then 姤 (乾 with 初 changed): **初六 at 55**
(6 years), **九二 at 61** ✓. 流年 at age 30: 1 + 30 = 31 = **咸**; 百六 大限 at 申 (陽) → yang lines 三 四 五: 子 三, 丑 四, 寅 五 …
申 → **九五** ✓. 月卦: 31 + 2 + 1 = 34 = **大壯** (正月), 35 = **晉** (二月) ✓.

What each hexagram means is read "以卦言其事, 以爻言其時"; the book gives no separate text, so use the hexagram and line
meanings of `../../meihua-yishu/references/hexagrams.md` or the 運卦 paragraphs (`regions-and-hexagrams.md` §3.3) only as
colour, and say so.

## 7. 飛祿, 飛馬 (明飛祿飛馬之事 PDF 205–206)

From the year stem's own element (not the 化氣): 甲乙 木 3 from 亥; 丙丁 火 2 from 寅; 戊己 土 5 from 午 (sic); 庚辛 金 4 from 巳; 壬癸 水
1 from 申. **祿** starts at that age on that branch and moves 順 10 years per palace; **馬** starts there and moves 逆. Read the
stars in the palace reached: "福星多, 凶星少, 凶不勝吉" (needs the star placement, §1).

## 8. The sixteen stars and the palace readings (PDF 201–214)

Not computable (§1), recorded so a reader knows what the book contains:
- **Each star's 上 / 中 / 下 branches** (十二宮旺衰絕空刑, PDF 207–208), e.g. 五福 土: 上 丑辰申亥, 中 子巳午酉未戌, 下 寅卯; 君基 土:
  丑辰午未戌 / 子巳申亥 / 寅卯酉; 文昌 土: 丑辰申亥 / 巳午未酉戌 / 子寅卯; 主大 金: 巳酉丑申 / 子卯辰未 / 寅午戌; 始擊 火: 寅午戌巳 /
  辰未 / 丑子卯申酉; 客參 木: 亥卯未寅 / 丑申子辰 / 巳午酉戌. With portraits per grade (PDF 208–214): 君基 上 = 公侯, 下 = jewel
  and metal craftsmen; 民基 上 = revenue and granary officials, 下 = shopkeepers and cooks; 小游 上 = commanders, 下 = soldiers and
  smiths; 文昌 上 = "出將入相", 下 = clerks and poor scholars.
- **An empty palace** (PDF 205–206): 命宮空 "虛花詐偽"; 兄弟空 quarrelsome friends; 妻妾空 "刑克鰥寡"; 子孫空 "子孫傷殃, 庶出過房";
  財帛空 "家計蕭索"; 田宅空 rented rooms; 官祿空 "狐假虎威"; 疾厄空 chronic ailments; 父母空 "父母早逝"; 身宮空 "離鄉別境"; an empty
  palace borrows the opposite palace's stars, else the 三合's.
- **Children by star** (PDF 202): sons: 小游, 五福, 君基, 臣基 3; 計神, 客大, 民基 2; 主參 1; 文昌, 天乙 4; 主大 5; daughters: 始擊,
  飛符 3; 四神, 地乙 2.
- **Palaces with good / bad stars** (PDF 201–202): e.g. 財帛 with good stars = wealth; 田宅 = inherited property, with bad
  stars = loses it and builds elsewhere; 父母 with 四神, 天乙, 地乙 or 飛符 at a weak birth: "必主早終, 不然者定主離別, 過房".

## 9. The 附錄 (PDF 216–224): not 太乙

法秤輕重貴賤命格 (a 稱骨 weight table by 干支 for each pillar), 貴賤貧富八字詩訣, 冲天妙數, 注男女總訣, 論貴賤八字格: popular
almanac material appended by the publisher. Not part of the method; do not use it in a 太乙 reading.

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| 統宗 | 《太乙神數》 (此書係《太乙數統宗大全》原版; 罹軒 點校, 中州古籍 1993) 卷六 命法 元集 / 亨部 / 利部: 太乙奇偶之數, 上中下算和, 雜重陽 … 三才無算 (PDF 198–199), 掩迫關囚擊格對 for persons (PDF 199–201), 命宮 / 身宮 and the twelve palaces (PDF 201), palaces with stars, 子孫 by star (PDF 201–202), 陽九之限 (PDF 202–203), 百六之限 (PDF 203), 三限 (PDF 203–204), 八卦限數, 流年卦限, 月卦, 日卦 (PDF 204–205), 飛祿飛馬 (PDF 205–206), empty palaces (PDF 206), 十二宮旺衰絕空刑 and star portraits (PDF 207–214), 附錄 (PDF 216–224) | `~/Desktop/newBooks/太乙神数统宗大全（原版）.pdf`; text `.cache/text-cn/taiyi/太乙神数统宗大全.txt` |
