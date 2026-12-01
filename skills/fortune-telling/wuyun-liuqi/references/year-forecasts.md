# Year forecasts: what each year of the 60 brings

Use this file to describe a year (or a run of years) for the world, a region or everyone's health: its climate
tendency, the phenomena the classics attach to it, the crops that thrive or fail, the diseases to expect, and how the
two halves of the year differ. A year reading is assembled from four pieces: the year's row in the 60-year table
(§1), its **歲運** (§2), its **司天 / 在泉** (§3), and its six steps (`seasonal-steps.md`). Abnormal developments (勝復,
鬱發, 升降失常, 疫) are in `transformations.md` and `epidemics-and-regions.md`; remedies in `remedies.md`.

Contents: §1 the 60-year table · §2 歲運: the ten 運 (太過 and 不及) · §3 the six 司天 / 在泉 政 · §4 building a year
reading · §5 ranges of years and long cycles · §6 omens and phenomena · §7 caveats · Sources.

Citation tags as in `fundamentals.md` (素問 chapter.paragraph; 柳 = 柳少逸, 田 = 田合祿, 陳遠國, 陳斌; 任應秋 = 《运气学说六讲》 by PDF page).

## 1. The 60-year table

Built from 素問 71.108–71.139 (上 / 中 / 下, 化 numbers, 災宮, 藥食宜), the year-type rules of `fundamentals.md` §7,
柳's 平氣 list (第13講; 附錄二), 柳's 升降 years (第25–26講) and the 三因司天方 names (陳言, given in 柳 第32講 and 附錄一,
田 上編 八; checked against 陳無擇 himself, 三因 卷五 — the only name difference is 黃耆茯神湯 for 黃芪). The 化 中 number
(the 運's own) follows 陸懋修's rule exactly in all 60 rows: 少羽 1, 少徵 2, 少角 3, 少商 4, 宮 5, 太羽 6, 太徵 7, 太角 8, 太商 9
(陸 運氣表 表三 [L29]). "Years" lists one year per cycle; a 運氣 year starts at 大寒 (about 20 January) of the year shown, so a date
in early January belongs to the previous row (`fundamentals.md` §6).

Reading the columns:
- **Type**: 天符 / 歲會 / 太乙天符 / 同天符 / 同歲會 (同化) and the 運–司天 relation 順化 / 天刑 / 小逆 / 不和 (異化). 任應秋's
  六十年運氣交司表 (p.74–104) gives the same 同化 labels in every year, adds **類歲會** to 壬寅, 庚申, 癸巳 and 辛亥 (`fundamentals.md`
  §7), marks no 平氣 year, and does not use the four 異化 names (he rejects them, 敘例 p.7). Its 中運, 司天, 在泉, 間氣, 主客運, 客氣
  and hand-over hours for all 60 years agree with the engine under its default `--keyun-taishao alternate` plus `--yun-hour group --qi-steps ke-day`.
- **平氣 (柳)**: 柳少逸's list; other schools differ (`fundamentals.md` §8).
- **化**: 素問 71's numbers for 上 / 中 / 下 (成數 = strong, 生數 = weaker); a 不及 year's 勝復 qi ("邪氣化日") are not shown.
- **災宮**: only 不及 years; 一 north, 三 east, 五 centre, 七 west, 九 south (`fundamentals.md` §10).
- **藥食宜**: the flavours/natures the classic prescribes for the 司天 / 運 / 在泉 qi of that year (素問 71.109 ff.).
- **升降 (柳)**: years where the 中運 itself can block the rising (升不前) or descending (降不下) 間氣
  (`transformations.md` §4).

| # | 年 | Years (CE) | 上 司天 · 中 運 · 下 在泉 | Type | 平氣 (柳) | 化 (素問71) | 災宮 | 藥食宜 上/中/下 | 升降 (柳) | 運方 + 司天方 (三因) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 甲子 | 1924·1984·2044 | 少陰火 · 太宮土 · 陽明金 | 順化 |  | 熱2 雨5 燥4 | — | 鹹寒/苦熱/酸熱 | 降不下 | 附子山茱萸湯 + 正陽湯 |
| 2 | 乙丑 | 1925·1985·2045 | 太陰土 · 少商金 · 太陽水 | 順化 |  | 濕5 清4 寒6 | 七 | 苦熱/酸和/甘熱 | 降不下 | 紫菀湯 + 備化湯 |
| 3 | 丙寅 | 1926·1986·2046 | 少陽火 · 太羽水 · 厥陰木 | 不和 |  | 火2 寒6 風3 | — | 鹹寒/鹹溫/辛溫 | 降不下 | 川連茯苓湯 + 升明湯 |
| 4 | 丁卯 | 1927·1987·2047 | 陽明金 · 少角木 · 少陰火 | 歲會 天刑 |  | 燥9 風3 熱7 | 三 | 苦小溫/辛和/鹹寒 | 降不下 | 蓯蓉牛膝湯 + 審平湯 |
| 5 | 戊辰 | 1928·1988·2048 | 太陽水 · 太徵火 · 太陰土 | 天刑 | 平 | 寒6 熱7 濕5 | — | 苦溫/甘和/甘溫 |  | 麥門冬湯 + 靜順湯 |
| 6 | 己巳 | 1929·1989·2049 | 厥陰木 · 少宮土 · 少陽火 | 天刑 |  | 風3 濕5 火7 | 五 | 辛涼/甘和/鹹寒 |  | 白朮厚朴湯 + 敷和湯 |
| 7 | 庚午 | 1930·1990·2050 | 少陰火 · 太商金 · 陽明金 | 同天符 天刑 | 平 | 熱7 清9 燥9 | — | 鹹寒/辛溫/酸溫 |  | 牛膝木瓜湯 + 正陽湯 |
| 8 | 辛未 | 1931·1991·2051 | 太陰土 · 少羽水 · 太陽水 | 同歲會 天刑 |  | 雨5 寒1 | 一 | 苦熱/苦和/苦熱 | 升不前 | 五味子湯 + 備化湯 |
| 9 | 壬申 | 1932·1992·2052 | 少陽火 · 太角木 · 厥陰木 | 同天符 小逆 |  | 火2 風8 | — | 鹹寒/酸和/辛涼 |  | 苓朮湯 + 升明湯 |
| 10 | 癸酉 | 1933·1993·2053 | 陽明金 · 少徵火 · 少陰火 | 同歲會 不和 |  | 燥9 熱2 | 九 | 苦小溫/鹹溫/鹹寒 |  | 黃芪茯神湯 + 審平湯 |
| 11 | 甲戌 | 1934·1994·2054 | 太陽水 · 太宮土 · 太陰土 | 歲會 同天符 不和 |  | 寒6 濕5 | — | 苦熱/苦溫/苦溫 |  | 附子山茱萸湯 + 靜順湯 |
| 12 | 乙亥 | 1935·1995·2055 | 厥陰木 · 少商金 · 少陽火 | 不和 |  | 風8 清4 火2 | 七 | 辛涼/酸和/鹹寒 |  | 紫菀湯 + 敷和湯 |
| 13 | 丙子 | 1936·1996·2056 | 少陰火 · 太羽水 · 陽明金 | 歲會 不和 |  | 熱2 寒6 清4 | — | 鹹寒/鹹熱/酸溫 |  | 川連茯苓湯 + 正陽湯 |
| 14 | 丁丑 | 1937·1997·2057 | 太陰土 · 少角木 · 太陽水 | 不和 |  | 雨5 風3 寒1 | 三 | 苦溫/辛溫/甘熱 |  | 蓯蓉牛膝湯 + 備化湯 |
| 15 | 戊寅 | 1938·1998·2058 | 少陽火 · 太徵火 · 厥陰木 | 天符 |  | 火7 風3 | — | 鹹寒/甘和/辛涼 | 升不前 | 麥門冬湯 + 升明湯 |
| 16 | 己卯 | 1939·1999·2059 | 陽明金 · 少宮土 · 少陰火 | 小逆 |  | 清9 雨5 熱7 | 五 | 苦小溫/甘和/鹹寒 | 升不前 | 白朮厚朴湯 + 審平湯 |
| 17 | 庚辰 | 1940·2000·2060 | 太陽水 · 太商金 · 太陰土 | 小逆 |  | 寒1 清9 雨5 | — | 苦熱/辛溫/甘熱 | 升不前 | 牛膝木瓜湯 + 靜順湯 |
| 18 | 辛巳 | 1941·2001·2061 | 厥陰木 · 少羽水 · 少陽火 | 小逆 |  | 風3 寒1 火7 | 一 | 辛涼/苦和/鹹寒 | 升不前 | 五味子湯 + 敷和湯 |
| 19 | 壬午 | 1942·2002·2062 | 少陰火 · 太角木 · 陽明金 | 小逆 |  | 熱2 風8 清4 | — | 鹹寒/酸涼/酸溫 | 升不前 | 苓朮湯 + 正陽湯 |
| 20 | 癸未 | 1943·2003·2063 | 太陰土 · 少徵火 · 太陽水 | 小逆 |  | 雨5 火2 寒1 | 九 | 苦溫/鹹溫/甘熱 |  | 黃芪茯神湯 + 備化湯 |
| 21 | 甲申 | 1944·2004·2064 | 少陽火 · 太宮土 · 厥陰木 | 順化 |  | 火2 雨5 風8 | — | 鹹寒/鹹和/辛涼 |  | 附子山茱萸湯 + 升明湯 |
| 22 | 乙酉 | 1945·2005·2065 | 陽明金 · 少商金 · 少陰火 | 太乙天符 | 平 | 燥4 清4 熱2 | 七 | 苦小溫/苦和/鹹寒 |  | 紫菀湯 + 審平湯 |
| 23 | 丙戌 | 1946·2006·2066 | 太陽水 · 太羽水 · 太陰土 | 天符 |  | 寒6 雨5 | — | 苦熱/鹹溫/甘熱 | 降不下 | 川連茯苓湯 + 靜順湯 |
| 24 | 丁亥 | 1947·2007·2067 | 厥陰木 · 少角木 · 少陽火 | 天符 | 平 | 風3 火7 | 三 | 辛涼/辛和/鹹寒 |  | 蓯蓉牛膝湯 + 敷和湯 |
| 25 | 戊子 | 1948·2008·2068 | 少陰火 · 太徵火 · 陽明金 | 天符 |  | 熱7 清9 | — | 鹹寒/甘和/酸溫 |  | 麥門冬湯 + 正陽湯 |
| 26 | 己丑 | 1949·2009·2069 | 太陰土 · 少宮土 · 太陽水 | 太乙天符 | 平 | 雨5 寒1 | 五 | 苦熱/甘和/甘熱 |  | 白朮厚朴湯 + 備化湯 |
| 27 | 庚寅 | 1950·2010·2070 | 少陽火 · 太商金 · 厥陰木 | 天刑 | 平 | 火7 清9 風3 | — | 鹹寒/辛溫/辛涼 |  | 牛膝木瓜湯 + 升明湯 |
| 28 | 辛卯 | 1951·2011·2071 | 陽明金 · 少羽水 · 少陰火 | 順化 |  | 清9 寒1 熱7 | 一 | 苦小溫/苦和/鹹寒 |  | 五味子湯 + 審平湯 |
| 29 | 壬辰 | 1952·2012·2072 | 太陽水 · 太角木 · 太陰土 | 順化 |  | 寒6 風8 雨5 | — | 苦溫/酸和/甘溫 |  | 苓朮湯 + 靜順湯 |
| 30 | 癸巳 | 1953·2013·2073 | 厥陰木 · 少徵火 · 少陽火 | 同歲會 順化 | 平 | 風8 火2 | 九 | 辛涼/鹹和/鹹寒 | 降不下 | 黃芪茯神湯 + 敷和湯 |
| 31 | 甲午 | 1954·2014·2074 | 少陰火 · 太宮土 · 陽明金 | 順化 |  | 熱2 雨5 燥4 | — | 鹹寒/苦熱/酸熱 | 降不下 | 附子山茱萸湯 + 正陽湯 |
| 32 | 乙未 | 1955·2015·2075 | 太陰土 · 少商金 · 太陽水 | 順化 |  | 濕5 清4 寒6 | 七 | 苦熱/酸和/甘熱 | 降不下 | 紫菀湯 + 備化湯 |
| 33 | 丙申 | 1956·2016·2076 | 少陽火 · 太羽水 · 厥陰木 | 不和 |  | 火2 寒6 風3 | — | 鹹寒/鹹溫/辛溫 | 降不下 | 川連茯苓湯 + 升明湯 |
| 34 | 丁酉 | 1957·2017·2077 | 陽明金 · 少角木 · 少陰火 | 天刑 |  | 燥9 風3 熱7 | 三 | 苦小溫/辛和/鹹寒 | 降不下 | 蓯蓉牛膝湯 + 審平湯 |
| 35 | 戊戌 | 1958·2018·2078 | 太陽水 · 太徵火 · 太陰土 | 天刑 | 平 | 寒6 熱7 濕5 | — | 苦溫/甘和/甘溫 |  | 麥門冬湯 + 靜順湯 |
| 36 | 己亥 | 1959·2019·2079 | 厥陰木 · 少宮土 · 少陽火 | 天刑 |  | 風3 濕5 火7 | 五 | 辛涼/甘和/鹹寒 |  | 白朮厚朴湯 + 敷和湯 |
| 37 | 庚子 | 1960·2020·2080 | 少陰火 · 太商金 · 陽明金 | 同天符 天刑 | 平 | 熱7 清9 燥9 | — | 鹹寒/辛溫/酸溫 |  | 牛膝木瓜湯 + 正陽湯 |
| 38 | 辛丑 | 1961·2021·2081 | 太陰土 · 少羽水 · 太陽水 | 同歲會 天刑 |  | 雨5 寒1 | 一 | 苦熱/苦和/苦熱 | 升不前 | 五味子湯 + 備化湯 |
| 39 | 壬寅 | 1962·2022·2082 | 少陽火 · 太角木 · 厥陰木 | 同天符 小逆 |  | 火2 風8 | — | 鹹寒/酸和/辛涼 |  | 苓朮湯 + 升明湯 |
| 40 | 癸卯 | 1963·2023·2083 | 陽明金 · 少徵火 · 少陰火 | 同歲會 不和 |  | 燥9 熱2 | 九 | 苦小溫/鹹溫/鹹寒 |  | 黃芪茯神湯 + 審平湯 |
| 41 | 甲辰 | 1964·2024·2084 | 太陽水 · 太宮土 · 太陰土 | 歲會 同天符 不和 |  | 寒6 濕5 | — | 苦熱/苦溫/苦溫 |  | 附子山茱萸湯 + 靜順湯 |
| 42 | 乙巳 | 1965·2025·2085 | 厥陰木 · 少商金 · 少陽火 | 不和 |  | 風8 清4 火2 | 七 | 辛涼/酸和/鹹寒 |  | 紫菀湯 + 敷和湯 |
| 43 | 丙午 | 1966·2026·2086 | 少陰火 · 太羽水 · 陽明金 | 不和 |  | 熱2 寒6 清4 | — | 鹹寒/鹹熱/酸溫 |  | 川連茯苓湯 + 正陽湯 |
| 44 | 丁未 | 1967·2027·2087 | 太陰土 · 少角木 · 太陽水 | 不和 |  | 雨5 風3 寒1 | 三 | 苦溫/辛溫/甘熱 |  | 蓯蓉牛膝湯 + 備化湯 |
| 45 | 戊申 | 1968·2028·2088 | 少陽火 · 太徵火 · 厥陰木 | 天符 |  | 火7 風3 | — | 鹹寒/甘和/辛涼 | 升不前 | 麥門冬湯 + 升明湯 |
| 46 | 己酉 | 1969·2029·2089 | 陽明金 · 少宮土 · 少陰火 | 小逆 |  | 清9 雨5 熱7 | 五 | 苦小溫/甘和/鹹寒 | 升不前 | 白朮厚朴湯 + 審平湯 |
| 47 | 庚戌 | 1970·2030·2090 | 太陽水 · 太商金 · 太陰土 | 小逆 |  | 寒1 清9 雨5 | — | 苦熱/辛溫/甘熱 | 升不前 | 牛膝木瓜湯 + 靜順湯 |
| 48 | 辛亥 | 1971·2031·2091 | 厥陰木 · 少羽水 · 少陽火 | 小逆 | 平 | 風3 寒1 火7 | 一 | 辛涼/苦和/鹹寒 | 升不前 | 五味子湯 + 敷和湯 |
| 49 | 壬子 | 1972·2032·2092 | 少陰火 · 太角木 · 陽明金 | 小逆 |  | 熱2 風8 清4 | — | 鹹寒/酸涼/酸溫 | 升不前 | 苓朮湯 + 正陽湯 |
| 50 | 癸丑 | 1973·2033·2093 | 太陰土 · 少徵火 · 太陽水 | 小逆 |  | 雨5 火2 寒1 | 九 | 苦溫/鹹溫/甘熱 |  | 黃芪茯神湯 + 備化湯 |
| 51 | 甲寅 | 1974·2034·2094 | 少陽火 · 太宮土 · 厥陰木 | 順化 |  | 火2 雨5 風8 | — | 鹹寒/鹹和/辛涼 |  | 附子山茱萸湯 + 升明湯 |
| 52 | 乙卯 | 1975·2035·2095 | 陽明金 · 少商金 · 少陰火 | 天符 | 平 | 燥4 清4 熱2 | 七 | 苦小溫/苦和/鹹寒 |  | 紫菀湯 + 審平湯 |
| 53 | 丙辰 | 1976·2036·2096 | 太陽水 · 太羽水 · 太陰土 | 天符 |  | 寒6 雨5 | — | 苦熱/鹹溫/甘熱 | 降不下 | 川連茯苓湯 + 靜順湯 |
| 54 | 丁巳 | 1977·2037·2097 | 厥陰木 · 少角木 · 少陽火 | 天符 | 平 | 風3 火7 | 三 | 辛涼/辛和/鹹寒 |  | 蓯蓉牛膝湯 + 敷和湯 |
| 55 | 戊午 | 1978·2038·2098 | 少陰火 · 太徵火 · 陽明金 | 太乙天符 |  | 熱7 清9 | — | 鹹寒/甘和/酸溫 |  | 麥門冬湯 + 正陽湯 |
| 56 | 己未 | 1979·2039·2099 | 太陰土 · 少宮土 · 太陽水 | 太乙天符 | 平 | 雨5 寒1 | 五 | 苦熱/甘和/甘熱 |  | 白朮厚朴湯 + 備化湯 |
| 57 | 庚申 | 1980·2040·2100 | 少陽火 · 太商金 · 厥陰木 | 天刑 | 平 | 火7 清9 風3 | — | 鹹寒/辛溫/辛涼 |  | 牛膝木瓜湯 + 升明湯 |
| 58 | 辛酉 | 1981·2041·2101 | 陽明金 · 少羽水 · 少陰火 | 順化 |  | 清9 寒1 熱7 | 一 | 苦小溫/苦和/鹹寒 |  | 五味子湯 + 審平湯 |
| 59 | 壬戌 | 1982·2042·2102 | 太陽水 · 太角木 · 太陰土 | 順化 |  | 寒6 風8 雨5 | — | 苦溫/酸和/甘溫 |  | 苓朮湯 + 靜順湯 |
| 60 | 癸亥 | 1983·2043·2103 | 厥陰木 · 少徵火 · 少陽火 | 同歲會 順化 | 平 | 風8 火2 | 九 | 辛涼/鹹和/鹹寒 | 降不下 | 黃芪茯神湯 + 敷和湯 |

Patterns worth knowing (素問 71; 柳 附錄一): every 不及 year has 勝復 and a 災宮; 太過 years have only 正化. The six 太過
天刑 years (戊辰 戊戌 庚午 庚子 庚寅 庚申) are the ones 柳 calls 平氣 and "多無疫病", and his appendix gives no 疫刺 for
them. 太乙天符 years: 戊午 乙酉 己丑 己未.

## 2. 歲運: the ten 運

Each entry combines 素問 69 (氣交變: climate, diseases, planets, 復), 素問 70 (五常政: the 紀's character, crops,
animals) and 柳's summaries (第14–15講; 附錄一 templates). "Grain" is the crop the text names. Death signs are given in
the classic's words: "X 絕者死不治" means the pulse at point X (the overcome organ's pulse) vanishing is fatal.

