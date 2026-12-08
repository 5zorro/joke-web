---
name: joke-web
description: Generate a pile of weird raw material with a joke web, a structured lateral-thinking method (from Sally Holloway's "The Serious Guide to Joke Writing", as summarised by the maintainer). A topic is expanded into distant words by blind calls to a small local model, each word is checked for wordplay and double meanings, and every hit is forced back onto the topic. Use when the user or Claude is stumped for ideas, when the user wants lots of strange material to make content from, or for a joke web, punch-up material, or a comedy set from two topics. Not for finished scripts.
---

# Joke web

Status: **early.** Written 2026-12-04 from the maintainer's summary of the book's
exercises; how much it has been used and tested is in README.md. Paths below are relative to this
skill's folder: run the scripts as `python <this skill's folder>/scripts/...`.

## Uses

- **Comedy:** the steps below as written.
- **Stumped, the user or Claude:** the root is the stuck problem, in one line. In
  Step 4, force each hit back onto the problem as an idea or angle, not a joke.
- **Raw material for content:** the root is the content's subject. Step 4 produces
  angles, images and comparisons; the user picks and writes.

In every use the output is raw material and proposals; the user writes the content.

Authorship: the user writes the comedy. This skill produces raw material and candidate
jokes, every one a proposal the user can strike or rewrite. Quantity first: most
candidates will be trash, and that's expected.

## Where the book's exercises went

| Book exercise (maintainer's summary) | Purpose for a human | Here |
|---|---|---|
| 1. Redefine words by their sounds (our example: "counterfeit" → *counter*-feit) | starts the brain searching for patterns it normally skips | lens 1 below |
| 2. Collect words to redefine (leaf through a dictionary, or list a topic's words) | primes pattern search on a topic | layer 1 of the web |
| 3. Find redefinitions and puns in the wild (news, social media) | makes the patterns easier to see | a later `examples.md` of real hits, if wanted |
| 4. Single joke web | the core method | Steps 1-4 |
| 5. Pared-down web on one special-purpose topic | (same as 4, smaller) | not needed: run Step 1 with fewer children |
| 6. Two webs colliding | turns a few jokes into a set | Step 5 |

## Step 1: Pick the topic and name the audience

**Topic:** often the audience's world: their area of expertise, or what fills most of
their day (food, chores, paid work, family, strangers, buying from a vendor). Niche
audiences with their own house style of humour (for example a self-deprecating meme
group) need that style in mind.

**Audience:** write down, before building the web, the audience's stories and
references (a cultural narrative, a shared history, a fandom) and two or three traits.
For example: a customer-service background (the story) and agreeable, conflict-avoidant
(the traits). These are the lens for Step 4. Keep them **out of
the web**: layer 1 is written about the topic alone, so the blind layers stay free.

## Step 2: Build the web

Build a **blinded association web** with the topic as the root. This step is the one
home of that procedure; slow-thinking's proxy search builds its web the same way, from
here.

1. **Layer 1, yours:** about 8 direct associations of the root. Here, the topic's
   world: objects, places, people, processes.
2. **Layers 2 and 3, blind:** each layer-1 word is expanded into up to 5 associations,
   and each of those into up to 2 (about 50 calls, up to 128 words), by **one fresh
   call per word that sees only that word**: not the root, not its siblings (a list of
   siblings gives the topic away), not earlier answers. Blinding keeps the web from
   collapsing back to the obvious, so the blind words are mostly unrelated to the
   topic, and that distance is the point.
3. **Who makes the calls:** they don't need to be smart, only many and unprimed. A small
   local model at high temperature suits them best. With Ollama running, this script
   makes them (never pass it the root):

   ```
   python <this skill's folder>/scripts/blind_web.py --model <small local model> "cast iron pan" "flour" ...
   ```

   Options are in the script's header (`--children`, `--temperature`, `--json`). It
   exits 1 if no call got an answer. Without a local model, use a fresh subagent per
   word on the cheapest model at low effort (for Claude, Haiku). That costs real
   tokens: say so to the user first.

Example root "food preparation": cast iron pan, flour, measuring scoops, precision
kitchen scales, …

## Step 3: Check every word against the lenses

For each word below the root, note every lens that hits (a word can hit several):

1. Part of a broken-up word or saying (the expected phrase is the one the audience
   reaches for first)
2. A broken-up part you can swap out (misdirection: the audience expects the usual
   phrase and gets another)
3. A pun on all or half of the word or saying
4. Its meaning changes a lot out of context, and you can make that happen
5. Another meaning: historical, social, or recently trending
6. A homophone
7. An opposite
8. Clichés or tropes attached to the subject or the word

Words with no hit stay in the web; they can still pair up in Step 4.

## Step 4: Force each hit back onto the topic

Take each hit, and each pair of hits, and link it to the root topic. Push on
juxtaposition, irony, and "if this were true, what would follow?" Taking a nonsense
link seriously (how is a raven like a writing desk?) is where setups come from.

**Through the audience lens:** tag each joke with the audience trait or story it uses
(for the example audience above: S = service background, A = agreeable). Jokes that
use two rank highest.
Bridges from your own knowledge rather than the web (a myth, a scripture, a
historical event) are allowed; mark them as yours.

**Generalizations about groups:** a stereotype is a starting estimate, like leading a
clay pigeon: it gets close with less adjustment. Use it that way, aimed at the
audience's story and traits, and adjust the moment the real audience or the evidence
differs. Holding onto it against the evidence (anchoring, availability bias) is where
it turns into ignorant and hurtful material. In invented settings (a fantasy culture),
emphasising a culture's norms may be exactly the point.

Write every attempt down. **Bold the few that are probably better than the rest**, as
proposals for the user to judge.

## Step 5: Collide two webs (building a set)

Build a second web on a different topic. Apply the children of web A to topic B and
the children of web B to topic A, running Steps 3-4 on each crossing. Jokes that land
on both topics are the connective tissue of a set.

## Working together on one map (Freeplane)

When the user wants to stay in the loop, the web lives in a Freeplane mind map (`.mm`)
instead of a list. Freeplane is open source and saves maps as XML both sides can edit.

1. The user starts the map in Freeplane (topic plus their own words) and marks the
   nodes to grow with the question-mark icon. No marks means every branch end grows.
2. Claude runs `python <this skill's folder>/scripts/mm_web.py <map>.mm --model <model>` (add `--children
   5,2` for two layers). New words arrive grey and italic with `source=model`; the
   map is backed up to `<map>.mm.bak` first. The user reloads the map.
3. Repeat as the user adds associations of their own.
4. Comparing jokes: Claude writes its jokes (Steps 3-4) to a separate file and says
   so, but doesn't show them until the user has written theirs, so they can't prime
   the user. Then compare: overlaps, lenses each side used, branches only one side
   mined.

## Output

1. The web, layer by layer (a nested list; LLMs don't need the drawing).
2. A table: word · lenses hit · note.
3. The joke attempts, the better ones bolded, every one marked as a proposal.

## Related

- The blinded web (Step 2) is also the engine of the proxy search in
  [slow-thinking](https://github.com/5zorro/slow-thinking): one engine, two checks
  (wordplay lenses here, shared mechanism and known outcome there). What the proxy
  runs showed about each layer is in slow-thinking's EVIDENCE.md.
- `scripts/to_mindmap.py` draws a saved web (`--json`) as a radial SVG, for sharing.
- mece-alien-brainstorm finds distant links between research fields; this finds them
  between words.
