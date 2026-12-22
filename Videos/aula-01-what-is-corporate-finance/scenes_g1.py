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


def g1_flow(*args, **kw):
    """flow() with a heavier arrow, so that it still reads when the whole picture is scaled down."""
    kw.setdefault("width", 9)
    return flow(*args, **kw)


def g1_ghost(x=0.0, y=0.0):
    """An invisible point, to anchor a flow arrow where no drawing stands."""
    return Dot([x, y, 0], radius=0.01).set_opacity(0)


def g1_card(name, head, lines, colour=MUTED, size=1.5, width=5.6):
    """A drawing, a bold name and short lines under it: one cell of a grid of cases."""
    pic = icon(name, size, colour)
    cap = text(head, BODY, colour)
    body = VGroup(*[text(l, LABEL, GREY_A, line_spacing=0.8) for l in lines]).arrange(DOWN, buff=0.1)
    group = VGroup(pic, cap, body).arrange(DOWN, buff=0.2)
    group.pic, group.cap, group.body = pic, cap, body
    return group


class BeatTwoSides(Scene):
    """The firm, its insiders and outsiders, and three asymmetries. Five pictures, 143 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatTwoSides")

        # ---- 1. insiders left, outsiders right, money one way, promises the other
        firm = actor("building-factory-2", "the firm", 2.2, MUTED)
        ins = [g1_beside(a, w, 1.2, MUTED) for a, w in (("woman", "the founder"),
               ("briefcase", "the entrepreneur"), ("tie", "the manager"))]
        outs = [g1_beside(a, w, 1.2, MUTED) for a, w in (("users", "shareholders"),
                ("building-bank", "banks"), ("certificate", "bondholders"))]
        left = VGroup(*ins).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        right = VGroup(*outs).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        row = VGroup(left, firm, right).arrange(RIGHT, buff=2.6)
        lt, rt = g1_ghost(left.get_right()[0] + 0.2, 1.9), g1_ghost(right.get_left()[0] - 0.2, 1.9)
        lb, rb = g1_ghost(left.get_right()[0] + 0.2, -1.9), g1_ghost(right.get_left()[0] - 0.2, -1.9)
        cash = g1_flow(rt, lt, "money", OUT, side=UP)
        vows = g1_flow(lb, rb, "promises", INS, side=DOWN)
        what = text("a share of income · a repayment schedule · a seat on the board", LABEL, INS)
        what.next_to(vows.cap, DOWN, buff=0.12)
        side_l = text("insiders", HEAD, INS).next_to(left, UP, buff=0.3)
        side_r = text("outsiders", HEAD, OUT).next_to(right, UP, buff=0.3)
        first = st.place("full", VGroup(row, cash, vows, what, side_l, side_r))
        coins = stream(cash, n=3, period=3, token=icon("coin", 0.5, OUT))
        notes = stream(vows, n=3, period=3, token=icon("file-text", 0.5, INS))

        b.step(first + g1_draw(*ins, *outs, firm), t=1.4)
        b.step([FadeToColor(firm, WHITE)], t=0.8, cue="In the middle, a firm")
        b.step([FadeToColor(ins[0], INS), FadeIn(side_l)], t=0.8, cue="On the left, the people who run it")
        b.step([FadeToColor(ins[1], INS)], t=0.9, cue="the entrepreneur")
        b.step([FadeToColor(ins[2], INS)], t=0.9, cue="the manager")
        b.step([Indicate(side_l, color=FOCUS)], t=0.8, cue="Tirole calls them the insiders")
        b.step([FadeToColor(outs[0], OUT), FadeIn(side_r)], t=0.8, cue="On the right, the people who fund it")
        b.step([FadeToColor(outs[1], OUT)], t=0.5, cue="banks")
        b.step([FadeToColor(outs[2], OUT)], t=0.8, cue="bondholders")
        b.step([Indicate(side_r, color=FOCUS)], t=0.8, cue="The outsiders")
        b.step([GrowArrow(cash.arrow), FadeIn(cash.cap)] + st.add_to("full", coins), t=0.8,
               cue="Money flows from right to left")
        b.step([GrowArrow(vows.arrow), FadeIn(vows.cap)] + st.add_to("full", notes), t=0.8,
               cue="Promises flow from left to right")
        b.step([FadeIn(what, shift=UP * 0.2)], t=0.8, cue="a share of future income")
        b.step([Indicate(what, color=FOCUS)], t=1.2, cue="a repayment schedule")
        b.step([Indicate(side_l, color=FOCUS)], t=0.8, cue="a seat on the board")

        # ---- 2. the Arrow-Debreu machine
        machine = actor("calculator", "the Arrow–Debreu\nmodel", 2.4, MUTED)
        chips = VGroup(*[text(s, BODY, GREY_B) for s in (
            "complete markets", "no taxes", "no transaction costs", "everyone knows everything")]) \
            .arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        priced = actor("tag", "prices an asset", 1.7, MUTED)
        top = VGroup(machine, chips, priced).arrange(RIGHT, buff=1.1)
        quote = text("“said little about the firms' financial choices\nand about their governance”",
                     BODY, FOCUS, line_spacing=0.85)
        second = st.place("full", VGroup(top, quote).arrange(DOWN, buff=0.8))
        b.step(second + g1_draw(machine, priced) + [FadeIn(chips)], t=1.3,
               cue="for most of the twentieth century")
        b.step([FadeToColor(machine, WHITE)], t=0.8, cue="a beautiful general theory")
        b.step([FadeToColor(priced, WHITE)], t=0.8, cue="how claims like these are priced")
        for i, cue in enumerate(("Complete markets", "no taxes", "no transaction costs",
                                 "everyone knows everything")):
            b.step([FadeToColor(chips[i], WHITE)], t=0.8, cue=cue)
        b.step([FadeToColor(machine, KEEP), FadeToColor(priced, KEEP)], t=1.0,
               cue="a powerful machine for pricing an asset")
        b.step([Write(quote)], t=1.0, cue="said little about the firms")

        # ---- 3. in that world the contract says it all: nothing to govern
        co = actor("building-factory-2", "the firm", 2.2)
        contract = actor("contract", "what it does is\nwritten into the contract", 2.0, KEEP)
        cheat = actor("eye-off", "nobody can cheat", 1.6, MUTED)
        nothing = text("nothing to govern", HEAD, BROKEN)
        pair = VGroup(co, contract, cheat).arrange(RIGHT, buff=1.6)
        strike = Line(contract.get_corner(DL), contract.get_corner(UR), color=BROKEN, stroke_width=8)
        third = st.place("full", VGroup(pair, strike, nothing).arrange(DOWN, buff=0.7))
        strike.move_to(contract.pic).scale(1.2)
        refuse = text("Corporate finance begins by refusing it", HEAD, FOCUS).move_to(nothing)
        b.step(third + g1_draw(co, contract, cheat), t=1.2, cue="In that world, what the firm does")
        b.step([FadeIn(nothing, shift=UP * 0.2), FadeToColor(cheat, WHITE)], t=0.8, cue="Nobody can cheat")
        b.step([Indicate(nothing, color=FOCUS)], t=0.8, cue="so there is nothing to govern")
        b.step([Indicate(co.pic, color=FOCUS)], t=0.8, cue="as Tirole teaches it")
        b.step([FadeOut(nothing), Create(strike), FadeToColor(contract, BROKEN)] + st.add_to("full", refuse), t=1.0,
               cue="begins by refusing that assumption")

        # ---- 4. principal and agent
        ins_a = actor("woman", "the insiders:\nthe agent", 2.4, INS)
        out_a = actor("users", "the outsiders:\nthe principal", 2.4, OUT)
        pair2 = VGroup(out_a, ins_a).arrange(RIGHT, buff=3.6)
        funds = g1_flow(out_a, ins_a, "funds", OUT, side=UP)
        knows = actor("eye", "know more", 1.6, INS).next_to(ins_a, DOWN, buff=0.5).shift(LEFT * 1.6)
        does = actor("eye-off", "do what can't\nbe seen", 1.6, INS).next_to(ins_a, DOWN, buff=0.5).shift(RIGHT * 1.6)
        fourth = st.place("full", VGroup(pair2, funds, knows, does))
        b.step(fourth + g1_draw(out_a, ins_a, knows), t=1.2, cue="The insiders know things the outsiders do not")
        b.step(g1_draw(does), t=0.8, cue="and do things the outsiders cannot see")
        b.step([GrowArrow(funds.arrow), FadeIn(funds.cap)], t=0.8, cue="relationship")
        b.step([FadeToColor(out_a, OUT), Indicate(out_a.cap, color=FOCUS)], t=0.8, cue="the outsiders are the principal")
        b.step([Indicate(ins_a.cap, color=FOCUS)], t=0.8, cue="the insiders are the agent")

        # ---- 5. three asymmetries on one timeline, each with the founder in it
        line = Arrow(LEFT * 5.6, RIGHT * 5.6, color=MUTED, buff=0, stroke_width=4)
        ticks = VGroup(*[Dot(radius=0.12, color=MUTED).move_to(line.get_start() * 0.8 * (1 - 2 * k) / 1)
                         for k in range(3)])
        ticks = VGroup(*[Dot(radius=0.12, color=MUTED).move_to([x, 0, 0]) for x in (-4.4, 0, 4.4)])
        when = VGroup(*[text(s, LABEL, GREY_A).next_to(t, DOWN, buff=0.2)
                        for s, t in zip(("before the contract", "in between", "after the outcome"), ticks)])
        cards = [g1_card("search", "adverse selection", ["knows quality\nbefore signing"]),
                 g1_card("eye-off", "moral hazard", ["acts where\nnobody can see"]),
                 g1_card("receipt", "hidden knowledge", ["knows the\nincome earned"])]
        eg = [text(s, LABEL, FOCUS, line_spacing=0.8) for s in ("is her market\nreal?", "days on the\nproject, or not?",
                                              "could report\nless success")]
        cols = VGroup(*[VGroup(c, e).arrange(DOWN, buff=0.3) for c, e in zip(cards, eg)])
        for c, t in zip(cols, ticks):
            c.next_to(t, UP, buff=0.6)
        for e in eg:
            e.set_opacity(0)
        fifth = st.place("full", VGroup(cols, line, ticks, when))
        b.step(fifth + [Create(line), FadeIn(ticks), FadeIn(when)] + g1_draw(*cards)[:0]
               + [anim for c in cards for anim in (Create(c.pic), FadeIn(c.cap))], t=1.3,
               cue="He sorts the problem into three kinds")
        b.step([FadeToColor(cards[0], WHITE), FadeIn(cards[0].body)], t=0.8, cue="First, adverse selection")
        b.step([Indicate(cards[0].body, color=FOCUS)], t=0.8, cue="how good the technology really is")
        b.step([Indicate(cards[0].pic, color=FOCUS)], t=0.8, cue="how risky the market is")
        b.step([FadeToColor(cards[2], WHITE), FadeIn(cards[2].body)], t=0.8, cue="Second, hidden knowledge after the fact")
        b.step([FadeToColor(cards[1], WHITE), FadeIn(cards[1].body)], t=0.8, cue="Third, moral hazard")
        b.step([Indicate(cards[1].body, color=FOCUS)], t=0.8, cue="how carefully projects are chosen")
        b.step([Indicate(cards[1].pic, color=FOCUS)], t=0.8, cue="how much risk is taken")
        b.step([Indicate(cards[1].cap, color=FOCUS)], t=0.8, cue="how much effort goes in")
        b.step([FadeIn(eg[0].set_opacity(1))], t=0.8, cue="Put our founder into each of the three")
        b.step([Indicate(cards[0].pic, color=FOCUS)], t=0.8, cue="she knows, better than any investor")
        b.step([Indicate(eg[0], color=WHITE)], t=0.8, cue="every founder says it does")
        b.step([FadeIn(eg[2].set_opacity(1))], t=0.8, cue="she sees the accounts first")
        b.step([FadeIn(eg[1].set_opacity(1))], t=0.8, cue="after the money arrives, nobody sees")
        b.step([Indicate(eg[1], color=WHITE)], t=0.8, cue="on something easier")
        b.step([Indicate(cols, color=FOCUS)], t=0.8, cue="reasons for an outsider to hesitate")
        b.step([Indicate(ticks, color=FOCUS)], t=0.8, cue="They differ only in timing")
        b.step([FadeToColor(cards[1], FOCUS), Circumscribe(cols[1], color=FOCUS)], t=1.0,
               cue="Hold on to the third one")
        b.step([Indicate(cards[1].pic, color=BROKEN)], t=0.8, cue="that turns down our founder")
        b.run()


def g1_crowd(rows=6, cols=10, colour=OUT, radius=0.1, buff=0.3):
    """A grid of small shareholders."""
    return VGroup(*[Dot(radius=radius, color=colour) for _ in range(rows * cols)]) \
        .arrange_in_grid(rows=rows, cols=cols, buff=buff)


class BeatBerleMeans(Scene):
    """Dispersed owners against one manager; the arithmetic of monitoring; governance defined.
    Four pictures, 108 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatBerleMeans")

        # ---- 1. the crowd and the manager
        berle = photo("adolf-berle", 3.2)
        crowd = g1_crowd(colour=MUTED)
        crowd_cap = text("tens of thousands of shareholders", LABEL, MUTED).next_to(crowd, DOWN, buff=0.3)
        mgr = actor("tie", "one manager,\nowning almost none", 2.2, MUTED)
        ctl = g1_flow(crowd, mgr, "control", MUTED)
        scene1 = VGroup(VGroup(crowd, crowd_cap), mgr).arrange(RIGHT, buff=2.6)
        first = st.place("full", Group(berle, VGroup(scene1, ctl)).arrange(RIGHT, buff=1.0))
        b.step(first + [FadeIn(berle), FadeIn(crowd, lag_ratio=0.01), FadeIn(crowd_cap)] + g1_draw(mgr), t=1.4)
        b.step([Indicate(berle, color=FOCUS)], t=1.5, cue="Adolf Berle and Gardiner Means wrote a book")
        b.step([Indicate(mgr, color=FOCUS)], t=1.5, cue="the separation of ownership and control")
        b.step([FadeToColor(crowd, OUT), FadeToColor(crowd_cap, OUT)], t=1.5, cue="Picture a large company")
        b.step([Indicate(crowd_cap, color=FOCUS)], t=0.7, cue="held by tens of thousands of people")
        b.step([LaggedStart(*[Indicate(d, color=FOCUS, scale_factor=1.8) for d in crowd[:12]], lag_ratio=0.1)],
               t=1.2, cue="each owning a tiny sliver")
        b.step([FadeToColor(mgr, INS), GrowArrow(ctl.arrow), FadeIn(ctl.cap)], t=1.5,
               cue="watching the managers closely")
        b.step([Indicate(crowd, color=BROKEN)], t=1.5, cue="the effort would be theirs")

        # ---- 2. one hundredth of one per cent
        crowd2 = g1_crowd(rows=8, cols=14, colour=MUTED, radius=0.08, buff=0.22)
        her = crowd2[45]
        week = actor("calendar", "a week of reading\nthe accounts", 1.4, WHITE)
        gain = text("+10,000,000", NUMBER, KEEP)
        gain_cap = text("firm's value", LABEL, KEEP).next_to(gain, DOWN, buff=0.1)
        left2 = VGroup(week, VGroup(gain, gain_cap)).arrange(DOWN, buff=0.6)
        stake = text("her stake: 0.01%", BODY, FOCUS)
        share = text("10⁻⁴ × 10,000,000 = 1,000", BODY, FOCUS)
        cost = text("the week costs more", BODY, BROKEN)
        sums = VGroup(stake, share, cost).arrange(DOWN, buff=0.3)
        right2 = VGroup(crowd2, sums).arrange(DOWN, buff=0.5)
        second = st.place("full", VGroup(left2, right2).arrange(RIGHT, buff=1.0))
        pointer = Arrow(her.get_center() + DOWN * 0.9 + LEFT * 0.7, her.get_center(), color=FOCUS, buff=0.1)
        b.step(second + [FadeIn(crowd2, lag_ratio=0.005)] + g1_draw(week), t=1.2, cue="A shareholder owns one hundredth")
        b.step([her.animate.set_color(FOCUS).scale(2.2), FadeIn(stake, shift=UP * 0.2)], t=1.5,
               cue="of one per cent of a firm")
        b.step([Indicate(week.pic, color=FOCUS)], t=1.5, cue="She could spend a week reading the accounts")
        b.step([FadeIn(gain, scale=1.3), FadeIn(gain_cap)], t=1.5, cue="raises the firm's value by ten million")
        b.step([Write(share)], t=1.0, cue="Her share of the gain is one thousand")
        b.step([FadeIn(cost), FadeToColor(week, BROKEN)], t=1.5, cue="The week costs her more than that")
        b.step([LaggedStart(*[FadeToColor(d, KEEP) for d in crowd2], lag_ratio=0.01)], t=1.4,
               cue="every other shareholder collects their share")
        b.step([FadeToColor(her, FOCUS)] + [Indicate(crowd2, color=KEEP)], t=1.5,
               cue="whether or not they lifted a finger")
        nobody = icon("eye-off", 1.4, BROKEN)
        pg = text("monitoring is a public good:\nnobody supplies it", BODY, BROKEN, line_spacing=0.85)
        pgs = VGroup(nobody, pg).arrange(RIGHT, buff=0.4).next_to(sums, DOWN, buff=0.4)
        b.step(st.add_to("full", pgs) + [FadeIn(pgs, shift=UP * 0.2)], t=1.0,
               cue="Monitoring is a public good among shareholders")

        # ---- 3. control passes to the manager; Tirole's premise
        tirole = photo("jean-tirole", 3.2)
        crowd3 = g1_crowd(rows=4, cols=8, colour=OUT, radius=0.08, buff=0.2)
        mgr3 = actor("tie", "a professional\nmanager", 2.4, INS)
        pass_on = g1_flow(crowd3, mgr3, "control passes", OUT)
        quote1 = text("dispersion “creates substantial managerial\ndiscretion, which can be abused”",
                      BODY, BROKEN, line_spacing=0.85)
        quote2 = text("insiders need not act in the best interests\nof the providers of the funds",
                      BODY, FOCUS, line_spacing=0.85)
        row3 = VGroup(crowd3, mgr3).arrange(RIGHT, buff=2.8)
        third = st.place("full", Group(tirole, VGroup(VGroup(row3, pass_on), quote1, quote2)
                                       .arrange(DOWN, buff=0.5)).arrange(RIGHT, buff=0.8))
        b.step(third + [FadeIn(tirole), FadeIn(crowd3)] + g1_draw(mgr3), t=1.2, cue="So control passes")
        b.step([GrowArrow(pass_on.arrow), FadeIn(pass_on.cap)], t=1.5, cue="to a professional manager")
        b.step([FadeIn(quote1, shift=UP * 0.2)], t=1.0, cue="Berle and Means showed that this dispersion")
        b.step([Indicate(tirole, color=FOCUS)], t=1.5, cue="Tirole puts the premise")
        b.step([FadeIn(quote2, shift=UP * 0.2)], t=1.0, cue="corporate insiders need not act")
        b.step([Indicate(crowd3, color=FOCUS)], t=1.5, cue="providers of the funds")
        b.step([Circumscribe(quote2, color=FOCUS)], t=1.5, cue="That gives us the definition")

        # ---- 4. governance, defined from the outsiders' side
        pic_out = actor("users", "the suppliers\nof finance", 2.4, OUT)
        pic_firm = actor("building-factory-2", "the corporation", 2.4, WHITE)
        gives = g1_flow(pic_out, pic_firm, "hand over the money", OUT, side=UP)
        back = g1_flow(pic_firm, pic_out, "assure themselves of\ngetting a return", FOCUS, side=DOWN)
        pair4 = VGroup(pic_out, pic_firm).arrange(RIGHT, buff=4.4)
        nots = VGroup(text("how the firm maximises value", LABEL, BROKEN),
                      text("how the board is organised", LABEL, BROKEN)).arrange(RIGHT, buff=0.8)
        strikes = VGroup(*[Line(t.get_left(), t.get_right(), color=WHITE, stroke_width=5) for t in nots])
        narrow = text("the narrow and orthodox view: governance is the outsiders' problem", BODY, OUT)
        fourth = st.place("full", VGroup(VGroup(pair4, gives, back), nots, narrow).arrange(DOWN, buff=0.7))
        strikes.become(VGroup(*[Line(t.get_left(), t.get_right(), color=WHITE, stroke_width=5) for t in nots]))
        src = text("Shleifer and Vishny, adopted by Tirole", LABEL, GREY_A).next_to(pair4, UP, buff=0.3)
        b.step(fourth + g1_draw(pic_out, pic_firm) + [FadeIn(src)], t=1.2, cue="Tirole adopts the one")
        b.step([GrowArrow(gives.arrow), FadeIn(gives.cap)], t=1.5, cue="the suppliers of finance")
        b.step([GrowArrow(back.arrow), FadeIn(back.cap)], t=1.5, cue="assure themselves of getting a return")
        b.step([FadeIn(nots[0]), Create(strikes[0])], t=1.5, cue="Not how the firm maximises value")
        b.step([FadeIn(nots[1]), Create(strikes[1])], t=1.5, cue="Not how the board is organised")
        b.step([Indicate(back.cap, color=FOCUS)], t=1.5, cue="How the people who handed over the money")
        b.step([FadeIn(narrow, shift=UP * 0.2)], t=1.5, cue="the narrow and orthodox view")
        b.step([Indicate(pic_out, color=FOCUS)], t=1.5, cue="written entirely from the outsiders")
        b.run()


