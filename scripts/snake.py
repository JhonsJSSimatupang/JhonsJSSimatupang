"""Draw a snake eating the public GitHub contribution calendar, as an animated SVG.

Usage: python snake.py <github-user> <output.svg>
"""
import datetime
import re
import sys
import urllib.request

COLORS = ['#1b2735', '#1f4a73', '#2f79b8', '#5aa9e6', '#a9dbff']
HEAD, BODY = '#f2f7fc', '#7fc4f5'
PITCH, CELL, MARGIN = 20, 16, 24
STEP, HOLD, SEGMENTS = .11, 12, 6  # seconds per cell, pause in cells, snake length


def read_calendar(user):
    req = urllib.request.Request(f'https://github.com/users/{user}/contributions',
                                 headers={'User-Agent': 'profile-snake'})
    page = urllib.request.urlopen(req, timeout=30).read().decode('utf-8')
    days = []
    for tag in re.findall(r'<td[^>]*data-date[^>]*>', page):
        date = re.search(r'data-date="([^"]+)"', tag)[1]
        level = re.search(r'data-level="(\d)"', tag)[1]
        days.append((datetime.date.fromisoformat(date), int(level)))
    if len(days) < 300:  # page layout changed: fail, so the last good image stays online
        sys.exit(f'Only {len(days)} days found in the contribution calendar')
    first = min(days)[0]
    shift = first.isoweekday() % 7
    return {divmod((d - first).days + shift, 7): level for d, level in days}


def plan_path(grid):
    food = {c for c, level in grid.items() if level}
    pos, path, eaten = (0, 3), [(0, 3)], {}
    if pos in food:
        food.discard(pos)
        eaten[pos] = 0
    while food:
        goal = min(food, key=lambda c: (abs(c[0] - pos[0]) + abs(c[1] - pos[1]), c))
        while pos != goal:
            dx, dy = goal[0] - pos[0], goal[1] - pos[1]
            pos = ((pos[0] + (1 if dx > 0 else -1), pos[1]) if dx
                   else (pos[0], pos[1] + (1 if dy > 0 else -1)))
            path.append(pos)
            if pos in food:
                food.discard(pos)
                eaten[pos] = len(path) - 1
    while pos[0] < max(x for x, _ in grid) + SEGMENTS + 1:  # leave the board
        pos = (pos[0] + 1, pos[1])
        path.append(pos)
    return path, eaten


def draw(grid):
    path, eaten = plan_path(grid)
    total = len(path) - 1 + HOLD
    seconds = total * STEP
    css, cells = [], []
    for (x, y), level in sorted(grid.items()):
        name = ''
        if level:
            at = 100 * eaten[(x, y)] / total
            name = f'c{x}_{y}'
            css.append(f'@keyframes {name}{{0%,{at:.2f}%{{fill:{COLORS[level]}}}'
                       f'{at + .3:.2f}%,99%{{fill:{COLORS[0]}}}100%{{fill:{COLORS[level]}}}}}'
                       f'.{name}{{animation:{name} {seconds:.1f}s linear infinite}}')
        cells.append(f'<rect{f" class={chr(34)}{name}{chr(34)}" if name else ""} x="{MARGIN + x * PITCH}" '
                     f'y="{MARGIN + y * PITCH}" width="{CELL}" height="{CELL}" rx="3" fill="{COLORS[level]}"/>')
    frames = []
    for i, (x, y) in enumerate(path):
        if 0 < i < len(path) - 1:
            a, b = path[i - 1], path[i + 1]
            if (b[0] - x, b[1] - y) == (x - a[0], y - a[1]):
                continue  # still going straight
        frames.append(f'{100 * i / total:.2f}%{{transform:translate({x * PITCH}px,{y * PITCH}px)}}')
    x, y = path[-1]
    frames.append(f'100%{{transform:translate({x * PITCH}px,{y * PITCH}px)}}')
    css.append(f'@keyframes move{{{"".join(frames)}}}.s{{animation:move {seconds:.1f}s linear infinite both}}'
               '@media(prefers-reduced-motion:reduce){*{animation:none!important}.s{display:none}}')
    snake = [f'<rect class="s" style="animation-delay:{i * STEP * .85:.2f}s" x="{MARGIN + i * .8:.1f}" '
             f'y="{MARGIN + i * .8:.1f}" width="{CELL - i * 1.6:.1f}" height="{CELL - i * 1.6:.1f}" rx="5" '
             f'fill="{BODY if i else HEAD}" opacity="{1 - i * .1:.1f}"/>' for i in reversed(range(SEGMENTS))]
    width = 2 * MARGIN + (max(x for x, _ in grid) + 1) * PITCH - 4
    height = 2 * MARGIN + 7 * PITCH - 4
    title = 'Snake eating my GitHub contributions'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}" role="img" aria-label="{title}"><title>{title}</title>'
            f'<style>{"".join(css)}</style>{"".join(cells)}{"".join(snake)}</svg>')


if __name__ == '__main__':
    user, target = sys.argv[1:3]
    with open(target, 'w', encoding='utf-8') as f:
        f.write(draw(read_calendar(user)))
