# Seasonal steps: the six 氣 windows of the year (客主加臨)

Use this file for "what is this season / the next two months like?", "which part of the year is hardest for health?",
and for any step-by-step forecast. Each year is cut into six steps of about 61 days (`fundamentals.md` §5); in each, a
**客氣** (guest, set by the year's branch) sits on a fixed **主氣** (host). The classic describes every step of every
政; 田 tabulates the resulting illness type; 至真要 gives the guest-wins / host-wins symptoms and treatment.

Contents: §1 step dates and the fixed hosts · §2 the 36 windows (six 政 × six steps) · §3 客勝 / 主勝 symptoms · §4
treatment of each step (正味) · §5 other seasonal layers (主運, 四時 調養, 有餘 / 不足) · §6 reading a step · Sources.

## 1. Step dates and the fixed hosts (主氣)

| Step | Dates (from) | 主氣 (host) | Host's usual effect (田 上編 二(一) [L498–510]) |
|---|---|---|---|
| 初之氣 | 大寒 ≈ 20 Jan | 厥陰風木 | wind, liver illness |
| 二之氣 | 春分 ≈ 21 Mar | 少陰君火 | heat swelling, heart illness |
| 三之氣 | 小滿 ≈ 21 May | 少陽相火 | as 二 (heat) |
| 四之氣 | 大暑 ≈ 23 Jul | 太陰濕土 | damp, loose stool, water retention, swelling |
| 五之氣 | 秋分 ≈ 23 Sep | 陽明燥金 | dryness, lung illness |
| 終之氣 | 小雪 ≈ 22 Nov | 太陽寒水 | cold, swelling, kidney illness |

"主氣主運發病不流行不傳染，客氣客運發病多流行傳染" — illness from the fixed hosts is not epidemic; illness from the
guests often spreads (田 上編 六(二) [L820]). The step boundaries are the engine's `zhuQi[]/keQi[]` `start` / `end` (the
exact 節氣 moments). The classics fix each hand-over at an hour of the 節氣 day by the year's branch group — e.g. in 申子辰 years
大寒 03:00, 春分 00:00, 小滿 21:00 … (論奧 卷上 第七–八; 汪機 卷三 三十八; 任應秋's 60-year 交司表 for every year, p.74–104; table in
`fundamentals.md` §6.1; engine `--qi-steps ke-day`); 陳無擇 uses the same six
terms for his step formulas (三因 卷五 [L864–894]). 論奧 (論四時氣候 [L105–116]): at 二月半 the 初氣 hands over to the 二氣 and at
八月半 the 四氣 to the 五氣; the 司天's qi reaches its full place at 五月半 (夏至), the 在泉's at 十一月半 (冬至).

## 2. The 36 windows

For each 政: the step, 客 on 主, the climate and the illness the classic gives (素問 71, cited per 政), then 田's one-word
illness type (表1, 上編 p.5ff [L594–603]) and 杜武勛's organs and mechanism (第三章 表3-27–3-32, p.107–116; he marks every
卯酉 step 逆). "Deaths" are the classic's own words.

### 子午 years (少陰司天, 陽明在泉) — 素問 71.58–71.70 [L5198]; 柳 附錄一 甲子 [L6492–6530]

| Step | 客 / 主 | Climate | Illness | 田 | 杜 (organs: mechanism) |
|---|---|---|---|---|---|
| 初 | 太陽 / 厥陰 | 燥將去, 寒乃始, 蟄復藏, 水乃冰, 霜復降; 陽氣鬱 | 關節禁固, 腰脽痛; as heat rises, 中外瘡瘍 | 風寒 | 肝 腎: 寒凝, 陽氣鬱閉 |
| 二 | 厥陰 / 少陰 | 陽氣布, 風乃行, 春氣以正, 萬物應榮, 寒氣時至 | 淋, 目瞑目赤, 氣鬱於上而熱 | 風熱 | 心 肝: 風熱 |
| 三 | 少陰 / 少陽 | 天政布, 大火行, 庶類蕃鮮, 寒氣時至 | 氣厥心痛, 寒熱更作, 咳喘, 目赤 | 熱 | 三焦膽 心: 內熱熾盛 |
| 四 | 太陰 / 太陰 | 溽暑至, 大雨時行, 寒熱互至 | 寒熱, 嗌乾, 黃癉 (jaundice), 鼽衄, 飲發 | 濕熱 | 脾: 濕從熱化 |
| 五 | 少陽 / 陽明 | 畏火臨, 暑反至, 陽乃化, 萬物生長榮; 初冬尤暖 | 民乃康; 其病溫 (柳: hidden evil → 瘧 in spring) | 病溫 | 肺 三焦膽: 肺金不足, 肅降不利 |
| 終 | 陽明 / 太陽 | 燥令行, 餘火內格; 寒氣數舉, 霿霧翳 | 腫於上, 咳喘, 甚則血溢; 寒中 | 寒燥 | 腎 肺: 燥寒, 陽氣鬱閉 |

