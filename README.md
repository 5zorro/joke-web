# joke-web

A skill for Claude (or any agent that reads an instructions file) that produces a pile
of weird raw material: jokes, angles, comparisons, ideas for a stuck problem.

It adapts the joke web from Sally Holloway's *The Serious Guide to Joke Writing*, a
structured way to think laterally. A topic is expanded into distant words by model
calls that are never told the topic, so the web can't collapse back to the obvious.
Each word is checked against eight wordplay lenses (puns, homophones, broken-up
sayings, double meanings, opposites, clichés...), and every hit is forced back onto the
topic. Most results are trash; quantity is the point.

Uses: comedy (single webs, or two webs collided to build a set), getting unstuck, and
raw material for content. The person writes the final content; everything the skill
produces is a proposal.

The method is in [`SKILL.md`](skills/joke-web/SKILL.md). It is a paraphrase of the book's exercises, not
a copy; read the book for the real thing.

**Status: early.** Used by the maintainer for two comedy webs and two proxy searches
inside unattended research runs (results in slow-thinking's
[EVIDENCE.md](https://github.com/5zorro/slow-thinking/blob/main/EVIDENCE.md)), and in
the two controlled tests below.

**Does it help?** In two controlled tests (same prompt, fresh agents, a blind judge
grouping jokes by premise), writers using the web produced more varied jokes than
writers without it: with Opus 5.5 writers, 43-45 distinct premises per 60 jokes instead
of 33, and two separate runs repeated each other less (9-12 of 30 jokes instead of 16).
That is variety, not funniness, which hasn't been tested. Method, data and limits:
[evidence/](evidence/README.md).

## Install

As a Claude Code plugin (Claude Code 2.1.275 or later):

```
/plugin install joke-web --marketplace 5zorro/joke-web
```

The skill builds its web with the "blinded association web" defined in
[slow-thinking](https://github.com/5zorro/slow-thinking), and expects that repo cloned
beside this one:

```bash
git clone https://github.com/5zorro/slow-thinking.git
git clone https://github.com/5zorro/joke-web.git
```

The web needs many tiny model calls, each fresh and shown only one word.
`skills/joke-web/scripts/blind_web.py` (Python, standard library only) makes them
against a local [Ollama](https://ollama.com) model; without one, the agent falls back
to one cheap subagent per word, which costs real tokens.

Without the plugin, link the skill's folder from the clone into your Claude skills
folder, so the clone stays the one copy and `git pull` updates the skill:

```bash
# Linux / macOS / WSL
ln -s "$PWD/joke-web/skills/joke-web" ~/.claude/skills/joke-web
```

```powershell
# Windows (a junction needs no admin rights)
New-Item -ItemType Junction -Path "$HOME\.claude\skills\joke-web" -Target "$PWD\joke-web\skills\joke-web"
```

Optionally, add a line to `~/.claude/CLAUDE.md` saying when to use it (for example:
when you or Claude are stumped, or when you want a lot of raw material).

## Working on a map together

To stay in the loop, keep the web in a [Freeplane](https://www.freeplane.org) mind map
(open source). You draw the topic and your own words and mark nodes with the
question-mark icon; `skills/joke-web/scripts/mm_web.py` grows the marked nodes (or
every branch end) in the same file, in grey italics tagged `source=model`, so your nodes and the
model's stay distinguishable. Reload, add your own associations, repeat.

To share a finished web as a picture, `skills/joke-web/scripts/to_mindmap.py` draws it
as a radial SVG with the topic in the middle.

## What it sends and stores

- `blind_web.py` and `mm_web.py` send one word per call, never the topic, to an
  Ollama server: by default the one on your own machine (`127.0.0.1:11434`), or the
  address in `OLLAMA_HOST`. Nothing else leaves the machine.
- Without Ollama, the web is built by subagents of your own Claude session instead,
  each shown one word.
- The scripts write only the files you name (`--json`, a mind map, an SVG). The skill
  keeps no data of its own.

## Works with

- [slow-thinking](https://github.com/5zorro/slow-thinking): its proxy search uses the
  same web, with a different check on each word (shared mechanism and known outcome
  instead of wordplay).
- [mece-alien-brainstorm](https://github.com/5zorro/mece-alien-brainstorm): finds
  distant links between research fields; this finds them between words.

## License

Copyright (C) 2026 5zorro

This work is free software: you can redistribute it and/or modify it under the terms
of the GNU Affero General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version
(`AGPL-3.0-or-later`). See [LICENSE](LICENSE).

It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR
PURPOSE. See the GNU Affero General Public License for more details.
