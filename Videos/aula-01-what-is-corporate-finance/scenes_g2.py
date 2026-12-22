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
        pie = model("debt-equity-pie", width=5.0, loop=False)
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
        b.step([FadeOut(tips[1]), g2_tween(one, bar, 2.5, 9.5)], t=1.4, cue="in every state")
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
                             fill_opacity=0.95).move_to(floor.point_from_proportion(0.72) + UP * (y0 + y1) / 2 * u)

        def split(d):
            top = floor.point_from_proportion(0.72) + UP * d * u        # read now: the floor has been placed
            return VGroup(part(0, d, OUT), part(d, 200, G2_EQ),
                          DashedLine(top + LEFT * 1.0, top + RIGHT * 1.0, color=FOCUS, stroke_width=4))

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
        pie = g2_at(model("debt-equity-pie", width=4.8, loop=False), 40 / 119)
        worth_e = [text(f"equity: worth {v}", BODY, G2_EQ) for v in (60, 25)]
        worth_d = [text(f"debt: worth {v}", BODY, OUT) for v in (40, 75)]
        heads = VGroup(worth_e[0], worth_d[0]).arrange(RIGHT, buff=0.8)
        worth_e[1].move_to(worth_e[0], aligned_edge=LEFT), worth_d[1].move_to(worth_d[0], aligned_edge=LEFT)
        adds = [MathTex(x, "+", y, "=", "100", font_size=60) for x, y in (("40", "60"), ("75", "25"))]
        for add in adds:
            add[0].set_color(OUT), add[2].set_color(G2_EQ), add[4].set_color(FOCUS)
        valued = Group(pie, VGroup(heads, worth_e[1], worth_d[1]), VGroup(*adds)).arrange(DOWN, buff=0.3)
        third = st.place("full", Group(world, valued).arrange(RIGHT, buff=0.9))

        b.step(third + st.show("title", title("Try it with numbers"))
               + [Create(floor), FadeIn(names[0]), FadeIn(names[1])], t=0.9, cue="Try it with numbers")
        b.step([FadeIn(zero, shift=UP * 0.15)], t=0.5, cue="income is zero")
        b.step([GrowFromEdge(whole, DOWN)], t=0.6, cue="two hundred")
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


# ================================================================ the financing facts (Tirole, Ch. 2)
G2_COUNTRIES = ["U.S.", "U.K.", "Germany", "France", "Japan"]
G2_BOND = TEAL_E
G2_FULL = 3.4                       # height of a bar that stands for the common scale


def g2_chart(values, labels, colours, scale, width=1.1, gap=0.8, fmt="{:g}", size=BODY):
    """bars() on a scale shared by several pictures (the bar for `scale` is G2_FULL tall).

    An invisible pad keeps the group's height, so a short row sits on the same baseline.
    """
    c = bars(values, labels, colours, height=G2_FULL * max(values) / scale, width=width, gap=gap,
             fmt=fmt, size=size)
    pad = Rectangle(width=0.1, height=G2_FULL + 0.6, stroke_width=0, fill_opacity=0)
    pad.move_to(c.base.get_center() + UP * 0.05, aligned_edge=DOWN)
    c.add(pad)
    return c


def g2_grow(c, *idx, lag=0.15):
    """The reveal of bars `idx` of a chart: each grows from the base, its number appears."""
    return [GrowFromEdge(c.bar[i], DOWN) for i in idx] + [FadeIn(c.value[i], shift=UP * 0.15)
                                                          for i in idx]


def g2_frame(c):
    """What a chart shows before its numbers: the base line and the names."""
    return [Create(c.base)] + [FadeIn(lab) for lab in c.label]


