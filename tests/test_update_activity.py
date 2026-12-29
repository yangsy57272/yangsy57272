"""Tests for scripts/update_activity.py, using synthetic data only.

Run: python3 -m unittest discover -s tests
"""
import datetime as dt
import sys
import unittest
import xml.dom.minidom
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import update_activity as ua  # noqa: E402


def synthetic_user(counts):
    start = dt.date(2025, 12, 7)  # a Sunday
    days = [{"date": (start + dt.timedelta(i)).isoformat(), "contributionCount": n}
            for i, n in enumerate(counts)]
    weeks = [{"contributionDays": days[i:i + 7]} for i in range(0, len(days), 7)]
    return {
        "contributionsCollection": {"contributionCalendar": {
            "totalContributions": sum(counts), "weeks": weeks}},
        "repositories": {"nodes": [
            {"name": "app", "url": "https://example.invalid/app", "pushedAt": "", "isArchived": False,
             "languages": {"edges": [{"size": 600, "node": {"name": "TypeScript"}},
                                     {"size": 200, "node": {"name": "CSS"}}]}},
            {"name": "yangsy57272", "url": "", "pushedAt": "", "isArchived": False,
             "languages": {"edges": [{"size": 10_000, "node": {"name": "Python"}}]}},
            {"name": "site", "url": "https://example.invalid/site", "pushedAt": "", "isArchived": False,
             "languages": {"edges": [{"size": 200, "node": {"name": "HTML"}}]}},
        ]},
    }


class StreakTests(unittest.TestCase):
    def days(self, counts):
        return ua.calendar_days(synthetic_user(counts))

    def test_longest_and_current(self):
        self.assertEqual(ua.streaks(self.days([1, 1, 1, 0, 2, 2])), (2, 3))

    def test_today_without_contributions_keeps_streak(self):
        self.assertEqual(ua.streaks(self.days([0, 3, 3, 0])), (2, 2))

    def test_empty_calendar(self):
        self.assertEqual(ua.streaks(self.days([0, 0, 0])), (0, 0))


class LanguageTests(unittest.TestCase):
    def test_profile_repo_is_excluded_and_shares_sum_to_one(self):
        langs = ua.languages(synthetic_user([0]))
        self.assertEqual([n for n, _ in langs], ["TypeScript", "CSS", "HTML"])
        self.assertAlmostEqual(sum(p for _, p in langs), 1.0)


class RenderTests(unittest.TestCase):
    def test_svgs_are_well_formed(self):
        user = synthetic_user([i % 5 for i in range(365)])
        days = ua.calendar_days(user)
        cur, best = ua.streaks(days)
        data = dict(days=days, total=730, current=cur, longest=best, langs=ua.languages(user))
        for theme in ua.THEMES.values():
            xml.dom.minidom.parseString(ua.render(theme, data, "2026-01-01"))
            xml.dom.minidom.parseString(ua.render(theme, None, "2026-01-01"))

    def test_release_table_uses_published_releases(self):
        user = synthetic_user([0])
        app, profile, site = user["repositories"]["nodes"]
        app["latestRelease"] = {"tagName": "v1.2", "url": "https://example.invalid/app/v1.2",
                                "publishedAt": "2026-01-02T14:00:00Z"}
        profile["latestRelease"] = {"tagName": "v99", "url": "https://example.invalid/profile",
                                    "publishedAt": "2026-01-03T00:00:00Z"}
        site["latestRelease"] = None
        table = ua.release_markdown(user)
        self.assertIn("[v1.2](https://example.invalid/app/v1.2) | 2026-01-02", table)
        self.assertNotIn("v99", table)
        self.assertNotIn("site", table)
        app["latestRelease"] = None
        self.assertEqual(ua.release_markdown(user), "No public project releases yet.")

    def test_release_block_preserves_activity(self):
        readme = "<!-- releases:start -->old<!-- releases:end -->\n<!-- activity:start -->keep<!-- activity:end -->"
        result = ua.replace_block(readme, "new", "releases")
        self.assertIn("<!-- releases:start -->\nnew\n<!-- releases:end -->", result)
        self.assertIn("<!-- activity:start -->keep<!-- activity:end -->", result)

    def test_readme_block_replacement(self):
        text = "a\n<!-- activity:start -->\nold\n<!-- activity:end -->\nb"
        self.assertEqual(ua.replace_block(text, "new"),
                         "a\n<!-- activity:start -->\nnew\n<!-- activity:end -->\nb")
        with self.assertRaises(RuntimeError):
            ua.replace_block("no markers", "new")


if __name__ == "__main__":
    unittest.main()
