# Evidence: does the joke web make jokes more varied?

Two controlled tests, both on 2026-12-08, with the same prompt to every writer:

> Make 30 jokes about the topic "indicate your order". The audience has an agreeable
> disposition (people who tend to go along, avoid conflict and want to please) and a
> cultural narrative of customer service (their background is working in customer
> service).

Each writer was a fresh agent. **C** writers were told not to use the joke web or any
brainstorming method. **W** writers used this skill with webs from `gemma4:12b` via
`scripts/blind_web.py` (temperature 1.2, children 5 then 2). **H** writers used this
skill with webs from Claude Haiku at low effort: one fresh subagent per word, shown only
that word, same prompt text as `blind_web.py`. Each writer picked its own 8 starting
words. Two writers per arm.

A separate judge agent then saw every joke of the test shuffled and unlabelled, and
grouped jokes a comedy writer would call variations of each other (same premise).
`overlap.py score` in each folder reads the judge's groups and the hidden key and prints
the table.

## What was measured

- **Pair overlap:** how many of one writer's jokes share a premise with the other writer
  in the same arm. High means two runs keep landing on the same jokes.
- **Distinct premises:** for the arm's 60 jokes, the premise groups they touch plus the
  jokes that match nothing.
- **Match any C:** web jokes that share a premise with a no-web joke.

## Results

| Test | Writers (judge) | Arm | Pair overlap | Distinct premises / 60 | Match any C |
|---|---|---|---|---|---|
| 1 | Sonnet (Sonnet) | C | 19/30, 23/30 | 25 | - |
| 1 | Sonnet (Sonnet) | W | 8/30, 8/30 | 42 | 26/60 |
| 2 | Opus 5.5, high effort (Opus) | C | 16/30, 16/30 | 33 | - |
| 2 | Opus 5.5, high effort (Opus) | W | 12/30, 12/30 | 43 | 28/60 |
| 2 | Opus 5.5, high effort (Opus) | H | 11/30, 9/30 | 45 | 3/60 |

- Every writer delivered 30 jokes. Without the web, the failure is sameness, not
  running dry: two separate runs land on the same premises ("whatever's easiest for
  you", the "after you" stalemate, help-desk jargon).
- With the web, both writers produced more distinct premises and repeated each other
  less, in both tests and with either web model.
- The gain is smaller for the stronger writer: +17 premises for Sonnet, +10 to +12 for
  Opus, whose unprompted jokes were already more varied. Two data points, so a trend to
  test, not a rule.
- About half the gemma-web jokes still share a premise with a no-web joke: the skill's
  audience step steers jokes back toward the audience's familiar premises. The
  Haiku-web jokes almost never did (3/60), but those writers worked in two parts
  (picked their words, then got the web later), so the difference may be the process,
  not the model.

## What this does not show

- **Whether the jokes are funnier.** Variety is measured; quality is not. That needs
  blind human ratings.
- **That it holds in general.** One topic, one audience, two writers per arm, one judge
  per test, and the judge is a model.
- Test 1 used Sonnet writers, which is not how the skill is normally run; test 2 matches
  normal use (Opus 5.5 at high effort writing from a `gemma4:12b` web).

## Files

Each folder holds the joke lists (`C1.md`...), the webs and the writers' working notes
(`*-web.*`, `*-work.md`), the shuffled judge input, the judge's groups
(`premise-groups.json`), the key, and `overlap.py`. The Haiku webs were assembled by hand
from the subagents' raw replies (`H-layer2-raw.json`, `H*_layer3_raw.py`) with the fixed
cleaning rule in `haiku_web.py`; Haiku often repeated the word it was given, so those
webs came out at 113-114 words instead of 128.
