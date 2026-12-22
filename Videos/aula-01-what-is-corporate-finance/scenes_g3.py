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
        VGroup(strong, weak).arrange(RIGHT, buff=2.1, aligned_edge=DOWN)   # room for the words on the arrow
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


# ---- Act IV helpers: the first model

def g3_stack(parts, width=1.5, k=0.02):
    """Rectangles stacked bottom to top, one per (value, colour); height = k per thousand reais.

    Returns a VGroup whose .parts[i] are the slices, so a bar can be carved into R_b and R_l.
    """
    rects = [Rectangle(width=width, height=v * k, stroke_width=3, color=WHITE, fill_color=c,
                       fill_opacity=0.85) for v, c in parts]
    g = VGroup(*rects).arrange(UP, buff=0)
    g.parts = rects
    return g


def g3_pbar(p, colour, width=3.4):
    """A probability as a bar: outline for 1, filled for p."""
    box = Rectangle(width=width, height=0.4, color=MUTED, stroke_width=3)
    fill = Rectangle(width=width * p, height=0.4, stroke_width=0, fill_color=colour,
                     fill_opacity=0.9).move_to(box.get_left(), aligned_edge=LEFT)
    g = VGroup(box, fill)
    g.box, g.fill = box, fill
    return g


def g3_cross(mob, colour=BROKEN):
    """A strike-through line over a label."""
    return Line(mob.get_left(), mob.get_right(), color=colour, stroke_width=6)