class BeatFourGuises(Scene):
    """Four forms of moral hazard, lit one by one, then what they share. Two pictures, 120 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatFourGuises")

        # ---- 1. four drawings, each lit with the example the narration gives
        cards = [g1_card("armchair", "insufficient effort", ["effort spent in the wrong places"]),
                 g1_card("building-factory-2", "extravagant investment", ["pet projects, empire building"]),
                 g1_card("lock", "entrenchment", ["making oneself indispensable"]),
                 g1_card("plane", "self-dealing", ["perks and, at the extreme, theft"])]
        for c in cards:
            c.pic.scale(1.4)
            c.arrange(DOWN, buff=0.2)
        egs = [text(s, LABEL, FOCUS, line_spacing=0.8) for s in (
            "avoids cost cuts, hard union talks,\nfiring a friend; too many boards",
            "oil firms kept drilling in the late 1970s:\nbuying oil on Wall Street was cheaper",
            "too cautious when winning, gambling when\nlosing; resisting takeovers",
            "RJR Nabisco: 10 jets, 36 pilots.\nTyco, 2002: over 100 million dollars")]
        cells = [VGroup(c, e).arrange(DOWN, buff=0.25) for c, e in zip(cards, egs)]
        grid = VGroup(*cells).arrange_in_grid(rows=2, cols=2, buff=(2.2, 0.6))
        for e in egs:
            e.set_opacity(0)
        first = st.place("full", grid)
        b.step(first + [anim for c in cards for anim in (Create(c.pic), FadeIn(c.cap), FadeIn(c.body))],
               t=1.4)
        b.step([Indicate(grid, color=FOCUS, scale_factor=1.03)], t=1.0, cue="Moral hazard comes in many guises")
        b.step([LaggedStart(*[Indicate(c.pic, color=FOCUS) for c in cards], lag_ratio=0.3)], t=1.2, cue="he lists four")
        b.step([Indicate(cards[0].pic, color=FOCUS)], t=1.3, cue="one row at a time")
        b.step([FadeToColor(cards[0], WHITE)], t=1.3, cue="Row one: insufficient effort")
        b.step([Indicate(cards[0].cap, color=FOCUS)], t=1.0, cue="most executives work very long hours")
        b.step([Indicate(cards[0].body, color=FOCUS)], t=1.0, cue="where the effort goes")
        b.step([egs[0].animate.set_opacity(1)], t=1.0, cue="cutting costs")
        b.step([Indicate(egs[0], color=WHITE)], t=1.0, cue="negotiating hard with unions")
        b.step([Indicate(egs[0], color=WHITE)], t=1.0, cue="firing a friend who is underperforming")
        b.step([Indicate(cards[0].pic, color=FOCUS)], t=1.0, cue="too many outside boards")
        b.step([FadeToColor(cards[1], WHITE)], t=1.0, cue="Row two: extravagant investments")
        b.step([Indicate(cards[1].pic, color=FOCUS)], t=1.0, cue="Pet projects and empire building")
        b.step([egs[1].animate.set_opacity(1)], t=1.0, cue="Michael Jensen on the oil industry")
        b.step([Indicate(cards[1].pic, color=FOCUS)], t=1.0, cue="Oil companies kept exploring")
        b.step([Indicate(egs[1], color=WHITE)], t=1.3, cue="at the prices of the day")
        b.step([Indicate(egs[1], color=WHITE)], t=1.0, cue="buying oil on Wall Street")
        b.step([Indicate(cards[1].cap, color=FOCUS)], t=1.0, cue="The cash was there")
        b.step([Indicate(cards[1].pic, color=FOCUS)], t=0.7, cue="the managers wanted to spend it")
        b.step([FadeToColor(cards[2], WHITE)], t=1.0, cue="Row three: entrenchment")
        b.step([Indicate(cards[2].pic, color=FOCUS)], t=0.7, cue="make the manager personally indispensable")
        b.step([egs[2].animate.set_opacity(1)], t=1.0, cue="Being too cautious when things go well")
        b.step([Indicate(egs[2], color=BROKEN)], t=1.2, cue="gambling for resurrection")
        b.step([Indicate(cards[2].cap, color=FOCUS)], t=1.2, cue="when they go badly")
        b.step([Indicate(cards[2].pic, color=FOCUS)], t=1.0, cue="Resisting takeovers")
        b.step([Indicate(cards[2].body, color=FOCUS)], t=1.0, cue="In parts of Europe and Japan")
        b.step([Indicate(egs[2], color=WHITE)], t=1.0, cue="complex cross-holdings")
        b.step([Indicate(cards[2].cap, color=FOCUS)], t=1.0, cue="double voting rights")
        b.step([FadeToColor(cards[3], WHITE)], t=1.0, cue="Row four")
        b.step([Indicate(cards[3].pic, color=FOCUS)], t=1.0, cue="the corporate jet")
        b.step([egs[3].animate.set_opacity(1)], t=1.0, cue="RJR Nabisco")
        b.step([Indicate(cards[3].pic, color=FOCUS)], t=0.9, cue="ten aircraft")
        b.step([Indicate(egs[3], color=WHITE)], t=1.0, cue="thirty-six company pilots")
        b.step([Indicate(cards[3].body, color=BROKEN)], t=1.0, cue="at the extreme")
        b.step([Indicate(egs[3], color=BROKEN)], t=1.0, cue="plain theft")
        b.step([Indicate(cards[3].cap, color=BROKEN)], t=1.0, cue="Robert Maxwell's use")
        b.step([Indicate(egs[3], color=BROKEN)], t=1.0, cue="employees' pension fund")
        b.step([Indicate(cards[3].cap, color=BROKEN)], t=1.0, cue="where in two thousand and two")
        b.step([Indicate(cards[3].pic, color=BROKEN)], t=1.0, cue="and his collaborators")
        b.step([Indicate(egs[3], color=BROKEN)], t=1.0, cue="one hundred million dollars")

        # ---- 2. what the four share: an action that cannot be written into a contract
        mgr = actor("tie", "the manager", 2.4, INS)
        act = actor("signature-off", "an action that cannot be\nwritten into a contract", 2.2, FOCUS)
        outs = actor("users", "what is left for\nthe outsiders", 2.4, OUT)
        full_bar = Rectangle(width=1.4, height=2.4, color=OUT, fill_color=OUT, fill_opacity=0.9, stroke_width=0)
        row = VGroup(mgr, act, outs).arrange(RIGHT, buff=2.2)
        take = g1_flow(mgr, act, colour=INS)
        shrink = g1_flow(act, outs, "shrinks", BROKEN)
        pile = full_bar.copy().next_to(outs, DOWN, buff=0.4)
        small = Rectangle(width=1.4, height=1.0, color=OUT, fill_color=OUT, fill_opacity=0.9,
                          stroke_width=0).move_to(pile, aligned_edge=DOWN)
        second = st.place("full", VGroup(row, take, shrink, pile))
        small.move_to(pile, aligned_edge=DOWN)
        b.step(second + g1_draw(mgr, act, outs) + [FadeIn(pile)], t=1.3, cue="Four rows")
        b.step([GrowArrow(take.arrow), FadeToColor(mgr, INS)], t=1.2, cue="the manager takes an action")
        b.step([FadeToColor(act, FOCUS)], t=1.0, cue="the outsiders cannot write into a contract")
        b.step([GrowArrow(shrink.arrow), FadeIn(shrink.cap), Transform(pile, small)], t=1.1,
               cue="shrinks what is left")
        b.step([Circumscribe(act, color=FOCUS)], t=1.0, cue="Keep that phrase")
        b.step([Indicate(act.cap, color=FOCUS)], t=1.0, cue="the hinge of the whole course")
        b.run()


def g1_row(name, big, small, colour, size=1.3):
    """One fact: a drawing, a number in large type and one line of words beside it."""
    pic = icon(name, size, colour)
    words = VGroup(text(big, 46, colour), text(small, 28, GREY_A, line_spacing=0.8)) \
        .arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    group = VGroup(pic, words).arrange(RIGHT, buff=0.35)
    group.pic, group.words = pic, words
    return group


class BeatIceberg(Scene):
    """Scandals that got through against the governance that averted them. Four pictures, 120 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatIceberg")

        # ---- 1. the tip: what got through, and the numbers
        berg = model("iceberg", width=6.0, period=12)
        tip_cap = text("what got through", BODY, BROKEN)
        facts = [g1_row("trending-up", "×3, then ×2", "CEO pay, real terms: 1980 to 1994,\nthen again by 2001", BROKEN, 1.3),
                 g1_row("scale", "42× → 531×", "CEO pay over the average wage:\n1982, then 2000", BROKEN),
                 g1_row("coin", "lucky $ = general $", "CEO pay is as sensitive to luck\nas to performance", BROKEN),
                 g1_row("eye", "−23% to −33%", "pay for luck, with a large\nshareholder on the board", KEEP),
                 g1_row("receipt", "7.1 billion dollars", "WorldCom: profits overstated\nfrom 2000", BROKEN)]
        column = VGroup(*facts).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        left = Group(tip_cap, berg).arrange(DOWN, buff=0.2)
        first = st.place("full", Group(left, column).arrange(RIGHT, buff=1.0))
        for f in facts:
            f.set_opacity(0)
        b.step(first + [FadeIn(berg), FadeIn(tip_cap)], t=1.2)
        b.step([Indicate(tip_cap, color=FOCUS)], t=0.7, cue="a list of scandals")
        b.step([Indicate(berg.pic if hasattr(berg,'pic') else tip_cap, color=FOCUS)], t=0.7, cue="a different picture")
        b.step([Indicate(tip_cap, color=FOCUS)], t=1.0, cue="Above the water, the visible misbehaviour")
        b.step([facts[0].animate.set_opacity(1)], t=1.0, cue="Average pay of the chief executives")
        b.step([Indicate(facts[0].pic, color=FOCUS)], t=0.7, cue="roughly tripled in real terms")
        b.step([Indicate(facts[0].words[1], color=WHITE)], t=0.7, cue="between nineteen eighty and nineteen ninety-four")
        b.step([Indicate(facts[0].words[0], color=FOCUS)], t=1.0, cue="roughly doubled again")
        b.step([facts[1].animate.set_opacity(1)], t=1.0, cue="the average chief executive of a large American firm earned")
        b.step([Indicate(facts[1].pic, color=FOCUS)], t=0.7, cue="times the average wage")
        b.step([Indicate(facts[1].words[0], color=FOCUS)], t=1.0, cue="In nineteen eighty-two")
        b.step([facts[2].animate.set_opacity(1)], t=1.0, cue="Bertrand and Mullainathan")
        b.step([Indicate(facts[2].pic, color=WHITE)], t=1.0, cue="an oil price rise")
        b.step([Indicate(facts[2].words[1], color=WHITE)], t=1.0, cue="an exchange rate move")
        b.step([Indicate(facts[2].words[0], color=FOCUS)], t=1.0, cue="chief executive pay is as sensitive")
        b.step([Indicate(facts[2].pic, color=FOCUS)], t=1.0, cue="a lucky dollar")
        b.step([Indicate(facts[2].words[1], color=FOCUS)], t=0.7, cue="a general dollar")
        b.step([facts[3].animate.set_opacity(1)], t=1.0, cue="an additional large shareholder")
        b.step([Indicate(facts[3].words[0], color=KEEP)], t=1.0, cue="twenty-three and thirty-three")
        b.step([facts[4].animate.set_opacity(1)], t=1.0, cue="Then accounting")
        b.step([Indicate(facts[4].pic, color=FOCUS)], t=1.2, cue="WorldCom's profits")
        b.step([Indicate(facts[4].words[1], color=WHITE)], t=1.5, cue="overstated by seven point one billion")
        b.step([Indicate(facts[4].words[0], color=FOCUS)], t=1.0, cue="That is the tip")

        # ---- 2. below the water: the averted ones
        berg2 = model("iceberg", width=6.0, period=12)
        below = text("the averted ones", BODY, KEEP)
        averted = [g1_row(a, "", w, MUTED, 0.9) for a, w in (
            ("contract", "covenants"), ("users", "the board"), ("calculator", "the auditors"),
            ("flag", "the threat of a takeover"), ("building-bank", "the lender who refused"))]
        for r in averted:
            r.remove(r.words[0])
            r.words = r.words[1]
            r.words.scale(1.4)
            r.arrange(RIGHT, buff=0.35)
        col2 = VGroup(*averted).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        left2 = Group(berg2, below).arrange(DOWN, buff=0.2)
        second = st.place("full", Group(left2, col2).arrange(RIGHT, buff=1.2))
        names = ["the covenants", "the board", "the auditors", "the threat of a takeover",
                 "the lender who refused"]
        b.step(second + [FadeIn(berg2)] + [Create(r.pic) for r in averted] + [FadeIn(r.words) for r in averted],
               t=1.3, cue="Now the part below the water")
        b.step([FadeIn(below)], t=1.0, cue="what we observe is the misbehaviour that got through")
        b.step([Indicate(below, color=FOCUS), Indicate(berg2, color=KEEP)], t=2.5, cue="Underneath it is everything that was prevented")
        for r, nm in zip(averted, names):
            b.step([FadeToColor(r, KEEP)], t=0.8, cue=nm)
        b.step([Circumscribe(below, color=KEEP)], t=0.8, cue="He calls them")
        b.step([LaggedStart(*[Indicate(r, color=KEEP) for r in averted], lag_ratio=0.3)], t=2.5, cue="the averted ones")

        # ---- 3. how to read evidence: few scandals, two possible causes
        few = actor("search", "a country or a firm\nwith few scandals", 2.4, MUTED)
        good = actor("shield-check", "excellent governance", 2.0, KEEP)
        empty = actor("coin-off", "so little outside finance that\nthere is nothing to steal", 2.0, BROKEN)
        causes = VGroup(good, empty).arrange(DOWN, buff=1.0, aligned_edge=LEFT)
        either = text("or", HEAD, FOCUS)
        row = VGroup(few, causes).arrange(RIGHT, buff=3.2)
        f1, f2 = g1_flow(few, good, colour=KEEP), g1_flow(few, empty, colour=BROKEN)
        tipsmall = text("the size of the tip tells you\nsurprisingly little about the iceberg", BODY, FOCUS,
                        line_spacing=0.85)
        third = st.place("full", VGroup(VGroup(row, f1, f2), tipsmall).arrange(DOWN, buff=0.7))
        either.move_to((good.get_center() + empty.get_center()) / 2 + LEFT * 0.0)
        b.step(third + g1_draw(few, good, empty), t=1.3, cue="This matters for how you read evidence")
        b.step([GrowArrow(f1.arrow), FadeToColor(good, KEEP)], t=1.0, cue="might have excellent governance")
        b.step([GrowArrow(f2.arrow), FadeToColor(empty, BROKEN)], t=1.0, cue="there is nothing left to steal")
        b.step([FadeIn(tipsmall, shift=UP * 0.2)], t=1.0, cue="The size of the visible tip")

        # ---- 4. our founder's refusal is one of the averted ones
        her = actor("woman", "our founder", 2.2, INS)
        bank = actor("building-bank", "her lenders", 2.2, OUT)
        asks = g1_flow(her, bank, "asks for money", INS, side=UP)
        no = icon("x", 1.2, BROKEN)
        headline = actor("eye-off", "never makes the news", 1.4, MUTED)
        works = text("governance working, at a cost", HEAD, KEEP)
        pair = VGroup(her, bank).arrange(RIGHT, buff=4.4)
        fourth = st.place("full", VGroup(VGroup(pair, asks), no, VGroup(headline, works).arrange(RIGHT, buff=1.0))
                          .arrange(DOWN, buff=0.7))
        no.move_to(asks.arrow.point_from_proportion(0.5))
        b.step(fourth + g1_draw(her, bank, headline), t=1.2, cue="And it tells you something about our founder")
        b.step([GrowArrow(asks.arrow), FadeIn(asks.cap)], t=1.0, cue="Her lenders' refusal")
        b.step([Create(no), FadeToColor(bank, KEEP)], t=1.0, cue="is one of the averted ones")
        b.step([Indicate(headline, color=FOCUS)], t=1.0, cue="It never makes the news")
        b.step([FadeIn(works, shift=UP * 0.2)], t=1.0, cue="It is governance working")
        b.run()