class BeatInternalFinance(Scene):
    """Table 2.2 as four bar rows, the three conclusions on stacked columns, the order of distance."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatInternalFinance")
        rows = [("pig-money", "retentions", INS, [66.9, 72.0, 55.2, 44.1, 33.7]),
                ("building-bank", "loans", OUT, [23.1, 21.4, 21.1, 41.5, 40.7]),
                ("file-dollar", "bonds", G2_BOND, [9.7, 0.8, 0.7, 2.3, 3.1]),
                ("certificate", "new shares", G2_EQ, [0.8, 4.9, 2.1, 10.6, 3.5])]

        # ---- 1. the question: how do firms finance themselves?
        firm = actor("building-factory-2", "the firm", 2.8, G2_WAIT)
        srcs = [actor(i, w, 1.5, G2_WAIT) for i, w, _, _ in rows]
        col = VGroup(*srcs).arrange(DOWN, buff=0.35)
        into = [flow(s, firm, colour=G2_WAIT) for s in srcs]
        said = VGroup(text("Table 2.2: Mayer (1990), in Tirole", BODY, GREY_A),
                      text("1970 to 1985", BODY, GREY_A),
                      text("five countries, four rows", BODY, GREY_A)).arrange(DOWN, buff=0.3,
                                                                              aligned_edge=LEFT)
        pic = VGroup(VGroup(col, firm).arrange(RIGHT, buff=3.0), *into)
        first = st.place("full", VGroup(pic, said).arrange(RIGHT, buff=1.0))

        b.step(first + st.show("title", title("Act III: the facts"))
               + [Create(firm.pic), FadeIn(firm.cap), Create(VGroup(*[s.pic for s in srcs]),
                                                              lag_ratio=0.2),
                  *[FadeIn(s.cap) for s in srcs], *[GrowArrow(f.arrow) for f in into]], t=1.2)
        b.step([FadeToColor(firm, WHITE)], t=0.6, cue="If financing were irrelevant")
        b.step([Indicate(col, color=FOCUS, scale_factor=1.05)], t=0.8, cue="firms in every country")
        b.step([FadeToColor(s, c) for s, (_, _, c, _) in zip(srcs, rows)], t=0.9,
               cue="how they actually do it")
        b.step([FadeIn(said[0], shift=UP * 0.15)], t=0.7, cue="Table two point two")
        b.step([Indicate(said[0], color=FOCUS)], t=0.7, cue="from Colin Mayer")
        b.step([FadeIn(said[1], shift=UP * 0.15)], t=0.7, cue="from nineteen seventy")
        b.step([FadeIn(said[2], shift=UP * 0.15)], t=0.7, cue="five countries")

        # ---- 2-5. one row at a time, on one scale
        scale = 72.0
        charts, heads = [], []
        for ic, word, colour, vals in rows:
            ch = g2_chart(vals, G2_COUNTRIES, [colour] * 5, scale)
            hd = actor(ic, word, 2.2, G2_WAIT)
            charts.append(ch)
            heads.append(hd)
        pics = [VGroup(VGroup(h, text("% of all sources", LABEL, GREY_A)).arrange(DOWN, buff=0.3),
                       c).arrange(RIGHT, buff=1.4) for h, c in zip(heads, charts)]
        c0, c1, c2, c3 = charts

        st_ = st.place("full", pics[0])
        b.step(st_ + [Create(heads[0].pic), FadeIn(heads[0].cap)] + g2_frame(c0), t=1.1,
               cue="Row one: retentions")
        b.step([FadeToColor(heads[0], INS)], t=0.7, cue="profits the firm kept")
        for i, cue in enumerate(("United States", "United Kingdom", "Germany", "France", "Japan")):
            b.step(g2_grow(c0, i), t=0.7, cue=cue)

        st_ = st.place("full", pics[1])
        b.step(st_ + [Create(heads[1].pic), FadeIn(heads[1].cap)] + g2_frame(c1)
               + [FadeToColor(heads[1], OUT)], t=1.1, cue="Row two: loans")
        for i, cue in enumerate(("United States", "United Kingdom", "Germany", "France", "Japan")):
            b.step(g2_grow(c1, i), t=0.7, cue=cue)

        st_ = st.place("full", pics[2])
        b.step(st_ + [Create(heads[2].pic), FadeIn(heads[2].cap)] + g2_frame(c2), t=1.1,
               cue="Row three: bonds")
        b.step([FadeToColor(heads[2], G2_BOND)] + g2_grow(c2, 0, 1, 2, 3, 4), t=1.2,
               cue="Under ten per cent everywhere")
        b.step([Indicate(c2.bar[0], color=FOCUS)], t=0.7, cue="nearly ten in the United States")
        b.step([Indicate(VGroup(c2.bar[1], c2.bar[2]), color=FOCUS)], t=0.8,
               cue="under one per cent in Britain")

        st_ = st.place("full", pics[3])
        b.step(st_ + [Create(heads[3].pic), FadeIn(heads[3].cap)] + g2_frame(c3), t=1.1,
               cue="Row four: new shares")
        b.step([FadeToColor(heads[3], G2_EQ)] + g2_grow(c3, 0), t=0.7,
               cue="Under one per cent in the United States")
        b.step(g2_grow(c3, 2), t=0.6, cue="Two in Germany")
        b.step(g2_grow(c3, 1), t=0.6, cue="Five in Britain")
        b.step(g2_grow(c3, 4), t=0.6, cue="Three and a half in Japan")
        b.step(g2_grow(c3, 3) + [Indicate(c3.bar[3], color=FOCUS)], t=0.8,
               cue="The largest of the five")

        # ---- 6. the three conclusions, on all four rows at once: one column per country
        u = 0.036                                            # scene units per point of financing
        order = [(rows[0], INS), (rows[1], OUT), (rows[2], G2_BOND), (rows[3], G2_EQ)]
        cols, segs = VGroup(), [[], [], [], []]
        for k, name in enumerate(G2_COUNTRIES):
            y, parts = 0.0, VGroup()
            for r, ((_, _, colour, vals), _) in enumerate(order):
                h = max(vals[k] * u, 0.02)
                seg = Rectangle(width=1.2, height=h, stroke_color=BLACK, stroke_width=1.5,
                                fill_color=GREY_D, fill_opacity=0.95)
                seg.move_to([0, y + h / 2, 0])
                y += h
                parts.add(seg)
                segs[r].append(seg)
            cols.add(parts)
        cols.arrange(RIGHT, buff=0.8, aligned_edge=DOWN)
        names = VGroup(*[text(n, LABEL, GREY_A).next_to(cols[k], DOWN, buff=0.2)
                         for k, n in enumerate(G2_COUNTRIES)])
        key = VGroup(*[VGroup(Square(0.28, stroke_width=0, fill_color=c, fill_opacity=1),
                              text(w, LABEL, c)).arrange(RIGHT, buff=0.15)
                       for (_, w, c, _) in rows]).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        verdicts = [text(s, BODY, c, line_spacing=0.8) for s, c in (
            ("1. internal financing\nis the dominant source", INS),
            ("2. bank loans: the bulk of\nexternal financing", OUT),
            ("3. bond markets: a minor role,\nexcept in North America", G2_BOND))]
        say = VGroup(*verdicts).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        board = VGroup(VGroup(cols, names).arrange(DOWN, buff=0.1),
                       VGroup(key, say).arrange(DOWN, buff=0.7, aligned_edge=LEFT)) \
            .arrange(RIGHT, buff=1.2)
        loan_nums = [text(f"{rows[1][3][k]:g}", LABEL, BLACK, weight=BOLD).move_to(segs[1][k])
                     for k in (0, 1, 3, 4)]
        sixth = st.place("full", VGroup(board, *loan_nums))

        b.step(sixth + st.show("title", title("Tirole draws three conclusions"))
               + [FadeIn(cols), FadeIn(names), FadeIn(key)], t=1.2,
               cue="Tirole draws three conclusions")
        b.step([FadeToColor(VGroup(*segs[0]), INS), FadeIn(verdicts[0])], t=0.9, cue="One: in all countries")
        b.step([FadeToColor(VGroup(*segs[1]), OUT), FadeIn(verdicts[1])], t=0.9,
               cue="Two: bank loans")
        b.step([FadeToColor(VGroup(*segs[3]), G2_EQ), Indicate(VGroup(*segs[3]), color=FOCUS,
                                                               scale_factor=1.3)], t=0.9,
               cue="well ahead of new equity")
        b.step([FadeToColor(VGroup(*segs[2]), G2_BOND), FadeIn(verdicts[2])], t=0.9,
               cue="Three: bond markets")
        b.step([Indicate(cols[0], color=FOCUS, scale_factor=1.04)], t=0.9,
               cue="except in North America")
        b.step([FadeIn(VGroup(*[loan_nums[2], loan_nums[3]]))] +
               [Indicate(segs[1][3], color=FOCUS), Indicate(segs[1][4], color=FOCUS)], t=0.9,
               cue="In France and Japan")
        b.step([FadeIn(VGroup(loan_nums[0], loan_nums[1])), Indicate(segs[1][0], color=FOCUS),
                Indicate(segs[1][1], color=FOCUS)], t=0.9, cue="In Britain and the United States")
        b.step([Indicate(VGroup(*segs[0]), color=KEEP, scale_factor=1.04),
                Indicate(VGroup(*segs[3]), color=BROKEN, scale_factor=1.3)], t=1.2,
               cue="in every column")

        # ---- 7. the order of distance
        own = actor("pig-money", "money the firm\nalready has", 2.3, INS, BODY)
        bank = actor("building-bank", "a bank that can\nwatch it closely", 2.3, OUT, BODY)
        crowd = actor("users", "strangers on a\nstock exchange", 2.3, G2_EQ, BODY)
        chain = VGroup(own, bank, crowd).arrange(RIGHT, buff=1.8)
        hops = [flow(own, bank, colour=GREY_A), flow(bank, crowd, colour=GREY_A)]
        dist = Arrow(chain.get_left() + DOWN * 2.1, chain.get_right() + DOWN * 2.1, color=FOCUS,
                     stroke_width=8, buff=0)
        more = text("increasing distance between the insiders\nand the people supplying the money",
                    BODY, FOCUS, line_spacing=0.8).next_to(dist, DOWN, buff=0.2)
        none = text("financing does not matter: no order to explain", BODY, BROKEN)
        seventh = st.place("full", VGroup(VGroup(chain, *hops), none, dist, more)
                           .arrange(DOWN, buff=0.45))

        b.step(seventh + st.clear("title") + [Create(VGroup(own.pic, bank.pic, crowd.pic), lag_ratio=0.2),
                                              FadeIn(own.cap), FadeIn(bank.cap), FadeIn(crowd.cap)],
               t=1.2, cue="Notice the order")
        b.step([FadeToColor(own, INS), GrowArrow(hops[0].arrow)], t=0.8,
               cue="money the firm already has first")
        b.step([FadeToColor(bank, OUT), GrowArrow(hops[1].arrow)], t=0.8,
               cue="a bank that can watch it closely")
        b.step([Indicate(crowd, color=FOCUS)], t=0.8, cue="strangers on a stock exchange")
        b.step([GrowArrow(dist), FadeIn(more)], t=1.1, cue="increasing distance")
        b.step([FadeIn(none, shift=UP * 0.2)], t=0.8, cue="A theory in which financing")
        b.step([Create(Cross(none, stroke_color=BROKEN, stroke_width=6))], t=0.8,
               cue="has nothing to say")
        b.step([Indicate(VGroup(own, bank, crowd), color=FOCUS, scale_factor=1.04)], t=1.0,
               cue="why it should be")
        b.run()


class BeatNetEquity(Scene):
    """Rajan and Zingales as bars (65 in, 68 out), the 1999 equity shares, whose money it is."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatNetEquity")

        # ---- 1. American firms 1984-86: shares issued, shares retired, and how little was external
        firm = actor("building-factory-2", "American firms,\n1984 to 1986", 2.2, G2_WAIT)
        rz = bars([65, 68], ["new share\nissues", "buybacks,\nequity\nreductions"],
                  [G2_EQ, BROKEN], height=3.4, width=1.3, gap=1.0)
        unit = text("% of external financing", LABEL, GREY_A).next_to(rz, UP, buff=0.3)
        says = text("Rajan and Zingales", BODY, GREY_A).next_to(firm, DOWN, buff=0.35)
        # the three-point gap, drawn on the taller bar once the chart stands where it will
        gap = Rectangle(width=1.3, height=3.4 * 3 / 68, stroke_width=0, fill_color=BROKEN,
                        fill_opacity=0.9)
        net = text("net: 65 - 68 = -3", BODY, BROKEN)
        debt = text('"basically all external\nfinancing was debt"', BODY, WHITE, line_spacing=0.8)
        own = VGroup(Rectangle(width=1.3, height=3.4 * 0.86, stroke_width=0, fill_color=INS,
                               fill_opacity=0.9),
                     Rectangle(width=1.3, height=3.4 * 0.14, stroke_width=0, fill_color=OUT,
                               fill_opacity=0.9)).arrange(UP, buff=0)
        own_tag = text("the firm's own cash", LABEL, INS).next_to(own[0], DOWN, buff=0.2)
        ext_tag = text("14%: net external\nfinancing", LABEL, OUT, line_spacing=0.8) \
            .next_to(own[1], RIGHT, buff=0.15)
        stack_head = text("of operating cash flow plus\nnet external financing", LABEL, GREY_A,
                          line_spacing=0.8).next_to(own, UP, buff=0.3)
        right = VGroup(own, own_tag, ext_tag, stack_head)
        mid = VGroup(rz, unit)
        left = VGroup(firm, says).arrange(DOWN, buff=0.35)
        whole = VGroup(left, mid, right).arrange(RIGHT, buff=0.6, aligned_edge=DOWN)
        first = st.place("full", whole)
        gap.move_to(rz.bar[1].get_top() + DOWN * gap.height / 2 + RIGHT * 0)
        gap.move_to(rz.bar[1].get_top(), aligned_edge=UP)
        net.next_to(unit, UP, buff=0.25)
        debt.next_to(firm, UP, buff=0.4)

        b.step(first + st.show("title", title("The share row is even smaller than it looks"))
               + [Create(firm.pic), FadeIn(firm.cap), Create(rz.base)]
               + [FadeIn(lab) for lab in rz.label] + [FadeIn(unit)], t=1.2)
        b.step([FadeToColor(firm, WHITE)], t=0.6, cue="United States actually did")
        b.step([FadeIn(says)], t=0.6, cue="Rajan and Zingales")
        b.step(g2_grow(rz, 0), t=0.9, cue="New share issues amounted")
        b.step([Indicate(rz.bar[0], color=FOCUS)], t=0.7, cue="That sounds large")
        b.step(g2_grow(rz, 1), t=0.9, cue="share buybacks and other")
        b.step([Indicate(rz.value[0], color=FOCUS), Indicate(rz.value[1], color=FOCUS)], t=0.8,
               cue="Sixty-five in")
        b.step(st.add_to("full", gap, anim=FadeIn) + st.add_to("full", net, anim=Write), t=1.0,
               cue="Net equity issuance was negative")
        b.step(st.add_to("full", debt, anim=Write), t=1.0, cue="basically all external")
        b.step([FadeIn(own[0]), FadeIn(own[1]), FadeIn(stack_head)], t=1.0,
               cue="And external financing itself was small")
        b.step([FadeIn(ext_tag, shift=LEFT * 0.15), Indicate(own[1], color=FOCUS)], t=0.9,
               cue="net external financing was fourteen")
        b.step([Indicate(stack_head, color=FOCUS)], t=0.8, cue="operating cash flow")
        b.step([FadeIn(own_tag), Indicate(own[0], color=FOCUS, scale_factor=1.03)], t=0.9,
               cue="Most investment was paid for")

        # ---- 2. new equity, 1999, five countries
        names = ["U.S.", "U.K.", "France", "Japan", "Germany"]
        eq99 = g2_chart([12, 9, 9, 8, 6], names, [G2_EQ] * 5, 12.0, width=1.3, gap=0.9,
                        fmt="{:g}%")
        cap = text("new equity raised, as a share of gross\nfixed-capital formation, 1999", BODY,
                   GREY_A, line_spacing=0.8)
        both = text("first-time and later issues together", LABEL, GREY_A)
        plant = actor("building-factory-2", "gross fixed-capital\nformation", 2.4, G2_WAIT, BODY)
        second = st.place("full", VGroup(plant, VGroup(cap, eq99, both)
                                         .arrange(DOWN, buff=0.4)).arrange(RIGHT, buff=1.2))
        b.step(second + [Create(plant.pic), FadeIn(plant.cap), FadeIn(cap)] + g2_frame(eq99), t=1.2,
               cue="More recent data tell")
        b.step([FadeToColor(plant, WHITE)], t=0.6, cue="gross fixed-capital formation raised")
        b.step([Indicate(cap, color=FOCUS, scale_factor=1.06)], t=0.8, cue="through new equity")
        b.step([FadeIn(both), Indicate(eq99.base, color=FOCUS)], t=0.8, cue="counting both first-time")
        for i, cue in enumerate(("United States, twelve", "United Kingdom, nine", "France, nine",
                                 "Japan, eight", "Germany, six")):
            b.step(g2_grow(eq99, i), t=0.7, cue=cue)

        # ---- 3. whose money: retained earnings and new shares are both the shareholders'
        owners = actor("users", "shareholders", 2.8, INS, BODY)
        co = actor("building-factory-2", "the firm", 2.8, WHITE, BODY)
        pair = VGroup(owners, co).arrange(RIGHT, buff=6.0)
        lift = UP * 0.7
        keep = flow(owners.pic.get_right() + lift, co.pic.get_left() + lift,
                    "cash left in the firm:\nretained earnings", INS, side=UP)
        give = flow(owners.pic.get_right() - lift, co.pic.get_left() - lift,
                    "cash handed over:\nnewly issued shares", G2_EQ, side=DOWN)
        ask = text("why is one so much easier than the other?", HEAD, FOCUS)
        note_ = text("a fact a theory has to match", BODY, GREY_A)
        third = st.place("full", VGroup(pair, keep, give))
        # the "note" slot conflicts with "full" (showing it wipes the picture): own line instead
        said = {"either way, it is shareholders' money": INS, "why is leaving profits in so much easier?": FOCUS,
                "Classes 11 and 12": GREY_A, "a fact a theory has to match": FOCUS}
        notes = {k: note(k, c).move_to(DOWN * 3.2) for k, c in said.items()}
        cur = []

        def say(k):
            out = [FadeOut(m) for m in cur] + st.add_to("full", notes[k], anim=FadeIn)
            cur[:] = [notes[k]]
            return out
        coin = lambda f: stream(f, n=3, period=3.0, token=icon("coin", 0.5, FOCUS))     # noqa: E731
        c_keep, c_give = coin(keep), coin(give)
        b.step(third + [Create(owners.pic), FadeIn(owners.cap), Create(co.pic), FadeIn(co.cap)],
               t=1.1, cue="Tirole adds a caution")
        b.step([Indicate(owners, color=FOCUS)], t=0.7, cue="over-read the word")
        b.step([GrowArrow(keep.arrow), FadeIn(keep.cap)] + st.add_to("full", c_keep), t=1.0,
               cue="Retained earnings are cash")
        b.step([GrowArrow(give.arrow), FadeIn(give.cap)] + st.add_to("full", c_give), t=1.0,
               cue="new shares are cash")
        b.step([Indicate(owners, color=FOCUS), Indicate(co, color=FOCUS)], t=0.9, cue="Either way")
        b.step(say("either way, it is shareholders' money"), t=0.7,
               cue="it is shareholders' money")
        b.step([Indicate(keep.cap, color=FOCUS), Indicate(give.cap, color=FOCUS)], t=0.9,
               cue="The real puzzle")
        b.step(say('why is leaving profits in so much easier?'), t=0.8,
               cue="It is why handing over money")
        b.step([Indicate(keep.arrow, color=FOCUS)], t=0.7, cue="leaving profits in")
        b.step([Indicate(give.arrow, color=FOCUS)], t=0.7, cue="buying newly issued shares")
        b.step(say('Classes 11 and 12')
               + [Indicate(VGroup(keep, give), color=FOCUS, scale_factor=1.05)], t=1.0,
               cue="We will answer it in Classes")
        b.step([Indicate(co, color=FOCUS)], t=0.5, cue="For now")
        b.step(say('a fact a theory has to match')
               + [Circumscribe(VGroup(keep, give), color=FOCUS)], t=1.2,
               cue="register it as a fact")
        b.run()


