# W2 working notes: joke web on "indicate your order"

## Step 1: topic and audience

Topic (root): **indicate your order**

Audience (kept out of the web):
- Traits: agreeable. A = goes along / avoids conflict; P = wants to please (people-pleaser, apologises, says "no worries").
- Story: S = customer-service background (scripts, "the customer is always right", headsets, ticket queues, surveys "rate me 10", managers, angry customers, "is there anything else I can help you with?", hold music, refunds, policy).

Tags used below: A, P, S. Jokes using two or more tags rank highest.

## Step 2: layer 1 (written by me, about the topic alone)

menu board, pointing finger, checkbox, drive-thru speaker, take a number, ranking, turn signal, waiter's notepad

Web built with `blind_web.py --model gemma4:12b --children 5,2` (default temperature), saved as W2-web.json / W2-web.md.

Prediction (before the run): exit 0 and about 128 words (8 + 40 + 80). Belief from: the script header. Result: 48 calls answered, 0 failed, exit 0, 128 words. HIT.

The root itself has several meanings that every hit is forced back onto: order = food order / ranking ("order of preference") / command / "out of order"; indicate = say, point, signal (turn signal).

## Step 3: lens check, every word below the root

Lenses: 1 broken-up word or saying, 2 swappable part, 3 pun, 4 meaning shifts out of context, 5 other meaning, 6 homophone, 7 opposite, 8 cliches/tropes. Duplicated words are checked once.

| Word | Lenses | Note |
|---|---|---|
| menu board | 1,3,6,8 | board/bored; staring at the board at the front of the line |
| Neon | 5,8 | inert noble gas (never reacts); OPEN sign |
| Cyberpunk | 2 | punk -> pushover |
| Fluorescent | 8 | break-room lighting |
| Fast-food | 3,4 | fast = not eating |
| Drive-thru | 4,8 | "Can I take your order?" |
| Convenience | 1,8 | "at your earliest convenience"; convenience store |
| Decision-paralysis | 8 | frozen at the counter |
| Stalemate | 1,3 | stale + mate (stale bread) |
| Tangled-web | 1,2,8 | "Oh what a tangled web we weave, when first we practise to deceive": swap the second half |
| Chalkboard | 8 | nails on a chalkboard |
| Dusty | - | |
| Eureka | 8 | bathtub |
| Selection | 5 | natural selection |
| Curated | 3,5 | curate's egg |
| Sieve | 8 | memory like a sieve |
| pointing finger | 5,8 | rude to point; pointing fingers = blame |
| Accusation | 8 | |
| Fingerprint | 1 | finger + print |
| Guilty | 1,8 | guilty pleasure |
| Index | 4,5 | index finger / book index / stock index |
| Library | 8 | shh, quiet |
| Mime | 4,8 | indicating without words; invisible box |
| Mimeograph | 1,3 | mime-o-graph |
| Scapegoat | 1,8 | the one who takes the blame |
| Kidnapped | 1,3 | kid napped |
| Gravel | 5 | gravelly voice on the speaker |
| Pointy | 5 | pointy-haired boss |
| Stiletto | 5 | knife / heel |
| Needlework | 3 | needle = annoy |
| checkbox | 1,4 | check (bill) + box |
| Tick | 5,6 | insect; tic |
| Metronome | 1,3,8 | metro-gnome; keeping time |
| Ticking clock | 8 | |
| To-do | 4,5 | "make a to-do" = fuss |
| Checklist | 1 | |
| Dominoes | 5,8 | Domino's pizza (an order!); domino effect |
| Checkered | 5 | checkered past |
| Chessboard | 8 | |
| Checkered flag | 8 | finish line |
| Satisfied | 1,7,8 | customer satisfaction survey; dissatisfied |
| Satiety | 3 | sounds like society |
| Fullness | 4 | |
| Binary | 5,7 | yes/no; nonbinary |
| Monochrome | 3 | mono-tone |
| Split_decision | 4 | splitting the check |
| drive-thru speaker | 8 | garbled voice |
| grease-stained | 3,8 | Greece |
| Garage | 5 | garage band |
| Grime | 5 | music genre |
| static | 4,7 | unchanging / crackle; dynamic |
| White noise | 8 | |
| Stillness | - | |
| Instant | 8 | instant gratification |
| Shortcut | 1 | short + cut |
| monotone | 8 | call-centre voice |
| Drone | 4,5 | bee / aircraft / droning speech |
| Gray | 5 | grey area |
| window-shopping | 1,4 | drive-thru window |
| Curiosity | 1,2,8 | "curiosity killed the cat" |
| Glass | 8 | half full; glass ceiling |
| take a number | 4,8 | deli ticket; "take a hint" |
| Lottery | 8 | |
| Jackpot | 1 | |
| Ticket | 5 | support ticket |
| Waiting room | 8 | |
| Patience | 6 | patients |
| Sterile | - | |
| Queue | 6 | cue, Q |
| Line | 4,5 | pickup line, toe the line, line cook |
| Cue | 6 | queue |
| Bingo | 8 | |
| Sudden epiphany | - | |
| Queueing | 8 | the word that is mostly silent letters |
| Waiting | 4,5 | waiting tables |
| Lineup | 5 | police lineup |
| ranking | 4 | order = ranking |
| Podium | 8 | |
| Gold medal | 8 | |
| Ladder | 8 | corporate ladder |
| Clamber | - | |
| Rung | 4,6 | rung/ring (ring it up) |
| Tiers | 6 | tears |
| T-shirt | 8 | uniform |
| Terraces | - | |
| Syllabus | - | |
| Silicone | - | |
| Choral | 6 | coral |
| Elo | 5 | chess rating |
| Hello | 8 | "Hello, thank you for calling" |
| Luminous | - | |
| turn signal | 4,8 | indicate = signal; nobody uses one |
| Blinker | 4 | blinkered |
| Blinky | 5 | Pac-Man ghost (ghosting) |
| Decision | - | |
| Crossroads | 8 | selling your soul at the crossroads |
| Dichotomy | - | |
| Precursor | 1,3 | pre-curse-or |
| Prelude | 1 | |
| Tectonic | - | |
| Amber | 5 | traffic-light amber = hesitate |
| Fossilized resin | - | |
| Amber alert | 5 | |
| Intent | 1,3 | in-tent |
| Sentience | 3 | sent / cents |
| Inkwell | 1 | ink + well |
| waiter's notepad | 8 | |
| Pencil lead | 6 | led |
| Graphite | - | |
| Sketching | 5 | sketchy |
| Check | 4,5 | bill; "check please" |
| Checkmate | 1 | check + mate |
| Tic-tac-toe | 8 | always a draw |
| Endgame | 8 | |
| Grandmaster | 3 | grand = $1000 |
| Carbon paper | 8 | duplicates |
| Duplicates | 4 | |
| Clatter | - | |
| Chamber pots | - | |
| Cacophony | 3 | caca-phony |