### 丑未 years (太陰司天, 太陽在泉) — 素問 71.45–71.57 [L4312]; 柳 附錄一 乙丑

| Step | 客 / 主 | Climate | Illness | 田 | 杜 (organs: mechanism) |
|---|---|---|---|---|---|
| 初 | 厥陰 / 厥陰 | 寒乃去, 春氣正, 風乃來, 萬物以榮; 風濕相薄, 雨乃後 | 血溢, 筋絡拘強, 關節不利, 身重筋痿 | 風 | 肝 脾: 肝風 + 土濕 |
| 二 | 少陰 / 少陰 | 大火正, 物承化; 濕蒸相薄, 雨乃時降 | **溫厲大行，遠近咸若** (widespread epidemic) | 熱 | 心 脾: 濕熱交蒸 |
| 三 | 太陰 / 少陽 | 天政布, 濕氣降, 地氣騰, 雨乃時降, 寒乃隨之 | 身重胕腫, 胸腹滿 | 寒濕 | 三焦膽 脾: 濕重於熱 |
| 四 | 少陽 / 太陰 | 畏火臨, 溽蒸化, 天氣否隔, 寒風曉暮, 白露陰布 | 腠理熱, 血暴溢, 瘧, 心腹滿熱, 臚脹, 胕腫 | 濕熱 | 脾 三焦膽: 熱重於濕 |
| 五 | 陽明 / 陽明 | 慘令已行, 寒露下, 霜乃早降, 草木黃落 | 皮腠; "君子周密" | 涼燥 | 肺: 涼燥, 肅降太過 |
| 終 | 太陽 / 太陽 | 寒大舉, 濕大化, 霜乃積, 水堅冰, 陽光不治 | 關節禁固, 腰脽痛 | 寒 | 腎: 寒凝經脈 |

### 寅申 years (少陽司天, 厥陰在泉) — 素問 71.32–71.44 [L3394]; 柳 附錄一 丙寅

| Step | 客 / 主 | Climate | Illness | 田 | 杜 (organs: mechanism) |
|---|---|---|---|---|---|
| 初 | 少陰 / 厥陰 | 風勝乃搖, 寒乃去, 候乃大溫, 草木早榮; 寒來不殺 | **溫病乃起**: 氣怫於上, 血溢目赤, 咳逆頭痛, 血崩脅滿, 膚腠中瘡 | 溫病 | 肝 心: 火熱動風 |
| 二 | 太陰 / 少陰 | 火反鬱, 白埃四起, 雲趨雨府, 風不勝濕, 雨乃零 | 民乃康; 熱鬱於上, 咳逆嘔吐, 胸嗌不利, 頭痛身熱, 昏憒膿瘡 | 外濕鬱火 | 心 脾: 濕熱壅盛 |
| 三 | 少陽 / 少陽 | 天政布, 炎暑至 (柳: 草萎河乾, 大旱) | 熱中, 聾瞑, 血溢, 膿瘡, 咳嘔, 鼽衄, 喉痹, 目赤, **善暴死** | 火 | 三焦膽: 內熱熾盛 |
| 四 | 陽明 / 太陰 | 涼乃至, 炎暑間化, 白露降 | 民氣和平; 滿身重 | 清涼與濕熱 | 脾 肺: 濕從涼化 |
| 五 | 太陽 / 陽明 | 陽乃去, 寒乃來, 雨乃降, 剛木早凋 | 避寒邪, "君子周密" | 寒 | 肺 腎: 陽虛寒凝 |
| 終 | 厥陰 / 太陽 | 地氣正, 風乃至, 萬物反生, 霿霧以行 | 關閉不禁, 心痛, 陽氣不藏而咳 | 風寒 | 腎 肝: 風木偏勝, 腎陽不固 |

### 卯酉 years (陽明司天, 少陰在泉) — 素問 71.19–71.31 [L2746]; 柳 附錄一 丁卯

