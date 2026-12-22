"""Topic 1, group 2: Modigliani and Miller, and the financing facts (Tirole, Ch. 2).

Walk:    layoutcheck . --file scenes_g2.py --scene BeatPie
Render:  python -m manim render -ql --media_dir media --disable_caching scenes_g2.py BeatPie
"""
from scenes_common import *

# ---- scenes ----

#: Outside equity. In the Modigliani-Miller beats debt and equity are both outsiders' claims,
#: so both stay in the OUT family: debt is OUT itself, equity its pale tone. INS (blue) enters
#: the pie only when the founder's own slice does, in BeatPuzzle.
G2_EQ = TEAL_A
#: A drawing that is on screen but not yet named, or already dealt with. It is lit (WHITE or
#: its role colour) on the words that name it.
G2_WAIT = GREY_C


def g2_no(name, label, size, colour=G2_WAIT):
    """An actor struck through: the thing a condition assumes away (no taxes, no costs).

    The stroke belongs to `.pic`, so Create draws it with the drawing and FadeToColor
    recolours both.
    """
    a = actor(name, label, size, colour)
    a.pic.add(Line(a.pic.get_corner(DL), a.pic.get_corner(UR), color=colour,
                   stroke_width=1.75 * size / 24 * 100))
    return a


def g2_conditions(size, colour=G2_WAIT):
    """The five conditions of the theorem, in the order the narration lists them."""
    return [actor("arrows-exchange", "complete\nmarkets", size, colour),
            g2_no("coin", "no transaction\ncosts", size, colour),
            g2_no("receipt-tax", "no taxes", size, colour),
            g2_no("gavel", "no bankruptcy\ncosts", size, colour),
            actor("contract", "decisions are\ncontractible", size, colour)]


def g2_pie(deg, r=1.0, first=OUT, rest=G2_EQ, start=90.0):
    """A flat pie carved in two: a slice of `deg` degrees, clockwise from `start`, and the rest.

    The flat cousin of the Sculta pie, for a carving that has to be morphed or marked.
    Returns a VGroup with .slice and .rest.
    """
    a, d = start * DEGREES, deg * DEGREES
    cut = Sector(radius=r, start_angle=a - d, angle=d, fill_color=first, fill_opacity=1,
                 stroke_color=BLACK, stroke_width=3)
    other = Sector(radius=r, start_angle=a, angle=TAU - d, fill_color=rest, fill_opacity=1,
                   stroke_color=BLACK, stroke_width=3)
    group = VGroup(other, cut)
    group.slice, group.rest = cut, other
    return group


