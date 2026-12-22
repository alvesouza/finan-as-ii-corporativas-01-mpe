---
tags: [video, aula-01, explainer, provenance]
date: 2026-10-09
slug: aula-01-what-is-corporate-finance
---

# Provenance — Class 1: What Is Corporate Finance?

**Thesis.** Modigliani and Miller proved that how you carve the pie cannot change its size;
corporate finance exists because, once insiders' behaviour cannot be contracted on, the
carving changes the size — and a value-creating project can go unfunded.

## Sources (all pages printed; Tirole PDF = printed + 13)

Tirole, *The Theory of Corporate Finance*, Princeton UP (2005 printing of the 1st ed.):

| Used in | Content | Pages |
|---|---|---|
| BeatTwoSides, BeatPie | Introduction: Arrow–Debreu "said little…", MM, "the size of the pie is unaffected by the way it is carved", three asymmetries | 1–3 |
| BeatBerleMeans | Berle–Means 1932; governance definition (Shleifer–Vishny) | 15–16 |
| BeatFourGuises | §1.1.1 four guises; Jensen oil example; RJR Nabisco 10 aircraft / 36 pilots; Maxwell; Tyco > 100 million dollars | 16–17 |
| BeatIceberg | pay ×3 (1980–94), ×2 (1994–2001), 531× vs 42×; pay for luck, 23–33%; WorldCom 7.1 billion dollars; "the averted ones" | 17–20, 23 |
| BeatGrocer | instruments; Jensen–Murphy 0.25%, 3.25 per 1,000; grocer; Hall–Liebman 25 (5.30) | 20–25 |
| BeatOptions | share vs option payoff, max(0, P − P^S); under water; Ascend; > half out of the money in 2002 | 23–24 |
| BeatWatchers | turnover; Gilson 52% vs 19%; active vs speculative monitoring; non-audit fees, 28 of 30 Dow firms; competition quote | 25–29 |
| BeatTwoAgencyProblems | dispersed vs controlling shareholder; family firms (Sraer–Thesmar); Burkart et al.; investor protection and cross-listing | 15, 94, 118 |
| BeatValueAdditivity, BeatPayoutIrrelevance | §2.2 the two MM arguments | 77–78 |
| BeatPuzzle | "Whenever managerial decisions cannot be perfectly specified contractually…"; covenants, incentives, monitoring | 78–79 |
| BeatInternalFinance | Table 2.2, Mayer (1990) | 96 |
| BeatNetEquity | Rajan–Zingales 65% vs 68%; 14%; 1999 equity shares of GFCF | 96–97 |
| BeatLeverage | Table 2.4, White (1991); Bradley et al.; LBOs; Frank–Goyal 0.32 | 98–99 |
| BeatBanksVsMarkets | Table 2.5 (Thesmar, national accounts, 2002) | 99 |
| BeatAnnouncement | Table 2.6, Eckbo–Masulis (1995); bank-loan announcements (James 1987) | 101 |
| BeatTiming | business-cycle facts (i)–(vi); market timing | 101–102 |
| BeatFactsToClasses | §2.6 conclusion | 102 |
| Act IV | §3.2 fixed-investment model: (3.1)–(3.6), IC_b, IR_l, pledgeable income, Ā, agency rent, "one only lends to the rich", 1 + ι = 1/p_H, debt–equity equivalence (§3.2.3) | 115–119 |
| BeatClose | exercises 3.1–3.3 | 144 |

Every table value shown on screen was re-read from the PDF's own text layer on 2026-10-09
(not from the markdown conversion). Fig. 1.2 and Fig. 2.4 were **not** used: their bar values
cannot be assigned to countries in the text layer.

**Not from the course books** (institutional narrative, no numbers): Brazilian controlling-
shareholder structure and non-voting preferred shares; B3 Novo Mercado (one share, one vote,
created 2000); ADR cross-listing by large Brazilian firms; BNDES as a long-term lender; that
Modigliani (1985) and Miller (1990) both received the Nobel prize.

