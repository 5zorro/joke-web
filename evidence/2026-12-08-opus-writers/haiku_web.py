"""Assemble the Haiku blind webs (test 2) from the subagents' raw replies.

The replies came back as messages, not files, and were copied by hand into
H-layer2-raw.json and H-layer3-raw.json, so a copying slip is possible; spot-check a
reply against the web before relying on one word. clean() is the fixed rule applied to
every reply: use lines (or commas if the reply is one line); drop lines ending in ':';
keep the right side of an arrow or of 'X: '; cut an item at ' — ' or ', ' (Haiku's
explanations); strip quotes and (parentheses); drop an exact echo of the parent word
and duplicates; keep the first n. Output: <web>-web.json in the same bare-list shape
as scripts/blind_web.py --json, and <web>-web.md."""
import json, re
from pathlib import Path

HERE = Path(__file__).parent


def clean(parent, reply, n):
    lines = [l for l in reply.split("\n") if l.strip()]
    items = lines if len(lines) > 1 else reply.split(",")
    out = []
    for it in items:
        it = it.strip()
        if it.endswith(":"):
            continue
        it = it.split("→")[-1].split(": ")[-1]
        it = re.split(r" — |, ", it)[0]
        it = re.sub(r"\(.*?\)", "", it).strip().strip('"').strip().rstrip(".")
        if it and it.lower() != parent.lower() and it.lower() not in [o.lower() for o in out]:
            out.append(it)
    return out[:n]


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def main():
    layer2, layer3 = load("H-layer2-raw.json"), load("H-layer3-raw.json")
    for web in ("H1", "H2"):
        nodes, total = [], 0
        for parent, reply in layer2[web].items():
            kids = []
            for w in clean(parent, reply, 5):
                grandkids = clean(w, layer3[web][w], 2)
                kids.append({"word": w, "children": [{"word": g, "children": []} for g in grandkids]})
                total += 1 + len(grandkids)
            nodes.append({"word": parent, "children": kids})
            total += 1
        (HERE / f"{web}-web.json").write_text(json.dumps(nodes, indent=1, ensure_ascii=False), encoding="utf-8")
        lines = []
        for n1 in nodes:
            lines.append(f"- {n1['word']}")
            for n2 in n1["children"]:
                lines.append(f"  - {n2['word']}")
                lines += [f"    - {n3['word']}" for n3 in n2["children"]]
        (HERE / f"{web}-web.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(web, total, "words")


if __name__ == "__main__":
    main()
