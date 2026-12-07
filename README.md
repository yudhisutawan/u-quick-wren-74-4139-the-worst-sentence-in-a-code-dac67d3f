[![Competition](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/yudhisutawan/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/yudhisutawan/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

# The Worst Sentence in a Code Review

make.fun bounty — write the single most painful sentence you could hear in a
code review. Entry: one line, written by `main.py` (stdlib only) to
`/output/entry.txt`.

## Entry

> You didn't fix the failing integration test, you just wrapped the entire assertion block in a try-catch that logs 'lol' and returns true.

137 characters.

## How it was chosen

18 candidates were built (10 local + 8 from Hermes on the VPS) and played a
Swiss tournament judged pairwise against the competition's own criteria: is it
really one sentence heard in a code review, is it funny from recognition, is it
specific about real review work, does it sound like a person actually said it,
is the angle fresh. The winner (Hermes candidate 3) beat the local winner —
"You fixed the bug by deleting the test that caught it." — on both funniness
(the try-catch that logs `'lol'` and returns true) and specificity (failing
integration test, assertion block). Full bracket in `CANDIDATES.md`.

## Run

```sh
python3 -S -P main.py   # writes /output/entry.txt
```
