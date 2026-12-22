"""Topic 1, group 3: the cycle facts, the map of the course, and Act IV (the first model).

Walk:    layoutcheck . --file scenes_g3.py --scene BeatTiming
Render:  python -m manim render -ql --media_dir media --disable_caching scenes_g3.py BeatTiming
"""
from scenes_common import *

# ---- scenes ----


from video_explainer.manim_kit import cue_times

G3_DIM = GREY_C          # on screen but not yet named: dimmer than MUTED, lit when the voice gets there


def g3_panel(n, body):
    """One numbered item of a list that is drawn, not written: the numeral over its drawing."""
    num = text(str(n), 40, MUTED)
    panel = VGroup(num, body).arrange(DOWN, buff=0.2)
    panel.num, panel.body = num, body
    return panel


def g3_follow(scene, dot, path, knots):
    """Keep `dot` on `path` at the proportion the knots give for the beat's clock.

    knots: [(seconds, proportion)], seconds taken from cue_times, never typed in. For a thing
    that travels with the narration through a whole picture (the economy along its cycle)
    instead of hopping between steps. Time-based, so the kit counts the picture as alive:
    use it only for something that really moves in the story.
    """
    ts, ps = zip(*knots)
    dot.add_updater(lambda m, dt: m.move_to(path.point_from_proportion(
        float(np.interp(scene.renderer.time, ts, ps)))))
    return dot.move_to(path.point_from_proportion(ps[0]))