class BeatGrocer(Scene):
    """Four instruments, the Jensen-Murphy measurement, the grocer, two caveats, the pie.
    Five pictures, 117 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatGrocer")

        # ---- 1. four instruments
        cards = [g1_card("coin", "pay", ["salary, bonus,\nshares, stock options"], size=1.7),
                 g1_card("door-exit", "implicit incentives", ["fired, taken over,\npushed into bankruptcy"], size=1.7),
                 g1_card("eye", "monitoring", ["by the board and\nby large investors"], size=1.7),
                 g1_card("swords", "competition", ["in the product market"], size=1.7)]
        for c in cards:
            c.body.set_opacity(0)
        first = st.place("full", VGroup(*cards).arrange(RIGHT, buff=0.9, aligned_edge=UP))
        b.step(first + [anim for c in cards for anim in (Create(c.pic), FadeIn(c.cap))], t=1.4)
        b.step([Indicate(VGroup(*[c.pic for c in cards]), color=FOCUS, scale_factor=1.05)], t=1.5, cue="make the managers outsiders too")
        b.step([Indicate(cards[0].pic, color=FOCUS)], t=1.5, cue="give them a stake")
        b.step([LaggedStart(*[Indicate(c.cap, color=FOCUS) for c in cards], lag_ratio=0.3)], t=1.0, cue="section one point two")
        b.step([FadeToColor(cards[0], WHITE), cards[0].body.animate.set_opacity(1)], t=1.5, cue="Monetary compensation")
        b.step([Indicate(cards[0].pic, color=FOCUS)], t=1.1, cue="stock options")
        b.step([FadeToColor(cards[1], WHITE), cards[1].body.animate.set_opacity(1)], t=1.1, cue="Implicit incentives")
        b.step([FadeToColor(cards[2], WHITE), cards[2].body.animate.set_opacity(1)], t=1.5, cue="Monitoring by the board")
        b.step([FadeToColor(cards[3], WHITE), cards[3].body.animate.set_opacity(1)], t=1.5, cue="competition in the product market")
        b.step([Indicate(cards[3].pic, color=FOCUS)], t=1.5, cue="How strong are these incentives in practice")
        b.step([Indicate(VGroup(*[c.pic for c in cards]), color=FOCUS)], t=1.5, cue="the most famous measurement")

        # ---- 2. the measurement: a thousand dollars of shareholder wealth, 3.25 reach the chief executive
        ceo = actor("tie", "the median CEO of the 250\nlargest US public firms", 2.2, INS)
        stake = text("holds 0.25% of the shares", BODY, INS)
        chart = bars([1000, 3.25], ["shareholder wealth\n+1,000 dollars", "the CEO's pocket\n+3.25 dollars"],
                     [OUT, INS], height=3.6, width=1.8, gap=2.0)
        parts = text("shares · options · this year's and next year's salary · chance of dismissal", LABEL, GREY_A)
        ratio = text("3.25 / 1,000 ≈ 0.3%", HEAD, FOCUS)
        left = VGroup(ceo, stake).arrange(DOWN, buff=0.4)
        right = VGroup(chart, parts, ratio).arrange(DOWN, buff=0.35)
        second = st.place("full", VGroup(left, right).arrange(RIGHT, buff=1.0))
        b.step(second + g1_draw(ceo) + [Create(chart.base)], t=1.2, cue="Michael Jensen and Kevin Murphy")
        b.step([Indicate(ceo.pic, color=FOCUS)], t=1.5, cue="chief executives of the two hundred and fifty")
        b.step([Indicate(ceo.cap, color=FOCUS)], t=1.5, cue="largest American public firms")
        b.step([FadeIn(stake, shift=UP * 0.2)], t=1.5, cue="a quarter of one per cent")
        b.step(g1_rise(chart, 0), t=1.5, cue="Now take a one-thousand-dollar increase")
        b.step([FadeIn(parts, shift=UP * 0.2)], t=1.5, cue="Add up everything that moves")
        b.step([Indicate(parts, color=FOCUS)], t=1.5, cue="shares, options")
        b.step([Indicate(parts, color=WHITE)], t=1.5, cue="this year's and next year's salary")
        b.step([Indicate(parts, color=FOCUS)], t=1.5, cue="chance of being dismissed")
        b.step(g1_rise(chart, 1), t=1.5, cue="three dollars and twenty-five cents")
        b.step([Indicate(chart.value[1], color=FOCUS)], t=1.5, cue="Three twenty-five, per thousand")
        b.step([Indicate(chart.bar[0], color=FOCUS)], t=0.7, cue="Divide")
        b.step([Write(ratio)], t=1.5, cue="about a third of one per cent")
        b.step([Indicate(ratio, color=WHITE), Indicate(chart.bar[1], color=FOCUS)], t=2.5, cue="Tirole's comment is the line to remember")

        # ---- 3. the grocer
        grocer = actor("shopping-cart", "the grocer", 1.7, INS)
        others = actor("users", "other people", 1.7, OUT)
        total = Rectangle(width=9.0, height=0.9, color=OUT, fill_color=OUT, fill_opacity=0.9, stroke_width=0)
        keep = Rectangle(width=0.09, height=0.9, color=INS, fill_color=INS, fill_opacity=1, stroke_width=0)
        keep.align_to(total, LEFT).align_to(total, UP)
        kept = text("keeps 0.3 cents", LABEL, INS).next_to(total, UP, buff=0.5).align_to(total, LEFT)
        gave = text("gives 99.7 cents to other people", LABEL, OUT).next_to(total, DOWN, buff=0.3)
        tick = Line(keep.get_top(), kept.get_bottom(), color=INS, stroke_width=3)
        apples = actor("apple", "the apples on\nthe fruit stand", 1.3, KEEP)
        eaten = text("... eating them?", BODY, FOCUS)
        bar_part = VGroup(kept, tick, total, keep, gave)
        end = VGroup(apples, eaten).arrange(RIGHT, buff=0.5)
        top = VGroup(grocer, others, end).arrange(RIGHT, buff=1.4)
        third = st.place("full", VGroup(top, bar_part).arrange(DOWN, buff=0.6))
        b.step(third + g1_draw(grocer, others) + [FadeIn(total), FadeIn(keep)], t=1.3, cue="Suppose your grocer kept")
        b.step([FadeIn(kept), Create(tick), FadeToColor(grocer, INS)], t=1.5, cue="zero point three cents")
        b.step([FadeIn(gave), FadeToColor(others, OUT)], t=1.5, cue="ninety-nine point seven cents")
        b.step(g1_draw(apples), t=0.7, cue="eating the apples")
        b.step([FadeIn(eaten, scale=1.3)], t=1.5, cue="on the fruit stand")

        # ---- 4. two caveats
        bk = bars([3.25, 25, 5.3], ["Jensen and\nMurphy", "Hall and\nLiebman,\nmean", "Hall and\nLiebman,\nmedian"],
                  [MUTED, KEEP, KEEP], height=3.4, width=1.3, gap=1.0, size=24)
        unit = text("CEO's gain per 1,000 dollars\nof shareholder wealth", LABEL, GREY_A).next_to(bk, UP, buff=0.3)
        mgr = actor("woman", "a risk-averse manager", 2.0, INS)
        eggs = actor("basket", "all her wealth in\none firm", 1.8, INS)
        risky = actor("building-factory-2", "a risky but\nvaluable project", 1.8, MUTED)
        no = icon("x", 0.7, BROKEN)
        side = VGroup(VGroup(mgr, eggs).arrange(RIGHT, buff=0.8), risky).arrange(DOWN, buff=0.9)
        # from under her name: joined at the drawing, the arrow and its cross lay on the name
        refuse = g1_flow(mgr.cap.get_bottom() + DOWN * 0.05, risky, colour=BROKEN, buff=0.08)
        fourth = st.place("full", VGroup(VGroup(unit, bk).arrange(DOWN, buff=0.2), VGroup(side, refuse))
                     .arrange(RIGHT, buff=1.2))
        no.move_to(refuse.arrow.point_from_proportion(0.5))
        b.step(fourth + [Create(bk.base), FadeIn(unit)] + g1_rise(bk, 0) + g1_draw(mgr, eggs, risky),
               t=1.3, cue="Two caveats, both from the book")
        b.step([Indicate(bk.label[1], color=FOCUS)], t=1.5, cue="Later studies, by Hall and Liebman")
        b.step([Indicate(bk.base, color=FOCUS)], t=1.5, cue="once stock options are counted properly")
        b.step(g1_rise(bk, 1), t=1.5, cue="a mean of twenty-five dollars")
        b.step(g1_rise(bk, 2), t=1.5, cue="a median of five dollars")
        b.step([Indicate(eggs, color=FOCUS)], t=1.5, cue="And a stake can be too large")
        b.step([GrowArrow(refuse.arrow), Create(no), FadeToColor(mgr, BROKEN)], t=1.5,
               cue="will refuse risky but valuable projects")

        # ---- 5. how much of the pie
        pie_all = Circle(radius=2.2, color=OUT, fill_color=OUT, fill_opacity=0.35, stroke_width=3)
        slice_ = Sector(radius=2.2, start_angle=PI / 2, angle=-1.1, color=INS, fill_opacity=0.9, stroke_width=0)
        q = text("?", 120, FOCUS)
        who = actor("tie", "the insider", 1.8, INS)
        rest = actor("users", "the rest, to be safe", 1.8, OUT)
        pie = VGroup(pie_all, slice_)
        q.move_to(slice_.get_center() + (slice_.get_center() - pie_all.get_center()) * 0.1)
        ask = text("How much of the pie must the insider keep?", HEAD, FOCUS)
        fifth = st.place("full", VGroup(VGroup(who, pie, rest).arrange(RIGHT, buff=1.3), ask).arrange(DOWN, buff=0.6))
        q.move_to(slice_.get_center())
        b.step(fifth + g1_draw(who, rest) + [FadeIn(pie_all)], t=1.2, cue="So the question is never")
        b.step([FadeIn(slice_), FadeIn(q, scale=1.4)], t=1.5, cue="how much of the pie the insider")
        b.step([Write(ask)], t=1.5, cue="for the rest to be safe")
        b.run()


class BeatOptions(Scene):
    """A share against an option, on axes; then repricing; then the slice that points the other
    way. Three pictures, 120 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatOptions")

        # ---- 1. payoff of a share and of an option
        ax, panel = axes_panel([0, 10, 1], [0, 10, 1], x_label="share price P at payout",
                               y_label="manager's payoff", width=7.0, height=4.6)
        mgr = actor("tie", "the manager", 1.8, INS)
        t_share = text("straight share:\npays P", BODY, INS, line_spacing=0.85)
        t_opt = MathTex(r"\text{option: } \max(0,\, P - P^S)", font_size=40, color=FOCUS)
        t_many = text("same budget: more options,\nstronger incentive near the top", LABEL, FOCUS, line_spacing=0.85)
        t_water = text("under water: nothing to lose\nfrom a wild gamble", LABEL, BROKEN, line_spacing=0.85)
        side = VGroup(mgr, t_share, t_opt, t_many, t_water).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        for m in side[1:]:
            m.set_opacity(0)
        first = st.place("full", VGroup(panel, side).arrange(RIGHT, buff=0.8))
        share = ax.plot(lambda x: x, x_range=[0, 10], color=INS, stroke_width=6)
        option = VGroup(Line(ax.c2p(0, 0), ax.c2p(5, 0), color=FOCUS, stroke_width=8),
                        Line(ax.c2p(5, 0), ax.c2p(10, 5), color=FOCUS, stroke_width=6))
        many = DashedLine(ax.c2p(5, 0), ax.c2p(10, 8), color=FOCUS, stroke_width=5)
        kink = Dot(ax.c2p(5, 0), color=FOCUS, radius=0.1)
        strike = MathTex("P^S", font_size=40, color=FOCUS).next_to(kink, UP, buff=0.2)
        water = Rectangle(width=ax.c2p(5, 0)[0] - ax.c2p(0, 0)[0],
                          height=ax.c2p(0, 10)[1] - ax.c2p(0, 0)[1], stroke_width=0,
                          fill_color=BROKEN, fill_opacity=0.18).move_to(ax.c2p(2.5, 5))

        def show(mob):
            return mob.animate.set_opacity(1)

        b.step(first + [FadeIn(panel), FadeIn(mgr)], t=1.2)
        b.step([Indicate(mgr.pic, color=FOCUS)], t=1.5, cue="what kind of stake")
        b.step([Indicate(panel, color=FOCUS, scale_factor=1.02)], t=1.5, cue="the two standard forms")
        b.step([Indicate(mgr.pic, color=FOCUS)], t=1.5, cue="the picture does the arguing")
        b.step([Indicate(panel, color=FOCUS, scale_factor=1.02)], t=1.5, cue="On the horizontal axis, the share price")
        b.step([Indicate(mgr.cap, color=FOCUS)], t=1.5, cue="what the manager receives")
        b.step([Create(share), show(t_share)], t=1.2, cue="First, a straight share")
        b.step([Indicate(share, color=WHITE)], t=1.5, cue="A straight line through the origin")
        b.step([Create(option[0])], t=1.5, cue="Second, a stock option")
        b.step([FadeIn(kink), FadeIn(strike)], t=1.5, cue="with strike price P S")
        b.step([Create(option[1])], t=1.5, cue="If the price ends above the strike")
        b.step([Indicate(option[1], color=WHITE)], t=1.5, cue="she exercises and gains")
        b.step([Indicate(option[0], color=WHITE)], t=1.5, cue="If it ends below")
        b.step([show(t_opt)], t=1.5, cue="So the option pays the maximum")
        b.step([Indicate(option[0], color=WHITE)], t=1.0, cue="flat at zero")
        b.step([Indicate(kink, color=WHITE, scale_factor=3)], t=1.0, cue="then a kink at the strike")
        b.step([Indicate(option[1], color=WHITE)], t=1.5, cue="then a line rising one for one")
        b.step([Indicate(share, color=WHITE)], t=1.5, cue="An option is cheaper than a share")
        b.step([Create(many)], t=1.5, cue="the firm can give many more options")
        b.step([Indicate(many, color=WHITE)], t=1.5, cue="each one moves just as much as a share")
        b.step([show(t_many)], t=1.5, cue="Per real spent")
        b.step([FadeIn(water), show(t_water)], t=1.5, cue="But look at the flat part")
        b.step([Indicate(water, color=BROKEN)], t=1.5, cue="the option is under water")
        b.step([Indicate(option[0], color=BROKEN)], t=1.5, cue="worth little unless something remarkable happens")
        b.step([Circumscribe(t_water, color=BROKEN)], t=1.5, cue="has nothing to lose from a wild gamble")
        b.step([Indicate(option[1], color=WHITE)], t=1.5, cue="something to win")
        b.step([Circumscribe(water, color=BROKEN)], t=1.5, cue="the gamble for resurrection")
        b.step([Indicate(strike, color=WHITE)], t=1.5, cue="the promise behind options is fragile")
        b.step([Indicate(share, color=BROKEN)], t=1.5, cue="When the price falls")
        b.step([Indicate(kink, color=FOCUS, scale_factor=3)], t=0.9, cue="lower the strike")
        b.step([Indicate(many, color=WHITE)], t=1.5, cue="or grant new ones")

        # ---- 2. repricing, and how many options were under water
        before_after = bars([80, 23], ["stock price,\nAscend", "after the fall"], [MUTED, BROKEN],
                            height=3.2, width=1.5, gap=1.3, size=26)
        cut = text("executives' strikes were cut accordingly", LABEL, FOCUS)
        pie = Circle(radius=1.6, color=OUT, fill_color=OUT, fill_opacity=0.35, stroke_width=3)
        under = Sector(radius=1.6, start_angle=PI / 2, angle=-TAU * 0.56, color=BROKEN, fill_opacity=0.85,
                       stroke_width=0, arc_center=pie.get_center())
        cap = text("2002: more than half of all stock\noptions out of the money", LABEL, BROKEN, line_spacing=0.85)
        left2 = VGroup(before_after, cut).arrange(DOWN, buff=0.4)
        right2 = VGroup(VGroup(pie, under), cap).arrange(DOWN, buff=0.4)
        second = st.place("full", VGroup(left2, right2).arrange(RIGHT, buff=1.6))
        b.step(second + [FadeOut(m) for m in (share, option, many, kink, strike, water)]
               + [Create(before_after.base)] + g1_rise(before_after, 0), t=1.2,
               cue="Tirole's example: Ascend Communications")
        b.step(g1_rise(before_after, 1), t=1.0, cue="to twenty-three")
        b.step([FadeIn(cut, shift=UP * 0.2)], t=1.2, cue="were cut accordingly")
        b.step([FadeIn(pie)], t=1.5, cue="He notes that more than half")
        b.step([FadeIn(under), FadeIn(cap)], t=1.0, cue="out of the money in two thousand and two")

        # ---- 3. in bad states the slice points the other way
        mgr3 = actor("tie", "the insider", 2.0, INS)
        out3 = actor("users", "the outsiders", 2.0, OUT)
        head = VGroup(mgr3, out3).arrange(RIGHT, buff=5.0)
        good = text("good states", BODY, KEEP)
        bad = text("bad states", BODY, BROKEN)
        up1, up2 = (Arrow(DOWN * 0.6, UP * 0.6, color=c, buff=0, stroke_width=10) for c in (INS, OUT))
        up3, dn3 = Arrow(DOWN * 0.6, UP * 0.6, color=INS, buff=0, stroke_width=10), \
            Arrow(UP * 0.6, DOWN * 0.6, color=OUT, buff=0, stroke_width=10)
        row_g = VGroup(up1, good, up2).arrange(RIGHT, buff=1.5)
        row_b = VGroup(up3, bad, dn3).arrange(RIGHT, buff=1.5)
        slice_ = text("the design of the insider's slice is itself part of the problem", BODY, FOCUS)
        third = st.place("full", VGroup(head, row_g, row_b, slice_).arrange(DOWN, buff=0.6))
        for m in (up1, up2, up3, dn3, good, bad, slice_):
            m.set_opacity(0)
        b.step(third + g1_draw(mgr3, out3), t=1.2, cue="So even the instrument meant to align")
        b.step([show(good), show(up1), show(up2)], t=1.5, cue="insiders with outsiders")
        b.step([show(bad), show(up3), show(dn3)], t=1.5, cue="has a shape that, in bad states")
        b.step([Indicate(dn3, color=BROKEN)], t=1.5, cue="points the other way")
        b.step([show(slice_)], t=1.0, cue="The design of the insider's slice")
        b.run()