class BeatSetup(Scene):
    """The first model: who has what, the moral hazard, the timeline, the two checks. 5 pictures, 143 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatSetup")

        # ---- 1. the cast, and what R now means
        founder = actor("woman", "the founder", 2.4, G3_DIM)
        project = actor("building-factory-2", "the project", 2.6, G3_DIM)
        investors = actor("users", "investors", 2.4, G3_DIM)
        row = VGroup(founder, project, investors).arrange(RIGHT, buff=2.8, aligned_edge=DOWN)
        old = text("total revenue", BODY, MUTED)
        strike = g3_cross(old)
        new = VGroup(eq("R", 72, FOCUS), text("the income if it succeeds", BODY, FOCUS)) \
            .arrange(RIGHT, buff=0.4)
        strike.move_to(old)
        tags = VGroup(VGroup(old, strike), new).arrange(RIGHT, buff=1.4)
        put_in = [flow(founder, project, "her own money", INS, side=DOWN),
                  flow(investors, project, "their loan", OUT, side=DOWN)]
        first = st.place("full", VGroup(VGroup(row, *put_in), tags).arrange(DOWN, buff=0.9))

        b.step(first + [Create(VGroup(founder.pic, project.pic, investors.pic), lag_ratio=0.2),
                        *[FadeIn(a.cap) for a in (founder, project, investors)]], t=1.4)
        b.step(st.show("title", title("The workhorse model, Tirole 3.2")), t=0.6,
               cue="calls the workhorse")
        b.step([FadeToColor(founder, INS), GrowArrow(put_in[0].arrow), FadeIn(put_in[0].cap)], t=0.8,
               cue="fixed-investment model")
        b.step([FadeToColor(investors, OUT), GrowArrow(put_in[1].arrow), FadeIn(put_in[1].cap)], t=0.8,
               cue="credit rationing")
        b.step([Indicate(project, color=FOCUS)], t=0.7, cue="Section three")
        b.step([FadeToColor(project, WHITE)], t=0.6, cue="word on notation")
        b.step([FadeIn(old)], t=0.7, cue="no longer means total revenue")
        b.step([Create(strike), FadeIn(new, shift=UP * 0.2)], t=0.9, cue="It means")

        # ---- 2. the parameters: the project's cost, her own money, what she must borrow, R
        m = model("funding", 3.8, loop=False)
        bs = bars([100, 10, 90, 160], ["investment\nI", "her own\nA", "borrowed\nI \u2212 A",
                                       "if it\nsucceeds, R"],
                  [MUTED, INS, OUT, FOCUS], height=3.4, width=0.9, gap=1.15, size=26,
                  shown=["100", "10", "90", "160"])
        zero = text("fails: 0", LABEL, BROKEN).next_to(bs.bar[3], RIGHT, buff=0.25, aligned_edge=DOWN)
        second = st.place("full", Group(m, VGroup(bs, zero)).arrange(RIGHT, buff=0.9))

        b.step(second + [FadeIn(m), Create(bs.base)], t=1.2, cue="Here are the parameters")
        b.step([GrowFromEdge(bs.bar[0], DOWN), FadeIn(bs.value[0]), FadeIn(bs.label[0])], t=0.8,
               cue="the investment")
        b.step([GrowFromEdge(bs.bar[1], DOWN), FadeIn(bs.value[1]), FadeIn(bs.label[1]),
                Run(m, 0.0, 0.25)], t=1.0, cue="her own assets")
        b.step([GrowFromEdge(bs.bar[2], DOWN), FadeIn(bs.value[2]), FadeIn(bs.label[2]),
                Run(m, 0.25, 0.6)], t=1.2, cue="She must borrow")
        b.step([GrowFromEdge(bs.bar[3], DOWN), FadeIn(bs.value[3]), FadeIn(bs.label[3])], t=1.0,
               cue="If the project succeeds")
        b.step([FadeIn(zero), Run(m, 0.6, 1.0)], t=1.0, cue="If it fails")

        # ---- 3. the moral hazard: two branches, two probabilities
        her = actor("woman", "the founder", 2.0, G3_DIM)
        w_bar, s_bar = g3_pbar(0.8, KEEP), g3_pbar(0.4, BROKEN)
        w_p, s_p = eq("p_H = 80\\%", 42, KEEP), eq("p_L = 40\\%", 42, BROKEN)
        w_lab = text("works hard, the careful option", LABEL, WHITE)
        s_lab = text("misbehaves", LABEL, WHITE)
        gain = VGroup(icon("gift", 0.7, INS), eq("B = 20", 42, INS),
                      text("her private benefit", LABEL, INS)).arrange(RIGHT, buff=0.25)
        perks = VGroup(*[text(w, LABEL, INS) for w in ("an easier life", "a pet project",
                                                       "a friend as supplier")]).arrange(RIGHT, buff=0.5)
        works = VGroup(w_lab, VGroup(w_bar, w_p).arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        shirks = VGroup(s_lab, VGroup(s_bar, s_p).arrange(RIGHT, buff=0.3), gain, perks) \
            .arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        branches = VGroup(works, shirks).arrange(DOWN, buff=1.0, aligned_edge=LEFT)
        blind = actor("eye-off", "investors cannot\nsee her choice", 1.7, G3_DIM)
        mid = VGroup(her, branches, blind).arrange(RIGHT, buff=1.0)
        up_a = Arrow(her.pic.get_right(), works.get_left() + LEFT * 0.1, buff=0.1, color=KEEP, stroke_width=5)
        dn_a = Arrow(her.pic.get_right(), shirks.get_left() + LEFT * 0.1, buff=0.1, color=BROKEN, stroke_width=5)
        dp_seg = Line(w_bar.box.get_left() + RIGHT * 3.4 * 0.4, w_bar.box.get_left() + RIGHT * 3.4 * 0.8,
                      color=FOCUS, stroke_width=10).next_to(w_bar.box, UP, buff=0.08, aligned_edge=ORIGIN)
        dp_seg.move_to(w_bar.box.get_left() + RIGHT * 3.4 * 0.6 + UP * 0.3)
        dp = eq("\\Delta p = p_H - p_L = 0.4", 46, FOCUS)
        third = st.place("full", VGroup(VGroup(mid, up_a, dn_a, dp_seg), dp).arrange(DOWN, buff=0.7))

        b.step(third + [Create(her.pic), FadeIn(her.cap), Create(blind.pic), FadeIn(blind.cap)], t=1.2,
               cue="Now the moral hazard")
        b.step([FadeToColor(her, INS)], t=0.5, cue="she chooses how to behave")
        b.step([GrowArrow(up_a), FadeIn(w_lab)], t=0.8, cue="If she behaves")
        b.step([Create(w_bar.box), GrowFromEdge(w_bar.fill, LEFT), FadeIn(w_p)], t=1.0,
               cue="the project succeeds with probability")
        b.step([GrowArrow(dn_a), FadeIn(s_lab)], t=0.8, cue="If she misbehaves")
        b.step([Create(s_bar.box), GrowFromEdge(s_bar.fill, LEFT), FadeIn(s_p)], t=1.0,
               cue="forty per cent")
        b.step([FadeIn(gain, shift=UP * 0.2)], t=0.9, cue="private benefit")
        b.step([Indicate(gain, color=FOCUS)], t=0.7, cue="B is whatever she gains")
        b.step([FadeIn(perks[0], shift=UP * 0.15)], t=0.6, cue="an easier life")
        b.step([FadeIn(perks[1], shift=UP * 0.15)], t=0.6, cue="a pet project")
        b.step([FadeIn(perks[2], shift=UP * 0.15)], t=0.6, cue="a friend hired")
        b.step([FadeToColor(blind, OUT)], t=0.8, cue="Investors cannot")
        b.step([Create(dp_seg), FadeIn(dp, shift=UP * 0.2)], t=1.0, cue="Delta p")

        # ---- 4. the timeline and the assumptions
        steps = [actor("file-text", "loan agreement\nsigned", 1.5, G3_DIM),
                 actor("coins", "investment\nmade", 1.5, G3_DIM),
                 actor("eye-off", "she chooses,\nunseen", 1.5, G3_DIM),
                 actor("chart-pie", "outcome realised,\nmoney shared", 1.5, G3_DIM)]
        line = VGroup(*steps).arrange(RIGHT, buff=1.5, aligned_edge=UP)
        hops = [flow(steps[i], steps[i + 1], colour=MUTED) for i in range(3)]
        rules = [actor("scale", "risk-neutral", 1.1, G3_DIM), actor("clock-off", "interest\nrate zero", 1.1, G3_DIM),
                 actor("shield", "limited\nliability", 1.1, G3_DIM), actor("users", "competitive\nlenders", 1.1, G3_DIM)]
        rule_row = VGroup(*rules).arrange(RIGHT, buff=2.2, aligned_edge=UP)
        be = text("break even", LABEL, OUT)
        pie = icon("chart-pie", 0.9, FOCUS)
        why = [text("slices are\nfor incentives", LABEL, WHITE, line_spacing=0.8),
               text("all numbers in\ntoday's reais", LABEL, WHITE, line_spacing=0.8),
               None,
               text("she gets\nall the surplus", LABEL, WHITE, line_spacing=0.8)]
        for w, r in zip(why, rules):
            if w is not None:
                w.next_to(r, DOWN, buff=0.25)
        be.next_to(rules[3], UP, buff=0.2)
        pie.next_to(why[3], DOWN, buff=0.25)
        fourth = st.place("full", VGroup(VGroup(line, *hops), VGroup(rule_row, be, pie, *[w for w in why if w]))
                          .arrange(DOWN, buff=1.1))

        b.step(fourth + [Create(VGroup(*[s.pic for s in steps]), lag_ratio=0.2),
                         *[FadeIn(s.cap) for s in steps]], t=0.9, cue="The timeline")
        b.step([FadeToColor(steps[0], WHITE)], t=0.5, cue="first the loan")
        b.step([GrowArrow(hops[0].arrow), FadeToColor(steps[1], WHITE)], t=0.6, cue="Then the investment is")
        b.step([GrowArrow(hops[1].arrow), FadeToColor(steps[2], INS)], t=0.6, cue="Then she chooses")
        b.step([GrowArrow(hops[2].arrow), FadeToColor(steps[3], WHITE)], t=0.6, cue="Then the outcome")
        b.step([Create(VGroup(*[r.pic for r in rules]), lag_ratio=0.1), *[FadeIn(r.cap) for r in rules]],
               t=1.0, cue="Everyone is")
        b.step([FadeToColor(rules[1], WHITE)], t=0.5, cue="the interest rate is zero")
        b.step([FadeToColor(rules[2], WHITE)], t=0.5, cue="she has limited liability")
        b.step([FadeToColor(rules[3], OUT)], t=0.5, cue="lenders are competitive")
        b.step([FadeIn(be, shift=DOWN * 0.15)], t=0.6, cue="they accept any deal")
        b.step([Circumscribe(rule_row, color=FOCUS)], t=0.9, cue="Each assumption")
        b.step([FadeToColor(rules[0], WHITE)], t=0.6, cue="Risk neutrality removes")
        b.step([FadeIn(why[0], shift=UP * 0.15)], t=0.7, cue="so the only reason")
        b.step([FadeToColor(rules[1], FOCUS), FadeIn(why[1], shift=UP * 0.15)], t=0.7,
               cue="A zero interest rate removes")
        b.step([FadeToColor(rules[3], FOCUS), FadeIn(why[3], shift=UP * 0.15)], t=0.8,
               cue="Competition among lenders")
        b.step([Create(pie)], t=0.7, cue="financeable at all")
        b.step([Indicate(pie, color=WHITE, scale_factor=1.4)], t=0.7, cue="we are asking whether")
        b.step([Indicate(why[3], color=FOCUS)], t=0.7, cue="not how it is shared")

        # ---- 5. the two checks, in the sign of the project's value
        k = 0.07
        base = Line(LEFT * 2.6, RIGHT * 2.6, color=MUTED, stroke_width=3)
        good = Rectangle(width=1.4, height=28 * k, stroke_width=3, color=KEEP, fill_color=KEEP, fill_opacity=0.85)
        bad = Rectangle(width=1.4, height=16 * k, stroke_width=3, color=BROKEN, fill_color=BROKEN, fill_opacity=0.85)
        good.move_to(base.get_center() + LEFT * 1.3, aligned_edge=DOWN)
        bad.move_to(base.get_center() + RIGHT * 1.3, aligned_edge=UP)
        good_v, bad_v = text("+28", BODY, KEEP).next_to(good, UP, buff=0.15), text("\u221216", BODY, BROKEN).next_to(bad, DOWN, buff=0.15)
        good_l = text("she behaves", LABEL, WHITE).next_to(good_v, UP, buff=0.15)
        bad_l = text("she misbehaves", LABEL, WHITE).next_to(bad_v, DOWN, buff=0.15)
        chart = VGroup(base, good, bad, good_v, bad_v, good_l, bad_l)
        e1 = eq("p_H R - I = 128 - 100 = +28", 44, KEEP)
        e2 = eq("p_L R - I + B = 64 - 100 + 20 = -16", 44, BROKEN)
        lines = VGroup(e1, e2).arrange(DOWN, buff=1.2, aligned_edge=LEFT)
        inv = actor("users", "investors want her to behave", 1.4, OUT)
        ask = text("can they make her?", HEAD, FOCUS)
        bottom = VGroup(inv, ask).arrange(RIGHT, buff=1.0)
        fifth = st.place("full", VGroup(VGroup(chart, lines).arrange(RIGHT, buff=1.0), bottom).arrange(DOWN, buff=0.6))

        b.step(fifth + [Create(base), FadeIn(good_l), FadeIn(bad_l), Create(inv.pic), FadeIn(inv.cap)],
               t=1.0, cue="Two assumptions")
        b.step([GrowFromEdge(good, DOWN), FadeIn(good_v)], t=0.9, cue="First, the project is good")
        b.step([FadeIn(e1)], t=1.0, cue="p H times R minus I is")
        b.step([GrowFromEdge(bad, UP), FadeIn(bad_v)], t=0.9, cue="Second, it is bad")
        b.step([FadeIn(e2)], t=1.0, cue="p L times R minus I plus B")
        b.step([Indicate(good, color=FOCUS), Indicate(inv, color=OUT)], t=0.9, cue="So investors want her")
        b.step([FadeIn(ask, shift=UP * 0.2)], t=0.8, cue="The question is whether")
        b.run()


class BeatIncentive(Scene):
    """The sharing rule, the incentive constraint, the pledgeable income, the agency rent. 5 pictures, 149 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatIncentive")

        # ---- 1. the contract is a sharing rule: the success income carved into R_b and R_l
        pie = g3_stack([(50, INS), (110, OUT)], width=1.9)
        rb_l, rl_l = eq("R_b", 44, WHITE).move_to(pie.parts[0]), eq("R_l", 44, BLACK).move_to(pie.parts[1])
        her = actor("woman", "the founder", 2.2, G3_DIM)
        inv = actor("users", "the lenders", 2.2, G3_DIM)
        her.next_to(pie.parts[0], LEFT, buff=1.8)
        inv.next_to(pie.parts[1], RIGHT, buff=1.8)
        to_her = flow(pie.parts[0], her.pic, colour=INS)
        to_inv = flow(pie.parts[1], inv.pic, colour=OUT)
        total = eq("R_b + R_l = R", 48, WHITE).next_to(pie, DOWN, buff=0.4)
        fails = VGroup(Line(LEFT * 1.1, RIGHT * 1.1, color=MUTED, stroke_width=4),
                       text("fails: nothing, and she\ncannot be made to pay", LABEL, BROKEN, line_spacing=0.8)) \
            .arrange(DOWN, buff=0.15).next_to(pie, RIGHT, buff=4.6, aligned_edge=DOWN).shift(DOWN * 0.0)
        rtop = text("success: R", BODY, FOCUS).next_to(pie, UP, buff=0.25)
        first = st.place("full", VGroup(pie, rb_l, rl_l, her, inv, to_her, to_inv, total, fails, rtop))

        b.step(first + [Create(VGroup(her.pic, inv.pic), lag_ratio=0.2), FadeIn(her.cap), FadeIn(inv.cap),
                        FadeIn(pie.parts[0]), FadeIn(pie.parts[1]), FadeIn(rtop)], t=1.2)
        b.step([GrowArrow(to_her.arrow), FadeToColor(her, INS), FadeIn(rb_l)], t=0.9, cue="she gets")
        b.step([GrowArrow(to_inv.arrow), FadeToColor(inv, OUT), FadeIn(rl_l)], t=0.9, cue="the lenders get")
        b.step([FadeIn(total, shift=UP * 0.2)], t=0.9, cue="with R b plus")
        b.step([FadeIn(fails)], t=0.9, cue="If it fails")
        b.step([Indicate(fails, color=FOCUS)], t=0.8, cue="limited liability means")

        # ---- 2. the incentive constraint: her two payoffs, equal where the constraint binds
        a_bar = g3_stack([(40, INS)], width=1.5, k=0.05)
        m_bar = g3_stack([(20, INS), (20, FOCUS)], width=1.5, k=0.05)
        VGroup(a_bar, m_bar).arrange(RIGHT, buff=1.9, aligned_edge=DOWN)
        a_t = eq("p_H R_b", 34, WHITE).move_to(a_bar)
        m_t = eq("p_L R_b", 34, WHITE).move_to(m_bar.parts[0])
        b_t = eq("B", 40, BLACK).move_to(m_bar.parts[1])
        a_n, m_n = text("behaves", LABEL, WHITE).next_to(a_bar, DOWN, buff=0.2), \
            text("misbehaves", LABEL, WHITE).next_to(m_bar, DOWN, buff=0.2)
        floor = Line(a_bar.get_left() + LEFT * 0.5 + DOWN * 0.0, m_bar.get_right() + RIGHT * 0.5, color=MUTED, stroke_width=3)
        floor.align_to(a_bar, DOWN)
        top = DashedLine(a_bar.get_corner(UL) + LEFT * 0.3, m_bar.get_corner(UR) + RIGHT * 0.3, color=FOCUS)
        gap_a = DashedVMobject(Rectangle(width=1.5, height=1.0, color=FOCUS, stroke_width=5)).move_to(
            a_bar.get_top() + DOWN * 0.5)
        head = text("her incentive constraint", LABEL, GREY_A)
        l1 = eq("p_H R_b \\ge p_L R_b + B", 42, WHITE)
        l2 = eq("\\Delta p\\, R_b \\ge B", 42, WHITE)
        l3 = eq("R_b \\ge \\frac{B}{\\Delta p} = \\frac{20}{0.4} = 50", 46, FOCUS)
        eqs = VGroup(head, l1, l2, l3).arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        chart = VGroup(a_bar, m_bar, a_t, m_t, b_t, a_n, m_n, floor, top, gap_a)
        second = st.place("full", VGroup(chart, eqs).arrange(RIGHT, buff=1.4))

        b.step(second + [Create(floor), FadeIn(head), FadeIn(a_n), FadeIn(m_n)], t=1.0, cue="Line one")
        b.step([Indicate(head, color=FOCUS)], t=0.8, cue="the incentive constraint")
        b.step([Indicate(VGroup(a_n, m_n), color=WHITE)], t=0.8, cue="behaving pays at least as much")
        b.step([GrowFromEdge(a_bar.parts[0], DOWN), FadeIn(a_t)], t=0.9, cue="Behaving gives")
        b.step([GrowFromEdge(m_bar.parts[0], DOWN), FadeIn(m_t)], t=0.9, cue="Misbehaving gives")
        b.step([GrowFromEdge(m_bar.parts[1], DOWN), FadeIn(b_t)], t=0.9, cue="plus the private benefit")
        b.step([FadeIn(l1, shift=UP * 0.2), Create(top)], t=1.0, cue="So p H times")
        b.step([Indicate(l1, color=WHITE)], t=0.8, cue="must be at least p L")
        b.step([Create(gap_a), Indicate(m_bar.parts[1], color=WHITE)], t=0.9, cue="collect the R b terms")
        b.step([FadeIn(l2, shift=UP * 0.2)], t=0.9, cue="Delta p times R b")
        b.step([FadeIn(l3[0][:8], shift=UP * 0.2)], t=0.9, cue="divide by delta p")
        b.step([FadeIn(l3[0][8:])], t=1.0, cue="Twenty over")
        b.step([Circumscribe(l3, color=FOCUS)], t=0.9, cue="Stop on that line")
        b.step([Indicate(l3, color=WHITE)], t=0.8, cue="fifty thousand reais")
        b.step([Indicate(a_bar, color=INS)], t=0.8, cue="Not because she is greedy")
        b.step([Indicate(a_bar, color=INS, scale_factor=0.8)], t=0.8, cue="is any smaller")
        b.step([Indicate(m_bar, color=BROKEN, scale_factor=1.12)], t=0.9, cue="shirking pays her better")

        # ---- 3. why not a fine on failure: the floor at zero
        floor3 = Line(LEFT * 5.2, RIGHT * 5.2, color=MUTED, stroke_width=4)
        succ = Rectangle(width=1.9, height=3.4, stroke_width=3, color=INS, fill_color=INS, fill_opacity=0.85)
        succ.move_to(floor3.get_center() + RIGHT * 1.6, aligned_edge=DOWN)
        succ_t = eq("R_b", 44, WHITE).move_to(succ)
        ghost = DashedVMobject(Rectangle(width=1.9, height=1.3, color=FOCUS, stroke_width=5)) \
            .move_to(floor3.get_center() + RIGHT * 4.2, aligned_edge=DOWN)
        ghost_t = text("a small slice\nwould do", LABEL, FOCUS, line_spacing=0.8).next_to(ghost, UP, buff=0.2)
        fine = Arrow(floor3.get_center() + LEFT * 3.4, floor3.get_center() + LEFT * 3.4 + DOWN * 2.0,
                     buff=0, color=BROKEN, stroke_width=8)
        fine_t = text("a fine?", BODY, BROKEN).next_to(fine, RIGHT, buff=0.2)
        no = icon("x", 1.0, BROKEN).next_to(fine, LEFT, buff=0.3)
        nothing = text("failure: nothing", BODY, MUTED).next_to(floor3.get_center() + LEFT * 3.4, UP, buff=0.3)
        lever = Arrow(succ.get_right() + RIGHT * 0.3 + DOWN * 0.8, succ.get_right() + RIGHT * 0.3 + UP * 0.7,
                      buff=0, color=FOCUS, stroke_width=8)
        lever_t = text("the only lever:\nreward on success", LABEL, FOCUS, line_spacing=0.8) \
            .next_to(succ, DOWN, buff=1.0)
        lever_t.shift(RIGHT * 0.0)
        third = st.place("full", VGroup(floor3, succ, succ_t, ghost, ghost_t, fine, fine_t, no, nothing, lever, lever_t))

        b.step(third + [Create(floor3), FadeIn(nothing)], t=1.0, cue="Why can lenders not")
        b.step([GrowArrow(fine), FadeIn(fine_t)], t=0.9, cue="a fine if the project fails")
        b.step([Create(no)], t=0.7, cue="Because of limited liability")
        b.step([Indicate(nothing, color=FOCUS)], t=0.7, cue="Failure leaves nothing")
        b.step([Indicate(no, color=WHITE)], t=0.8, cue="cannot be made to pay")
        b.step([GrowFromEdge(succ, DOWN), FadeIn(succ_t), GrowArrow(lever), FadeIn(lever_t)], t=1.0,
               cue="The only lever")
        b.step([Indicate(succ, color=FOCUS, scale_factor=1.2)], t=0.9, cue="the reward has to be")
        b.step([Create(ghost), FadeIn(ghost_t)], t=0.9, cue="If she could be fined")
        b.step([Indicate(floor3, color=FOCUS)], t=0.9, cue="the floor at zero")

        # ---- 4. what lenders can be promised: R minus the stake, then times p_H
        pie4 = g3_stack([(50, INS), (110, OUT)], width=2.2, k=0.027)
        p_b = g3_stack([(88, OUT)], width=2.2, k=0.027)
        VGroup(pie4, p_b).arrange(RIGHT, buff=2.6, aligned_edge=DOWN)
        n50, n110 = text("50", BODY, WHITE).move_to(pie4.parts[0]), text("110", BODY, BLACK).move_to(pie4.parts[1])
        n88 = text("88", BODY, BLACK).move_to(p_b)
        r_cap = text("R = 160", LABEL, FOCUS).next_to(pie4, UP, buff=0.2)
        p_cap = text("pledgeable income", LABEL, OUT).next_to(p_b, UP, buff=0.2)
        shrink = Arrow(pie4.parts[1].get_right(), p_b.get_left() + UP * 0.9, buff=0.15, color=OUT, stroke_width=5)
        shrink_t = eq("\\times\\, p_H", 38, OUT).next_to(shrink, UP, buff=0.1)
        f4 = eq("R_l \\le R - \\frac{B}{\\Delta p}", 42, WHITE)
        f4b = eq("= 160 - 50 = 110", 42, WHITE)
        f5 = eq("\\mathcal{P} = p_H\\left(R - \\frac{B}{\\Delta p}\\right)", 42, OUT)
        f5b = eq("= 0.8 \\times 110 = 88", 42, OUT)
        fs = VGroup(VGroup(f4, f4b).arrange(DOWN, buff=0.25, aligned_edge=LEFT),
                    VGroup(f5, f5b).arrange(DOWN, buff=0.25, aligned_edge=LEFT)).arrange(DOWN, buff=0.9, aligned_edge=LEFT)
        chart4 = VGroup(pie4, p_b, n50, n110, n88, r_cap, p_cap, shrink, shrink_t)
        fourth = st.place("full", VGroup(chart4, fs).arrange(RIGHT, buff=0.9))

        b.step(fourth + [FadeIn(pie4.parts[0]), FadeIn(pie4.parts[1]), FadeIn(r_cap)], t=1.0, cue="Line four")
        b.step([Indicate(pie4.parts[1], color=FOCUS)], t=0.8, cue="the most that can be")
        b.step([FadeIn(f4, shift=UP * 0.2)], t=0.8, cue="R minus B over delta p")
        b.step([FadeIn(n50)], t=0.7, cue="One hundred and sixty minus")
        b.step([FadeIn(f4b), FadeIn(n110)], t=0.9, cue="one hundred and ten")
        b.step([GrowArrow(shrink)], t=0.7, cue="Line five")
        b.step([Indicate(pie4.parts[1], color=WHITE)], t=0.8, cue="lenders are paid only on success")
        b.step([FadeIn(shrink_t), GrowFromEdge(p_b.parts[0], DOWN)], t=1.0, cue="probability p H")
        b.step([FadeIn(f5, shift=UP * 0.2)], t=1.0, cue="So the most they can expect")
        b.step([FadeIn(p_cap)], t=0.8, cue="Tirole calls this the pledgeable")
        b.step([FadeIn(f5b)], t=0.8, cue="Zero point eight times")
        b.step([FadeIn(n88)], t=0.8, cue="eighty-eight")

        # ---- 5. against the expected income: the agency rent stays with her
        x_b = g3_stack([(88, OUT), (40, INS)], width=2.2, k=0.027)
        y_b = g3_stack([(88, OUT)], width=2.2, k=0.027)
        VGroup(x_b, y_b).arrange(RIGHT, buff=1.7, aligned_edge=DOWN)
        x_cap = text("expected income\np_H R = 128", LABEL, FOCUS, line_spacing=0.8).next_to(x_b, UP, buff=0.2)
        y_cap = text("pledgeable\nincome 88", LABEL, OUT, line_spacing=0.8).next_to(y_b, UP, buff=0.2)
        rent_t = text("agency rent: 40", BODY, INS).next_to(x_b.parts[1], RIGHT, buff=1.2)
        rent_arrow = Arrow(rent_t.get_left(), x_b.parts[1].get_right(), buff=0.1, color=INS, stroke_width=4)
        e6 = eq("p_H R - \\mathcal{P} = 128 - 88 = 40 = \\frac{p_H B}{\\Delta p}", 46, INS)
        chart5 = VGroup(x_b, y_b, x_cap, y_cap)
        fifth = st.place("full", VGroup(VGroup(chart5, VGroup(rent_t, rent_arrow)).arrange(RIGHT, buff=0.3), e6)
                         .arrange(DOWN, buff=0.7))

        b.step(fifth + [FadeIn(x_cap), FadeIn(y_cap), FadeIn(x_b.parts[0]), FadeIn(y_b)], t=0.8, cue="Line six")
        b.step([GrowFromEdge(x_b.parts[1], DOWN)], t=0.9, cue="The project's expected income")
        b.step([Indicate(x_cap, color=WHITE)], t=0.7, cue="one hundred and twenty-eight")
        b.step([Indicate(y_b, color=OUT)], t=0.9, cue="The pledgeable income is")
        b.step([Indicate(x_b.parts[1], color=WHITE)], t=0.8, cue="The difference, forty")
        b.step([FadeIn(e6, shift=UP * 0.2)], t=1.0, cue="is p H times B")
        b.step([Indicate(x_b.parts[1], color=WHITE)], t=0.9, cue="must stay with her")
        b.step([FadeIn(rent_t), GrowArrow(rent_arrow)], t=0.9, cue="Tirole calls it the agency rent")
        b.step([Indicate(x_b.parts[1], color=FOCUS)], t=0.8, cue="There is the founder's")
        b.step([Indicate(rent_t, color=FOCUS)], t=0.8, cue="missing something")
        b.step([Indicate(x_b, color=FOCUS, scale_factor=1.1)], t=0.9, cue="Of one hundred and twenty-eight")
        b.step([Indicate(y_b, color=OUT, scale_factor=1.15)], t=0.9, cue="only eighty-eight")
        b.run()


