"""Topic 1, group 1: the refusal, and the governance half (insiders, outsiders, moral hazard)."""
from scenes_common import *

# ---- scenes ----


def g1_rise(chart, i):
    """The animations that grow bar `i` of a bars() chart, with its value and its name."""
    return [GrowFromEdge(chart.bar[i], DOWN), FadeIn(chart.value[i]), FadeIn(chart.label[i])]


def g1_beside(name, label, size=1.4, colour=WHITE):
    """An actor whose name sits to the RIGHT of its drawing: for a column of them."""
    pic = icon(name, size, colour)
    cap = text(label, LABEL, colour, line_spacing=0.8).next_to(pic, RIGHT, buff=0.25)
    group = VGroup(pic, cap)
    group.pic, group.cap = pic, cap
    return group


def g1_draw(*actors):
    """The animations that draw actors: each drawing by hand, its name fading in."""
    return [anim for a in actors for anim in (Create(a.pic), FadeIn(a.cap))]


class BeatOpen(Scene):
    """A project worth funding that nobody funds. Four pictures, 72.6 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatOpen")

        # ---- 1. the founder, her project, and what it is worth
        founder = actor("woman", "a founder\nin Campinas", 2.4, INS)
        project = actor("building-factory-2", "her project", 2.2, MUTED)
        pair = VGroup(founder, project).arrange(RIGHT, buff=2.4, aligned_edge=UP)
        runs = flow(founder, project, "runs it properly", INS)
        ring = Circle(radius=0.6, color=WHITE, stroke_width=4)
        wedge = Sector(radius=0.6, start_angle=PI / 2, angle=-0.8 * TAU, color=KEEP,
                       fill_opacity=0.9, stroke_width=0)
        odds = VGroup(VGroup(ring, wedge), text("80%", 46, KEEP)).arrange(RIGHT, buff=0.25)
        prize = VGroup(text("160", 56), text("if it succeeds", LABEL, GREY_A)) \
            .arrange(DOWN, buff=0.08)
        calc = text("0.8 × 160 = 128", BODY, FOCUS)
        outcome = VGroup(VGroup(odds, prize).arrange(RIGHT, buff=0.7), calc).arrange(DOWN, buff=0.3)
        story = VGroup(VGroup(pair, runs), outcome).arrange(DOWN, buff=0.35)
        worth = bars([100, 128], ["it costs", "it returns,\non average"], [MUTED, WHITE],
                     height=3.7, width=1.5, gap=1.0)
        unit = text("thousand reais", LABEL, GREY_A).next_to(worth, UP, buff=0.3)
        top = worth.bar[0].get_top()[1]
        level = DashedLine([worth.bar[0].get_left()[0], top, 0],
                           [worth.bar[1].get_right()[0], top, 0], color=FOCUS)
        gain = Rectangle(width=1.5, height=worth.bar[1].height - worth.bar[0].height,
                         stroke_width=0, fill_color=KEEP, fill_opacity=1) \
            .move_to(worth.bar[1].get_top(), aligned_edge=UP)
        plus = text("+28", NUMBER, KEEP).next_to(gain, RIGHT, buff=0.3)
        plus_cap = text("value created", LABEL, KEEP).next_to(plus, DOWN, buff=0.1)
        chart = VGroup(worth, unit, level, gain, plus, plus_cap)
        first = st.place("full", VGroup(story, chart).arrange(RIGHT, buff=0.9))

        b.step(first + g1_draw(founder, project) + [Create(worth.base), FadeIn(unit)], t=1.2)
        b.step(g1_rise(worth, 0), t=0.9, cue="It costs one hundred thousand")
        b.step([GrowArrow(runs.arrow), FadeIn(runs.cap), FadeToColor(project, WHITE)], t=0.8,
               cue="If she runs it properly")
        b.step([Create(ring), FadeIn(wedge), FadeIn(odds[1])], t=0.8,
               cue="succeeds with probability")
        b.step([FadeIn(prize, shift=UP * 0.2)], t=0.7, cue="returns one hundred and sixty")
        b.step([Write(calc)], t=1.0, cue="Eighty per cent of one hundred and sixty")
        b.step(g1_rise(worth, 1), t=0.9, cue="is one hundred and twenty-eight")
        b.step([Create(level), Indicate(worth.value[0], color=FOCUS)], t=0.8,
               cue="turns one hundred into")
        b.step([FadeIn(gain), FadeIn(plus, scale=1.3), FadeIn(plus_cap)], t=0.8,
               cue="It creates twenty-eight thousand")
        b.step([Circumscribe(plus, color=KEEP)], t=0.8, cue="Nobody disputes")

        # ---- 2. her 10 against the 90 from outside, in three dimensions, and three refusals
        stack = model("funding", width=5.3, loop=False)
        own = VGroup(text("10", NUMBER, INS), text("her own", LABEL, INS)).arrange(RIGHT, buff=0.2)
        need = VGroup(text("90", NUMBER, OUT),
                      text("needed from\noutside", LABEL, OUT, line_spacing=0.8)) \
            .arrange(RIGHT, buff=0.2)
        sums = VGroup(own, need).arrange(RIGHT, buff=0.8)
        lenders = [g1_beside(a, w, 1.6, OUT) for a, w in (("building-bank", "a bank"),
                                                          ("user-dollar", "an angel\ninvestor"),
                                                          ("dental", "her uncle,\na dentist"))]
        column = VGroup(*lenders).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        asking = Group(stack, sums).arrange(DOWN, buff=0.15)
        column.next_to(stack, RIGHT, buff=2.0)
        offers = [flow(who, stack, colour=OUT) for who in lenders]
        ticks = [badge(who.pic, size=0.6) for who in lenders]
        noes = [icon("x", 0.9, BROKEN).move_to(o.arrow.point_from_proportion(0.5)) for o in offers]
        second = st.place("full", Group(asking, column, *offers, *ticks, *noes))

        b.step(second + [FadeIn(stack), FadeIn(own, shift=UP * 0.2)], t=0.7, hold=0,
               cue="She has ten thousand")
        b.step([Run(stack, 0.0, 0.25)], t=1.1)
        b.step([Run(stack, 0.25, 0.6), FadeIn(need, shift=UP * 0.2)], t=1.4,
               cue="She needs ninety")
        b.step(g1_draw(lenders[0]), t=0.7, cue="She goes to a bank")
        b.step(g1_draw(lenders[1]), t=0.7, cue="She goes to an angel")
        b.step(g1_draw(lenders[2]), t=0.7, cue="She goes to her uncle")
        b.step([GrowArrow(o.arrow) for o in offers], t=0.9, cue="looks at the numbers")
        b.step([Create(k) for k in ticks], t=0.7, cue="it is a good project")
        b.step([Run(stack, 0.6, 1.0)] + [FadeToColor(o.arrow, BROKEN) for o in offers], t=1.0,
               cue="And every one of them")
        b.step([Create(x) for x in noes], t=0.5, cue="says no")

        # ---- 3. the theorem that says this cannot happen
        theorem = actor("certificate", "a famous theorem", 2.2)
        prizes = VGroup(icon("medal", 1.3, FOCUS), icon("medal", 1.3, FOCUS)) \
            .arrange(RIGHT, buff=0.05).next_to(theorem.pic, RIGHT, buff=0.4)
        her = actor("woman", "this founder", 2.0, INS)
        upper = VGroup(VGroup(theorem, prizes), her).arrange(RIGHT, buff=4.4, aligned_edge=UP)
        doubt = text("?", 96, FOCUS).next_to(theorem.pic, LEFT, buff=0.35)
        gap = text("?", 96, FOCUS).next_to(her.pic, RIGHT, buff=0.35)
        market = actor("users", "a well-functioning\nmarket", 2.1, MUTED)
        worthy = actor("building-factory-2", "a project that\ncreates value", 2.1, MUTED)
        deal = VGroup(market, worthy).arrange(RIGHT, buff=6.4, aligned_edge=UP)
        money = flow(market, worthy, colour=OUT)
        refusal = text("no", NUMBER, BROKEN).move_to(money.arrow)
        struck = Line(refusal.get_corner(DL) + DL * 0.15, refusal.get_corner(UR) + UR * 0.15,
                      color=WHITE, stroke_width=8)
        price = actor("tag", "at some price", 1.0, FOCUS).next_to(money.arrow, DOWN, buff=0.3)
        third = st.place("full", VGroup(VGroup(upper, doubt, gap),
                                        VGroup(deal, money, refusal, struck, price))
                         .arrange(DOWN, buff=0.45))
        coins = stream(money, n=3, period=3, token=icon("coin", 0.55, OUT))

        b.step(third + g1_draw(theorem, market, worthy) + [FadeIn(refusal)], t=1.2,
               cue="There is a famous theorem")
        b.step([Create(prizes, lag_ratio=0.3)], t=0.9, cue="it won two Nobel prizes")
        b.step([FadeToColor(market, OUT)], t=0.6, cue="in a well-functioning market")
        b.step([Create(struck)], t=0.6, cue="this cannot happen")
        b.step([FadeToColor(worthy, KEEP)], t=0.6, cue="A project that creates value")
        b.step([FadeOut(refusal), FadeOut(struck), GrowArrow(money.arrow)]
               + st.add_to("full", coins), t=0.9, cue="always finds money")
        b.step(g1_draw(price), t=0.7, cue="The only question")
        b.step([FadeIn(doubt, scale=1.5), Wiggle(theorem.pic)], t=0.9, cue="the theorem is wrong")
        b.step(g1_draw(her), t=0.8, cue="something about this founder")
        b.step([FadeIn(gap, scale=1.5)], t=0.6, cue="not in the theorem")

        # ---- 4. what this video computes: short by exactly 2, of something that is not money
        solver = actor("woman", "the founder", 2.0, INS)
        sums_icon = icon("calculator", 1.7)
        cells = VGroup(*[Square(0.5, color=GREY_D, stroke_width=2, fill_opacity=0.85)
                         for _ in range(90)]).arrange_in_grid(rows=6, cols=15, buff=0.1)
        have, lack = VGroup(*cells[:88]), VGroup(*cells[88:])
        head = text("the 90 thousand she needs", LABEL, OUT).next_to(cells, UP, buff=0.25)
        two = VGroup(text("2", 120, FOCUS),
                     text("thousand\nshort", LABEL, FOCUS, line_spacing=0.8)).arrange(RIGHT, buff=0.2)
        not_money = actor("coin-off", "not money", 1.3, FOCUS)
        what = text("?", 110, FOCUS)
        tail = VGroup(two, not_money, what).arrange(RIGHT, buff=0.8).next_to(cells, DOWN, buff=0.4)
        fourth = st.place("full", VGroup(VGroup(solver, sums_icon).arrange(DOWN, buff=0.4),
                                         VGroup(head, cells, tail)).arrange(RIGHT, buff=0.9))

        b.step(fourth + g1_draw(solver) + [Create(sums_icon), FadeIn(cells, lag_ratio=0.01),
                                           FadeIn(head)], t=1.4, cue="By the end of this video")
        b.step([LaggedStart(*[FadeToColor(c, KEEP) for c in have], lag_ratio=0.02)], t=1.3,
               cue="to the last thousand reais")
        b.step([FadeToColor(lack, BROKEN)], t=0.6, cue="why she is turned down")
        b.step([FadeIn(two, scale=1.4), Circumscribe(lack, color=FOCUS)], t=0.9,
               cue="short by exactly two thousand")
        b.step(g1_draw(not_money), t=0.8, cue="of something that is not money")
        b.step([FadeIn(what, scale=1.5)], t=0.6, cue="That missing something")
        b.step(st.show("title", title("What corporate finance is about", FOCUS))
               + [Circumscribe(tail, color=FOCUS)], t=1.0, cue="corporate finance is about")
        b.run()