class BeatPie(Scene):
    """The benchmark: a pie carved two ways and the same size, and its conditions. 114 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatPie")

        # ---- 1. who, and when
        franco = drift(photo("modigliani", width=3.3), zoom=1.08, seconds=12)
        card = Rectangle(width=franco.image.width, height=franco.image.height, color=GREY_B,
                         stroke_width=2)
        face = icon("user", 2.8, G2_WAIT).move_to(card)
        pair = Group(franco, VGroup(card, face)).arrange(RIGHT, buff=0.7, aligned_edge=UP)
        names = [text("Franco Modigliani", BODY).next_to(franco, DOWN, buff=0.3),
                 text("Merton Miller", BODY).next_to(card, DOWN, buff=0.3)]
        names[1].set_y(names[0].get_y())
        year = text("1958", NUMBER, FOCUS)
        called = VGroup(text('"striking and somewhat\ncounterintuitive"', HEAD, WHITE,
                             line_spacing=0.9),
                        text("Tirole, on their result", LABEL, MUTED)).arrange(DOWN, buff=0.25)
        first = st.place("full", Group(Group(pair, *names),
                                       VGroup(year, called).arrange(DOWN, buff=0.7))
                         .arrange(RIGHT, buff=0.8))

        b.step(first + [FadeIn(franco), Create(card), Create(face)], t=1.0)
        b.step([FadeIn(year, shift=UP * 0.2)], t=0.7, cue="In nineteen fifty-eight")
        b.step([FadeIn(names[0])], t=0.5, cue="Franco Modigliani")
        b.step([FadeIn(names[1]), FadeToColor(face, WHITE)], t=0.6, cue="Merton Miller")
        b.step([Write(called[0]), FadeIn(called[1])], t=1.2, cue="striking and")

        # ---- 2. the firm, its income, the claims on it, and the choices that carve it
        firm = actor("building-factory-2", "the firm", 2.6)
        debt = actor("file-dollar", "debt", 1.3, G2_WAIT)
        equity = actor("certificate", "equity", 1.3, G2_WAIT)
        claims = VGroup(debt, equity).arrange(DOWN, buff=0.3)
        top = VGroup(firm, claims).arrange(RIGHT, buff=3.4)
        pays = [flow(firm, debt, "its income", FOCUS), flow(firm, equity, colour=FOCUS)]
        whole = Brace(claims, RIGHT, color=FOCUS)
        total = text("total value\nof the firm", BODY, FOCUS, line_spacing=0.8) \
            .next_to(whole, RIGHT, buff=0.2)
        choices = [actor(a, w, 1.25, G2_WAIT) for a, w in (
            ("file-dollar", "how much\ndebt"), ("certificate", "how much\nequity"),
            ("lock", "what\ncollateral"), ("sort-ascending-numbers", "who is\nsenior"),
            ("coins", "how much\nin dividends"))]
        row = VGroup(*choices).arrange(RIGHT, buff=0.8, aligned_edge=UP)
        second = st.place("full", VGroup(VGroup(top, *pays, whole, total), row)
                          .arrange(DOWN, buff=0.45))
        coins = [stream(p, n=3, period=3.0, token=icon("coin", 0.45, FOCUS)) for p in pays]

        b.step(second + [Create(firm.pic), FadeIn(firm.cap),
                         Create(VGroup(debt.pic, equity.pic), lag_ratio=0.2),
                         FadeIn(debt.cap), FadeIn(equity.cap),
                         Create(VGroup(*[c.pic for c in choices]), lag_ratio=0.1),
                         *[FadeIn(c.cap) for c in choices]], t=1.2, cue="the total value of a")
        b.step([GrowArrow(pays[0].arrow), GrowArrow(pays[1].arrow), FadeIn(pays[0].cap),
                FadeToColor(debt, OUT), FadeToColor(equity, G2_EQ)]
               + st.add_to("full", coins[0]) + st.add_to("full", coins[1]), t=0.9,
               cue="all the claims on its")
        b.step([GrowFromCenter(whole), FadeIn(total)], t=0.8, cue="is independent")
        for choice, cue in zip(choices, ("How much debt", "how much equity", "what collateral",
                                         "who is senior", "how much is paid in dividends")):
            b.step([FadeToColor(choice, WHITE)], t=0.5, cue=cue)
        b.step([FadeToColor(VGroup(*choices), G2_WAIT), Indicate(total, color=FOCUS)], t=0.9,
               cue="none of it changes")
        b.step([Indicate(debt.pic, color=FOCUS)], t=0.7, cue="It only changes who gets")
        b.step([Indicate(equity.pic, color=FOCUS)], t=0.7, cue="which slice")

        # ---- 3. Tirole's pie: carved one way, then another, and the same size
        pie = model("debt-equity-pie", width=7.0, loop=False)
        tags = [VGroup(Square(0.42, stroke_width=0, fill_color=c, fill_opacity=1),
                       text(w, 40, c)).arrange(RIGHT, buff=0.25)
                for w, c in (("equity", G2_EQ), ("debt", OUT))]
        carved = Group(tags[0], pie, tags[1]).arrange(RIGHT, buff=0.35)
        minis = [g2_pie(54, 0.8, start=27), g2_pie(321.75, 0.8, start=27)]
        same = text("=", NUMBER, FOCUS)
        saying = text('"the size of the pie is unaffected\nby the way it is carved"', HEAD, FOCUS,
                      line_spacing=0.9)
        under = VGroup(VGroup(minis[0], same, minis[1]).arrange(RIGHT, buff=0.4), saying) \
            .arrange(RIGHT, buff=0.9)
        conds = g2_conditions(1.2)
        listed = VGroup(*conds).arrange(RIGHT, buff=0.55, aligned_edge=UP).move_to(under)
        third = st.place("full", Group(carved, VGroup(under, listed)).arrange(DOWN, buff=0.35))
        spot = SurroundingRectangle(conds[4], color=FOCUS, buff=0.14, corner_radius=0.12)

        b.step(third + [FadeIn(pie)], t=1.0, cue="Tirole's image")
        b.step([FadeIn(tags[1], shift=LEFT * 0.2)], t=0.6, cue="a thin slice of debt")
        b.step([FadeIn(tags[0], shift=RIGHT * 0.2)], t=0.6, cue="a large slice of equity")
        b.step([Run(pie, 0.0, 0.45), GrowFromCenter(minis[0])], t=1.4, cue="Now cut it again")
        b.step([Run(pie, 0.45, 1.0)], t=1.6, cue="a large slice of debt")
        b.step([GrowFromCenter(minis[1])], t=0.7, cue="a thin slice of equity")
        b.step([Run(pie, 1.0, 0.0), FadeIn(same, scale=1.5)], t=1.3, cue="Same pie")
        b.step([Run(pie, 0.0, 0.6), FadeIn(saying)], t=2.2, cue="the size of the pie is unaffected")
        b.step([Run(pie, 0.6, 0.2)], t=2.0, cue="the way it is carved")
        # the conditions take the place of the record; the pie stays
        b.step([FadeOut(under), Create(VGroup(*[c.pic for c in conds]), lag_ratio=0.1),
                *[FadeIn(c.cap) for c in conds]], t=1.2, cue="The conditions matter")
        for cond, cue in zip(conds, ("Complete markets", "No transaction costs", "No taxes",
                                     "No bankruptcy costs")):
            b.step([FadeToColor(cond, WHITE)], t=0.5, cue=cue)
        b.step(st.add_to("full", spot, anim=Create), t=0.8, cue="this is the one")
        b.step([Indicate(conds[4].pic, color=FOCUS)], t=0.8, cue="Tirole spells it out")
        b.step([FadeToColor(conds[4], FOCUS)], t=0.7, cue="decisions are themselves contractible")
        b.step([Run(pie, 0.2, 0.75)], t=2.2, cue="Nobody can change the size")

        # ---- 4. not on the list: risk neutrality; each state is valued at its own price
        die = actor("dice-3", "risk neutrality", 3.0, WHITE, BODY)
        wrong = badge(die.pic, "x", BROKEN, 1.3)
        worth = MathTex(r"\text{value}", "=", r"E(\text{payoff})", font_size=56)
        guess = VGroup(VGroup(die, wrong), worth).arrange(DOWN, buff=0.45)
        weather = [icon(s, 2.3, G2_WAIT) for s in ("sun", "cloud", "cloud-storm")]
        price = [icon("tag", 1.3, G2_WAIT) for _ in weather]
        states = VGroup(*[VGroup(w, t).arrange(DOWN, buff=0.3) for w, t in zip(weather, price)]) \
            .arrange(RIGHT, buff=0.6)
        priced = text("each state of the world,\nat its own state price", BODY, GREY_A,
                      line_spacing=0.8)
        fourth = st.place("full", VGroup(guess, VGroup(states, priced).arrange(DOWN, buff=0.45))
                          .arrange(RIGHT, buff=1.3))

        b.step(fourth + [Create(die.pic), Create(VGroup(*weather), lag_ratio=0.2),
                         Create(VGroup(*price), lag_ratio=0.2)], t=1.1,
               cue="One assumption you might expect")
        b.step([Create(wrong)], t=0.6, cue="is not on the list")
        b.step([FadeIn(die.cap)], t=0.5, cue="risk neutrality")
        b.step([Write(worth)], t=1.0, cue="Tirole illustrates the result")
        b.step([Indicate(worth, color=FOCUS)], t=0.8, cue="the algebra is shorter")
        b.step([FadeToColor(VGroup(die, worth), G2_WAIT)], t=0.7, cue="the proof goes through")
        b.step([FadeToColor(VGroup(*weather), WHITE)], t=0.9, cue="each state of the world")
        b.step([FadeToColor(VGroup(*price), FOCUS), FadeIn(priced)], t=0.8,
               cue="at its own state price")

        # ---- 5. what drives it: all the income goes to somebody, and a split can be undone
        income = actor("coins", "the firm's income", 2.8, FOCUS, BODY)
        d2 = actor("file-dollar", "debt", 1.9, G2_WAIT, BODY)
        e2 = actor("certificate", "equity", 1.9, G2_WAIT, BODY)
        holder = actor("user", "an investor\nholding both", 2.8, G2_WAIT, BODY)
        chain = VGroup(income, VGroup(d2, e2).arrange(DOWN, buff=0.4), holder) \
            .arrange(RIGHT, buff=2.2)
        out = [flow(income, d2, colour=OUT), flow(income, e2, colour=G2_EQ)]
        back = [flow(d2, holder, colour=OUT), flow(e2, holder, colour=G2_EQ)]
        fifth = st.place("full", VGroup(chain, *out, *back))
        paid = [stream(f, n=3, period=3.0, token=icon("coin", 0.5, FOCUS)) for f in out]
        undone = [stream(f, n=2, period=3.0, token=icon("coin", 0.5, FOCUS)) for f in back]

        b.step(fifth + [Create(income.pic), FadeIn(income.cap), Create(d2.pic), Create(e2.pic),
                        FadeIn(d2.cap), FadeIn(e2.cap), Create(holder.pic), FadeIn(holder.cap)],
               t=1.1, cue="What drives the result")
        b.step([GrowArrow(out[0].arrow), GrowArrow(out[1].arrow)]
               + st.add_to("full", paid[0]) + st.add_to("full", paid[1]), t=0.8,
               cue="every unit of")
        b.step([FadeToColor(d2, OUT), FadeToColor(e2, G2_EQ)], t=0.6, cue="goes to somebody")
        b.step([FadeToColor(holder, WHITE), GrowArrow(back[0].arrow), GrowArrow(back[1].arrow)]
               + st.add_to("full", undone[0]) + st.add_to("full", undone[1]), t=0.9,
               cue="markets let investors undo")
        b.step([Indicate(holder.pic, color=FOCUS)], t=0.7, cue="split they dislike")

        # ---- 6. a detonator: every later class relaxes one condition; first, prove it twice
        bomb = actor("bomb", "a detonator", 2.4, FOCUS)
        again = g2_conditions(1.15, WHITE)
        held = VGroup(*again).arrange(RIGHT, buff=0.45, aligned_edge=UP)
        breaks = VGroup(*[Line(c.pic.get_corner(UL), c.pic.get_corner(DR), color=BROKEN,
                               stroke_width=8) for c in again])
        relaxed = text('"needed to be relaxed"', BODY, BROKEN)
        upper = VGroup(bomb, VGroup(VGroup(held, breaks), relaxed).arrange(DOWN, buff=0.3)) \
            .arrange(RIGHT, buff=0.8)
        proofs = VGroup(*[VGroup(text(n, NUMBER, KEEP), text(w, BODY, WHITE, line_spacing=0.8))
                          .arrange(RIGHT, buff=0.3)
                          for n, w in (("1", "debt and equity\nadd up to the firm"),
                                       ("2", "dividends\ndo not matter"))]) \
            .arrange(RIGHT, buff=1.0)
        page = text("Tirole, p. 78", BODY, MUTED)
        sixth = st.place("full", VGroup(upper, VGroup(proofs, page).arrange(RIGHT, buff=0.9))
                         .arrange(DOWN, buff=0.6))

        b.step(sixth + [Create(bomb.pic), FadeIn(bomb.cap),
                        Create(VGroup(*[c.pic for c in again]), lag_ratio=0.1),
                        *[FadeIn(c.cap) for c in again]], t=1.2,
               cue="He calls the theorem a detonator")
        b.step([Circumscribe(held, color=FOCUS, buff=0.12)], t=1.0,
               cue="a benchmark whose assumptions")
        b.step([FadeIn(relaxed, shift=UP * 0.2)], t=0.6, cue="needed to be relaxed")
        b.step([Create(breaks, lag_ratio=0.5)], t=2.0, cue="Everything you will study")
        b.step([FadeToColor(VGroup(held, breaks, relaxed, bomb), G2_WAIT)], t=0.7,
               cue="So before relaxing anything")
        b.step([FadeIn(proofs[0], shift=UP * 0.2)], t=0.7, cue="let us prove it")
        b.step([FadeIn(proofs[1], shift=UP * 0.2)], t=0.7, cue="twice")
        b.step([FadeIn(page)], t=0.6, cue="on page seventy-eight")
        b.run()


def g2_tween(mob, make, a, b):
    """Redraw `mob` as make(x) while x runs from a to b over the step.

    For a state sliding along its axis or a threshold moving. `make` builds the drawing for
    one value, with the same parts in the same order as `mob`; it is called when the step
    plays, so it may use coordinates that st.place has fixed.
    """
    return UpdateFromAlphaFunc(mob, lambda m, t: m.become(make(a + (b - a) * t)))


def g2_at(clip, at):
    """Put a model's clip at position `at` (0 to 1) before it is first shown."""
    Run(clip, at, at).interpolate_mobject(1.0)
    return clip


