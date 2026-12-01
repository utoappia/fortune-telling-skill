# Drishti (graha and rasi aspects) and argala (intervention)

**Use this file when** you need which planets or signs aspect a house, the difference between graha drishti (desire) and
rasi drishti (permanent), the node aspects and their variants, argala and virodhargala with the Ketu reversal, bandhana
yoga, or kartari. How to combine them when judging a house: `houses.md` §4.

Contents: §1 graha drishti · §2 node aspects · §3 rasi drishti · §4 what each kind means · §5 argala · §6 Ketu and argala ·
§7 bandhana yoga · §8 kartari · §9 aspects in the other works · §10 engine options.

Tags as in `../GUIDE.md` §12. All aspects are **whole-sign** (sign to sign), with no orbs and no partial aspects (PVR L3
#14–19, PDF 14). Counting is inclusive (the sign itself = 1st).

## 1. Graha drishti

| Planet | Aspects (counted from its sign) | Source |
|---|---|---|
| all | the 7th | PVR L3 #14–19 (PDF 14); KOCH PDF 163–167 |
| Mars | also the 4th and 8th | PVR; KOCH |
| Jupiter | also the 5th and 9th | PVR; KOCH |
| Saturn | also the 3rd and 10th | PVR; KOCH |
| Rahu | the 5th, 9th, 7th and the **12th** ("the 2nd counted in reverse") — default `koch` | KOCH PDF 165–166 |
| Ketu | **none** ("no eyes") — default | KOCH PDF 166 |
| Sun, Moon, Mercury, Venus | only the 7th | KOCH |

- No planet aspects the 2nd/12th (too narrow) or the 6th/11th (houses of punishment) — except Rahu's reverse 2nd (KOCH).
- KOCH mentions full, ¾, ½ and ¼ graha aspects of the AK without giving the table (PDF 51); not used.
- **Graha drishti operates during the planet's dasa or antardasa**; it is a desire that may not fructify (PVR L8 #1,
  L11 #18, L41 #25).

## 2. Node aspects — the disagreement

| Option | Rahu | Ketu | Source |
|---|---|---|---|
| `koch` (default) | 5, 7, 9, 12 | none | KOCH PDF 165–166 |
| `pvr` | 2, 5, 9 read literally (+ the 7th) | none | PVR L3 #14–19, L4 #12 (PDF 14–15): "Ra 2nd, 5th, 9th" |
| `trines` | conjunction, 5 and 9 (forward and backward), 7 redundant | the same (`--ketu-aspects trines`) | TRIVEDI p.78–79, 121; WEB p.21 ("Rahu and Ketu 5/9, somewhat controversial") |
| `seventh` | 7 only | 7 only | NADI p.17 (standard full aspects only) |

KOCH's 12th and PVR's "2nd" are the same sign if PVR's 2nd is counted backwards, as Rahu moves; read literally they
differ. TRIVEDI: whole-sign, no orb needed, but **within 5° = full effect**; for houses, Rahu in the 10th influences only
the 10th, 2nd and 6th (its trines); Ketu in the 4th the 4th, 8th, 12th (TRIVEDI p.78–79, 122). Proximity to the ascendant,
MC, house midpoints or a luminary strengthens a node (p.78–79).

## 3. Rasi drishti (sign aspects)

- **Movable signs aspect the fixed signs** (and the planets in them) **except the adjacent one; fixed signs aspect the
  movable signs except the adjacent one; dual signs aspect the other three dual signs** (PVR L4 #14–19, PDF 15; KOCH PDF
  167; TRIVEDI p.205 prints the full table for Jaimini aspects). Example: Mars in Gemini aspects Vi, Sg, Pi (PVR).

| Sign | aspects | Sign | aspects |
|---|---|---|---|
| Ar | Le, Sc, Aq | Li | Aq, Ta, Le |
| Ta | Cn, Li, Cp | Sc | Cp, Ar, Cn |
| Ge | Vi, Sg, Pi | Sg | Pi, Ge, Vi |
| Cn | Sc, Aq, Ta | Cp | Ta, Le, Sc |
| Le | Li, Cp, Ar | Aq | Ar, Cn, Li |
| Vi | Sg, Pi, Ge | Pi | Ge, Vi, Sg |

- Rasi aspects are mutual (if A aspects B, B aspects A).
- **For Narayana dasa use only rasi drishti** (PVR L29 #3b); **for the AL, rasi drishti counts more** than graha drishti
  (PVR L32 #7); devatas are judged by rasi drishti only (KOCH PDF 71–75); the rasi-dasa strength tests use rasi drishti
  of Jupiter, Mercury and the lord (`rasi-dashas.md` §4).

## 4. What each kind means

| Kind | Meaning | Source |
|---|---|---|
| graha drishti | a desire, a wish to work on the house; hidden/internal desires (from the AK) | PVR L3, L8 #1; KOCH PDF 51 |
| rasi drishti | a permanent influence; known/external wishes (from the AK) | PVR L4; KOCH PDF 51 |
| argala | a "conclusive intervention that has to happen", active during the dasa | PVR L11 #18, L12 #3 |

## 5. Argala and virodhargala

Argala on a sign A comes from the **occupants** of certain signs counted from A; only occupants count, the lords of those
houses are ignored (PVR L27 #9). An argala is obstructed (virodhargala) by the occupants of the paired sign; the argala
stands if its sign has **more planets** (or greater strength) than the obstructing one; a tie → both (PVR L27 #10; KOCH
PDF 167–169).

| Argala from (counted from A) | Kind | Obstructed by | `koch` (default) | `pvr` |
|---|---|---|---|---|
| 2nd | primary — dhana-argala (resources) | 12th | ✓ | ✓ |
| 4th | primary — sukha-argala (comfort) | 10th | ✓ | ✓ |
| 11th | primary — labha-argala (motivation) | 3rd | ✓ | ✓ |
| 5th | secondary — sutha-argala (special abilities) | 9th | ✓ | ✓ (no obstruction named) |
| 8th | secondary | 6th | ✓ | — |
| 7th | planets there | 1st (A itself), if it has more planets | ✓ | — |
| 3rd — **malefics** there | shubha-argala | **cannot be obstructed** | ✓ (any malefics) | ✓ (two or more malefics: "Parashara", PVR L7 #20) |

Sources: KOCH PDF 167–169; PVR L4 #20–21, L7 #18, #20, L9 #29, L27 #7–10, L8 #39 (PDF 15, 25, 30, 70). The malefics are
Su, Ma, Sa, Ra, Ke, the waning Moon and an afflicted Mercury (PVR L8 #6).

- **Shubha- vs papa-argala** by the natural nature of the planets causing it. Unobstructed shubha-argala to a weak planet
  improves its dasa; papa-argala harms a strong one (KOCH PDF 168–169).
- A planet with argala on its own house strengthens it (PVR L8 #39). Argala on the 10th shows the kind of work (PVR L8 #46).
  Any planet with argala on an arudha gives its results in its AD (PVR L10 #31).
- In rasi dasas, a planet with unobstructed argala on the MD sign often rasi-aspects the AD sign; GL's argala on a dasa
  sign → rise in power, HL's → wealth (KOCH PDF 245–250, `rasi-dashas.md` §7). The Ista-devata's unobstructed argala on a
  sign → that sign's Drig dasa renews the past-life path (KOCH, `spirituality.md`).

## 6. Ketu and argala ("viparitam ketoh")

Ketu's argalas are counted in reverse (KOCH PDF 169: "Ketu forces a reverse procedure"): Ketu in the 3rd from a sign acts
as from the 11th; Ketu in the 10th = full primary argala as from the 4th. PVR L9 #29: "if Ke is in a house, count backwards
when computing argala". KOCH says the reversal is **not** applied to planets conjoined Ketu (PDF 169), yet in his worked
chart Jupiter with Ketu in Scorpio is counted in reverse "along with his associate" (PDF 261) — an internal conflict.
**Default:** Ketu alone is reversed (PDF 169).

## 7. Bandhana yoga (KOCH PDF 169)

Papa-argala and papa-virodhargala of equal strength contesting a house → confinement (prison, hospital, detention); with
benefics, a pleasant confinement (monastery); mixed → mixed. Timed by the rasi dasas of that sign or the Vimshottari dasa
of its lord. The engine marks `(bandhana)` on a house where the counts tie.

## 8. Kartari

Planets on both sides of a house (2nd and 12th from it) hem it: **papa-kartari** (malefics) or **shubha-kartari**
(benefics); the hemmed house acts almost as if they were in it; also trinal (5/9) and quadrant (4/10) kartari (PVR L37
#12, L41 #30, #47; PDF 93, 102–103). Papa-kartari on a dasa sign → negative results or anxiety (for spiritual people,
grace through suffering) (KOCH PDF 245–250). Jupiter hemmed between Mars and the Sun = temper (NADI p.19–20).

## 9. Aspects in the other works

- Raghuraman (NADI p.17–19) uses only the standard full aspects (Jupiter 5/7/9, Saturn 3/7/10, Mars 4/7/8, others 7) and
  adds his Nadi rules: planets in the same trine act as one combination; the planet in the 7th from Saturn gives the
  strongest aspect, stronger than the 2nd, 5th or 9th (`nadi-career.md` §3).
- Trivedi's Shakti yoga uses Jaimini rasi drishti between the Moon and Rahu (`rahu-ketu.md` §5).
- The same whole-sign aspects are used in D-9 and the other vargas when they are read as charts.

## 10. Engine options

`--rahu-aspects koch|pvr|trines|seventh`, `--ketu-aspects none|trines`, `--argala koch|pvr`. The engine prints graha
drishti as `planet->planets aspected`, and argala per house as `house:source-house + p (primary) / s (secondary) / m
(malefics in the 3rd)`, with `(bandhana)` where it applies; rasi drishti is applied inside the dasa and devata rules.

## Sources

| Tag | Work and places used | Local file |
|---|---|---|
| PVR | Rao, *Lessons* vol. I: L3 #14–19 (PDF 14); L4 #12, #14–21 (15); L7 #18, #20 (25); L8 #1, #6, #39, #46 (27); L9 #29 (30); L10 #31; L11 #18; L12 #3; L27 #7–10 (70); L29 #3b; L32 #7; L37 #12; L41 #25, #30, #47 | `.cache/text/vedic/147066945-Vedic-Astrology.txt` |
| KOCH | Koch, *The Spiritual Dimensions*: PDF 51, 71–75, 163–169, 245–250, 261 | `.cache/text/vedic/608985638-Jyotish-the-Spiritual-Dimensions-of-Vedic-Astrology-R-Koch.txt` |
| TRIVEDI | Trivedi, *The Rahu–Ketu Experience*: p.78–79, 121–122, 205 | `.cache/text/vedic/655190687-Astrology-Vedic-Eook-Prash-Trivedi-Rahu-Ketu-Experience.ocr.txt` |
| WEB | anonymous web course: p.21 | `.cache/text/vedic/213761546-116416794-Vedic-Astrology.txt` |
| NADI | Raghuraman, *Vedic Nadi Astrology & Career*: p.17–20 | `.cache/text/vedic/487352180-Jyotish-1996-Vedic-Nadi-Astrology-and-Career-pdf.txt` |