**The founder's calibration** is ours, not Tirole's: I = 100, A = 10, R = 160, p_H = 0.8,
p_L = 0.4, B = 20 (thousand reais). Every derived number is asserted in `check_numbers.py`.

## Assets

None in the first draft: every shape was drawn in Manim. The picture rebuild borrows three photographs and adds pictograms and 3D models; they are listed with their licences under *Picture rebuild* below.

## Build: the first draft (superseded by the picture rebuild below)

| | |
|---|---|
| Manim Community | 0.21.0 |
| ffmpeg | 8.1.1 (gyan.dev full build) |
| Scene kit | `video_explainer` 0.3.0, pip -e from `D:/Documents/Git/Github/Video explainer` |
| Scenes | `scenes_common.py` + `scenes_g1`–`g5.py` → `scenes.py` (`build_scenes.py`); 28 beats, 488 steps, every step the narration names starts on its words via `cue=` |
| Voice | Speechify `george`, model `simba-3.2`, mp3, loudness-normalised; synthesised 2026-12-21; 51,977 characters billed; key from `.env` (not recorded) |
| Pauses | 45 `[pause]` markers (thinned from 106 on 2026-12-21), each a real 1.2 s silence inside the clip; beat `seconds` are measured clip lengths, pauses included |
| Narration | 3,341.016 s measured (55.7 min); `--from-script` had estimated 48.0 min at 195 wpm |
| Gates | `beatcheck . --rendered`: 28/28 ok, render − narration within −0.00…+0.06 s; `layoutcheck .`: 28/28 clean |
| Draft | `aula-01-what-is-corporate-finance-480p.mp4`, 854×480, 15 fps, h264 + aac, 3,341.781 s (55 min 42 s), 100.83 MB, drift 0.0 ms (tolerance 40 ms); compiled 2026-12-21 |
| SHA-256 (draft) | `7E79AA6852FDC08F816B632747B9C8E0CA24AE6C07DBB16EED3ED1F78C008AAC` |
| Subtitles | `aula-01-what-is-corporate-finance-480p.srt`, 823 word-timed cues on real slot starts, written by `explainer-compile` |

Per beat (seconds): narration / render.

| Beat | Narration | Render |
|---|---|---|
| BeatOpen | 72.600 | 72.599 |
| BeatTwoSides | 143.064 | 143.064 |
| BeatBerleMeans | 108.384 | 108.399 |
| BeatFourGuises | 119.904 | 119.931 |
| BeatIceberg | 119.544 | 119.599 |
| BeatGrocer | 117.168 | 117.200 |
| BeatOptions | 119.712 | 119.733 |
| BeatWatchers | 109.752 | 109.800 |
| BeatTwoAgencyProblems | 137.880 | 137.933 |
| BeatPie | 114.048 | 114.065 |
| BeatValueAdditivity | 167.928 | 167.932 |
| BeatPayoutIrrelevance | 196.320 | 196.333 |
| BeatPuzzle | 139.224 | 139.266 |
| BeatInternalFinance | 130.416 | 130.467 |
| BeatNetEquity | 99.216 | 99.267 |
| BeatLeverage | 118.992 | 119.000 |
| BeatBanksVsMarkets | 96.432 | 96.466 |
| BeatAnnouncement | 81.888 | 81.933 |
| BeatTiming | 85.848 | 85.867 |
| BeatFactsToClasses | 73.728 | 73.733 |
| BeatSetup | 142.968 | 142.998 |
| BeatIncentive | 149.064 | 149.066 |
| BeatThreshold | 138.072 | 138.132 |
| BeatRicherFounder | 129.360 | 129.399 |
| BeatComparativeStatics | 103.584 | 103.599 |
| BeatStep | 133.464 | 133.467 |
| BeatMMRecovered | 100.104 | 100.133 |
| BeatClose | 92.352 | 92.400 |
| **Total** | **3341.781** | **3341.781** |

## Companion