| Step | 客 / 主 | Climate | Illness | 田 | 杜 (organs: mechanism) |
|---|---|---|---|---|---|
| 初 | 太陰 / 厥陰 (主克客, 不相得) | 陰始凝, 氣始肅, 水乃冰, 寒雨化 | 中熱脹, 面目浮腫, 善眠, 鼽衄, 嚏欠, 嘔, 小便黃赤, 甚則淋 | 風濕化熱 | 肝 脾: 風濕相搏 |
| 二 | 少陽 / 少陰 ("臣居君位", 逆) | 陽乃布, 民乃舒, 物乃生榮 | **厲大至，民善暴死** (epidemic, sudden deaths) | 火 | 心 三焦膽: 火熱熾盛 |
| 三 | 陽明 / 少陽 (主克客) | 天政布, 涼乃行, 燥熱交合, 燥極而澤 | 寒熱 (柳: 瘧痢, 心煩不食) | 燥熱 | 三焦膽 肺: 內熱外寒 |
| 四 | 太陽 / 太陰 | 寒雨降 | 暴仆, 振慄譫妄, 少氣, 嗌乾引飲, 心痛, 癰腫瘡瘍, 瘧寒, 骨痿, 血便 | 寒濕 | 腎 脾 心: 脾濕, 心腎不交 |
| 五 | 厥陰 / 陽明 | 春令反行, 草乃生榮 | 民氣和 | 風燥 | 肺 肝: 左升太過, 右降不及 |
| 終 | 少陰 / 太陽 | 陽氣布, 候反溫, 蟄蟲來見, 流水不冰 | 民乃康平; 其病溫 (柳: hidden damp toxin → epidemic in late spring) | 病溫 | 腎 心: 腎陽不足, 心火燔熱 |

陳遠國 (pp.178–183) on 2017 丁酉: he observed **no** epidemic in the 二之氣 despite the text, because that year's 中運 and
司天 metal dominated; he did see sudden cardiac deaths in the 四之氣. Use the classic's line as the tendency and say the
weight depends on the other layers.

### 辰戌 years (太陽司天, 太陰在泉) — 素問 71.6–71.18 [L1852]; 柳 附錄一 戊辰

