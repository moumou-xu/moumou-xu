"""Refresh only the delimited parts of the profile. Python 3.10+, no packages."""
import json
import os
import re
from pathlib import Path
from urllib.parse import urlsplit, quote
from urllib.request import Request, urlopen, HTTPRedirectHandler, build_opener
from xml.etree import ElementTree as ET

from snake import Calendar, render

ROOT = Path(__file__).resolve().parents[2]
USER = "moumou-xu"
GITHUB = "https://github.com/"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def fetch(url, token=None):
    if not url.startswith("https://"):
        raise ValueError("Expected HTTPS")
    request = Request(url, headers={"User-Agent": "moumou-xu-profile"})
    if token:
        request.add_header("Authorization", "Bearer " + token)
    # An OAuth header must never follow a redirect to a different host.
    open_url = build_opener(NoRedirect()).open if token else urlopen
    with open_url(request, timeout=20) as response:
        data = response.read(2_000_001)
    if len(data) > 2_000_000:
        raise ValueError("Oversized response")
    return data.decode("utf-8-sig")


def section(text, name, body):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError("Check README markers")
    before, tail = text.split(start)
    _, after = tail.split(end)
    return before + start + "\n" + (body + "\n" if body else "") + end + after


def xml(raw):
    if re.search(r'<!DOCTYPE|<!ENTITY', raw, re.I):
        raise ValueError("Unexpected XML declaration")
    return ET.fromstring(raw)


def label(s):
    return re.sub(r'([\\\[\]*_\x60~<>|&])', r'\\\1', " ".join(s.split())[:150])


def posts(raw):
    feed = xml(raw)
    items = feed.findall(".//{*}item") or feed.findall(".//{*}entry")
    links = {}
    for item in items:
        title = label(item.findtext("{*}title", ""))
        for tag in item.findall("{*}link"):
            if tag.get("rel", "alternate") != "alternate":
                continue
            url = (tag.get("href") or tag.text or "").strip()
            parsed = urlsplit(url)
            if title and parsed.scheme in {"http", "https"} and parsed.hostname:
                links.setdefault(quote(url, safe=":/#?&=%+@,;-._"), title)
                break
        if len(links) == 5:
            break
    if not links:
        raise ValueError("No articles found in feed")
    return "## Blog posts\n\n" + "\n".join(f"- [{t}]({u})" for u, t in links.items())


def weekly(raw):
    stats = json.loads(raw)["data"]
    rows = []
    for lang in stats["languages"][:5]:
        sec = int(lang["total_seconds"])
        if sec > 0:
            time = f"{sec // 3600}h {sec // 60 % 60:02d}m" if sec >= 60 else "<1m"
            rows.append(f"- **{label(lang['name'])}** · {time} · {float(lang['percent']):.1f}%")
    return "## Coding time over the last 7 days\n\n" + "\n".join(rows) if rows else ""


def activity(raw):
    feed = xml(raw)
    if not feed.tag.endswith("feed"):
        raise ValueError("Expected a public Atom feed")
    rows = []
    for item in feed.findall("{*}entry"):
        title = " ".join(item.findtext("{*}title", "").split())
        date = item.findtext("{*}published", "")[:10]
        link = item.find("{*}link")
        if link is None or not re.fullmatch(r"\d{4}-\d\d-\d\d", date):
            continue
        match = re.match(r"https://github\.com/([\w.-]+)/([\w.-]+)(?:/|$)", link.get("href", ""))
        if not match or match[1].lower() != USER or match[2].lower() == USER:
            continue
        name = match[2]
        title = title.removeprefix(USER + " ")
        actions = {"pushed": "Pushed commits", "created a branch": "Created a branch",
                   "opened a pull request": "Opened a pull request", "opened an issue": "Opened an issue",
                   "released": "Published a release", "merged": "Merged a pull request"}
        verb = next((action for prefix, action in actions.items() if title.startswith(prefix)), None)
        if not verb:
            continue
        if verb == "Created a branch":
            branch = re.search(r'title="refs/heads/([A-Za-z0-9._/-]+)"', item.findtext("{*}content", ""))
            if branch:
                verb = f"Created the `{branch[1]}` branch"
        row = f"- {date} · [{name}]({GITHUB}{USER}/{name}) · {verb}"
        if row not in rows:
            rows.append(row)
        if len(rows) == 5:
            break
    return "\n".join(rows) or f"[Browse my public repositories]({GITHUB}{USER}?tab=repositories)"


def calendar(raw):
    parser = Calendar()
    parser.feed(raw)
    grid = parser.grid()
    for suffix, dark in (("", False), ("-dark", True)):
        (ROOT / "assets" / f"snake{suffix}.svg").write_text(render(grid, dark), encoding="utf-8")


def main():
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    feed = os.getenv("BLOG_FEED_URL")
    token = os.getenv("WAKATIME_TOKEN")
    sources = {
        "calendar": lambda: calendar(fetch(f"{GITHUB}users/{USER}/contributions")),
        "activity": lambda: activity(fetch(f"{GITHUB}{USER}.atom")),
        "blog": lambda: posts(fetch(feed)) if feed else "",
        "weekly": lambda: weekly(fetch("https://wakatime.com/api/v1/users/current/stats/last_7_days", token)) if token else "",
    }
    for name, get in sources.items():
        try:
            result = get()
            if result is not None:
                text = section(text, name, result)
        except Exception as exc:
            # Keep previous data. Never print URLs, headers or token values.
            print(f"::warning::{name} unavailable ({type(exc).__name__})")
            if os.getenv("GITHUB_ACTIONS"):
                (ROOT / ".profile-warning").touch()
    readme.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
