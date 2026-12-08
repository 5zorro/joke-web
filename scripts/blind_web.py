#!/usr/bin/env python3
"""Expand a blinded association web with a local Ollama model.

Every call is fresh and sees exactly one word: the parent it expands. The model is
never shown the topic, the sibling words, or any earlier answer, so it can't infer
the topic and drift back to it. /api/generate is stateless when no `context` is
sent, which is what makes each call fresh.

Usage:
  python blind_web.py --model <ollama model> "cast iron pan" "flour" "oven timer" ...
  python blind_web.py --model <ollama model> --children 5,2 --temperature 1.3 --json web.json WORD ...

The words on the command line are layer 1 (you write those; they may know the topic).
--children gives how many associations each layer asks for, outermost last.
Prints the web as a nested markdown list. Exits 1 if no call got an answer, so an
outage can't pass for a web of only the input words.

Standard library only. OLLAMA_HOST overrides the server (default 127.0.0.1:11434).
"""
import argparse
import http.client
import json
import os
import random
import re
import sys
import urllib.error
import urllib.request

PROMPT = (
    'List {n} different words or short phrases that "{word}" makes you think of. '
    "Any link counts: sound, spelling, meaning, slang, history, places, people, "
    "objects, feelings. Be varied and surprising. One per line, no numbering, "
    "no explanations."
)


DEFAULT_TEMPERATURE = 1.2   # higher = stranger; above ~1.5 output turns to noise
DEFAULT_TIMEOUT = 120       # seconds per call
CALL_ERRORS = (OSError, ValueError, http.client.HTTPException)  # network, bad JSON, broken reply


def host():
    """Ollama's address from OLLAMA_HOST, read the way Ollama itself reads it."""
    h = os.environ.get("OLLAMA_HOST", "") or "127.0.0.1:11434"
    h = h.split("://", 1)[-1].rstrip("/")
    if h.startswith("0.0.0.0"):            # a listen-on-all-interfaces setting, not a target
        h = "127.0.0.1" + h[len("0.0.0.0"):]
    if ":" not in h:
        h += ":11434"
    return "http://" + h


def children_arg(text):
    """--children: comma-separated positive counts, one per layer."""
    try:
        layers = [int(x) for x in text.split(",") if x.strip()]
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a list of numbers: {text!r}")
    if not layers or min(layers) < 1:
        raise argparse.ArgumentTypeError("each layer needs at least 1 association")
    return layers


def ask(model, word, n, temperature, timeout):
    body = {
        "model": model,
        "prompt": PROMPT.format(n=n, word=word),
        "stream": False,
        # Thinking models (gemma4:12b) otherwise spend the whole num_predict on hidden
        # reasoning and return an empty reply. See gotchas.md G-01.
        "think": False,
        "options": {
            "temperature": temperature,
            "top_p": 0.95,
            "seed": random.randrange(2**31),  # a new draw every call
            "num_predict": 40 * n,
            # A one-word prompt needs a tiny context. Without this the Ollama app loaded
            # gemma4:12b at 131k and generated ~8x slower per token. See gotchas.md G-02.
            "num_ctx": 4096,
        },
    }
    req = urllib.request.Request(
        host() + "/api/generate",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            reply = json.load(r)
    except urllib.error.HTTPError as e:  # keep Ollama's reason, e.g. "model not found"
        raise OSError(f"{e} {e.read().decode('utf-8', 'replace')[:200]}") from None
    text = reply.get("response", "")
    if not text.strip():  # the failure gotchas.md G-01 records; report it if it comes back
        print(f"warning: empty reply for {word!r} (done_reason={reply.get('done_reason')})", file=sys.stderr)
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    out, seen = [], {word.lower()}
    for line in text.splitlines():
        line = re.sub(r"<[^>]*>", "", line)  # stray HTML tags seen from gemma4 at temperature 1.2
        item = re.sub(r"^\s*(?:[-*•]|\d+[.)])\s*", "", line).strip().strip("\"'*.")
        if item and len(item) <= 60 and item.lower() not in seen:
            seen.add(item.lower())
            out.append(item)
    return out[:n]


def expand(model, words, layers, temperature, timeout, tally=None):
    """Return [{"word": w, "children": [...]}, ...], one fresh call per word.

    A failed call is reported and skipped, so one bad reply can't lose the run.
    tally, if given, counts {"ok": n, "failed": n} calls."""
    tally = {"ok": 0, "failed": 0} if tally is None else tally
    if not layers:
        return [{"word": w, "children": []} for w in words]
    nodes = []
    for w in words:
        try:
            kids = ask(model, w, layers[0], temperature, timeout)
            tally["ok"] += 1
        except CALL_ERRORS as e:
            print(f"warning: no answer for {w!r}: {e}", file=sys.stderr)
            tally["failed"] += 1
            kids = []
        nodes.append({"word": w, "children": expand(model, kids, layers[1:], temperature, timeout, tally)})
    return nodes


def markdown(nodes, depth=0):
    for node in nodes:
        yield "  " * depth + "- " + node["word"]
        yield from markdown(node["children"], depth + 1)


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("words", nargs="+", help="layer 1: the words around the topic")
    p.add_argument("--model", required=True, help="an Ollama model, e.g. gemma3:4b")
    p.add_argument("--children", type=children_arg, default="5,2", help="associations per word, per layer")
    p.add_argument("--temperature", type=float, default=DEFAULT_TEMPERATURE,
                   help="higher = stranger; above ~1.5 output turns to noise")
    p.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT, help="seconds per call")
    p.add_argument("--json", help="also save the web as JSON to this file")
    a = p.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")  # models emit emoji; the Windows console default can't
    tally = {"ok": 0, "failed": 0}
    web = expand(a.model, a.words, a.children, a.temperature, a.timeout, tally)
    print("\n".join(markdown(web)))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(web, f, indent=1, ensure_ascii=False)
    print(f"{tally['ok']} calls answered, {tally['failed']} failed", file=sys.stderr)
    if not tally["ok"]:
        sys.exit("No call got an answer: is Ollama running, and is the model name right?")


if __name__ == "__main__":
    main()
