# Account settings to change by hand

These settings live on the GitHub account and on each repository, not in files, so this
branch can’t change them. Each item gives the recommended value and the exact steps.
Nothing here has been changed yet.

## 1. Profile (github.com → your avatar → **Settings** → **Public profile**)

| Field | Current | Recommended |
| :-- | :-- | :-- |
| **Name** | Wendy Yang | **Wendy Yang** (no change) |
| **Bio** (160 max) | I build tools for students and explore math through code. Away from the keyboard, I write and take photos. | **Developer and mathematical researcher. I build open-source tools for students and prove things about grids with code. IB Diploma student in Shanghai.** (149 characters) |
| **URL** | https://yangsy57272.github.io/ | no change |
| **Location / Company** | empty | Optional. The README already says Shanghai; leave both empty if you prefer. |
| **Profile picture** | current photo | Optional: upload [`assets/brand/avatar.png`](../assets/brand/avatar.png) (1024 px, WY mark) for a consistent identity, or keep your photo. Both work with the design. |

Shorter bio alternatives:
- *Developer · researcher · builder. Open-source tools for students, combinatorics with code, robotics and applied AI.* (115)
- *I build software for students and study combinatorics with code. Maker of TrueDraft. Robotics, applied AI, mathematical modeling.* (129)

Click **Update profile** to save.

## 2. Status (click the status line under your avatar on your profile page)

Recommended: **`Shipping TrueDraft 0.2.1`**, with no emoji, or 📐 if you want a single
neutral mark. Leave **Busy** unticked and set *Clear status* to *Never*. Change it to
`TrueDraft 0.2.1 released` once the release is tagged.

## 3. Pinned repositories (profile page → **Customize your pins**)

Pin all four, in this order:

1. `TrueDraft`
2. `vocab-adventure`
3. `yangsy57272.github.io`
4. `yangsy57272`. Its README carries the design system, the verification script and the
   workflow, so it doubles as a small project.

## 4. Repository descriptions, websites and topics

On each repository’s main page, click the **⚙** next to **About**. Paste the
description, tick **Use your GitHub Pages website** where noted, add the topics, and click
**Save changes**.

### TrueDraft
- **Description:** keep the current one. It is accurate and specific.
- **Website:** `https://yangsy57272.github.io/TrueDraft/`
- **Topics:** keep `education` `typescript` `sqlite` `nextjs` `edtech` `bilingual` `college-admissions`; add `essay-feedback` `ai-writing-assistant` `accessibility`
- **Social preview** (Settings → General → Social preview): already provided by the
  project at `public/showcase/social-preview.png`; upload it if it isn’t set.

### vocab-adventure
- **Description:** `Vocabulary trainer with spaced review, seven built-in books and your own word lists. No account or backend: progress stays in your browser.` (139)
- **Website:** tick *Use your GitHub Pages website* (`https://yangsy57272.github.io/vocab-adventure/`)
- **Topics:** `vocabulary` `spaced-repetition` `flashcards` `education` `javascript` `static-site` `github-pages`
- **Also:** before pinning, review audit finding 12 about the Barron’s TOEFL dataset.

### yangsy57272.github.io
- **Description:** `Personal website: projects, research papers, photography and songs. Hand-written HTML, CSS and JavaScript on GitHub Pages.` (122)
- **Website:** tick *Use your GitHub Pages website*
- **Topics:** `portfolio` `personal-website` `github-pages` `html` `css` `javascript`

### yangsy57272 (this repository)
- **Description:** `Profile README: the WY design system, a verified no-three-in-line figure, and an activity panel built by GitHub Actions.` (120)
- **Website:** `https://yangsy57272.github.io/`
- **Topics:** `profile-readme` `github-actions` `svg` `design-system`

## 5. After merging this branch

1. **Merge.** Open a pull request from `redesign/developer-identity` into `main`, review
   the rendered README in the PR’s *Files changed → Display the rich diff* view, and merge.
2. **Generate the activity panel.** The workflow runs automatically when it lands on
   `main`. If it doesn’t, go to **Actions** → **Update activity** → **Run workflow**.
   Until the first run, the panel shows a placeholder line.
3. **If the run fails with a permissions error:** go to **Settings** → **Actions** →
   **General** → *Workflow permissions*. The workflow asks only for `contents: write` on
   its own job, which works under the default *Read repository contents* setting on a
   personal account. If your settings block that, choose *Read and write permissions*.
4. **If the API refuses the built-in token** (unlikely): create a fine-grained personal
   access token with *Public repositories (read-only)* and no other permissions, then add
   it under **Settings** → **Secrets and variables** → **Actions** as
   `PROFILE_STATS_TOKEN`. The workflow uses it automatically.
5. **Check dark mode.** On github.com, switch **Settings** → **Appearance** to dark and
   confirm that every image swaps to its dark variant.
6. **Show private contributions (optional).** Profile page → **Contribution settings** →
   *Private contributions*. Leaving this as it is changes nothing in the README: the panel
   only counts what GitHub shows publicly.