| Step | 客 / 主 | Climate | Illness | 田 | 杜 (organs: mechanism) |
|---|---|---|---|---|---|
| 初 | 少陽 / 厥陰 | 地氣遷, 氣乃大溫, 草乃早榮 | **民乃厲, 溫病乃作**: 身熱頭痛嘔吐, 肌腠瘡瘍 | 風火 | 肝 三焦膽: 風火相搏 |
| 二 | 陽明 / 少陰 (主克客) | 大涼反至, 草乃遇寒, 火氣遂抑 | 氣鬱中滿; 寒乃始 | 外寒熱中 | 心 肺: 熱為涼鬱 |
| 三 | 太陽 / 少陽 | 天政布, 寒氣行, 雨乃降 | 寒, 反熱中, 癰疽注下, 心熱瞀悶; **不治者死** | 外寒熱中 | 三焦膽 腎: 熱為寒鬱 |
| 四 | 厥陰 / 太陰 | 風濕交爭, 風化為雨, 乃長乃化乃成 | 大熱少氣, 肌肉萎, 足痿, 注下赤白 | 風濕化熱 | 脾 肝: 肝失疏泄, 脾濕 |
| 五 | 少陰 / 陽明 | 陽復化, 草乃長化成 | 民乃舒 | 熱 | 肺 心: 涼燥為火熱所抑 |
| 終 | 太陰 / 太陽 (主克客) | 地氣正, 濕令行, 陰凝太虛, 埃昏郊野, 寒風以至 | 民乃慘淒; **反者孕乃死** (the classic's line on pregnancy loss) | 寒濕 | 腎 脾: 脾腎寒濕大行 |

### 巳亥 years (厥陰司天, 少陽在泉) — 素問 71.71–71.83 [L5957]; 柳 附錄一 己巳

| Step | 客 / 主 | Climate | Illness | 田 | 杜 (organs: mechanism) |
|---|---|---|---|---|---|
| 初 | 陽明 / 厥陰 | 寒始肅, 殺氣方至 | 寒於右之下 (柳: right flank, 脾虛胃壅) | 燥風 | 肝 肺: 金乘木, 木鬱土壅 |
| 二 | 太陽 / 少陰 | 寒不去, 華雪水冰, 霜乃降, 名草上焦, 寒雨數至 | 熱於中 | 寒熱 | 心 腎: 寒邪凝滯 |
| 三 | 厥陰 / 少陽 | 天政布, 風乃時舉 | 泣出, 耳鳴, 掉眩 | 風火 | 三焦膽 肝: 肝風, 內熱 |
| 四 | 少陰 / 太陰 | 溽暑濕熱相薄 | 黃癉, 胕腫 | 濕熱 | 脾 心: 濕熱交蒸 |
| 五 | 太陰 / 陽明 | 燥濕更勝, 沉陰乃布, 寒氣及體, 風雨乃行 | (柳: 肺受風, 脾受濕, 瘧) | 燥濕 | 肺 脾: 燥濕更勝 |
| 終 | 少陽 / 太陽 (主克客) | 畏火司令, 陽乃大化, 蟄蟲出見, 流水不冰, 草乃生 | 人乃舒; **其病溫厲** | 病溫 | 腎 三焦膽: 腎陽虛浮, 閉藏無力 |

**Where the classic itself names danger**: 丑未 二之氣 (溫厲大行), 卯酉 二之氣 (厲大至，民善暴死), 寅申 三之氣 (善暴死),
辰戌 初之氣 (溫病) and 三之氣 (不治者死), 巳亥 終之氣 (溫厲), 寅申 初之氣 (溫病), 子午/卯酉 五–終 (病溫). Warm winters
(a fire 客 on the 太陽 host) are repeatedly linked to spring epidemics (`epidemics-and-regions.md` §1).

## 3. 客勝 / 主勝 symptoms (素問 74.74; 田 表2 [L605–618]; 柳 第30講 [L5808–5906])

The first half of the year belongs to the 司天, the second to the 在泉. When the guests dominate (客勝, 從) or the host
dominates (主勝, 逆), the classic gives:

| 政 | 司天 half: 客勝 | 司天 half: 主勝 | 在泉 half: 客勝 | 在泉 half: 主勝 |
|---|---|---|---|---|
| 厥陰 (巳亥 / 寅申 在泉) | 耳鳴掉眩, 甚則咳 | 胸脅痛, 舌難以言 | 大關節不利, 痙強拘瘛 | 筋骨繇併, 腰腹時痛 |
| 少陰 (子午 / 卯酉 在泉) | 鼽嚏, 頸項強, 肩背瞀熱, 頭痛少氣, 發熱, 耳聾目瞑, 甚則胕腫血溢, 瘡瘍咳喘 | 心熱煩躁, 甚則脅痛支滿 | 腰痛, 尻股膝髀腨䯒足病, 瞀熱以酸, 胕腫不能久立, 溲便變 | 厥氣上行, 心痛發熱, 鬲中, 眾痹, 魄汗不藏, 四逆 |
| 太陰 (丑未 / 辰戌 在泉) | 首面胕腫, 呼吸氣喘 | 胸腹滿, 食已而瞀 | 足痿下重, 便溲不時, 濡瀉, 腫, 隱曲之疾 | 寒氣逆滿, 食飲不下, 甚則為疝 |
| 少陽 (寅申 / 巳亥 在泉) | 丹胗外發, 丹熛瘡瘍, 嘔逆喉痹, 頭痛嗌腫, 耳聾血溢, 瘛瘲 | 胸滿, 咳, 仰息, 甚而有血, 手熱 | 腰腹痛而反惡寒, 甚則下白溺白 | 熱反上行而客於心, 心痛發熱, 格中而嘔 |
| 陽明 (卯酉 / 子午 在泉) | 清復內餘: 咳衄, 嗌塞, 心鬲中熱; **咳不止而白血出者死** | (same line) | 清氣動下, 少腹堅滿, 數便瀉 | 腰重腹痛, 少腹生寒, 鶩溏, 寒厥於腸, 上衝胸中, 甚則喘不能久立 |
| 太陽 (辰戌 / 丑未 在泉) | 胸中不利, 出清涕, 感寒則咳 | 喉嗌中鳴 | 寒復內餘: 腰尻痛, 屈伸不利, 股脛足膝中痛 | (same) |

陸懋修 (病釋 卷五 [L580–684]) and, after him, 柳 (第30講) assign each symptom to a particular step (e.g. in 少陰司天 years the 初之氣 客 太陽 gives the neck and
shoulder stiffness, the 二之氣 客 厥陰 the headache and deafness, the 三之氣 the heat and bleeding); 陽明司天 and 太陽在泉 have
"無勝無復" (陸 [L658–660, L682–684]). "客主之氣有勝無復" (陸 [L578]; 論奧 [L364–365]).

## 4. Treating a step: 主勝 / 客勝 and the 正味 (素問 74.76–74.78, 74.114)

- **General**: 高者抑之，下者舉之，有餘折之，不足補之，佐以所利，和以所宜；必安其主客，適其寒溫；**同者逆之，異者從之**.
- **Host positions** (主氣 too strong): 木位 瀉酸 補辛; 火位 瀉甘 補鹹; 土位 瀉苦 補甘; 金位 瀉辛 補酸; 水位 瀉鹹 補苦.
- **Guest qi** (客氣 too strong): 厥陰 辛補 酸瀉 甘緩; 少陰 鹹補 甘瀉 鹹收; 太陰 甘補 苦瀉 甘緩; 少陽 鹹補 甘瀉 鹹耎; 陽明
  酸補 辛瀉 苦泄; 太陽 苦補 鹹瀉 苦堅 辛潤 ("開發腠理，致津液，通氣也").
- **Order for each year's 主歲**: 少陽 先甘後鹹; 陽明 先辛後酸; 太陽 先鹹後苦; 厥陰 先酸後辛; 少陰 先甘後鹹; 太陰 先苦後甘
  ("佐以所利，資以所生，是謂得氣").
- **三因 formulas by step**: each 司天方 has per-step additions (陳無擇 himself, 三因 卷五 [L864–894]: e.g. 正陽湯 初之氣 + 杏仁
  升麻, 備化湯 二之氣 去附子 + 天麻 防風); full lists with the printed weights in `remedies.md` §3.2. 柳 (第30講) reads "高者抑之…" as the origin of judging 虛實 by cold and heat.

## 5. Other seasonal layers

- **主運** five seasons (木 from 大寒, 火 from 春分+13 d, 土 芒種+10 d, 金 處暑+7 d, 水 立冬+4 d; 圖翼, 金鑑, 柳; 論奧 counts the
  same points from 小滿 +25, 大暑 +37, 秋分 +49; `fundamentals.md` §4, §6.1).
  柳 第8講 [L718]: "氣與時令相合雖病亦輕，不相合其病必重". His seasonal notes [L740–940]: spring — neck points, prone to
  鼽衄; summer — chest pain (極泉, 巨闕); late summer — 洞泄寒中 (脾俞); autumn — 風瘧, shoulder (肺俞, 肩髃); winter —
  痹厥 (腎俞, 腰陽關, 命門).
- **陳遠國's 四季五運** (pp.41–43): seasons start at the 四立 (立春 …), 土 in the 未 month or the last 18 days of each
  season; he uses this instead of the five equal 主運 steps.
- **有餘 / 不足 of each step's qi** (柳 第9講 [L950–1012], from 素問 四時刺逆從論): e.g. 厥陰 有餘 → 陰痹, 不足 → 熱痹;
  少陰 有餘 → 皮痹 癮疹, 不足 → 肺痹; 少陽 有餘 → 筋痹 脅滿, 不足 → 肝痹; 太陰 有餘 → 肉痹 寒中, 不足 → 脾痹; 陽明
  有餘 → 脈痹 身熱, 不足 → 心痹; 太陽 有餘 → 骨痹 身重, 不足 → 腎痹.
- **四時調神** (柳 第7講 [L610–712]): spring 夜臥早起, 廣步於庭; summer 夜臥早起, 無厭於日; autumn 早臥早起, 與雞俱興;
  winter 早臥晚起, 必待日光, 去寒就溫. Going against spring harms the liver and brings 寒變 in summer, and so on; "從陰陽
  則生，逆之則死". More in `remedies.md` §7.
- **The 72 候 as the arrival check** (圖翼 卷一 二十四氣七十二候 [L63–99]): to judge 至而至 / 未至而至 compare the season with its
  候 — e.g. 立春 東風解凍, 蟄蟲始振, 魚陟負冰 … 大寒 雞乳, 徵鳥厲疾, 水澤腹堅. Day length (圖翼 [L37–61]): 冬至 day 41 刻 / night 59;
  equinoxes 50 / 50; 夏至 59 / 41. 張景岳 rejects the twelve-pipe ash test of the qi as "不經之談" (類經附翼 候氣辨疑 [L2880]).
- **Lag and timing**: 至而不至 / 未至而至 (素問 68.6, 74.92) — a step's weather can come early (太過 years) or late
  (不及). 陳遠國 (p.95): in 不及 years the 勝 shows in the 運's own season and the 復 in the following one (土 and 水 復
  at no fixed time).

