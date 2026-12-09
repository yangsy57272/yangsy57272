#!/usr/bin/env python3
"""Build the static brand assets for the profile README.

Outputs (light and dark variant of each):
  assets/brand/monogram-{light,dark}.svg    WY mark on the 3-row lattice
  assets/brand/avatar.svg                   square avatar version of the mark
  assets/banner/hero-{light,dark}.svg       README hero banner
  assets/signature/no-three-in-line-{light,dark}.svg   signature figure
  assets/icons/*.svg                        toolkit category glyphs

Text is converted to outlines, so the SVGs render identically on every
platform (GitHub serves README SVGs as images and loads no web fonts). Only
the build needs the fonts; the committed SVGs are self-contained.

Fonts (all SIL Open Font License):
  Inter / Inter Display   https://rsms.me/inter/
  JetBrains Mono          https://www.jetbrains.com/lp/mono/
  Source Serif 4          https://github.com/adobe-fonts/source-serif
Point FONT_DIR_* below at local copies, or set them via environment variables.

Requires: pip install fonttools brotli uharfbuzz
Run:      python3 scripts/build_brand.py
"""
from __future__ import annotations

import math
import os
from io import BytesIO
from itertools import combinations
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
INTER = Path(os.environ.get("FONT_DIR_INTER", "/usr/share/fonts/opentype/inter"))
MONO = Path(os.environ.get("FONT_DIR_MONO", "/usr/share/fonts/truetype/jetbrains-mono"))
SERIF = Path(os.environ.get("FONT_DIR_SERIF", "fonts/source-serif-4"))

# ---------------------------------------------------------------- design tokens
THEMES = {
    "light": dict(
        surface="#FAFAFB", border="#E3E6EA", ink="#0B0D10", text="#2E333A",
        muted="#68707B", silver="#B3BAC4", faint="#E9ECF0", accent="#4467A1",
    ),
    "dark": dict(
        surface="#0A0C0F", border="#232830", ink="#F2F3F5", text="#C5CAD2",
        muted="#8C939E", silver="#4B525C", faint="#171B21", accent="#8EAEE0",
    ),
}

# The construction proved in the paper (Proposition 5.2): rows y = 0, 1, 2.
UNIVERSAL = {0: (1, 2), 1: (0, 2), 2: (0, 1)}
# Extremal configurations up to symmetry, N(n), 3 <= n <= 20 (paper, Table 1;
# re-derived by scripts/verify_no_three_in_line.py).
N_TABLE = [1, 17, 98, 408, 1234, 3226, 7250, 14980, 28361, 50835, 86080,
           140252, 219574, 334068, 493468, 713016, 1007081, 1397685]


def fmt(v: float, places: int = 2) -> str:
    s = f"{v:.{places}f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def fmt1(v: float) -> str:
    return fmt(v, 1)


# ---------------------------------------------------------------- text outlines
class Face:
    def __init__(self, path: Path):
        font = TTFont(path)
        if font.flavor:  # woff/woff2 -> raw sfnt for HarfBuzz
            font.flavor = None
            buf = BytesIO()
            font.save(buf)
            font = TTFont(BytesIO(buf.getvalue()))
        buf = BytesIO()
        font.save(buf)
        self.hb_font = hb.Font(hb.Face(buf.getvalue()))
        self.upem = font["head"].unitsPerEm
        self.glyphs = font.getGlyphSet()
        self.order = font.getGlyphOrder()

    def width(self, s: str, size: float, tracking: float = 0.0) -> float:
        buf = hb.Buffer()
        buf.add_str(s)
        buf.guess_segment_properties()
        hb.shape(self.hb_font, buf, {"kern": True, "liga": True, "calt": False})
        return sum(p.x_advance for p in buf.glyph_positions) * size / self.upem + tracking * (len(s) - 1)

    def text(self, s: str, size: float, x: float, y: float, fill: str,
             tracking: float = 0.0, anchor: str = "start") -> str:
        buf = hb.Buffer()
        buf.add_str(s)
        buf.guess_segment_properties()
        hb.shape(self.hb_font, buf, {"kern": True, "liga": True, "calt": False})
        k = size / self.upem
        width = sum(p.x_advance for p in buf.glyph_positions) * k + tracking * (len(s) - 1)
        if anchor == "middle":
            x -= width / 2
        elif anchor == "end":
            x -= width
        pen = SVGPathPen(self.glyphs, ntos=fmt1)
        cx = x
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            name = self.order[info.codepoint]
            gx, gy = cx + pos.x_offset * k, y - pos.y_offset * k
            self.glyphs[name].draw(TransformPen(pen, (k, 0, 0, -k, gx, gy)))
            cx += pos.x_advance * k + tracking
        return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def load_faces() -> dict[str, Face]:
    return {
        "display": Face(INTER / "InterDisplay-SemiBold.otf"),
        "sans": Face(INTER / "Inter-Medium.otf"),
        "mono": Face(MONO / "JetBrainsMono-Regular.ttf"),
        "mono_md": Face(MONO / "JetBrainsMono-Medium.ttf"),
        "serif_it": Face(SERIF / "source-serif-4-latin-400-italic.woff2"),
    }


