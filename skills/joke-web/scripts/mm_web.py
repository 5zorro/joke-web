#!/usr/bin/env python3
"""Grow a Freeplane mind map (.mm) with blind associations, keeping you in the loop.

You draw the map in Freeplane; this adds the model's associations to the same file.

Which nodes grow: every node you marked with Freeplane's question-mark icon ("help").
If none are marked, every branch end (a node with no children). The root, the topic,
is never sent to the model. Each call sees one word only (blind_web.ask), so the model
can't work out the topic.

What it adds: children in grey italics with the attribute source=model, so you can
always tell your nodes from the model's. The question-mark icon is removed from each
node it expands, so the next pass doesn't repeat it.

  python mm_web.py map.mm --model gemma4:latest
  python mm_web.py map.mm --model gemma4:12b --children 5,2

Before writing, it copies the map to map.mm.bak. If the map was saved by someone else
during the run, it writes map.mm.new instead, so neither version is lost. A pass that
would make more than --max-calls calls stops before starting. Close the map in
Freeplane, or reload it, after a pass. Standard library only; needs Ollama running (see blind_web.py).
"""
import argparse
import html
import os
import random
import re
import shutil
import sys
import time
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blind_web import (  # noqa: E402  one home for the blind calls and their defaults
    DEFAULT_TEMPERATURE, DEFAULT_TIMEOUT, children_arg, expand)

MARK = "help"            # Freeplane's question-mark icon
MODEL_COLOUR = "#808080"


def text_of(node):
    """A node's plain text: the TEXT attribute, or its rich-text (HTML) content."""
    if node.get("TEXT") is not None:
        raw = node.get("TEXT")
    else:
        rich = node.find("richcontent[@TYPE='NODE']")
        raw = ET.tostring(rich, encoding="unicode") if rich is not None else ""
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", raw)).split())


def targets(root):
    marked = [n for n in root.iter("node") if n is not root and n.find(f"icon[@BUILTIN='{MARK}']") is not None]
    if marked:
        return marked
    return [n for n in root.iter("node") if n is not root and n.find("node") is None]


def add_children(parent, words):
    """Append the expanded words under parent, styled and tagged as the model's."""
    for w in words:
        now = str(int(time.time() * 1000))
        child = ET.SubElement(parent, "node", {
            "TEXT": w["word"], "ID": f"ID_{random.randrange(10**9, 10**10)}",
            "CREATED": now, "MODIFIED": now, "COLOR": MODEL_COLOUR})
        ET.SubElement(child, "font", {"ITALIC": "true"})
        ET.SubElement(child, "attribute", {"NAME": "source", "VALUE": "model"})
        add_children(child, w["children"])


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("map", help="a Freeplane .mm file")
    p.add_argument("--model", required=True, help="an Ollama model, e.g. gemma4:latest")
    p.add_argument("--children", type=children_arg, default="5", help="associations per word, per layer (e.g. 5 or 5,2)")
    p.add_argument("--temperature", type=float, default=DEFAULT_TEMPERATURE)
    p.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT)
    p.add_argument("--max-calls", type=int, default=100,
                   help="stop before starting if the pass would need more calls (default 100)")
    a = p.parse_args()
    layers = a.children
    started = os.path.getmtime(a.map)

    tree = ET.parse(a.map, parser=ET.XMLParser(target=ET.TreeBuilder(insert_comments=True)))
    root = tree.getroot().find("node")
    todo = targets(root)
    if not todo:
        sys.exit("Nothing to expand: the map has only its root.")
    calls, per = 0, 1
    for n in layers[:-1]:
        per = per * n + 1
    calls = len(todo) * per  # one call per word that still has a layer below it
    if calls > a.max_calls:
        sys.exit(f"{len(todo)} node(s) to grow would take about {calls} calls (over --max-calls "
                 f"{a.max_calls}). Mark fewer nodes with the question mark, or raise --max-calls.")
    print(f"Expanding {len(todo)} node(s), about {calls} calls: " + ", ".join(text_of(n) for n in todo),
          file=sys.stderr)

    added, tally = 0, {"ok": 0, "failed": 0}
    for node in todo:
        word = text_of(node)
        if not word:
            continue
        grown = expand(a.model, [word], layers, a.temperature, a.timeout, tally)[0]["children"]
        if not grown:  # keep the user's mark when nothing came back, so the next pass retries it
            continue
        add_children(node, grown)
        added += sum(1 for _ in _walk(grown))
        for icon in node.findall(f"icon[@BUILTIN='{MARK}']"):
            node.remove(icon)

    if not added:
        sys.exit(f"Nothing added ({tally['failed']} calls failed); the map is unchanged. "
                 "Is Ollama running, and is the model name right?")
    out = a.map
    if os.path.getmtime(a.map) != started:  # saved in Freeplane during the run: don't overwrite it
        out = a.map + ".new"
        print(f"The map changed during the run; writing {out} instead.", file=sys.stderr)
    else:
        shutil.copyfile(a.map, a.map + ".bak")
    tree.write(out, encoding="us-ascii")  # non-ASCII becomes &#...; as Freeplane writes it
    print(f"Added {added} model node(s) to {out}; {tally['failed']} calls failed.", file=sys.stderr)


def _walk(nodes):
    for n in nodes:
        yield n
        yield from _walk(n["children"])


if __name__ == "__main__":
    main()
