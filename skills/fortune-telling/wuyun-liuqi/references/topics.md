# Topic playbooks

Use this file to turn a user's question into the right 五運六氣 reading. Each playbook says what to compute, what to read
and what to tell the user. Presentation follows `../../SKILL.md` "Presenting the answer": give the results and the
practical points, not the derivation; name a book or method only when asked how, or when sources contradict. Every reply
ends with the reference-only reminder; health topics add "consult a doctor"; any remedy carries the safety framing of
`remedies.md`.

Contents: §1 health (personal) · §2 health (everyone, this year) · §3 climate and weather · §4 epidemics · §5
agriculture, gardening, livestock, herbs · §6 world events · §7 travel, relocation and timing by season · §8 a newborn,
conception, family · §9 history and long-range questions · §10 report template · §11 stance.

## 1. Health: "how will this year / season be for me?"

1. Birth data: date, time if known, place; run `cn wuyun --date <birth> [--time] --tz <zone>`.
2. Constitution by the four methods (`constitution.md` §3–6; 杜武勛's year-pair table, §6, reads from the birth year alone); note
   where they agree on weak and strong organs.
3. Current year: `cn wuyun --year <Y>` (or `--date today`) → the steps that double an excess or hit a weak organ
   (`constitution.md` §7).
4. Tell: the two or three body areas to look after, the windows (dates) that need care and the easier ones, and the
   care that suits them (diet, warmth or cooling, rest, emotions; `remedies.md` §5–6). If the user wants the
   tradition's formulas, give them with the safety framing.
5. Illness already present: say that 運氣 readings are background and present symptoms and a doctor come first (陳斌 and
   田 both put present signs first; 杜武勛 would treat the birth-year key regardless — report as his, `constitution.md` §9).
Lifespan or death-timing questions: report what the books say (e.g. the organ death seasons, 陳遠國's danger windows for
1983-born people, the "73, 84" saying) at the books' confidence, with the see-a-doctor reminder (reading policy).

## 2. Health for everyone this year

`year-forecasts.md` §4 steps 1–7; then name: the organ systems under pressure, the climate of each half, the steps the
classic marks for 溫 / 厲 / 暴死, who is most vulnerable (older people, people with that organ weakness), and general
prevention (歲穀, 遠寒遠熱, keep warm in the cold-turning steps, avoid out-of-season wind). Keep it as tendencies.

## 3. Climate and weather

- **Year**: dominant tendency from the 歲運 (e.g. 太過 土 → wet, floods; 不及 金 → hot and dry first, then cold rain and hail)
  and the 政 (first half 司天, second half 在泉) (`year-forecasts.md` §2–3).
- **Season**: the step's climate (`seasonal-steps.md` §2), then the 勝 / 復 or 鬱發 expected in it (`transformations.md`
  §1–2).
- **Place**: adjust for latitude, altitude and terrain (`epidemics-and-regions.md` §3–4); say the classical calendar
  describes the Yellow River plain.
- **"Is this odd weather a sign?"**: compare with the forewarnings and the 升降 / 遷正 / 退位 climates
  (`transformations.md` §2, §4–5; `year-forecasts.md` §6).
- The books' claims of success (柳's station checks, 陳遠國's fog and El Niño analyses) can be mentioned when asked how
  reliable this is, together with their own caveats (`year-forecasts.md` §7).

## 4. Epidemics

