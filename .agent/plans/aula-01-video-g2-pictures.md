# Plan: redraw the pictures of group 2, Topic 1 video (aula-01-what-is-corporate-finance)

Date: 2026-12-21. Scope: `Videos/aula-01-what-is-corporate-finance/scenes_g2.py` (new), plus
`models/` and `assets/` files it needs. Narration, `beats.json`, `audio/`, `scenes_common.py`,
the other groups' files and the kit are not touched. Brief: picture-first rebuild, kit 0.4.

## Beats (in order) and their pictures

| Beat | s | Pictures |
|---|---|---|
| `BeatPie` | 114.0 | Modigliani (Commons photograph) and Miller (drawn), 1958; the firm, its income and its claims with coin streams, the five financing choices; the Sculta pie carved two ways (`Run` on "the size of the pie is unaffected"); the five conditions lit one by one; risk neutrality off the list, states with their state prices, every unit of income to somebody; the detonator, the conditions relaxed, two proofs on p. 78 |
| `BeatValueAdditivity` | 167.9 | payoff chart (income R against what each claim gets) beside the seven lines: equity curve, debt curve, the two cases as a stacked state marker, the sum on the 45-degree line, the face value sliding with the sum unmoved, D to zero (all equity); the worked example as payoff bars in the two states beside the Sculta pie (40/60, then 75/25); the identity, and the income that is never produced |
| `BeatPayoutIrrelevance` | 196.3 | the firm with its four cash streams (revenue, new shares in; dividends, investment out) beside the eight lines: the share bought at t and paid at t+1; money in equals money out, term by term; shares times price; the substitution with the new-share term merging into next period's value; the discounted sum on a timeline; what survived and what disappeared; a larger payout met by a larger issue |
| `BeatPuzzle` | 139.2 | the founder's project as bars (100, 128, +28), the claim worth 90, "funded" in red and crossed out; the two proofs ticked and the missing premise; decisions, incentives, the size of the pie, the split; a second Sculta clip: the insider's slice thins and the pie shrinks; the three remedies and what each costs; the two pies side by side |
| `BeatInternalFinance` | 130.4 | Table 2.2 as twenty bars on one scale (rows: retentions, loans, bonds, new shares; columns: five countries), each growing on its number; the three conclusions marked on the bars; the order of distance as three sources streaming money to the firm |
| `BeatNetEquity` | 99.2 | 65 issued against 68 retired, the net in red; the 14 per cent share; the 1999 bars; shareholders and the firm, two ways of handing over money |
| `BeatLeverage` | 119.0 | five columns split into equity and debt with the debt-equity ratio over each; utilities, buyouts, the stable aggregate; who borrows, as two groups of drawings; the same drawings recoloured outsider / insider |
| `BeatBanksVsMarkets` | 96.4 | Table 2.5 as bars (bonds, credit, stocks; six countries); market-based and bank-based columns, Brazil joining the second; a bank and a bondholder watching the firm |
| `BeatAnnouncement` | 81.9 | the share price against the market on the announcement day; Table 2.6 as bars hanging from zero; the pie that an announcement should not move, and the 3 per cent that goes; what the issue tells the market |

## Decisions

- Colour roles from `scenes_common.py`. Debt is `OUT` (teal); outside equity is a pale teal
  (`TEAL_A`), because both are outsiders' claims in the Modigliani-Miller world; `INS` (blue)
  enters the pie only in `BeatPuzzle`, with the founder's slice.
- Derivations: picture in the `left` slot, algebra in the `right` slot, so the picture can be
  replaced while the numbered lines stay. Lines not referred back to are cleared.
- Table figures exactly as in `scenes_old.py` / `check_numbers.py`; bars on a common scale.
- Sculta: `models/debt-equity-pie.sculta` (clip; frame 40 = 40 % debt, frame 96 = 75 %, the
  worked example) and `models/pie-shrinks.sculta` (clip; the insider's slice thins, then the
  pie shrinks to half, 64 of 128 in the video's calibration).
- Photograph: `File:Franco Modigliani.jpg` (Commons, CC BY-SA 3.0). Commons has no picture of
  Merton Miller: he is drawn.

## Gates, per beat, in order

`layoutcheck . --file scenes_g2.py --scene <Beat>` until `ok`; read
`build/storyboard/<Beat>.png`; render at `-ql`; `stillcheck . --scene <Beat> --quality 480p15`
until `ok`; pull frames with ffmpeg and look. No commit, no push, no TTS.
