#!/usr/bin/env python3
"""Generate the profile's activity panel from GitHub's API.

Writes
  assets/generated/activity-light.svg
  assets/generated/activity-dark.svg
and rewrites the activity summary and latest-release list in README.md,
so the data stays readable even when images are not.

Every number comes from one GraphQL request for the account's public data:
the contribution calendar GitHub shows on the profile, and the language byte
counts GitHub reports for each public, non-fork repository the account owns.
Nothing is estimated or padded. If the request fails, the script exits with
an error and leaves the previous files untouched.

Standard library only. Usage:
  GITHUB_TOKEN=... python3 scripts/update_activity.py [--login yangsy57272]
  python3 scripts/update_activity.py --placeholder   # empty panel, no API call
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.request
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "generated"
README = ROOT / "README.md"
API = "https://api.github.com/graphql"
SKIP_REPOS = {"yangsy57272"}  # the profile repository itself is not a project

THEMES = {
    "light": dict(surface="#FAFAFB", border="#E3E6EA", ink="#0B0D10", text="#2E333A",
                  muted="#68707B", empty="#ECEEF1", accent="#4467A1"),
    "dark": dict(surface="#0A0C0F", border="#232830", ink="#F2F3F5", text="#C5CAD2",
                 muted="#8C939E", empty="#171B21", accent="#8EAEE0"),
}
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Arial,sans-serif"

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes {
        name url pushedAt isArchived
        latestRelease { tagName url publishedAt }
        languages(first: 20, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""


# ---------------------------------------------------------------- data
def fetch(login: str, token: str) -> dict:
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request(API, data=body, headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "User-Agent": "profile-activity-script",
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        raise RuntimeError(f"GitHub API error: {payload.get('errors')}")
    return payload["data"]["user"]


def calendar_days(user: dict) -> list[tuple[dt.date, int]]:
    weeks = user["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [(dt.date.fromisoformat(d["date"]), d["contributionCount"])
            for w in weeks for d in w["contributionDays"]]


def streaks(days: list[tuple[dt.date, int]]) -> tuple[int, int]:
    """(current, longest) runs of consecutive days with at least one contribution.

    The current streak may end yesterday: today is still in progress.
    """
    longest = run = 0
    for _, n in days:
        run = run + 1 if n else 0
        longest = max(longest, run)
    current = 0
    tail = list(reversed(days))
    if tail and tail[0][1] == 0:
        tail = tail[1:]
    for _, n in tail:
        if not n:
            break
        current += 1
    return current, longest


def languages(user: dict) -> list[tuple[str, float]]:
    totals: dict[str, int] = {}
    for repo in user["repositories"]["nodes"]:
        if repo["name"] in SKIP_REPOS:
            continue
        for edge in repo["languages"]["edges"]:
            totals[edge["node"]["name"]] = totals.get(edge["node"]["name"], 0) + edge["size"]
    total = sum(totals.values())
    if not total:
        return []
    ranked = sorted(totals.items(), key=lambda kv: -kv[1])
    top = [(name, size / total) for name, size in ranked[:5]]
    rest = sum(size for _, size in ranked[5:]) / total
    return top + ([("Other", rest)] if rest >= 0.001 else [])


def recent_repos(user: dict, k: int = 3) -> list[dict]:
    return [r for r in user["repositories"]["nodes"]
            if r["name"] not in SKIP_REPOS and not r["isArchived"]][:k]


# ---------------------------------------------------------------- rendering
def levels(days: list[tuple[dt.date, int]]):
    """Map counts to 0-4 by quartiles of the non-zero days, as GitHub does."""
    nonzero = sorted(n for _, n in days if n)
    if not nonzero:
        return lambda n: 0
    q = [nonzero[int(len(nonzero) * f) - 1 if int(len(nonzero) * f) else 0] for f in (0.25, 0.5, 0.75)]
    return lambda n: 0 if n == 0 else 1 + sum(n > x for x in q)


def text(x, y, s, fill, size=11, anchor="start", family=MONO, weight=400, spacing=0.0) -> str:
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" letter-spacing="{spacing}" text-anchor="{anchor}">{escape(s)}</text>')


def render(t: dict, data: dict | None, updated: str) -> str:
    W, H = (880, 330) if data is not None else (880, 96)
    head = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-labelledby="t d"><title id="t">GitHub activity</title>',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="{t["surface"]}" '
        f'stroke="{t["border"]}"/>',
        text(40, 44, "ACTIVITY — LAST 12 MONTHS", t["accent"], 11, spacing=1.6),
    ]
    if data is None:
        desc = "Placeholder until the update-activity workflow runs for the first time."
        return "".join(head + [
            f'<desc id="d">{desc}</desc>',
            text(40, 70, "Appears after the first run of .github/workflows/update-activity.yml",
                 t["text"], 13, family=SANS, weight=500),
            "</svg>\n",
        ])

    days, total, cur, best, langs = (data[k] for k in ("days", "total", "current", "longest", "langs"))
    desc = (f"{total:,} contributions in the last year. Longest streak {best} days, current streak "
            f"{cur} days. Languages by bytes of code: "
            + ", ".join(f"{n} {p:.0%}" for n, p in langs) + ".")
    parts = head + [
        f'<desc id="d">{escape(desc)}</desc>',
        text(W - 40, 44, f"updated {updated}", t["muted"], 11, "end"),
    ]
    # headline numbers
    stats = [(f"{total:,}", "contributions"), (str(best), "longest streak, days"),
             (str(cur), "current streak, days")]
    for i, (num, label) in enumerate(stats):
        x = 40 + i * 190
        parts.append(text(x, 88, num, t["ink"], 26, family=SANS, weight=600, spacing=-0.5))
        parts.append(text(x, 108, label, t["muted"], 11))
    # calendar heatmap
    cell, gap, x0, y0 = 12, 3, 40, 140
    level = levels(days)
    fills = [t["empty"]] + [t["accent"]] * 4
    opac = [1, 0.3, 0.52, 0.76, 1]
    start = days[0][0]
    offset = (start.weekday() + 1) % 7  # GitHub weeks start on Sunday
    rects, months, last_month = [], [], None
    for i, (day, n) in enumerate(days):
        col, row = divmod(i + offset, 7)
        x, y = x0 + col * (cell + gap), y0 + row * (cell + gap)
        lv = level(n)
        rects.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2.5" fill="{fills[lv]}" '
                     f'fill-opacity="{opac[lv]}"><title>{day.isoformat()}: {n}</title></rect>')
        if day.day <= 7 and row == 0 and day.month != last_month:
            months.append(text(x, y0 - 10, day.strftime("%b"), t["muted"], 10))
            last_month = day.month
    parts += months + rects
    # language distribution
    by = y0 + 7 * (cell + gap) + 30
    parts.append(text(40, by, "LANGUAGES · BYTES OF CODE IN PUBLIC REPOSITORIES", t["muted"], 10, spacing=1.2))
    bar_w, x = W - 80, 40.0
    legend_x = 40.0
    for i, (name, share) in enumerate(langs):
        w = max(bar_w * share - 2, 1)
        op = 1 - i * 0.15
        parts.append(f'<rect x="{x:.1f}" y="{by + 12}" width="{w:.1f}" height="6" rx="2" '
                     f'fill="{t["accent"]}" fill-opacity="{op:.2f}"/>')
        x += bar_w * share
        label = f"{name} {share:.1%}"
        parts.append(f'<circle cx="{legend_x + 3:.1f}" cy="{by + 37}" r="3" fill="{t["accent"]}" '
                     f'fill-opacity="{op:.2f}"/>')
        parts.append(text(round(legend_x + 11, 1), by + 41, label, t["text"], 11))
        legend_x += 22 + len(label) * 6.8
    parts.append("</svg>\n")
    return "".join(parts)


def summary_markdown(data: dict, repos: list[dict], updated: str) -> str:
    recent = " · ".join(f"[{r['name']}]({r['url']})" for r in repos)
    return (f"<sub>**{data['total']:,}** contributions in the last year · longest streak "
            f"**{data['longest']}** days · recently pushed: {recent} · updated {updated} "
            f"from GitHub's API</sub>")


def release_markdown(user: dict) -> str:
    """List the newest published release from each public project."""
    repos = [
        repo for repo in user["repositories"]["nodes"]
        if repo["name"] not in SKIP_REPOS and not repo["isArchived"] and repo.get("latestRelease")
    ]
    repos.sort(key=lambda repo: repo["latestRelease"]["publishedAt"], reverse=True)
    if not repos:
        return "No public project releases yet."
    rows = ["| Project | Latest release | Published |", "| :-- | :-- | :-- |"]
    for repo in repos:
        release = repo["latestRelease"]
        tag = release["tagName"].replace("|", r"\|").replace("[", r"\[").replace("]", r"\]")
        date = release["publishedAt"][:10]
        rows.append(f"| [{repo['name']}]({repo['url']}) | [{tag}]({release['url']}) | {date} |")
    rows.append("\n<sub>Updated daily from GitHub's public release data.</sub>")
    return "\n".join(rows)


def replace_block(readme: str, content: str, block: str = "activity") -> str:
    marker = re.escape(block)
    pattern = re.compile(rf"(<!-- {marker}:start -->)(.*?)(<!-- {marker}:end -->)", re.S)
    if not pattern.search(readme):
        raise RuntimeError(f"README.md has no {block} markers")
    return pattern.sub(lambda m: f"{m.group(1)}\n{content}\n{m.group(3)}", readme)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--login", default=os.environ.get("PROFILE_LOGIN", "yangsy57272"))
    ap.add_argument("--placeholder", action="store_true")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()

    if args.placeholder:
        for name, t in THEMES.items():
            (OUT / f"activity-{name}.svg").write_text(render(t, None, today), encoding="utf-8")
        return 0

    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("GITHUB_TOKEN is not set", file=sys.stderr)
        return 1
    user = fetch(args.login, token)
    days = calendar_days(user)
    cur, best = streaks(days)
    data = dict(days=days, total=user["contributionsCollection"]["contributionCalendar"]["totalContributions"],
                current=cur, longest=best, langs=languages(user))
    rendered = {name: render(t, data, today) for name, t in THEMES.items()}
    readme = replace_block(README.read_text(encoding="utf-8"),
                           summary_markdown(data, recent_repos(user), today))
    readme = replace_block(readme, release_markdown(user), "releases")
    for name, svg in rendered.items():
        (OUT / f"activity-{name}.svg").write_text(svg, encoding="utf-8")
    README.write_text(readme, encoding="utf-8")
    print(f"{data['total']} contributions, streak {cur}/{best}, {len(data['langs'])} languages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
