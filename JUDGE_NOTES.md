# Judge filter notes — noodle upgrade (2026-12-08)

Bounty: u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8
Prompt: one vivid sentence naming the single best real-world upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
Criteria: the 5 bounty judge criteria verbatim, in order (names one vivid
sentence proposing the single best real-world upgrade; upgrade real and
kitchen-plausible, chef-respecting; vivid sensory detail; one sentence,
precise/rhythmic, no filler/cliche; fresh, past egg/cheese/chili oil).
Gate: 1-180 chars.

Judge: ~/workspace/makefun/judge/judge_text.py --max-chars 180 --pairwise
(Ollama qwen2.5:7b). Full output: judge/judge_noodles_20261208.txt.
Note: candidates 1 and 2 timed out on Ollama (300s per-call limit) and fell
back to heuristic scoring; the top three were scored by the real model.

Candidates (5):
0. "Bloom the seasoning in sizzling pork fat with smashed garlic and a spoon of black vinegar, then pour it hissing over the noodles." — 129 chars — 95/100 (ollama) — RECOMMENDED
1. "Whisk a spoon of tahini and rice vinegar into the broth until it turns silky, then finish with charred scallion oil crackling over the top." — 139 chars — 71/100 (heuristic fallback)
2. "Fry the dry noodle cake in sesame oil until its edges crisp, then drown it in broth so it eats like fresh hand-pulled noodles." — 126 chars — 65/100 (heuristic fallback)
3. "Melt a knob of miso butter into the broth and grate frozen garlic over the steaming bowl so it perfumes instead of stings." — 122 chars — 95/100 (ollama)
4. "Toast the spice sachet in a dry pan until it smokes, then deglaze with the noodle water for a broth that tastes slow-cooked." — 124 chars — 95/100 (ollama)

Three-way tie at 95 (candidates 0, 3, 4, all Ollama-scored). Pairwise duel
top 2: winner A (candidate 0). Verdict: submit.
Top score 95 >= 60, no revision round needed. Winner shipped in main.py.

## Fresh judge round — 2026-12-08 ~10:41 WITA (post-opening submit run)

Five NEW candidates, same 5 criteria verbatim in order. Judge:
~/workspace/makefun/judge/judge_text.py --max-chars 180 --pairwise
(Ollama qwen2.5:7b, real model). Full output:
~/workspace/makefun/judge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8_judge.txt

- "Fry the dry noodle block in sesame oil until its edges crisp, then drown it in broth so each bite crackles before it melts." — 123 chars — 100/100 (ollama) — RECOMMENDED
- "Whip the soup powder into a spoon of hot peanut butter and lime — it coats every strand in a silky, smoky, street-stall gloss." — 126 chars — 100/100 (ollama)
- "Char a lime half cut-side down, squeeze it over the bowl, and the smoke lifts the broth from flat packet salt to bright hawker depth." — 133 chars — 100/100 (ollama)
- "Steep a dried shiitake and a knob of ginger in the boiling water first — the broth gains a dark, earthy hum no packet alone can fake." — 133 chars — 100/100 (ollama)
- "Bloom the seasoning in sizzling garlic butter, then finish with black vinegar and scallion — the broth turns glossy, sharp, and restaurant-deep." — 144 chars — 95/100 (ollama)

Pairwise duel top 2: winner A (the sesame-oil fry). Verdict: submit.
Top score 100 >= 60, no revision round needed. This 100/100 winner REPLACES
the earlier 95/100 pick in main.py and README in the resume run (2026-12-08
16:29+ WITA, fresh post-opening session).
