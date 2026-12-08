"""Assemble the Haiku blind webs (test 2) from the raw replies saved by hand.

clean() is the fixed rule applied to every reply: use lines (or commas if the reply is
one line); drop lines ending in ':'; keep the right side of an arrow or of 'X: ';
cut an item at ' — ' or ', ' (Haiku's explanations); strip quotes and (parentheses);
drop an exact echo of the parent word and duplicates; keep the first n."""
import json, re
from H1_layer3_raw import RAW as H1L3
from H2_layer3_raw import RAW as H2L3

def clean(parent, reply, n):
    lines = [l for l in reply.split("\n") if l.strip()]
    items = lines if len(lines) > 1 else re.split(r",", reply)
    out = []
    for it in items:
        it = it.strip()
        if it.endswith(":"):
            continue
        it = it.split("→")[-1]
        it = it.split(": ")[-1]
        it = re.split(r" — |, ", it)[0]
        it = re.sub(r"\(.*?\)", "", it).strip().strip('"').strip().rstrip(".")
        if it and it.lower() != parent.lower() and it.lower() not in [o.lower() for o in out]:
            out.append(it)
    return out[:n]

raw2 = json.load(open("H-layer2-raw.json", encoding="utf-8"))
for web, l3 in (("H1", H1L3), ("H2", H2L3)):
    nodes, total = [], 0
    for parent, reply in raw2[web].items():
        kids = []
        for w in clean(parent, reply, 5):
            gk = clean(w, l3[w], 2)
            kids.append({"word": w, "children": [{"word": g, "children": []} for g in gk]})
            total += 1 + len(gk)
        nodes.append({"word": parent, "children": kids})
        total += 1
    json.dump({"topic": "indicate your order", "source": "claude haiku, low effort, one fresh subagent per word", "nodes": nodes},
              open(f"{web}-web.json", "w", encoding="utf-8"), indent=1)
    with open(f"{web}-web.md", "w", encoding="utf-8") as f:
        for n1 in nodes:
            f.write(f"- {n1['word']}\n")
            for n2 in n1["children"]:
                f.write(f"  - {n2['word']}\n")
                for n3 in n2["children"]:
                    f.write(f"    - {n3['word']}\n")
    print(web, total, "words")