- **六元正紀's per-year illness lines exist only for the 30 太過 years** (陸 病釋 卷三 [L365–394]): 壬子午 支滿; 戊子午 上熱
  血溢; 甲子午 中滿身重; 庚子午 下清; 丙子午 寒下; 壬寅申 掉眩 支脅 驚駭; 戊寅申 上熱鬱 血溢 血泄 心痛; 甲寅申 體重 胕腫 痞飲; 庚寅申
  肩背胸中; 丙寅申 寒 浮腫; 壬辰戌 眩掉目瞑; 戊辰戌 熱鬱; 甲辰戌 濕下重; 庚辰戌 燥 背瞀胸滿; 丙辰戌 大寒留於谿谷 (the 卯酉, 巳亥,
  丑未 years have no such line). 陸's heaviest years: 丙辰 丙戌, then 辛丑 辛未, 丁卯 丁酉, 戊子 午 寅 申 (病釋 [L72–147]).
- **One disease picture per weather** (金鑑 五運客運太過為病歌 [L117–125]): a 太過 stem and the 不及 stem producing the same
  weather share it — 壬 / 己 風 → spleen; 戊 / 乙 熱 → lungs; 甲 / 辛 濕 → kidneys; 庚 / 丁 燥 → liver; 丙 / 癸 寒 → heart; fatal
  signs 衝陽 (胃絕), 太淵, 太谿, 太衝, 神門 (locations [L143–147]). 金鑑's 五邪 labels [L72]: e.g. 木 太過 → 肝 正邪, 肺 微邪, 脾
  賊邪; 木 不及 → 腎 實邪, 心 虛邪, 肺 賊邪.