def g3_ruler(lo, hi, length=9.5, step=10):
    """A number line for the founder's assets A (thousand reais)."""
    return NumberLine(x_range=[lo, hi, step], length=length, include_numbers=True, color=MUTED,
                      font_size=32, stroke_width=3)


def g3_dot(nl, x, colour, label, below=False):
    """A founder's A as a point on the ruler, with its tag."""
    d = Dot(nl.n2p(x), radius=0.17, color=colour)
    t = text(label, LABEL, colour).next_to(d, DOWN if below else UP, buff=0.65 if below else 0.18)
    g = VGroup(d, t)
    g.dot, g.tag = d, t
    return g


def g3_span(nl, a, b_, colour, y, label=None, side=UP):
    """An arrow along the ruler from a to b_, drawn y units above the line, with its figure."""
    arr = Arrow(nl.n2p(a) + UP * y, nl.n2p(b_) + UP * y, buff=0, color=colour, stroke_width=7,
                max_tip_length_to_length_ratio=0.12)
    g = VGroup(arr)
    if label:
        g.add(text(label, LABEL, colour).next_to(arr, side, buff=0.1))
    g.arr = arr
    return g


class BeatThreshold(Scene):
    """The lenders' constraint, rearranged into the threshold A bar, and where she stands. 5 pictures, 138 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatThreshold")

        # ---- 1. the lenders' question
        inv = actor("users", "lenders", 3.6, G3_DIM, 32)
        proj = actor("building-factory-2", "the project", 3.6, G3_DIM, 32)
        VGroup(inv, proj).arrange(RIGHT, buff=4.4)
        put_in = flow(inv, proj, "they put in  I \u2212 A", OUT, side=UP, arc=-0.9)
        back = flow(proj, inv, "at most the\npledgeable income", FOCUS, side=DOWN, arc=-0.9)   # two lines: fits between them
        pc1 = eq("\\mathcal{P} \\ge I - A", 64, WHITE)
        tag = text("IR  (lenders' individual rationality)", LABEL, OUT)
        pc2 = eq("p_H\\left(R - \\frac{B}{\\Delta p}\\right) \\ge I - A", 56, WHITE)
        eqs = VGroup(pc1, tag, pc2).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        pic = VGroup(inv, proj, put_in, back)
        first = st.place("full", VGroup(pic, eqs).arrange(DOWN, buff=0.4))

        b.step(first + [Create(VGroup(inv.pic, proj.pic), lag_ratio=0.2), FadeIn(inv.cap), FadeIn(proj.cap)], t=1.2)
        b.step([GrowArrow(put_in.arrow), FadeIn(put_in.cap), FadeToColor(inv, OUT)], t=0.9, cue="They put in")
        b.step([GrowArrow(back.arrow), FadeIn(back.cap)], t=0.9, cue="They expect back")
        b.step([Indicate(proj, color=FOCUS)], t=0.8, cue="They lend only if")
        b.step([Indicate(inv, color=OUT)], t=0.8, cue="Line one")
        b.step([Indicate(back.cap, color=WHITE)], t=0.8, cue="Script P")
        b.step([FadeIn(pc1, shift=UP * 0.2)], t=0.9, cue="must be at least I minus")
        b.step([FadeIn(tag)], t=0.7, cue="Tirole labels it")
        b.step([Indicate(tag, color=OUT)], t=0.8, cue="individual rationality for the lenders")
        b.step([Indicate(pc1, color=FOCUS)], t=0.8, cue="Line two")
        b.step([FadeIn(pc2, shift=UP * 0.2)], t=0.9, cue="p H times")
        b.step([Indicate(put_in.cap, color=WHITE)], t=0.8, cue="must be at least I minus")

        # ---- 2. solve for A: rent minus value, on a ruler
        nl = g3_ruler(0, 45, 11.5)
        rent_s = g3_span(nl, 0, 40, INS, 0.7, "agency rent  40")
        npv_s = g3_span(nl, 40, 12, KEEP, 1.6, "net present value  28", side=UP)
        bar_m = g3_dot(nl, 12, FOCUS, "A bar = 12")
        her = g3_dot(nl, 10, BROKEN, "A = 10", below=True)
        her.tag.shift(DOWN * 0.0)
        gap = text("short by 2", LABEL, BROKEN).next_to(her, DOWN, buff=0.15)
        her.tag.set_opacity(1)
        L3 = MathTex("A", "\\ge", "I - p_H R + \\frac{p_H B}{\\Delta p}", font_size=44)
        L4 = MathTex("A", "\\ge", "\\frac{p_H B}{\\Delta p}", "-", "(p_H R - I)", "= \\bar A", font_size=44)
        L4[2].set_color(INS)
        L4[4].set_color(KEEP)
        L4[5].set_color(FOCUS)
        t33 = text("Tirole (3.3)", LABEL, GREY_A)
        L5 = MathTex("\\bar A = 40 - 28 = 12", font_size=44, color=FOCUS)
        L6 = MathTex("A = 10 < 12", font_size=44, color=BROKEN)
        left = VGroup(L3, VGroup(L4, t33).arrange(RIGHT, buff=0.5)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        right = VGroup(L5, L6).arrange(RIGHT, buff=1.2)
        top = left
        ruler = VGroup(nl, rent_s, npv_s, bar_m, her)
        # keep the "short by 2" tag clear of A's own tag
        gap.next_to(her.tag, DOWN, buff=0.1)
        second = st.place("full", VGroup(top, VGroup(ruler, gap), right).arrange(DOWN, buff=0.35))

        b.step(second + [Create(nl), Create(her.dot), FadeIn(her.tag)], t=1.0, cue="Line three")
        b.step([FadeIn(L3, shift=UP * 0.2)], t=1.0, cue="A must be at least I minus")
        b.step([Indicate(L3[2], color=FOCUS)], t=0.8, cue="plus p H B over delta p")
        b.step([FadeIn(L4[:5], shift=UP * 0.2)], t=1.0, cue="rearrange into two")
        b.step([Indicate(L4[:5], color=FOCUS, scale_factor=1.04)], t=0.8, cue="recognisable pieces")
        b.step([Indicate(L4[2], color=WHITE)], t=0.8, cue="the agency rent")
        b.step([Indicate(L4[4], color=WHITE)], t=0.8, cue="the net present value")
        b.step([FadeIn(L4[5]), FadeIn(t33)], t=0.8, cue="Tirole calls the right-hand side")
        b.step([Indicate(t33, color=FOCUS)], t=0.7, cue="equation three point three")
        b.step([Indicate(L4, color=FOCUS, scale_factor=1.08)], t=0.7, cue="our numbers")
        b.step([GrowArrow(rent_s.arr), FadeIn(rent_s[1])], t=0.9, cue="The agency rent is")
        b.step([GrowArrow(npv_s.arr), FadeIn(npv_s[1])], t=0.9, cue="The net present value is")
        b.step([Create(bar_m), FadeIn(L5, shift=UP * 0.2)], t=1.0, cue="A bar is forty minus")
        b.step([Indicate(her, color=BROKEN, scale_factor=1.4)], t=0.8, cue="she has ten")
        b.step([FadeIn(L6, shift=UP * 0.2), FadeIn(gap)], t=0.9, cue="Ten is less than twelve")
        b.step([Indicate(her, color=BROKEN, scale_factor=1.4)], t=0.8, cue="She is turned down")

        # ---- 3. the same gap of two, seen from the lenders' side and from hers
        need = g3_stack([(90, OUT)], width=2.1, k=0.05)
        promised = g3_stack([(88, OUT)], width=2.1, k=0.05)
        mine = g3_stack([(10, INS)], width=2.1, k=0.05)
        thr = g3_stack([(12, FOCUS)], width=2.1, k=0.05)
        VGroup(need, promised, mine, thr).arrange(RIGHT, buff=1.2, aligned_edge=DOWN)
        names = ["she needs\n90", "promised\nat most 88", "her assets\n10", "threshold\n12"]
        cols = [need, promised, mine, thr]
        caps = [text(n, LABEL, WHITE, line_spacing=0.8).next_to(c, DOWN, buff=0.2) for n, c in zip(names, cols)]
        miss1 = text("short by 2", BODY, BROKEN).next_to(promised, UP, buff=0.25)
        miss2 = text("short by 2", BODY, BROKEN).next_to(mine, UP, buff=0.25).shift(RIGHT * 1.0)
        join = Line(need.get_corner(UR) + RIGHT * 0.1, thr.get_corner(UL) + LEFT * 0.1, stroke_width=0)
        one_gap = text("two ways to see one gap", HEAD, FOCUS)
        third = st.place("full", VGroup(VGroup(*cols, *caps, miss1, miss2), one_gap).arrange(DOWN, buff=0.7))

        b.step(third + [FadeIn(need.parts[0]), FadeIn(caps[0])], t=1.0, cue="Check it the other way")
        b.step([FadeIn(promised.parts[0]), FadeIn(caps[1])], t=0.9, cue="The most they can be")
        b.step([FadeIn(miss1, shift=DOWN * 0.2)], t=0.7, cue="Short by two")
        b.step([FadeIn(mine.parts[0]), FadeIn(caps[2]), FadeIn(thr.parts[0]), FadeIn(caps[3])], t=1.0,
               cue="her own assets fall short")
        b.step([FadeIn(miss2, shift=DOWN * 0.2)], t=0.7, cue="by the same two")
        b.step([FadeIn(one_gap, shift=UP * 0.2)], t=0.8, cue="Two ways to see")

        # ---- 4. A bar can be negative
        nl4 = g3_ruler(-15, 30, 11.5)
        edge = Line(nl4.n2p(0) + UP * 0.9, nl4.n2p(0) + DOWN * 0.9, color=WHITE, stroke_width=4)
        zero_t = text("A \u2265 0: all a founder can bring", LABEL, GREY_A).next_to(edge, UP, buff=0.1).shift(RIGHT * 2.3)
        old_m = g3_dot(nl4, 12, FOCUS, "A bar = 12")
        new_m = g3_dot(nl4, -10, FOCUS, "A bar = \u221210")
        none = g3_dot(nl4, 0, KEEP, "A = 0", below=True)
        funded = text("funded", BODY, KEEP).next_to(none, DOWN, buff=0.15)
        f_eq = MathTex("\\bar A = 40 - 50 = -10", font_size=52, color=FOCUS)
        case = text("Tirole assumes A bar > 0: the rent exceeds the value created", BODY, GREY_A)
        zone = Rectangle(width=nl4.n2p(30)[0] - nl4.n2p(0)[0], height=1.6, stroke_width=0, fill_color=FOCUS,
                         fill_opacity=0.12).move_to((nl4.n2p(0) + nl4.n2p(30)) / 2)
        fourth = st.place("full", VGroup(f_eq, VGroup(nl4, zone, edge, zero_t, old_m, new_m, none, funded), case)
                          .arrange(DOWN, buff=0.9))
        # her dot needs to start red, then turns green
        none.dot.set_color(BROKEN)
        none.tag.set_color(BROKEN)

        b.step(fourth + [Create(nl4), Create(edge), FadeIn(old_m), FadeIn(zero_t)], t=1.0,
               cue="Notice that A bar can")
        b.step([Transform(old_m, new_m), FadeIn(f_eq, shift=UP * 0.2)], t=1.2, cue="fifty of value")
        b.step([Indicate(f_eq, color=FOCUS)], t=0.8, cue="A bar would be forty minus fifty")
        b.step([Create(none.dot), FadeIn(none.tag)], t=0.8, cue="a founder with nothing")
        b.step([FadeToColor(none, KEEP), FadeIn(funded)], t=0.9, cue="would be funded")
        b.step([FadeIn(case, shift=UP * 0.2)], t=1.0, cue="Tirole assumes")
        b.step([FadeIn(zone)], t=0.8, cue="precisely to study")
        b.step([Indicate(f_eq, color=WHITE)], t=0.8, cue="when the value the project")
        b.step([Indicate(zone, color=FOCUS)], t=0.8, cue="is smaller than the rent")

        # ---- 5. the threshold as a sentence, and the conventional wisdom
        rent_b = g3_stack([(40, INS)], width=2.0, k=0.06)
        npv_b = g3_stack([(28, KEEP)], width=2.0, k=0.06)
        VGroup(rent_b, npv_b).arrange(RIGHT, buff=1.1, aligned_edge=DOWN)
        cover = g3_stack([(12, FOCUS)], width=2.0, k=0.06).move_to(rent_b.get_top() + UP * 0.27 + RIGHT * 0, aligned_edge=UP)
        cover.next_to(npv_b, UP, buff=0, aligned_edge=ORIGIN)
        c_rent = text("agency rent", LABEL, INS).next_to(rent_b, DOWN, buff=0.2)
        c_npv = text("value the\nproject creates", LABEL, KEEP, line_spacing=0.8).next_to(npv_b, DOWN, buff=0.2)
        c_cov = text("she covers\nthe difference", LABEL, FOCUS, line_spacing=0.8).next_to(cover, RIGHT, buff=0.2)
        rule = text("bring at least the rent,\nminus the value created", HEAD, WHITE, line_spacing=0.8)
        more = text("value above rent:\nshe needs nothing of her own", LABEL, KEEP, line_spacing=0.8)
        tir = photo("jean-tirole", 3.0)
        wis = text("\u201cone only lends to the rich\u201d", BODY, FOCUS)
        left5 = VGroup(VGroup(rent_b, npv_b, cover, c_rent, c_npv, c_cov), rule, more).arrange(DOWN, buff=0.5)
        right5 = Group(tir, wis).arrange(DOWN, buff=0.4)
        fifth = st.place("full", Group(left5, right5).arrange(RIGHT, buff=1.0))

        b.step(fifth + [FadeIn(rent_b), FadeIn(npv_b), FadeIn(c_rent), FadeIn(c_npv)], t=1.0,
               cue="Read the threshold as a sentence")
        b.step([FadeIn(rule, shift=UP * 0.2)], t=1.0, cue="The founder must bring")
        b.step([Indicate(rent_b, color=WHITE)], t=0.8, cue="the agency rent")
        b.step([Indicate(npv_b, color=WHITE)], t=0.8, cue="minus the value the project creates")
        b.step([Indicate(npv_b, color=WHITE), FadeIn(more)], t=1.0, cue="If the project creates more")
        b.step([Indicate(rent_b, color=WHITE)], t=0.8, cue="If the rent is bigger")
        b.step([FadeIn(cover), FadeIn(c_cov)], t=0.9, cue="she must cover the difference")
        b.step([FadeIn(tir)], t=1.0, cue="As Tirole puts it")
        b.step([FadeIn(wis, shift=UP * 0.2)], t=0.9, cue="one only lends")
        b.run()


class BeatRicherFounder(Scene):
    """A richer sister: her contract written out, the 25% rate, and the cliff. 5 pictures, 129 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatRicherFounder")

        # ---- 1. the sister stands above the jump
        nl = g3_ruler(0, 25, 10.0, 5)
        thr = g3_dot(nl, 12, FOCUS, "A bar = 12")
        edge = Line(nl.n2p(12) + UP * 1.4, nl.n2p(12) + DOWN * 0.3, color=FOCUS, stroke_width=4)
        her = g3_dot(nl, 10, BROKEN, "the founder, 10", below=True)
        sis = g3_dot(nl, 20, KEEP, "her sister, 20")
        her_a = icon("woman", 1.6, BROKEN).next_to(her, DOWN, buff=0.15)
        sis_a = icon("woman", 1.6, KEEP).next_to(sis, UP, buff=0.15)
        same = text("same project, same behaviour, same private benefit", BODY, GREY_A)
        first = st.place("full", VGroup(same, VGroup(nl, edge, thr, her, sis, her_a, sis_a)).arrange(DOWN, buff=1.0))
        b.step(first + [Create(nl), Create(edge), FadeIn(thr), FadeIn(her), FadeIn(her_a)], t=2.2)
        b.step([FadeIn(sis_a)], t=1.1, cue="a richer sister")
        b.step([FadeIn(same, shift=UP * 0.2)], t=1.2, cue="Same project")
        b.step([Create(sis.dot), FadeIn(sis.tag)], t=1.4, cue="twenty thousand reais")
        b.step([Indicate(sis, color=KEEP, scale_factor=1.3)], t=1.4, cue="Twenty is above twelve")

        # ---- 2. her contract, line by line, on the success income bar
        pie = g3_stack([(60, INS), (100, OUT)], width=2.2, k=0.027)
        rb_l, rl_l = eq("R_b", 48, WHITE).move_to(pie.parts[0]), eq("R_l", 48, BLACK).move_to(pie.parts[1])
        need = DashedLine(pie.get_corner(DL) + UP * 50 * 0.027 + LEFT * 0.3, pie.get_corner(DR) + UP * 50 * 0.027 + RIGHT * 0.3,
                          color=FOCUS, stroke_width=5)
        need_t = text("50", LABEL, FOCUS).next_to(need, LEFT, buff=0.1)
        rtop = text("success: R = 160", LABEL, FOCUS).next_to(pie, UP, buff=0.2)
        l1 = eq("I - A = 100 - 20 = 80", 42, WHITE)
        l2 = eq("p_H R_l = 80 \\Rightarrow R_l = \\frac{80}{0.8} = 100", 42, OUT)
        l3 = eq("R_b = R - R_l = 160 - 100 = 60", 42, INS)
        l4 = eq("R_b = 60 \\ge 50 = \\frac{B}{\\Delta p}", 42, KEEP)
        eqs = VGroup(l1, l2, l3, l4).arrange(DOWN, buff=0.65, aligned_edge=LEFT)
        ok = icon("check", 0.9, KEEP).next_to(l4, RIGHT, buff=0.3)
        second = st.place("full", VGroup(VGroup(pie, rb_l, rl_l, need, need_t, rtop), VGroup(eqs, ok)).arrange(RIGHT, buff=1.0))

        b.step(second + [FadeIn(pie.parts[0]), FadeIn(pie.parts[1]), FadeIn(rtop)], t=1.8, cue="Let us write her contract")
        b.step([FadeIn(l1, shift=UP * 0.2)], t=1.6, cue="Line one")
        b.step([Indicate(l1, color=FOCUS)], t=0.8, cue="one hundred minus twenty")
        b.step([FadeIn(rl_l)], t=1.3, cue="Line two")
        b.step([Indicate(pie.parts[1], color=WHITE)], t=1.3, cue="They are paid")
        b.step([FadeIn(l2[0][:8], shift=UP * 0.2)], t=1.6, cue="So p H times")
        b.step([FadeIn(l2[0][8:])], t=1.6, cue="R l is eighty over")
        b.step([FadeIn(rb_l)], t=0.9, cue="Line three")
        b.step([Indicate(pie.parts[0], color=WHITE)], t=0.9, cue="she keeps the rest")
        b.step([FadeIn(l3, shift=UP * 0.2)], t=1.8, cue="R b equals R minus")
        b.step([Indicate(rtop, color=FOCUS)], t=0.8, cue="one hundred and sixty minus")
        b.step([FadeIn(l4[0][:5], shift=UP * 0.2), Create(need), FadeIn(need_t)], t=1.8, cue="Line four")
        b.step([Indicate(need, color=WHITE)], t=0.8, cue="She needs R b at least")
        b.step([FadeIn(l4[0][5:])], t=1.6, cue="She has sixty")
        b.step([Create(ok)], t=1.4, cue="so she behaves")

        # ---- 3. her payoff is the NPV
        got = g3_stack([(48, INS)], width=1.9, k=0.05)
        put = g3_stack([(20, MUTED)], width=1.9, k=0.05)
        net = g3_stack([(28, KEEP)], width=1.9, k=0.05)
        VGroup(got, put, net).arrange(RIGHT, buff=1.6, aligned_edge=DOWN)
        gl = text("expected\n0.8 \u00d7 60 = 48", LABEL, WHITE, line_spacing=0.8).next_to(got, DOWN, buff=0.2)
        pl = text("she put in\n20", LABEL, WHITE, line_spacing=0.8).next_to(put, DOWN, buff=0.2)
        nl_ = text("net 28\n= the NPV", LABEL, KEEP, line_spacing=0.8).next_to(net, DOWN, buff=0.2)
        l5 = eq("0.8 \\times 60 - 20 = 48 - 20 = 28", 46, KEEP)
        third = st.place("full", VGroup(VGroup(got, put, net, gl, pl, nl_), l5).arrange(DOWN, buff=0.8))

        b.step(third + [GrowFromEdge(got.parts[0], DOWN), FadeIn(gl)], t=2.2, cue="Line five")
        b.step([Indicate(got, color=FOCUS)], t=0.8, cue="she gets sixty")
        b.step([GrowFromEdge(put.parts[0], DOWN), FadeIn(pl)], t=1.6, cue="Subtract the twenty")
        b.step([GrowFromEdge(net.parts[0], DOWN), FadeIn(nl_), FadeIn(l5)], t=0.9, cue="twenty-eight")
        b.step([Indicate(net, color=FOCUS)], t=1.4, cue="Exactly the net present value")
        b.step([Indicate(VGroup(got, net), color=INS, scale_factor=1.08)], t=1.6, cue="all the value the project")

        # ---- 4. the interest rate is pure default premium
        loan = g3_stack([(80, OUT)], width=1.9, k=0.03)
        due = g3_stack([(100, OUT)], width=1.9, k=0.03)
        VGroup(loan, due).arrange(RIGHT, buff=2.2, aligned_edge=DOWN)
        up = Arrow(loan.get_right() + UP * 0.8, due.get_left() + UP * 0.8, buff=0.1, color=FOCUS, stroke_width=6)
        up_t = text("\u00d7 1.25", BODY, FOCUS).next_to(up, UP, buff=0.1)
        ll = text("lent: 80", LABEL, WHITE).next_to(loan, DOWN, buff=0.2)
        dl = text("paid on success: 100", LABEL, WHITE).next_to(due, DOWN, buff=0.2)
        ghost = DashedVMobject(Rectangle(width=1.9, height=2.2, color=MUTED, stroke_width=3)) \
            .move_to(due, aligned_edge=DOWN)
        fail_bar = g3_pbar(0.8, KEEP, 3.6)
        fail_cap = text("20% chance of failure", LABEL, BROKEN).next_to(fail_bar, DOWN, buff=0.15)
        l6 = eq("100 = (1 + \\iota)\\, 80 \\Rightarrow 1 + \\iota = 1.25", 40, WHITE)
        l7 = eq("1 + \\iota = \\frac{1}{p_H} = \\frac{1}{0.8} = 1.25", 44, FOCUS)
        nominal = text("25% nominal, riskless rate 0:\npure default premium", LABEL, FOCUS, line_spacing=0.8)
        eqs4 = VGroup(l6, l7, nominal).arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        pic4 = VGroup(VGroup(loan, due, up, up_t, ll, dl), VGroup(fail_bar, fail_cap).arrange(DOWN, buff=0.15)) \
            .arrange(DOWN, buff=0.8)
        fourth = st.place("full", VGroup(pic4, eqs4).arrange(RIGHT, buff=0.9))

        b.step(fourth + [FadeIn(loan.parts[0]), FadeIn(ll), FadeIn(ghost), FadeIn(dl)], t=1.8, cue="Line six")
        b.step([FadeIn(due.parts[0]), FadeIn(dl), GrowArrow(up), FadeIn(up_t)], t=1.8, cue="success payment")
        b.step([FadeIn(l6, shift=UP * 0.2)], t=1.8, cue="One hundred equals")
        b.step([Indicate(l6, color=FOCUS)], t=0.8, cue="one plus iota is one")
        b.step([FadeIn(nominal)], t=1.6, cue="a nominal rate of twenty-five")
        b.step([Create(fail_bar.box), GrowFromEdge(fail_bar.fill, LEFT)], t=1.6, cue="Line seven")
        b.step([FadeIn(l7, shift=UP * 0.2)], t=1.6, cue="One over zero")
        b.step([Indicate(nominal, color=WHITE)], t=0.8, cue="pure default premium")
        b.step([FadeIn(fail_cap)], t=1.4, cue="compensation for the twenty")

        # ---- 5. no smooth premium: a cliff
        ax, panel = axes_panel([0, 30, 10], [0, 30, 10], "founder's own assets A", "what moral hazard costs her",
                               width=9.0, height=2.2)
        hi = ax.plot(lambda x: 28, x_range=[0, 12], color=BROKEN, stroke_width=7)
        lo = ax.plot(lambda x: 0, x_range=[12, 30], color=KEEP, stroke_width=7)
        drop = DashedLine(ax.c2p(12, 28), ax.c2p(12, 0), color=FOCUS, stroke_width=4)
        smooth = DashedLine(ax.c2p(0, 28), ax.c2p(30, 0), color=MUTED, stroke_width=3)
        no_smooth = g3_cross(Line(ax.c2p(10, 18.5), ax.c2p(20, 9.5)), BROKEN)
        no_smooth = icon("x", 0.9, BROKEN).move_to(ax.c2p(15, 14.0))
        d_f = Dot(ax.c2p(10, 28), radius=0.17, color=BROKEN)
        d_s = Dot(ax.c2p(20, 0), radius=0.17, color=KEEP)
        t_f = text("founder: everything", LABEL, BROKEN).next_to(d_f, UP, buff=0.15)
        t_s = text("sister: nothing", LABEL, KEEP).next_to(d_s, UP, buff=0.4)
        cliff = text("a cliff, not a smooth premium", HEAD, FOCUS)
        fifth = st.place("full", VGroup(VGroup(panel, hi, lo, drop, smooth, no_smooth, d_f, d_s, t_f, t_s), cliff)
                         .arrange(DOWN, buff=0.6))

        b.step(fifth + [Create(panel)], t=1.8, cue="Now notice what does not appear")
        b.step([Create(lo), Create(d_s), FadeIn(t_s)], t=1.8, cue="sister pays no penalty")
        b.step([Indicate(lo, color=WHITE)], t=1.4, cue="no extra interest")
        b.step([Indicate(d_s, color=WHITE, scale_factor=2.0)], t=1.4, cue="Once she is above")
        b.step([Create(hi), Create(d_f), FadeIn(t_f)], t=1.8, cue="Below it")
        b.step([Create(smooth), Create(no_smooth)], t=1.8, cue="not a smooth premium")
        b.step([Create(drop), FadeIn(cliff, shift=UP * 0.2)], t=1.1, cue="It is a cliff")
        b.run()


