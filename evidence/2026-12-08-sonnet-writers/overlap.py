"""Control test 1 (2026-12-08, Sonnet writers): overlap between joke lists.

A frozen snapshot: each evidence folder keeps the script its test was scored with, so
the numbers can be reproduced as reported. Test 2 has its own copy.

  python overlap.py prep    -> judge-input.md (shuffled, unlabelled) + key.json (hidden)
  python overlap.py score   -> reads premise-groups.json from the blind judge, prints
                               premise overlap and lexical overlap per pair
"""
import itertools, json, random, re, sys
from pathlib import Path

HERE = Path(__file__).parent
LISTS = ["C1", "C2", "W1", "W2"]
SEED = 20261208  # fixed so the shuffle can be reproduced
STOP = set("""a an the and or but if of to in on at for with by from as is are was were be
been being it its this that these those i you he she we they me him her us them my your
our their what which who whom when where why how not no do does did done just so than
then too very can will would should could have has had i'm you're it's don't can't
there here all any some one up out about into over again more most get got""".split())


def jokes(name):
    path = HERE / f"{name}.md"
    if not path.exists():
        sys.exit(f"missing joke list: {path}")
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*\d+[.)]\s+(.*\S)", line)
        if m:
            out.append(m.group(1))
    return out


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


def words(text):
    ws = re.findall(r"[a-z']+", text.lower())
    return {w.rstrip("s") for w in ws if w not in STOP and len(w) > 2}


def lexical(a, b):
    """Share of jokes in a whose closest joke in b shares >= 30% of content words."""
    if not a or not b:
        return 0.0, 0.0
    best = []
    for x in a:
        wx = words(x)
        best.append(max(len(wx & words(y)) / max(1, len(wx | words(y))) for y in b))
    return sum(best) / len(best), sum(s >= 0.3 for s in best) / len(best)


def score():
    key = json.loads((HERE / "key.json").read_text(encoding="utf-8"))
    groups = json.loads((HERE / "premise-groups.json").read_text(encoding="utf-8"))["groups"]
    group_of = {}
    for g, grp in enumerate(groups):
        for jid in grp["ids"]:
            group_of[key[jid]] = g
    members = {}  # group -> set of lists it has jokes from
    for joke, g in group_of.items():
        members.setdefault(g, set()).add(joke.split(".")[0])

    def matched(src, others):
        """Share of src's jokes whose premise group holds a joke from any of others."""
        own = [j for j in key.values() if j.startswith(src + ".")]
        hit = [j for j in own if j in group_of and members[group_of[j]] & set(others)]
        return len(hit), len(own)

    print("Premise overlap (blind judge): share of A's jokes sharing a premise with B")
    for a, b in [("C1", "C2"), ("C2", "C1"), ("W1", "W2"), ("W2", "W1")]:
        h, n = matched(a, [b])
        print(f"  {a} -> {b}: {h}/{n}")
    for w in ["W1", "W2"]:
        h, n = matched(w, ["C1", "C2"])
        print(f"  {w} -> any C: {h}/{n}")
    for c in ["C1", "C2"]:
        h, n = matched(c, ["W1", "W2"])
        print(f"  {c} -> any W: {h}/{n}")
    print("Repeats inside one list (jokes in a group with another joke from the same list):")
    for name in LISTS:
        own = [j for j in group_of if j.startswith(name + ".")]
        rep = sum(1 for j in own
                  if sum(1 for k in own if group_of[k] == group_of[j]) > 1)
        print(f"  {name}: {rep}")
    print("Lexical overlap: mean best Jaccard, share >= 0.3")
    J = {n: jokes(n) for n in LISTS}
    for a, b in [("C1", "C2"), ("W1", "W2"), ("W1", "C1"), ("W2", "C2")]:
        m, s = lexical(J[a], J[b])
        print(f"  {a} vs {b}: {m:.2f}, {s:.0%}")
    print("Distinct premises (groups touched + ungrouped jokes):")
    for arm in "CW":
        js = [j for j in key.values() if j[0] == arm]
        print(f"  {arm}: {len({group_of[j] for j in js if j in group_of}) + sum(j not in group_of for j in js)}")
    print(f"Groups: {len(groups)} with 2+ jokes; jokes grouped: {len(group_of)}/{len(key)}")


if __name__ == "__main__":
    cmds = {"prep": prep, "score": score}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        sys.exit("usage: python overlap.py prep [--force] | score")
    cmds[sys.argv[1]]()