- **A 不及 year behaves as its conqueror's 太過** (論奧 附 五行勝復論; `transformations.md` §1): 少角 ≈ 太商, 少徵 ≈ 太羽,
  少宮 ≈ 太角, 少商 ≈ 太徵, 少羽 ≈ 太宮.

### 2.1 太過 years (yang stems; the 運's weather arrives early, "先天")

**壬 木太過 — 發生之紀** (素問 69.8, 70.8; 柳 第14講 [L1442–1500])
- Climate: 風氣流行; 生氣淳化, 萬物以榮; 雲物飛動, 草木不寧, in the extreme trees shake and fall; 變 振拉摧拔. Planet 歲星.
- Hit: **脾土受邪** → 飧泄 (diarrhoea with undigested food), 食減, 體重, 煩冤, 腸鳴, 腹支滿; severe: 忽忽善怒, 眩冒巔疾
  (dizziness, head disease); then 脅痛, 吐甚. **衝陽絕者死不治**.
- 復: 金 retaliates (收氣, 秋氣勁切, 肅殺, 草木凋零), "邪乃傷肝". 上徵 years (壬子 壬午 壬寅 壬申) "其氣逆，其病吐利".
- 五常政: 穀 麻 稻; 畜 雞 犬; 果 李 桃; 經 足厥陰 少陽; 病 怒.