# ---------------------------------------------------------------- geometry
def line_through(p, q, box):
    """Clip the infinite line through p and q to box (x0, y0, x1, y1)."""
    (x1, y1), (x2, y2) = p, q
    x0, y0, xa, ya = box
    dx, dy = x2 - x1, y2 - y1
    ts = []
    for t in ([(x0 - x1) / dx, (xa - x1) / dx] if dx else []) + \
             ([(y0 - y1) / dy, (ya - y1) / dy] if dy else []):
        px, py = x1 + t * dx, y1 + t * dy
        if x0 - 1e-6 <= px <= xa + 1e-6 and y0 - 1e-6 <= py <= ya + 1e-6:
            ts.append(t)
    t0, t1 = min(ts), max(ts)
    return (x1 + t0 * dx, y1 + t0 * dy), (x1 + t1 * dx, y1 + t1 * dy)


def lattice(cols: int, x0: float, y_bottom: float, pitch_x: float, pitch_y: float,
            chosen: dict[int, tuple[int, ...]], t: dict, *, dot=2.6, pt=6.5,
            halo=True, lines=True, line_box=None, line_opacity=0.22, line_width=1.0,
            fade: str | None = None) -> str:
    """Draw a 3 x cols lattice; row y=0 is the bottom row, as in the paper."""
    def xy(c, r):
        return x0 + c * pitch_x, y_bottom - r * pitch_y

    out = []
    pts = [xy(c, r) for r, cs in chosen.items() for c in cs]
    if lines:
        box = line_box or (x0 - pitch_x / 2, y_bottom - 2 * pitch_y - pitch_y / 2,
                           x0 + (cols - 1) * pitch_x + pitch_x / 2, y_bottom + pitch_y / 2)
        segs = []
        for p, q in combinations(pts, 2):
            a, b = line_through(p, q, box)
            segs.append(f"M{fmt(a[0])} {fmt(a[1])}L{fmt(b[0])} {fmt(b[1])}")
        path = (f'<path d="{"".join(segs)}" stroke="{t["accent"]}" stroke-opacity="{line_opacity}" '
                f'stroke-width="{line_width}" fill="none"/>')
        out.append(f'<g mask="url(#{fade}y)"><g mask="url(#{fade})">{path}</g></g>' if fade else path)
    chosen_set = {(c, r) for r, cs in chosen.items() for c in cs}
    dots = []
    for r in range(3):
        for c in range(cols):
            if (c, r) not in chosen_set:
                x, y = xy(c, r)
                dots.append(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{dot}"/>')
    out.append(f'<g fill="{t["silver"]}">{"".join(dots)}</g>')
    for x, y in pts:
        if halo:
            out.append(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(pt * 1.9)}" fill="none" '
                       f'stroke="{t["accent"]}" stroke-opacity="0.28"/>')
        out.append(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{pt}" fill="{t["accent"]}"/>')
    return "".join(out)


def fade_mask(mid: str, box, left: float = 0.06, right: float = 0.55) -> str:
    """Mask that is opaque in the middle of box and fades out towards its edges."""
    x0, y0, x1, y1 = box
    return (f'<linearGradient id="{mid}h" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset="{left}" stop-color="#fff"/><stop offset="{right}" stop-color="#fff"/>'
            f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="{mid}v" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" '
            f'stop-opacity="0"/><stop offset="0.2" stop-color="#fff"/><stop offset="0.8" stop-color="#fff"/>'
            f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="{fmt(x0)}" y="{fmt(y0)}" width="{fmt(x1 - x0)}" '
            f'height="{fmt(y1 - y0)}"><rect x="{fmt(x0)}" y="{fmt(y0)}" width="{fmt(x1 - x0)}" '
            f'height="{fmt(y1 - y0)}" fill="url(#{mid}h)"/></mask>'
            f'<mask id="{mid}y" maskUnits="userSpaceOnUse" x="{fmt(x0)}" y="{fmt(y0)}" width="{fmt(x1 - x0)}" '
            f'height="{fmt(y1 - y0)}"><rect x="{fmt(x0)}" y="{fmt(y0)}" width="{fmt(x1 - x0)}" '
            f'height="{fmt(y1 - y0)}" fill="url(#{mid}v)"/></mask>')


# ---------------------------------------------------------------- monogram
# W and Y drawn as one ligature on a 3-row lattice: W = (0,2)(1,0)(2,2)(3,0)(4,2);
# its last stroke ends where Y's left arm begins. Every vertex is a lattice point.
MONO_W = [(0, 2), (1, 0), (2, 2), (3, 0), (4, 2)]
MONO_Y_LEFT = [(4, 2), (5, 1)]
MONO_Y_RIGHT = [(6, 2), (5, 1), (5, 0)]


def monogram_paths(x: float, y_top: float, ux: float, uy: float, color: str,
                   stroke: float, nodes: bool = True, node_r: float | None = None,
                   period: str | None = None) -> str:
    """The WY mark; `period` adds an accent full stop at lattice point (6, 0)."""
    def p(c, r):
        return fmt(x + c * ux), fmt(y_top + (2 - r) * uy)

    def poly(points):
        return "M" + "L".join(" ".join(p(*q)) for q in points)

    d = poly(MONO_W) + poly(MONO_Y_LEFT) + poly(MONO_Y_RIGHT)
    out = [f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{fmt(stroke)}" '
           f'stroke-linecap="round" stroke-linejoin="round"/>']
    if nodes:
        r = node_r or stroke * 1.05
        verts = {q for q in MONO_W + MONO_Y_LEFT + MONO_Y_RIGHT}
        out.append("".join(f'<circle cx="{p(*q)[0]}" cy="{p(*q)[1]}" r="{fmt(r)}" fill="{color}"/>'
                           for q in sorted(verts)))
    if period:
        r = node_r or stroke * 1.05
        cx, cy = p(6.9, 0)
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{fmt(r)}" fill="{period}"/>')
    return "".join(out)


def build_monogram(t: dict) -> str:
    body = monogram_paths(12, 14, 12, 12, t["ink"], 3.2, period=t["accent"])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 52" width="108" height="52" '
            f'role="img" aria-label="WY monogram">{body}</svg>\n')


