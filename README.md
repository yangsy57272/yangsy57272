<a href="https://yangsy57272.github.io/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner/hero-dark.svg">
    <img src="assets/banner/hero-light.svg" width="100%" alt="Wendy Yang — software engineering and computational mathematics. Building useful tools and exploring ideas through code.">
  </picture>
</a>

<p align="center">
  <a href="https://yangsy57272.github.io/"><b>Personal website ↗</b></a> &nbsp;·&nbsp;
  <a href="#featured-projects">Projects</a> &nbsp;·&nbsp;
  <a href="#research--experiments">Research</a> &nbsp;·&nbsp;
  <a href="#technical-skills">Skills</a> &nbsp;·&nbsp;
  <a href="#beyond-code">About my life</a> &nbsp;·&nbsp;
  <a href="https://yangsy57272.github.io/#contact"><b>Contact ↗</b></a>
</p>

## About me

I’m **Shiyi (Wendy) Yang**, an IB Diploma student in Shanghai (Class of 2027), independent open-source developer and computational mathematics researcher. I like finding a useful representation for a difficult problem and turning that understanding into something people can use.

I build software from idea and design through implementation, testing and release. My own college application process inspired TrueDraft and CollegeAtlas, while Paperwash helps people create focused digital workspaces. My research spans combinatorics, mathematical modeling, computer vision and robotics. Away from the keyboard, I lead teams, write, debate, take photographs and compose songs.