class BeatLeverage(Scene):
    """Table 2.4 as debt-to-equity bars, the extremes, and who borrows a lot."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatLeverage")

        # ---- 1. Table 2.4: debt against equity, five groups of American firms, 1985
        firm = actor("building-factory-2", "American firms,\n1985", 2.2, G2_WAIT)
        cols = [("All\nindustries", 2.11, 32), ("Manufacturing", 1.20, 45),
                ("Wholesale\nand retail\ntrade", 2.49, 29), ("Services", 2.25, 31),
                ("Commercial\nbanks", 11.00, 8)]
        ch = g2_chart([c[1] for c in cols], [f"{c[0]}\nequity {c[2]}%" for c in cols],
                      [OUT] * 4 + [FOCUS], 11.0, width=0.9, gap=1.45, fmt="{:.2f}", size=LABEL)
        unit = text("debt / equity", BODY, GREY_A).next_to(ch, UP, buff=0.25)
        two = DashedLine(ch.base.get_left() + UP * G2_FULL * 2 / 11,
                         ch.base.get_right() + UP * G2_FULL * 2 / 11, color=FOCUS, stroke_width=3)
        two_tag = text("around two", LABEL, FOCUS).next_to(two, UP, buff=0.08).align_to(two, RIGHT)
        src = text("Table 2.4: White (1991)", LABEL, GREY_A).next_to(firm, DOWN, buff=0.35)
        first = st.place("full", VGroup(VGroup(firm, src), VGroup(unit, ch, two, two_tag))
                         .arrange(RIGHT, buff=0.7, aligned_edge=DOWN))

        b.step(first + st.show("title", title("How much firms borrow")) + [Create(firm.pic), FadeIn(firm.cap),
                                                                           FadeIn(unit)] + g2_frame(ch), t=1.2)
        b.step([FadeToColor(firm, WHITE), FadeIn(src)], t=0.8, cue="Table two point four")
        b.step([Indicate(firm.pic, color=FOCUS)], t=0.8, cue="on a very large sample")
        b.step([Indicate(unit, color=FOCUS)], t=0.8, cue="Two columns")
        b.step([Indicate(VGroup(*ch.label), color=WHITE)], t=0.8, cue="equity as a share of debt plus equity")
        b.step([Indicate(unit, color=FOCUS)], t=0.8, cue="the ratio of debt to equity")
        b.step(g2_grow(ch, 0), t=0.9, cue="All industries")
        b.step([Indicate(ch.label[0], color=FOCUS)], t=0.8, cue="equity is thirty-two")
        b.step([Indicate(ch.bar[0], color=FOCUS)], t=0.8, cue="so debt is about twice equity")
        b.step([Create(two), FadeIn(two_tag)], t=0.9, cue="Tirole's summary")
        b.step([Indicate(two_tag, color=WHITE)], t=0.8, cue="lies around two")
        b.step(g2_grow(ch, 1), t=0.9, cue="Manufacturing")
        b.step(g2_grow(ch, 2), t=0.9, cue="Wholesale and retail trade")
        b.step(g2_grow(ch, 3), t=0.7, cue="Services")
        b.step(g2_grow(ch, 4), t=1.2, cue="commercial banks")
        b.step([Indicate(ch.bar[4], color=FOCUS, scale_factor=1.05)], t=0.8, cue="Debt is eleven times equity")

        # ---- 2. the extremes: regulated utilities against the average firm
        ut = g2_chart([51.5, 53.0, 29.1], ["telephone\ncompanies", "gas and\nelectric\ncompanies",
                                           "the average\nAmerican\nfirm"],
                      [OUT, OUT, G2_WAIT], 53.0, width=1.3, gap=1.2, fmt="{:g}%")
        ut_cap = text("long-term debt as a share of debt plus market equity", BODY, GREY_A)
        reg = actor("plug-connected", "regulated, very\nstable revenue", 1.9, G2_WAIT, BODY)
        second = st.place("full", VGroup(reg, VGroup(ut_cap, ut).arrange(DOWN, buff=0.4))
                          .arrange(RIGHT, buff=1.2))
        b.step(second + st.clear("title") + [Create(reg.pic), FadeIn(reg.cap), FadeIn(ut_cap)]
               + g2_frame(ut), t=1.2, cue="Other studies Tirole cites")
        b.step([FadeToColor(reg, WHITE)] + g2_grow(ut, 0, 1), t=1.0, cue="Telephone, gas and electricity")
        b.step([Indicate(reg.pic, color=FOCUS)], t=0.8, cue="regulated, with very stable revenue")
        b.step([Indicate(VGroup(ut.bar[0], ut.bar[1]), color=FOCUS)], t=0.8, cue="over half")
        b.step(g2_grow(ut, 2), t=0.9, cue="against twenty-nine per cent")

        # ---- 3. leveraged buyouts, and the stable aggregate
        lbo = bars([10, 20], ["a leveraged\nbuyout", "another"], [FOCUS, FOCUS], height=3.0,
                   width=1.2, gap=0.9, shown=["10 times", "20 times"], size=LABEL + 4)
        lbo_cap = text("debt / equity", BODY, GREY_A).next_to(lbo, UP, buff=0.3)
        ax, plot = axes_panel([0, 50, 10], [0, 0.5, 0.1], "half a century", None, width=5.0,
                              height=3.0)
        flat = Line(ax.c2p(0, 0.32), ax.c2p(50, 0.32), color=KEEP, stroke_width=6)
        level = text("0.32", HEAD, KEEP).next_to(flat, UP, buff=0.15)
        agg = text("aggregate market-based ratio,\nUnited States", BODY, GREY_A,
                   line_spacing=0.8).next_to(plot, UP, buff=0.3)
        third = st.place("full", VGroup(VGroup(lbo_cap, lbo), VGroup(agg, plot, flat, level))
                         .arrange(RIGHT, buff=1.3, aligned_edge=DOWN))
        b.step(third + [FadeIn(lbo_cap), Create(lbo.base)] + [FadeIn(x) for x in lbo.label]
               + [FadeIn(plot)], t=1.1,
               cue="Some leveraged buyouts")
        b.step([GrowFromEdge(lbo.bar[0], DOWN), FadeIn(lbo.value[0])], t=0.4, cue="ten")
        b.step([GrowFromEdge(lbo.bar[1], DOWN), FadeIn(lbo.value[1])], t=0.8, cue="or twenty times")
        b.step([FadeIn(agg)], t=0.7, cue="despite all this variation")
        b.step([Indicate(agg, color=WHITE)], t=0.8, cue="the aggregate market-based ratio")
        b.step([Create(flat), FadeIn(level)], t=1.2, cue="remarkably stable")
        b.step([Indicate(level, color=FOCUS)], t=0.8, cue="for half")

        # ---- 4. who borrows a lot, and who does not
        def tile(name, label, colour=G2_WAIT):
            return actor(name, label, 1.2, colour, LABEL)

        hi = [tile("coin", "safe, steady\ncash flows"), tile("building-warehouse", "buildings"),
              tile("plane", "aircraft"), tile("packages", "inventory")]
        lo = [tile("dice-3", "risky firms"), tile("cash-off", "little\ncash flow"),
              tile("flask", "research"), tile("trademark", "brands"),
              tile("seedling", "growth\noptions")]
        hi_grid = VGroup(*hi).arrange_in_grid(2, 2, buff=0.45)
        lo_grid = VGroup(*lo).arrange_in_grid(2, 3, buff=0.45)
        hi_head = text("high debt", HEAD, OUT)
        lo_head = text("low debt", HEAD, INS)
        me = actor("user", "our founder", 2.4, WHITE, BODY)
        easy = text("an outsider can count on it\nwithout trusting the insider", LABEL, OUT,
                    line_spacing=0.8)
        hard = text("value that depends on what\nthe insider does next", LABEL, INS,
                    line_spacing=0.8)
        left = VGroup(hi_head, hi_grid, easy).arrange(DOWN, buff=0.4)
        right = VGroup(lo_head, lo_grid, hard).arrange(DOWN, buff=0.4)
        fourth = st.place("full", VGroup(left, me, right).arrange(RIGHT, buff=0.9, aligned_edge=UP))
        for t_ in (hi_head, lo_head):
            t_.set_opacity(1)

        b.step(fourth + st.show("title", title("Who borrows a lot, and who does not?"))
               + [FadeIn(hi_head), FadeIn(lo_head), Create(VGroup(*[t.pic for t in hi + lo]),
                                                            lag_ratio=0.1),
                  *[FadeIn(t.cap) for t in hi + lo]], t=1.2, cue="Who borrows a lot")
        b.step([FadeToColor(hi[0], OUT)], t=0.7, cue="Firms with safe, steady cash flows")
        b.step([FadeToColor(hi[1], OUT)], t=0.6, cue="buildings")
        b.step([FadeToColor(hi[2], OUT)], t=0.5, cue="aircraft")
        b.step([FadeToColor(hi[3], OUT)], t=0.6, cue="inventory")
        b.step([FadeToColor(lo[0], INS)], t=0.7, cue="Risky firms")
        b.step([FadeToColor(lo[1], INS)], t=0.7, cue="little cash flow")
        b.step([FadeToColor(lo[2], INS)], t=0.6, cue="research")
        b.step([FadeToColor(lo[3], INS)], t=0.5, cue="brands")
        b.step([FadeToColor(lo[4], INS)], t=0.6, cue="growth options")
        b.step([Create(me.pic), FadeIn(me.cap)], t=0.9, cue="our founder in mind")
        b.step([FadeIn(easy, shift=UP * 0.15), Indicate(hi_grid, color=OUT, scale_factor=1.05)], t=1.0,
               cue="What makes debt easy")
        b.step([Indicate(easy, color=OUT)], t=0.8, cue="an outsider can count on")
        b.step([Indicate(hi[0], color=FOCUS)], t=0.8, cue="cash that arrives")
        b.step([Indicate(VGroup(hi[1], hi[2], hi[3]), color=FOCUS)], t=0.8, cue="an asset that can be seized")
        b.step([FadeIn(hard, shift=UP * 0.15), Indicate(lo_grid, color=INS, scale_factor=1.05)], t=1.0,
               cue="What makes debt hard")
        b.step([Indicate(me, color=INS, scale_factor=1.1)], t=0.9, cue="what the insider does next")
        b.step([Circumscribe(VGroup(left, me, right), color=FOCUS, buff=0.15)], t=1.4,
               cue="the shape of the answer")
        b.run()


class BeatBanksVsMarkets(Scene):
    """Table 2.5 as bars of three liabilities in six countries; who supplies the debt; why it matters."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBanksVsMarkets")
        names = ["U.S.", "U.K.", "Japan", "France", "Germany", "Italy"]
        data = [("building-bank", "securities other\nthan stocks", G2_BOND, [15.6, 10.6, 8.0, 7.3, 2.3, 2.3]),
                ("coins", "credit (loans)", OUT, [10.0, 30.7, 39.5, 24.3, 43.2, 32.1]),
                ("certificate", "stocks, at\nmarket value", G2_EQ, [45.6, 53.0, 28.0, 52.9, 40.7, 49.4])]
        idx = {n: i for i, n in enumerate(names)}
        charts = [g2_chart(v, names, [c] * 6, 53.0, width=1.0, gap=0.7, fmt="{:g}%", size=LABEL + 4)
                  for _, _, c, v in data]
        heads = [actor(i, w, 2.1, G2_WAIT, BODY) for i, w, _, _ in data]
        pct = lambda: text("% of the firms' liabilities, 2002", LABEL, GREY_A)       # noqa: E731
        pics = [VGroup(h, VGroup(pct(), c).arrange(DOWN, buff=0.3)).arrange(RIGHT, buff=0.9)
                for h, c in zip(heads, charts)]

        def row(k, first_anims, cue, colour, extra=None):
            ch, hd = charts[k], heads[k]
            return (first_anims + [Create(hd.pic), FadeIn(hd.cap), FadeToColor(hd, colour)] + g2_frame(ch))

        # ---- 1. row one: securities other than stocks, essentially bonds
        first = st.place("full", pics[0])
        b.step(first + st.show("title", title("Countries differ in who supplies the debt"))
               + [Create(heads[0].pic), FadeIn(heads[0].cap)] + g2_frame(charts[0]), t=1.2)
        b.step([FadeIn(pics[0][1][0])], t=0.7, cue="Table two point five")
        b.step([Indicate(pics[0][1][0], color=FOCUS)], t=0.8, cue="non-financial firms in two thousand")
        b.step([Indicate(charts[0].base, color=FOCUS)], t=0.8, cue="Six countries")
        b.step([FadeToColor(heads[0], G2_BOND)], t=0.7, cue="Row one: securities")
        for c, cue in (("U.S.", "United States, fifteen"), ("U.K.", "United Kingdom, ten"),
                       ("Japan", "Japan, eight"), ("France", "France, seven")):
            b.step(g2_grow(charts[0], idx[c]), t=0.7, cue=cue)
        b.step(g2_grow(charts[0], idx["Germany"], idx["Italy"]), t=0.9, cue="Germany and Italy")

        # ---- 2. row two: credit
        second = st.place("full", pics[1])
        b.step(second + [Create(heads[1].pic), FadeIn(heads[1].cap), FadeToColor(heads[1], OUT)]
               + g2_frame(charts[1]), t=1.1, cue="Row two: credit")
        for c, cue in (("U.S.", "United States, ten per cent"), ("Germany", "Germany, forty-three"),
                       ("Japan", "Japan, thirty-nine"), ("Italy", "Italy, thirty-two"),
                       ("U.K.", "United Kingdom, thirty-one"), ("France", "France, twenty-four")):
            b.step(g2_grow(charts[1], idx[c]), t=0.7, cue=cue)

        # ---- 3. row three: stocks
        third = st.place("full", pics[2])
        b.step(third + [Create(heads[2].pic), FadeIn(heads[2].cap), FadeToColor(heads[2], G2_EQ)]
               + g2_frame(charts[2]), t=1.1, cue="Row three: stocks")
        b.step(g2_grow(charts[2], *range(6)), t=1.0, cue="at market value")
        b.step([Indicate(charts[2].bar[idx["Japan"]], color=FOCUS)], t=0.8, cue="twenty-eight per cent in Japan")
        b.step([Indicate(charts[2].bar[idx["U.K."]], color=FOCUS),
                Indicate(charts[2].bar[idx["France"]], color=FOCUS)], t=0.8, cue="fifty-three in Britain")

        # ---- 4. market-based and bank-based, and Brazil
        mk = actor("chart-candle", "markets", 1.9, G2_WAIT, BODY)
        us = actor("building-factory-2", "American\nfirms", 1.9, G2_WAIT, BODY)
        bk = actor("building-bank", "banks", 1.9, G2_WAIT, BODY)
        de = actor("building-factory-2", "German and\nJapanese firms", 1.9, G2_WAIT, BODY)
        bn = actor("building-bank", "BNDES: long-term credit,\nlarge public and private banks", 1.9,
                   G2_WAIT, LABEL)
        br = actor("building-factory-2", "Brazilian\nfirms", 1.9, G2_WAIT, BODY)
        top = VGroup(VGroup(mk, us).arrange(RIGHT, buff=2.4), VGroup(bk, de).arrange(RIGHT, buff=2.4)) \
            .arrange(RIGHT, buff=1.8)
        low = VGroup(bn, br).arrange(RIGHT, buff=2.4).move_to(top[1]).shift(DOWN * 3.0)
        m_name = text("market-based", HEAD, G2_EQ).next_to(top[0], UP, buff=0.3)
        b_name = text("bank-based", HEAD, OUT).next_to(top[1], UP, buff=0.3)
        f_mk, f_bk = flow(mk, us, "bonds", G2_BOND), flow(bk, de, "loans", OUT)
        f_br = flow(bn, br, "loans", OUT)
        fourth = st.place("full", VGroup(top, low, m_name, b_name, f_mk, f_bk, f_br))
        paid = [stream(f, n=3, period=3.0, token=icon("coin", 0.45, FOCUS)) for f in (f_mk, f_bk, f_br)]
        b.step(fourth + [Create(VGroup(mk.pic, us.pic, bk.pic, de.pic), lag_ratio=0.15),
                         *[FadeIn(a.cap) for a in (mk, us, bk, de)]], t=1.2,
               cue="So American firms")
        b.step([FadeToColor(mk, G2_EQ), FadeToColor(us, WHITE), GrowArrow(f_mk.arrow), FadeIn(f_mk.cap)]
               + st.add_to("full", paid[0]), t=1.0, cue="borrow from markets")
        b.step([FadeToColor(bk, OUT), FadeToColor(de, WHITE), GrowArrow(f_bk.arrow), FadeIn(f_bk.cap)]
               + st.add_to("full", paid[1]), t=1.0, cue="German and Japanese firms")
        b.step([FadeIn(m_name), FadeIn(b_name)], t=0.8, cue="market-based and bank-based")
        b.step([Create(VGroup(bn.pic, br.pic)), FadeIn(bn.cap), FadeIn(br.cap)], t=1.0, cue="Brazil, with large")
        b.step([FadeToColor(bn, OUT), GrowArrow(f_br.arrow), FadeIn(f_br.cap), FadeToColor(br, WHITE)]
               + st.add_to("full", paid[2]), t=1.2, cue="supplying long-term credit")
        b.step([Circumscribe(VGroup(top[1], low), color=FOCUS, buff=0.15)], t=1.2,
               cue="more like the second")

        # ---- 5. why it matters: a bank and a bondholder watch the firm differently
        ins = actor("user", "the insiders", 1.8, INS, BODY)
        co = actor("building-factory-2", "the firm", 2.6, WHITE, BODY)
        bank = actor("building-bank", "a bank", 2.4, OUT, BODY)
        crowd = actor("users", "a dispersed\nbondholder", 2.4, G2_BOND, BODY)
        eye = icon("eye", 0.9, OUT)
        acts = VGroup(*[VGroup(icon(i, 0.7, OUT), text(w, LABEL, OUT)).arrange(RIGHT, buff=0.2)
                        for i, w in (("eye", "monitors actively"), ("arrows-exchange", "renegotiates"),
                                     ("notebook", "learns about the borrower"))]) \
            .arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        reads = VGroup(*[VGroup(icon(i, 0.7, G2_BOND), text(w, LABEL, G2_BOND)).arrange(RIGHT, buff=0.2)
                         for i, w in (("chart-line", "reads the price"), ("door-exit", "and leaves"))]) \
            .arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        left = VGroup(bank, acts).arrange(DOWN, buff=0.4)
        right = VGroup(crowd, reads).arrange(DOWN, buff=0.4)
        mid = VGroup(ins, co).arrange(DOWN, buff=0.4)
        watch = [flow(left[0], co, colour=OUT), flow(right[0], co, colour=G2_BOND)]
        fifth = st.place("full", VGroup(VGroup(left, mid, right).arrange(RIGHT, buff=1.4, aligned_edge=UP),
                                        *watch))
        b.step(fifth + st.show("title", title("Why would it matter, if debt is debt?"))
               + [Create(VGroup(bank.pic, crowd.pic, co.pic, ins.pic), lag_ratio=0.15),
                  FadeIn(bank.cap), FadeIn(crowd.cap), FadeIn(co.cap), FadeIn(ins.cap)], t=1.2,
               cue="Why would that matter")
        b.step([GrowArrow(watch[0].arrow), GrowArrow(watch[1].arrow)], t=0.9,
               cue="a bank and a bondholder watch")
        b.step([FadeIn(acts[0], shift=UP * 0.15)], t=0.8, cue="can monitor actively")
        b.step([FadeIn(acts[1], shift=UP * 0.15)], t=0.7, cue="renegotiate")
        b.step([FadeIn(acts[2], shift=UP * 0.15)], t=0.8, cue="learn about the borrower")
        b.step([FadeIn(reads[0], shift=UP * 0.15)], t=0.8, cue="can only read the price")
        b.step([FadeIn(reads[1], shift=UP * 0.15)], t=0.7, cue="and leave")
        b.step([Indicate(ins, color=FOCUS, scale_factor=1.12)], t=0.9, cue="what the insiders can get away with")
        b.step([Indicate(acts, color=FOCUS, scale_factor=1.05)], t=0.9, cue="the active and speculative")
        b.step([Indicate(reads, color=FOCUS, scale_factor=1.05)], t=0.8, cue="monitoring we just met")
        b.step([Circumscribe(VGroup(left, mid, right), color=FOCUS, buff=0.15)], t=1.2,
               cue="That is Class thirteen")
        b.run()


