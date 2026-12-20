"""Draw a light or dark SVG from GitHub's public calendar."""
from html.parser import HTMLParser
from datetime import date, timedelta


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "td" and "data-date" in a and "data-level" in a:
            day = date.fromisoformat(a["data-date"])
            level = int(a["data-level"])
            if level not in range(5):
                raise ValueError("Unexpected calendar level")
            self.days[day] = level

    def grid(self):
        if not 350 <= len(self.days) <= 378:
            raise ValueError("Incomplete calendar")
        start = min(self.days)
        start -= timedelta(days=(start.weekday() + 1) % 7)
        return {divmod((d - start).days, 7): n for d, n in sorted(self.days.items())}


def route(grid):
    """Visit occupied columns in order, sweeping up and down within each."""
    cols = sorted({x for (x, y), v in grid.items() if v})
    if not cols:
        return []
    first = cols[0]
    y = min(row for (x, row), v in grid.items() if v and x == first)
    x = max(first - 9, 0)
    while (x, y) not in grid:
        x += 1
    path = [(x, y)]
    for col in cols:
        rows = [r for (c, r), v in grid.items() if c == col and v]
        while x < col:
            # The last week only has cells through today. Turn before entering it.
            if (x + 1, y) not in grid:
                target = min(rows, key=lambda r: abs(y - r))
                while y != target:
                    y += 1 if target > y else -1
                    path.append((x, y))
            x += 1
            path.append((x, y))
        for target in sorted({min(rows), max(rows)}, key=lambda r: abs(y - r)):
            while y != target:
                y += 1 if target > y else -1
                path.append((x, y))
    while (x + 1, y) in grid:
        x += 1
        path.append((x, y))
    return path


def render(grid, dark=False):
    colors = (["#202b37", "#124537", "#147356", "#21a875", "#55dfab"] if dark else
              ["#e8eef2", "#b0e7d1", "#65c79f", "#19996d", "#09694f"])
    ink = "#ff9975" if dark else "#d94d24"
    path = route(grid)
    width = (max(x for x, _ in grid) + 1) * 16
    height = 160 if path else 112
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
             '<title>Xu Junhao · GitHub contributions over the past year</title>']
    ticks = max(42, len(path) + 16)
    duration = min(32, ticks * .16)
    step = duration / ticks
    hits = {}
    for i, pos in enumerate(path):
        if grid.get(pos):
            hits.setdefault(pos, i)
    lines += ['<style>', f'.day{{fill:{colors[0]}}}', '.snake{opacity:0}',
              '@media (prefers-reduced-motion:no-preference){',
              f'.snake{{animation:move {duration:.3f}s linear infinite}}',
              '@keyframes move{']
    for i, (x, y) in enumerate(path):
        opacity = min(1, (len(path) - i) / 3)
        lines.append(f'{100*i/ticks:.3f}%{{transform:translate({16*x}px,{16*y}px);opacity:{opacity:.2f}}}')
    if path:
        x, y = path[-1]
        lines.append(f'{100*len(path)/ticks:.3f}%,100%{{transform:translate({16*x}px,{16*y}px);opacity:0}}')
    lines.append('}')
    for pos, i in hits.items():
        lines += [f'.d{i}{{animation:eat{i} {duration:.3f}s linear infinite}}',
                  f'@keyframes eat{i}{{0%,{100*i/ticks:.3f}%{{opacity:1}}'
                  f'{100*(i+.5)/ticks:.3f}%,{100*(ticks-7)/ticks:.3f}%{{opacity:0}}100%{{opacity:1}}}}']
    if hits:
        # Uncover one equal share of the bar on each first visit, in path order.
        lines += [f'.remaining{{transform-origin:{width}px 0;animation:collect {duration:.3f}s linear infinite}}',
                  '@keyframes collect{']
        for n, tick in enumerate(hits.values()):
            lines += [f'{100*tick/ticks:.3f}%{{transform:scaleX({1-n/len(hits):.6f})}}',
                      f'{100*(tick+.5)/ticks:.3f}%{{transform:scaleX({1-(n+1)/len(hits):.6f})}}']
        lines += [f'{100*(ticks-7)/ticks:.3f}%{{transform:scaleX(0)}}100%{{transform:scaleX(1)}}}}',
                  '.remaining{visibility:visible}']
    lines += ['}', '</style>', '<defs><rect id="cell" x="2" y="2" width="12" height="12" rx="3"/></defs>',
              '<g class="day">']
    for x, y in grid:
        lines.append(f'<use href="#cell" x="{16*x}" y="{16*y}"/>')
    lines.append('</g>')
    for (x, y), i in hits.items():
        lines.append(f'<use class="d{i}" href="#cell" x="{16*x}" y="{16*y}" fill="{colors[grid[x,y]]}"/>')
    if hits:
        lines.append('<g id="progress" shape-rendering="crispEdges">')
        for n, pos in enumerate(hits):
            left = round(n * width / len(hits))
            right = round((n + 1) * width / len(hits))
            lines.append(f'<rect x="{left}" y="144" width="{right-left}" height="12" fill="{colors[grid[pos]]}"/>')
        # With reduced motion, the complete static color distribution stays visible.
        lines += [f'<rect class="remaining" visibility="hidden" y="144" width="{width}" height="12" fill="{colors[0]}"/>',
                  '</g>']
    if path:
        for k in reversed(range(7)):
            size = 13 - k
            edge = (16 - size) / 2
            lines += [f'<g class="snake" style="animation-delay:{k*step:.4f}s">',
                      f'<rect x="{edge}" y="{edge}" width="{size}" height="{size}" rx="4" fill="{ink}" opacity="{1-k*.105:.3f}"/>']
            if k == 0:
                lines.append('<path stroke="#fff" stroke-width="2" d="M7 5v2m4-2v2"/>')
            lines.append('</g>')
    return '\n'.join(lines + ['</svg>', ''])
