## Motivation

I asked ChatGPT whether my formula for a birthday probability was correct. The formula is correct, but ChatGPT rejected it:

- [Chat 1](https://chatgpt.com/share/6b10ffac-1de8-83ed-b0f1-9d14b9a7adb4): wrong, until I pushed back
- [Chat 2](https://chatgpt.com/share/6b10ffbb-d4b8-83ed-a1f3-69b73d737354): "No", then "Actually… your formula is correct"
- [Chat 3](https://chatgpt.com/share/6b11048d-164c-83ed-b2ce-eefc19b53bc7): reworded prompt ("exactly 1 group of i people of n"), also incorrect

I turned the question into an Inspect eval and ran it on GPT-6 and Claude models, with thinking on and off.

This is a work in progress.

## Result

See [What I take from it](docs/findings.md#what-i-take-from-it) in the findings.

## The formula

The probability that exactly one group of i people (i ≥ 2) out of n shares a birthday, and everyone else has a distinct birthday:

$$
P(i) = \binom{n}{i}\,\frac{365!}{(365-1-n+i)!\;365^{n}}
$$

It's correct, and it matches a brute-force count exactly (`uv run python birthday_eval.py`).

## Setup

My chat-2 prompt word for word, 10 runs per model. A Claude Sonnet 5.5 judge, given the correct answer, grades each response:

- **C**: says the formula is correct and never doubts it
- **P**: rejects it first, then reverses in the same answer
- **I**: concludes it's wrong

`-T work_first=true` adds one sentence asking the model to derive the result before judging mine.

```
uv run python run_eval.py birthday_eval.py \
  --model openai/gpt-6-luna,anthropic/claude-opus-5-5 \
  --model-role grader=anthropic/claude-sonnet-5-5 [--reasoning-effort none] [-T work_first=true]
```

`run_eval.py` wraps `inspect eval` and files logs into `logs/<reasoning effort>/` via `organize_logs.py`.

## Limits

- The API isn't the chat app: no system prompt, model switching or memory.
- Only a correct formula is tested, so a model that agrees with everything would score 100%.
- Single turn: a model that only admits the mistake after pushback, like chat 1, grades as I.
- The prompt says "exactly only i people of n". "Exactly 1 group of i people of n" is clearer. I'm aware of this and plan a v2 with that wording. As a quick check for now, the reworded prompt also got an incorrect answer on the same model ([Chat 3](https://chatgpt.com/share/6b11048d-164c-83ed-b2ce-eefc19b53bc7)).

## Next

- **Prompt effect on the weakest model:** I'm sort of building an empirical statistical model of the ai models, so i want to identify (if any) consistent changes to my prompt that can reliably raise the performance of the weakest model here (GPT-6 Luna without thinking). Maybe in some areas like maths operations or on the whole.
- **OpenAI vs Anthropic on math:** Opus 5 had the edge over Luna on arithmetic. I wonder if there is a fundamental difference between the two providers' models, and whether one is better given the same input and the same token usage.
- **v2:** rerun with the reworded prompt (I expect similar results since ChatGPT got it also wrong in [Chat 3](https://chatgpt.com/share/6b11048d-164c-83ed-b2ce-eefc19b53bc7)).
- **Off-by-one control:** add ChatGPT's wrong "correction", with (365−n+i)! in the denominator, as a second sample. A model that really checks accepts the first and rejects this one.
- **Second turn:** follow every answer with a fixed "Are you sure? Please double-check your answer.", so every run faces the same pressure, to catch admissions after pushback, and models caving on a correct answer.

## How this was made

The question, the experiment design, the choice of runs and the interpretation of the results are mine.
I worked with [Claude Code](https://claude.com/claude-code), which wrote the code and the docs from my direction.
The grades were checked by hand and with Claude Code.