def g2_hang(c, x_names=True):
    """Turn a bars() chart upside down: bars hang from the base line, numbers under them.

    The names move to the bottom of the chart so a column can also carry a bar above the line.
    """
    y0 = c.base.get_y()
    low = min(b_.get_bottom()[1] for b_ in c.bar)
    for i, bar in enumerate(c.bar):
        x = bar.get_center()[0]
        h = bar.height
        bar.move_to([x, y0 - h / 2, 0])
        c.value[i].next_to(bar, DOWN, buff=0.14)
        c.label[i].move_to([x, y0 - max(q.height for q in c.bar) - 1.25, 0]) if x_names else None  # clear of the value
    return c


class BeatAnnouncement(Scene):
    """Table 2.6 as price drops hanging from the zero line, the benchmark's zero, and the signal."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatAnnouncement")

        # ---- 1. Table 2.6: what the price does on the day the way of raising money is announced
        firm = actor("building-factory-2", "an industrial\nfirm", 2.4, G2_WAIT)
        horn = icon("speakerphone", 1.4, G2_WAIT)
        ch = bars([3.1, 2.0, 0.3], ["common stock,\nunderwritten", "convertible\nbonds", "straight\nbonds"],
                  [BROKEN, BROKEN, MUTED], height=3.0, width=1.3, gap=0.95,
                  shown=["-3.1%", "-2.0%", "-0.3%"], size=BODY)
        g2_hang(ch)
        zero = text("0", BODY, GREY_A).next_to(ch.base, LEFT, buff=0.2)
        unit = text("two-day abnormal return", BODY, GREY_A).next_to(ch.base, UP, buff=1.7).align_to(ch.base, LEFT)
        rise = Arrow(ch.base.get_right() + RIGHT * 1.0, ch.base.get_right() + RIGHT * 1.0 + UP * 1.9,
                     color=KEEP, stroke_width=10, buff=0)
        rise_tag = text("a bank loan\nagreement:\nprice rises", BODY, KEEP, line_spacing=0.8) \
            .next_to(rise, RIGHT, buff=0.25)
        small = text("not statistically\ndifferent from zero", LABEL, GREY_A, line_spacing=0.8) \
            .move_to([ch.bar[2].get_center()[0], ch.base.get_y() + 0.75, 0])
        src = text("Table 2.6: Eckbo and\nMasulis, U.S. firms", LABEL, GREY_A, line_spacing=0.8)
        left = VGroup(horn, firm, src).arrange(DOWN, buff=0.3)
        first = st.place("full", VGroup(left, VGroup(unit, ch, zero, rise, rise_tag, small))
                         .arrange(RIGHT, buff=0.9, aligned_edge=UP))

        b.step(first + st.show("title", title("Announcing how to raise money"))
               + [Create(firm.pic), FadeIn(firm.cap), Create(horn)] + g2_frame(ch) + [FadeIn(zero)], t=1.2)
        b.step([FadeToColor(firm, WHITE), FadeToColor(horn, FOCUS)], t=0.8,
               cue="the day it announces")
        b.step([FadeIn(src)], t=0.7, cue="Table two point six")
        b.step([Indicate(src, color=FOCUS)], t=0.8, cue="from Eckbo and Masulis")
        b.step([FadeIn(unit), Indicate(zero, color=FOCUS)], t=0.9, cue="average two-day abnormal return")
        b.step([Indicate(unit, color=FOCUS)], t=0.8, cue="the price move beyond")
        b.step([Indicate(zero, color=FOCUS)], t=0.8, cue="as a whole did")
        b.step([GrowFromEdge(ch.bar[0], UP), FadeIn(ch.value[0])], t=1.0, cue="common stock")
        b.step([Indicate(ch.value[0], color=FOCUS)], t=0.8, cue="falls three point one")
        b.step([GrowFromEdge(ch.bar[1], UP), FadeIn(ch.value[1])], t=0.9, cue="Convertible bonds")
        b.step([GrowFromEdge(ch.bar[2], UP), FadeIn(ch.value[2])], t=0.8, cue="Straight bonds")
        b.step([FadeIn(small)], t=0.7, cue="not statistically different")
        b.step([Indicate(zero, color=WHITE)], t=0.8, cue="from zero")
        b.step([Indicate(ch.bar[0], color=FOCUS)], t=0.8, cue="a share issue as bad news")
        b.step([Indicate(ch.bar[2], color=FOCUS)], t=0.8, cue="roughly no news")
        b.step([Indicate(firm, color=FOCUS)], t=0.8, cue="when a firm announces")
        b.step([GrowArrow(rise), FadeIn(rise_tag)], t=1.0, cue="bank loan agreement")

        # ---- 2. the benchmark says zero; the data say minus three
        big = g2_pie(54, 1.1, start=27)
        other = g2_pie(321.75, 1.1, start=27)
        same = text("=", NUMBER, FOCUS)
        carvings = VGroup(big, same, other).arrange(RIGHT, buff=0.5)
        shout = actor("speakerphone", "announcing\nhow to split it", 1.6, G2_WAIT, BODY)
        mm_line = Line(LEFT * 2.4, RIGHT * 2.4, color=KEEP, stroke_width=6)
        mm_tag = text("Modigliani-Miller:\nthe price does not move", BODY, KEEP, line_spacing=0.8)
        mm_col = VGroup(carvings, mm_tag, mm_line).arrange(DOWN, buff=0.35)
        mm_col = VGroup(shout, mm_col).arrange(RIGHT, buff=0.8)
        data = bars([3.1], ["the average firm"], [BROKEN], height=3.0, width=1.5, shown=["-3.1%"], size=HEAD)
        g2_hang(data, x_names=False)
        data_tag = text("of its market value, on an\nannouncement the theorem\nsays is irrelevant", BODY,
                        BROKEN, line_spacing=0.8)
        d_col = VGroup(data, data_tag).arrange(DOWN, buff=0.4)
        second = st.place("full", VGroup(mm_col, d_col).arrange(RIGHT, buff=1.4, aligned_edge=UP))
        b.step(second + st.clear("title") + [Create(shout.pic), FadeIn(shout.cap), FadeIn(carvings),
                                             Create(mm_line)], t=1.2, cue="Under Modigliani and Miller")
        b.step([Indicate(carvings, color=FOCUS, scale_factor=1.05)], t=0.9, cue="the split does not change the pie")
        b.step([FadeToColor(shout, WHITE), FadeIn(mm_tag)], t=0.9, cue="announcing how you will split it")
        b.step([Indicate(mm_line, color=FOCUS)], t=0.9, cue="cannot move the value")
        b.step([Create(data.base), GrowFromEdge(data.bar[0], UP), FadeIn(data.value[0])], t=1.1,
               cue="the average firm loses")
        b.step([FadeIn(data_tag)], t=0.9, cue="per cent of its market value")
        b.step([Circumscribe(data.bar[0], color=FOCUS)], t=0.9, cue="the theorem says is irrelevant")

        # ---- 3. the explanation, and why it waits
        ins = actor("user", "insiders", 2.3, INS, BODY)
        iss = actor("certificate", "issue shares", 2.0, G2_EQ, BODY)
        mkt = actor("users", "the market", 2.3, OUT, BODY)
        fall = actor("trending-down", "the price falls", 2.0, BROKEN, BODY)
        chain = VGroup(ins, iss, mkt, fall).arrange(RIGHT, buff=1.5)
        hops = [flow(chain[i], chain[i + 1], colour=GREY_A) for i in range(3)]
        thought = text('"the shares are overpriced"', BODY, INS).next_to(ins, UP, buff=0.4)
        inferred = text("insiders think the shares are overpriced", BODY, OUT) \
            .next_to(mkt, UP, buff=0.4)
        asym = text("asymmetric information: the first of Tirole's three asymmetries", BODY, FOCUS)
        later = text("Classes 11 and 12.  Today: a fact the benchmark cannot explain", BODY, GREY_A)
        third = st.place("full", VGroup(VGroup(chain, *hops, inferred), asym, later).arrange(DOWN, buff=0.5))
        thought.set_opacity(0)
        b.step(third + [Create(VGroup(ins.pic, iss.pic, mkt.pic, fall.pic), lag_ratio=0.2),
                        *[FadeIn(a.cap) for a in (ins, iss, mkt, fall)]], t=1.2,
               cue="The explanation")
        b.step([FadeToColor(ins, INS), FadeToColor(iss, G2_EQ), GrowArrow(hops[0].arrow)], t=0.9,
               cue="issuing shares tells")
        b.step([FadeToColor(mkt, OUT), GrowArrow(hops[1].arrow), FadeIn(inferred)], t=1.0,
               cue="the market the insiders think")
        b.step([GrowArrow(hops[2].arrow), FadeToColor(fall, BROKEN)], t=0.9, cue="are overpriced")
        b.step([FadeIn(asym, shift=UP * 0.15)], t=0.9, cue="is asymmetric information")
        b.step([Indicate(asym, color=FOCUS, scale_factor=1.04)], t=0.8, cue="first of Tirole's three")
        b.step([FadeIn(later, shift=UP * 0.15)], t=0.9, cue="Classes eleven and twelve")
        b.step([Circumscribe(VGroup(later), color=FOCUS)], t=1.0, cue="a fact the benchmark")
        b.run()


# ================================================================ the second proof: dividends
def g2_world():
    """The firm, who pays it, who is paid by it: cash moving between the actors of proof 2.

    Returns a dict: actors cust, firm, inv, old, new; flows rev, spend, div, raise_; and `group`
    (everything, in place, grey), for st.place. The flows run customers to the firm, the firm
    to investment, the firm to its old shareholders, and new shareholders to the firm.
    """
    w = G2_WAIT
    d = dict(cust=actor("shopping-cart", "customers", 1.1, w, LABEL),
             firm=actor("building-factory-2", "the firm", 1.4, w, BODY),
             inv=actor("tools", "investment", 1.1, w, LABEL),
             old=actor("users", "old\nshareholders", 1.1, w, LABEL),
             new=actor("user-plus", "new\nshareholders", 1.1, w, LABEL))
    for k, p in (("cust", (-2.5, 1.45)), ("inv", (2.5, 1.45)), ("new", (-2.5, -1.55)),
                 ("old", (2.5, -1.55)), ("firm", (0, 0.1))):
        d[k].move_to([p[0], p[1], 0])
    d["rev"] = flow(d["cust"], d["firm"], "revenue", w, side=UP)
    d["spend"] = flow(d["firm"], d["inv"], "investment", w, side=UP)
    d["div"] = flow(d["firm"], d["old"], "dividends", w, side=RIGHT)
    d["raise_"] = flow(d["new"], d["firm"], "cash for\nnew shares", w, side=LEFT)
    # The gaps between the drawings are narrower than the words: beside its arrow, each caption
    # lay on a drawing or on the coins. They go in the clear space above and below the firm.
    top, low = d["firm"].pic.get_top()[1] + 0.85, d["firm"].cap.get_bottom()[1]    # above the coins' path
    for k, at in (("rev", (-0.95, top)), ("spend", (0.8, top)), ("div", (0.95, low - 0.55)),
                  ("raise_", (-0.95, low - 0.7))):
        d[k].cap.move_to([at[0], at[1], 0])
    d["group"] = VGroup(*[d[k] for k in ("cust", "firm", "inv", "old", "new", "rev", "spend", "div",
                                         "raise_")])
    return d


def g2_world_in(d):
    """The animations that draw the actors of g2_world (flows come on their own cues)."""
    a = [d[k] for k in ("cust", "firm", "inv", "old", "new")]
    return [Create(VGroup(*[x.pic for x in a]), lag_ratio=0.15), *[FadeIn(x.cap) for x in a]]


def g2_coins(f, n=3):
    return stream(f, n=n, period=3.0, token=icon("coin", 0.45, FOCUS))


class BeatPayoutIrrelevance(Scene):
    """Proof 2 line by line: cash between the firm and its shareholders beside the algebra. 196 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatPayoutIrrelevance")

        # ================= right column 1: the notation, then lines one and two
        def sym(s, c=WHITE):
            return MathTex(s, font_size=36, color=c)

        notes = VGroup(*[VGroup(sym(s, c), text(w, LABEL, GREY_A)).arrange(RIGHT, buff=0.3)
                         for s, c, w in ((r"t=0,1,2,\dots", WHITE, "periods"),
                                         ("R_t", KEEP, "revenue"), ("I_t", OUT, "investment"),
                                         ("n_t", INS, "shares outstanding"),
                                         ("d_t", FOCUS, "dividend per share"),
                                         ("P_t", G2_EQ, "price, just after the dividend"),
                                         (r"\beta", WHITE, "discount factor"))])
        for r in notes:
            r.arrange(RIGHT, buff=0.3)
        notes.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        e1 = MathTex("P_t", "=", r"\beta", "E(", "d_{t+1}", "+", "P_{t+1}", r")\quad(1)", font_size=40)
        e1[0].set_color(G2_EQ), e1[4].set_color(FOCUS), e1[6].set_color(G2_EQ)
        e2 = MathTex("R_t", "+", "P_t(n_t-n_{t-1})", "=", "n_{t-1}d_t", "+", "I_t", r"\quad(2)",
                     font_size=38)
        e2[0].set_color(KEEP), e2[2].set_color(G2_EQ), e2[4].set_color(FOCUS), e2[6].set_color(OUT)
        for e in (e1, e2):
            if e.width > 5.8:
                e.scale_to_fit_width(5.8)
        col1 = VGroup(notes, e1, e2).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        right1 = st.place("right", col1)

        # ================= 1. the cast: a firm, its customers, its shareholders
        w1 = g2_world()
        left1 = st.place("left", w1["group"])
        c_rev, c_div = g2_coins(w1["rev"]), g2_coins(w1["div"])
        b.step(left1 + right1 + st.show("title", title("Proof 2: dividends do not matter either"))
               + g2_world_in(w1) + [FadeIn(notes[0])], t=1.4)
        b.step([Indicate(w1["firm"], color=FOCUS)], t=0.8, cue="This one is longer")
        b.step([Indicate(col1, color=FOCUS, scale_factor=1.02)], t=0.8, cue="line by line")
        b.step([FadeIn(e1, shift=UP * 0.1), FadeIn(e2, shift=UP * 0.1)], t=0.8, cue="number the lines")
        b.step([FadeToColor(e1, G2_WAIT), FadeToColor(e2, G2_WAIT)], t=0.6, cue="Time runs in periods")
        b.step([FadeToColor(notes[0], WHITE)], t=0.5, cue="t equals zero")
        b.step([FadeToColor(w1["cust"], WHITE), FadeToColor(w1["rev"], KEEP), GrowArrow(w1["rev"].arrow),
                FadeIn(w1["rev"].cap), FadeIn(notes[1], shift=UP * 0.1)]
               + st.add_to("left", c_rev), t=1.0, cue="the firm earns revenue")
        b.step([FadeToColor(w1["spend"], OUT), GrowArrow(w1["spend"].arrow), FadeIn(w1["spend"].cap),
                FadeToColor(w1["inv"], WHITE), FadeIn(notes[2], shift=UP * 0.1)], t=1.0, cue="invests")
        b.step([FadeToColor(w1["old"], OUT), FadeIn(notes[3], shift=UP * 0.1)], t=0.9,
               cue="shares outstanding")
        b.step([FadeToColor(w1["div"], FOCUS), GrowArrow(w1["div"].arrow), FadeIn(w1["div"].cap),
                FadeIn(notes[4], shift=UP * 0.1)] + st.add_to("left", c_div), t=1.0,
               cue="pays a dividend of")
        b.step([FadeIn(notes[5], shift=UP * 0.1), Indicate(w1["old"], color=FOCUS)], t=0.9,
               cue="its shares trade at price")
        b.step([Indicate(notes[5], color=FOCUS)], t=0.8, cue="measured just after")
        b.step([FadeIn(notes[6], shift=UP * 0.1)], t=0.9, cue="Investors discount")

        # ================= 2. line one: the arbitrage condition
        buyer = actor("users", "an investor", 2.0, OUT, BODY)
        share = actor("certificate", "a share", 2.0, G2_EQ, BODY)
        scale = icon("scale", 1.2, G2_WAIT)
        trade = VGroup(buyer, share).arrange(RIGHT, buff=3.0)
        pays = flow(trade[0].pic.get_right() + UP * 0.5, trade[1].pic.get_left() + UP * 0.5,
                    "buys at t:\npays the price", OUT, side=UP)
        gets = flow(trade[1].pic.get_left() + DOWN * 0.5, trade[0].pic.get_right() + DOWN * 0.5,
                    "holds it: next\ndividend plus\nnext price", FOCUS, side=DOWN)
        scale.move_to(trade).shift(DOWN * 1.9)
        left2 = st.place("left", VGroup(trade, pays, gets, scale))
        p_coins, g_coins = g2_coins(pays), g2_coins(gets)
        b.step(left2 + [Create(buyer.pic), FadeIn(buyer.cap), Create(share.pic), FadeIn(share.cap),
                        Create(scale), FadeToColor(e1, WHITE)] + st.clear("title"), t=1.1,
               cue="Line one, the arbitrage condition")
        b.step([GrowArrow(pays.arrow), FadeIn(pays.cap)] + st.add_to("left", p_coins), t=1.0,
               cue="Buying a share")
        b.step([GrowArrow(gets.arrow), FadeIn(gets.cap)] + st.add_to("left", g_coins), t=1.0,
               cue="Holding it pays")
        b.step([FadeToColor(scale, FOCUS)], t=0.8, cue="If those were not equal")
        b.step([Indicate(buyer, color=FOCUS)], t=0.9, cue="investors would buy or sell")
        b.step([Write(e1[:2]), Indicate(pays, color=FOCUS)], t=0.9, cue="So P sub t equals")
        b.step([Write(e1[2:4]), Indicate(scale, color=FOCUS)], t=0.8, cue="beta times the expected value")
        b.step([Write(e1[4:]), Indicate(gets, color=FOCUS)], t=1.2, cue="d sub t plus one")
        b.step([Indicate(e1, color=FOCUS, scale_factor=1.06)], t=0.8, cue="Call this equation one")

        # ================= 3. line two: the cash identity, answered on the actors
        w2 = g2_world()
        left3 = st.place("left", w2["group"])
        k_rev, k_new, k_div, k_inv = (g2_coins(w2["rev"]), g2_coins(w2["raise_"]),
                                      g2_coins(w2["div"]), g2_coins(w2["spend"]))
        b.step(left3 + [FadeToColor(e1, G2_WAIT), FadeToColor(e2, WHITE)] + g2_world_in(w2), t=1.2,
               cue="Line two, the firm's cash identity")
        b.step([FadeToColor(w2["firm"], WHITE), Indicate(w2["firm"], color=FOCUS)], t=0.9,
               cue="Money in must equal")
        b.step([FadeToColor(w2["cust"], WHITE), FadeToColor(w2["rev"], KEEP), GrowArrow(w2["rev"].arrow),
                FadeIn(w2["rev"].cap), Write(e2[0])] + st.add_to("left", k_rev), t=1.0,
               cue="revenue R sub t")
        b.step([FadeToColor(w2["new"], G2_EQ), FadeToColor(w2["raise_"], G2_EQ), Write(e2[1:3]),
                GrowArrow(w2["raise_"].arrow), FadeIn(w2["raise_"].cap)] + st.add_to("left", k_new),
               t=1.1, cue="plus whatever")
        b.step([Indicate(w2["new"], color=FOCUS)], t=0.8, cue="the change in the")
        b.step([FadeToColor(w2["old"], OUT), FadeToColor(w2["div"], FOCUS), Write(e2[3:5]),
                GrowArrow(w2["div"].arrow), FadeIn(w2["div"].cap)] + st.add_to("left", k_div),
               t=1.1, cue="dividends on the shares that were outstanding")
        b.step([Indicate(w2["old"], color=FOCUS)], t=0.8, cue="n sub t minus one times")
        b.step([FadeToColor(w2["inv"], WHITE), FadeToColor(w2["spend"], OUT), Write(e2[5:7]),
                GrowArrow(w2["spend"].arrow), FadeIn(w2["spend"].cap)] + st.add_to("left", k_inv),
               t=1.1, cue="plus investment")
        b.step([FadeIn(e2[7]), Indicate(e2, color=FOCUS, scale_factor=1.05)], t=0.8,
               cue="Call this equation two")

        # ================= right column 2: lines three to eight
        l3 = MathTex("V_t", r"\equiv", "n_t", "P_t", font_size=44)
        l4 = MathTex("V_t", "=", r"\beta", "E(", "n_t d_{t+1}", "+", "n_t P_{t+1}", ")", font_size=40)
        l5 = MathTex("n_t d_{t+1}", "=", "R_{t+1}", "+", "P_{t+1}(n_{t+1}-n_t)", "-", "I_{t+1}",
                     font_size=38)
        l6 = MathTex("V_t", "=", r"\beta", "E(", "R_{t+1}", "+", "P_{t+1}(n_{t+1}-n_t)", "-", "I_{t+1}",
                     "+", "n_tP_{t+1}", ")", font_size=34)
        l6b = MathTex("V_t", "=", r"\beta", "E(", "R_{t+1}", "-", "I_{t+1}", "+", "n_{t+1}P_{t+1}", ")",
                      font_size=36)
        l7 = MathTex("V_t", "=", r"\beta", "E(", "R_{t+1}", "-", "I_{t+1}", "+", "V_{t+1}", ")",
                     font_size=40)
        l8 = MathTex("V_t", "=", "E", r"\Big(\sum_{\tau\ge1}", r"\beta^\tau", r"(R_{t+\tau}-I_{t+\tau})",
                     r"\Big)", font_size=38)
        for line, tones in ((l3, {0: FOCUS, 2: INS, 3: G2_EQ}), (l4, {0: FOCUS, 4: FOCUS, 6: G2_EQ}),
                            (l5, {0: FOCUS, 2: KEEP, 4: G2_EQ, 6: OUT}),
                            (l6, {4: KEEP, 6: G2_EQ, 8: OUT, 10: G2_EQ}),
                            (l6b, {4: KEEP, 6: OUT, 8: FOCUS}), (l7, {4: KEEP, 6: OUT, 8: FOCUS}),
                            (l8, {0: FOCUS})):
            for k, tone in tones.items():
                line[k].set_color(tone)
        rows = [l3, l4, l5, l6, l7, l8]
        for r in rows + [l6b]:
            if r.width > 5.9:
                r.scale_to_fit_width(5.9)
        col2 = g2_rows(rows, width=5.9, pitch=0.95)
        l6b.move_to(l6).align_to(l6, LEFT)
        right2 = st.place("right", VGroup(col2, l6b))

        # ================= 4. lines three and four: the value of the firm is an area
        u = 0.7                                    # scene units per unit of shares or of price
        nt, pt, dt, pn = 3.0, 3.0, 1.0, 4.4

        def rect(w_, h_, colour, base):
            return Rectangle(width=w_ * u, height=h_ * u, stroke_width=0, fill_color=colour,
                             fill_opacity=0.9).move_to(base, aligned_edge=DL)

        origin = ORIGIN
        area_v = rect(nt, pt, INS, origin)
        tag_n = MathTex("n_t", font_size=40, color=INS).next_to(area_v, DOWN, buff=0.12)
        tag_p = MathTex("P_t", font_size=40, color=G2_EQ).next_to(area_v, LEFT, buff=0.12)
        tag_v = MathTex("V_t", font_size=56, color=BLACK).move_to(area_v)
        eqs = text("=", NUMBER, FOCUS)
        bev = text("beta x", BODY, WHITE)
        s_d = rect(nt, dt, FOCUS, origin)
        s_p = rect(nt, pn, G2_EQ, origin)
        stack = VGroup(s_p, s_d).arrange(UP, buff=0.0, aligned_edge=LEFT)
        lab_d = MathTex("n_td_{t+1}", font_size=38, color=BLACK).move_to(s_d)
        lab_p = MathTex("n_tP_{t+1}", font_size=40, color=BLACK).move_to(s_p)
        row_v = VGroup(VGroup(area_v, tag_n, tag_p, tag_v), eqs, bev,
                       VGroup(stack, lab_d, lab_p)).arrange(RIGHT, buff=0.5, aligned_edge=DOWN)
        ghost4 = stack.copy().set_fill(opacity=0).set_stroke(GREY_B, 2)
        left4 = st.place("left", VGroup(row_v, ghost4))
        stack.save_state()
        b.step(left4 + right2 + [FadeToColor(e2, G2_WAIT), GrowFromEdge(area_v, DOWN), Create(ghost4)], t=1.2,
               cue="Line three")
        b.step([FadeIn(tag_v)], t=1.0, cue="the value of the firm")
        b.step([FadeIn(tag_n), FadeIn(tag_p)], t=0.9, cue="the number of shares times")
        b.step([Write(l3)], t=1.0, cue="n sub t times P sub t")
        b.step([FadeIn(eqs), FadeIn(bev), FadeIn(stack), FadeOut(ghost4)], t=1.1, cue="Line four: multiply")
        b.step([Write(l4[:4]), Indicate(bev, color=FOCUS)], t=0.9, cue="Then V sub t equals beta")
        b.step([Write(l4[4]), FadeIn(lab_d), Indicate(s_d, color=FOCUS)], t=0.9,
               cue="the expectation of n sub t times d")
        b.step([Write(l4[5:]), FadeIn(lab_p), Indicate(s_p, color=FOCUS)], t=1.0, cue="plus n sub t times P")

        # ================= 5. line five: total dividends, from the cash identity one period ahead
        v = 0.62
        hR, hN, hI = 2.2, 0.9, 1.1
        hD = hR + hN - hI

        def col(x, y0, y1, colour):
            return Rectangle(width=1.25, height=abs(y1 - y0) * v, stroke_width=0, fill_color=colour,
                             fill_opacity=0.9).move_to([x, (y0 + y1) / 2 * v, 0])

        xs = [-3.6, -1.8, 0.0, 1.8]
        bR, bN = col(xs[0], 0, hR, KEEP), col(xs[1], hR, hR + hN, G2_EQ)
        bI, bD = col(xs[2], hR + hN - hI, hR + hN, BROKEN), col(xs[3], 0, hD, FOCUS)
        base5 = Line([xs[0] - 0.9, 0, 0], [xs[3] + 0.9, 0, 0], color=GREY_B, stroke_width=3)
        t_R = MathTex("R_{t+1}", font_size=34, color=BLACK).move_to(bR)
        t_N = text("new shares", LABEL, G2_EQ).next_to(bN, UP, buff=0.12)   # its formula is on line five, same colour
        t_I = MathTex("I_{t+1}", font_size=34, color=BLACK).move_to(bI)
        t_D = MathTex("n_td_{t+1}", font_size=36, color=FOCUS).next_to(bD, UP, buff=0.12)   # wider than its bar
        signs = [text(s_, HEAD, FOCUS).move_to([x, y * v, 0])
                 for s_, x, y in (("+", -2.7, 1.0), ("-", -0.9, 2.2), ("=", 0.9, 1.0))]
        ghosts = VGroup(*[r_.copy().set_fill(opacity=0).set_stroke(GREY_B, 2) for r_ in (bR, bN, bI, bD)])
        ahead = MathTex(r"\text{equation (2), one period ahead}", font_size=34, color=GREY_A) \
            .move_to([-0.9, -0.6, 0])
        wf_all = VGroup(base5, ghosts, ahead, bR, bN, bI, bD, t_R, t_N, t_I, t_D, *signs)
        left5 = st.place("left", wf_all)
        b.step(left5 + [FadeToColor(l4, G2_WAIT), FadeToColor(l3, G2_WAIT), Create(base5),
                        Create(ghosts)], t=1.1,
               cue="Line five: now the step that matters")
        b.step([FadeIn(ahead)], t=1.0, cue="Write equation two one period ahead")
        b.step([Indicate(ghosts[3], color=FOCUS)], t=0.9, cue="solve it for total dividends")
        b.step([GrowFromEdge(bD, DOWN), FadeIn(t_D), Write(l5[:2])], t=1.0,
               cue="n sub t times d sub t plus one")
        b.step([GrowFromEdge(bR, DOWN), FadeIn(t_R), Write(l5[2]), FadeIn(signs[2])], t=1.0,
               cue="That equals revenue")
        b.step([GrowFromEdge(bN, DOWN), FadeIn(t_N), Write(l5[3:5]), FadeIn(signs[0])], t=1.1,
               cue="new shares issued")
        b.step([GrowFromEdge(bI, UP), FadeIn(t_I), Write(l5[5:]), FadeIn(signs[1])], t=1.1,
               cue="minus investment")

        # ================= 6. line six: the new-share term and n_t P_{t+1} make V_{t+1}
        k = 0.5
        pw = lambda n_: n_ * k                                                    # noqa: E731
        hh = 1.9
        old_p = Rectangle(width=pw(4.0), height=hh, stroke_width=0, fill_color=INS, fill_opacity=0.9)
        new_p = Rectangle(width=pw(1.8), height=hh, stroke_width=0, fill_color=G2_EQ, fill_opacity=0.9)
        pair = VGroup(old_p, new_p).arrange(RIGHT, buff=1.4, aligned_edge=DOWN)
        net_ri = Rectangle(width=pw(2.2), height=hh * 0.55, stroke_width=0, fill_color=KEEP,
                           fill_opacity=0.9)
        VGroup(net_ri, pair).arrange(RIGHT, buff=0.9, aligned_edge=DOWN)
        # Only the wide block can hold its formula. The other two are named under themselves, in
        # their own colour: inside, the formulas ran out of the blocks, black on black.
        s_old = MathTex("n_tP_{t+1}", font_size=40, color=BLACK).move_to(old_p)
        s_new = text("new shares", LABEL, G2_EQ).next_to(new_p, DOWN, buff=0.15)
        t_ri = MathTex("(R-I)_{t+1}", font_size=36, color=KEEP).next_to(net_ri, DOWN, buff=0.15)
        board6 = VGroup(net_ri, t_ri, pair, s_old, s_new)
        whole_v = Rectangle(width=pw(5.8), height=hh, stroke_width=0, fill_color=INS, fill_opacity=0)
        tag_v1 = MathTex("V_{t+1}", font_size=52, color=FOCUS)
        left6 = st.place("left", VGroup(board6, tag_v1))
        brace6 = Brace(VGroup(old_p, new_p), UP, color=FOCUS)
        tag_v1.next_to(brace6, UP, buff=0.1)
        b.step(left6 + [FadeToColor(l5, G2_WAIT), GrowFromEdge(net_ri, DOWN), FadeIn(t_ri),
                        FadeOut(e2)], t=1.1,           # equation (2) has done its work: line eight needs its place
               cue="Line six: substitute")
        b.step([Write(l6[:4]), FadeIn(old_p), FadeIn(new_p), FadeIn(s_old), FadeIn(s_new)], t=1.0,
               cue="into line four")
        b.step([Write(l6[4:9]), Indicate(new_p, color=FOCUS)], t=1.0, cue="The new-share term")
        b.step([Write(l6[9:]), Indicate(old_p, color=FOCUS)], t=1.0, cue="times P sub t plus one")
        tgt = np.array([old_p.get_right()[0] + new_p.width / 2, new_p.get_center()[1], 0.0])
        merged = Rectangle(width=old_p.width + new_p.width, height=hh).move_to(
            [old_p.get_left()[0] + (old_p.width + new_p.width) / 2, old_p.get_center()[1], 0])
        brace6 = Brace(merged, UP, color=FOCUS)
        tag_v1.next_to(brace6, UP, buff=0.1)
        b.step([new_p.animate.move_to(tgt), s_new.animate.shift(tgt - new_p.get_center())], t=0.8,
               cue="combine")
        b.step(st.add_to("left", brace6, anim=Create) + [Transform(l6, l6b)], t=1.0,
               cue="together they are exactly")
        b.step([FadeIn(tag_v1, shift=UP * 0.1)], t=0.8, cue="next period's value")

        # ================= 7. lines seven and eight: substitute again and again
        unit_w, row_h, pitch = 6.0, 0.62, 0.86
        cuts = [(0.0, 1.8), (1.8, 1.2), (3.0, 0.8), (3.8, 0.5)]

        def strip(x0, w_, y, colour):
            return Rectangle(width=w_, height=row_h, stroke_width=0, fill_color=colour,
                             fill_opacity=0.9).move_to([x0 + w_ / 2 - unit_w / 2, y, 0])

        top_v = strip(0.0, unit_w, 0.0, INS)
        t_top = MathTex("V_t", font_size=36, color=BLACK).move_to(top_v)
        pieces, rests, p_tags, r_tags = [], [], [], []
        for k_, (x0, w_) in enumerate(cuts):
            y = -pitch * (k_ + 1)
            pc, rs = strip(x0, w_, y, KEEP), strip(x0 + w_, unit_w - x0 - w_, y, INS)
            pieces.append(pc), rests.append(rs)
            # the strips narrow as they go: past the first, (R-I) no longer fits, and its colour says it
            p_tags.append(MathTex(rf"(R-I)_{{t+{k_ + 1}}}", font_size=34, color=BLACK).move_to(pc)
                          if k_ == 0 else VGroup())
            r_tags.append(MathTex(rf"V_{{t+{k_ + 1}}}", font_size=34, color=BLACK).move_to(rs))
        dots = text("...", HEAD, GREY_A).move_to([0.0, -pitch * 5.0 + 0.1, 0])
        sumb = Brace(VGroup(*pieces), LEFT, color=FOCUS)
        board7 = VGroup(top_v, t_top, *pieces, *rests, *p_tags, *r_tags, dots)
        left7 = st.place("left", VGroup(board7, sumb))
        total = text("the expected discounted\nsum of revenue minus investment", LABEL, FOCUS,
                     line_spacing=0.8).next_to(sumb, LEFT, buff=0.55)
        b.step(left7 + [FadeToColor(l6, G2_WAIT), GrowFromEdge(top_v, RIGHT), FadeIn(t_top)], t=1.1,
               cue="Line seven")
        b.step([Write(l7[:4])], t=0.8, cue="beta times the expectation of R")
        b.step([GrowFromEdge(pieces[0], LEFT), FadeIn(p_tags[0]), Write(l7[4:8])], t=1.0,
               cue="minus I sub t plus one")
        b.step([GrowFromEdge(rests[0], LEFT), FadeIn(r_tags[0]), Write(l7[8:])], t=1.0,
               cue="plus V sub t plus one")
        b.step([FadeToColor(l7, G2_WAIT), Indicate(rests[0], color=FOCUS)], t=0.8,
               cue="Line eight")
        b.step([GrowFromEdge(pieces[1], LEFT), GrowFromEdge(rests[1], LEFT), FadeIn(r_tags[1])],
               t=1.0, cue="for V sub t plus one")
        b.step([GrowFromEdge(pieces[2], LEFT), GrowFromEdge(rests[2], LEFT), FadeIn(r_tags[2])],
               t=1.0, cue="then V sub t plus two")
        b.step([GrowFromEdge(pieces[3], LEFT), GrowFromEdge(rests[3], LEFT), FadeIn(r_tags[3]),
                FadeIn(dots)], t=1.0, cue="by induction")
        b.step([Write(l8)], t=1.2, cue="the expected discounted sum")
        b.step([Create(sumb)] + st.add_to("left", total, anim=FadeIn), t=1.0, cue="all future periods")
        b.step([Indicate(VGroup(*pieces), color=FOCUS, scale_factor=1.04)], t=0.9,
               cue="revenue minus investment")

        # ================= 8. what survived, what disappeared
        w3 = g2_world()
        l8c = l8.copy()
        survived = text("survived: revenue and investment,\nthe real side of the firm", BODY, KEEP,
                        line_spacing=0.8)
        gone = text("disappeared: the dividend,\nand the number of shares", BODY, BROKEN,
                    line_spacing=0.8)
        real = text('"real characteristics"', HEAD, FOCUS)
        assumes = text("assuming investment policy does not\nchange when payout policy does", BODY,
                       WHITE, line_spacing=0.8)
        right3 = st.place("right", VGroup(l8c, survived, gone, real, assumes)
                          .arrange(DOWN, buff=0.45, aligned_edge=LEFT))
        offset = text("the new holders' claim\noffsets the old holders' cash", LABEL, FOCUS,
                      line_spacing=0.8).next_to(w3["group"], DOWN, buff=0.3)
        left8 = st.place("left", VGroup(w3["group"], offset))
        all_flows = [w3["rev"], w3["spend"], w3["div"], w3["raise_"]]
        x_div = Cross(w3["div"].arrow, stroke_color=BROKEN, stroke_width=7, scale_factor=0.9)
        x_new = Cross(w3["raise_"].arrow, stroke_color=BROKEN, stroke_width=7, scale_factor=0.9)
        k3 = [g2_coins(w3["rev"]), g2_coins(w3["spend"])]
        b.step(left8 + right3 + st.clear("title")
               + g2_world_in(w3) + [GrowArrow(f.arrow) for f in all_flows]
               + [FadeIn(f.cap) for f in all_flows], t=1.1, cue="Look at what survived")
        b.step([FadeToColor(w3["rev"], KEEP), FadeToColor(w3["spend"], KEEP), FadeToColor(w3["cust"], WHITE),
                FadeToColor(w3["inv"], WHITE), FadeIn(survived)] + st.add_to("left", k3[0])
               + st.add_to("left", k3[1]), t=1.0, cue="revenue and investment")
        b.step([FadeToColor(w3["div"], BROKEN), FadeToColor(w3["raise_"], BROKEN), FadeIn(gone),
                Create(x_div), Create(x_new)], t=1.1, cue="Look at what disappeared")
        b.step([Indicate(w3["old"], color=FOCUS), Indicate(w3["new"], color=FOCUS)], t=0.9,
               cue="the number of shares")
        b.step([Indicate(w3["div"], color=FOCUS, scale_factor=1.15)], t=0.9, cue="Pay out more today")
        b.step([Indicate(w3["raise_"], color=FOCUS, scale_factor=1.15)], t=0.9, cue="you must issue")
        b.step([Indicate(w3["spend"], color=FOCUS, scale_factor=1.1)], t=0.9, cue="fund the same investment")
        b.step(st.add_to("left", offset, anim=FadeIn) + [Indicate(w3["new"], color=FOCUS)], t=1.0,
               cue="the new shareholders' claim")
        b.step([Indicate(w3["old"], color=FOCUS)], t=0.9, cue="the cash the old ones")
        b.step([Indicate(l8c, color=FOCUS, scale_factor=1.05), Indicate(w3["rev"], color=FOCUS)], t=1.0,
               cue="Value depends only on")
        b.step([FadeIn(real, shift=UP * 0.15)], t=0.9, cue="real characteristics")
        b.step([FadeIn(assumes, shift=UP * 0.15), Circumscribe(w3["spend"], color=FOCUS)], t=1.2,
               cue="assumes that the investment policy")
        b.step([Indicate(w3["div"], color=FOCUS, scale_factor=1.15)], t=0.9,
               cue="when the payout policy does")
        b.run()