`companion.html` — *The Rationing Threshold*, an interactive page on Tirole §3.2 (six sliders:
A, B, p_L, R, p_H, I; the step chart, the pledgeable-income bars, live figures, ∂Ā/∂·). Built
unrequested by a scene agent on 2026-10-09; kept at the user's request (2026-10-10) after
review: every expression matches (3.1)–(3.6), including ∂Ā/∂p_L = p_H B/Δp² and
∂Ā/∂p_H = −R − p_L B/Δp², which the video does not show; defaults are the video's
calibration. One fix: a footer reference to a non-existent notes file was removed. Loads
Google Fonts; otherwise self-contained. Note: its "B = 15" preset answers the viewer exercise
posed in BeatClose.

## Fixed after the first draft (2026-10-10)

- `BeatThreshold`: the "constraint fails" note now clears when the "can be negative" aside
  starts.
- `BeatBerleMeans`: the shareholder grid was shown via `show()`, which recentred it away from
  the arrow laid out against it; the early step now shows a copy.

## Reworked for video_explainer 0.3.0 (2026-12-21)

- Narration synthesised (credits restored); `build_beats.py` deleted -- `speechify-tts
  --from-script script.md` now builds `beats.json`, and `explainer-compile` writes the `.srt`.
  The old hand-built `aula-01-what-is-corporate-finance.srt` was deleted.
- `[pause]` is now real silence in the audio, not 2.5 s of held frames; `scenes_common.py`
  no longer assumes held pauses. Pauses thinned to those after results land.
- 463 `cue=` phrases added across the five group files (cues checked against the measured
  word marks; `Beat.run` raises on a missing or out-of-order cue).
- `BeatInternalFinance`: one step added ("Tirole draws three conclusions") to meet the
  15-step floor for its measured 130 s.
- `BeatBanksVsMarkets`: row label "securities other than stocks" overflowed its cell; now
  "non-stock securities", columns re-balanced. `BeatFactsToClasses`: "some countries borrow
  from banks, others from markets" overflowed; now "some borrow from banks, others from
  markets".

## Known issues

- `script.md` beat headings still carry the first-draft budgets (`--from-script` flags 15
  beats as thin against them); the measured narration, not the heading, sets each beat's
  length.
- A cached re-render of `BeatBanksVsMarkets` came out 0.1 s short (96.333 s against 96.432 s
  of narration, 32 ms drift); re-rendering with `--disable_caching` gave 96.466 s.

## Picture rebuild (2026-12-22)

The narration is unchanged: the same clips, no new synthesis, no characters billed. Every beat was redrawn so that the picture shows what the voice is naming at that moment: line drawings and pictograms, charts that build, photographs with their credit, and 3D models. The first draft described above is superseded by this file.

| Item | Value |
|---|---|
| Kit | `video_explainer` 0.4.8, editable from `../Video explainer`; Manim Community Edition 0.21.0 |
| Render | `-qm`, 1280×720, 30 fps, all 28 beats, one process per beat |
| File | `aula-01-what-is-corporate-finance-720p.mp4`: h264 1280×720 + aac; **3,341.453 s (55.7 min)**, 179.51 MB |
| SHA-256 | `253aa244667eb707f6c06df80ec773295ebe4b61b65aa32646c8ae9a2b5c758c` |
| Drift | **1.8 ms** (`explainer-compile`, tolerance 40 ms) |
| Subtitles | `aula-01-what-is-corporate-finance-720p.srt`, written by `explainer-compile` from the word marks |
| Walk | `layoutcheck . --min-text 20 --min-math 28`: 28/28 scenes pass the walk |
| Step gate | `beatcheck . --rendered`: all pass; 28/28 beats written, 1201 steps, 2.8 s per step average |
| Picture gate | `stillcheck .`: all pass; 55.7 min measured; frozen 39% of the time; longest still 6.2 s; 0 stills over 6.5 s; empty picture 0.3 min (0%) |
| Scene code | `scenes_common.py` + `scenes_g*.py` (1201 `b.step` calls), merged by `build_scenes.py` into the generated `scenes.py` |

### Before and after

Both files measured the same way, with `stillcheck` (4 frames a second, picture area only, title and caption rows excluded).