`epidemics-and-regions.md` §5 (public-health outlook). Look at the year and the three years before it. Name the windows
and the type (warm-type, cold-type, dry-type in the books' terms, said plainly: "a warm-season fever epidemic"), the
organs involved and prevention. For a past outbreak ("what did 運氣 say about SARS / COVID-19?"): compute the year,
read it, and give the library's analyses where they exist (SARS 2003: three authors who disagree). For events after the
books (e.g. 2019–2022), compute and read by the same rules and say that no library book analyses them. Public-health
guidance comes first.

## 5. Agriculture, gardening, livestock, herbs

- **Crops**: which grains, fruits and animals thrive or fail in the year (`year-forecasts.md` §2.3, §3.1); the 歲穀;
  "有餘宜高，不及宜下；有餘宜晚，不及宜早" (sow higher and later in an excess year, lower and earlier in a deficient one).
- **Pests and animals**: 胎孕不育 by 司天 / 在泉 (`year-forecasts.md` §3.1); 陳斌's poultry advice for fire years
  (`epidemics-and-regions.md` §1.1); 田's bird-flu reading.
- **Weather risks**: floods (土太過, 土鬱), drought (火太過, 少陽 三之氣), hail (水 復, 太陽 with 火運), frost (金 勝).
- **Herbs**: 司歲備物 — buy and store the herbs whose nature matches the year (`remedies.md` §1).
- **Production** (陳斌 第十一章): in cold-damp years avoid crops like watermelon and expect demand for rain gear; prepare
  for floods in water years and for epidemics in fire years.

## 6. World events

The books connect 運氣 only to **weather, natural disasters, harvests and epidemics** (and the El Niño claim of 陳遠國).
No book in the library forecasts politics, wars, markets or leaders from 運氣 (田 explicitly gives none; `year-forecasts.md`
§5–6). For a "world in year X" question: give the climate, disaster, harvest and epidemic outlook, and say that the
tradition does not speak to political or economic events; for those, offer the other methods (Western mundane astrology,
奇門 year boards) per `../../SKILL.md`.

## 7. Travel, relocation and timing by season

- **Moving to a different climate** (素問 70.10, 70.14): going to cold places brings bloating, to hot places sores; the
  north-west suits dispersing and cooling, the south-east gathering and warming. Altitude: higher = colder and "longer
  life", lower = warmer (素問 70.12, 70.18).
- **Constitution and place** (陳斌 第十一章): hot types may do better in the north or west, cold-damp types in the south or
  east (`constitution.md` §4).
- **When to travel or move**: prefer steps that are 相得 / 順 and that do not double the person's excess or hit their weak
  organ; avoid steps the classic marks for epidemics when going to crowded places; for the 災宮 direction of a 不及 year,
  note that the classic expects that region to suffer more (`fundamentals.md` §10).
- **Daily timing**: for an exact day, combine with 擇日 / 奇門 / best-time (`../../shared/best-time.md`); 五運六氣 gives the
  season-level background only.

## 8. A newborn, conception, family

- **Newborn**: compute the birth structure (`constitution.md` §2–6) and give the likely strong and weak systems and the
  care each season. Keep to tendencies; no fear language.
- **Conception or pregnancy timing**: report 陳遠國's and 汪德云's (via 田) views on gestation years and the mother's weak
  organ, and 陳斌's on complementary constitutions (`constitution.md` §8), as their views; pregnancy planning belongs with
  a physician. The skill does not choose birth or caesarean dates.
- **Family members**: the reading of another person's health needs their consent (reading policy).

## 9. History and long-range questions

- **A range of years**: `cn wuyun --from-year A --to-year B`; group by year type, 太過 / 不及 element and 政; note the
  epidemic candidates and their three-year lags (`year-forecasts.md` §5; `transformations.md` §6).
- **Same-cycle analogues**: years with the same 干支 share the classical description (60 years apart); 田 compares
  2002 壬午 with 1912 壬子 and 1916 丙辰, and lists the 癸未 years 1163–1943 (`epidemics-and-regions.md` §2).
- **Longer cycles**: only qualitative remarks in the books (陸九芝's 4,620 years, sunspots; `year-forecasts.md` §5).

## 10. Report template (adapt to the question)

1. The inputs echoed briefly: the year (and its 干支) or the birth date and time used; the start-of-year convention when
   the date is near 大寒 / 立春.
2. The headline: the year's (or person's) main tendency in one or two sentences.
3. Season by season: dated windows with what to expect and what to do.
4. Who / what is most affected (body areas, regions, crops).
5. Practical care; remedies only if asked or clearly wanted, with the safety framing.
6. Contradictions between authors, if they change the answer ("田合祿 reads your birth year as …, while 陳遠國's method
   points to …").
7. Reminder: for reference only; health → consult a doctor; for any herb, formula or acupuncture → a licensed
   practitioner.

## 11. Stance

- Results, not technique (SKILL.md). The vocabulary (司天, 客氣, 太過 …) stays internal unless the user asks how.
- Keep the books' confidence: "the tradition expects", "tends to", "the classic warns"; the classics' fatal-sign lines are
  reported as the classic's words when relevant, never as a diagnosis.
- No fear-based selling; no advice to delay or replace treatment; crisis referral first if someone is at risk.
- 柳's caveat applies to every answer: "因病以測歲氣，非執歲氣以求病" — 運氣 frames the season; it does not override what is
  actually happening in the weather or in the body.
- The classics say the same: treating everyone alike because of the year ("瀉肝補脾" in a 太角 year) is "非通論" and those
  who die of it "醫殺之耳" (論奧 論治法 [L1246–1252]); 運氣 illness "隨人臟氣虛實" (三因 卷五 [L806]); do not drop 運氣 when a year
  does not fit — learn 常 and 變 and treat what is present (金鑑 運氣當審常變歌 [L140–141]); "豈必拘泥乎運氣哉" (陸 病釋 自序 [L14]).

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| 素問 | 《黃帝內經素問》: 70.10–70.18 | `~/Documents/projects/ChronoAcupuncture/referenceBooks/黃帝內經素問-II.md` |
| 柳 | 柳少逸《五運六氣三十二講》: 第1講 [L166] | `~/Documents/projects/books/五运六气三十二讲 by 柳少逸.md` |
| 田 | 田合祿《五運六氣臨床應用大觀》: 下編, 附1–2 | `~/Documents/projects/books/513363437-五運六氣臨床應用大觀-田合祿.pdf_by_PaddleOCR-VL-1.5.md` |
| 陳斌 | 陳斌《五運六氣：中醫精準診療解密》: 第十一章 [L2168–2216] | `~/Documents/projects/books/五运六气 - 中医精准诊疗解密 by 陈斌.pdf_by_PaddleOCR-VL-1.5.md` |
| 陳遠國 | 陳遠國《五運六氣：中醫運氣理論與運用》: pp.184–206 | `~/Documents/projects/WuYunLiuQi_expo/new_books/896660187-五运六气.pdf` |
| 論奧, 三因, 金鑑, 陸 病釋 | 論奧 論治法 [L1246–1252]; 三因 卷五 [L806]; 金鑑 [L140–141]; 陸 病釋 自序 [L14] | `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/素問入式運氣論奧 (kanripo 四庫本).txt`, `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/三因極一病證方論.txt`, `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/醫宗金鑑·運氣要訣.txt`, `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/內經運氣病釋.txt` |
| 杜武勛 | 杜武勛《五運六氣體質辨識及選方用藥指導：五臟生克制化辨證模式（體質篇）》 (2018; 微信读书 capture): the 30 year-pair constitutions (第五章 p.124–363) and his rule to treat the birth-year key without signs (第四章 p.124) | `~/Desktop/newBooks/五运六气体质辨识及选方用药指导 五脏生克制化辨证模式（体质篇）.pdf` |