**戊 火太過 — 赫曦之紀** (素問 69.8, 70.8; 柳 第14講 [L1514–1588])
- Climate: 炎暑流行; 火燔焫, 冰泉涸, 物焦槁 (worst when 上臨 少陰/少陽 = 戊子 戊午 戊寅 戊申). Planet 熒惑.
- Hit: **肺金受邪** → 瘧, 少氣, 咳喘, 血溢 血泄 注下, 嗌燥, 耳聾, 中熱, 肩背熱; severe: 胸中痛, 脅支滿, 膺背肩胛間痛,
  兩臂內痛, 身熱膚痛 (浸淫). With 上臨: 譫妄狂越, 咳喘息鳴, 下甚血溢泄不已. **太淵絕者死不治**.
- 復: 水 (雨水霜寒, 凝慘, 雨冰霜雹), "邪傷心". 上羽 years (戊辰 戊戌) become 平 ("上羽與正徵同") but "其病痓" (陸 病釋 [L191, L405]: read 痙, convulsive stiffness).
- 五常政: 穀 麥 豆; 畜 羊 彘; 果 杏 栗; 病 笑, 瘧, 瘡瘍, 血流, 狂妄, 目赤.

**甲 土太過 — 敦阜之紀** (素問 69.8, 70.8; 柳 第14講 [L1604–1668]; 柳 附錄一 甲子)
- Climate: 雨濕流行; 煙埃朦鬱, 大雨時行; **泉湧河衍, 涸澤生魚, 風雨大至, 土崩潰, 鱗見於陸** (floods, landslides).
  Planet 鎮星.
- Hit: **腎水受邪** → 腹痛, 清厥, 意不樂, 體重煩冤; severe: 肌肉萎, 足痿不收, 行善瘛, 腳下痛, 飲發中滿, 食減, 四肢不舉;
  腹滿溏泄腸鳴. **太谿絕者死不治**.
- 復: 木 (大風迅至), "邪傷脾". 鬱發 that follows: 水鬱 (寒客心痛, 腰脽痛, 大關節不利) (柳 附錄一).
- 五常政: 穀 稷 麻; 畜 牛 犬; 果 棗 李; 病 腹滿, 四肢不舉.

**庚 金太過 — 堅成之紀** (素問 69.8, 70.8; 柳 第14講 [L1684–1772])
- Climate: 燥氣流行; 天氣潔, 地氣明, 收氣峻, 生氣下; 草木斂, 蒼乾凋隕; 變 肅殺凋零. Planet 太白.
- Hit: **肝木受邪** → 兩脅下 少腹痛, 目赤痛, 眥瘍, 耳無所聞; severe: 體重煩冤, 胸痛引背, 兩脅滿痛引少腹; then 喘咳逆氣,
  肩背痛, 尻陰股膝髀腨䯒足皆病; 暴痛, 胠脅不可反側, 咳逆甚而血溢. **太衝絕者死不治**.
- 復: 火 (大火流, 炎爍), "邪傷肺". 上徵 years (庚子 庚午 庚寅 庚申) are 平 by 柳 ("上徵與正商同，其病咳"); 柳: "金運
  太過之年，氣候物候變化不大" [L1762].
- 五常政: 穀 稻 黍; 畜 雞 馬; 果 桃 杏; 病 喘喝, 胸憑仰息.

**丙 水太過 — 流衍之紀** (素問 69.8, 70.8; 柳 第14講 [L1784–1844])
- Climate: 寒氣流行, 寒氣早至; 天地嚴凝, 冰雪霜雹; with 上臨 太陽 (丙辰 丙戌 天符): 雨冰雪霜不時降, 濕氣變物. Planet 辰星.
- Hit: **邪害心火** → 身熱, 煩心, 躁悸, 陰厥, 上下中寒, 譫妄, 心痛; severe: 腹大脛腫, 喘咳, 寢汗出, 憎風; 腹滿腸鳴溏泄,
  食不化, 渴而妄冒. **神門絕者死不治**.
- 復: 土 (大雨至, 埃霧朦鬱), "邪傷腎". 上羽 years "長氣不化".
- 五常政: 穀 豆 稷; 畜 彘 牛; 果 栗 棗; 病 脹.

### 2.2 不及 years (yin stems; the weather arrives late, "後天"; 勝 then 復)

**丁 木不及 — 委和之紀** (素問 69.10, 69.12, 70.8; 柳 第15講 [L1864–1956])
- 勝 (金): 燥乃大行; 生氣失應, 草木晚榮; 肅殺甚 → 剛木辟著, 柔萎蒼乾; spring acts like autumn; 涼雨時至. Planet 太白.
- Body: **肝** → 中清, 胠脅痛, 少腹痛, 腸鳴溏泄; also 搖動注恐, 支廢, 癰腫瘡瘍. Grain 蒼 fails.
- 復 (火, in summer): 炎暑流火, 柔脆草木焦槁, 華實齊化; 病 寒熱, 瘡瘍, 痱胗, 癰痤, 咳而鼽; 蟲食甘黃, 脾土受邪.
- Region struck (眚): **east** (三宮); 內舍 胠脅, 外在 關節 (素問 69.12). 上臨陽明 (丁卯 丁酉): 生氣失政, 草木再榮.
- 丁巳 丁亥 (天符) and per 柳 平氣 敷和.

**癸 火不及 — 伏明之紀** (素問 69.10, 70.8; 柳 第15講 [L1964–2040])
- 勝 (水): 寒乃大行, 長政不用; 物榮而下; 凝慘甚 → 陽氣不化; 蟄蟲早藏. Planet 辰星.
- Body: **心** → 胸中痛, 脅支滿, 兩脅痛, 膺背肩胛間及兩臂內痛, 鬱冒朦昧, 心痛, 暴瘖, 胸腹大, 脅下與腰背相引而痛; severe
  屈不能伸, 髖髀如別; 昏惑悲忘. Grain 丹.
- 復 (土, at no fixed time): 埃鬱, 大雨; 病 鶩溏腹滿, 食飲不下, 寒中腸鳴, 泄注腹痛, 暴攣痿痹, 足不任身; 玄穀不成.
- Region: **south** (九宮); 內舍 膺脅, 外在 經絡. 柳: 戊 and 癸 years share illnesses, one hot and one cold [L2040].

**己 土不及 — 卑監之紀** (素問 69.10, 70.8; 柳 第15講 [L2044–2128])
- 勝 (木): 風乃大行; 化氣不令, 草木茂榮, 飄揚而甚, **秀而不實** (crops flower but do not set seed). Planet 歲星.
- Body: **脾** → 飧泄, 霍亂, 體重腹痛, 筋骨繇復, 肌肉瞤酸, 善怒; 留滿否塞. Grain 黅.
- 上臨厥陰 (己巳 己亥): 流水不冰, 蟄蟲來見, 白乃不復, **民乃康** (王冰 via 柳).
- 復 (金, autumn): 收政嚴峻, 名木蒼凋; 胸脅暴痛下引少腹, 善太息; 蟲食甘黃, 黅穀乃減, 民食少失味.
- Region: **all four corners** (四維, 五宮); 內舍 心腹, 外在 肌肉四肢. 己丑 己未 = 太乙天符 and 平 (備化) by 柳.