| Measure | First draft (`aula-01-what-is-corporate-finance-480p.mp4`) | Rebuild (`aula-01-what-is-corporate-finance-720p.mp4`) |
|---|---|---|
| Frozen (stills of 2 s or more) | 94% | 39% |
| Longest still | 83.2 s | 6.2 s |
| Stills over 6.5 s | 174 | 0 |
| Picture area empty | 9.1 min | 0.3 min |
| Picture area in use (median) | 36% | 49% |

### What the pictures are made of

- **Pictograms:** 69 different Tabler outline icons (MIT licence), bundled with the kit.
- **Photographs**, all from Wikimedia Commons; the credit line is drawn under each one on screen:

| File | Commons title | Author | Licence | Retrieved |
|---|---|---|---|---|
| `assets/modigliani.jpg` | [File:Franco Modigliani.jpg](https://commons.wikimedia.org/wiki/File:Franco_Modigliani.jpg) | Umofomia | CC BY-SA 3.0 | 2026-12-21 |
| `assets/jean-tirole.jpg` | [File:Jean Tirole (cropped).jpg](https://commons.wikimedia.org/wiki/File:Jean_Tirole_(cropped).jpg) | Ecole polytechnique Université Paris-Saclay | CC BY-SA 2.0 | 2026-12-21 |
| `assets/adolf-berle.jpg` | [File:Adolf Augustus Berle NYWTS cropped.jpg](https://commons.wikimedia.org/wiki/File:Adolf_Augustus_Berle_NYWTS_cropped.jpg) | Walter Albertin, New York World-Telegram and the Sun | Public domain | 2026-12-21 |

- **3D models**, written as Sculta-Pipe scripts in `models/` and rendered to frames with `explainer-art model models --into . --frames 180` (Sculta 0.4.7, `sculta-3d` on npm, GPL-3.0-or-later; the frames live in the ignored `build/models/`):

| Script | Frames | Used as |
|---|---|---|
| `models/debt-equity-pie.sculta` | 180 | a clip played on its cue |
| `models/funding.sculta` | 180 | a clip played on its cue |
| `models/iceberg.sculta` | 180 | a turntable |

### Per beat

| Beat | Narration (s) | Render (s) | Frozen | Longest still (s) | Area in use |
|---|---|---|---|---|---|
| `BeatOpen` | 72.600 | 72.633 | 25% | 3.5 | 58% |
| `BeatTwoSides` | 143.064 | 143.032 | 49% | 5.8 | 51% |
| `BeatBerleMeans` | 108.384 | 108.400 | 51% | 5.8 | 56% |
| `BeatFourGuises` | 119.904 | 119.933 | 56% | 5.8 | 53% |
| `BeatIceberg` | 119.544 | 119.567 | 10% | 4.0 | 43% |
| `BeatGrocer` | 117.168 | 117.200 | 34% | 4.5 | 48% |
| `BeatOptions` | 119.712 | 119.733 | 41% | 4.8 | 47% |
| `BeatWatchers` | 109.752 | 109.766 | 46% | 5.0 | 44% |
| `BeatTwoAgencyProblems` | 137.880 | 137.900 | 40% | 4.5 | 53% |
| `BeatPie` | 114.048 | 114.062 | 21% | 3.0 | 58% |
| `BeatValueAdditivity` | 167.928 | 167.933 | 25% | 4.2 | 52% |
| `BeatPayoutIrrelevance` | 196.320 | 196.331 | 20% | 5.2 | 60% |
| `BeatPuzzle` | 139.224 | 139.233 | 41% | 5.0 | 50% |
| `BeatInternalFinance` | 130.416 | 130.433 | 46% | 5.5 | 46% |
| `BeatNetEquity` | 99.216 | 99.233 | 36% | 4.8 | 41% |
| `BeatLeverage` | 118.992 | 118.999 | 44% | 4.5 | 55% |
| `BeatBanksVsMarkets` | 96.432 | 96.431 | 33% | 4.0 | 43% |
| `BeatAnnouncement` | 81.888 | 81.900 | 44% | 3.8 | 51% |
| `BeatTiming` | 85.848 | 85.866 | 19% | 5.0 | 51% |
| `BeatFactsToClasses` | 73.728 | 73.733 | 24% | 3.2 | 62% |
| `BeatSetup` | 142.968 | 143.000 | 51% | 6.2 | 42% |
| `BeatIncentive` | 149.064 | 149.067 | 46% | 4.8 | 41% |
| `BeatThreshold` | 138.072 | 138.100 | 45% | 4.5 | 43% |
| `BeatRicherFounder` | 129.360 | 129.367 | 48% | 3.5 | 44% |
| `BeatComparativeStatics` | 103.584 | 103.600 | 48% | 5.0 | 49% |
| `BeatStep` | 133.464 | 133.467 | 52% | 5.5 | 42% |
| `BeatMMRecovered` | 100.104 | 100.133 | 49% | 4.8 | 40% |
| `BeatClose` | 92.352 | 92.367 | 49% | 5.0 | 60% |
| **TOTAL** | 3341.451 | 3341.453 | | | |

### Fixed after the first 720p compile (2026-12-22)

The first 720p compile passed every gate and still had defects the gates could not see. They
were found by reading contact sheets and storyboards, turned into checks in the kit
(`video_explainer` 0.4.5 to 0.4.8), and the beats concerned were rendered again.

- **Content that never appeared (7 beats).** Two animations on one drawing in the same step:
  Manim keeps only the last. Pictograms drawn and recoloured at once came out as a few dots
  (`BeatBanksVsMarkets`, `BeatInternalFinance`), France's bar in `BeatInternalFinance` was never
  drawn, and actors named by the voice stayed grey. The kit now plays such animations in turn.
  Re-rendered: `BeatTwoSides`, `BeatBerleMeans`, `BeatGrocer`, `BeatPayoutIrrelevance`,
  `BeatPuzzle`, `BeatInternalFinance`, `BeatBanksVsMarkets`.
- **A pulse on a picture repainted it.** `Indicate` on the portraits of Berle and Tirole
  (`BeatBerleMeans`) and on the iceberg (`BeatIceberg`) showed them as a slab of the highlight
  colour; the kit now leaves pixels alone. Berle's credit line was cut mid-word and is whole.
- **Formulas over formulas.** In `BeatPayoutIrrelevance` equation (2) stayed on screen, dimmed,
  under line eight and under the closing text: the kit's collision check did not see formulas
  at all. It leaves when line six begins. The same beat's block labels ran out of their blocks
  in black on black; they are now beside the blocks, in the block's colour.
- **Text on drawings (5 beats).** `BeatPayoutIrrelevance`: the four flow captions lay on the
  actors and the coins; they sit in the clear space above and below the firm. `BeatThreshold`:
  "at most the pledgeable income" was wider than the gap between lenders and project; it is on
  two lines. `BeatGrocer`: the refusal arrow and its cross lay on the manager's name.
  `BeatAnnouncement`: "-3.1%" touched the category label under it. `BeatTiming`: "trade
  credit" touched a pictogram.

### What was checked, and what was not

- The gates in the table above, on the final file. `check_numbers.py` passes.
- Every beat walked with `layoutcheck` after the last change; the walk now also fails on a
  formula over a formula, text on a pictogram and text across a box edge.
- Contact sheets (one frame every 15 s) of the first 720p compile read in full. The beats
  edited by hand after that were looked at on their storyboards, and each new compile was
  compared with the one before it at two frames a second (`tools/compare_renders.py`): the
  twelve to sixteen most different moments side by side, which is not every changed beat.
- **Not done:** nobody has watched the video from start to end with the sound on. That each
  step starts on its words is enforced by the kit (a cue that is not in the narration, or is
  out of order, raises), not judged by ear.

### Known imperfections

- Merton Miller appears as a pictogram in a frame beside Modigliani's photograph, not as a
  photograph.
- A change of picture cross-fades: for about a second the old picture is still leaving while
  the new one draws over it.
- The checks do not see an arrow drawn through a name, only pictograms and boxes; the ones
  found by eye are fixed, others may remain.
- `script.md` beat headings still carry the first-draft budgets (see *Known issues*).
