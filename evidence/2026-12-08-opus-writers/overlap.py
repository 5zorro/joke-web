"""Control test 2 (2026-12-08, Opus writers): overlap between joke lists.

A frozen snapshot: each evidence folder keeps the script its test was scored with, so
the numbers can be reproduced as reported. Test 1 has its own copy.

  python overlap.py prep    -> judge-input.md (shuffled, unlabelled) + key.json (hidden)
  python overlap.py score   -> reads premise-groups.json from the blind judge and prints,
                               per arm, the pair overlap, the share matching the control,
                               and distinct premises (groups touched + ungrouped jokes)

Arms are the letter of each list file: C (no web), W (gemma4:12b web), H (Haiku web).
"""
import json, random, re, sys
from pathlib import Path

HERE = Path(__file__).parent
LISTS = ["C1", "C2", "W1", "W2", "H1", "H2"]
SEED = 20261208  # fixed so the shuffle can be reproduced


def jokes(name):
    path = HERE / f"{name}.md"
    if not path.exists():
        sys.exit(f"missing joke list: {path}")
    return [m.group(1) for line in path.read_text(encoding="utf-8").splitlines()
            if (m := re.match(r"\s*\d+[.)]\s+(.*\S)", line))]


def prep():
    if (HERE / "key.json").exists() and "--force" not in sys.argv:
        sys.exit("key.json exists and premise-groups.json depends on it; pass --force to reshuffle")
    items = [(name, i + 1, j) for name in LISTS for i, j in enumerate(jokes(name))]
    random.Random(SEED).shuffle(items)
    key, lines = {}, []
    for n, (name, num, text) in enumerate(items, 1):
        jid = f"J{n:03d}"
        key[jid] = f"{name}.{num}"
        lines.append(f"{jid}. {text}")
    (HERE / "judge-input.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (HERE / "key.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
    for name in LISTS:
        print(name, len(jokes(name)), "jokes")


def score():
    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    groups = json.loads((HERE / "premise-groups.json").read_text(encoding="utf-8"))["groups"]
    group_of = {key[jid]: g for g, grp in enumerate(groups) for jid in grp["ids"]}
    lists_in = {}
    for joke, g in group_of.items():
        lists_in.setdefault(g, set()).add(joke.split(".")[0])
    own = {n: [j for j in key.values() if j.startswith(n + ".")] for n in LISTS}

    def matched(src, others):
        return sum(1 for j in own[src] if j in group_of and lists_in[group_of[j]] & set(others))

    def distinct(names):
        js = [j for n in names for j in own[n]]
        return len({group_of[j] for j in js if j in group_of}) + sum(j not in group_of for j in js)

    print(f"{'arm':<4}{'pair overlap':>16}{'match any C':>14}{'distinct premises':>20}")
    for arm in "CWH":
        a, b = f"{arm}1", f"{arm}2"
        pair = f"{matched(a, [b])}/{len(own[a])}, {matched(b, [a])}/{len(own[b])}"
        vs_c = "-" if arm == "C" else f"{matched(a, ['C1', 'C2']) + matched(b, ['C1', 'C2'])}/{len(own[a]) + len(own[b])}"
        print(f"{arm:<4}{pair:>16}{vs_c:>14}{distinct([a, b]):>20}")
    print(f"H vs W: {matched('H1', ['W1', 'W2']) + matched('H2', ['W1', 'W2'])} H jokes share a premise with a W joke")
    print(f"Groups: {len(groups)}; jokes grouped: {len(group_of)}/{len(key)}")


if __name__ == "__main__":
    cmds = {"prep": prep, "score": score}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        sys.exit("usage: python overlap.py prep [--force] | score")
    cmds[sys.argv[1]]()