def g3_step(ax, x0, lo=0, hi=30, low_colour=WHITE):
    """The founder's payoff against her assets: zero below x0, the whole NPV (28) from x0 up."""
    x0 = max(lo, min(hi, x0))
    return VGroup(Line(ax.c2p(lo, 0), ax.c2p(x0, 0), color=low_colour, stroke_width=7),
                  DashedLine(ax.c2p(x0, 0), ax.c2p(x0, 28), color=FOCUS, stroke_width=4),
                  Line(ax.c2p(x0, 28), ax.c2p(hi, 28), color=KEEP, stroke_width=7))


def g3_delta(ax, a, b_, label, colour=FOCUS, y=32):
    """An arrow over the plot showing the jump moving from a to b_."""
    arr = Arrow(ax.c2p(a, y), ax.c2p(b_, y), buff=0, color=colour, stroke_width=6,
                max_tip_length_to_length_ratio=0.2)
    return VGroup(arr, text(label, LABEL, colour).next_to(arr, UP, buff=0.08))


class BeatComparativeStatics(Scene):
    """What moves the cliff: four derivatives, each answered by the jump sliding on the plot. 2 pictures, 104 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatComparativeStatics")

        # ---- 1. the cliff, and the four lines that move it
        ax, panel = axes_panel([0, 30, 10], [0, 35, 10], "founder's assets A", "her utility", width=7.6, height=2.4)
        cur = g3_step(ax, 12)
        live = g3_step(ax, 12)
        ghost = g3_step(ax, 12, low_colour=MUTED).set_opacity(0.35)
        me = Dot(ax.c2p(10, 0), radius=0.17, color=BROKEN)
        t12 = text("A bar", LABEL, FOCUS).next_to(ax.c2p(12, 0), UR, buff=0.1)
        d_b = g3_delta(ax, 12, 14, "+2")
        d_r = g3_delta(ax, 12, 11.2, "\u22120.8")
        d_i = g3_delta(ax, 12, 13, "+1")
        d_l = g3_delta(ax, 12, 9, "left")
        head = MathTex("\\bar A = \\frac{p_H B}{\\Delta p} - (p_H R - I)", font_size=48, color=FOCUS)
        q = text("who gets funded?  what moves A bar?", BODY, WHITE)
        e1 = eq("\\frac{\\partial \\bar A}{\\partial B} = \\frac{p_H}{\\Delta p}", 38, INS)
        e1b = eq("= \\frac{0.8}{0.4} = 2", 38, INS)
        e2 = eq("\\frac{\\partial \\bar A}{\\partial R} = -p_H", 38, KEEP)
        e2b = eq("= -0.8", 38, KEEP)
        e3 = eq("\\frac{\\partial \\bar A}{\\partial I} = +1", 38, WHITE)
        e4 = eq("\\frac{p_H B}{\\Delta p} = \\frac{B}{\\Delta p / p_H}", 38, FOCUS)
        lr = text("likelihood ratio  \u0394p / p_H", LABEL, FOCUS)
        r1 = VGroup(e1, e1b).arrange(RIGHT, buff=0.2)
        r2 = VGroup(e2, e2b).arrange(RIGHT, buff=0.2)
        r4 = VGroup(e4, lr).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        rows = VGroup(r1, r2, e3, r4).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        plot = VGroup(panel, ghost, live, me, t12, d_b, d_r, d_i, d_l)
        first = st.place("full", VGroup(VGroup(head, q).arrange(DOWN, buff=0.3),
                                        VGroup(plot, rows).arrange(RIGHT, buff=0.7)).arrange(DOWN, buff=0.4))

        b.step(first + [Create(panel), Create(live), FadeIn(me), FadeIn(t12), FadeIn(ghost)], t=2.2)
        b.step([FadeIn(q, shift=UP * 0.2)], t=1.4, cue="who gets funded")
        b.step([Indicate(me, color=WHITE, scale_factor=1.6)], t=0.9, cue="line by line")
        b.step([FadeIn(head, shift=UP * 0.2)], t=0.9, cue="differentiating equation")
        b.step([Indicate(head, color=INS)], t=1.4, cue="A bar equals")
        b.step([Indicate(head, color=KEEP)], t=1.4, cue="p H R minus I")
        b.step([Indicate(t12, color=WHITE)], t=1.3, cue="Line one")
        b.step([FadeIn(r1[0], shift=UP * 0.2)], t=1.6, cue="with respect to B")
        b.step([FadeIn(r1[1])], t=1.3, cue="With our numbers")
        b.step([Transform(live, g3_step(ax, 14)), FadeIn(d_b)], t=1.8, cue="Every extra thousand")
        b.step([Indicate(d_b, color=WHITE)], t=1.4, cue="insiders can divert more")
        b.step([FadeOut(d_b), FadeIn(r2[0], shift=UP * 0.2)], t=1.6, cue="Line two")
        b.step([FadeIn(r2[1]), Transform(live, g3_step(ax, 11.2)), FadeIn(d_r)], t=1.8,
               cue="minus zero point")
        b.step([Indicate(d_r, color=WHITE)], t=1.4, cue="only the success state")
        b.step([FadeOut(d_r), FadeIn(e3, shift=UP * 0.2)], t=1.6, cue="Line three")
        b.step([Transform(live, g3_step(ax, 13)), FadeIn(d_i)], t=1.8, cue="plus one")
        b.step([FadeOut(d_i), FadeIn(e4, shift=UP * 0.2)], t=1.6, cue="Line four")
        b.step([Indicate(e4, color=WHITE), Indicate(live[1], color=WHITE)], t=1.3, cue="Divide the rent by")
        b.step([FadeIn(lr), Indicate(me, color=WHITE, scale_factor=1.8)], t=1.1, cue="likelihood ratio")
        b.step([Circumscribe(lr, color=WHITE), Indicate(live[2], color=WHITE)], t=0.9, cue="how much more likely")
        b.step([Transform(live, g3_step(ax, 9)), FadeIn(d_l), FadeToColor(me, KEEP)], t=1.1,
               cue="The larger that ratio")
        b.step([Indicate(e4, color=FOCUS)], t=0.8, cue="more informative")
        b.step([Indicate(d_l, color=WHITE)], t=1.4, cue="the lower the threshold")

        # ---- 2. read across the four lines
        who = [actor("coins", "more of their\nown money", 1.9, G3_DIM), actor("shield", "less they\ncan divert", 1.9, G3_DIM),
               actor("trending-up", "more valuable\nor cheaper", 1.9, G3_DIM), actor("eye", "outcomes reveal\nmore", 1.9, G3_DIM)]
        row = VGroup(*who).arrange(RIGHT, buff=0.8, aligned_edge=UP)
        easier = text("funding is easier when ...", HEAD, FOCUS)
        later = text("each is the subject of a later class  (Tirole: borrowing capacity, Class 7)", BODY, KEEP)
        second = st.place("full", VGroup(easier, row, later).arrange(DOWN, buff=0.9))

        b.step(second + [Create(VGroup(*[w.pic for w in who]), lag_ratio=0.15), *[FadeIn(w.cap) for w in who]],
               t=1.4, cue="read across the four lines")
        b.step([FadeIn(easier)], t=1.3, cue="Funding is easier")
        for w, cue in zip(who, ("more of their own", "divert less", "more valuable or cheaper",
                                "outcomes reveal")):
            b.step([FadeToColor(w, WHITE)], t=1.1, cue=cue)
        b.step([FadeIn(later, shift=UP * 0.2)], t=1.6, cue="Each of those is")
        b.step([Indicate(later, color=WHITE)], t=1.4, cue="determinants of borrowing capacity")
        b.step([FadeToColor(later, FOCUS)], t=1.4, cue="Class seven")
        b.step([Indicate(row, color=FOCUS, scale_factor=1.06)], t=1.2, cue="one item at a time")
        b.run()


class BeatStep(Scene):
    """The step function drawn step by step, who loses, the two motions, and institutions. 4 pictures, 133 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatStep")

        def plot(width, height):
            ax, panel = axes_panel([0, 30, 10], [0, 35, 10], "her assets A", "her utility U_b", width=width, height=height)
            return ax, panel

        # ---- 1. the step, drawn
        ax, panel = plot(9.6, 4.8)
        st0 = g3_step(ax, 12)
        zero = text("not funded: 0", LABEL, WHITE).next_to(ax.c2p(5.5, 0), UP, buff=0.25)
        full = text("funded: all of the NPV, 28", LABEL, KEEP).next_to(ax.c2p(21, 28), UP, buff=0.2)
        tag = text("Tirole (3.6)", LABEL, GREY_A).next_to(full, UP, buff=0.15)
        t12 = text("A bar = 12", LABEL, FOCUS).next_to(ax.c2p(12, 0), UR, buff=0.1).shift(RIGHT * 0.9)
        t28 = text("28", LABEL, KEEP).next_to(ax.c2p(0, 28), LEFT, buff=0.15)
        me = Dot(ax.c2p(10, 0), radius=0.19, color=BROKEN)
        me_t = text("our founder, A = 10", LABEL, BROKEN).move_to(ax.c2p(21, 12))
        me_a = Arrow(me_t.get_left(), me.get_center() + UP * 0.1, buff=0.1, color=BROKEN, stroke_width=3)
        two = text("2 to the left\nof the jump", LABEL, BROKEN, line_spacing=0.8).move_to(ax.c2p(4.5, 22))
        lost = Arrow(ax.c2p(10, 1), ax.c2p(10, 27), buff=0, color=BROKEN, stroke_width=6)
        lost_t = text("she loses all 28", LABEL, BROKEN).next_to(lost, LEFT, buff=0.15)
        first = st.place("full", VGroup(panel, st0, zero, full, tag, t12, t28, me, me_t, me_a, two, lost, lost_t))

        b.step(first + [Create(panel[0])], t=1.2)
        b.step([FadeIn(panel[1])], t=0.8, cue="On the horizontal axis")
        b.step([FadeIn(panel[2])], t=0.8, cue="On the vertical axis")
        b.step([Create(st0[0]), FadeIn(zero)], t=1.6, cue="Below the threshold")
        b.step([Create(st0[2]), FadeIn(full)], t=1.6, cue="At the threshold and above")
        b.step([Indicate(full, color=WHITE)], t=1.4, cue="competitive lenders break even")
        b.step([Indicate(t28, color=WHITE, scale_factor=1.5)], t=1.4, cue="the whole net present value")
        b.step([FadeIn(tag)], t=1.3, cue="Tirole's equation")
        b.step([Create(st0[1]), FadeIn(t12), FadeIn(t28)], t=1.8, cue="jumps to twenty-eight")
        b.step([Create(me), FadeIn(me_t), GrowArrow(me_a)], t=1.4, cue="Here is our founder")
        b.step([FadeIn(two, shift=UP * 0.2)], t=1.4, cue="Two units to the left")
        b.step([GrowArrow(lost), FadeIn(lost_t)], t=1.8, cue="She loses all of it")

        # ---- 2. who else loses
        her = actor("woman", "the founder", 2.4, G3_DIM)
        inv = actor("users", "the investors", 2.4, G3_DIM)
        eco = actor("building-factory-2", "the economy", 2.4, G3_DIM)
        VGroup(her, inv, eco).arrange(RIGHT, buff=2.2, aligned_edge=DOWN)
        d_her = text("loses 28", BODY, BROKEN).next_to(her, UP, buff=0.3)
        d_inv = text("keep their 90", BODY, KEEP).next_to(inv, UP, buff=0.3)
        d_eco = text("28 poorer", BODY, BROKEN).next_to(eco, UP, buff=0.3)
        out_t = text("output and jobs that never happen", LABEL, BROKEN).next_to(eco, DOWN, buff=0.7)
        ineff = text("inefficient: someone better off, nobody worse off, and it does not happen", BODY, FOCUS)
        second = st.place("full", VGroup(VGroup(her, inv, eco, d_her, d_inv, d_eco, out_t), ineff).arrange(DOWN, buff=0.8))

        b.step(second + [Create(VGroup(her.pic, inv.pic, eco.pic), lag_ratio=0.2),
                         *[FadeIn(a.cap) for a in (her, inv, eco)]], t=1.4, cue="not the only loser")
        b.step([FadeToColor(her, BROKEN), FadeIn(d_her)], t=1.6, cue="twenty-eight thousand reais")
        b.step([FadeToColor(eco, WHITE), FadeIn(out_t)], t=1.6, cue="the output that would")
        b.step([Indicate(eco, color=BROKEN)], t=1.4, cue="the jobs")
        b.step([FadeToColor(inv, OUT), FadeIn(d_inv)], t=1.6, cue="The investors are no worse off")
        b.step([FadeIn(d_eco, shift=DOWN * 0.2)], t=1.4, cue="the economy is")
        b.step([FadeIn(ineff, shift=UP * 0.2)], t=1.8, cue="credit rationing being inefficient")
        b.step([Indicate(her, color=KEEP)], t=1.4, cue="someone better off")
        b.step([Indicate(inv, color=OUT)], t=1.4, cue="nobody worse off")

        # ---- 3. the two motions
        ax3, panel3 = plot(9.6, 4.8)
        live = g3_step(ax3, 12)
        ghost = g3_step(ax3, 12, low_colour=MUTED).set_opacity(0.35)
        dot = Dot(ax3.c2p(10, 0), radius=0.19, color=BROKEN)
        right = g3_delta(ax3, 12, 14, "+2")
        left = g3_delta(ax3, 14, 9, "left")
        mv_dot = text("move the dot", BODY, BROKEN)
        mv_cliff = text("or move the cliff", BODY, FOCUS)
        mv = VGroup(mv_dot, mv_cliff).arrange(RIGHT, buff=0.5)
        third = st.place("full", VGroup(VGroup(panel3, ghost, live, dot, right, left), mv).arrange(DOWN, buff=0.4))

        b.step(third + [Create(panel3), Create(live), FadeIn(dot), FadeIn(ghost)], t=1.8,
               cue="Now play the comparative")
        b.step([dot.animate.move_to(ax3.c2p(16, 28)).set_color(KEEP)], t=2.2, cue="the dot moves right")
        b.step([Transform(live, g3_step(ax3, 14)), FadeIn(right)], t=1.8, cue="Raise B by one")
        b.step([FadeOut(right), Transform(live, g3_step(ax3, 9)), FadeIn(left)], t=2.0,
               cue="Make success more informative")
        b.step([Indicate(live, color=WHITE)], t=0.8, cue="Every policy")
        b.step([Indicate(dot, color=WHITE, scale_factor=2.0)], t=0.8, cue="one of those two motions")
        b.step([FadeIn(mv_dot)], t=0.8, cue="move the dot")
        b.step([FadeIn(mv_cliff)], t=0.8, cue="or move the cliff")

        # ---- 4. institutions lower B
        inst = [actor("gavel", "courts", 1.5, G3_DIM), actor("file-text", "disclosure\nrules", 1.5, G3_DIM),
                actor("chart-line", "a listing segment\nwith a minority vote", 1.5, G3_DIM),
                actor("world", "a cross-listing,\nstricter regulator", 1.5, G3_DIM)]
        inst_row = VGroup(*inst).arrange(RIGHT, buff=0.9, aligned_edge=UP)
        lowers = text("each lowers B", HEAD, FOCUS)
        ax4, panel4 = plot(8.0, 3.2)
        live4 = g3_step(ax4, 12)
        dot4 = Dot(ax4.c2p(10, 0), radius=0.17, color=BROKEN)
        read = text("B: what an insider can take from investors without being stopped", LABEL, WHITE)
        fourth = st.place("full", VGroup(read, inst_row, VGroup(panel4, live4, dot4), lowers).arrange(DOWN, buff=0.35))

        b.step(fourth + [Create(panel4), Create(live4), FadeIn(dot4)], t=1.8, cue="And here Brazil")
        b.step([FadeIn(read, shift=UP * 0.2)], t=1.6, cue="natural reading of B")
        b.step([Indicate(read, color=FOCUS)], t=1.4, cue="can take from investors")
        b.step([Create(VGroup(*[a.pic for a in inst]), lag_ratio=0.15), *[FadeIn(a.cap) for a in inst]],
               t=1.8, cue="Tirole notes")
        b.step([Indicate(inst_row, color=FOCUS, scale_factor=1.04)], t=1.4, cue="strong investor protection")
        b.step([Indicate(read, color=BROKEN)], t=1.4, cue="squander investor money")
        for a, cue in zip(inst, ("Courts", "disclosure rules", "a listing segment", "a cross-listing")):
            b.step([FadeToColor(a, WHITE)], t=0.4, cue=cue)
        b.step([FadeIn(lowers, shift=UP * 0.2)], t=1.4, cue="each of these lowers")
        b.step([Transform(live4, g3_step(ax4, 8)), FadeToColor(dot4, KEEP)], t=2.2, cue="moves the jump to the left")
        b.step([Indicate(inst_row, color=FOCUS, scale_factor=1.05)], t=1.6, cue="change how much finance")
        b.run()