def g2_rows(lines, width=5.7, pitch=0.82):
    """Algebra lines on a fixed pitch, left edges aligned, a long line shrunk to `width`."""
    for k, line in enumerate(lines):
        if line.width > width:
            line.scale_to_fit_width(width)
        line.move_to(DOWN * pitch * k).align_to(LEFT * width / 2, LEFT)
    return VGroup(*lines)


class BeatValueAdditivity(Scene):
    """Proof 1 beside its payoff chart, then the worked example beside the pie. 168 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatValueAdditivity")
        D0, STATES = 4.0, (1, 3, 5, 7, 9)

        # ---- 1. the chart: the firm's income in a state, and what each claim is paid out of it
        ax, plot = axes_panel([0, 10, 10], [0, 10, 10], "the firm's income, R", None,
                              width=4.0, height=3.5)
        diag = Line(ax.c2p(0, 0), ax.c2p(10, 10), color=G2_WAIT, stroke_width=4)
        key = VGroup(text("paid to", LABEL, GREY_A),
                     *[VGroup(Square(0.26, stroke_width=0, fill_color=c, fill_opacity=1),
                              text(w, LABEL, c)).arrange(RIGHT, buff=0.12)
                       for w, c in (("debt", OUT), ("equity", G2_EQ))]) \
            .arrange(RIGHT, buff=0.35).next_to(ax, UP, buff=0.25).align_to(ax, LEFT)
        d_tex = MathTex("D", font_size=40, color=OUT)
        v_tex = [MathTex("V_D", font_size=36, color=OUT), MathTex("V_E", font_size=36, color=G2_EQ)]

        def stack(x, low, top, dc=OUT, ec=G2_EQ, w=0.9):
            """A column at x: debt's part from 0 to `low`, equity's part from `low` to `top`."""
            def piece(y0, y1, c):
                p0, p1 = ax.c2p(x - w / 2, y0), ax.c2p(x + w / 2, max(y1, y0 + 0.02))
                return Rectangle(width=p1[0] - p0[0], height=p1[1] - p0[1], stroke_width=0,
                                 fill_color=c, fill_opacity=0.95).move_to((p0 + p1) / 2)
            return VGroup(piece(0, low, dc), piece(low, top, ec))

        def bar(r, d=D0, dc=OUT, ec=G2_EQ):
            return stack(r, min(r, d), r, dc, ec)

        def curves(d):
            lend = VMobject(color=OUT, stroke_width=6).set_points_as_corners(
                [ax.c2p(0, 0), ax.c2p(d, d), ax.c2p(10, d)])
            own = VMobject(color=G2_EQ, stroke_width=6).set_points_as_corners(
                [ax.c2p(0, 0), ax.c2p(d, 0), ax.c2p(10, 10 - d)])
            return VGroup(lend, own)

        def guides(d):
            d = max(d, 0.06)
            return VGroup(DashedLine(ax.c2p(0, d), ax.c2p(10, d), color=OUT, stroke_width=2.5),
                          DashedLine(ax.c2p(d, 0), ax.c2p(d, d), color=OUT, stroke_width=2.5),
                          d_tex.copy().next_to(ax.c2p(0, d), LEFT, buff=0.12))

        def states(d):
            return VGroup(*[bar(r, d) for r in STATES])

        def mean(d):
            low = sum(min(r, d) for r in STATES) / len(STATES)
            col = stack(11.7, low, sum(STATES) / len(STATES), w=1.1)
            marks = [t.copy().next_to(part, RIGHT, buff=0.1) for t, part in zip(v_tex, col)]
            marks[0].set_opacity(min(1.0, low / 0.6))
            return VGroup(col, *marks)

        plain = lambda r: bar(r, D0, GREY_A, GREY_A)                       # noqa: E731
        one, lines, kink = plain(6.0), curves(D0), guides(D0)
        many, avg = states(D0), mean(D0)
        e_r = MathTex("E(R)", font_size=40, color=FOCUS).next_to(avg[0], UP, buff=0.12)
        summed = text("the sum: R", LABEL, FOCUS).next_to(ax.c2p(10, 10), UL, buff=0.05)
        chart = VGroup(plot, key, diag, lines, kink, one, many, avg, e_r, summed)

        # the cast, in the right half until the lines begin
        goal = VGroup(icon("file-dollar", 1.4, OUT), MathTex("+", font_size=64),
                      icon("certificate", 1.4, G2_EQ), MathTex("=", font_size=64),
                      icon("building-factory-2", 1.6, WHITE)).arrange(RIGHT, buff=0.3)
        named = [VGroup(MathTex(s, font_size=60, color=c),
                        text(w, LABEL, GREY_A, line_spacing=0.8)).arrange(RIGHT, buff=0.4)
                 for s, c, w in (("R", WHITE, "the firm's income:\nrandom"),
                                 ("D", OUT, "the face value\nowed to debtholders"))]
        worth = MathTex(r"\text{value}", "=", "E(", r"\text{payoff}", ")", font_size=50)
        cast = VGroup(goal, *named, worth).arrange(DOWN, buff=0.55, aligned_edge=LEFT)

        b.step(st.place("left", chart) + st.place("right", cast)
               + st.show("title", title("Proof 1: debt and equity add up to the firm"))
               + [Create(ax), FadeIn(plot[1:]), Create(diag), Create(goal, lag_ratio=0.2)], t=1.4)
        b.step([FadeIn(named[0]), GrowFromEdge(one, DOWN)], t=0.8, cue="Let R be the firm's")
        b.step([g2_tween(one, plain, 6.0, 2.5)], t=0.8, cue="random income")
        b.step([g2_tween(one, plain, 2.5, 8.5)], t=0.8, cue="of the period")
        b.step(st.show("note", note("in this beat, R is the firm's total income"))
               + [Indicate(named[0][0], color=FOCUS)], t=0.8, cue="in this beat R is")
        b.step([g2_tween(one, plain, 8.5, 7.0)], t=0.8, cue="mean something slightly different")
        b.step(st.clear("note") + [FadeIn(named[1]), Create(kink[0]), Create(kink[1]),
                                   FadeIn(kink[2])], t=1.0, cue="firm owes its debtholders")
        b.step([Write(worth)], t=1.0, cue="Investors are risk-neutral")
        b.step([Indicate(worth[3], color=FOCUS)], t=0.8, cue="worth its expected payoff")
        b.step([Indicate(VGroup(worth[2], worth[4]), color=FOCUS, scale_factor=1.5)], t=0.9,
               cue="round brackets")
        b.step([Indicate(goal[2], color=FOCUS)], t=0.8, cue="the letter for equity")

        # ---- 2. the lines, each answered on the chart
        l1 = MathTex(r"\text{equity pays}\ ", r"\max(0,\,R-D)", font_size=44)
        l2 = MathTex(r"\text{debt pays}\ ", r"\min(R,\,D)", font_size=44)
        l3 = MathTex(r"R\ge D:\ ", "(R-D)", "+", "D", "=", "R", font_size=44)
        l4 = MathTex(r"R<D:\ ", "0", "+", "R", "=", "R", font_size=44)
        l6 = MathTex("V_E", "+", "V_D", "=", "E(R)", font_size=48)
        l7 = text("no D on the right:\nindependent of leverage", BODY, KEEP, line_spacing=0.8)
        l5 = MathTex(r"\max(0,\,R-D)", "+", r"\min(R,\,D)", "=", "R", font_size=44)
        for line, tones in ((l1, {1: G2_EQ}), (l2, {1: OUT}), (l3, {1: G2_EQ, 3: OUT}),
                            (l4, {1: G2_EQ, 3: OUT}), (l5, {0: G2_EQ, 2: OUT, 4: FOCUS}),
                            (l6, {0: G2_EQ, 2: OUT, 4: FOCUS})):
            for k, tone in tones.items():
                line[k].set_color(tone)
        page = g2_rows([l1, l2, l3, l4, l6, l7], pitch=0.86)
        if l5.width > 5.7:
            l5.scale_to_fit_width(5.7)
        l5.move_to((l3.get_center() + l4.get_center()) / 2).align_to(l3, LEFT)
        proof = st.place("right", VGroup(page, l5))
        # labels beside the state's column, measured where the chart now stands
        high, short = bar(8.0), bar(2.5)
        left_over = MathTex("R-D", font_size=36, color=G2_EQ).next_to(high[1], RIGHT, buff=0.1)
        nothing = MathTex("0", font_size=40, color=G2_EQ).next_to(short, UP, buff=0.1)
        in_full = MathTex("D", font_size=36, color=OUT).next_to(high[0], RIGHT, buff=0.1)
        all_of_it = MathTex("R", font_size=36, color=OUT).next_to(short, UP, buff=0.1)
        tip = lambda r: Dot(ax.c2p(r, r), color=FOCUS, radius=0.09)        # noqa: E731
        tips = [tip(8.0), tip(2.5)]

        # line 1: equity
        b.step(proof + [g2_tween(one, lambda r: bar(r, D0, GREY_A, G2_EQ), 7.0, 8.0)], t=0.9,
               cue="what do the shareholders get")
        b.step(st.add_to("left", left_over, anim=Write), t=0.7, cue="what is left")
        b.step([FadeOut(left_over), g2_tween(one, lambda r: bar(r, D0, GREY_A, G2_EQ), 8.0, 2.5)],
               t=0.9, cue="If income falls short")
        b.step(st.add_to("left", nothing), t=0.5, cue="get zero")
        b.step([Write(l1)], t=1.0, cue="So equity pays")
        b.step([Create(lines[1])], t=1.1, cue="zero and R minus D")
        # line 2: debt
        b.step([FadeToColor(l1, G2_WAIT), FadeOut(nothing),
                g2_tween(one, bar, 2.5, 8.0)], t=0.9, cue="what do the debtholders get")
        b.step(st.add_to("left", in_full, anim=Write), t=0.6, cue="paid in full")
        b.step([FadeOut(in_full), g2_tween(one, bar, 8.0, 2.5)], t=0.8, cue="If not")
        b.step(st.add_to("left", all_of_it), t=0.5, cue="everything there is")
        b.step([Write(l2)], t=0.9, cue="So debt pays")
        b.step([Create(lines[0])], t=1.0, cue="minimum of R and D")
        # lines 3 and 4: the two cases
        b.step([FadeToColor(l2, G2_WAIT), FadeOut(all_of_it)], t=0.6, cue="add them")
        b.step([Write(l3[0]), g2_tween(one, bar, 2.5, 8.0)], t=0.8, cue="R is at least D")
        b.step([Write(l3[1]), Indicate(one[1], color=FOCUS)], t=0.7, cue="Equity gets R minus D")
        b.step([Write(l3[2:4]), Indicate(one[0], color=FOCUS)], t=0.7, cue="debt gets D")
        b.step([Write(l3[4:])] + st.add_to("left", tips[0], anim=GrowFromCenter), t=0.6,
               cue="the sum is R")
        b.step([FadeToColor(l3, G2_WAIT), FadeOut(tips[0]), Write(l4[0]),
                g2_tween(one, bar, 8.0, 2.5)], t=0.9, cue="R is below D")
        b.step([Write(l4[1])], t=0.5, cue="Equity gets zero")
        b.step([Write(l4[2:4]), Indicate(one[0], color=FOCUS)], t=0.6, cue="debt gets R")
        b.step([Write(l4[4:])] + st.add_to("left", tips[1], anim=GrowFromCenter), t=0.6,
               cue="the sum is R")
        # line 5: every state
        b.step([FadeOut(tips[1]), g2_tween(one, bar, 2.5, 9.5)], t=2.0, cue="in every state")
        b.step([FadeOut(l3), FadeOut(l4), Write(l5)], t=1.4, cue="the maximum of zero")
        b.step([FadeToColor(diag, FOCUS), FadeIn(summed), g2_tween(one, bar, 9.5, 5.0)], t=1.0,
               cue="equals R")
        b.step([g2_tween(lines, curves, D0, 6.5), g2_tween(kink, guides, D0, 6.5),
                g2_tween(one, lambda d: bar(5.0, d), D0, 6.5)], t=1.5,
               cue="The face value has cancelled")
        b.step([g2_tween(lines, curves, 6.5, D0), g2_tween(kink, guides, 6.5, D0),
                g2_tween(one, lambda d: bar(5.0, d), 6.5, D0)], t=1.3, cue="state by state")
        # line 6: expectations
        b.step([FadeToColor(l5, G2_WAIT), FadeOut(one), FadeIn(many, lag_ratio=0.15)], t=1.0,
               cue="take expectations")
        b.step([Write(l6[:3]), GrowFromEdge(avg[0], DOWN), FadeIn(avg[1]), FadeIn(avg[2])], t=1.0,
               cue="The value of equity plus")
        b.step([Write(l6[3:]), FadeIn(e_r, shift=UP * 0.15)], t=0.8, cue="equals the expected value")
        # line 7: no D on the right-hand side
        b.step([Circumscribe(l6[4], color=FOCUS)], t=1.0, cue="the right-hand side")
        b.step([FadeIn(l7), g2_tween(lines, curves, D0, 7.0), g2_tween(kink, guides, D0, 7.0),
                g2_tween(many, states, D0, 7.0), g2_tween(avg, mean, D0, 7.0)], t=1.8,
               cue="Total value is independent")
        b.step([g2_tween(lines, curves, 7.0, 2.0), g2_tween(kink, guides, 7.0, 2.0),
                g2_tween(many, states, 7.0, 2.0), g2_tween(avg, mean, 7.0, 2.0)], t=1.8,
               cue="Choose any leverage you like")
        b.step([Indicate(e_r, color=KEEP)], t=0.8, cue="the pie does not change")
        b.step([Indicate(l7, color=FOCUS, scale_factor=1.08)], t=0.8, cue="Tirole draws the conclusion")
        b.step([g2_tween(lines, curves, 2.0, 0.0), g2_tween(kink, guides, 2.0, 0.0),
                g2_tween(many, states, 2.0, 0.0), g2_tween(avg, mean, 2.0, 0.0)], t=1.8,
               cue="may as well issue a single claim")
        b.step(st.show("note", note("a single claim: 100 per cent equity", G2_EQ)), t=0.6,
               cue="a hundred per cent")
        b.step([Indicate(avg[0][1], color=FOCUS, scale_factor=1.08)], t=0.8,
               cue="as good as any other")

        # ---- 3. the same with numbers: two states, one pie
        u = 0.018                                           # scene units per unit of income
        floor = Line(ORIGIN, RIGHT * 4.6, color=GREY_B, stroke_width=3)
        at0, at200 = floor.point_from_proportion(0.22), floor.point_from_proportion(0.72)

        def part(y0, y1, colour):
            return Rectangle(width=1.4, height=(y1 - y0) * u, stroke_width=0, fill_color=colour,
                             fill_opacity=0.95).move_to(at200 + UP * (y0 + y1) / 2 * u)

        def split(d):
            return VGroup(part(0, d, OUT), part(d, 200, G2_EQ),
                          DashedLine(at200 + UP * d * u + LEFT * 1.0, at200 + UP * d * u + RIGHT * 1.0,
                                     color=FOCUS, stroke_width=4))

        whole, cut = part(0, 200, GREY_A), split(80)
        cut[0].set_opacity(0), cut[1].set_opacity(0)
        ins = [text(n, BODY, BLACK, weight=BOLD) for n in ("80", "120", "150", "50")]
        ins[0].move_to(part(0, 80, OUT)), ins[1].move_to(part(80, 200, OUT))
        ins[2].move_to(part(0, 150, OUT)), ins[3].move_to(part(150, 200, OUT))
        faces = [MathTex(f"D={d}", font_size=40, color=FOCUS)
                 .next_to(at200 + UP * d * u + LEFT * 1.0, LEFT, buff=0.12) for d in (80, 150)]
        names = [MathTex("R=0", font_size=44).next_to(at0, DOWN, buff=0.25),
                 MathTex("R=200", font_size=44).next_to(at200, DOWN, buff=0.25)]
        zero = MathTex("0", font_size=48).next_to(at0, UP, buff=0.15)
        odds = text("probability one half each", LABEL, GREY_A)
        expected = MathTex("E(R)", "=", "100", font_size=52, color=FOCUS)
        VGroup(odds, expected).arrange(DOWN, buff=0.25).next_to(VGroup(*names), DOWN, buff=0.3)
        world = VGroup(floor, whole, cut, zero, *names, odds, expected, *ins, *faces)
        pie = g2_at(model("debt-equity-pie", width=5.6, loop=False), 40 / 119)
        worth_e = [text(f"equity: worth {v}", BODY, G2_EQ) for v in (60, 25)]
        worth_d = [text(f"debt: worth {v}", BODY, OUT) for v in (40, 75)]
        heads = VGroup(worth_e[0], worth_d[0]).arrange(RIGHT, buff=0.8)
        worth_e[1].move_to(worth_e[0], aligned_edge=LEFT), worth_d[1].move_to(worth_d[0], aligned_edge=LEFT)
        adds = [MathTex(x, "+", y, "=", "100", font_size=60) for x, y in (("40", "60"), ("75", "25"))]
        for add in adds:
            add[0].set_color(OUT), add[2].set_color(G2_EQ), add[4].set_color(FOCUS)
        valued = Group(VGroup(heads, worth_e[1], worth_d[1]), pie, VGroup(*adds)).arrange(DOWN, buff=0.3)
        third = st.place("full", Group(world, valued).arrange(RIGHT, buff=0.9))

        b.step(third + st.show("title", title("Try it with numbers"))
               + [Create(floor), FadeIn(names[0]), FadeIn(names[1])], t=0.9, cue="Try it with numbers")
        b.step([FadeIn(zero, shift=UP * 0.15)], t=0.5, cue="income is zero")
        b.step([GrowFromEdge(whole, DOWN)], t=0.8, cue="two hundred")
        b.step([FadeIn(odds)], t=0.5, cue="each with probability")
        b.step([Write(expected)], t=0.9, cue="so the expected")
        b.step([Create(cut[2]), FadeIn(faces[0])], t=0.8, cue="Set the face value")
        b.step([cut[0].animate.set_opacity(0.95), FadeIn(ins[0])], t=0.7, cue="Debt pays zero or eighty")
        b.step([FadeIn(pie), FadeIn(worth_d[0])], t=0.9, cue="worth forty")
        b.step([cut[1].animate.set_opacity(0.95), FadeOut(whole), FadeIn(ins[1])], t=0.7,
               cue="Equity pays zero or")
        b.step([FadeIn(worth_e[0])], t=0.5, cue="worth sixty")
        b.step([Write(adds[0])], t=0.9, cue="Forty plus sixty")
        b.step([g2_tween(cut, split, 80, 150), Transform(faces[0], faces[1]),
                FadeOut(ins[0]), FadeOut(ins[1])], t=1.6, cue="Now raise the face")
        b.step([FadeIn(ins[2])], t=0.5, cue="Debt pays zero or one hundred and fifty")
        b.step([Run(pie, 40 / 119, 96 / 119), Transform(worth_d[0], worth_d[1])], t=1.6,
               cue="worth seventy-five")
        b.step([FadeIn(ins[3])], t=0.5, cue="Equity pays zero or fifty")
        b.step([Transform(worth_e[0], worth_e[1])], t=0.6, cue="worth twenty-five")
        b.step([Transform(adds[0][0], adds[1][0]), Transform(adds[0][2], adds[1][2])], t=0.8,
               cue="Seventy-five plus")
        b.step([Indicate(adds[0][4], color=FOCUS)], t=0.7, cue="one hundred again")
        b.step([Run(pie, 96 / 119, 40 / 119)], t=1.2, cue="The slices moved")
        b.step([Run(pie, 40 / 119, 96 / 119)], t=1.2, cue="the pie did")

        # ---- 4. an identity: all the income goes to somebody. In the world, some is never produced
        got = Rectangle(width=1.7, height=2.5, stroke_width=0, fill_color=GREY_A, fill_opacity=0.95)
        gone = DashedVMobject(Rectangle(width=1.7, height=1.1, color=BROKEN, stroke_width=6),
                              num_dashes=22).next_to(got, UP, buff=0.06)
        tag = text("whatever income\nthere is", LABEL, GREY_A, line_spacing=0.8).next_to(got, DOWN, buff=0.2)
        nobody = actor("user-off", "nobody", 1.5, BROKEN)
        lenders = actor("building-bank", "debtholders", 1.7, G2_WAIT)
        owners = actor("users", "shareholders", 1.7, G2_WAIT)
        takers = VGroup(nobody, lenders, owners).arrange(DOWN, buff=0.3)
        law = MathTex(r"\text{equity}", "+", r"\text{debt}", r"\equiv", r"\text{income}", font_size=52)
        law[0].set_color(G2_EQ), law[2].set_color(OUT)
        never = text("never produced", BODY, BROKEN)
        said = VGroup(law, never).arrange(DOWN, buff=0.7)
        scene4 = VGroup(VGroup(got, gone, tag), takers, said).arrange(RIGHT, buff=1.6)
        nobody.set_y(gone.get_y())
        to = [flow(got, lenders, colour=OUT), flow(got, owners, colour=G2_EQ),
              flow(gone, nobody, colour=BROKEN)]
        fourth = st.place("full", VGroup(scene4, *to))
        cash = [stream(f, n=3, period=3.0, token=icon("coin", 0.5, FOCUS)) for f in to[:2]]

        b.step(fourth + st.clear("title") + [GrowFromEdge(got, DOWN), FadeIn(tag),
                                             Create(lenders.pic), Create(owners.pic),
                                             FadeIn(lenders.cap), FadeIn(owners.cap)], t=1.0,
               cue="Notice what did the")
        b.step([Write(law)], t=1.2, cue="Not an economic argument")
        b.step([Indicate(law[3], color=FOCUS, scale_factor=1.6)], t=0.8, cue="an accounting identity")
        b.step([Indicate(got, color=FOCUS, scale_factor=1.06)], t=0.7, cue="Whatever income there is")
        b.step([GrowArrow(to[0].arrow), GrowArrow(to[1].arrow), FadeToColor(lenders, OUT),
                FadeToColor(owners, G2_EQ)] + st.add_to("full", cash[0]) + st.add_to("full", cash[1]),
               t=0.9, cue="all of it goes to somebody")
        b.step([Create(gone)], t=1.0, cue="in the real world")
        b.step([Create(Cross(law, stroke_color=BROKEN, stroke_width=7))], t=0.7, cue="it is false")
        b.step([GrowArrow(to[2].arrow), Create(nobody.pic), FadeIn(nobody.cap)], t=0.9,
               cue="goes to nobody")
        b.step([FadeIn(never, shift=UP * 0.2)], t=0.6, cue="it is never produced")
        b.run()