## 6. Reading a step

1. Find the step (`current.qiStep` with `--date`, or the date windows in `keQi[]`).
2. Read the window in §2 for the year's branch; check `keQi[].relation` (相得 / 不相得, 順 / 逆) — 不相得 and 逆 steps are
   harder (素問 67.8, 68.30). 客 overcoming 主 counts as 相得 ("客勝從"; 柳, 任應秋 p.54–55); 主 overcoming 客 (e.g. every 卯酉 初氣 and
   三氣) is the 不相得 case.
3. Add the 運 (the year's 歲運 and, if used, the 客運 step) and any 勝復 / 鬱發 expected that season
   (`transformations.md`).
   任應秋's 1981 reading (p.70–71, summarised in `year-forecasts.md` §4) is a model: per step, the 客 / 主 relation, the half-year's
   司天 or 在泉 and the 運, then who is vulnerable and the treatment direction (e.g. two fires in the 二之氣 → avoid 辛溫 for 陰虛火旺).
4. Give the window as dates ("from about 21 May to 22 July"), the expected weather, who is vulnerable, and practical
   care (`remedies.md` §6–7), as results (GUIDE §6).

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| 素問 | 《黃帝內經素問》: 67.8, 67.28; 68.6, 68.30; 71.6–71.83 (six steps of each 政); 74.70–74.78, 74.92, 74.114 | `~/Documents/projects/ChronoAcupuncture/referenceBooks/黃帝內經素問-II.md`, `黃帝內經素問-III.md` |
| 柳 | 柳少逸《五運六氣三十二講》: 第7–9講 [L604–1012], 第30講 [L5774–5962], 附錄一 step templates [L6492–6830] | `~/Documents/projects/books/五运六气三十二讲 by 柳少逸.md` |
| 田 | 田合祿《五運六氣臨床應用大觀》: 上編 二 主氣證候 [L498–510], 表1 客主加臨發病 [L594–603], 表2 客主相勝 [L605–618], 六(二) [L820] | `~/Documents/projects/books/513363437-五運六氣臨床應用大觀-田合祿.pdf_by_PaddleOCR-VL-1.5.md` |
| 陳遠國 | 陳遠國《五運六氣：中醫運氣理論與運用》: pp.41–43, 95, 178–183 | `~/Documents/projects/WuYunLiuQi_expo/new_books/896660187-五运六气.pdf` |
| 論奧 | 劉溫舒《素問入式運氣論奧》: 卷上 論四時氣候 [L105–116], 第七–八 [L345–408], [L364–365] | `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/素問入式運氣論奧 (kanripo 四庫本).txt` |
| 汪機 | 汪機《運氣易覽》: 卷三 三十八 [L615–621] | `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/運氣易覽.txt` |
| 圖翼 | 張景岳《類經圖翼》: 卷一 [L37–99]; 類經附翼 [L2880] | `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/類經圖翼.txt` |
| 任應秋 | 任應秋《运气学说六讲》 (微信读书 capture, cited by PDF page): 客主加臨 p.52–55; 1981 example p.70–71; 附 六十年運氣交司表 p.74–104 | `~/Desktop/newBooks/运气学说六讲.pdf` |
| 三因 | 陳無擇《三因極一病證方論》: 卷五 六氣時行民病證治 [L864–894] | `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/三因極一病證方論.txt` |
| 陸 病釋 | 陸懋修《內經運氣病釋》: 卷五 [L578–684] | `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/內經運氣病釋.txt` |
| 杜武勛 | 杜武勛《五運六氣體質辨識及選方用藥指導：五臟生克制化辨證模式（體質篇）》 (2018; 微信读书 capture, cited by PDF page): 第三章 第二節 三 客主加臨主病, 表3-27–3-32 p.107–116 | `~/Desktop/newBooks/五运六气体质辨识及选方用药指导 五脏生克制化辨证模式（体质篇）.pdf` (text `.cache/text-cn/wuyun/五运六气体质辨识及选方用药指导 五脏生克制化辨证模式（体质篇）.md.txt`) |