def build_avatar() -> str:
    t = THEMES["dark"]
    mark = monogram_paths(76, 180, 52, 76, t["ink"], 15, node_r=14, period=t["accent"])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" '
            f'role="img" aria-label="WY monogram">'
            f'<rect width="512" height="512" fill="{t["surface"]}"/>{mark}</svg>\n')


# ---------------------------------------------------------------- banner
def build_banner(t: dict, f: dict[str, Face]) -> str:
    W, H = 1200, 440
    x0, px, py, yb = 790, 56, 62, 278          # 3 x 7 lattice, row y=0 at yb
    box = (x0 - 44, yb - 2 * py - 52, W - 24, yb + 52)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-labelledby="t d">'
        '<title id="t">Wendy Yang — Developer, Researcher, Builder</title>'
        '<desc id="d">I build at the intersection of computation, mathematics, and human '
        'experience. A WY monogram drawn on a three-row lattice sits beside six points placed '
        'so that no three lie on a line.</desc>',
        '<defs>'
        '<pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="12" cy="12" r="1" fill="{t["faint"]}"/></pattern>'
        '<linearGradient id="fade" x1="0" x2="1"><stop offset="0.3" stop-color="#fff" stop-opacity="0"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>'
        f'<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>'
        f'<clipPath id="c"><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="19"/></clipPath>'
        + fade_mask("lf", box, 0.04, 0.5) +
        '</defs>',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="20" fill="{t["surface"]}" '
        f'stroke="{t["border"]}"/>',
        f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#g)" mask="url(#m)"/></g>',
        monogram_paths(66, 54, 11, 13, t["ink"], 3, node_r=3.4, period=t["accent"]),
        f["mono"].text("yangsy57272.github.io", 13, W - 64, 79, t["muted"], 0.4, "end"),
        f["display"].text("Wendy Yang", 80, 60, 214, t["ink"], -2.6),
    ]
    x = 64
    for i, word in enumerate(["DEVELOPER", "RESEARCHER", "BUILDER"]):
        if i:
            parts.append(f["mono_md"].text("/", 16, x + 14, 258, t["accent"]))
            x += 40
        parts.append(f["mono_md"].text(word, 16, x, 258, t["text"], 2.4))
        x += len(word) * (16 * 0.6 + 2.4) - 2.4
    parts += [
        f["serif_it"].text("I build at the intersection of computation,", 30, 64, 326, t["text"]),
        f["serif_it"].text("mathematics, and human experience.", 30, 64, 364, t["text"]),
        lattice(7, x0, yb, px, py, UNIVERSAL, t, line_box=box, fade="lf", line_opacity=0.32),
    ]
    for r, lab in enumerate("ABC"):
        parts.append(f["mono"].text(lab, 13, x0 - 42, yb - r * py + 4.5, t["muted"]))
    parts += [
        f["mono"].text("(A + C) ∩ 2B = ∅", 14, x0 - 42, 364, t["muted"]),
        f["mono"].text("f(3, n) = min(2n, 6)", 14, W - 64, 364, t["muted"], 0, "end"),
        "</svg>\n",
    ]
    return "".join(parts)