**I’m interested in internships, student research and open-source collaboration in software engineering, applied AI and computational research.** [Get in touch ↗](https://yangsy57272.github.io/#contact)

<sub><b>Selected highlights</b> · <a href="#featured-projects">Four open-source apps</a> · <a href="https://yangsy57272.github.io/assets/No-Three-In-Line.pdf">Sole-author combinatorics paper</a> · <a href="https://yangsy57272.github.io/assets/HiMCM-2025-Paper.pdf">HiMCM 2025 finalist (49 of 1,091 teams)</a></sub>

## Featured projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://yangsy57272.github.io/TrueDraft/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/truedraft-studio-dark.jpg"><img src="assets/projects/truedraft-studio-light.jpg" width="100%" alt="TrueDraft writing dashboard"></picture></a>
      <h3><a href="https://github.com/yangsy57272/TrueDraft">TrueDraft</a></h3>
      <p>Bilingual college essay studio with private drafts, school prompts, guided exercises and optional AI coaching.</p>
      <p><sub>TypeScript · Next.js · SQLite</sub></p>
      <p><a href="https://yangsy57272.github.io/TrueDraft/writing.html"><b>Try writing lab ↗</b></a> · <a href="https://github.com/yangsy57272/TrueDraft/releases/latest">Download</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://yangsy57272.github.io/CollegeAtlas/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/collegeatlas-dark.jpg"><img src="assets/projects/collegeatlas-light.jpg" width="100%" alt="CollegeAtlas application planning dashboard"></picture></a>
      <h3><a href="https://github.com/yangsy57272/CollegeAtlas">CollegeAtlas</a></h3>
      <p>Application planner with source-linked university research, major exploration, deadlines, budgets and daily tasks.</p>
      <p><sub>TypeScript · Next.js · SQLite</sub></p>
      <p><a href="https://yangsy57272.github.io/CollegeAtlas/demo.html"><b>Try interactive demo ↗</b></a> · <a href="https://github.com/yangsy57272/CollegeAtlas/releases/latest">Download</a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/yangsy57272/Paperwash"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/paperwash-workspace-dark.jpg"><img src="assets/projects/paperwash-workspace-light.jpg" width="100%" alt="Paperwash Studio with native light and dark appearances, editorial paper photography, live focus clock and reading tools"></picture></a>
      <h3><a href="https://github.com/yangsy57272/Paperwash">Paperwash</a></h3>
      <p>A monochrome macOS study studio with light and dark themes, paper display modes, native reading and writing tools and a menu bar for workspaces, timed focus and Guided App Lock. App and website Screen Time rules help keep work intentional.</p>
      <p><sub>Objective-C · AppKit · PDFKit · WebKit</sub></p>
      <p><a href="https://github.com/yangsy57272/Paperwash/releases/latest"><b>Download for Mac ↗</b></a> · <a href="https://github.com/yangsy57272/Paperwash#development">Docs</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://yangsy57272.github.io/vocab-adventure/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/vocab-adventure-dashboard-dark.jpg"><img src="assets/projects/vocab-adventure-dashboard-light.jpg" width="100%" alt="Vocab Adventure study dashboard"></picture></a>
      <h3><a href="https://github.com/yangsy57272/vocab-adventure">Vocab Adventure</a></h3>
      <p>Local vocabulary trainer with flashcards, spaced review, quizzes and custom word lists.</p>
      <p><sub>JavaScript · HTML · CSS</sub></p>
      <p><a href="https://yangsy57272.github.io/vocab-adventure/"><b>Open app ↗</b></a></p>
    </td>
  </tr>
</table>

<details>
<summary><b>Engineering notes and code tour</b> — implementation, architecture and tests</summary>

- **TrueDraft:** Writing exercises, a school-specific prompt library, private drafts and optional AI feedback are organized around the student's own writing process. Explore the [school prompt library](https://yangsy57272.github.io/TrueDraft/supplements.html) or [product website](https://yangsy57272.github.io/TrueDraft/). Read the [AI feedback orchestration](https://github.com/yangsy57272/TrueDraft/blob/main/src/server/ai/run.ts) and its [integration tests](https://github.com/yangsy57272/TrueDraft/blob/main/tests/integration/ai-feedback.test.ts).
- **CollegeAtlas:** The action centre surfaces missing requirements and turns application deadlines into prioritized daily tasks. Source-linked research helps students make informed choices. Explore the [planning logic](https://github.com/yangsy57272/CollegeAtlas/blob/main/src/lib/application-hub.ts) and [end-to-end browser tests](https://github.com/yangsy57272/CollegeAtlas/blob/main/tests/e2e/application-hub.spec.ts). [Product website](https://yangsy57272.github.io/CollegeAtlas/).
- **Paperwash:** A native AppKit Studio with adaptive monochrome themes, workspace and Screen Time rules, a command palette and quick menu bar controls. Explore the [interface theme](https://github.com/yangsy57272/Paperwash/blob/main/Sources/PaperTheme.m), [menu bar controls](https://github.com/yangsy57272/Paperwash/blob/main/Sources/QuickControls.h), [studio layout](https://github.com/yangsy57272/Paperwash/blob/main/Sources/StudioPages.h), [browser companion](https://github.com/yangsy57272/Paperwash/tree/main/BrowserExtension) and [native tests](https://github.com/yangsy57272/Paperwash/blob/main/Tests/StudioTests.m). [Technical documentation](https://github.com/yangsy57272/Paperwash#development).
- **Vocab Adventure:** The study experience runs locally in the browser without an account, combining active recall and spaced practice in a single workflow. [Dashboard implementation](https://github.com/yangsy57272/vocab-adventure/blob/main/dashboard.js).

TrueDraft and CollegeAtlas are cross-platform desktop apps for macOS, Windows and Linux. Both are tested with Vitest and Playwright and support English and Simplified Chinese.

</details>

### Latest releases

<!-- releases:start -->
| Project | Latest release | Published |
| :-- | :-- | :-- |
| [Paperwash](https://github.com/yangsy57272/Paperwash) | [v0.10.0](https://github.com/yangsy57272/Paperwash/releases/tag/v0.10.0) | 2027-01-01 |
| [TrueDraft](https://github.com/yangsy57272/TrueDraft) | [essays-v0.4.3](https://github.com/yangsy57272/TrueDraft/releases/tag/essays-v0.4.3) | 2026-12-28 |
| [CollegeAtlas](https://github.com/yangsy57272/CollegeAtlas) | [v0.3.4](https://github.com/yangsy57272/CollegeAtlas/releases/tag/v0.3.4) | 2026-12-28 |

<sub>Updated daily from GitHub's public release data.</sub>
<!-- releases:end -->

## Research & experiments

### No three in a line on 3 × *n* grids

My independent combinatorics paper proves that the maximum number of points on a three-row grid with no three collinear is **min(2*n*, 6)**. I also implemented a Python enumeration and symmetry-reduction procedure, counting all extremal configurations through 20 columns.

<a href="https://yangsy57272.github.io/assets/No-Three-In-Line.pdf">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/signature/no-three-in-line-dark.svg">
    <img src="assets/signature/no-three-in-line-light.svg" width="100%" alt="Six-point construction, four symmetric images and the number of extremal configurations up to 1,397,685 at n = 20.">
  </picture>
</a>

[**Read the paper ↗**](https://yangsy57272.github.io/assets/No-Three-In-Line.pdf) · [Reproduce the computational verification](https://github.com/yangsy57272/yangsy57272/blob/main/scripts/verify_no_three_in_line.py)

<details>
<summary><b>Try a short mathematical challenge</b> — why can a three-row grid never contain seven points with no three collinear?</summary>

Each of the three horizontal rows can contain at most two points. With seven points, the pigeonhole principle guarantees that at least one row contains three, which are collinear. The harder part is showing that six can always be placed for every width *n* ≥ 3. The construction in the figure does exactly that. Preventing collinear triples across different rows becomes the arithmetic condition <code>(A + C) ∩ 2B = ∅</code>. This also gives an efficient way to verify candidate configurations in code.

</details>

### Other research and engineering

| Project | My contribution | Evidence |
| :-- | :-- | :-- |
| **HiMCM 2025** — building evacuation and search | Team captain and modeler. Agent-based simulation of responder search with smoke and hazards. **Finalist, 49 of 1,091 teams.** | [Paper ↗](https://yangsy57272.github.io/assets/HiMCM-2025-Paper.pdf) |
| **HiMCM 2024** — computing's environmental footprint | Team captain. Modeled carbon and water use across the hardware lifecycle. | [Paper ↗](https://yangsy57272.github.io/assets/HiMCM-2024-Paper.pdf) |
| **ScentSense** — computer vision and physical computing | Project lead and software developer. Python, EfficientNet-B0, Raspberry Pi and a multi-channel scent prototype. | [Project ↗](https://yangsy57272.github.io/#research) |
| **IronPulse Robotics · FRC 6941** | Build team and scouting lead. CAD, machining, programming and competition scouting. | [Robotics ↗](https://yangsy57272.github.io/activity-film.html#ironpulse) |

<details>
<summary><b>More research, methods and diagrams</b></summary>

**How I approach a problem**

- **Change the representation before adding effort.** On a 3 × *n* grid, a geometric question about lines became an arithmetic one about sumsets. That reduction made a complete proof possible and turned enumeration into a quick set-disjointness check.
- **Let computation check what intuition can’t.** I enumerated every extremal configuration up to 20 columns (5,560,500 of them, or 1,397,685 up to symmetry). I used canonical labelling instead of dividing by the group size, because symmetric layouts sit in smaller orbits.
- **Ask what a model assumes once it leaves the lab.** ScentSense’s output flickered with every camera frame, so it now votes across five frames before switching. In HiMCM, our model showed that searching the most dangerous floor first can make the whole search take longer. That sent us back to our assumptions about the building.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/himcm-2025-sweep-dark.svg">
  <img src="assets/figures/himcm-2025-sweep-light.svg" width="100%" alt="Baseline office floor from the HiMCM 2025 paper on a 2 metre grid, with three rooms on each side of a hallway and an exit at each end. Responder A clears rooms 1, 2 and 3 in 28 seconds, responder B clears rooms 6, 5 and 4 in 30 seconds, and the floor is confirmed clear at 34 seconds.">
</picture>

<sub>**HiMCM 2025.** The baseline case from our HiMCM 2025 agent-based model, redrawn from section 5.2 of the [team paper](https://yangsy57272.github.io/assets/HiMCM-2025-Paper.pdf). The refined model then adds smoke, moving occupants and spreading hazards.</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/himcm-2024-lifecycle-dark.svg">
  <img src="assets/figures/himcm-2024-lifecycle-light.svg" width="100%" alt="The HiMCM 2024 model splits computing hardware’s life into manufacturing, transportation, usage and end of life. In the usage stage, CPU, GPU and RAM power are moving averages so chip generations overlap; an illustrative chart shows three generations handing over. Outputs are CO2 emissions and water use projected to 2030.">
</picture>

<sub>**HiMCM 2024.** The four-stage lifecycle behind our HiMCM 2024 [team paper](https://yangsy57272.github.io/assets/HiMCM-2024-Paper.pdf). The generation chart illustrates the idea; its curves are not data.</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/scentsense-vote-dark.svg">
  <img src="assets/figures/scentsense-vote-light.svg" width="100%" alt="ScentSense pipeline: camera, expression model, a vote over five frames, then one of four scent channels. In an illustrative run of twenty frames, raw predictions change eleven times; after the vote the output changes once.">
</picture>

<sub>**ScentSense.** Why ScentSense votes before it switches. The frames are illustrative; the output row is computed from them by [`build_figures.py`](https://github.com/yangsy57272/yangsy57272/blob/main/scripts/build_figures.py).</sub>

| Work | Role | What it involved | Read |
| :-- | :-- | :-- | :-- |
| **No-three-in-a-line on 3 × *n* grids** | Sole author, 2026 | Proved *f*(3, *n*) = min(2*n*, 6) with an explicit universal construction; found the grid’s symmetry group; enumerated all extremal configurations for *n* ≤ 20 in Python | [Paper](https://yangsy57272.github.io/assets/No-Three-In-Line.pdf) |
| **HiMCM 2025: searching a building under smoke** | Team captain, modeler | Modeled how responders search a building as smoke spreads and visibility changes. **Finalist, 49 of 1,091 teams** | [Team paper](https://yangsy57272.github.io/assets/HiMCM-2025-Paper.pdf) |
| **HiMCM 2024: what computing leaves behind** | Team captain | Modeled the carbon and water footprint of high-performance computing through manufacturing, use and disposal, with scenarios to 2030 | [Team paper](https://yangsy57272.github.io/assets/HiMCM-2024-Paper.pdf) |
| **ScentSense** | Project lead, software | Turned facial-expression predictions into scent: Python, EfficientNet-B0, a camera and four scent channels on a Raspberry Pi, eight enclosure iterations. Bought by Zhuqiao Primary School | [Project](https://yangsy57272.github.io/#research) |
| **Generation AI** | CV developer, author | Face alignment and expression classification pipeline in Python, with a separate identity-matching module; research paper written under faculty guidance | [Project](https://yangsy57272.github.io/activity-film.html#generation-ai) |
| **IronPulse Robotics · FRC 6941** | Build team, scouting lead | Onshape CAD, machining and programming; led scouting at regional competitions | [Robotics](https://yangsy57272.github.io/activity-film.html#ironpulse) |
| **ClearPath** | Programming and AI design | Object recognition for an obstacle-clearing robot; third place at MeckUp Quest’s Shanghai selection | [Project](https://yangsy57272.github.io/activity-film.html#clearpath) |
| **USACO** | Self-taught | All three Bronze problems solved for 1,000 / 1,000; promoted to Silver | — |

<sub>These projects have no public code repositories. The links go to the papers and project pages already published on my website.</sub>

<br>

</details>

## Technical skills

| Area | Tools and methods |
| :-- | :-- |
| **Languages** | TypeScript · Python · JavaScript · Objective-C · SQL · HTML/CSS |
| **Application development** | Next.js · React · Tailwind CSS · AppKit · SQLite · PostgreSQL |
| **AI & computational research** | LLM integration · computer vision · EfficientNet-B0 · combinatorial enumeration · modeling |
| **Robotics & hardware** | Raspberry Pi · Onshape CAD · machining · rapid prototyping |
| **Engineering quality** | Git · GitHub Actions · Vitest · Playwright · ESLint · accessibility testing |

<details>
<summary><b>Technical stack by discipline</b></summary>

<sub>Grouped by discipline, listing only what shows up in my published work.</sub>

| Discipline | Tools | Where it shows up |
| :-- | :-- | :-- |
| <img src="assets/icons/languages.svg" width="18" height="18" alt="" align="top">&nbsp; **Languages** | TypeScript · Python · JavaScript · Objective-C · HTML / CSS · SQL | TrueDraft, CollegeAtlas, Paperwash, research code, Vocab Adventure |
| <img src="assets/icons/product.svg" width="18" height="18" alt="" align="top">&nbsp; **Product engineering** | Next.js · React · Tailwind CSS · Radix UI · Zod · Drizzle ORM · SQLite · PostgreSQL · Better Auth | TrueDraft, CollegeAtlas |
| <img src="assets/icons/math.svg" width="18" height="18" alt="" align="top">&nbsp; **Computational mathematics** | Exhaustive enumeration · symmetry reduction · mathematical modeling · proof | No-three-in-line paper, HiMCM |
| <img src="assets/icons/ai.svg" width="18" height="18" alt="" align="top">&nbsp; **Applied AI** | LLM integration (Anthropic SDK, OpenAI-compatible and local providers) · AI evaluation harness · computer vision (EfficientNet-B0) · face alignment and expression classification | TrueDraft, CollegeAtlas, ScentSense, Generation AI |
| <img src="assets/icons/hardware.svg" width="18" height="18" alt="" align="top">&nbsp; **Hardware & robotics** | Raspberry Pi · camera and scent-channel integration · Onshape CAD · machining · 3D-printed enclosures | ScentSense, IronPulse FRC 6941 |
| <img src="assets/icons/tools.svg" width="18" height="18" alt="" align="top">&nbsp; **Quality & tooling** | Git · GitHub Actions · Vitest · Playwright · axe-core accessibility checks · ESLint · Node.js | TrueDraft, CollegeAtlas, Vocab Adventure, this profile |

</details>

## Beyond code

I enjoy the creative and collaborative side of problem solving as much as the technical side. My work in robotics, media, debate and writing has taught me to communicate clearly, listen to teammates and think about the people who will use what we make.

<p>
  <a href="https://yangsy57272.github.io/photography.html"><img src="assets/istanbul-hagia-sophia.jpg" width="49%" alt="Wendy’s photograph of Hagia Sophia in Istanbul"></a>
  <a href="https://yangsy57272.github.io/#activities"><img src="assets/tedxsps-legacy.jpg" width="49%" alt="TEDxSPS Legacy event poster"></a>
</p>

- **IronPulse Robotics:** Head of Publicity, leading a 20+ person media team and running seven photography, filming and editing workshops.
- **TEDxSPS:** Vice President (2026), working with speakers, vendors, publicity and event production.
- **PHocus:** Senior Editor and writing workshop facilitator.

<details>
<summary><b>More interests and recognition</b></summary>

- **Writing:** John Locke Science and Technology Commendation for *Should We Be Polite to ChatGPT?*; New York Times Summer Reading Contest Runner-Up.
- **Debate:** Team Champion and Outstanding Speaker, 2024 TOC ASIA Spring Dragon Cup Online Tournament.
- **Greenvolt Spark:** CAD, prototyping and market research for a wave-powered coastal sensor concept. Conrad Challenge China Silver, Energy & Environment.
- **Photography and songwriting:** Explore the [photo archive](https://yangsy57272.github.io/photography.html) and [songs](https://yangsy57272.github.io/#music).

</details>

### Explore my personal website

<a href="https://yangsy57272.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/projects/personal-website-home-dark.jpg"><img src="assets/projects/personal-website-home-light.jpg" width="49%" align="right" alt="Wendy's personal portfolio"></picture></a>

I built my personal website as an interactive portfolio of projects, research, photography and personal stories. There’s also a playground with a debate timer, math challenges and a camera exposure simulator.

- [Visit the portfolio ↗](https://yangsy57272.github.io/)
- [Try the interactive playground ↗](https://yangsy57272.github.io/#playground)
- [Browse my photography ↗](https://yangsy57272.github.io/photography.html)
- [Website source](https://github.com/yangsy57272/yangsy57272.github.io)

<br clear="all">

## Public development activity

<a href="https://github.com/yangsy57272?tab=repositories">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
    <img src="assets/generated/activity-light.svg" width="100%" alt="GitHub contribution calendar and public repository language distribution, refreshed daily.">
  </picture>
</a>

<!-- activity:start -->
<sub>**147** contributions in the last year · longest streak **5** days · recently pushed: [Paperwash](https://github.com/yangsy57272/Paperwash) · [yangsy57272.github.io](https://github.com/yangsy57272/yangsy57272.github.io) · [CollegeAtlas](https://github.com/yangsy57272/CollegeAtlas) · updated 2026-12-31 from GitHub's API</sub>
<!-- activity:end -->

[Browse all repositories ↗](https://github.com/yangsy57272?tab=repositories)

## Let's connect

If you’re working on thoughtful software, computational research or applied AI, I’d be excited to hear about it.

[**Contact me ↗**](https://yangsy57272.github.io/#contact) · [Personal website](https://yangsy57272.github.io/) · [Research papers](https://yangsy57272.github.io/#research)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/monogram-dark.svg">
    <img src="assets/brand/monogram-light.svg" width="56" alt="WY monogram">
  </picture>
  <br>
  <sub><a href="https://yangsy57272.github.io/">yangsy57272.github.io</a></sub>
</p>