class BeatWatchers(Scene):
    """The three instruments that work through people watching. Five pictures, 110 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatWatchers")

        # ---- 1. implicit incentives: a manager who performs badly is replaced
        poor = actor("trending-down", "poor performance", 2.2, MUTED)
        mgr = actor("tie", "the manager", 2.2, MUTED)
        gone = actor("door-exit", "replaced", 2.2, MUTED)
        row = VGroup(poor, mgr, gone).arrange(RIGHT, buff=2.6)
        f1, f2 = g1_flow(poor, mgr, colour=MUTED), g1_flow(mgr, gone, colour=MUTED)
        lands = VGroup(*[text(c, BODY, MUTED) for c in ("United States", "Germany", "Japan")]) \
            .arrange(RIGHT, buff=1.0)
        same = text("turnover rises after poor performance; similar pattern in", LABEL, GREY_A) \
            .next_to(lands, UP, buff=0.3)
        first = st.place("full", VGroup(VGroup(row, f1, f2), VGroup(same, lands)).arrange(DOWN, buff=0.8))
        b.step(first + g1_draw(poor, mgr, gone), t=1.3)
        b.step([Indicate(lands, color=FOCUS)], t=0.7, cue="The other three work through people watching")
        b.step([FadeToColor(poor, BROKEN)], t=0.8, cue="A manager who performs badly")
        b.step([GrowArrow(f1.arrow), FadeToColor(mgr, INS)], t=0.8, cue="risks being replaced")
        b.step([GrowArrow(f2.arrow), FadeToColor(gone, WHITE)], t=0.8, cue="The evidence says the risk is real")
        b.step([FadeIn(same, shift=UP * 0.2), FadeIn(lands)], t=0.8, cue="top-executive turnover rises")
        b.step([Indicate(lands[0], color=FOCUS)], t=0.8, cue="the United States")
        b.step([Indicate(lands[1], color=FOCUS)], t=0.8, cue="Germany")
        b.step([Indicate(lands[2], color=FOCUS)], t=0.8, cue="Japan")

        # ---- 2. distress sharpens it
        chart = bars([52, 19], ["financially\ndistressed", "equally poor returns,\nno distress"],
                     [BROKEN, MUTED], height=3.6, width=1.8, gap=2.0, fmt="{:g}%", size=26)
        unit = text("firms that replace senior management", LABEL, GREY_A).next_to(chart, UP, buff=0.3)
        debt = actor("building-bank", "debt itself\ndisciplines", 2.0, OUT)
        gilson = text("Stuart Gilson", BODY, FOCUS)
        second = st.place("full", VGroup(VGroup(unit, chart).arrange(DOWN, buff=0.2),
                                         VGroup(gilson, debt).arrange(DOWN, buff=0.5)).arrange(RIGHT, buff=1.4))
        b.step(second + [Create(chart.base), FadeIn(unit), FadeIn(gilson)], t=1.1, cue="And financial distress sharpens it")
        b.step(g1_rise(chart, 0), t=0.8, cue="fifty-two per cent")
        b.step(g1_rise(chart, 1), t=0.8, cue="against nineteen per cent")
        b.step(g1_draw(debt), t=0.8, cue="Debt, in other words, is itself")
        b.step([Indicate(debt.pic, color=FOCUS)], t=0.8, cue="a disciplining device")
        b.step([Indicate(debt.cap, color=FOCUS)], t=0.8, cue="Hold that thought")

        # ---- 3. monitoring, split in two
        firm = actor("building-factory-2", "the firm", 2.0, WHITE)
        act = [g1_beside(a, w, 1.0, MUTED) for a, w in (("users", "a large shareholder\non the board"),
               ("building-bank", "a bank renegotiating\na loan"), ("certificate", "a creditor in\na restructuring"))]
        spec = [g1_beside(a, w, 1.0, MUTED) for a, w in (("chart-line", "a stock analyst"),
                ("rosette", "a rating agency"), ("door-exit", "a short-term lender\nwho will not\nroll over"))]
        lcol = VGroup(*act).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        rcol = VGroup(*spec).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        h_act = text("active: forward-looking,\nwith control rights", LABEL, OUT)
        h_spec = text("speculative: backward-looking,\nno control", LABEL, FOCUS)
        left3, right3 = VGroup(h_act, lcol).arrange(DOWN, buff=0.4), VGroup(h_spec, rcol).arrange(DOWN, buff=0.4)
        row3 = VGroup(left3, firm, right3).arrange(RIGHT, buff=2.6)
        steer = g1_flow(lcol, firm, "intervenes", OUT, side=UP)
        look = g1_flow(rcol, firm, "takes a picture,\nacts on it", FOCUS, side=DOWN)
        eyes = icon("binoculars", 1.0, FOCUS)
        prices = text("disciplines through prices and the threat of leaving", LABEL, FOCUS)
        third = st.place("full", VGroup(VGroup(row3, steer, look), prices).arrange(DOWN, buff=0.5))
        for m in (h_act, h_spec, prices):
            m.set_opacity(0)
        b.step(third + g1_draw(firm, *act, *spec), t=1.3, cue="Second, monitoring")
        b.step([h_act.animate.set_opacity(1), FadeToColor(act[0], OUT)], t=0.8, cue="Active monitoring is forward-looking")
        b.step([GrowArrow(steer.arrow), FadeIn(steer.cap)], t=0.8, cue="someone with control rights intervenes")
        b.step([Indicate(steer.arrow, color=FOCUS)], t=0.7, cue="to change what the firm will do")
        b.step([Indicate(act[0], color=FOCUS)], t=0.7, cue="a large shareholder on the board")
        b.step([FadeToColor(act[1], OUT)], t=0.8, cue="a bank renegotiating a loan")
        b.step([FadeToColor(act[2], OUT)], t=0.8, cue="a creditor in a restructuring")
        b.step([h_spec.animate.set_opacity(1), FadeToColor(spec[0], FOCUS)], t=0.8, cue="Speculative monitoring is backward-looking")
        b.step([GrowArrow(look.arrow), FadeIn(look.cap)], t=0.8, cue="takes a picture of what the firm has done")
        b.step([Indicate(h_spec, color=WHITE)], t=0.7, cue="acts on it without controlling anything")
        b.step([Indicate(spec[0], color=WHITE)], t=0.7, cue="a stock analyst")
        b.step([FadeToColor(spec[1], FOCUS)], t=0.8, cue="a rating agency")
        b.step([FadeToColor(spec[2], FOCUS)], t=0.8, cue="a short-term lender")
        b.step([Indicate(spec[2], color=WHITE)], t=0.7, cue="refuses to roll over")
        b.step([prices.animate.set_opacity(1)], t=0.8, cue="It disciplines through prices")

        # ---- 4. the watchers have their own incentives
        analyst = actor("chart-line", "an analyst", 2.0, MUTED)
        want = actor("building-bank", "whose bank wants\nthe firm as a client", 2.0, MUTED)
        push = g1_flow(want, analyst, "pushes the shares", BROKEN)
        pair = VGroup(analyst, want).arrange(RIGHT, buff=3.2)
        big = text("28 of 30", 96, BROKEN)
        dow = text("Dow Jones firms, 2001: non-audit fees\nwere more than half of what they paid\ntheir accounting firms",
                   LABEL, WHITE, line_spacing=0.85)
        audit = Rectangle(width=2.4, height=0.8, color=OUT, fill_color=OUT, fill_opacity=0.9, stroke_width=0)
        nonaudit = Rectangle(width=3.2, height=0.8, color=BROKEN, fill_color=BROKEN, fill_opacity=0.9, stroke_width=0)
        fees = VGroup(audit, nonaudit).arrange(RIGHT, buff=0)
        fees_cap = VGroup(text("auditing", LABEL, OUT).next_to(audit, DOWN, buff=0.15),
                          text("consulting", LABEL, BROKEN).next_to(nonaudit, DOWN, buff=0.15))
        auditor = actor("calculator", "the auditors", 1.8, MUTED)
        left4 = VGroup(pair, push)
        right4 = VGroup(auditor, VGroup(fees, fees_cap), big, dow).arrange(DOWN, buff=0.35)
        fourth = st.place("full", VGroup(left4, right4).arrange(RIGHT, buff=1.4))
        b.step(fourth + g1_draw(analyst, want, auditor) + [FadeIn(fees), FadeIn(fees_cap)], t=1.3,
               cue="the watchers have their own incentives")
        b.step([GrowArrow(push.arrow), FadeIn(push.cap), FadeToColor(analyst, BROKEN)], t=0.8, cue="Analysts may push the shares")
        b.step([Indicate(nonaudit, color=FOCUS), FadeToColor(auditor, BROKEN)], t=0.8, cue="Auditors may be paid more")
        b.step([Indicate(fees_cap[1], color=FOCUS)], t=0.8, cue="for consulting than for auditing")
        b.step([Indicate(fees, color=FOCUS)], t=0.8, cue="non-audit fees made up more than half")
        b.step([FadeIn(big, scale=1.3)], t=0.8, cue="twenty-eight of the thirty companies")
        b.step([FadeIn(dow, shift=UP * 0.2)], t=0.8, cue="Dow Jones Industrial Average")

        # ---- 5. competition in the product market
        weak = actor("building-factory-2", "a weak firm", 2.2, MUTED)
        rival = actor("building-factory-2", "a rival", 2.2, KEEP)
        rule = actor("ruler", "a yardstick", 1.4, FOCUS)
        out = icon("x", 1.2, BROKEN)
        q = text("“will never substitute for a proper governance structure”", BODY, FOCUS)
        row5 = VGroup(weak, rule, rival).arrange(RIGHT, buff=2.4)
        fifth = st.place("full", VGroup(row5, q).arrange(DOWN, buff=0.8))
        out.next_to(weak.pic, UR, buff=-0.3)
        b.step(fifth + g1_draw(weak, rival), t=1.2, cue="Finally, competition in the product market")
        b.step(g1_draw(rule), t=0.8, cue="a rival's performance is a yardstick")
        b.step([Create(out), FadeToColor(weak, BROKEN)], t=0.8, cue="a weak firm risks bankruptcy")
        b.step([FadeIn(q, shift=UP * 0.2)], t=0.8, cue="will never substitute")
        b.run()


class BeatTwoAgencyProblems(Scene):
    """Dispersed owners against one manager; a controller against the minority; Brazil.
    Five pictures, 138 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatTwoAgencyProblems")

        # ---- 1. the two shapes
        mgr_l = actor("tie", "the manager", 1.8, MUTED)
        crowd_l = g1_crowd(rows=3, cols=8, colour=MUTED, radius=0.09, buff=0.25)
        cap_l = text("many small shareholders", LABEL, MUTED).next_to(crowd_l, DOWN, buff=0.2)
        left = VGroup(mgr_l, VGroup(crowd_l, cap_l)).arrange(DOWN, buff=1.3)
        tag_l = text("the firm Berle and Means described", LABEL, GREY_A).next_to(left, UP, buff=0.3)
        fight_l = DoubleArrow(mgr_l.pic.get_bottom(), crowd_l.get_top(), buff=0.15, color=BROKEN, stroke_width=8)
        mgr_r = actor("tie", "the manager", 1.8, MUTED)
        ctrl = actor("crown", "a controlling\nshareholder", 1.8, MUTED)
        crowd_r = g1_crowd(rows=2, cols=4, colour=MUTED, radius=0.09, buff=0.25)
        cap_r = text("minority\nshareholders", LABEL, MUTED, line_spacing=0.8).next_to(crowd_r, DOWN, buff=0.2)
        low = VGroup(ctrl, VGroup(crowd_r, cap_r)).arrange(RIGHT, buff=2.2, aligned_edge=UP)
        right = VGroup(mgr_r, low).arrange(DOWN, buff=1.3)
        tag_r = text("typical of continental Europe", LABEL, GREY_A).next_to(right, UP, buff=0.3)
        watch = g1_flow(ctrl, mgr_r, "monitors", OUT, side=LEFT)
        fight_r = DoubleArrow(ctrl.pic.get_right(), crowd_r.get_left(), buff=0.15, color=BROKEN, stroke_width=8)
        who = text("who monitors the controller?", BODY, FOCUS).next_to(right, DOWN, buff=0.4)
        a_l = VGroup(tag_l, left, fight_l)
        a_r = VGroup(tag_r, right, watch, fight_r, who)
        first = st.place("full", VGroup(a_l, a_r).arrange(RIGHT, buff=1.4, aligned_edge=UP))
        for m in (fight_l, fight_r, watch, who):
            m.set_opacity(0)
        pair = VGroup(mgr_l, mgr_r)

        def show(*ms):
            return [m.animate.set_opacity(1) for m in ms]

        b.step(first + [FadeIn(tag_l), FadeIn(tag_r)] + g1_draw(mgr_l, mgr_r, ctrl) +
               [FadeIn(crowd_l), FadeIn(cap_l), FadeIn(crowd_r), FadeIn(cap_r)], t=1.4)
        b.step([Indicate(crowd_l, color=FOCUS)], t=0.7, cue="dispersed shareholders")
        b.step([Indicate(mgr_l, color=FOCUS)], t=0.7, cue="a powerful manager")
        b.step([Indicate(pair, color=FOCUS)], t=0.7, cue="only one of two shapes")
        b.step([Indicate(tag_l, color=FOCUS)], t=0.7, cue="the firm Berle and Means described")
        b.step([FadeToColor(mgr_l, INS), FadeToColor(crowd_l, OUT), FadeToColor(cap_l, OUT)], t=0.7,
               cue="Many small shareholders, one manager")
        b.step([Indicate(tag_l, color=FOCUS)], t=0.7, cue="Frequent, he says, in Anglo-Saxon countries")
        b.step(show(fight_l), t=0.7, cue="The conflict runs between the manager")
        b.step([Indicate(crowd_l, color=FOCUS)], t=0.7, cue="and the shareholders as a group")
        b.step([FadeToColor(mgr_r, INS), FadeToColor(ctrl, OUT)], t=0.7, cue="On the right, the shape typical")
        b.step([Indicate(tag_r, color=FOCUS)], t=0.7, cue="of continental Europe")
        b.step([Indicate(ctrl.pic, color=FOCUS)], t=0.7, cue="a family, a holding company")
        b.step([Indicate(ctrl.cap, color=FOCUS)], t=0.7, cue="sometimes the state")
        b.step([Indicate(ctrl.pic, color=FOCUS)], t=0.7, cue="with a block of votes")
        b.step([FadeToColor(crowd_r, OUT), FadeToColor(cap_r, OUT)], t=0.7, cue="minority shareholders around it")
        b.step(show(fight_r), t=0.7, cue="Now the conflict runs between the controller")
        b.step(show(watch), t=0.7, cue="The controller can monitor the manager")
        b.step([Indicate(watch.arrow, color=FOCUS), Indicate(mgr_r, color=FOCUS)], t=1.5, cue="perfectly well")
        b.step(show(who), t=0.7, cue="who monitors the controller")

        # ---- 2. Brazil: votes and non-voting preferred shares
        brazil = text("Brazil", NUMBER, FOCUS)
        owner = actor("crown", "the controlling\nshareholder\n(often a family)", 2.0, OUT)
        public = actor("users", "the public", 2.0, MUTED)
        voting = Rectangle(width=3.0, height=0.7, color=OUT, fill_color=OUT, fill_opacity=0.9, stroke_width=0)
        pref = Rectangle(width=3.0, height=0.7, color=MUTED, fill_color=MUTED, fill_opacity=0.5, stroke_width=0)
        cap_v = text("voting shares", LABEL, OUT).next_to(voting, UP, buff=0.15)
        cap_p = text("non-voting preferred shares", LABEL, MUTED).next_to(pref, UP, buff=0.15)
        stack = VGroup(VGroup(voting, cap_v), VGroup(pref, cap_p)).arrange(RIGHT, buff=0.0)
        row2 = VGroup(owner, stack, public).arrange(RIGHT, buff=1.0)
        l1, l2 = g1_flow(owner, voting, colour=OUT), g1_flow(public, pref, colour=MUTED)
        prot = text("protection of minority shareholders: the Brazilian version of the problem", BODY, FOCUS)
        second = st.place("full", VGroup(brazil, VGroup(row2, l1, l2), prot).arrange(DOWN, buff=0.7))
        for m in (l1, l2):
            m.set_opacity(0)
        b.step(second + [FadeIn(brazil)] + g1_draw(owner, public) + [FadeIn(stack)], t=1.3,
               cue="Brazil sits firmly on the right")
        b.step([FadeToColor(owner, OUT)], t=0.7, cue="Most listed Brazilian firms have")
        b.step([Indicate(owner.pic, color=FOCUS)], t=0.7, cue="a controlling shareholder")
        b.step([Indicate(owner.cap, color=FOCUS)], t=0.7, cue="often a family")
        b.step(show(l1) + [Indicate(voting, color=FOCUS)], t=0.7, cue="holding control through voting shares")
        b.step(show(l2) + [FadeToColor(public, WHITE), Indicate(pref, color=FOCUS)], t=0.7,
               cue="the public holds non-voting preferred shares")
        b.step([Write(prot)], t=1.2, cue="The protection of minority shareholders")
        b.step([Circumscribe(prot, color=FOCUS)], t=0.7, cue="household terms of the field")

        # ---- 3. concentration is not simply a defect
        french = g1_crowd(rows=3, cols=10, colour=MUTED, radius=0.14, buff=0.3)
        french_cap = text("750 French listed firms", LABEL, GREY_A).next_to(french, UP, buff=0.3)
        fam = actor("home", "two-thirds:\nsignificant\nfamily ownership", 1.6, KEEP)
        perf = actor("trending-up", "family ownership\nwent with better\nperformance", 1.6, KEEP)
        left3 = VGroup(french_cap, french, VGroup(fam, perf).arrange(RIGHT, buff=0.6)).arrange(DOWN, buff=0.4)
        weak = actor("shield-off", "lower investor\nprotection", 1.8, BROKEN)
        conc = actor("crown", "ownership\nconcentration", 1.8, OUT)
        pair3 = VGroup(weak, conc).arrange(RIGHT, buff=2.2)
        bur = g1_flow(weak, conc, "is called for", FOCUS)
        eyes = text("a large owner has the\nincentive to watch", BODY, FOCUS, line_spacing=0.8)
        right3 = VGroup(VGroup(pair3, bur), eyes).arrange(DOWN, buff=0.8)
        third = st.place("full", VGroup(left3, right3).arrange(RIGHT, buff=1.2))
        b.step(third + [FadeIn(french_cap), FadeIn(french)] + g1_draw(weak, conc), t=1.3,
               cue="Concentrated ownership is not simply a defect")
        b.step([Indicate(french_cap, color=FOCUS)], t=0.7, cue="Tirole cites a study")
        b.step([LaggedStart(*[FadeToColor(d, KEEP) for d in french[:20]], lag_ratio=0.05)], t=1.2,
               cue="two-thirds had significant family ownership")
        b.step(g1_draw(fam), t=0.7, cue="family ownership")
        b.step(g1_draw(perf), t=0.7, cue="went with better performance")
        b.step([FadeIn(eyes, shift=UP * 0.2)], t=0.7, cue="A large owner has the incentive to watch")
        b.step([Indicate(french, color=FOCUS)], t=0.7, cue="that dispersed shareholders lack")
        b.step([Indicate(pair3, color=FOCUS)], t=0.7, cue="Burkart and coauthors")
        b.step([Indicate(eyes, color=WHITE)], t=0.7, cue="put the logic in one line")
        b.step([FadeToColor(weak, BROKEN), GrowArrow(bur.arrow), FadeIn(bur.cap)], t=0.7,
               cue="with lower investor protection")
        b.step([Indicate(conc, color=FOCUS)], t=0.7, cue="ownership concentration is called for")
        b.step([Indicate(weak.cap, color=FOCUS)], t=0.7, cue="When the law protects outsiders badly")
        b.step([Indicate(conc.cap, color=FOCUS)], t=0.7, cue="the outsiders protect themselves")
        b.step([Indicate(eyes, color=FOCUS)], t=0.7, cue="by not being outsiders")

        # ---- 4. Brazil's institutional answers
        novo = actor("scale", "Novo Mercado:\none share, one vote", 1.8, KEEP)
        eq_bar = VGroup(*[Rectangle(width=0.6, height=0.7, color=OUT, fill_color=OUT, fill_opacity=0.9,
                                    stroke_width=2) for _ in range(5)]).arrange(RIGHT, buff=0.05)
        eq_cap = text("control cannot be held\nwith a small slice\nof the capital", LABEL, GREY_A, line_spacing=0.8)
        a_novo = VGroup(novo, eq_bar, eq_cap).arrange(DOWN, buff=0.4)
        firm4 = actor("building-factory-2", "a large\nBrazilian firm", 1.8, WHITE)
        ny = actor("building-skyscraper", "New York:\nAmerican\ndepositary receipts", 1.8, MUTED)
        shield = actor("shield-check", "strong investor\nprotection", 1.5, KEEP)
        pair4 = VGroup(ny, firm4).arrange(RIGHT, buff=2.4)
        imp = g1_flow(ny, firm4, "imports protection", KEEP)
        lower = text("lower agency costs,\neasier financing", BODY, FOCUS, line_spacing=0.8)
        b4 = VGroup(VGroup(pair4, imp), shield, lower).arrange(DOWN, buff=0.5)
        fourth = st.place("full", VGroup(a_novo, b4).arrange(RIGHT, buff=1.4))
        b.step(fourth + g1_draw(novo, firm4, ny) + [FadeIn(eq_bar)], t=1.3, cue="Brazil's institutional answers")
        b.step([Indicate(novo.pic, color=FOCUS)], t=0.7, cue="The Novo Mercado listing segment")
        b.step([Indicate(novo.cap, color=FOCUS)], t=0.7, cue="created at the start of the two thousands")
        b.step([Indicate(eq_bar, color=FOCUS)], t=0.7, cue="a single class of voting shares")
        b.step([FadeIn(eq_cap, shift=UP * 0.2)], t=0.7, cue="so control cannot be held")
        b.step([Indicate(eq_bar, color=WHITE)], t=0.7, cue="with a small slice")
        b.step([FadeToColor(ny, WHITE)], t=0.7, cue="American depositary receipts in New York")
        b.step(g1_draw(shield), t=0.7, cue="Countries with strong investor protection")
        b.step([Indicate(shield, color=FOCUS)], t=0.7, cue="ability to squander investor money")
        b.step([FadeIn(lower, shift=UP * 0.2)], t=0.7, cue="lower agency costs")
        b.step([GrowArrow(imp.arrow), FadeIn(imp.cap)], t=0.7, cue="import that protection")

        # ---- 5. the word to keep
        word = text("agency cost", 96, FOCUS)
        hers = actor("woman", "our founder: hers\nis too large", 2.2, INS)
        up = Arrow(DOWN * 0.8, UP * 0.8, color=BROKEN, buff=0, stroke_width=12)
        fifth = st.place("full", VGroup(word, VGroup(hers, up).arrange(RIGHT, buff=0.6)).arrange(DOWN, buff=0.8))
        b.step(fifth + [Write(word)], t=1.2, cue="Keep the word")
        b.step(g1_draw(hers) + [GrowArrow(up)], t=0.7, cue="our founder's whole problem")
        b.run()
