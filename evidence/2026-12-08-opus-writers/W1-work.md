# W1 working notes: "indicate your order"

## Step 1: topic and audience

- Topic (root): indicate your order
- Audience lens (kept out of the web):
  - **A** = agreeable trait: goes along, avoids conflict, wants to please, apologises first
  - **S** = customer-service story: scripts ("Is there anything else I can help you with?"), smile in your voice, the customer is always right, repeat the order back, upsell targets, satisfaction surveys, "let me get my manager", closing time, tip screens

## Step 2: web

- Layer 1 (mine, written from the topic alone): menu board, drive-thru speaker, pointing finger, order number, checkbox, receipt, ranked ballot, combo meal
- Built with `blind_web.py --model gemma4:12b --children 5,2` (default temperature). Exit 0.
- Size: 125 words = 8 layer-1 + 39 layer-2 (receipt got 4 children) + 78 layer-3. Full web in W1-web.md / W1-web.json.

## Step 3: lens check (every word)

Lenses: 1 broken-up word/saying · 2 swappable part · 3 pun · 4 meaning shifts out of context · 5 other meaning · 6 homophone · 7 opposite · 8 clichés/tropes.
Duplicate words (Static, fast food/Drive-thru/Grease, Chronology, Receipt, Checkmark, Trio, Echo) are checked once; the result applies to every copy.

| Word | Lenses | Note |
|---|---|---|
| menu board | 3,6,8 | board/bored; nobody reads it, "can I have a minute" |
| drive-thru speaker | 4,5,8 | speaker = orator; static, unintelligible |
| pointing finger | 5,8 | blame; rude to point |
| order number | 1,4,8 | "your number's up"; number = routine; "now serving" |
| checkbox | 1,3,8 | check = bill; "I agree" terms box |
| receipt | 5,8 | "receipts" = proof (slang); long receipt trope |
| ranked ballot | 3,4,8 | ranked = smelly; ranking when you'd rather not choose |
| combo meal | 4,5,8 | combo = fighting-game chain; upsize upsell |
| Griddle | 3,6 | riddle |
| Static | 4,5,7 | radio static vs staying still; opposite dynamic |
| Decision paralysis | 2,8 | menu-board freeze |
| Neon | 3,8 | neon OPEN sign at closing time |
| Script | 4,5,8 | customer-service script; prescription |
| Fast food | 1,4,7 | food that fasts; slow food |
| Monotone | 7,8 | opposite of "smile in your voice" |
| Convenience | 1,8 | "at your earliest convenience" |
| Transmission | 4,5 | gearbox vs radio vs disease |
| Accusation | 8 | "you got my order wrong" |
| Index | 3,5 | index finger; stock index |
| Muzzle_loader | 3,4 | muzzle = silenced person |
| Tactus | 3,6 | tact; cactus |
| Scapegoat | 1,8 | taking the blame |
| Sequence | 6 | sequins |
| Queue | 6,8 | cue (script prompt); waiting in line |
| Chronology | 3 | chronic |
| Arbitration | 8 | binding arbitration in terms & conditions |
| Tick | 3,4 | tick the box; insect; a moment |
| To-do list | 8 | |
| Checkmate | 1,3 | "check, mate" (asking for the bill) |
| Square | 4,5 | square meal; Square card terminal; uncool |
| Verification | 8 | "please verify"; captcha |
| Paper trail | 1,8 | |
| Receipt-ing (slang) | 5 | keeping receipts = proof |
| Seize | 1,6 | seas/sees; seize the day |
| Tithe | 5,6 | 10% = tip; tied |
| Tally | 1 | tally-ho |
| Preference | 8 | communication preferences |
| Choice | 5 | "choice" = cool |
| Order | 1,4,5 | monastic order, restraining order, out of order, pecking order, law and order |
| Weighted | 3,6 | waited / waiter |
| synergy | 8 | corporate buzzword |
| bundle | 1,4 | bundle of joy; money |
| harmonic | 3 | harm-onic |
| trio | 8 | meal deal #3 |
| Pancake | 4 | flat |
| Griddle-scramble | 3 | |
| White noise | 4,8 | sleep machine |
| Stillness | 7 | opposite of the rush |
| Analysis paralysis | 8 | |
| Overchoice | 2,3 | overchoice / overcharge |
| Cyberpunk | none | |
| Electric buzz | 4,5 | buzzer pager for "your order is ready" |
| Manuscript | 3,6 | menu-script |
| Typewriter | 1 | type + writer |
| Drive-thru | 4 | drive through = run over |
| Grease | 1,5 | grease the wheels (bribe); the musical |
| Gray | none | |
| Droning | 4,5 | drone delivery; monotone talk |
| Instant | 1 | instant gratification |
| Short-cut | 2 | short-changed |
| Gearbox | none | |
| Signal | 4,5 | "indicate" = use the turn signal (UK) — strongest hit |
| Indictment | 3 | indicate / indict |
| Finger-point | 8 | blame |
| Fingerprint | 4 | verification |
| Codex | none | |
| Ironclad | 1 | ironclad guarantee |
| Dog | 3 | hot dog |
| Tactile | none | |
| Tactus (the software) | none | |
| Chaperone | none | |
| Innocent victim | 8 | |
| Audit | 5 | secret shopper |
| Receipt (Slang: "Proof") | 5 | |
| DNA | 8 | "customer service is in our DNA" |
| Line | 4,5 | queue; script line; hotline; line cook |
| Timeline | none | |
| Echoes | 4,8 | repeating the order back |
| Mediation | 6 | meditation |
| Trident | 5 | gum; Poseidon |
| Clock | 1,4 | on the clock; clock out |
| Tock | 5,6 | talk; TikTok |
| Productivity | 8 | |
| Checkmark | 8 | |
| Finality | 8 | |
| Woodblock | none | |
| Rubik's | 8 | |
| Tesseract | none | |
| Blue Badge | 5 | verified account |
| Breadcrumbs | 4 | trail vs literal crumbs |
| Ink | none | |
| Receipts | 5 | |
| Proof | 4 | bread proofing; alcohol proof |
| Grabbable | none | |
| Seizure | none | (left alone: medical) |
| Tether | 1 | end of my tether |
| Titheling | none | |
| Abacus | none | |
| Tally-ho | 1 | |
| Pick | 4 | pick a fight, pick a side |
| Velvet | 1 | velvet rope |
| Fork in the road | 1,4 | Yogi Berra; fork = utensil |
| Echo | 4 | |
| Monastery | 5 | order = monastic order; vows |
| Mandate | 3,6 | man-date |
| Gym equipment | none | |
| Treadmill | 8 | going nowhere |
| Cuckoo | 4,8 | clock; crazy |
| Beehive | 8 | busy as a bee |
| Harvest | none | |
| Twine | 6 | twain |
| Resonance | none | |
| Geometry | none | |
| Three-way | 4 | (risqué; not used) |

