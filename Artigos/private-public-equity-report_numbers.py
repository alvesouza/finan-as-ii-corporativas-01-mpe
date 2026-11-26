"""Numbers and figures for Artigos/private-public-equity-report.tex.

Single source for every derived number in the report on Ewens & Farre-Mensa (2022), "Private or
Public Equity? The Evolving Entrepreneurial Finance Landscape", Annu. Rev. Financ. Econ. 14:271-93.
Table 1 values were read from the page images (printed pp. 282-283); text figures carry their page.
Asserts that the derived metrics reproduce the paper's own claims, prints every number the report
uses, and draws the figures into Artigos/figures-ppe/.

Usage: python -I Artigos/private-public-equity-report_numbers.py   -> prints values, then "PASS <n> checks"
Fails with AssertionError naming the check if a number drifts.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parent / "figures-ppe"
YEARS = [2002, 2008, 2014, 2019]
# Palette validated with the dataviz validator (light surface): blue, orange, aqua.
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID = "#1f1f1f", "#5c5c5c", "#e6e6e6"

# ---- Table 1 (real 2012 USD) ------------------------------------------------------------------
T = {
    "startups_vc": [2750, 3691, 5741, 6335],
    "first_round": [672, 1474, 2385, 2769],
    "private_raised": [28.9, 38.9, 67.3, 118.2],      # $bn, VC-backed start-ups
    "public_raised": [76.1, 47.1, 87.6, 90.7],        # $bn, IPOs + SEOs, non-financial firms
    "vc_funds_raised": [14.7, 27.7, 36.7, 52.3],      # $bn
    "pe_funds_raised": [68.1, 202.8, 179.0, 304.0],   # $bn
    "median_vc_fund": [61.3, 78.6, 23.3, 31.7],       # $m
    "pension_alloc": [2.0, 4.1, 5.4, 7.0],            # %
    "endow_alloc": [5.5, 11.3, 15.0, 19.9],           # %
    "dry_powder": [122.6, 115.0, 103.5, 233.0],       # $bn
    "late_share": [49.7, 54.6, 66.0, 68.0],           # % of private capital in Series C+
    "growth_equity": [6.6, 13.2, 30.3, 51.8],         # $bn
    "rounds_99m": [6, 35, 78, 189],
    "vc_firms": [1008, 975, 1450, 1854],
    "mf_hf_financings": [91, 203, 370, 593],
    "nontrad_late_share": [53.9, 56.2, 68.3, 72.8],   # %
    "seriesA_pre": [10.3, 14.7, 16.2, 34.1],          # $m
    "seriesC_pre": [44.0, 64.1, 124.6, 145.4],        # $m
    "stake_A": [46, 38, 29, 30],                      # %
    "stake_C": [33, 26, 22, 22],                      # %
    "unicorns": [0, 5, 57, 130],
    "secondaries": [2, 16, 44, 223],
    "participating": [68, 55, 27, 12.2],              # %
    "liq_pref_gt1": [12.6, 5.6, 3.5, 0.4],            # %
    "cum_div": [26.7, 21.9, 17, 18],                  # %
    "vc_board_A": [37.3, 25.8, 12.7, 10.1],           # %; last value is 2017
    "ipo_age": [3.83, 8.19, 7.2, 6.3],                # years from first VC round
    "ipo_pre_raised": [80.7, 57.5, 108.6, 148.7],     # $m
}

checks = 0


def check(name, cond):
    """Count and assert one check; the name says what failed."""
    global checks
    assert cond, name
    checks += 1


def close(a, b, tol):
    return abs(a - b) <= tol


def cagr(a, b, years=17):
    return (b / a) ** (1 / years) - 1


vals = {}  # name -> value printed for the report

# ---- 1. Growth and private vs public -----------------------------------------------------------
late = [s / 100 * p for s, p in zip(T["late_share"], T["private_raised"])]
early = [p - l for p, l in zip(T["private_raised"], late)]
ratio = [p / q for p, q in zip(T["private_raised"], T["public_raised"])]
vals.update({
    "late_2002": late[0], "late_2019": late[-1], "late_growth_x": late[-1] / late[0],
    "ratio_priv_pub": ratio, "late_over_public_2019": late[-1] / T["public_raised"][-1],
    "cagr_private": cagr(28.9, 118.2), "cagr_late": cagr(late[0], late[-1]),
    "cagr_public": cagr(76.1, 90.7), "cagr_vcfunds": cagr(14.7, 52.3),
    "cagr_pefunds": cagr(68.1, 304.0), "cagr_growth_eq": cagr(6.6, 51.8),
    "cagr_rounds99": cagr(6, 189), "private_x": 118.2 / 28.9,
})
check("late-stage 2002 ~ $14.2bn (p. 272)", close(late[0], 14.2, 0.2))
check("late-stage 2019 ~ $80bn (p. 272)", close(late[-1], 80.0, 0.5))
check("more than fivefold (p. 272)", late[-1] / late[0] > 5)
check("31-fold rounds > $99m (p. 287)", round(189 / 6) == 32 and 189 / 6 > 31)
check("VC funds x3.5 (p. 281)", close(52.3 / 14.7, 3.5, 0.07))
check("growth equity x7.8 (p. 281)", close(51.8 / 6.6, 7.8, 0.06))
check("PE raised 5.8x VC (p. 281)", close(304 / 52.3, 5.8, 0.02))
check("VC firms +84% (p. 281)", close(1854 / 1008 - 1, 0.84, 0.005))
check("private > public in 2019 (Fig. 1a)", ratio[-1] > 1 and ratio[0] < 0.4)
check("late ~ public 2019 (p. 286)", close(late[-1] / T["public_raised"][-1], 0.886, 0.002))
check("CAGR private", close(vals["cagr_private"], 0.0864, 0.0005))
check("CAGR late", close(vals["cagr_late"], 0.1065, 0.0005))
check("CAGR public", close(vals["cagr_public"], 0.0104, 0.0005))
check("CAGR rounds", close(vals["cagr_rounds99"], 0.2249, 0.0005))

# ---- 2. Dilution and control -----------------------------------------------------------------
keepA = [1 - s / 100 for s in T["stake_A"]]
keepAC = [(1 - a / 100) * (1 - c / 100) for a, c in zip(T["stake_A"], T["stake_C"])]
roundA = [pre * s / (100 - s) for pre, s in zip(T["seriesA_pre"], T["stake_A"])]
roundC = [pre * s / (100 - s) for pre, s in zip(T["seriesC_pre"], T["stake_C"])]
vals.update({
    "keepA": keepA, "keepA_ratio": keepA[-1] / keepA[0], "keepAC": keepAC,
    "keepAC_ratio": keepAC[-1] / keepAC[0], "roundA": roundA, "roundC": roundC,
    "postA": [pre + r for pre, r in zip(T["seriesA_pre"], roundA)],
    "valA_growth": T["seriesA_pre"][-1] / T["seriesA_pre"][0] - 1,
    "valC_growth": T["seriesC_pre"][-1] / T["seriesC_pre"][0] - 1,
})
check("retain 30% more equity after Series A (abstract)", close(keepA[-1] / keepA[0] - 1, 0.30, 0.01))
check("A and C combined", close(keepAC[-1] / keepAC[0], 1.509, 0.002))
check("Series A pre-money +231% (p. 287)", round(100 * vals["valA_growth"]) == 231)
check("Series C pre-money +230% (p. 287)", round(100 * vals["valC_growth"]) == 230)
check("implied Series A round 2002", close(roundA[0], 8.77, 0.01))
check("implied Series A round 2019", close(roundA[-1], 14.61, 0.01))
check("implied Series C round 2002", close(roundC[0], 21.67, 0.01))
check("implied Series C round 2019", close(roundC[-1], 41.01, 0.01))

# ---- 3. Price vs quantity (supply shift) -------------------------------------------------------
qidx = [100 * p / T["private_raised"][0] for p in T["private_raised"]]
pidxA = [100 * v / T["seriesA_pre"][0] for v in T["seriesA_pre"]]
pidxC = [100 * v / T["seriesC_pre"][0] for v in T["seriesC_pre"]]
vals.update({"qidx": qidx, "pidxA": pidxA, "pidxC": pidxC,
             "dry_x": 233 / 122.6, "dry_years": 233 / 52.3})
check("quantity and price both up", qidx[-1] > 400 and pidxA[-1] > 330 and pidxC[-1] > 330)
check("dry powder ~1.9x", close(vals["dry_x"], 1.90, 0.005))

# ---- 4. IPO cost stack (per $100 of offer value) ----------------------------------------------
fee, underpricing = 0.07, 0.17          # p. 277: 7% spread; 17% first-day return 2001-2020
net = 100 * (1 - fee)
after = 100 * (1 + underpricing)
vals.update({"ipo_net": net, "ipo_after": after,
             "ipo_cost_over_proceeds": (after - net) / 100,
             "ipo_cost_over_after": (after - net) / after})
check("IPO net proceeds 93", close(net, 93, 1e-9))
check("IPO cost 24% of proceeds", close(vals["ipo_cost_over_proceeds"], 0.24, 1e-9))
check("IPO cost 20.5% of after-market value", close(vals["ipo_cost_over_after"], 0.2051, 0.0001))

# ---- 5. Private discount -> implied cost of equity (Gordon growth; illustrative r_pub, g) -----


def r_private(r_pub, g, d):
    """Cost of equity that prices a perpetuity growing at g at a discount d to the public value."""
    return g + (r_pub - g) / (1 - d)


vals.update({"r15": r_private(0.10, 0.04, 0.15), "r30": r_private(0.10, 0.04, 0.30)})
check("discount 15% -> 11.06%", close(vals["r15"], 0.1106, 0.0001))
check("discount 30% -> 12.57%", close(vals["r30"], 0.1257, 0.0001))

# ---- 6. Fund economics: PME and fee wedge (illustrative waterfall) ----------------------------


def pme_excess(pme, years=5.0):
    """Annualized excess return implied by a PME over an assumed effective duration (illustrative)."""
    return pme ** (1 / years) - 1


def lp_multiple(gross, commit=100.0, fee_rate=0.02, life=10, carry=0.20):
    """Net LP multiple: fees on committed capital, no hurdle, carry on profit over commitment."""
    invested = commit * (1 - fee_rate * life)
    value = invested * gross
    profit = max(value - commit, 0.0)
    return (value - carry * profit) / commit


vals.update({"pme_1996": pme_excess(4.17), "pme_0714": pme_excess(1.26), "pme_bo": pme_excess(1.18),
             "lp_25": lp_multiple(2.5), "lp_15": lp_multiple(1.5)})
check("PME 1.26 -> 4.7%/yr", close(vals["pme_0714"], 0.0473, 0.0001))
check("PME 1.18 -> 3.4%/yr", close(vals["pme_bo"], 0.0337, 0.0001))
check("PME 4.17 -> 33%/yr", close(vals["pme_1996"], 0.3305, 0.0001))
check("gross 2.5x -> net 1.8x", close(vals["lp_25"], 1.8, 1e-9))
check("gross 1.5x -> net 1.16x", close(vals["lp_15"], 1.16, 1e-9))

# ---- 7. Other text figures -------------------------------------------------------------------
vals.update({
    "ipo_count_drop": 113 / 436 - 1, "kw_cents": 78.0 + 19.9,
    "ipo_age_up": 6.3 / 3.83 - 1, "ipo_raised_up": 148.7 / 80.7 - 1,
    "pension_prem_2001": 12 - 5.2, "pension_prem_2020": 12 - 1.5,
    "listing_issuance_term": 0.25 * vals["ipo_cost_over_after"],
})
check("IPO counts -74%", close(vals["ipo_count_drop"], -0.741, 0.001))
check("Kim-Weisbach 97.9 cents", close(vals["kw_cents"], 97.9, 1e-9))
check("IPO age +64%", close(vals["ipo_age_up"], 0.645, 0.001))
check("pre-IPO raised +84%", close(vals["ipo_raised_up"], 0.843, 0.001))
check("issuance term 5.1%", close(vals["listing_issuance_term"], 0.0513, 0.0001))

# ---- Figures ---------------------------------------------------------------------------------


def style(ax, ylabel):
    ax.spines[["top", "right"]].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(INK2)
    ax.tick_params(colors=INK2, labelsize=9)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.set_ylabel(ylabel, color=INK2, fontsize=9)


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=300)
    plt.close(fig)


plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})

# F1: private (early + late) vs public capital raised
fig, ax = plt.subplots(figsize=(6.4, 3.4))
x = range(len(YEARS))
w = 0.36
ax.bar([i - w / 2 - 0.01 for i in x], late, w, color=BLUE, label="Private, late stage (C+)")
ax.bar([i - w / 2 - 0.01 for i in x], early, w, bottom=late, color=AQUA, label="Private, early stage",
       edgecolor="white", linewidth=1)
ax.bar([i + w / 2 + 0.01 for i in x], T["public_raised"], w, color=ORANGE, label="Public: IPOs + SEOs")
for i in x:
    ax.text(i - w / 2, T["private_raised"][i] + 2, f"{T['private_raised'][i]:.1f}", ha="center",
            fontsize=8, color=INK)
    ax.text(i + w / 2, T["public_raised"][i] + 2, f"{T['public_raised'][i]:.1f}", ha="center",
            fontsize=8, color=INK)
ax.set_xticks(list(x), [str(y) for y in YEARS])
style(ax, "$ billion (2012 dollars)")
ax.legend(frameon=False, fontsize=8, loc="upper left")
save(fig, "f1-private-vs-public.png")

# F2: founder-friendly terms
fig, ax = plt.subplots(figsize=(6.4, 3.4))
series = [("Equity sold in Series A", T["stake_A"], BLUE),
          ("Equity sold in Series C", T["stake_C"], ORANGE),
          ("Series A boards VC-controlled", T["vc_board_A"], AQUA)]
for name, ys, c in series:
    ax.plot(YEARS, ys, color=c, linewidth=2, marker="o", markersize=5, label=name)
    ax.text(YEARS[-1] + 0.4, ys[-1], f"{ys[-1]:g}%", va="center", fontsize=8, color=INK)
ax.text(2017.0, 4.0, "board value is 2017", fontsize=7, color=INK2)
ax.set_xticks(YEARS)
ax.set_xlim(2001, 2021.5)
ax.set_ylim(0, 50)
style(ax, "percent")
ax.legend(frameon=False, fontsize=8, loc="upper right")
save(fig, "f2-founder-terms.png")

# F3: growth indices (log scale, 2002 = 100)
fig, ax = plt.subplots(figsize=(6.4, 3.4))
idx = [("PE growth-equity investments", T["growth_equity"], AQUA),
       ("Capital raised by VC-backed start-ups", T["private_raised"], BLUE),
       ("Capital raised in IPOs + SEOs", T["public_raised"], ORANGE)]
for name, ys, c in idx:
    v = [100 * y / ys[0] for y in ys]
    ax.plot(YEARS, v, color=c, linewidth=2, marker="o", markersize=5, label=name)
    ax.text(YEARS[-1] + 0.4, v[-1], f"{v[-1]:.0f}", va="center", fontsize=8, color=INK)
ax.set_yscale("log")
ax.set_yticks([50, 100, 200, 400, 800], ["50", "100", "200", "400", "800"])
ax.set_xticks(YEARS)
ax.set_xlim(2001, 2021.5)
style(ax, "index, 2002 = 100 (log scale)")
ax.legend(frameon=False, fontsize=8, loc="upper left")
save(fig, "f3-growth-indices.png")

# F4: price vs quantity path
fig, ax = plt.subplots(figsize=(6.4, 3.4))
for name, p, c in [("Series A pre-money", pidxA, BLUE), ("Series C pre-money", pidxC, ORANGE)]:
    ax.plot(qidx, p, color=c, linewidth=2, marker="o", markersize=5, label=name)
for i, yr in enumerate(YEARS):
    ax.annotate(str(yr), (qidx[i], pidxA[i]), textcoords="offset points", xytext=(5, -11),
                fontsize=7, color=INK2)
style(ax, "valuation index, 2002 = 100")
ax.set_xlabel("quantity index: capital raised by VC-backed start-ups, 2002 = 100", color=INK2,
              fontsize=9)
ax.legend(frameon=False, fontsize=8, loc="upper left")
save(fig, "f4-price-quantity.png")

# F5: private discount -> cost-of-equity gap
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ds = [i / 100 for i in range(0, 41)]
ax.axvspan(15, 30, color="#f2f2f2", zorder=0)
ax.text(22.5, 4.9, "Officer (2007):\n15–30% discount", ha="center", fontsize=8, color=INK2)
for spread, c in [(0.04, BLUE), (0.06, ORANGE), (0.08, AQUA)]:
    gap = [100 * (r_private(0.04 + spread, 0.04, d) - (0.04 + spread)) for d in ds]
    ax.plot([100 * d for d in ds], gap, color=c, linewidth=2, label=f"r − g = {100 * spread:.0f}%")
    ax.text(40.6, gap[-1], f"{gap[-1]:.1f}", va="center", fontsize=8, color=INK)
ax.set_xlim(0, 43)
style(ax, "cost-of-equity gap, percentage points")
ax.set_xlabel("private valuation discount d (%)", color=INK2, fontsize=9)
ax.legend(frameon=False, fontsize=8, loc="upper left")
save(fig, "f5-discount-cost-of-equity.png")

# F6: fee wedge
fig, ax = plt.subplots(figsize=(6.4, 3.4))
gs = [1 + i / 20 for i in range(0, 41)]
ax.plot(gs, gs, color=INK2, linewidth=1.2, linestyle="--", label="no fees (net = gross)")
ax.plot(gs, [lp_multiple(g) for g in gs], color=BLUE, linewidth=2, label="2% fee, 20% carry")
ax.annotate("gross 2.5× → net 1.8×", (2.5, 1.8), textcoords="offset points", xytext=(8, -14),
            fontsize=8, color=INK)
ax.plot([2.5], [1.8], marker="o", color=BLUE, markersize=5)
style(ax, "LP net multiple of committed capital")
ax.set_xlabel("gross multiple on invested capital", color=INK2, fontsize=9)
ax.legend(frameon=False, fontsize=8, loc="upper left")
save(fig, "f6-fee-wedge.png")

if __name__ == "__main__":
    for k, v in vals.items():
        if isinstance(v, list):
            print(k, [round(x, 4) for x in v])
        else:
            print(k, round(v, 4))
    print(f"PASS {checks} checks")
