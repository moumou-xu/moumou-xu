import os
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from xml.etree import ElementTree as ET

import update
from snake import Calendar, render, route


class ProfileTests(unittest.TestCase):
    def test_feeds(self):
        rss = """<rss><channel><item><title>One [title]</title><link>https://blog.example/a(b)</link></item>
        <item><title>Spam</title><link>javascript:void(0)</link></item></channel></rss>"""
        self.assertIn(r"One \[title\]", update.posts(rss))
        self.assertNotIn("Spam", update.posts(rss))
        self.assertIn("a%28b%29", update.posts(rss))
        atom = '<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Entry</title><link href="https://blog.example/"/></entry></feed>'
        self.assertIn("[Entry]", update.posts(atom))

    def test_week(self):
        self.assertEqual(update.weekly('{"data":{"languages":[]}}'), "")
        data = '{"data":{"languages":[{"name":"Python","percent":100,"total_seconds":3660}]}}'
        self.assertIn("1h 01m", update.weekly(data))

    def test_route(self):
        for cells in ([], [(50, 6)], [(1, 3), (3, 0), (3, 5), (16, 0)], [(x,y) for x in range(53) for y in range(7)]):
            grid = {(x,y): int((x,y) in cells) for x in range(53) for y in range(7)}
            path = route(grid)
            self.assertTrue(set(cells).issubset(path))
            self.assertTrue(all(abs(x-u)+abs(y-v)==1 for (x,y),(u,v) in zip(path, path[1:])))
            ET.fromstring(render(grid))
        with self.assertRaises(ValueError):
            Calendar().grid()

    def test_partial_weeks(self):
        for last in range(7):
            grid = {(x, y): 0 for x in range(53) for y in range(7)
                    if (x or y >= 4) and (x < 52 or y <= last)}
            for cell in [(2, 0), (51, 6), (52, last)]:
                grid[cell] = 4
            path = route(grid)
            self.assertTrue(set(path).issubset(grid))
            self.assertIn((52, last), path)
            ET.fromstring(render(grid))

    def test_progress_matches_first_visits(self):
        grid = {(x, y): 0 for x in range(53) for y in range(7)}
        self.assertNotIn('id="progress"', render(grid))
        grid.update({(4, 3): 1, (5, 0): 4, (5, 3): 2, (5, 6): 3})
        for dark in (False, True):
            svg = ET.fromstring(render(grid, dark))
            bar = svg.find(".//{*}g[@id='progress']")
            active = svg.findall("./{*}use")
            self.assertEqual(len(bar) - 1, 4)
            self.assertEqual([e.get("fill") for e in bar[:-1]], [e.get("fill") for e in active])
            self.assertEqual(sum(int(e.get("width")) for e in bar[:-1]), int(svg.get("width")))
            self.assertEqual(bar[-1].get("visibility"), "hidden")
            css = svg.find("{*}style").text
            for cell in active:
                tick = int(cell.get("class")[1:])
                start = css.split(f"@keyframes eat{tick}{{0%,")[1].split("%")[0]
                self.assertIn(f"{start}%{{transform:scaleX", css)

    def test_activity(self):
        feed = """<feed><entry><title>moumou-xu pushed to main</title><published>2026-12-01</published>
        <link href="https://github.com/moumou-xu/moumou-xu/compare/diff"/></entry></feed>"""
        self.assertNotIn("Pushed", update.activity(feed))
        self.assertIn("Pushed", update.activity(feed.replace("/moumou-xu/compare", "/st_pre/compare")))

    def test_failure_retains_previous_data(self):
        with TemporaryDirectory() as tmp, patch.object(update, "ROOT", Path(tmp)), patch.dict(os.environ, {"GITHUB_ACTIONS":"true"}, clear=True):
            dest = Path(tmp) / "README.md"
            old = "<!-- activity:start -->\nprevious\n<!-- activity:end -->\n<!-- weekly:start -->\n<!-- weekly:end -->\n<!-- blog:start -->\n<!-- blog:end -->\n"
            dest.write_text(old, encoding="utf-8")
            with patch.object(update, "fetch", side_effect=TimeoutError):
                update.main()
            self.assertEqual(dest.read_text(encoding="utf-8"), old)
            self.assertTrue((Path(tmp) / ".profile-warning").exists())


if __name__ == "__main__":
    unittest.main()