## Step 4: attempts (all proposals; tags A/S; **bold** = probably better)

Bridges marked (mine) come from my own knowledge, not the web.

1. **[Signal, drive-thru speaker; A,S] The drive-thru sign says "Please indicate your order," so ex-customer-service people just sit there with the turn signal on, too polite to be the first one to speak.** → final 1
2. **[Echoes; A,S] Customer-service veterans can't just order: they order, repeat it back to the cashier, and ask if there's anything else they can help the cashier with today.** → final 2
3. **[Muzzle_loader/reflex, Script; A,S] A cashier asks "What can I get you?" and fifteen years of customer service makes me answer, "No, what can I get YOU?"** → final 3
4. **[Script, drive-thru speaker; S] At the drive-thru I pulled up and said "Thank you for calling, how may I help you?" into the speaker; the kid inside was so moved he upsized me for free.** → final 4
5. [Static; A,S] Through the static I couldn't tell if she said "Indicate your order" or "Is that your car?", so I did what twelve years in a call center taught me: said "Absolutely!" and waited. → final 5
6. **[Index, Indictment, pointing finger; S] There's a fine line between indicating and indicting: one finger at the menu means "the number four"; the same finger at the cashier means "I'd like to speak to your manager."** → final 6
7. [pointing finger, Decision paralysis; A] Pointing feels too aggressive, so I indicate my order the agreeable way: a vague wave at the whole menu board and "Whatever's popular!" → final 7
8. **[Scapegoat, Accusation; A,S] When an ex-customer-service worker's order comes out wrong, they apologise to the cashier: "No, that's on me, I indicated it poorly."** → final 8
9. [checkbox, Arbitration; A] The kiosk asked me to indicate my order and tick the box agreeing to the terms; of course I ticked it, I've agreed to everything since 2009. → final 9
10. **[Accusation, receipt; A,S] When a former server gets the wrong order, they eat it anyway: at that point it isn't food, it's solidarity.** → final 10
11. **[Tithe; S] The tip screen asks me to indicate 20, 25 or 30 percent; as a former server I treat the tithe as mandatory, I'm only choosing the denomination.** → final 11
12. **[Order = restraining order; S] The speaker crackled "Indicate your order," and after twelve years in retail my first thought was "Restraining."** → final 12
13. [Electric buzz; S] The restaurant handed me a buzzer that goes off when my order is ready; it buzzed, I flinched, and said "Thank you for holding." → final 13
14. [Queue, Line; S] Ex-call-center people wait in line the way we were trained: turning around every two minutes to tell the people behind us their place in the queue is very important to us. → final 14
15. [Sequence; S] Former baristas indicate their order in the exact sequence the barista builds it: "Venti, iced, four pumps, oat, light ice." It's not ordering, it's doing your job for you out of love. → final 15
16. [Neon, Clock; S] Ex-retail people see the neon OPEN sign at 9:58 and keep driving; nobody should have to take an order at 9:58. → final 16
17. **[synergy, combo meal; A,S] I spent years being told to push the combo, so now when a cashier asks "Want to make that a combo?" I say yes out of professional solidarity.** → final 17
18. [combo meal (fighting-game combo); A,S] A customer-service veteran's combo meal: sorry, thank you, sorry, no worries, sorry. → final 18
19. [Monastery, Order; S,A] I left customer service for a monastic order: vow of silence, vow of poverty, vow of obedience. Same job, nicer robe, no survey at the end. → final 19
20. [Monastery, Order; A] When the abbot asked me to indicate my order, I said, "Oh, whichever one is least trouble for you guys." → final 20
21. [Arbitration; A] Every food app makes you agree to binding arbitration; agreeable people read that and think, "Perfect, someone else decides." → final 21
22. **[Pick; A] The cashier said "Pick anything." I don't pick: not fights, not sides, and apparently not entrées.** → final 22
23. [Grease; A,S] I grease the wheels at the drive-thru by saying "No rush!" into the speaker; in fast food that's worth more than a tip. → final 23
24. [receipt, Audit; A,S] The receipt says "Tell us how we did!" I give five stars every time: yes, it was the wrong burger, but it was the wrong burger delivered with a smile. → final 24
25. [ranked ballot, Preference; A] Give an agreeable person a ranked ballot and every option ties for first: "Honestly, they all sound great!" → final 25
26. [order number; A] When my order number is called I say "Thank you so much!" walking up, again at the counter, and once more at the door, like a customer-service encore. → final 26
27. [Decision paralysis, Overchoice; A] Asked to indicate my order, I'd rather indicate theirs: "What's easiest for you to make? What are you trying to get rid of? I'll have that." → final 27
28. [Verification, Blue Badge; S] The kiosk asked me to verify my order; customer-service reflex took over, I read it back twice, apologised for the confusion and asked it to rate me five stars. → final 28
29. [Monotone, drive-thru speaker; S] Drive-thru speakers flatten every voice to a monotone, a real relief for those of us trained for a decade to smile so hard you could hear it. → final 29
30. [Mediation; A] When my family can't agree where to eat, I'm the mediator: I agree with whoever spoke last. → final 30
31. [Queue = cue, Script; S] Customer-service people won't order until they get their cue: "Hi, welcome in, what can I get started for you?" Anything less and we just stand there smiling. (not used: weaker than 4)
32. [Receipt-ing (slang); A,S] We keep our receipts, but never to prove we were right, only in case you need to prove you were. (not used: muddled)
33. [Tether; A,S] After a double shift I'm at the end of my tether, which for us means saying "whatever you recommend" a little less cheerfully. (not used)
34. [Order = out of order; S] "Out of order" is the one order customer-service people love to see: on the ice-cream machine it means nobody can yell at you about it. (not used: ice-cream-machine trope is stale)
35. [Overchoice; A] A menu with 400 items isn't overchoice, it's how they justify the overcharge. (not used: no audience tag)
36. [Manuscript; S] Customer-service people don't read the menu, they read the menuscript. (not used: pun only, no turn)
37. [Fork in the road (mine: Yogi Berra); A] "Fork or spoon?" A people-pleaser answers like Yogi Berra at a fork in the road: "Yes, whichever, I'll take it, thank you so much." (not used)

Bolded (11): 1, 2, 3, 4, 6, 8, 10, 11, 12, 17, 22. Jokes with two tags (A+S): 1, 2, 3, 5, 8, 10, 17, 18, 19, 23, 24.
Final file W1.md: attempts 1-30 in this order.