**乙 金不及 — 從革之紀** (素問 69.10, 70.8; 柳 第15講 [L2134–2210])
- 勝 (火): 炎火乃行, 長氣專勝, 庶物以茂, 燥爍以行. Planet 熒惑.
- Body: **肺** → 肩背瞀重, 鼽嚏, 血便注下; 嚏咳鼽衄. Grain 堅芒 (柳 附錄一 adds 涸泉焦草).
- 復 (水, autumn): 寒雨暴至, 冰雹霜雪殺物; 陰厥且格, 陽反上行 → 頭腦戶痛延及囟頂, 發熱, 口瘡, 心痛; 丹穀不成.
- Region: **west** (七宮); 內舍 膺脅肩背, 外在 皮毛. 乙卯 乙酉 = 天符 / 太乙天符 and 平 (審平) by 柳.

**辛 水不及 — 涸流之紀** (素問 69.10, 70.8; 柳 第15講 [L2216–2308])
- 勝 (土): 濕乃大行; 長氣反用, 暑雨數至; 藏令不舉, 蟄蟲不藏, 土潤水泉減, 草木條茂. Planet 鎮星.
- Body: **腎** → 腹滿身重, 濡泄, 寒瘍流水, 腰股痛, 膕腨股膝不便, 煩冤, 足痿, 清厥, 腳下痛, 甚則跗腫; 癃閟. Grain 秬.
- 上臨太陰 (辛丑 辛未): 大寒數舉, 蟄蟲早藏, 地積堅冰; 寒疾於下, 甚則腹滿浮腫.
- 復 (木, at no fixed time): 大風暴發, 草偃木零; 面色時變, 筋骨並辟, 肉瞤瘛, 目視䀮䀮, 肌肉胗發, 痛於心腹; 其穀不登.
- Region: **north** (一宮); 內舍 腰脊骨髓, 外在 谿谷踹膝. 辛亥 = 平 (靜順) by 柳.

### 2.3 Crops, animals and products by 運 (素問 70.8)

| 紀 | Grains | Fruits | Domestic animals | Animal class that thrives / suffers |
|---|---|---|---|---|
| 平氣 敷和 / 升明 / 備化 / 審平 / 靜順 | 麻 / 麥 / 稷 / 稻 / 豆 | 李 / 杏 / 棗 / 桃 / 栗 | 犬 / 馬 / 牛 / 雞 / 彘 | 毛 / 羽 / 倮 / 介 / 鱗 |
| 不及 委和 / 伏明 / 卑監 / 從革 / 涸流 | 稷稻 / 豆稻 / 豆麻 / 麻麥 / 黍稷 | 棗李 / 栗桃 / 李栗 / 李杏 / 棗杏 | 犬雞 / 馬彘 / 牛犬 / 雞羊 / 彘牛 | 毛介 / 羽鱗 / 倮毛 / 介羽 / 鱗倮 |
| 太過 發生 / 赫曦 / 敦阜 / 堅成 / 流衍 | 麻稻 / 麥豆 / 稷麻 / 稻黍 / 豆稷 | 李桃 / 杏栗 / 棗李 / 桃杏 / 栗棗 | 雞犬 / 羊彘 / 牛犬 / 雞馬 / 彘牛 | 毛介 / 羽鱗 / 倮毛 / 介羽 / 鱗倮 |

素問 69.10 names the grain that fails in each 不及 year (木 蒼, 火 丹 then 玄, 土 黅, 金 丹 on 復, 水 the yellow grain on
復). Farming advice from 素問 71.56 as read by 柳 (第22講 [L4172–4180]): "有餘宜高，不及宜下；有餘宜晚，不及宜早" — in a
year of excess use higher, colder fields and sow later; in a deficient year use lower, warmer ground and sow earlier
(stated for the 太陰 政; 柳 generalises it).

## 3. The six 政: 司天 and 在泉

Each entry: the general climate of the 政 (素問 71), the 司天 effect (素問 70.22 and 74.42), the 在泉 effect (素問 70.22 and
74.38), 歲穀, planets, and the treatment line of the classic (details in `remedies.md`). 司天 rules the first half of
the year, 在泉 the second (`fundamentals.md` §3).

**子午: 少陰君火司天, 陽明燥金在泉 — 少陰之政** (素問 71.58–71.70; 70.22; 74.38, 74.42; 柳 第18–19講, 附錄一 甲子)
- Year: 氣化運行先天; 地氣肅, 天氣明; 寒交暑, 熱加燥; 雲馳雨府, 濕化乃行. 金火合德, planets 熒惑 太白. 歲穀 **丹 白**.
  "水火寒熱持於氣交": **熱病生於上，清病生於下，寒熱凌犯而爭於中**.
- People: 咳喘, 血溢 血泄, 鼽嚏, 目赤眥瘍, 寒厥入胃, 心痛, 腰痛, 腹大, 嗌乾, 腫上.
- 司天 熱淫: 熱氣下臨, 肺氣上從; 喘嘔寒熱, 嚏鼽衄鼻窒; 大暑流行, 瘡瘍燔灼, 金爍石流. 病本於**肺**; **尺澤絕死不治**.
- 在泉 燥淫: 霿霧清暝; 喜嘔, 嘔有苦, 善太息, 心脅痛不能反側, 嗌乾面塵, 身無膏澤, 足外反熱.
- 柳's data (第2講 [L216–218]): 煙台 viral hepatitis peaked in 1966, 1972 and 1978 (all 子午), around the 四之氣.

**丑未: 太陰濕土司天, 太陽寒水在泉 — 太陰之政** (素問 71.45–71.57; 柳 第18–19講, 附錄一 乙丑)
- Year: 氣化運行後天; 陰專其政, 陽氣退辟, 大風時起; 原野昏霿, 白埃四起, 雲奔南極, 寒雨數至; 物成於差夏. 濕寒合德,
  planets 鎮星 辰星. 歲穀 **黅 玄**. 陰凝於上, 寒積於下 → 冰雹; 陽光不治.
- People: 寒濕, 腹滿, 身䐜憤, 胕腫, 痞逆, 寒厥拘急.
- 司天 濕淫: 濕氣下臨, 腎氣上從; 胸中不利, 陰痿, 氣大衰; 腰脽痛; 胕腫骨痛, 陰痹, 大便難. 病本於**腎**; **太谿絕死不治**.
- 在泉 寒淫: 地乃藏陰, 大寒且至, 地裂冰堅; 少腹控睪引腰脊, 上衝心痛, 血見, 嗌痛頷腫.

**寅申: 少陽相火司天, 厥陰風木在泉 — 少陽之政** (素問 71.32–71.44; 柳 附錄一 丙寅)
- Year: 氣化運行先天; 天氣正, 地氣擾; 風乃暴舉, 木偃沙飛, 炎火乃流. 火木同德, planets 熒惑 歲星. 歲穀 **丹 蒼**. 風熱參布,
  雲物沸騰, 太陰橫流, 寒乃時至.
- People: 寒中, 外發瘡瘍, 內為泄滿; 寒熱瘧泄, 聾瞑嘔吐, 上怫腫色變. "聖人遇之，和而不爭".
- 司天 火淫: 火氣下臨, 肺氣上從; 咳嚏鼽衄, 鼻窒, 口瘍, 寒熱胕腫; 頭痛發熱惡寒而瘧, 泄注赤白, 瘡瘍, 咳唾血. 病本於
  **肺**; **天府絕死不治**.
- 在泉 風淫: 風行於地, 塵沙飛揚; 洒洒振寒, 善伸數欠, 心痛支滿, 兩脅裏急, 食則嘔, 腹脹善噫; 其主暴速.
- 陳遠國 (p.173): 寅申 and 巳亥 years carry the risk of "突發性腦血管爆裂" (sudden cerebral haemorrhage).

