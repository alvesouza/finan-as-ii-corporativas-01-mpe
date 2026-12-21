"""Shared header for the aula-01-what-is-corporate-finance scenes (picture-first, kit 0.4).

Scenes are written in groups (scenes_g1.py, scenes_g2.py, ...) that import this file, and
are concatenated into scenes.py by build_scenes.py for the single-module render the compiler
needs. The narration is fixed: script.md, beats.json and audio/ are never edited here, and
every `cue=` is a phrase that the beat's narration really says.

Colour roles, fixed for the whole video and declared in plan.md:
    INS    BLUE    insiders: founder, manager     FOCUS  YELLOW  the live object of attention
    OUT    TEAL    outsiders: investors, lenders  MUTED  GREY    background, what is past
    BROKEN RED     what breaks                    KEEP   GREEN   what survives
"""
from manim import *
from video_explainer import (BODY, HEAD, LABEL, NUMBER, Beat, Halt, PayoffMatrix, Run, Stage,
                             actor, axes_panel, bars, drift, eq, flow, icon, model, note, photo,
                             stream, table, text, title)
from video_explainer.manim_kit import Later

INS, OUT, FOCUS, MUTED, BROKEN, KEEP = BLUE, TEAL, YELLOW, GREY_B, RED, GREEN


def badge(mob, name="check", colour=KEEP, size=0.8):
    """A small mark on a drawing's upper-right corner: a tick, a cross."""
    return icon(name, size, colour).move_to(mob.get_corner(UR))