# ---------------------------------------------------------------- signature figure
def build_signature(t: dict, f: dict[str, Face]) -> str:
    W, H = 1200, 640
    x0, px, py, yb, cols = 128, 74, 74, 312, 14
    box = (x0 - 44, yb - 2 * py - 56, W - 40, yb + 56)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-labelledby="t d">'
        '<title id="t">No three in a line on a 3 × n grid</title>'
        '<desc id="d">Six points on a three-row grid, one pair per row at columns {1,2}, {0,2} '
        'and {0,1}. All fifteen lines through pairs of points are drawn; none passes through a '
        'third point. Below: the four symmetric images of one configuration, and the number of '
        'extremal configurations up to symmetry for n = 3 to 20, from 1 to 1,397,685.</desc>',
        '<defs>' + fade_mask("lf", box, 0.03, 0.42) + '</defs>',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="20" fill="{t["surface"]}" '
        f'stroke="{t["border"]}"/>',
        f["mono_md"].text("FIG. 02 — NO THREE IN A LINE", 13, 64, 68, t["accent"], 2),
        f["mono"].text("f(3, n) = min(2n, 6)", 13, W - 64, 68, t["muted"], 0.4, "end"),
        lattice(cols, x0, yb, px, py, UNIVERSAL, t, dot=3, pt=8, line_box=box, fade="lf",
                line_opacity=0.34, line_width=1.1),
    ]
    for r, lab in enumerate("ABC"):
        parts.append(f["mono_md"].text(lab, 14, 72, yb - r * py + 5, t["muted"]))
    for c in range(cols):
        parts.append(f["mono"].text(str(c), 11, x0 + c * px, yb + 76, t["muted"], 0, "middle"))
    # the theorem's point: the construction never needs more than columns 0-2
    ax = x0 + 3 * px - 18
    parts += [
        f'<path d="M{ax} 124H{W - 64}" stroke="{t["border"]}" stroke-dasharray="2 4"/>',
        f["mono"].text("the same six points work for every n ≥ 3 →", 11, W - 64, 114, t["muted"], 0.6, "end"),
        f["mono"].text("A = {1, 2}   B = {0, 2}   C = {0, 1}", 13, 64, 428, t["text"]),
        f["mono"].text("A + C = {1, 2, 3}   2B = {0, 4}   (A + C) ∩ 2B = ∅", 13, W - 64, 428,
                       t["text"], 0, "end"),
        f'<path d="M64 452H{W - 64}" stroke="{t["border"]}"/>',
    ]
    # orbit thumbnails: an asymmetric configuration and its images under H, V, HV
    n = 5
    base = {0: (0, 1), 1: (3, 4), 2: (0, 2)}
    images = {
        "id": base,
        "H": {r: tuple(sorted(n - 1 - c for c in cs)) for r, cs in base.items()},
        "V": {2 - r: cs for r, cs in base.items()},
        "HV": {2 - r: tuple(sorted(n - 1 - c for c in cs)) for r, cs in base.items()},
    }
    parts.append(f["mono"].text("ORBIT UNDER G = {id, H, V, HV}", 11, 64, 492, t["muted"], 1.2))
    for i, (lab, cfg) in enumerate(images.items()):
        ox = 72 + i * 124
        parts.append(f'<rect x="{ox - 12}" y="{516}" width="{4 * 22 + 24}" height="{2 * 22 + 24}" rx="8" '
                     f'fill="none" stroke="{t["border"]}"/>')
        parts.append(lattice(n, ox, 516 + 12 + 44, 22, 22, cfg, t, dot=1.8, pt=4.2, halo=False,
                             lines=False))
        parts.append(f["mono"].text(lab, 11, ox + 44, 606, t["text"], 0, "middle"))
    # N(n) on a log scale
    parts.append(f["mono"].text("CONFIGURATIONS UP TO SYMMETRY, N(n) · LOG SCALE", 11, W - 64, 492,
                                t["muted"], 1.2, "end"))
    bw, gap, base_y, max_h = 16, 9, 584, 62
    bx0 = W - 64 - (len(N_TABLE) * (bw + gap) - gap)
    top = math.log10(N_TABLE[-1])
    bars = []
    for i, v in enumerate(N_TABLE):
        h = max(2.0, max_h * math.log10(v) / top)
        op = 0.35 + 0.65 * i / (len(N_TABLE) - 1)
        bars.append(f'<rect x="{fmt(bx0 + i * (bw + gap))}" y="{fmt(base_y - h)}" width="{bw}" '
                    f'height="{fmt(h)}" rx="2" fill="{t["accent"]}" fill-opacity="{fmt(op)}"/>')
    parts.append("".join(bars))
    parts += [
        f["mono"].text("n = 3 · 1", 11, bx0, 606, t["muted"]),
        f["mono"].text("n = 20 · 1,397,685", 11, W - 64, 606, t["muted"], 0, "end"),
        "</svg>\n",
    ]
    return "".join(parts)


