# WY design system

One idea runs through every asset: **a three-row lattice.** It comes from Wendy’s
paper on the no-three-in-line problem on 3 × *n* grids. The same lattice gives the
monogram its letterforms, gives the banner its composition and gives the signature
figure its proof. The system works more like an engineering notebook than a
portfolio template: quiet surfaces, exact type and one accent colour used only for
things that matter.

## Principles

1. **Every mark means something.** The lattice points are real grid points. The blue
   points form a valid configuration, and the lines are the real lines through pairs.
   There’s no ornament that only pretends to be mathematical.
2. **Verified or absent.** Text and numbers come from published work. Generated figures
   are re-derived by code that lives in this repository.
3. **Personal accent and product colours.** Muted blue marks the point of each personal composition: the six chosen
   points, the `/` between roles, the figure label, the monogram’s full stop. Personal figures use graphite and silver. Product cards use TrueDraft’s forest green and CollegeAtlas’s navy to distinguish the two products, while the other cards retain the personal accent.
4. **Text in Markdown, pictures in images.** Images carry composition. Descriptions,
   links and technologies stay in Markdown, so they remain selectable, searchable,
   translatable and readable if images fail to load.
5. **No motion.** Nothing on the profile animates.

## Colour

Each asset ships as a light and a dark file, switched with
`<picture><source media="(prefers-color-scheme: dark)">`, which GitHub maps to the
viewer’s theme.

| Token | Light | Dark | Use | Contrast on surface (L / D) |
| :-- | :-- | :-- | :-- | :-- |
| `surface` | `#FAFAFB` | `#0A0C0F` | Card background | n/a |
| `border` | `#E3E6EA` | `#232830` | 1 px card stroke, rules | decorative |
| `faint` | `#E9ECF0` | `#171B21` | Dot field, empty heatmap cells | decorative |
| `ink` | `#0B0D10` | `#F2F3F5` | Name, titles, monogram | 18.7 / 17.6 |
| `text` | `#2E333A` | `#C5CAD2` | Headline, body text in images | 12.2 / 11.9 |
| `muted` | `#68707B` | `#8C939E` | Labels, captions, axis text | 4.8 / 6.3 |
| `silver` | `#B3BAC4` | `#4B525C` | Unchosen lattice points only, never text | decorative |
| `accent` | `#4467A1` | `#8EAEE0` | The one thing that matters | 5.4 / 8.7 |

All text colours meet WCAG AA (4.5:1) against their surface. The toolkit icons use a
single mid-graphite, `#8C939E`, which reaches 3.1:1 on GitHub’s light background and
6.1:1 on dark, above the 3:1 minimum for non-text graphics.

## Typography

| Role | Typeface | Where |
| :-- | :-- | :-- |
| Display | Inter Display SemiBold, tracking −3% | Name, card titles |
| Editorial | Source Serif 4 Italic | The headline sentence |
| Technical | JetBrains Mono Regular / Medium, tracking +0.15 em in caps labels | Roles, figure labels, formulae, status pills |

All three are under the SIL Open Font License. GitHub serves README SVGs as images and
loads no web fonts, so `scripts/build_brand.py` shapes text with HarfBuzz (keeping
kerning) and converts it to outlines. Every SVG therefore renders identically on every
operating system. The activity panel is the exception: it’s generated in CI without
font files, so it uses system font stacks for its small labels.

## The lattice and the monogram

- **Lattice:** 3 rows × *n* columns, with row `y = 0` at the bottom, as in the paper. Rows are
  labelled `A`, `B`, `C` after the paper’s column-sets.
- **Monogram:** W and Y drawn as one ligature through lattice points. The W is
  `(0,2)→(1,0)→(2,2)→(3,0)→(4,2)`. Its last stroke ends where the Y’s left arm begins.
  The arms meet at `(5,1)`, and the stem drops to `(5,0)`. Every vertex is a node, and an
  accent full stop sits beside the Y’s foot, echoing the full stop in “Hi, I’m Wendy.” on
  the website.
- **Clear space:** at least one lattice column on every side. Don’t stretch it, recolour
  the strokes, or set it below 40 px wide.

## Components

| Component | File(s) | Size | Notes |
| :-- | :-- | :-- | :-- |
| Hero banner | `assets/banner/hero-{light,dark}.svg` | 1200 × 320 | Name, technical focus, headline, and the six-point construction from the paper in a tinted 3 × 7 lattice panel |
| Signature figure | `assets/signature/no-three-in-line-{light,dark}.svg` | 1200 × 640 | Fig. 02: construction on 3 × 14, its derivation, the orbit under {id, H, V, HV}, and N(n) on a log scale |
| Explanatory figures | `assets/figures/<name>-{light,dark}.svg` | 1200 × 420–470 | Historical Fig. 01 (original combined planner); Fig. 03 HiMCM 2025 baseline sweep (redrawn from the paper’s floor plan and section 5.2); Fig. 04 HiMCM 2024 lifecycle; Fig. 05 ScentSense five-frame vote. Anything illustrative is labelled as such inside the figure |
| Project cards | `assets/projects/<slug>-{light,dark}.jpg` | 410 × 310 at 2× | Public UI screenshot in a light or dark window frame with a product-colour accent; category and title above the screenshot. JPEG corners use GitHub’s page colour |
| Activity panel | `assets/generated/activity-{light,dark}.svg` | 880 × 330 | Generated daily; heatmap in five accent opacities |
| Toolkit icons | `assets/icons/*.svg` | 24 × 24, shown at 18 | 1.75 px strokes, round caps, one colour |
| Monogram | `assets/brand/monogram-{light,dark}.svg`, `avatar.{svg,png}` | — | `avatar.png` is 1024 px, suitable as a GitHub avatar |

**Cards and panels** share one shape: 1 px `border`, radius 14–20, `surface` fill, mono
caps label top-left in `accent`, status top-right.

## Layout of the README

Professional introduction with verified highlights and contact → **Featured projects**
(clickable two-column gallery, engineering notes and live releases) → **Research &
experiments** (paper, interactive disclosure challenge and supporting work) → **Technical
skills** → **Beyond code** (leadership, personal interests and interactive website) →
**Development activity** → contact and monogram sign-off.

## Don’ts

Rainbow badge walls, emoji bullets, typing animations, stock illustrations, star or
rank counters from third-party services, and any statistic that isn’t produced from
data.

## Rebuilding

See [MAINTENANCE.md](MAINTENANCE.md).
