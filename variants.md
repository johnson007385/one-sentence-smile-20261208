# Candidate variants and tournament results

Ten candidate sentences were drafted (each one sentence, 1–280 chars, no
links, no wallet addresses) and ranked in a local round-robin pairwise
tournament: 45 games, one call per pair with the label order alternated to
cancel position bias. Judge: the free Gemini key, model
`gemini-flash-lite-latest`, briefed with the competition's published criteria
(warmth first, then wit, then originality, then single-sentence form).
Two games returned no verdict and counted as 0.5–0.5 each
(#1 vs #4, #5 vs #9).

## Standings

| # | W–L | Chars | Sentence |
|---|-----|-------|----------|
| 10 | 8–1 | 79 | You have the exact energy of a sunny windowsill, and I hope you find one today. |
| 9 | 7.5–1 | 95 | I bet your dog thinks you're the best person alive, and honestly, your dog has excellent taste. |
| 4 | 6.5–2 | 64 | Your laugh is the kind of sound that makes a bad day reconsider. |
| 6 | 6–3 | 90 | You look like the main character in a story where everything quietly works out in the end. |
| 2 | 5–4 | 82 | You walk like someone who's secretly winning at life, and honestly, I believe you. |
| 1 | 4.5–4 | 91 | I hope the rest of your day is as unexpectedly kind as the stranger who just told you this. |
| 5 | 3.5–5 | 95 | I don't know you, but I'm rooting for you — today, tomorrow, and on the days nobody's watching. |
| 8 | 2–7 | 78 | The world is a little softer today because you decided to show up as yourself. |
| 3 | 1–8 | 108 | Somewhere, someone is having a better day just because you held a door, smiled, or simply existed near them. |
| 7 | 1–8 | 87 | If smiles were currency, the one you just gave a stranger would have bought them lunch. |

## Winner

**#10** (8W–1L; its only loss was to #9, margin 2) is baked into `main.py`.
The runner-up #9 lost points for assuming the stranger owns a dog; #10
needs no assumption about the stranger at all.

## Game log (winner → loser, margin)

- #2–#1, #1–#3, #1/#4 tie, #1–#5, #6–#1, #1–#7, #8–#1, #1–#9, #10–#1
- #2–#3, #4–#2, #2–#5, #6–#2, #2–#7, #2–#8, #9–#2, #10–#2
- #4–#3, #5–#3, #6–#3, #7–#3, #3–#8, #9–#3, #10–#3
- #4–#5, #4–#6, #4–#7, #4–#8, #9–#4, #10–#4
- #6–#5, #5–#7, #5–#8, #5/#9 tie, #10–#5
- #6–#7, #6–#8, #9–#6, #10–#6
- #8–#7, #9–#7, #10–#7
- #9–#8, #10–#8
- #9–#10