# ---------------------------------------------------------------- toolkit icons
ICON_COLOR = "#8C939E"  # mid graphite: >= 3:1 on both GitHub light and dark backgrounds
ICONS = {
    "languages": '<path d="M8.5 7 4 12l4.5 5M15.5 7 20 12l-4.5 5M13.2 5.5l-2.4 13"/>',
    "product": '<rect x="3.5" y="4.5" width="17" height="15" rx="2.5"/><path d="M3.5 9h17"/>'
               '<circle cx="6.5" cy="6.75" r=".6"/><circle cx="8.75" cy="6.75" r=".6"/>',
    "math": '<path d="M5 19 19 5" stroke-opacity=".45"/><circle cx="5" cy="19" r="1.6"/>'
            '<circle cx="12" cy="5" r="1.6"/><circle cx="19" cy="12" r="1.6"/>'
            '<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="19" r="1.6"/>',
    "ai": '<circle cx="5" cy="7" r="1.8"/><circle cx="5" cy="17" r="1.8"/>'
          '<circle cx="12" cy="12" r="1.8"/><circle cx="19" cy="6" r="1.8"/>'
          '<circle cx="19" cy="18" r="1.8"/><path d="m6.6 7.9 3.8 3.2m-3.8 5 3.8-3.2m3.2-1 3.8-3.1m-3.8 5'
          ' 3.8 3.1"/>',
    "hardware": '<rect x="6.5" y="6.5" width="11" height="11" rx="1.5"/><rect x="9.5" y="9.5" '
                'width="5" height="5" rx=".5"/><path d="M9.5 3.5v3m5-3v3m-5 11v3m5-3v3M3.5 9.5h3m-3 '
                '5h3m11-5h3m-3 5h3"/>',
    "tools": '<rect x="3.5" y="4.5" width="17" height="15" rx="2.5"/><path d="m7.5 10 2.5 2-2.5 2M12 '
             '15h4.5"/>',
}


def build_icon(body: str, label: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" '
            f'role="img" aria-label="{label}" fill="none" stroke="{ICON_COLOR}" stroke-width="1.75" '
            f'stroke-linecap="round" stroke-linejoin="round">{body}</svg>\n')


# ---------------------------------------------------------------- main
def write(rel: str, content: str) -> None:
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"{rel:52s} {len(content.encode()) / 1024:6.1f} KB")


def main() -> None:
    faces = load_faces()
    for name, t in THEMES.items():
        write(f"assets/brand/monogram-{name}.svg", build_monogram(t))
        write(f"assets/banner/hero-{name}.svg", build_banner(t, faces))
        write(f"assets/signature/no-three-in-line-{name}.svg", build_signature(t, faces))
    write("assets/brand/avatar.svg", build_avatar())
    labels = {"languages": "Languages", "product": "Product engineering", "math": "Computational mathematics",
              "ai": "Applied AI", "hardware": "Hardware and robotics", "tools": "Tooling"}
    for key, body in ICONS.items():
        write(f"assets/icons/{key}.svg", build_icon(body, labels[key]))


if __name__ == "__main__":
    main()
