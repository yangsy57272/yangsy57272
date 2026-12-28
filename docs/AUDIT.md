# Profile audit, December 2026

> Historical baseline audit from the original profile design. TrueDraft and CollegeAtlas now ship separately; consult the current profile README and project repositories for active links, versions and metadata.

An audit of the public GitHub account `yangsy57272`, its four public repositories and
<https://yangsy57272.github.io/>, carried out before the redesign on the
`redesign/developer-identity` branch.

**Sources:** clones of all four public repositories; the public profile and repository
list pages; the live GitHub Pages sites; and the published papers. Every claim in the
new README traces back to one of these. The GitHub REST and GraphQL APIs were not
reachable from the audit environment, so the follower count, contribution total and
traffic were not inspected. The activity workflow fills in those numbers from the API
once it runs.

## Inventory

| Repository | Description (as found) | Topics | Pinned | State |
| :-- | :-- | :-- | :-: | :-- |
| `TrueDraft` | Open-source college application planner and AI essay coach… | 7 topics | ✓ | Active. MIT. CI, desktop build and Pages preview workflows; 62 test files; desktop release tags up to `desktop-v0.2.0`; `main` at 0.2.1 |
| `vocab-adventure` | “Kid-friendly SAT vocabulary flashcards and quiz app” | none | ✓ | Live on Pages. Last pushed 16 Nov 2026 |
| `yangsy57272.github.io` | none | none | | Live on Pages. Last pushed 28 Nov 2026 |
| `yangsy57272` | “My GitHub profile” | none | | Profile README, 7 photos |

## Findings

### Presentation and branding

1. **The profile README reads like a résumé dump.** It had 26 entries in one list, so engineering,
   research, leadership, media and athletics all carried the same weight. Software and
   research, the strongest material, were hard to pick out.
2. **No visual identity.** The banner was a photograph of poppies. Nothing tied the
   GitHub profile, the website and the projects together, and nothing adapted to dark mode.
3. **Projects looked like bullet points, not products.** There were no previews, no technology lists and no
   status, even though TrueDraft has a live demo, a desktop release, CI and a test suite.
4. **The name varies across surfaces.** The profile shows “Wendy Yang”, the README heading
   “Shiyi (Wendy) Yang”, the website “Shiyi Yang · Wendy”, and licences “Shiyi Yang”.
   *Recommendation:* lead with “Wendy Yang” and give “Shiyi Yang” once, as the new README
   does.
5. **Only two of four repositories are pinned,** and the website repository has no
   description or topics.

### Accuracy and outdated metadata

6. **`vocab-adventure` is described as a “kid-friendly SAT” app.** It now has seven built-in
   books, custom imports, spaced review and a study dashboard. A new description is in
   [PROFILE_SETTINGS.md](PROFILE_SETTINGS.md).
7. **The website repository README makes claims the profile does not.** “National debate
   champion”, “AIME qualifier” and “2× FRC regional champion” don’t appear in the profile
   README and couldn’t be checked against the published material, so the new profile
   leaves them out. That README also calls the HiMCM result “Top 4%”, but 49 of 1,091 teams
   is 4.5%, so “Top 5%” or the exact figures would be accurate. It still says “zero
   dependencies — one HTML file”, though the site now ships several CSS and JS files.
   *Recommendation:* rewrite that README in a separate change.
8. **The TrueDraft version is ahead of its release.** `main` is at 0.2.1, but the newest
   release tag is `desktop-v0.2.0`. The new profile says exactly that. Tag and publish 0.2.1
   before describing it as released.

### Links

9. Every live link checked returned HTTP 200: both Pages sites, the TrueDraft overview and
   demo, the walkthrough image, the photography and activity pages, and all three papers.
10. **GitHub Pages paths are case-sensitive.** `/vocab-adventure/` works, but
    `/Vocab-Adventure/` returns 404. Always link the lowercase path.
11. github.com URLs couldn’t be fetched over HTTP from the audit environment. Repository
    URLs were checked instead with `git ls-remote`, and all four resolve.

### Risk and disclosure

12. **Copyrighted dataset in `vocab-adventure`.** The repository publishes
    `data/barrons-toefl.json`, extracted from the sixth-edition *Barron’s TOEFL* book. The
    README itself says the publisher’s copyright is retained and the data isn’t openly
    licensed. Redistributing a book’s word list and definitions may infringe copyright.
    *Recommendation:* remove the dataset (and purge it from history if needed), or get
    permission. The new profile doesn’t mention this book.
13. **People in photographs.** The website hero and several existing profile photos show
    other students. The new project card for the website is cropped to stop before the
    photograph. The existing photos stay in `assets/` untouched, but the new README no
    longer embeds them.
14. **Third-party mark.** The website uses the Citrus Circuits (FRC 1678) team logo as a
    sticker, with attribution. This is low risk, but it’s worth keeping that attribution.
15. **No secrets or personal contact details** were found in the profile repository.
    The new README publishes no email address and no school name.

## What the redesign changes

See [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md) and [MAINTENANCE.md](MAINTENANCE.md). In short,
the redesign adds:

- a design system and WY monogram
- a hero banner and a signature figure built from the published paper, with the numbers
  re-derived by code
- product cards made from live screenshots
- a toolkit table organised by discipline
- an activity panel produced by a least-privilege workflow

Leadership and media items move into a collapsed section.
