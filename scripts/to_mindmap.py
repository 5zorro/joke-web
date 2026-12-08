#!/usr/bin/env python3
"""Draw a web saved by blind_web.py (--json) as a radial mind map: the topic in the
middle, each layer on a ring further out, one colour per first-layer branch.

  python to_mindmap.py web.json "food preparation" > web.mindmap.svg

Open the SVG in any browser (or VS Code). Works offline. Standard library only.
"""
import html
import json
import math
import sys

RING = 230          # px between layers
FONT = 13
COLOURS = ["#d1495b", "#edae49", "#00798c", "#30638e", "#6a4c93", "#2a9d8f", "#e76f51", "#8d6e63"]


def leaves(node):
    return 1 if not node["children"] else sum(leaves(c) for c in node["children"])


def place(node, depth, start, span, out, colour):
    """Give each node an angle in the middle of its share of the circle; leaves share it equally."""
    angle = start + span / 2
    out.append((node, depth, angle, colour))
    a = start
    total = leaves(node)
    for child in node["children"]:
        share = span * leaves(child) / total
        place(child, depth + 1, a, share, out, colour)
        a += share
    return angle


def xy(depth, angle, c):
    return c + depth * RING * math.cos(angle), c + depth * RING * math.sin(angle)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        web = json.load(f)
    topic = sys.argv[2]
    depth = 1
    stack = [(n, 1) for n in web]
    while stack:
        n, d = stack.pop()
        depth = max(depth, d)
        stack += [(c, d + 1) for c in n["children"]]
    c = depth * RING + 260  # centre, with margin for the outer labels
    placed, total, a = [], sum(leaves(n) for n in web), -math.pi / 2
    for i, branch in enumerate(web):
        share = 2 * math.pi * leaves(branch) / total
        place(branch, 1, a, share, placed, COLOURS[i % len(COLOURS)])
        a += share

    where = {id(n): (d, ang) for n, d, ang, _ in placed}
    parent_of = index_parents(web, {})
    edges, labels = [], []
    for node, d, ang, colour in placed:
        x, y = xy(d, ang, c)
        pd, pa = (0, 0) if d == 1 else where[id(parent_of[id(node)])]
        px, py = xy(pd, pa, c)
        edges.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="{colour}" stroke-opacity="0.55" stroke-width="{max(1, 4 - d)}"/>')
        deg = math.degrees(ang)
        left = 90 < (deg % 360) < 270
        rot = deg + 180 if left else deg
        anchor = "end" if left else "start"
        dx = -6 if left else 6
        weight = "bold" if d == 1 else "normal"
        word = html.escape(node["word"].replace("_", " "))  # models sometimes join words with _
        labels.append(
            f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f})">'
            f'<circle r="3" fill="{colour}"/>'
            f'<text x="{dx}" dy="4" text-anchor="{anchor}" font-weight="{weight}" fill="#222">{word}</text></g>')
    size = 2 * c
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}" font-family="sans-serif" font-size="{FONT}">',
           f'<rect width="100%" height="100%" fill="white"/>', *edges, *labels,
           f'<circle cx="{c}" cy="{c}" r="70" fill="#333"/>',
           f'<text x="{c}" y="{c + 6}" text-anchor="middle" fill="white" font-size="18" font-weight="bold">{html.escape(topic)}</text>',
           "</svg>"]
    sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(svg))


def index_parents(nodes, parent_of, parent=None):
    for n in nodes:
        if parent is not None:
            parent_of[id(n)] = parent
        index_parents(n["children"], parent_of, n)
    return parent_of


if __name__ == "__main__":
    main()