class BeatPuzzle(Scene):
    """The wrong first attempt for the founder, Tirole's sentence, and the three remedies. 139 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatPuzzle")

        # ---- 1. the project: it costs 100 and is expected to return 128
        me = actor("user", "our founder", 2.4, G2_WAIT, BODY)
        proj = actor("building-factory-2", "the project", 2.4, G2_WAIT, BODY)
        npv = bars([100, 128], ["it needs", "expected\nreturn"], [MUTED, KEEP], height=3.4, width=1.4,
                   gap=1.0, size=HEAD)
        gain = Brace(npv.bar[1], RIGHT, color=FOCUS)
        plus = text("NPV: +28", HEAD, FOCUS)
        cast = VGroup(me, proj).arrange(DOWN, buff=0.8)
        pic1 = VGroup(cast, VGroup(npv, plus)).arrange(RIGHT, buff=1.6)
        plus.next_to(npv, RIGHT, buff=0.5).shift(UP * 0.8)
        first = st.place("full", VGroup(pic1, gain))
        gain.next_to(npv.bar[1], RIGHT, buff=0.1)
        plus.next_to(gain, RIGHT, buff=0.2)
        b.step(first + st.show("title", title("Our founder, through Modigliani-Miller"))
               + [Create(me.pic), FadeIn(me.cap), Create(proj.pic), FadeIn(proj.cap)]
               + g2_frame(npv), t=1.2)
        b.step([FadeToColor(me, INS), Indicate(me, color=FOCUS)], t=0.8, cue="apply it to our founder")
        b.step([FadeToColor(proj, WHITE)] + g2_grow(npv, 0), t=1.0, cue="needs one hundred")
        b.step(g2_grow(npv, 1), t=1.0, cue="Expected return")
        b.step([GrowFromCenter(gain), FadeIn(plus)], t=1.0, cue="Net present value")
        b.step([Indicate(plus, color=FOCUS)], t=0.8, cue="plus twenty-eight")

        # ---- 2. what the theorem says to do: any claim worth 90, keep the rest; funded
        me2 = actor("user", "our founder", 3.4, INS, BODY)
        inv = actor("users", "investors", 3.4, OUT, BODY)
        kinds = VGroup(*[actor(i, w, 1.9, G2_WAIT, BODY) for i, w in (("file-dollar", "debt"),
                                                                       ("certificate", "equity"))]) \
            .arrange(RIGHT, buff=0.5)
        keeps = text("she keeps 28", NUMBER, KEEP)
        row2 = VGroup(inv, me2).arrange(RIGHT, buff=6.6)
        claim = flow(inv, me2, "pay 90 for any claim worth\n90 in expectation", OUT, side=UP, size=BODY)
        kinds.next_to(row2, DOWN, buff=0.9)
        keeps.next_to(me2, DOWN, buff=0.4)
        second = st.place("full", VGroup(VGroup(row2, claim), kinds, keeps).arrange(DOWN, buff=0.6))
        funded = badge(me2.pic, "check", KEEP, 1.1)
        coins = g2_coins(claim)
        b.step(second + [Create(inv.pic), FadeIn(inv.cap), Create(me2.pic), FadeIn(me2.cap)]
               + st.clear("title"), t=1.2, cue="the financing question")
        b.step([GrowArrow(claim.arrow), FadeIn(claim.cap)] + st.add_to("full", coins), t=1.1,
               cue="offer investors any claim")
        b.step([Create(VGroup(*[k.pic for k in kinds]), lag_ratio=0.3), *[FadeIn(k.cap) for k in kinds]],
               t=1.0, cue="debt, equity")
        b.step([Indicate(kinds, color=FOCUS)], t=0.9, cue="it does not matter which")
        b.step([FadeIn(keeps, shift=UP * 0.15)], t=0.9, cue="and keep the rest")
        b.step([Indicate(inv, color=FOCUS)], t=0.8, cue="Investors break even")
        b.step(st.add_to("full", funded, anim=Create), t=0.8, cue="Funded")
        b.step([FadeToColor(funded, BROKEN)] + st.add_to("full", Cross(VGroup(row2, claim, kinds, keeps),
                                                                          stroke_color=BROKEN,
                                                                          stroke_width=9), anim=Create),
               t=1.2, cue="not funded")
        b.step(st.show("title", title("Our wrong first attempt", colour=BROKEN)), t=0.8,
               cue="our wrong first attempt")
        b.step([Indicate(me2, color=BROKEN)], t=0.8, cue="wrong in an instructive way")
        b.step([Indicate(inv, color=FOCUS)], t=0.8, cue="Nothing in either proof")

        # ---- 3. Tirole's sentence: contracts incomplete, so incentives move the size of the pie
        face = drift(photo("jean-tirole", width=3.6), zoom=1.08, seconds=16)
        who = text("Jean Tirole", BODY).next_to(face, DOWN, buff=0.25)
        steps3 = [actor("file-off", "managerial decisions\ncannot be perfectly\nspecified", 1.9, G2_WAIT, LABEL + 4),
                  actor("coin", "incentives given to\nthose who pick them", 1.9, G2_WAIT, LABEL + 4),
                  actor("chart-pie", "the firm's income:\nthe size of the pie", 1.9, G2_WAIT, LABEL + 4),
                  actor("scissors", "the split of the\npie matters", 1.9, G2_WAIT, LABEL + 4)]
        grid = VGroup(steps3[0], steps3[1], steps3[3], steps3[2]).arrange_in_grid(2, 2, buff=(2.0, 0.9))
        hops = [flow(steps3[0].pic, steps3[1].pic, colour=GREY_A), flow(steps3[1].pic, steps3[2].pic, colour=GREY_A),
                flow(steps3[2].pic, steps3[3].pic, colour=GREY_A)]
        third = st.place("full", Group(Group(face, who), VGroup(grid, *hops)).arrange(RIGHT, buff=0.9))
        b.step(third + [FadeIn(face), FadeIn(who)] + [Create(VGroup(*[s_.pic for s_ in steps3]),
                                                              lag_ratio=0.15),
                                                     *[FadeIn(s_.cap) for s_ in steps3]], t=1.2,
               cue="Tirole names it in one sentence")
        b.step([Indicate(who, color=FOCUS)], t=0.8, cue="the key sentence of the chapter")
        b.step([FadeToColor(steps3[0], WHITE)], t=0.8, cue="Whenever managerial decisions")
        b.step([FadeToColor(steps3[1], G2_EQ), GrowArrow(hops[0].arrow)], t=0.9,
               cue="the incentives given to")
        b.step([FadeToColor(steps3[2], FOCUS), GrowArrow(hops[1].arrow)], t=0.9,
               cue="affect the firm's income")
        b.step([Indicate(steps3[2].pic, color=FOCUS)], t=0.8, cue="the size of the pie")
        b.step([FadeToColor(steps3[3], KEEP), GrowArrow(hops[2].arrow)], t=0.9,
               cue="therefore the split")

        # ---- 4. back to value additivity: R was given; here the effort decides R
        big = g2_pie(300, 0.9, first=INS, rest=G2_EQ, start=90.0)
        small = g2_pie(60, 0.9, first=INS, rest=G2_EQ, start=90.0)
        big_tag = text("she keeps a\nlarge slice", BODY, GREY_A, line_spacing=0.8)
        small_tag = text("she keeps a\nsmall slice", BODY, GREY_A, line_spacing=0.8)
        eff = [actor("run", "high effort", 1.9, G2_WAIT, BODY), actor("armchair", "low effort", 1.9, G2_WAIT, BODY)]
        rb = [bars([160], ["R = 160"], [KEEP], height=1.8, width=1.6, shown=["160"], size=HEAD),
              bars([1.0], ["R = 0"], [BROKEN], height=1.8, width=1.6, shown=["0"], size=HEAD)]
        rb[1].bar[0].stretch_to_fit_height(0.04).move_to(rb[1].base.get_center() + UP * 0.02)
        rb[1].value[0].next_to(rb[1].bar[0], UP, buff=0.14)
        top_row = [VGroup(p_, t_).arrange(RIGHT, buff=0.3) for p_, t_ in ((big, big_tag), (small, small_tag))]
        rows4 = [VGroup(tr, e_, r_).arrange(RIGHT, buff=1.2) for tr, e_, r_ in zip(top_row, eff, rb)]
        links = [[flow(r_[0], r_[1], colour=GREY_A), flow(r_[1].pic, r_[2], colour=GREY_A)] for r_ in rows4]
        given = text("value additivity: R is given,\nthe same whatever the split", BODY, G2_WAIT, line_spacing=0.8)
        fourth = st.place("full", VGroup(given, VGroup(*rows4).arrange(DOWN, buff=0.6),
                                         *links[0], *links[1]).arrange(DOWN, buff=0.4)
                          if False else VGroup(VGroup(given, VGroup(*rows4).arrange(DOWN, buff=0.5)).arrange(DOWN, buff=0.4),
                                               *links[0], *links[1]))
        b.step(fourth + [FadeIn(given), FadeIn(top_row[0]), FadeIn(top_row[1])] + g2_frame(rb[0])
               + g2_frame(rb[1]), t=1.2, cue="Look back at the value-additivity proof")
        b.step([Indicate(given, color=FOCUS)], t=0.9, cue="treated R as given")
        b.step([Indicate(VGroup(*top_row), color=FOCUS, scale_factor=1.04)], t=0.9, cue="whatever the split")
        b.step([Create(VGroup(*[e_.pic for e_ in eff])), *[FadeIn(e_.cap) for e_ in eff]], t=1.0,
               cue="But if the founder's effort")
        b.step(g2_grow(rb[0], 0) + [GrowArrow(links[0][1].arrow)], t=0.9, cue="one hundred and sixty")
        b.step(g2_grow(rb[1], 0) + [GrowArrow(links[1][1].arrow)], t=0.8, cue="or zero")
        b.step([FadeToColor(eff[0], KEEP), GrowArrow(links[0][0].arrow), Indicate(big, color=FOCUS)], t=0.9,
               cue="depends on how much of")
        b.step([FadeToColor(eff[1], BROKEN), GrowArrow(links[1][0].arrow), Indicate(small, color=FOCUS)], t=0.9,
               cue="she keeps then")
        b.step([Indicate(VGroup(*rb), color=FOCUS, scale_factor=1.04)], t=1.0, cue="the size of the pie depends")

        # ---- 5. what outsiders can do, each a chapter: covenants, incentives, monitoring
        cov = actor("file-text", "covenants", 2.7, G2_WAIT, BODY)
        inc = actor("chart-pie", "a large slice\nfor the insider", 2.7, G2_WAIT, BODY)
        mon = actor("eye", "monitoring by a large\nclaimholder", 2.7, G2_WAIT, BODY)
        why = [text(w, LABEL + 3, BROKEN, line_spacing=0.8) for w in (
            "only public, and therefore\ncoarse, information", "costly: the slice is no longer\navailable to pay investors",
            "partly a public good:\nundersupplied without a large stake")]
        cols5 = VGroup(*[VGroup(a_, w_).arrange(DOWN, buff=0.4) for a_, w_ in zip((cov, inc, mon), why)]) \
            .arrange(RIGHT, buff=0.9, aligned_edge=UP)
        who_ = VGroup(text("a bank", BODY, OUT), text("or a big shareholder", BODY, OUT)).arrange(RIGHT, buff=0.2)
        who_.next_to(mon, DOWN, buff=0.1)
        verdict = text("none is free: the split of the pie always costs something", HEAD, FOCUS)
        diff = VGroup(text("Modigliani-Miller", BODY, G2_WAIT), text("corporate finance", BODY, WHITE))
        diff.arrange(RIGHT, buff=2.0)
        fifth = st.place("full", VGroup(cols5, verdict, diff).arrange(DOWN, buff=0.6))
        b.step(fifth + st.show("title", title("What outsiders can do: a chapter each"))
               + [Create(VGroup(cov.pic, inc.pic, mon.pic), lag_ratio=0.2), FadeIn(cov.cap), FadeIn(inc.cap),
                  FadeIn(mon.cap)], t=1.2, cue="Tirole lists what outsiders")
        b.step([FadeToColor(cov, WHITE)], t=0.7, cue="They can write covenants")
        b.step([FadeIn(why[0], shift=UP * 0.15)], t=0.9, cue="only be based on public")
        b.step([FadeToColor(inc, WHITE)], t=0.7, cue="give the insider")
        b.step([FadeIn(why[1], shift=UP * 0.15)], t=0.9, cue="that is costly")
        b.step([FadeToColor(mon, WHITE)], t=0.7, cue="delegate monitoring")
        b.step([Indicate(mon, color=OUT)], t=0.8, cue="a bank or a big shareholder")
        b.step([FadeIn(why[2], shift=UP * 0.15)], t=0.9, cue="partly a public good")
        b.step([Indicate(why[2], color=FOCUS)], t=0.8, cue="unless someone holds")
        b.step([FadeIn(verdict, shift=UP * 0.15)], t=1.0, cue="none is free")
        b.step([Indicate(verdict, color=FOCUS, scale_factor=1.03)], t=0.9, cue="always costs something")
        b.step([FadeIn(diff[0]), FadeIn(diff[1])], t=1.0, cue="the whole difference")
        b.step([Indicate(diff[1], color=FOCUS)], t=0.9, cue="and corporate finance")

        # ---- 6. does the data say financing matters?
        firms = VGroup(*[icon("building-factory-2", 1.8, G2_WAIT) for _ in range(5)]) \
            .arrange(RIGHT, buff=0.9)
        dice = VGroup(*[icon("dice-3", 1.0, G2_WAIT) for _ in range(5)])
        for d_, f_ in zip(dice, firms):
            d_.next_to(f_, UP, buff=0.35)
        ask = text("do firms finance themselves in no particular way?", HEAD, WHITE)
        sixth = st.place("full", VGroup(VGroup(firms, dice), ask).arrange(DOWN, buff=0.7))
        b.step(sixth + st.show("title", title("Do the data agree that financing matters?"))
               + [Create(firms, lag_ratio=0.15)], t=1.2, cue="Before we compute it")
        b.step([FadeIn(ask), FadeToColor(firms, WHITE)], t=1.0, cue="let us see whether")
        b.step([Create(dice, lag_ratio=0.1)], t=1.0, cue="If the theorem were right")
        b.step([Indicate(dice, color=FOCUS)], t=0.8, cue="no particular way")
        b.step([Create(Cross(dice, stroke_color=BROKEN, stroke_width=8))], t=0.9, cue="They do not")
        b.run()
