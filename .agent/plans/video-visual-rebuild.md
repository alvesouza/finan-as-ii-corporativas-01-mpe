# Plan: rebuild the pictures of the Topic 1 video (aula-01-what-is-corporate-finance)

Written 2026-12-21, after the 480p draft was watched and judged "a black screen for too
long, and static as well".

## What was measured (stillcheck, on the rendered frames, picture area only)

| Video | Frozen | Longest still | Stills over 6 s | Picture area empty |
|---|---|---|---|---|
| aula-01-what-is-corporate-finance | 94% | 83.5 s | 181 | 9.1 min (16%) |

The typical beat showed its first drawing 10.8 s in. The scenes are titles, captions, small
tables and derivation stacks; little of the lecture is drawn.

## Goal

Same narration, same `beats.json`, same audio (no Speechify calls, no credits). New scenes in
which every beat shows the THING the voice is talking about: the founder, the investors, the
firm between them, the money and the promises that flow, the pie and how it is carved, the
charts, the people whose results these are, with something in the picture changing at least
every 6 s.

## Constraints

- `script.md`, `beats.json` and `audio/` are not touched. Cues come from the existing words.
- Kit: `video_explainer` 0.4.2 (`icon`, `actor`, `flow`, `stream`, `photo`, `drift`, `bars`,
  `model`, `Run`, `PayoffMatrix`, `text`; `Stage.place`, `Stage.show(..., anim=)`).
- Images from the net: Wikimedia Commons only, through `explainer-art get`, which records
  author and licence in `assets/credits.json`. No company logos.
- 3D models: Sculta, through `explainer-art model`; scripts in `models/`.
- Facts and numbers on screen stay exactly those of the script and `check_numbers.py`.

## Method, per beat

1. Read the beat's narration with its word timings. List what it names (who, what, where) and
   what happens (who does what to whom). Each named thing gets a drawing; each action a motion.
2. Write the scene picture-first: the opening drawing at second 0, then one step per named
   thing, cued to its words. Captions only where a number or a quoted phrase must be read.
3. `layoutcheck . --file scenes_gN.py --scene <Beat>`: fix every reported hold, empty stretch
   and collision, then LOOK at `build/storyboard/<Beat>.png`.
4. Render at `-ql --disable_caching`; `stillcheck . --scene <Beat>` must pass.

## Gates (all must pass before compiling)

`check_numbers.py`, `beatcheck --rendered`, `layoutcheck`, `stillcheck`, `explainer-compile`
(drift under 40 ms), then a contact-sheet read of the whole video.

## Order

Three groups in parallel (`scenes_g1.py` beats 1-9, `scenes_g2.py` beats 10-18,
`scenes_g3.py` beats 19-28), then `build_scenes.py`, a full render, compile, measure,
contact sheets, commit and push.