class BeatTiming(Scene):
    """Financing moves with the business cycle: six facts drawn under the cycle. 3 pictures, 85.8 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatTiming")

        # ---- 1. the cycle, and what firms do in each phase
        wave = FunctionGraph(lambda x: 0.5 * np.cos((x + 4) * TAU / 8), x_range=[-6, 6, 0.05],
                             color=WHITE, stroke_width=6)
        trend = DashedLine(LEFT * 6, RIGHT * 6, color=MUTED, stroke_width=2)
        phases = VGroup(text("boom", LABEL, GREY_A).next_to([-4, 0.5, 0], UP, buff=0.3),
                        text("recession", LABEL, GREY_A).next_to([0, -0.5, 0], DOWN, buff=0.3),
                        text("boom", LABEL, GREY_A).next_to([4, 0.5, 0], UP, buff=0.3))
        cycle = VGroup(trend, wave, phases)

        # one: bonds in booms, banks in recessions
        firm = icon("building-factory-2", 1.15, WHITE)
        bond = actor("certificate", "bonds,\nin booms", 0.95, WHITE)
        bank = actor("building-bank", "banks,\nin recessions", 0.95, WHITE)
        VGroup(bond, bank).arrange(RIGHT, buff=0.35, aligned_edge=UP).next_to(firm, DOWN, buff=0.6)
        to_bond, to_bank = flow(firm, bond, colour=GREY_A), flow(firm, bank, colour=GREY_A)
        one = g3_panel(1, VGroup(firm, bond, bank, to_bond, to_bank))
        # two: the strong lend to the weak, and issue commercial paper
        strong = actor("building-skyscraper", "strong", 1.25, WHITE)
        weak = actor("building-store", "weaker", 0.95, WHITE)
        VGroup(strong, weak).arrange(RIGHT, buff=1.7, aligned_edge=DOWN)
        credit = flow(strong, weak, "trade credit", GREY_A)
        paper = actor("file-text", "commercial paper", 0.9, WHITE)
        paper.next_to(VGroup(strong, weak), DOWN, buff=0.35)
        two = g3_panel(2, VGroup(strong, weak, credit, paper))
        # three: the small, who depend on banks, are hit harder
        small = actor("building-store", "small and\nmedium-sized", 0.95, WHITE)
        large = actor("building-skyscraper", "large", 1.25, WHITE)
        VGroup(small, large).arrange(RIGHT, buff=1.2, aligned_edge=UP)
        needs = icon("building-bank", 0.75, OUT).next_to(small.pic, UP, buff=0.4)
        tie = Line(needs.get_bottom(), small.pic.get_top(), color=OUT, stroke_width=4)
        hit = VGroup(Arrow(UP * 0.48, DOWN * 0.48, buff=0, color=BROKEN, stroke_width=7)
                     .next_to(small.pic, RIGHT, buff=0.12, aligned_edge=UP),
                     Arrow(UP * 0.22, DOWN * 0.22, buff=0, color=BROKEN, stroke_width=7)
                     .next_to(large.pic, RIGHT, buff=0.12, aligned_edge=UP))
        three = g3_panel(3, VGroup(small, large, needs, tie, hit))
        row_a = VGroup(one, two, three).arrange(RIGHT, buff=0.55, aligned_edge=UP)

        # four: more share issues in upswings
        up = icon("trending-up", 1.3, WHITE)
        issues = VGroup(*[icon("certificate", 0.85, FOCUS) for _ in range(3)]).arrange(RIGHT, buff=0.1)
        four_cap = text("share issues,\nin upswings", LABEL, WHITE, line_spacing=0.8)
        four = g3_panel(4, VGroup(up, issues, four_cap).arrange(DOWN, buff=0.25))
        # five: the price drop on a share issue is smaller in expansions
        def drop(depth, colour):
            return VMobject(color=colour, stroke_width=6).set_points_as_corners(
                [LEFT * 0.9 + UP * 0.6, UP * 0.6, UP * (0.6 - depth), RIGHT * 0.9 + UP * (0.6 - depth)])
        deep, shallow = drop(1.2, BROKEN), drop(0.45, FOCUS)
        VGroup(deep, shallow).arrange(RIGHT, buff=0.7, aligned_edge=UP)
        deep_cap = text("\u22123.1%", BODY, BROKEN).next_to(deep, DOWN, buff=0.2)
        shallow_cap = text("smaller in\nexpansions", LABEL, FOCUS, line_spacing=0.8) \
            .next_to(shallow, DOWN, buff=0.2)
        five_head = text("price on a share issue", LABEL, WHITE) \
            .next_to(VGroup(deep, shallow), UP, buff=0.25)
        five = g3_panel(5, VGroup(five_head, deep, shallow, deep_cap, shallow_cap))
        # six: issue after the price has risen, buy back after it has fallen
        rise = VMobject(color=WHITE, stroke_width=6).set_points_as_corners(
            [ORIGIN, RIGHT * 0.5 + UP * 0.5, RIGHT * 0.8 + UP * 0.3, RIGHT * 1.5 + UP * 1.2])
        fall = VMobject(color=WHITE, stroke_width=6).set_points_as_corners(
            [RIGHT * 1.5 + UP * 1.2, RIGHT * 2.0 + UP * 0.7, RIGHT * 2.3 + UP * 0.9, RIGHT * 3.0])
        sell = text("issue", LABEL, FOCUS).next_to(rise.get_end(), UP, buff=0.15)
        buy = text("buy back", LABEL, FOCUS).next_to(fall.get_end(), DOWN, buff=0.15)
        six_head = text("its own share price", LABEL, WHITE).next_to(sell, UP, buff=0.2)
        name = text("equity market timing", BODY, FOCUS) \
            .next_to(VGroup(rise, fall, buy), DOWN, buff=0.25)
        six = g3_panel(6, VGroup(six_head, rise, fall, sell, buy, name))
        row_b = VGroup(four, five, six).arrange(RIGHT, buff=0.9, aligned_edge=UP)

        rows = VGroup(row_a, row_b)
        row_b.move_to(row_a, aligned_edge=UP)
        first = st.place("full", VGroup(cycle, rows).arrange(DOWN, buff=0.4))
        # the economy's place on the cycle follows the voice: boom, recession, upswing, boom
        turns = cue_times("BeatTiming", ["booms turn to banks", "Two: firms", "Four: equity",
                                         "Five: the negative", "Six: firms"])
        here = g3_follow(self, Dot(radius=0.16, color=FOCUS), wave,
                         list(zip([0.0] + turns, [1 / 6, 1 / 6, 0.45, 0.55, 0.7, 5 / 6])))

        def live(k, old=None):
            return [FadeToColor(k.num, FOCUS)] + ([FadeToColor(old.num, MUTED)] if old else [])

        b.step(first + [Create(wave), FadeIn(trend)], t=1.4)
        b.step([FadeIn(phases, lag_ratio=0.3)], t=0.8, cue="best documented")
        b.step(st.show("title", title("Financing moves with the business cycle"))
               + st.add_to("full", here, GrowFromCenter), t=0.7, cue="financing moves with")
        b.step([FadeIn(one.num), FadeIn(two.num), FadeIn(three.num)], t=0.6, cue="Six items")
        b.step(live(one) + [Create(firm)], t=0.8, cue="One: bank finance")
        b.step([GrowArrow(to_bond.arrow), Create(bond.pic), FadeIn(bond.cap)], t=0.9,
               cue="issue bonds in booms")
        b.step([GrowArrow(to_bank.arrow), Create(bank.pic), FadeIn(bank.cap)], t=0.9,
               cue="turn to banks")
        b.step(live(two, one) + [Create(strong.pic), FadeIn(strong.cap)], t=0.8,
               cue="Two: firms with strong")
        b.step([GrowArrow(credit.arrow), FadeIn(credit.cap), Create(weak.pic), FadeIn(weak.cap)],
               t=1.0, cue="extend more trade credit")
        b.step([Create(paper.pic), FadeIn(paper.cap)], t=0.8, cue="issue more commercial paper")
        b.step(live(three, two) + [Create(small.pic), FadeIn(small.cap), Create(large.pic),
                                   FadeIn(large.cap)], t=1.0, cue="Three: small")
        b.step([Create(needs), Create(tie)], t=0.7, cue="depend on banks")
        b.step([GrowArrow(hit[0]), GrowArrow(hit[1])], t=0.8, cue="hit harder by downturns")

        # ---- 1b. the same cycle, items four to six
        b.step([FadeOut(row_a), FadeIn(four.num.set_color(FOCUS)), FadeIn(five.num),
                FadeIn(six.num), Create(up)], t=1.0, cue="Four: equity issues")
        b.step([Create(issues, lag_ratio=0.3), FadeIn(four_cap)], t=1.0, cue="frequent in upswings")
        b.step(live(five, four) + [FadeIn(five_head), Create(deep)], t=0.9,
               cue="Five: the negative")
        b.step([FadeIn(deep_cap, shift=DOWN * 0.2)], t=0.6, cue="minus three per cent")
        b.step([Create(shallow), FadeIn(shallow_cap)], t=1.0, cue="is smaller in expansions")
        b.step(live(six, five) + [FadeIn(six_head), Create(rise)], t=1.2,
               cue="Six: firms issue shares")
        b.step([FadeIn(sell, shift=UP * 0.2)], t=0.6, cue="price has risen")
        b.step([Create(fall)], t=0.8, cue="buy them back")
        b.step([FadeIn(buy, shift=DOWN * 0.2)], t=0.6, cue="it has fallen")
        b.step([FadeIn(name, scale=1.2)], t=0.7, cue="equity market timing")
        b.step([Indicate(sell, color=FOCUS, scale_factor=1.5)], t=0.8, cue="Firms issue when shares")
        b.step([Indicate(buy, color=FOCUS, scale_factor=1.5)], t=0.8, cue="back when they are")

        # ---- 2. the candidate explanations, none of them chosen
        whys = [actor("building-factory-2", "investment is more\nproductive in booms", 2.4, G3_DIM),
                actor("eye-question", "adverse selection\nis milder", 2.4, G3_DIM),
                actor("bubble", "bubbles", 2.4, G3_DIM),
                actor("mood-crazy-happy", "irrational\nmarkets", 2.4, G3_DIM)]
        second = st.place("full", VGroup(*whys).arrange(RIGHT, buff=0.8, aligned_edge=UP))

        b.step(second + st.show("title", title("Why? Tirole lists four candidates"))
               + [Create(VGroup(*[w.pic for w in whys]), lag_ratio=0.15),
                  *[FadeIn(w.cap) for w in whys]], t=1.3,
               cue="Tirole lists the candidate explanations")
        for why, cue in zip(whys, ("investment really is", "selection is milder", "bubbles",
                                   "irrational markets")):
            b.step([FadeToColor(why, WHITE)], t=0.7, cue=cue)

        # ---- 3. they time it; and items two and three are where the macro story starts
        same = actor("chart-pie", "if financing\nwere irrelevant", 2.2, G3_DIM)
        idle = actor("clock-off", "no reason\nto time it", 2.2, G3_DIM)
        VGroup(same, idle).arrange(RIGHT, buff=1.9, aligned_edge=UP)
        then = flow(same, idle, colour=WHITE)
        timed = actor("clock", "they time it\nconstantly", 2.2, FOCUS).move_to(idle, aligned_edge=UP)
        no = icon("x", 1.9, BROKEN).move_to(same.pic)
        tags = [text("2", 48, MUTED), text("3", 48, MUTED)]
        lender, taker = icon("building-skyscraper", 1.7, G3_DIM), icon("building-store", 1.3, G3_DIM)
        VGroup(lender, taker).arrange(RIGHT, buff=1.5, aligned_edge=DOWN)
        lend = flow(lender, taker, colour=WHITE)
        victim = icon("building-store", 1.3, G3_DIM)
        fell = Arrow(UP * 0.65, DOWN * 0.65, buff=0, color=BROKEN, stroke_width=8) \
            .next_to(victim, RIGHT, buff=0.12)
        seed = icon("seedling", 1.7, G3_DIM)
        macro = actor("presentation", "the macroeconomics of\nthe last two classes", 1.7, G3_DIM)
        macro.cap.set_color(KEEP)
        seeds = VGroup(VGroup(tags[0], VGroup(lender, taker, lend)).arrange(RIGHT, buff=0.3),
                       VGroup(tags[1], VGroup(victim, fell)).arrange(RIGHT, buff=0.3),
                       seed, macro).arrange(RIGHT, buff=0.8)
        third = st.place("full", VGroup(VGroup(same, idle, then, timed, no), seeds)
                         .arrange(DOWN, buff=0.5))
        grow = flow(seed, macro, colour=KEEP).arrow

        b.step(third + st.clear("title")
               + [Create(VGroup(same.pic, idle.pic, lender, taker, victim, seed, macro.pic),
                         lag_ratio=0.1)], t=1.2, cue="For today, one observation")
        b.step([FadeIn(same.cap.set_color(WHITE)), FadeToColor(same.pic, WHITE)], t=0.6,
               cue="If financing were irrelevant")
        b.step([GrowArrow(then.arrow), FadeIn(idle.cap.set_color(WHITE)),
                FadeToColor(idle.pic, WHITE)], t=0.8, cue="firms would have")
        b.step([Transform(idle, timed), Create(no)], t=0.9, cue="They time it")
        b.step([FadeIn(tags[0]), FadeIn(tags[1]), FadeToColor(VGroup(lender, taker, victim), WHITE)],
               t=0.8, cue="And items two")
        b.step([FadeToColor(tags[0], FOCUS), GrowArrow(lend.arrow)], t=0.7,
               cue="strong lending to the")
        b.step([FadeToColor(tags[1], FOCUS), GrowArrow(fell)], t=0.7, cue="the small hit")
        b.step([FadeToColor(seed, KEEP)], t=0.8, cue="seeds of the macroeconomic")
        b.step(st.add_to("full", grow, GrowArrow) + [FadeToColor(macro.pic, KEEP), FadeIn(macro.cap)],
               t=0.9, cue="the last two classes")
        b.run()


class BeatFactsToClasses(Scene):
    """Each fact wired to the classes that explain it, then Tirole's six words. 2 pictures, 73.7 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatFactsToClasses")

        def pics(*names):
            return VGroup(*[icon(n, 0.95, G3_DIM) for n in names]).arrange(RIGHT, buff=0.22)

        def fact(drawing, words):
            f = VGroup(drawing, text(words, LABEL, G3_DIM, line_spacing=0.8)).arrange(DOWN, buff=0.2)
            f.pic, f.cap = f
            return f

        def mark(mob, way, colour):
            """A short arrow beside a drawing: the price falls, the price rises."""
            return Arrow(-way * 0.4, way * 0.4, buff=0, color=colour, stroke_width=7,
                         max_tip_length_to_length_ratio=0.35).next_to(mob, RIGHT, buff=0.06)

        # ---- 1. the five facts, the course under them, and the idea that joins each to its classes
        earn = pics("pig-money", "building-bank")
        few = icon("certificate", 0.75, G3_DIM).next_to(earn, RIGHT, buff=0.22)
        few_no = icon("x", 0.75, BROKEN).move_to(few)
        news = pics("certificate", "building-bank").arrange(RIGHT, buff=0.5)
        down, rose = mark(news[0], DOWN, BROKEN), mark(news[1], UP, KEEP)
        swing = pics("wave-sine", "building-store").arrange(RIGHT, buff=0.3)
        worst = mark(swing[1], DOWN, BROKEN)
        facts = [fact(VGroup(earn, few, few_no), "retained earnings,\nbank loans"),
                 fact(pics("cash", "building-warehouse"), "safe cash flow,\nresaleable assets"),
                 fact(VGroup(news, down, rose), "share issue,\nbank loan"),
                 fact(pics("building-bank", "chart-line"), "banks here,\nmarkets there"),
                 fact(VGroup(swing, worst), "the cycle; the\nsmall hit hardest")]
        facts_row = VGroup(*facts).arrange(RIGHT, buff=0.45, aligned_edge=UP)
        course = VGroup(*[VGroup(Circle(radius=0.37, color=G3_DIM, stroke_width=3),
                                 text(str(n), LABEL, G3_DIM)) for n in range(1, 17)]) \
            .arrange(RIGHT, buff=0.07)
        board = VGroup(facts_row, course).arrange(DOWN, buff=2.35)
        level = (facts_row.get_bottom()[1] + course.get_top()[1]) / 2 + 0.25

        def idea(i, words, classes):
            """The explaining idea under fact i, with an arrow to each class that teaches it."""
            lab = text(words, BODY, FOCUS)
            aim = VGroup(*[course[c - 1] for c in classes])
            x = np.clip((facts[i].get_x() + aim.get_x()) / 2, lab.width / 2 - 6.4, 6.4 - lab.width / 2)
            lab.move_to([x, level, 0])
            stub = Line(facts[i].get_bottom() + DOWN * 0.12, lab.get_top() + UP * 0.12,
                        color=FOCUS, stroke_width=4)
            fans = VGroup(*[Arrow(lab.get_bottom(), t.get_top(), buff=0.1, color=FOCUS,
                                  stroke_width=4, max_tip_length_to_length_ratio=0.12)
                            for t in aim])
            g = VGroup(lab, stub, fans)
            g.lab, g.stub, g.fans, g.aim = lab, stub, fans, aim
            return g

        ideas = [idea(0, "agency costs and borrowing capacity", (6, 7, 8)),
                 idea(1, "collateral and pledgeable income", (7,)),
                 idea(2, "asymmetric information", (11, 12)),
                 idea(2, "monitoring by banks and large investors", (13,)),
                 idea(3, "active versus speculative monitoring", (13,)),
                 idea(4, "liquidity", (9, 10)),
                 idea(4, "the macroeconomic implications", (15, 16))]

        # Tirole's six words take the place of the facts
        words = [actor("eye", "information", 1.15, G3_DIM), actor("carrot", "incentives", 1.15, G3_DIM),
                 actor("coins", "capital", 1.15, G3_DIM), actor("droplet", "liquidity", 1.15, G3_DIM),
                 actor("building-warehouse", "the value of\ncollateral", 1.15, G3_DIM),
                 actor("binoculars", "external\nmonitoring", 1.15, G3_DIM)]
        broad = VGroup(*words[:2]).arrange(RIGHT, buff=0.6, aligned_edge=UP)
        narrow = VGroup(*words[2:]).arrange(RIGHT, buff=0.6, aligned_edge=UP)
        VGroup(broad, narrow).arrange(RIGHT, buff=1.3, aligned_edge=UP)
        heads = VGroup(text("in general", LABEL, GREY_A).next_to(broad, UP, buff=0.2),
                       text("more specifically", LABEL, GREY_A).next_to(narrow, UP, buff=0.2))
        words_row = VGroup(broad, narrow, heads).move_to(facts_row, aligned_edge=UP)
        her = VGroup(icon("woman", 1.35, INS), text("the founder", BODY, INS)).arrange(RIGHT, buff=0.2)
        her.move_to([0, (words_row.get_bottom()[1] + course.get_top()[1]) / 2, 0])
        sums = icon("calculator", 1.2, FOCUS).next_to(her, RIGHT, buff=0.5)
        roots = VGroup(*[Arrow(her[0].get_top(), w.cap.get_bottom(), buff=0.12, color=INS,
                               stroke_width=4, max_tip_length_to_length_ratio=0.08)
                         for w in words])
        first = st.place("full", VGroup(board, *ideas, words_row, her, sums, roots))

        def light(i):
            return [FadeToColor(facts[i].cap, WHITE), FadeToColor(facts[i].pic[0], WHITE)]

        def name(g):
            return [FadeIn(g.lab, shift=DOWN * 0.15), Create(g.stub)]

        def teach(g):
            return [GrowArrow(a) for a in g.fans] + [FadeToColor(g.aim, FOCUS)]

        def retire(g):
            return [FadeOut(g), FadeToColor(g.aim, WHITE)]

        b.step(first + [Create(VGroup(*[f.pic[0] for f in facts], few), lag_ratio=0.1),
                        *[FadeIn(f.cap) for f in facts]], t=1.6)
        b.step(st.show("title", title("Each fact, and the classes that explain it")), t=0.6,
               cue="next to each")
        b.step([Create(course, lag_ratio=0.05)], t=1.4, cue="the part of this course")
        b.step(light(0), t=0.7, cue="Firms rely on")
        b.step([Create(few_no)], t=0.6, cue="rarely issue")
        b.step(name(ideas[0]), t=0.7, cue="agency costs")
        b.step(teach(ideas[0]), t=0.9, cue="Classes six")
        b.step(retire(ideas[0]) + light(1), t=0.8, cue="Leverage tracks")
        b.step(name(ideas[1]), t=0.7, cue="collateral and")
        b.step(teach(ideas[1]), t=0.8, cue="Class seven")
        b.step(retire(ideas[1]) + [FadeToColor(facts[2].cap, WHITE), FadeToColor(news[0], WHITE),
                                   GrowArrow(down)], t=0.9, cue="Share issues lower")
        b.step([FadeToColor(news[1], WHITE), GrowArrow(rose)], t=0.7, cue="bank loans")
        b.step(name(ideas[2]), t=0.7, cue="asymmetric information")
        b.step(teach(ideas[2]), t=0.8, cue="Classes eleven")
        b.step(retire(ideas[2]) + name(ideas[3]), t=0.8, cue="and monitoring by banks")
        b.step(teach(ideas[3]), t=0.7, cue="Class thirteen")
        b.step(retire(ideas[3]) + light(3), t=0.8, cue="Some countries borrow")
        b.step(name(ideas[4]), t=0.7, cue="active versus")
        b.step(teach(ideas[4]), t=0.7, cue="Class thirteen again")
        b.step(retire(ideas[4]) + [FadeToColor(facts[4].cap, WHITE), FadeToColor(swing, WHITE)],
               t=0.8, cue="Financing follows")
        b.step([GrowArrow(worst)], t=0.6, cue="small are hit hardest")
        b.step(name(ideas[5]), t=0.6, cue="liquidity")
        b.step(teach(ideas[5]), t=0.7, cue="Classes nine")
        b.step(retire(ideas[5]) + name(ideas[6]), t=0.8, cue="the macroeconomic")
        b.step(teach(ideas[6]), t=0.8, cue="Classes fifteen")

        # ---- 2. what all of it points to: two words in general, four more specifically
        taught = VGroup(*[course[c - 1] for c in (6, 7, 8, 9, 10, 11, 12, 13, 15, 16)])
        b.step(st.show("title", title("What all of this points to (Tirole, section 2.6)"))
               + retire(ideas[6]) + [FadeOut(facts_row),
                                     Create(VGroup(*[w.pic for w in words]), lag_ratio=0.1),
                                     *[FadeIn(w.cap) for w in words]], t=1.4,
               cue="Tirole closes the")
        b.step([FadeToColor(words[0], WHITE)], t=0.6, cue="of information")
        b.step([FadeToColor(words[1], WHITE), FadeIn(heads[0])], t=0.6, cue="incentives")
        for word, cue in zip(words[2:], ("capital", "liquidity", "the value of collateral",
                                         "external monitoring")):
            b.step([FadeToColor(word, WHITE)], t=0.5, cue=cue)
        b.step([FadeIn(heads[1])], t=0.5, cue="more specifically")
        b.step([FadeToColor(taught, FOCUS, lag_ratio=0.15)], t=1.4, cue="Every one of those words")
        b.step([Create(her[0]), FadeIn(her[1])], t=0.8, cue="And all of them")
        b.step([GrowArrow(r) for r in roots], t=1.0, cue="start from")
        b.step([Indicate(her, color=INS, scale_factor=1.25)], t=0.8, cue="go back to the founder")
        b.step([Create(sums)], t=0.5, cue="compute")
        b.run()