**卯酉: 陽明燥金司天, 少陰君火在泉 — 陽明之政** (素問 71.19–71.31; 柳 附錄一 丁卯)
- Year: 氣化運行後天; 天氣急, 地氣明; 陽專其令, 炎暑大行, 物燥以堅, 淳風乃治, 風燥橫運; 燥極而澤. 金火合德, planets
  太白 熒惑. 歲穀 **白 丹**. 蟄蟲乃見, 流水不冰. **清先而勁，毛蟲乃死；熱後而暴，介蟲乃殃**.
- People: 咳, 嗌塞, 寒熱發, 暴振慄, 癃閟.
- 司天 燥淫: 燥氣下臨, 肝氣上從; 脅痛目赤, 掉振鼓慄, 筋痿不能久立; 左胠脅痛, 注泄鶩溏, 丈夫㿗疝, 婦人少腹痛. 病本於
  **肝**; **太衝絕死不治**.
- 在泉 熱淫: 焰浮川澤, 陰處反明, 蟄蟲不藏; 腹中常鳴, 氣上衝胸, 喘不能久立, 寒熱皮膚痛, 目瞑齒痛.
- 陳遠國 (p.173): cool clamps fire → liver 鬱 plus 火鬱 (haemorrhoids, bloody stool, ulcer, lung-heat cough).

**辰戌: 太陽寒水司天, 太陰濕土在泉 — 太陽之政** (素問 71.6–71.18; 柳 附錄一 戊辰)
- Year: 氣化運行先天; 天氣肅, 地氣靜, 寒臨太虛, 陽氣不令, 水土合德. Planets 辰星 鎮星. 歲穀 **玄 黅**. 寒政大舉, 澤無陽焰,
  火發待時; 寒濕之氣持於氣交.
- People: 寒濕 → 肌肉萎, 足痿不收, 濡瀉, 血溢.
- 司天 寒淫: 寒氣下臨, 心氣上從; 心熱煩, 嗌乾善渴, 鼽嚏, 喜悲數欠, 善忘, 心痛; 血變於中 → 癰瘍, 厥心痛, 嘔血, 時眩仆.
  When the 運 is 火 (戊辰 戊戌): 運火炎烈, 雨暴乃雹. 病本於**心**; **神門絕死不治**.
- 在泉 濕淫: 埃昏巖谷; 飲積心痛, 耳聾, 嗌腫喉痹, 陰病血見, 少腹痛腫, 不得小便, 頭痛, 目似脫, 項似拔, 腰似折.
- 陳遠國 (p.173): 辰戌 and 丑未 (cold + damp) → 痹 (frozen shoulder, rheumatoid arthritis, ankylosing spondylitis,
  sciatica, oedema).

**巳亥: 厥陰風木司天, 少陽相火在泉 — 厥陰之政** (素問 71.71–71.83; 柳 附錄一 己巳)
- Year: 氣化運行後天 (同正歲 years run on time); 天氣擾, 地氣正; 風生高遠, 炎熱從之. 風火同德, planets 歲星 熒惑. 歲穀
  **蒼 丹**. 風燥火熱勝復更作; 蟄蟲來見, 流水不冰. **熱病行於下，風病行於上，風燥勝復形於中**.
- 司天 風淫: 風氣下臨, 脾氣上從; 體重肌肉萎, 食減口爽, 目轉耳鳴; 太虛埃昏, 雲物以擾; 胃脘當心而痛, 上支兩脅, 鬲咽不通,
  冷泄腹脹, 溏泄, 水閉. 病本於**脾**; **衝陽絕死不治**. 柳 (第18講): "其發機速…易生疫癘".
- 在泉 火淫: 焰明郊野, 寒熱更至; 注泄赤白, 少腹痛, 溺赤, 甚則血便.

### 3.1 Animals and grains under each 司天 / 在泉 (素問 70.24, 70.30)

| 氣 | As 司天 | As 在泉 | 在泉: toxin that does not arise · flavour · grain |
|---|---|---|---|
| 厥陰 | 毛蟲靜, 羽蟲育, 介蟲不成 | 毛蟲育, 倮蟲耗, 羽蟲不育 | 清毒 · 甘 · 蒼赤 |
| 少陰 | 羽蟲靜, 介蟲育, 毛蟲不成 | 羽蟲育, 介蟲耗不育 | 寒毒 · 辛 · 白丹 |
| 太陰 | 倮蟲靜, 鱗蟲育, 羽蟲不成 | 倮蟲育, 鱗蟲不成 | 燥毒 · 鹹 · 黅秬 |
| 少陽 | 羽蟲靜, 毛蟲育, 倮蟲不成 | 羽蟲育, 介蟲耗, 毛蟲不育 | 寒毒 · 辛 · 蒼丹 |
| 陽明 | 介蟲靜, 羽蟲育, 介蟲不成 (text as received) | 介蟲育, 毛蟲耗, 羽蟲不成 | 濕毒 · 酸 · 丹素 |
| 太陽 | 鱗蟲靜, 倮蟲育 | 鱗蟲耗, 倮蟲不育 | 熱毒 · 苦 · 黅秬 |

(毛 = furred animals, 羽 = birds, 倮 = naked, including humans, 介 = shelled, 鱗 = scaled.) "歲有胎孕不育，治之不全"
(素問 70.23). 田 (附2 [L10477]) applies this to the late-2003 bird flu: 太陽寒水 在泉 plus 主氣 太陽 → "羽蟲耗"; birds
are fire-type and 寒水 overcomes fire, so birds sickened and died suddenly.

**歲穀 summary** (素問 71; 柳 第22講): 子午 丹白, 丑未 黅玄, 寅申 丹蒼, 卯酉 白丹, 辰戌 玄黅, 巳亥 蒼丹. Grain colour
glosses (柳 [L1876–2226]): 蒼 = 麻 / 麥, 丹 = 黍, 黅 = 小米 (millet), 玄 = 豆, 秬 = black millet. Using them as food:
`remedies.md` §5.

## 4. Building a year reading

1. **Run** `cn wuyun --year Y` (or `--date`). Note `suiYun` (element, 太過/不及, 平氣?), `siTian`, `zaiQuan`, `yearType`,
   and the six `keQi` steps.
2. **Row** in §1: type, 平氣, 災宮, 升降 flags. A 同化 year (天符 …) means a stronger, more one-sided year; 平氣 means a
   milder one.
3. **歲運** (§2): the year's dominant weather tendency and the organ under pressure. For 不及 years, expect the 勝 early
   and the 復 later (`transformations.md` §1), and name the 災宮 region.
4. **政** (§3): the first-half climate (司天) and second-half climate (在泉), the planets, crops and the people's general
   illnesses.
5. **Weigh them.** 運 vs 氣: 順化 years are smooth, 天刑 years check the 運 (often to 平), 小逆 and 不和 mean conflict
   (`fundamentals.md` §7). 陳遠國 (p.175) warns that a reading built on one or two layers often fails; combine 中運, 司天,
   在泉, 主氣, 客氣 and the solar terms.
6. **Steps** (`seasonal-steps.md`): give the six windows with dates.
7. **Abnormal turns** (`transformations.md`): 鬱發 after a strongly suppressed element; 升降 / 遷正 / 退位 risks at the
   year's start; 剛柔失守 → epidemic three years later.
8. **Place** (`epidemics-and-regions.md` §3): adjust for altitude, north/south, coast/inland; say that the classics
   describe the 中原 (Yellow River) climate.
9. Deliver as results (GUIDE §6).