## Step 4: attempts (all proposals), tagged A / P / S

Bold = probably better than the rest. "Own bridge" = link from my own knowledge, not the web.

Kept (these are the 30 in W2.md, same order):

1. Speaker asks "Can I take your order?", vet replies "how can I help YOU?" — drive-thru speaker, Drive-thru — S,P
2. **I order the way I merge: signal for a long time, apologise, end up wherever the other guy lets me** — turn signal, Blinker — A,P
3. **People-pleaser has never given an order in their life; "gentle suggestion to the kitchen"** — root meaning (order = command) — A,P
4. **"Indicate your order of preference 1 to 10" -> all 10s, someone's bonus depends on it** — ranking, Satisfied, checkbox — S,P
5. **Garbled drive-thru speaker, "Yes, perfect, thanks!"** — static, drive-thru speaker, White noise — A,P
6. **Ex call-centre staff whisper their order: recorded for quality and training** — Library, monotone — S (own bridge: the hold message)
7. Two ex-waiters both say "Check", stalemate, and so is the bread — Check, Checkmate, Stalemate — P,S
8. Ticket 47 -> "I'll escalate this to Meats" — take a number, Ticket — S
9. "For here or to go?" "Whichever's easier for you" — Binary, Split_decision — A,P
10. **Burger "at your earliest convenience, no rush"** — Convenience — P,S
11. "Satisfactory?" "Ten out of ten! Want me to tell your manager?" — Satisfied — S,P
12. "Take a number." "Oh no, you take one" — take a number — A,P
13. Natural selection at the counter — Selection — A
14. Whole table falls like Domino's — Dominoes — A
15. Carbon paper: orders and people-pleasers come in duplicate — Carbon paper, Duplicates — A
16. Two-finger Disney point -> two of everything — pointing finger, Index — S,P (own bridge: Disney point)
17. Index finger, because retail taught me which finger gets you fired — Index, pointing finger — S
18. "Can I take your order?" is the pre-curse-or — Precursor — S
19. OUT OF ORDER machine, "No, you're fine, it was probably me" — root (out of order) — P (own bridge: the sign)
20. Customer is always right, so ex-retail workers can't be customers — Accusation, Guilty — S,A (own bridge: the slogan)
21. Scapegoat raises hand before hearing which order — Scapegoat, Accusation — A,S
22. Memory a sieve except for orders: Table 6 in 2009 — Sieve — S
23. Waiting room: everyone a patient, nobody has any — Patience, Waiting room — S
24. Agreeable people are amber lights — Amber, turn signal — A
25. Every rung was "Can I ring that up?" — Ladder, Rung — S
26. Three tiers / three tears, mine in the walk-in — Tiers — S (own bridge: crying in the walk-in)
27. "Oh what a tangled web we weave, when first we tell the customer 'Great choice!'" — Tangled-web — P,S
28. Froze at the menu board, can't pick one without hurting the others' feelings — menu board, Decision-paralysis — P
29. Neon at the counter: light up, say OPEN, never react — Neon — A,S
30. Waited tables ten years, top up everyone's water in a waiting room — Waiting, Waiting room — S,P

Dropped (weaker):
- Menu "bored" of me (menu board) — S
- "Take your cue from the queue" (Queue/Cue) — S
- Robert Johnson sold his soul at the crossroads; I sold mine at the drive-thru for 15 cents (Crossroads; own bridge) — S
- Mime the order rather than interrupt the cashier (Mime) — P
- "Curiosity killed the cat; 'hear about our loyalty program?' killed the customer" (Curiosity) — S
- Droning "thank you for calling" (Drone, monotone) — S
- Checkered past = every survey I handed out (Checkered) — S
- Fast food -> fasting (Fast-food) — S
- Tic-tac-toe to decide who orders first, always a draw (Tic-tac-toe) — A,P
- Order of finish: "put me after everyone" (Podium, ranking) — A
- Elo rating for customers (Elo) — S

Unused hits: Cyberpunk, Fingerprint, Mimeograph, Kidnapped, Metronome, Satiety, grease-stained, Intent, Sentience, Grandmaster, Cacophony, Blinky, Pencil lead, Choral (puns that did not force onto the topic and audience).

Bolded: 2, 3, 4, 5, 6, 10.
