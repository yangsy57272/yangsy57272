#!/usr/bin/env python3
"""Build the explanatory figures (Fig. 01 and Fig. 03 to Fig. 05; Fig. 02 is in build_brand.py) for the profile README.

Each figure shows only what its source states:
  Fig. 01  TrueDraft, end to end          TrueDraft README (github.com/yangsy57272/TrueDraft)
  Fig. 03  HiMCM 2025 baseline sweep      Team paper, sections 4.1, 5.2 and 6
  Fig. 04  HiMCM 2024 lifecycle model     Team paper, summary sheet and contents
  Fig. 05  ScentSense five-frame vote     yangsy57272.github.io, ScentSense project text

Fig. 04's generation-overlap chart and Fig. 05's frame sequence are labelled as
illustrations in the figures themselves; their shapes are computed, not drawn by hand.

Uses the fonts, tokens and helpers of build_brand.py; same requirements.
Run:  python3 scripts/build_figures.py
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_brand import THEMES, Face, fmt, load_faces, write  # noqa: E402

F: dict[str, Face] = {}


def frame(t: dict, w: int, h: int, title: str, desc: str, label: str, right: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc>',
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="20" fill="{t["surface"]}" '
        f'stroke="{t["border"]}"/>',
        F["mono_md"].text(label, 13, 64, 68, t["accent"], 2),
        F["mono"].text(right, 13, w - 64, 68, t["muted"], 0.4, "end"),
    ]


def line(x1, y1, x2, y2, color, width=1.0, dash: str | None = None, opacity: float = 1.0) -> str:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o = f' stroke-opacity="{opacity}"' if opacity < 1 else ""
    return (f'<path d="M{fmt(x1)} {fmt(y1)}L{fmt(x2)} {fmt(y2)}" stroke="{color}" '
            f'stroke-width="{width}"{d}{o} fill="none"/>')


def arrow(x, y, color, direction="right", size=6.0) -> str:
    s = size
    pts = {"right": [(x - s, y - s * .7), (x, y), (x - s, y + s * .7)],
           "down": [(x - s * .7, y - s), (x, y), (x + s * .7, y - s)]}[direction]
    return (f'<path d="M{fmt(pts[0][0])} {fmt(pts[0][1])}L{fmt(pts[1][0])} {fmt(pts[1][1])}'
            f'L{fmt(pts[2][0])} {fmt(pts[2][1])}" stroke="{color}" stroke-width="1.5" fill="none" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def chip(t, x, y, label, *, highlight=False, size=13, pad=14, h=34) -> tuple[str, float]:
    w = F["mono"].width(label, size) + 2 * pad
    stroke = t["accent"] if highlight else t["border"]
    return (f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{h}" rx="{h / 2}" '
            f'fill="{t["surface"]}" stroke="{stroke}"/>'
            + F["mono"].text(label, size, x + pad, y + h / 2 + size * 0.36,
                             t["accent"] if highlight else t["text"]), w)


# ---------------------------------------------------------------- Fig. 01
def fig_truedraft(t: dict) -> str:
    W, H = 1200, 420
    out = frame(t, W, H, "TrueDraft, end to end",
                "Six steps from a student's profile to finished essays: profile, majors, colleges, "
                "fit, plan and essays. College figures come from the Common Data Set and U.S. "
                "Department of Education data. An optional AI coach asks for consent, quotes the "
                "student's own sentences and never writes the essay.",
                "FIG. 01 — TRUEDRAFT, END TO END", "every number links to its source")
    xs = [120 + i * 192 for i in range(6)]
    y = 214
    steps = [
        ("Profile", "courses, activities,", "or a pasted CV"),
        ("Majors", "a shortlist built", "from the profile"),
        ("Colleges", "1,573 U.S. colleges", "+ 5 more systems"),
        ("Fit", "Reach / Target / Safety", "with the evidence"),
        ("Plan", "deadlines, budgets,", "up to 3 tasks a day"),
        ("Essays", "prompts for 134", "colleges, versions"),
    ]
    out.append(line(xs[0], y, xs[-1], y, t["border"], 1.5))
    # sources rail over Colleges and Fit
    rail_y = 132
    out.append(line(xs[2] - 40, rail_y, xs[3] + 40, rail_y, t["accent"], 1, opacity=0.5))
    for x in (xs[2], xs[3]):
        out.append(line(x, rail_y, x, y - 30, t["accent"], 1, "2 4", 0.7))
    out.append(F["mono"].text("COMMON DATA SET · U.S. DEPT. OF EDUCATION", 11, (xs[2] + xs[3]) / 2,
                              rail_y - 12, t["muted"], 1, "middle"))
    for i, (x, (name, a, b)) in enumerate(zip(xs, steps)):
        out += [
            F["mono"].text(f"{i + 1:02d}", 12, x, y - 20, t["accent"], 0.5, "middle"),
            f'<circle cx="{x}" cy="{y}" r="7" fill="{t["surface"]}" stroke="{t["accent"]}" stroke-width="2"/>',
            F["display"].text(name, 23, x, y + 44, t["ink"], -0.4, "middle"),
            F["mono"].text(a, 12, x, y + 68, t["muted"], 0, "middle"),
            F["mono"].text(b, 12, x, y + 86, t["muted"], 0, "middle"),
        ]
    # optional AI coach, branching from Essays
    bx, by, bw, bh = 850, 332, 286, 54
    out += [
        line(xs[5], y + 96, xs[5], by, t["accent"], 1, "2 4"),
        f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="none" '
        f'stroke="{t["accent"]}" stroke-opacity="0.6" stroke-dasharray="3 3"/>',
        F["mono_md"].text("OPTIONAL AI COACH", 11, bx + 16, by + 22, t["accent"], 1.2),
        F["mono"].text("asks consent · quotes your sentences", 11.5, bx + 16, by + 41, t["text"]),
        F["mono"].text("Deadlines are filled in only when two official", 12, 64, 352, t["muted"]),
        F["mono"].text("publications agree. AI never writes the essay.", 12, 64, 372, t["muted"]),
        "</svg>\n",
    ]
    return "".join(out)


# ---------------------------------------------------------------- Fig. 03
def fig_sweep(t: dict) -> str:
    W, H = 1200, 470
    out = frame(t, W, H, "Sweeping a floor, responder by responder",
                "The baseline office floor from the HiMCM 2025 paper on a 2 metre grid: three rooms "
                "on each side of a hallway with an exit at each end. Responder A starts at the left "
                "exit and clears rooms 1, 2 and 3 in 28 seconds; responder B starts at the right "
                "exit and clears rooms 6, 5 and 4 in 30 seconds. The floor is confirmed clear at "
                "34 seconds.",
                "FIG. 03 — SWEEPING A FLOOR, RESPONDER BY RESPONDER", "HiMCM 2025 · FINALIST")
    T, x0, y0 = 46, 80, 132          # tile size; top-left of the 9 x 6 plan

    def c(x: float, y: float):        # centre of tile (x, y), 1-indexed, y counted from the bottom
        return x0 + (x - 0.5) * T, y0 + (6 - y + 0.5) * T

    # grid
    dots = "".join(f'<circle cx="{fmt(c(x, y)[0])}" cy="{fmt(c(x, y)[1])}" r="1.4"/>'
                   for x in range(1, 10) for y in range(1, 7))
    out.append(f'<g fill="{t["silver"]}">{dots}</g>')
    # exits at (1, 4) and (9, 4)
    for ex in (1, 9):
        cx, cy = c(ex, 4)
        out.append(f'<rect x="{fmt(cx - T / 2 + 4)}" y="{fmt(cy - T / 2 + 4)}" width="{T - 8}" '
                   f'height="{T - 8}" rx="4" fill="{t["accent"]}" fill-opacity="0.12" '
                   f'stroke="{t["accent"]}" stroke-opacity="0.6"/>')
    # walls, with a door gap at tiles 3, 5 and 7 on both hallway walls
    ink, wall = t["ink"], 2.4
    xr, yb = x0 + 9 * T, y0 + 6 * T
    hall_top, hall_bot = y0 + 2 * T, y0 + 4 * T
    segs = [f"M{x0} {y0}H{xr}V{yb}H{x0}Z",
            f"M{x0 + 3 * T} {y0}V{hall_top}M{x0 + 6 * T} {y0}V{hall_top}",
            f"M{x0 + 3 * T} {hall_bot}V{yb}M{x0 + 6 * T} {hall_bot}V{yb}"]
    for wy in (hall_top, hall_bot):
        xs = [x0]
        for door in (3, 5, 7):
            mid = x0 + (door - 0.5) * T
            xs += [mid - T * 0.32, mid + T * 0.32]
        xs.append(xr)
        segs += [f"M{fmt(xs[i])} {wy}H{fmt(xs[i + 1])}" for i in range(0, len(xs), 2)]
    out.append(f'<path d="{"".join(segs)}" stroke="{ink}" stroke-width="{wall}" fill="none" '
               f'stroke-linecap="square"/>')
    for wy in (hall_top, hall_bot):
        for door in (3, 5, 7):
            mid = x0 + (door - 0.5) * T
            out.append(line(mid - T * 0.32, wy, mid + T * 0.32, wy, t["accent"], 3, opacity=0.35))
    # room numbers (top 1-3, bottom 4-6, as in the paper)
    for i, (rx, ry) in enumerate([(0, 0), (3, 0), (6, 0), (0, 4), (3, 4), (6, 4)]):
        out.append(F["mono"].text(str(i + 1), 12, x0 + rx * T + 8, y0 + ry * T + 18, t["muted"]))
    # routes from section 5.2
    a = [(1, 4), (3, 4), (3, 5.5), (3, 4), (5, 4), (5, 5.5), (5, 4), (7, 4), (7, 5.5)]
    b = [(9, 4), (9, 3), (7, 3), (7, 1.5), (7, 3), (5, 3), (5, 1.5), (5, 3), (3, 3), (3, 1.5)]
    for pts, dash in ((a, None), (b, "6 5")):
        d = "M" + "L".join(f"{fmt(c(*p)[0])} {fmt(c(*p)[1])}" for p in pts)
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<path d="{d}" stroke="{t["accent"]}" stroke-width="2.2" fill="none" '
                   f'stroke-linejoin="round" stroke-linecap="round"{extra}/>')
        sx, sy = c(*pts[0])
        ex, ey = c(*pts[-1])
        out.append(f'<circle cx="{fmt(sx)}" cy="{fmt(sy)}" r="5.5" fill="{t["accent"]}"/>')
        out.append(f'<circle cx="{fmt(ex)}" cy="{fmt(ey)}" r="5.5" fill="{t["surface"]}" '
                   f'stroke="{t["accent"]}" stroke-width="2"/>')
    out.append(F["mono_md"].text("A", 13, x0 - 22, c(1, 4)[1] + 5, t["accent"]))
    out.append(F["mono_md"].text("B", 13, xr + 12, c(9, 4)[1] + 5, t["accent"]))
    out.append(F["mono"].text("2 m grid · exits at (1, 4) and (9, 4)", 11, x0, yb + 30, t["muted"]))
    # right-hand panel
    px = 600
    out.append(F["mono"].text("BASELINE · ONE-STORY OFFICE", 11, px, 150, t["muted"], 1.2))
    for i, (name, rooms, secs, dash) in enumerate((("Responder A", "rooms 1 → 2 → 3", "28 s", None),
                                                    ("Responder B", "rooms 6 → 5 → 4", "30 s", "6 5"))):
        yy = 192 + i * 36
        out.append(line(px, yy - 5, px + 30, yy - 5, t["accent"], 2.2, dash))
        out.append(F["sans"].text(name, 16, px + 44, yy, t["ink"]))
        out.append(F["mono"].text(rooms, 13, px + 190, yy, t["text"]))
        out.append(F["mono"].text(secs, 13, W - 64, yy, t["text"], 0, "end"))
    out += [
        line(px, 262, W - 64, 262, t["border"]),
        F["display"].text("34 s", 56, px - 3, 334, t["ink"], -1.5),
        F["mono"].text("until the whole floor is", 13, px + 150, 312, t["muted"]),
        F["mono"].text("confirmed clear", 13, px + 150, 332, t["muted"]),
        F["mono_md"].text("THE REFINED MODEL ADDS", 11, px, 382, t["accent"], 1.2),
        F["mono"].text("smoke-driven visibility decay · moving occupants", 13, px, 406, t["text"]),
        F["mono"].text("hazards that spread over time · diagonal steps", 13, px, 428, t["text"]),
        "</svg>\n",
    ]
    return "".join(out)


# ---------------------------------------------------------------- Fig. 04
def fig_lifecycle(t: dict) -> str:
    W, H = 1200, 470
    out = frame(t, W, H, "What computing leaves behind",
                "The HiMCM 2024 model splits the life of high-performance computing hardware into "
                "four stages: manufacturing, transportation, usage and end of life, each with its "
                "own emission model. In the usage stage, CPU, GPU and RAM power are modelled as "
                "moving averages so that chip generations overlap as hardware is replaced. Outputs "
                "are carbon dioxide emissions and water use, projected to 2030.",
                "FIG. 04 — WHAT COMPUTING LEAVES BEHIND", "HiMCM 2024 · TEAM PAPER")
    stages = [("Manufacturing", "material emission model"), ("Transportation", "transport emission model"),
              ("Usage", "power + cooling energy"), ("End of life", "end-of-life model")]
    bw, gap, by, bh = 238, 40, 108, 86
    for i, (name, sub) in enumerate(stages):
        x = 64 + i * (bw + gap)
        hi = i == 2
        out += [
            f'<rect x="{x}" y="{by}" width="{bw}" height="{bh}" rx="12" fill="{t["surface"]}" '
            f'stroke="{t["accent"] if hi else t["border"]}" stroke-width="{1.5 if hi else 1}"/>',
            F["mono"].text(f"0{i + 1}", 11, x + 18, by + 26, t["accent"], 0.5),
            F["display"].text(name, 21, x + 18, by + 54, t["ink"], -0.3),
            F["mono"].text(sub, 11.5, x + 18, by + 74, t["muted"]),
        ]
        if i < 3:
            ax = x + bw + gap / 2
            out += [line(ax - 12, by + bh / 2, ax + 10, by + bh / 2, t["silver"], 1.5),
                    arrow(ax + 11, by + bh / 2, t["silver"])]
    # usage, expanded
    ux = 64 + 2 * (bw + gap) + bw / 2
    out += [line(ux, by + bh, ux, 236, t["accent"], 1, "2 4"),
            line(64, 236, W - 64, 236, t["border"]),
            F["mono_md"].text("USAGE, IN DETAIL", 11, 64, 272, t["accent"], 1.2),
            F["sans"].text("CPU, GPU and RAM power are modelled as moving", 16, 64, 304, t["text"]),
            F["sans"].text("averages, so old and new chip generations overlap", 16, 64, 328, t["text"]),
            F["sans"].text("while large systems are gradually replaced.", 16, 64, 352, t["text"])]
    # stacked shares of three generations (logistic handovers), clearly marked as illustrative
    cx0, cx1, cy0, cy1 = 640, W - 64, 262, 382
    n = 80

    def s(u, mid, k=9.0):
        return 1 / (1 + math.exp(-k * (u - mid)))

    def band(lo_fn, hi_fn):
        top = [(cx0 + (cx1 - cx0) * i / n, cy1 - (cy1 - cy0) * hi_fn(i / n)) for i in range(n + 1)]
        bot = [(cx0 + (cx1 - cx0) * i / n, cy1 - (cy1 - cy0) * lo_fn(i / n)) for i in range(n, -1, -1)]
        return "M" + "L".join(f"{fmt(x)} {fmt(y)}" for x, y in top + bot) + "Z"

    g2, g3 = (lambda u: s(u, 0.3)), (lambda u: s(u, 0.72))
    layers = [(lambda u: 0.0, lambda u: 1 - g2(u), 0.22),          # generation n
              (lambda u: 1 - g2(u), lambda u: 1 - g3(u), 0.45),    # generation n + 1
              (lambda u: 1 - g3(u), lambda u: 1.0, 0.8)]           # generation n + 2
    for lo, hi, op in layers:
        out.append(f'<path d="{band(lo, hi)}" fill="{t["accent"]}" fill-opacity="{op}"/>')
    out += [F["mono"].text("gen n", 11, cx0 + 10, cy1 - 12, t["ink"]),
            F["mono"].text("n + 1", 11, (cx0 + cx1) / 2 - 18, cy1 - 12, t["ink"]),
            F["mono"].text("n + 2", 11, cx1 - 10, cy0 + 20, t["surface"], 0, "end"),
            F["mono"].text("share of installed hardware · illustration", 11, cx0, cy1 + 22, t["muted"]),
            F["mono"].text("time →", 11, cx1, cy1 + 22, t["muted"], 0, "end"),
            line(64, 416, W - 64, 416, t["border"]),
            F["mono"].text("Outputs: CO₂ emissions and water use, projected to 2030", 12, 64, 442, t["text"]),
            F["mono"].text("linear + polynomial regression · moving averages", 12, W - 64, 442, t["muted"], 0, "end"),
            "</svg>\n"]
    return "".join(out)


# ---------------------------------------------------------------- Fig. 05
RAW = "aabaacaababbcbbabbbb"   # illustrative per-frame predictions


def vote(raw: str, window: int = 5) -> str:
    """Switch output only when one class holds a majority of the last `window` frames."""
    out, cur = [], raw[0]
    for i in range(len(raw)):
        win = raw[max(0, i - window + 1): i + 1]
        best = max(set(win), key=win.count)
        if win.count(best) > window // 2 and best != cur:
            cur = best
        out.append(cur)
    return "".join(out)


def changes(seq: str) -> int:
    return sum(a != b for a, b in zip(seq, seq[1:]))


def glyph(t, kind: str, x: float, y: float, r: float = 8) -> str:
    if kind == "a":
        return f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{r}" fill="{t["accent"]}"/>'
    if kind == "b":
        return (f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{r - 1}" fill="none" stroke="{t["accent"]}" '
                f'stroke-width="2.2"/>')
    return (f'<rect x="{fmt(x - r + 1.5)}" y="{fmt(y - r + 1.5)}" width="{fmt(2 * r - 3)}" '
            f'height="{fmt(2 * r - 3)}" rx="2" fill="{t["muted"]}"/>')


def fig_scentsense(t: dict) -> str:
    W, H = 1200, 470
    out_seq = vote(RAW)
    assert changes(out_seq) == 1, out_seq  # the figure's point: one switch instead of many
    out = frame(t, W, H, "ScentSense: five-frame vote",
                "A camera feeds an expression model (EfficientNet-B0) on a Raspberry Pi, which "
                "drives one of four scent channels. Predictions can change from frame to frame, so "
                f"the software votes across five frames before switching. In this illustration the "
                f"raw predictions change {changes(RAW)} times over twenty frames; after the vote the "
                "output changes once.",
                "FIG. 05 — SCENTSENSE, FIVE-FRAME VOTE", "RASPBERRY PI · EFFICIENTNET-B0")
    # pipeline
    x, y = 64, 102
    for i, (label, hi) in enumerate((("camera", False), ("expression model", False),
                                     ("vote over 5 frames", True), ("1 of 4 scent channels", False))):
        svg, w = chip(t, x, y, label, highlight=hi)
        out.append(svg)
        x += w
        if i < 3:
            out += [line(x + 8, y + 17, x + 34, y + 17, t["silver"], 1.5), arrow(x + 35, y + 17, t["silver"])]
            x += 44
    # timeline
    fx0, step = 290, 42.5
    rows = (("per-frame prediction", RAW, 222), ("after the vote", out_seq, 318))
    for i in range(len(RAW)):
        fx = fx0 + i * step
        out.append(line(fx, 196, fx, 344, t["faint"], 1))
    # bracket the five frames whose vote flips the output
    sw = next(i for i in range(1, len(out_seq)) if out_seq[i] != out_seq[i - 1])
    wx0, wx1 = fx0 + (sw - 4) * step - 14, fx0 + sw * step + 14
    out += [f'<rect x="{fmt(wx0)}" y="204" width="{fmt(wx1 - wx0)}" height="36" rx="18" fill="none" '
            f'stroke="{t["accent"]}" stroke-opacity="0.55" stroke-dasharray="3 3"/>',
            F["mono"].text("5-frame window", 11, (wx0 + wx1) / 2, 194, t["accent"], 0, "middle")]
    for label, seq, yy in rows:
        out.append(F["mono"].text(label, 13, 64, yy + 5, t["text"]))
        out += [glyph(t, k, fx0 + i * step, yy) for i, k in enumerate(seq)]
        n = changes(seq)
        out.append(F["mono"].text(f"{n} change{'s' if n != 1 else ''}", 11, 64, yy + 24, t["muted"]))
    # where the output switches
    sx = fx0 + (sw - 0.5) * step
    out += [line(sx, 290, sx, 346, t["accent"], 1.2, "2 3"),
            F["mono"].text("scent switches once", 11, sx + 8, 362, t["accent"])]
    # legend + footer
    lx = W - 64
    for k, name in (("c", "class c"), ("b", "class b"), ("a", "class a")):
        w = F["mono"].width(name, 11)
        out.append(F["mono"].text(name, 11, lx, 160, t["muted"], 0, "end"))
        out.append(glyph(t, k, lx - w - 12, 156, 5.5))
        lx -= w + 40
    out += [line(64, 396, W - 64, 396, t["border"]),
            F["mono"].text("Illustrative frames, voted by majority of the last five.", 12, 64, 424, t["muted"]),
            F["mono"].text("8 enclosure iterations · bought by Zhuqiao Primary School", 12, W - 64, 424,
                           t["text"], 0, "end"),
            "</svg>\n"]
    return "".join(out)


def main() -> None:
    F.update(load_faces())
    builders = {"truedraft-flow": fig_truedraft, "himcm-2025-sweep": fig_sweep,
                "himcm-2024-lifecycle": fig_lifecycle, "scentsense-vote": fig_scentsense}
    for name, build in builders.items():
        for theme, t in THEMES.items():
            write(f"assets/figures/{name}-{theme}.svg", build(t))


if __name__ == "__main__":
    main()