class BeatMMRecovered(Scene):
    """B shrinks to zero: the cliff slides left of zero and Modigliani and Miller is back. 4 pictures, 100 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatMMRecovered")

        # ---- 1. B -> 0 slides the cliff past zero
        ax = Axes(x_range=[-30, 30, 10], y_range=[0, 35, 10], x_length=9.2, y_length=4.0,
                  axis_config={"include_tip": False, "color": GREY_B, "font_size": 22})
        xl = text("her assets A", LABEL, GREY_B).next_to(ax.x_axis, DOWN, buff=0.45)
        nums = VGroup(*[text(str(v), 22, GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (-30, -20, -10, 0, 10, 20, 30)])
        live = g3_step(ax, 12, lo=-30)
        me = Dot(ax.c2p(10, 0), radius=0.19, color=BROKEN)
        zero_line = Line(ax.c2p(0, 0), ax.c2p(0, 35), color=WHITE, stroke_width=2)
        bt = eq("B", 52, INS)
        e_a = eq("\\bar A = \\frac{p_H B}{\\Delta p} - (p_H R - I)", 40, WHITE)
        e_b = eq("\\text{rent} \\to 0", 40, INS)
        e_c = eq("\\bar A = -28", 46, FOCUS)
        eqs = VGroup(bt, e_a, e_b, e_c).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        chart = VGroup(ax, xl, nums, zero_line, live, me)
        first = st.place("full", VGroup(chart, eqs).arrange(RIGHT, buff=0.7))

        b.step(first + [Create(ax), FadeIn(xl), FadeIn(nums), Create(zero_line), Create(live), FadeIn(me), FadeIn(bt)],
               t=2.2)
        b.step([Transform(bt, eq("B \\downarrow", 52, INS).move_to(bt)), Transform(live, g3_step(ax, 2, lo=-30))],
               t=0.8, cue="shrink it")
        b.step([Transform(live, g3_step(ax, -8, lo=-30))],
               t=1.2, cue="all the way to zero")
        b.step([FadeIn(e_a, shift=UP * 0.2)], t=1.6, cue="A bar equals the agency rent")
        b.step([FadeIn(e_b)], t=1.6, cue="As B goes to")
        b.step([Transform(bt, eq("B = 0", 52, INS).move_to(bt)), Transform(live, g3_step(ax, -28, lo=-30)),
                FadeIn(e_c)], t=2.2, cue="A bar becomes minus")
        b.step([Indicate(live[1], color=FOCUS)], t=1.4, cue="slid to the left")
        b.step([Indicate(zero_line, color=FOCUS)], t=0.8, cue="Every founder")
        b.step([Indicate(me, color=WHITE, scale_factor=2.0)], t=0.8, cue="even one with nothing")
        b.step([FadeToColor(me, KEEP)], t=1.4, cue="turns green")

        # ---- 2. the chain: nothing to gain from shirking, so ... irrelevant
        chain = [actor("gift", "nothing to gain\nfrom misbehaving", 1.5, G3_DIM),
                 actor("carrot", "behaviour need\nnot be bought", 1.5, G3_DIM),
                 actor("coins", "all expected income\nis pledgeable", 1.5, G3_DIM),
                 actor("check", "any positive-NPV\nproject finds money", 1.5, G3_DIM),
                 actor("chart-pie", "the split does not\naffect the pie", 1.5, G3_DIM)]
        crow = VGroup(*chain).arrange(RIGHT, buff=0.65, aligned_edge=UP)
        links = [flow(chain[i], chain[i + 1], colour=MUTED) for i in range(4)]
        mm = photo("modigliani", 2.8)
        mmt = text("Modigliani and Miller, recovered as a special case", HEAD, FOCUS)
        bottom = Group(mm, mmt).arrange(RIGHT, buff=0.6)
        second = st.place("full", Group(VGroup(crow, *links), bottom).arrange(DOWN, buff=0.7))

        b.step(second + [Create(VGroup(*[c.pic for c in chain]), lag_ratio=0.1), *[FadeIn(c.cap) for c in chain]],
               t=2.2, cue="With B equal to zero")
        b.step([FadeToColor(chain[0], WHITE)], t=1.1, cue="nothing to gain from misbehaving")
        b.step([GrowArrow(links[0].arrow), FadeToColor(chain[1], WHITE)], t=1.1, cue="behaviour does not")
        b.step([GrowArrow(links[1].arrow), FadeToColor(chain[2], WHITE)], t=1.3, cue="all the expected income")
        b.step([GrowArrow(links[2].arrow), FadeToColor(chain[3], WHITE)], t=1.3, cue="any project with positive")
        b.step([GrowArrow(links[3].arrow), FadeToColor(chain[4], FOCUS)], t=1.3, cue="The split no longer")
        b.step([FadeIn(mm), FadeIn(mmt)], t=1.8, cue="That is Modigliani and Miller")

        # ---- 3. debt or equity: with two outcomes they are the same claim
        pie = model("debt-equity-pie", 4.4, loop=False)
        claim = g3_stack([(110, OUT)], width=1.8, k=0.025)
        ctop = text("110 on success", LABEL, OUT).next_to(claim, UP, buff=0.2)
        czero = text("0 on failure", LABEL, MUTED).next_to(claim, DOWN, buff=0.2)
        loan = text("a loan", BODY, WHITE)
        share = text("a share of the income", BODY, WHITE)
        both = VGroup(loan, text("and", LABEL, GREY_A), share).arrange(DOWN, buff=0.15)
        tir = photo("jean-tirole", 2.4)
        tirt = text("section 3.2.3", LABEL, GREY_A).next_to(tir, DOWN, buff=0.7)
        which = text("the model says how much can be promised, not which security", BODY, FOCUS)
        top3 = Group(pie, VGroup(claim, ctop, czero), both, Group(tir, tirt)).arrange(RIGHT, buff=0.7)
        third = st.place("full", Group(top3, which).arrange(DOWN, buff=0.6))

        b.step(third + [FadeIn(pie), FadeIn(claim.parts[0]), FadeIn(ctop), FadeIn(czero)], t=2.2, cue="subtler echo")
        b.step([Indicate(claim, color=FOCUS)], t=1.8, cue="success and failure")
        b.step([Run(pie, 0.0, 1.0), FadeIn(loan)], t=2.4, cue="debt or equity")
        b.step([FadeIn(both[1]), FadeIn(share)], t=1.4, cue="and a share")
        b.step([FadeIn(tir), FadeIn(tirt)], t=1.8, cue="Tirole makes exactly")
        b.step([FadeIn(which, shift=UP * 0.2)], t=1.8, cue="The model does not tell us")
        b.step([Indicate(both, color=FOCUS)], t=1.4, cue="Choosing between securities")
        b.step([Indicate(claim, color=OUT)], t=1.4, cue="outsiders have their own")

        # ---- 4. the two worlds
        wa = VGroup(actor("file-text", "behaviour can be\nwritten into the contract", 2.0, KEEP),
                    text("financing is irrelevant", HEAD, KEEP)).arrange(DOWN, buff=0.4)
        wb = VGroup(actor("eye-off", "behaviour cannot be\nwritten into the contract", 2.0, BROKEN),
                    text("financing is the whole problem", HEAD, BROKEN)).arrange(DOWN, buff=0.4)
        diff = text("one difference", BODY, GREY_A)
        fourth = st.place("full", VGroup(VGroup(wa, wb).arrange(RIGHT, buff=1.8), diff).arrange(DOWN, buff=0.7))

        b.step(fourth + [Create(VGroup(wa[0].pic, wb[0].pic)), FadeIn(wa[0].cap), FadeIn(wb[0].cap), FadeIn(diff)],
               t=2.2, cue="So the two worlds")
        b.step([FadeIn(wa[1], shift=UP * 0.2)], t=1.6, cue="When it can")
        b.step([FadeIn(wb[1], shift=UP * 0.2)], t=1.6, cue="When it cannot")
        b.run()


class BeatClose(Scene):
    """The picture to keep, the map of the course, the exercise. 4 pictures, 92 s."""

    def construct(self):
        st, b = Stage(self), Beat(self, "BeatClose")

        # ---- 1. the step, the founder, her pie; MM is the step left of zero
        ax, panel = axes_panel([0, 30, 10], [0, 35, 10], "her assets A", "her utility", width=6.6, height=2.4)
        live = g3_step(ax, 12)
        ghost = g3_step(ax, -5, lo=0).set_opacity(0.0)
        mm = DashedLine(ax.c2p(0, 28), ax.c2p(30, 28), color=FOCUS, stroke_width=4)
        me = Dot(ax.c2p(10, 0), radius=0.19, color=BROKEN)
        t12 = text("12", LABEL, FOCUS).next_to(ax.c2p(12, 0), UR, buff=0.05)
        t10 = text("10", LABEL, BROKEN).next_to(ax.c2p(10, 0), UL, buff=0.05)
        t28 = text("28", LABEL, KEEP).next_to(ax.c2p(0, 28), UR, buff=0.05)
        pie = g3_stack([(50, INS), (110, OUT)], width=1.8, k=0.024)
        p50, p110 = text("50", BODY, WHITE).move_to(pie.parts[0]), text("110", BODY, BLACK).move_to(pie.parts[1])
        pc = VGroup(text("her pie", LABEL, GREY_A).next_to(pie, UP, buff=0.15))
        l_in = text("she must keep", LABEL, INS).next_to(pie.parts[0], RIGHT, buff=0.2)
        l_out = text("all investors\ncan be promised", LABEL, OUT, line_spacing=0.8).next_to(pie.parts[1], RIGHT, buff=0.2)
        verdict = VGroup(text("M&M: the step sits left of zero", BODY, FOCUS),
                         text("corporate finance: it does not", BODY, WHITE)).arrange(DOWN, buff=0.15)
        chart = VGroup(panel, live, me, t12, t10, t28, mm)
        right = VGroup(pie, p50, p110, pc, l_in, l_out)
        first = st.place("full", VGroup(VGroup(chart, right).arrange(RIGHT, buff=0.8), verdict).arrange(DOWN, buff=0.5))

        b.step(first + [Create(panel), Create(live), FadeIn(t12), FadeIn(t28)], t=2.2)
        b.step([FadeIn(me), FadeIn(t10)], t=1.4, cue="Our founder, red")
        b.step([FadeIn(pie.parts[0]), FadeIn(p50), FadeIn(l_in), FadeIn(pc)], t=1.8, cue="Above it, her pie")
        b.step([FadeIn(pie.parts[1]), FadeIn(p110), FadeIn(l_out)], t=1.8, cue="a teal slice")
        b.step([FadeIn(verdict[0], shift=UP * 0.2), Create(mm)], t=1.8, cue="Modigliani and Miller is")
        b.step([FadeIn(verdict[1], shift=UP * 0.2), Indicate(live[1], color=FOCUS)], t=1.8, cue="Corporate finance is")

        # ---- 2. the rest of the course moves pieces of this picture
        topics = [("calculator", "valuation\nClasses two and three"), ("chart-pie", "Modigliani and Miller:\ntaxes, default costs\nClasses four and five"),
                  ("coins", "this model, extended: borrowing\ncapacity, debt overhang,\ncontrol rights. Classes six to eight"),
                  ("droplet", "liquidity: more money\nmidway"), ("eye-question", "asymmetric information:\nthe size of the pie"),
                  ("binoculars", "activism and takeovers:\nwho watches the insider"),
                  ("wave-sine", "every founder near\nthe jump at once")]
        cards = [actor(n, t, 1.5, G3_DIM, 24) for n, t in topics]
        top_row = VGroup(*cards[:4]).arrange(RIGHT, buff=0.5, aligned_edge=UP)
        bot_row = VGroup(*cards[4:]).arrange(RIGHT, buff=0.9, aligned_edge=UP)
        second = st.place("full", VGroup(top_row, bot_row).arrange(DOWN, buff=0.7))

        b.step(second + [Create(VGroup(*[c.pic for c in cards]), lag_ratio=0.1), *[FadeIn(c.cap) for c in cards]],
               t=2.3, cue="The rest of the course")
        cues = ("Valuation, in Classes", "Classes four and", "Classes six to eight", "Liquidity asks",
                "Asymmetric information asks", "Activism and takeovers", "the last classes")
        more = ("prices the pie", "taxes and default costs", "control rights", "more money midway",
                "how big the pie is", "who watches the insider", "near the jump at once")
        for i, (c, cue) in enumerate(zip(cards, cues)):
            b.step([FadeToColor(c, FOCUS)], t=0.7, cue=cue)
            if i == 2:
                b.step([Indicate(c, color=WHITE)], t=0.7, cue="debt overhang")
            b.step([Indicate(c, color=WHITE)], t=0.7, cue=more[i])

        # ---- 3. the book's exercises
        book = actor("book", "Tirole's exercises 3.1 to 3.3\npage 144, answers in the back", 2.6, G3_DIM)
        tir = photo("jean-tirole", 3.0)
        third = st.place("full", Group(book, tir).arrange(RIGHT, buff=1.8))
        b.step(third + [Create(book.pic), FadeIn(book.cap), FadeIn(tir)], t=2.2, cue="For practice")
        b.step([FadeToColor(book, WHITE)], t=1.4, cue="use exactly this model")

        # ---- 4. try one thing yourself, and the last line
        todo = VGroup(text("B = 15 instead of 20", HEAD, INS),
                      text("1  the minimum stake", BODY, G3_DIM),
                      text("2  the pledgeable income", BODY, G3_DIM),
                      text("3  A bar: does she get the money?", BODY, G3_DIM)).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        ten = g3_stack([(10, INS)], width=1.6, k=0.12)
        twelve = g3_stack([(12, FOCUS)], width=1.6, k=0.12)
        VGroup(ten, twelve).arrange(RIGHT, buff=0.8, aligned_edge=DOWN)
        c10, c12 = text("10", BODY, WHITE).next_to(ten, DOWN, buff=0.15), text("12", BODY, WHITE).next_to(twelve, DOWN, buff=0.15)
        gapt = text("2 thousand reais of something\nthat is not money", BODY, BROKEN, line_spacing=0.8)
        end = text("That is corporate finance.", HEAD, FOCUS)
        pair = VGroup(VGroup(ten, twelve, c10, c12), gapt).arrange(RIGHT, buff=0.8)
        fourth = st.place("full", VGroup(VGroup(todo, pair).arrange(RIGHT, buff=1.4), end).arrange(DOWN, buff=0.7))

        b.step(fourth + [FadeIn(todo)], t=1.8, cue="try one thing")
        b.step([FadeToColor(todo[1], WHITE)], t=1.3, cue="Compute the minimum stake")
        b.step([FadeToColor(todo[2], WHITE)], t=1.3, cue="the pledgeable income, and")
        b.step([FadeToColor(todo[3], WHITE)], t=1.4, cue="and decide whether")
        b.step([FadeIn(ten.parts[0]), FadeIn(twelve.parts[0]), FadeIn(c10), FadeIn(c12)], t=1.2, cue="Ten against twelve")
        b.step([FadeIn(gapt)], t=1.6, cue="Two thousand reais")
        b.step([FadeIn(end, scale=1.15)], t=1.4, cue="That is corporate finance")
        b.run()
