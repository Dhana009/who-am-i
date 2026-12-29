# Evals

Questions people ask, and what an answer must hold to pass.

| File | What it holds |
|---|---|
| `open/questions.jsonl` | the open talks; some have more than one turn |
| `open/key.jsonl` | for each question: its own pass and fail lines, and one good answer |
| `open/READ.md` | the same, for reading |
| `common-lines.json`, `COMMON-LINES.md` | the 22 lines that every answer is held to (in Telugu) |
| `small/` | small sets, asked after single changes |
| `JUDGE.md` | how the answers are judged |
| `run_evals.py` | asks the questions and keeps each answer word for word |
| `compare.py` | counts verdicts and compares two runs |
| `results/` | the plugin's own answers from the last small runs |

```text
python3 run_evals.py --rounds 1 --only eval-25 --name try-1
```

It uses your own Claude Code login, and costs what those talks cost.

## Read this with the results

- The judge in the large runs was an AI, not a person. It is strict and it errs both ways.
- The last answers, in `results/`, were read by the plugin's author one at a time. Where something was missing, the plugin was mended and most of those questions were asked again. A person's reading of a few answers is not a proof for all.
- The full set has not been run since the last changes.
- The questions marked `real-` have the headline or the first words of what people asked in public places; no name or link is kept, and where more was needed the rest was written by us.
- A small set of questions is held back for a last test, and is not here.
- Three questions (`eval-05`, `eval-39`, `eval-55`) stand as examples inside the plugin. They are no test.
