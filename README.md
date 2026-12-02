# Fortune-telling skill for Claude

An [Agent Skill](https://agentskills.io/specification) that gives Claude real charts to read from. Ask for your birth
chart, your 八字 or 紫微 chart, the year ahead, a good day to sign a contract, or a 奇門 reading of a question, and
Claude computes the chart with the bundled engines and interprets it from reference notes distilled from classical
and modern books, with sources cited.

Every reading starts from a **computed chart**: planetary positions, pillars, palaces and boards come from the
engines, never from memory. The engines are pure Python (3.10+, standard library only) and need no network.

## What it covers

| Group | Methods |
|---|---|
| A person's chart and timing | Western astrology (natal, transits, progressions, solar arcs, returns, profections, firdaria, zodiacal releasing, synastry and composite, astrocartography, horary, electional), 紫微斗數 Zi Wei Dou Shu, 八字 BaZi / Four Pillars (ten gods, 格局, 用神, 大運, 流年), 奇門遁甲 Qi Men Dun Jia (questions, time and direction selection), 擇日 almanac day selection, and a combined "best time" ranking across them |
| The world (by default only for world questions) | Mundane astrology, 五運六氣, 太乙神數, 梅花易數, 六爻, 風水 (flying stars, 八宅), Vedic / Jyotish |
| Only when asked for by name | 七政四餘 (Chinese star astrology), tarot, palmistry, the 子午流注 body clock |

Charts can be drawn as SVG: Western wheels, the 紫微 命盤, the 奇門 board and the 五運六氣 chart.

## Install

### claude.ai (web, desktop and mobile)
1. Get `fortune-telling.zip` from this repository's Releases page, or build it: `python3 build_zip.py` writes
   `dist/fortune-telling.zip`.
2. Turn on **Code execution and file creation** in Settings > Capabilities.
3. Upload the zip in Customize > Skills (+ > Upload a skill).

It can also be added as a plugin: in Customize > Plugins, use Add > Add marketplace with this repository
(`utoappia/fortune-telling-skill`), or upload `dist/fortune-telling-plugin.zip`, which `build_zip.py` also writes.

### Claude Code
As a plugin, from this repository:
```
/plugin marketplace add utoappia/fortune-telling-skill
/plugin install fortune-telling@fortune-telling
```
Or copy the skill folder into your skills directory:
```sh
cp -R skills/fortune-telling ~/.claude/skills/
```

## Try it
- "Do a reading of my birth chart and see what it says about me."
- "Read my birth chart: 15 March 1990, 14:30, Taipei."
- "What does my 八字 say about 2027? Born 1990-03-15 14:30 in Taipei, female."
- "Find good days next month to sign a contract. I live in Hong Kong."
- "奇門: will I get this job? I'm asking now, from London."
- "What is 2027 like for the world?"
- "Draw three tarot cards for my week." (tarot is used only when asked for)

Give the birth date, time and place for personal charts; without a time some methods are limited, and Claude says so.

## How it works
- `skills/fortune-telling/SKILL.md` routes each request to the methods that apply and sets the reading policy.
  Each method has a `GUIDE.md` (workflow) and `references/` (interpretation, with sources).
- `skills/fortune-telling/run.py` runs the engines: `python3 run.py astro|cn|best-time|tarot <command> …`, with JSON
  output. `python3 run.py <engine> help` lists every command.
  - `astro`: Western astrology, Vedic and 七政四餘 charts.
  - `cn`: the Chinese calendar, 紫微, 八字, 奇門, 擇日, 五運六氣, 太乙, 梅花, 六爻 and 風水.
  - `best-time`: ranks days and hours across the methods.
  - `tarot`: draws and spreads.
- Everything is local: the ephemeris (VSOP87D, ELP/MPP02, JPL-fitted small bodies), a Yale Bright Star table and an
  offline gazetteer (GeoNames cities over 15,000 people) ship in the folder.

**Accuracy.** These Python engines are ports of the project's reference engines and produce identical output on their
parity suites: 2,460 Chinese-engine cases, 207 Western cases and 830 tarot cases. The Western engine agrees with the
Swiss Ephemeris within 1.5″ for the planets and 3.5″ for the Moon, and computes the house systems exactly. Against
NASA JPL's DE441 it stays within 2′ for the planets and the Moon from 1001 BC to AD 3000, and within 19″ for Pluto;
Chiron, the asteroids and Eris are tabulated for 1600–2500 and flagged as approximate outside it. Clock time is
converted with the ΔT model of Stephenson, Morrison & Hohenkerk (2016) and measured IERS values. The Chinese
engine matches lunar-javascript (calendar and Four Pillars, 1900–2100), iztro (3,000 紫微 charts) and the book
examples it was checked against.

## Building the upload zips
```sh
python3 build_zip.py
```
It writes `dist/fortune-telling.zip` (the skill) and `dist/fortune-telling-plugin.zip` (the plugin: `.claude-plugin/`
with the icon, the README and licences, with the skill under `skills/fortune-telling/`). It checks the front matter (name, a
description of at most 200 characters) and the file counts. claude.ai has
accepted at most 200 files per skill, so the build packs the ~60 engine modules into one `engines.json`, which `run.py`
unpacks to the temp folder on first use. It then runs each engine from both zips and compares the output with this
folder.

## Repository layout
```
skills/fortune-telling/   the skill: SKILL.md, run.py, the method folders (GUIDE.md, references/, Python engines),
                          LICENSE.txt and THIRD_PARTY_NOTICES.md (copies that travel with the skill)
LICENSE                   MIT
THIRD_PARTY_NOTICES.md    the bundled data's licences
.claude-plugin/           Claude Code plugin and marketplace manifests, and the plugin icon (icon.png)
assets/                   icon.svg, the source the icon is drawn from
build_zip.py              builds dist/fortune-telling.zip and dist/fortune-telling-plugin.zip for claude.ai
```

## Privacy
Birth data stays in the conversation. The engines run in Claude's code sandbox (or on your computer in Claude Code),
read only files in the skill folder, and make no network requests.

## Disclaimer
Astrology and divination are cultural traditions, offered here for reflection and entertainment. Readings are not
medical, legal, financial or psychological advice. The skill says so where it matters: for health topics it refers to
a doctor, and it never advises delaying treatment for a date.

## Credits
- Planets: VSOP87D (Bretagnon & Francou, IMCCE).
- Moon: ELP/MPP02 (Chapront & Francou), via the MIT-licensed `astronomia` package.
- Pluto, Chiron and the asteroids: JPL Horizons.
- ΔT: Stephenson, Morrison & Hohenkerk (2016), with IERS/USNO measured values.
- Nutation: IAU 1980.
- Fixed stars: the Yale Bright Star Catalogue (public domain).
- Places: [GeoNames](https://www.geonames.org/), licensed CC BY 4.0.
- No Swiss Ephemeris code or data is included.
- The references paraphrase and cite their sources by author and page. Classical Chinese texts are quoted from public
  domain editions.

## License
MIT, © 2026 Utoappia: see [`LICENSE`](LICENSE). The bundled data keeps its own terms (GeoNames: CC BY 4.0; the Moon's
series via `astronomia`: MIT); see [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
