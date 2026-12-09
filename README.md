<a href="https://yangsy57272.github.io/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner/hero-dark.svg">
    <img src="assets/banner/hero-light.svg" width="100%" alt="Wendy Yang — Developer, Researcher, Builder. I build at the intersection of computation, mathematics, and human experience.">
  </picture>
</a>

<p align="center">
  <a href="https://yangsy57272.github.io/"><b>Website</b></a> &nbsp;·&nbsp;
  <a href="#selected-work">Selected work</a> &nbsp;·&nbsp;
  <a href="#research--experiments">Research</a> &nbsp;·&nbsp;
  <a href="#toolkit">Toolkit</a> &nbsp;·&nbsp;
  <a href="https://yangsy57272.github.io/assets/No-Three-In-Line.pdf">Latest paper</a>
</p>

I’m Wendy (Shiyi Yang), an IB Diploma student in Shanghai. I like problems that change shape once you find the right representation. A question about points on a grid turned into a question about sums of sets. A pile of college deadlines and essay drafts turned into [TrueDraft](https://github.com/yangsy57272/TrueDraft), an open-source planner that shows where every number comes from.

Most of what I make sits where three things meet: software people actually use, mathematics that can be checked, and hardware that has to keep working outside a controlled demo.

<sub>Software engineering · applied AI · computational mathematics · mathematical modeling · algorithms and optimization · human-centered products · robotics and physical computing</sub>

<br>

## Selected work

<a href="https://yangsy57272.github.io/TrueDraft/demo.html">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/projects/truedraft-dark.jpg">
    <img src="assets/projects/truedraft-light.jpg" width="100%" alt="TrueDraft interactive demo: a college application planner opening with the headline “A little less overwhelm. A lot more direction.”">
  </picture>
</a>

### TrueDraft

**A college application planner and essay coach that keeps the student’s own voice at the center and shows the source behind every number.**

Students build a profile, explore 1,573 U.S. colleges plus programmes in five other systems, and get Reach / Target / Safety suggestions with the evidence shown: admit rate, score position, graduation rate. Deadlines are filled automatically only when two official publications agree. Optional AI feedback quotes the student’s own sentences and turns them into a revision plan, in English, Chinese or both. It never writes the essay. English and Simplified Chinese interfaces; desktop builds for Windows, macOS and Linux.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/truedraft-flow-dark.svg">
  <img src="assets/figures/truedraft-flow-light.svg" width="100%" alt="TrueDraft in six steps: profile, majors, colleges, fit, plan and essays. College figures come from the Common Data Set and U.S. Department of Education data, and an optional AI coach asks for consent, quotes the student’s own sentences and never writes the essay.">
</picture>

<sub>**Fig. 01.** The student’s path through TrueDraft, as described in its [README](https://github.com/yangsy57272/TrueDraft#what-you-can-do). Colleges and fit draw on sourced data; AI coaching is optional and asks first.</sub>

`TypeScript` `Next.js` `React` `SQLite / PostgreSQL` `Drizzle ORM` `Tailwind CSS` `Anthropic SDK` `OpenAI-compatible APIs` `Vitest` `Playwright` `axe-core` `GitHub Actions`

[Interactive demo](https://yangsy57272.github.io/TrueDraft/demo.html) · [Product overview](https://yangsy57272.github.io/TrueDraft/) · [Repository](https://github.com/yangsy57272/TrueDraft) · [Releases](https://github.com/yangsy57272/TrueDraft/releases) <br>
<sub>Status: active. Latest desktop release 0.2.0; 0.2.1 prepared on `main`. MIT licensed, with drafts encrypted at rest and no third-party analytics.</sub>

<br>

<p>
  <a href="https://yangsy57272.github.io/vocab-adventure/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/projects/vocab-adventure-dark.jpg">
    <img src="assets/projects/vocab-adventure-light.jpg" width="49%" alt="Vocab Adventure dashboard with a daily goal, known-word ring and reviews due">
  </picture></a>
  <a href="https://yangsy57272.github.io/"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/projects/personal-website-dark.jpg">
    <img src="assets/projects/personal-website-light.jpg" width="49%" alt="Personal website hero reading “Hi, I’m Wendy.” in a serif typeface">
  </picture></a>
</p>

### Vocab Adventure

**A vocabulary trainer that schedules what you forget, needs no account, and keeps everything in your own browser.**

Seven built-in books plus any word list you paste or import, with flashcards, four quiz modes, mistake tracking and spaced review (1, 3, 7, 14, then 30 days). A study dashboard shows a 28-day activity calendar, daily goals and quiz accuracy. It is a single static page: no backend, no build step, nothing uploaded.

`JavaScript` `HTML` `CSS` `localStorage` `Python (data build scripts)` `Playwright`

[Open the app](https://yangsy57272.github.io/vocab-adventure/) · [Repository](https://github.com/yangsy57272/vocab-adventure) &nbsp;<sub>Status: live</sub>

### Personal Website

**A hand-built portfolio that reads like a notebook: projects, papers, photographs and songs, connected by the questions behind them.**

No framework and no build step. It has a command palette (<kbd>/</kbd> or <kbd>⌘K</kbd>), a keyboard-accessible photo lightbox across four collections, and the full papers behind the research below.

`HTML` `CSS` `JavaScript` `GitHub Pages`

[Visit](https://yangsy57272.github.io/) · [Repository](https://github.com/yangsy57272/yangsy57272.github.io) &nbsp;<sub>Status: live</sub>

<br>

## Research & experiments

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/signature/no-three-in-line-dark.svg">
  <img src="assets/signature/no-three-in-line-light.svg" width="100%" alt="Six points on a three-row grid, at columns {1,2}, {0,2} and {0,1}. All fifteen lines through pairs of points are drawn and none passes through a third point. Below, the four symmetric images of one configuration, and the number of configurations up to symmetry rising from 1 at n = 3 to 1,397,685 at n = 20.">
</picture>

<sub>**Fig. 02.** The six-point construction from my paper on the no-three-in-line problem. On a grid with three rows, three points are collinear exactly when their column indices form an arithmetic progression, so checking a configuration comes down to one test: <code>(A + C) ∩ 2B = ∅</code>. The same six points work for every width <i>n</i> ≥ 3, which proves <i>f</i>(3, <i>n</i>) = min(2<i>n</i>, 6). Every number in the figure is recomputed by [`verify_no_three_in_line.py`](https://github.com/yangsy57272/yangsy57272/blob/main/scripts/verify_no_three_in_line.py).</sub>

**How I approach a problem**

- **Change the representation before adding effort.** On a 3 × *n* grid, a geometric question about lines became an arithmetic one about sumsets. That reduction made a complete proof possible and turned enumeration into a quick set-disjointness check.
- **Let computation check what intuition can’t.** I enumerated every extremal configuration up to 20 columns (5,560,500 of them, or 1,397,685 up to symmetry). I used canonical labelling instead of dividing by the group size, because symmetric layouts sit in smaller orbits.
- **Ask what a model assumes once it leaves the lab.** ScentSense’s output flickered with every camera frame, so it now votes across five frames before switching. In HiMCM, our model showed that searching the most dangerous floor first can make the whole search take longer. That sent us back to our assumptions about the building.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/himcm-2025-sweep-dark.svg">
  <img src="assets/figures/himcm-2025-sweep-light.svg" width="100%" alt="Baseline office floor from the HiMCM 2025 paper on a 2 metre grid, with three rooms on each side of a hallway and an exit at each end. Responder A clears rooms 1, 2 and 3 in 28 seconds, responder B clears rooms 6, 5 and 4 in 30 seconds, and the floor is confirmed clear at 34 seconds.">
</picture>

<sub>**Fig. 03.** The baseline case from our HiMCM 2025 agent-based model, redrawn from section 5.2 of the [team paper](https://yangsy57272.github.io/assets/HiMCM-2025-Paper.pdf). The refined model then adds smoke, moving occupants and spreading hazards.</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/himcm-2024-lifecycle-dark.svg">
  <img src="assets/figures/himcm-2024-lifecycle-light.svg" width="100%" alt="The HiMCM 2024 model splits computing hardware’s life into manufacturing, transportation, usage and end of life. In the usage stage, CPU, GPU and RAM power are moving averages so chip generations overlap; an illustrative chart shows three generations handing over. Outputs are CO2 emissions and water use projected to 2030.">
</picture>

<sub>**Fig. 04.** The four-stage lifecycle behind our HiMCM 2024 [team paper](https://yangsy57272.github.io/assets/HiMCM-2024-Paper.pdf). The generation chart illustrates the idea; its curves are not data.</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures/scentsense-vote-dark.svg">
  <img src="assets/figures/scentsense-vote-light.svg" width="100%" alt="ScentSense pipeline: camera, expression model, a vote over five frames, then one of four scent channels. In an illustrative run of twenty frames, raw predictions change eleven times; after the vote the output changes once.">
</picture>

<sub>**Fig. 05.** Why ScentSense votes before it switches. The frames are illustrative; the output row is computed from them by [`build_figures.py`](https://github.com/yangsy57272/yangsy57272/blob/main/scripts/build_figures.py).</sub>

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

## Toolkit

<sub>Grouped by discipline, listing only what shows up in my published work.</sub>

| Discipline | Tools | Where it shows up |
| :-- | :-- | :-- |
| <img src="assets/icons/languages.svg" width="18" height="18" alt="" align="top">&nbsp; **Languages** | TypeScript · Python · JavaScript · HTML / CSS · SQL | TrueDraft, research code, Vocab Adventure |
| <img src="assets/icons/product.svg" width="18" height="18" alt="" align="top">&nbsp; **Product engineering** | Next.js · React · Tailwind CSS · Radix UI · Zod · Drizzle ORM · SQLite · PostgreSQL · Better Auth | TrueDraft |
| <img src="assets/icons/math.svg" width="18" height="18" alt="" align="top">&nbsp; **Computational mathematics** | Exhaustive enumeration · symmetry reduction · mathematical modeling · proof | No-three-in-line paper, HiMCM |
| <img src="assets/icons/ai.svg" width="18" height="18" alt="" align="top">&nbsp; **Applied AI** | LLM integration (Anthropic SDK, OpenAI-compatible and local providers) · AI evaluation harness · computer vision (EfficientNet-B0) · face alignment and expression classification | TrueDraft, ScentSense, Generation AI |
| <img src="assets/icons/hardware.svg" width="18" height="18" alt="" align="top">&nbsp; **Hardware & robotics** | Raspberry Pi · camera and scent-channel integration · Onshape CAD · machining · 3D-printed enclosures | ScentSense, IronPulse FRC 6941 |
| <img src="assets/icons/tools.svg" width="18" height="18" alt="" align="top">&nbsp; **Quality & tooling** | Git · GitHub Actions · Vitest · Playwright · axe-core accessibility checks · ESLint · Node.js | TrueDraft, Vocab Adventure, this profile |

<br>

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
  <img src="assets/generated/activity-light.svg" width="100%" alt="Contribution calendar for the last twelve months, contribution streaks, and the language mix across my public repositories, generated from GitHub’s API">
</picture>

<!-- activity:start -->
<sub>**53** contributions in the last year · longest streak **5** days · recently pushed: [TrueDraft](https://github.com/yangsy57272/TrueDraft) · [yangsy57272.github.io](https://github.com/yangsy57272/yangsy57272.github.io) · [vocab-adventure](https://github.com/yangsy57272/vocab-adventure) · updated 2026-12-08 from GitHub's API</sub>
<!-- activity:end -->

<br>

<details>
<summary><b>Beyond the terminal</b>: leadership, writing, media</summary>
<br>

- **IronPulse Robotics, Head of Publicity.** Led a 20+ person media team and ran seven workshops on photography, filming and editing.
- **TEDxSPS, Vice President (2026).** Reviewed 30+ speaker applications on a three-person panel, coached speakers, and coordinated vendors, publicity, filming and sound.
- **PHocus, Senior Editor.** Features on technology and world affairs, plus writing workshops for younger writers.
- **Writing.** John Locke Science and Technology Commendation for *Should We Be Polite to ChatGPT?*; New York Times Summer Reading Contest Runner-Up.
- **Debate.** Team Champion and Outstanding Speaker, 2024 TOC ASIA Spring Dragon Cup Online Tournament.
- **Greenvolt Spark.** CAD, prototyping and market research for a wave-powered coastal sensor concept. Conrad Challenge China Silver, Energy & Environment.
- **Photography and songwriting.** [Photography](https://yangsy57272.github.io/photography.html) · [Songs](https://yangsy57272.github.io/#music)

</details>

<br>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/monogram-dark.svg">
    <img src="assets/brand/monogram-light.svg" width="56" alt="WY monogram">
  </picture>
  <br>
  <sub><a href="https://yangsy57272.github.io/">yangsy57272.github.io</a></sub>
</p>