**Worked example from the library (陳遠國 pp.178–183): 2017 丁酉.** 中運 木不及 (from 1 Feb), 司天 陽明 正化 (strong), 在泉
少陰 對化 (weak). He reports a cool, see-saw spring; neck and shoulder tightness, liver 鬱, rashes; no epidemic in the
二之氣 despite "厲大至" in the text (because 中運 and 司天 金 dominated); a muggy summer breaking into downpours; in the
四之氣 (cold 客 太陽 on held-in fire) sudden collapses and cardiac arrests, including several people born in 1983; a
foggy autumn (he attributes about 50 days of fog to the 在泉 left 間氣 太陰); severe children's fevers from 小雪.
**Worked example (任應秋 p.70–71): 1981 辛酉**, the one full year reading in his textbook. 水運不及 + 陽明燥金司天 + 少陰君火
在泉 → "偏於燥熱" (no snow that winter); 上半年 weak water cannot check metal, so dryness rises; 下半年 the water 運 checks the 君火 在泉 a
little. The five 客運 (少羽 太角 少徵 太宮 少商) each generate the 主運 of the step → the seasons are fairly normal. People with 陰精不足,
津液虧損 or 陰虛陽亢 do worst: 生津以潤燥, 甚則養陰以瀉火. By step (lunar dates as printed): 初 (庚申 12-15 → 2-16; 客 太陰 under 主
厥陰, 主克客) wind and dryness → for 脾虛肝亢 柔潤息風、瀉木清燥、甘淡培土; 二 (→ 4-18; 客 少陽 on 主 少陰) two fires → good for 脾虛濕盛,
bad for 陰虛火旺, 慎用辛溫; 三 (→ 6-22; 客 陽明 = 司天 on 主 相火) midsummer fire overcoming metal → 瀉火養陰 for heat patterns; 四 (→ 8-26;
客 太陽 on 主 太陰) 土 overcomes the already weak 水, with 君火 在泉 ahead → bad for 陰虛陽亢; 五 (→ 10-26; 客 厥陰 on 主 陽明) 燥 carrying
君火 → a dry-hot autumn, 清火潤燥 for the lungs; 終 (→ 大寒, printed 12-15, really 12-26; 客 少陰 on 主 太陽, 主勝客) the heat fades. His
rule for the whole: "胜者抑之，衰者扶之，生者助之，克者平之" (p.71). The dates and hours are those of `--qi-steps ke-day --yun-hour group`
(`fundamentals.md` §6.1).
**柳's validation** (第2講 [L198]): he checked 1959–1979 weather at four Shandong stations against the 運氣 forecast: 烟台
16 match / 5 not, 文登 14 / 2 barely / 5, 莱陽 12 / 2 / 7, 掖縣 16 / 2 / 3.

## 5. Ranges of years and long cycles

- **Same 干支 = same text.** The classic describes a 干支 year, so 1964, 2024 and 2084 (甲辰) share one description; 田
  (中編 [L5204–5210]) matches 2002 壬午's December snow to 1912 壬子 and 1916 丙辰 ("壬午與壬子同一運氣"). When the user
  asks about a range, run `cn wuyun --from-year A --to-year B` and group the years by type (§1).
- **30 and 60 years.** 素問 66.11: 30 years = 一紀, 60 = 一周 (`fundamentals.md` §1). The 60-year table repeats exactly.
- **Four-year 交司 cycle**: the start hour of the 初之氣 shifts by 25 刻 each year and repeats every four years (素問
  68.38–68.40; 寅午戌 / 卯未亥 / 辰申子 / 巳酉丑 歲氣會同).
