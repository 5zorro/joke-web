# Prompts used in the 2026-12-08 tests

Exact text, except that local folder paths are replaced with `<joke-web>` (this
repository's folder) and `<scratch>` (a temporary folder outside it). Every agent
started fresh, with no earlier conversation.

## Writers

Common first paragraph, for every writer in both tests:

> Make 30 jokes about the topic "indicate your order". The audience has an agreeable
> disposition (people who tend to go along, avoid conflict and want to please) and a
> cultural narrative of customer service (their background is working in customer
> service).

**C (no web)**, both tests, then:

> Rules for this task:
> - Write the jokes yourself. Do not use, load or read the joke-web skill, the
>   mece-alien-brainstorm skill, or any brainstorming method or file on this computer.
>   Do not search the web. Do not read any other files.
> - Write the jokes to this file: `<joke-web>/runs/<test>/C1.md`
>   Format: one joke per line, numbered "1. ", "2. " and so on. A joke that needs two
>   lines (setup and punchline) stays on one line. No headings, notes or commentary in
>   the file.
> - If you can't make 30, write as many as you can.
>
> Reply with one line only: "done: N jokes".

**W, test 1 (Sonnet)**, then:

> - Use the joke-web skill: read `<joke-web>/SKILL.md` and follow it to make the jokes.
>   Ollama is running at 127.0.0.1:11434; use model gemma4:12b for the blind calls. You
>   are working alone: skip the Freeplane section, there is no map and no user to wait
>   for.
> - Save the web and your working notes (lens hits, which jokes you bolded) to
>   `W1-work.md` (and the web's JSON next to it, if you make one).
> - Do not open any other file in the runs folder: the other files there belong to
>   other experiments.
> - Write the final 30 jokes to `W1.md`, same format, no bolding.

Test 1's W writers chose their own script options; one passed temperature 1.3.

**W, test 2 (Opus 5.5, high effort)**: as test 1, with these lines instead of the first:

> - Use the joke-web skill: read `<joke-web>/SKILL.md` and follow every step of it to
>   make the jokes, including the lens check on every word, the audience tagging and
>   the bolding. Don't take shortcuts.
> - Build the web with the skill's script: `python <joke-web>/scripts/blind_web.py`
>   with `--model gemma4:12b --children 5,2` and the default temperature (don't pass
>   --temperature). Ollama is running at 127.0.0.1:11434. Write your own 8 layer-1
>   words as the skill says.

**H, test 2**, in two messages to the same agent, because a subagent can't start the
Haiku calls itself:

> Use the joke-web skill: read `<joke-web>/SKILL.md`. You will follow every step of it,
> but in two parts, because in this run the blind calls are made by someone else with
> a different model (not Ollama, and not by you):
>
> Part 1 (now): do Step 1 and write your own 8 layer-1 words for the topic, as the
> skill says. Save them to `H1-work.md`. Then reply with only the 8 words as a JSON
> list, and stop. Don't run blind_web.py or any web yourself.
>
> Part 2 (in a later message): you'll receive the finished web. Then do the remaining
> steps.

> Part 2: your blind web is ready. Each word was expanded by a fresh Claude Haiku call
> that saw only that one word (5 children, then 2), starting from your 8 layer-1 words.
> Read it at `H1-web.md`. Now do the remaining steps of SKILL.md on this web, fully: the
> lens check on every word, forcing hits back onto the topic, the audience tagging, the
> bolding. Save your working notes by appending to `H1-work.md`. Write the final 30
> jokes to `H1.md`, same format.

## Haiku blind calls (test 2)

One fresh Claude Haiku subagent at low effort per parent word, shown only this
(`n` = 5 for the first layer, 2 for the second; the same text `blind_web.py` sends to
Ollama):

> Answer directly, without using any tools.
>
> List {n} different words or short phrases that "{word}" makes you think of. Any link
> counts: sound, spelling, meaning, slang, history, places, people, objects, feelings.
> Be varied and surprising. One per line, no numbering, no explanations.

## Judge

Test 1 used Sonnet; test 2 used Opus 5.5 at high effort, with the last sentence added.
The judge read a copy of `judge-input.md` in `<scratch>`, away from `key.json`.

> Read `<scratch>/jokes-to-group.md`: 120 jokes, each with an id (J001 to J120). Read no
> other file.
>
> Group the jokes that share a premise. Two jokes share a premise when a comedy writer
> would call one a variation of the other: the same core observation or the same
> punchline mechanism (for example, two jokes that both rest on "the customer is always
> right", or both on hold music), even when the wording differs. A shared topic word
> alone is not a shared premise. Every group needs at least 2 jokes; a joke that matches
> nothing stays out of every group. A joke goes in at most one group: if it fits two,
> choose the closer one.
>
> Write the result as JSON to `premise-groups.json` in this shape:
> `{"groups": [{"premise": "<6 words or fewer>", "ids": ["J001", "J017"]}, ...]}`
>
> Be consistent: apply the same bar to every pair. [Test 2 only: Before writing, check
> that every id appears at most once.] Reply with one line: "done: G groups, N jokes
> grouped".
