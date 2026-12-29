# Maintenance

```
README.md                         profile homepage
assets/
  banner/      hero-{light,dark}.svg                 built by scripts/build_brand.py
  signature/   no-three-in-line-{light,dark}.svg     built by scripts/build_brand.py
  figures/     Historical Fig. 01, Fig. 03–05 (light and dark)  built by scripts/build_figures.py
  brand/       monogram-{light,dark}.svg, avatar.*   built by scripts/build_brand.py
  icons/       toolkit glyphs                        built by scripts/build_brand.py
  projects/    <slug>-{light,dark}.jpg               built by scripts/render_project_cards.mjs
  generated/   activity-{light,dark}.svg             written by the workflow; don't edit
  *.jpg        earlier profile photographs (kept, not embedded)
scripts/
  build_brand.py                  static SVG assets (local, needs fonts)
  build_figures.py                explanatory figures, sharing build_brand.py's fonts and tokens
  render_project_cards.mjs        project cards from public UI images and deployed pages (local, needs Playwright)
  update_activity.py              activity panel, README summary, release list (CI, standard library only)
  verify_no_three_in_line.py      re-derives every number in the signature figure
tests/test_update_activity.py     unit tests for the activity script (synthetic data)
.github/workflows/update-activity.yml
docs/                             audit, design system, settings, previews
```

## What runs automatically

**`update-activity.yml`** runs daily at 04:17 UTC, on manual dispatch, and when its
script or workflow changes on `main`. It:

1. runs the unit tests;
2. makes one GraphQL request for the public contribution calendar and the language
   byte counts and latest published release of the account’s public, non-fork repositories (the profile repository is
   excluded);
3. writes `assets/generated/activity-*.svg`, the activity summary, and the latest
   releases table between their respective markers in the README;
4. commits only if something changed, as `github-actions[bot]`.

**Security.** Top-level `permissions: {}`. The single job gets `contents: write` and
nothing else. The only action is `actions/checkout`, pinned to a full commit SHA. There
are no third-party services and no packages to install, and the token is never written
to disk or logged. Bot commits don’t count as the account’s contributions, and history
is never rewritten.

**Cost.** One short job a day, well inside the free Actions allowance for a public
repository.

**Failure mode.** If the API call fails, the script exits non-zero before writing
anything. The previous panel stays in place and the failed run shows in the Actions tab.

To update the pinned action, run
`git ls-remote https://github.com/actions/checkout 'refs/tags/v*'` and replace the SHA
and its version comment.

## Rebuilding the static assets by hand

Rebuild when you change a colour or a word, or when a product’s UI changes.

```bash
pip install fonttools brotli uharfbuzz
# fonts: Inter, JetBrains Mono (system or download), Source Serif 4 (e.g. npm pack @fontsource/source-serif-4)
FONT_DIR_INTER=/path/to/inter FONT_DIR_MONO=/path/to/jetbrains-mono \
FONT_DIR_SERIF=/path/to/source-serif-4/files python3 scripts/build_brand.py
# same variables, then:
python3 scripts/build_figures.py
```

```bash
npm i -D playwright && npx playwright install chromium
node scripts/render_project_cards.mjs
```

```bash
python3 scripts/verify_no_three_in_line.py          # n <= 12, a few seconds
python3 scripts/verify_no_three_in_line.py --full   # n <= 20, about 90 seconds
```

```bash
python3 -m unittest discover -s tests
```

All design tokens live at the top of `build_brand.py`, `render_project_cards.mjs` and
`update_activity.py`, with the same names. Change them in all three together, then
update [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md).

## Updating content

- **A new project:** add an entry to `PROJECTS` in `render_project_cards.mjs`, render it,
  then add a card under *Featured projects* with a verified one-line value proposition,
  technologies taken from the repository’s manifest, and live and repository links.
- **A new paper or result:** add a row to the research table only once the paper or
  page is public, and link to it.
- **A new release:** the daily workflow refreshes the linked release table automatically.
  Update a product screenshot when its interface changes.