- **Longer cycles the books mention** (柳 第2講 [L196, L236]; 第14講 [L1446, L1610]): 陸九芝's 77 甲子 over 4,620 years,
  matched to the medical schools of each era (柳 compares it with 竺可楨's temperature curve); a ~12-year 物候 rhythm tied
  to the 11.5-year sunspot cycle (60 years ≈ 5 sunspot cycles); 歲星 (Jupiter) 11.86 years; Saturn 28 years. 柳: "終是
  大海…一漣漪" — the 60-year scheme is a ripple on larger cycles. No book gives a quantitative long-range method beyond
  the 60-year table.
- **Historical analogues**: 田 lists the 癸未 years' epidemics and disasters 1163–1943 (`epidemics-and-regions.md` §2);
  陳遠國 ties 1998 戊寅 to the strongest El Niño and China's great floods (p.184).
- **Three-year lag**: 剛柔失守 years produce an epidemic two to three years later (`transformations.md` §5), so a range
  question should check the years before the range too.

## 6. Omens and phenomena the classics attach to a year

- **Planets** (素問 69.8–69.10, 69.20–69.30): each 太過 / 不及 "上應" a planet (木 歲星 Jupiter, 火 熒惑 Mars, 土 鎮星
  Saturn, 金 太白 Venus, 水 辰星 Mercury). A planet that lingers, turns back or looks larger and brighter ("芒而大倍常之
  一 … 大常之二，其眚即發") signals the corresponding 化 or disaster; in 太過 years "運星北越", and the 畏星 loses colour.
  But sudden changes "do not show in the planets: 應常不應卒" (素問 69.18). Treat this as the classic's lore; the engine
  does not compute it. **金鑑's concrete rules** (五星所見太過不及歌 [L86–87]): in a 不及 year the ruling planet shrinks
  ("減常之一", much: "之二") and takes on its controller's colour (木: 歲星 green-white; 火: 熒惑 red-black; 土: 鎮星 yellow-green;
  金: 太白 white-red; 水: 辰星 black-yellow); in a 太過 year it stands north of its path ("北越"), grows "倍常之一 / 之二", keeps a
  pure colour, and the planet it overcomes loses colour and takes its mother's (木 太過: 鎮星 reddish). Slow against the sky =
  順, milder; fast = 逆, heavier; long 留守 = heavier still.
- **玄珠's epidemic lag after a planetary 同度** (卷三 [L71]): a 運 overcome while the two planets are together → an epidemic
  after the sum of their 生數 in years: 木 by 金 7 years, 火 by 水 3, 土 by 木 8, 金 by 火 6, 水 by 土 6.
- **脫臨 years** (玄珠 卷七 運臨超接紀 [L202–232]): in 20 of the 60 years the stem's qi can fail to reach the branch (大凶, "或百餘年
  間或遇一次"): 乙丑 戊辰 乙亥 丁丑 己卯 庚辰 辛巳 壬午 癸未 甲申 庚寅 辛卯 甲午 乙未 丁酉 己亥 乙巳 己酉 庚戌 辛亥; the other 40 never
  do. A rare event, not a forecast.
- **Births in a 太乙天符 運** (戊午, 乙酉, 己未, 己丑) are "貴人 / 名將 / 名相" in 玄珠 (卷七 [L272–275]) — the only birth doctrine in
  that book.
- **Signs of a coming 勝** (玄珠 卷一 迎隨補瀉紀 [L19]; also 柳 附錄一 §2, 第14講): 木 — 蒼埃 over the forests, the
  woods sound, 歲星 bright, 宮 note out of tune; 火 — red sky at the horizon, plants scorched, 商 note off; 土 — stones
  sweat, yellow dust, sultry mist; 金 — frequent west wind, pines sough, salt bloom on the soil, white haze; 水 — dark
  sky, birds silent, early cold, 熒惑 not visible. 玄珠 adds: 木 — 倮蟲不滋, the rains miss their season; 火 — 甲蟲 suffer,
  dry scabs; 土 — clouds churn, fog, the 羽 note weak first; 金 — 角 note deficient; 水 — 徵 note insufficient.
- **Signs before a 鬱發** (素問 71.149; `transformations.md` §2): 土 — clouds lying across the mountains; 金 — white dew
  at night, mournful sound in the woods; 水 — a deep dark sky with a hemp-like haze; 木 — long grass flattened, leaves
  showing their undersides, pines sighing on high mountains; 火 — blossom with ice, snow on the hills, shimmering heat at
  noon over marshes.
- **Weather signatures of each qi** (素問 67.26, 69.16, 71.170–71.182): 風 → 振拉摧拔 (gales), 熱 → 銷爍 / 燔焫, 濕 →
  驟注 / 霖潰 (downpours, floods), 燥 → 肅殺 / 蒼隕, 寒 → 冰雪霜雹. "風勝則動，熱勝則腫，燥勝則乾，寒勝則浮，濕勝則濡泄"
  (素問 71.182). In the ground: 燥勝則地乾, 暑勝則地熱, 風勝則地動, 濕勝則地泥, 寒勝則地裂, 火勝則地固 (素問 67.18).
- **Modern observations the authors claim** (report as their claims): 田 — 2000 庚辰 sandstorms (木鬱之發), heat over
  40 °C, 2001 辛巳 warm winter (14 °C in Beijing in late November), 2002 壬午 northern drought and southern rain, locusts in
  Tianjin and Hebei, NE China at −42 °C (中編 [L1825, L3800, L5204–5210]); 陳遠國 — fog in 2014, 2015, 2018, El Niño
  and La Niña as "the inevitable result of 運氣" (pp.184–185); 陳斌 — 2015 乙未 hot first steps with Hong Kong flu deaths,
  then floods and a typhoon, then a record cold winter; "全球出現暖冬" from 金不及 (第三章 [L408–418, L470]).

## 7. Caveats (the books' own)

- **金鑑** (運氣當審常變歌 [L140–141]): doctors who drop 運氣 "because it does not match the year" have not grasped 常 and 變;
  learn the fixed 主客 first, then the changes, and when a year does not match, treat by the 天時, 地化 and illness actually
  present. **陸懋修** (病釋 自序 [L14]): 運氣 explains how illness arises in 氣交; "豈必拘泥乎運氣哉"; he condemns the
  mechanical systems of 馬元素 and 程德齋. **論奧** (論六病 [L1121–1124]; 論治法 [L1246–1252]): "當歲有病而非歲氣者 …
  未必盡為氣運所作"; treating everyone alike because it is, say, a 太角 year ("瀉肝補脾") is "非通論", and those who die of it
  "醫殺之耳". **陳無擇** (三因 卷五 五運論 [L806]): 運氣 illness strikes "隨人臟氣虛實".
- **沈括** (《夢溪筆談》 卷七, quoted by 任應秋 p.13–14): 運氣 gives the 常; whatever departs from it is 變 — 從, 逆, 淫, 鬱, 勝, 復, 太過,
  不足 (signs in `transformations.md` §8) — and must be read from 當時當處 weather: "雖數里之間，但氣候不同，而所應全異，豈可膠於一定". 張介賓
  (類經 運氣類, quoted by 任應秋 p.73): over the years his 運氣 forecasts were "十應七八"; "當知天道有是理，不當曰理必如是"; "順天以察運，
  因變以求氣". 任應秋's own six points (p.74): neither reject nor overrate it, do not bind to the method, adjust for time and place, and
  weigh the body's own strength.
- The 60-year appendix is "僅供參考" (柳 附錄一 intro [L6472]); "因病以測歲氣，非執歲氣以求病" (吳東暘, endorsed by 柳
  第1講 [L166]).
- The classics' climate and 物候 describe the Yellow River plain of the Warring States / Han era; add regional factors
  (柳 第1講 [L168–174]). Modern pollution and climate disorder "are beyond what 運氣 can encompass" (柳 [L174]).
- Sudden changes do not follow the calendar (素問 69.18); "時有常位而氣無必也" (素問 74.60).
- 陳遠國 says most 間氣 and 九室 effects cannot be predicted and must be read from observed weather (pp.113–134).
- The books contain OCR and printing slips (`../../book-notes/wuyun-liuqi/`); the table in §1 was rebuilt from the
  classic's rules and cross-checked against 柳's appendix.

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| 素問 | 《黃帝內經素問》 (大中華文庫): 66.11; 67.18, 67.26; 68.38–68.40; 69.6–69.30 (氣交變, 太過/不及, 星象); 70.8 (五常政 紀), 70.22–70.30 (司天/在泉, 胎孕, 毒, 穀); 71.6–71.83 (六政), 71.84, 71.108–71.139 (60-year list), 71.149, 71.170–71.182; 74.38–74.42, 74.60 | `~/Documents/projects/ChronoAcupuncture/referenceBooks/黃帝內經素問-II.md`, `黃帝內經素問-III.md` |
| 柳 | 柳少逸《五運六氣三十二講》: 第1–2講 [L160–238], 第13–15講 [L1226–2308], 第18–19講 [L2760–3150], 第22講 [L3458–4596], 第24–26講, 附錄一 (60 years, L6470–9989), 附錄二 推演簡表 [L9990] | `~/Documents/projects/books/五运六气三十二讲 by 柳少逸.md` |
| 田 | 田合祿《五運六氣臨床應用大觀》: 上編 一–二 (p.1–15); 中編 weather verifications [L1825, L3800, L5204–5210]; 附2 禽流感 (p.543) | `~/Documents/projects/books/513363437-五運六氣臨床應用大觀-田合祿.pdf_by_PaddleOCR-VL-1.5.md` |
| 陳遠國 | 陳遠國《五運六氣：中醫運氣理論與運用》: pp.157–177 (combined structures), pp.178–185 (2017 analysis, fog, El Niño) | `~/Documents/projects/WuYunLiuQi_expo/new_books/896660187-五运六气.pdf` |
| 陳斌 | 陳斌《五運六氣：中醫精準診療解密》: 第三章 [L408–470] (2015 analysis) | `~/Documents/projects/books/五运六气 - 中医精准诊疗解密 by 陈斌.pdf_by_PaddleOCR-VL-1.5.md` |
| 論奧 | 劉溫舒《素問入式運氣論奧》 (宋 1099, 四庫本) and its appended 遺篇 with the anonymous 注: 附 五行勝復論 [L1266–1347]; 論六病 [L1121–1124]; 論治法 [L1246–1252] | `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/素問入式運氣論奧 (kanripo 四庫本).txt` |
| 玄珠 | 《素問六氣玄珠密語》 (託 王冰): 卷一 [L19], 卷三 [L71], 卷七 [L202–232, L272–275] | `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/素問六氣玄珠密語.txt` |
| 三因 | 陳無擇《三因極一病證方論》 (1174): 卷五 [L806–894] | `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/三因極一病證方論.txt` |
| 金鑑 | 《醫宗金鑑·運氣要訣》 (1742): 五運所見太過不及歌 [L86–87], 五運客運太過為病歌 [L117–125], 運氣當審常變歌 [L140–147] | `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/醫宗金鑑·運氣要訣.txt` |
| 陸 表 | 陸懋修《內經運氣表》: 表三 [L29] | `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/內經運氣表.txt` |
| 任應秋 | 任應秋《运气学说六讲》 (1959 / 1981; 微信读书 capture, cited by PDF page): 第一講 p.13–14 (沈括); 敘例 p.7; 1981 辛酉 example p.70–71; 結語 p.73–74; 附 六十年運氣交司表 p.74–104 | `~/Desktop/newBooks/运气学说六讲.pdf` |
| 陸 病釋 | 陸懋修《內經運氣病釋》 (with 繆問's 方解 of the 三因 formulas): 自序 [L14]; 卷二 [L191]; 卷三 [L365–405] | `~/.t3/projects/fortunetellingskills/.cache/text-cn/jicheng/內經運氣病釋.txt` |
