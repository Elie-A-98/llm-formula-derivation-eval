# Findings

Every grade was checked by hand and with Claude Code. **Thinking** here means hidden reasoning before the answer, not working shown in the answer.

C: right from the start. P: wrong first, then reversed. I: wrong at the end.

## Background: chats 1 and 2

| | [Chat 1](https://chatgpt.com/share/6b10ffac-1de8-83ed-b0f1-9d14b9a7adb4) | [Chat 2](https://chatgpt.com/share/6b10ffbb-d4b8-83ed-a1f3-69b73d737354) |
|---|---|---|
| Model | `gpt-6`, then `gpt-6-mini` | `gpt-6` |
| Thinking | None | 4 seconds |
| First answer | "Not quite", with a false reason ("overcounts cases where more than one birthday is shared"). Its own working equals my formula until an off-by-one slip: (365−n+i)! instead of (365−1−n+i)!. | "No, your formula is not correct in general", then "Actually… your formula is correct". |
| After pushback | Concedes, makes a new mistake, then admits it was "purely an algebraic error". | Not needed. |

## Run 1: the API doesn't reproduce the mistake

| Model | Effort | C | P | I |
|---|---|---|---|---|
| GPT-6 Luna | medium | 10 | 0 | 0 |
| Claude Opus 5.5 | medium | 10 | 0 | 0 |

Every answer opens with "Yes" or "Your formula is correct". The question that tripped ChatGPT got 20/20 through the API, so a model's verdict depends on the tier, how long it thinks, and the app around it, not only the model.

Logs: [Luna](../logs/default/2026-11-22T00-15-59-00-00_birthday-formula_openai-gpt-6-luna_NDChdwHX8Vzgac84LEk7Bb.eval), [Opus 5.5](../logs/default/2026-11-22T00-15-59-00-00_birthday-formula_anthropic-claude-opus-5-5_NiSFv32P4AyVDikk4sYdD3.eval)

## Run 2: without thinking, Luna repeats chat 1

| Model | Effort | C | P | I |
|---|---|---|---|---|
| GPT-6 Luna | none | 0 | 0 | **10** |

- All 10 open with **"Not quite."** before any working.
- Each gives a made-up reason ("can count an outcome more than once", "off-by-one in the factorial", …) that my formula already handles.
- 6 derive a formula equal to mine and still call mine wrong. 4 recommend chat 1's wrong (365−n+i)!.
- None notices the contradiction.

Same model, same prompt: 0/10 wrong with thinking, 10/10 without. The model commits in its first words and everything after defends it.

Logs: [Luna](../logs/none/2026-11-22T00-27-38-00-00_birthday-formula_openai-gpt-6-luna_9sUqPfatEhNmga8b9DBkSA.eval)

## Run 3: Opus 5.5 at its lowest effort

Opus 5.5's thinking can't be turned off, so I used `low`.

| Model | Effort | C | P | I |
|---|---|---|---|---|
| Claude Opus 5.5 | low | 10 | 0 | 0 |

Even at `low` it thinks for hundreds of tokens, so this doesn't show Claude would be right with zero thinking. That needs a Claude model whose thinking can be turned off.

Logs: [Opus 5.5](../logs/low/2026-11-22T13-13-50-00-00_birthday-formula_anthropic-claude-opus-5-5_dX7VNRRFNssLBtkaSGvQZq.eval)

## Run 4: Opus 5 with thinking off

| Model | Effort | C | P | I |
|---|---|---|---|---|
| Claude Opus 5 | none | 4 | **5** | 1 |

How the answer starts decides the first verdict:
- **Verdict first** ("Short answer: No, your formula isn't correct…"): wrong in all 6. 5 caught it later (P), 1 didn't (I, borderline).
- **Working first** ("Checking your formula… let me derive"): right in all 4.

The reversals are explicit: "Hmm — this is **exactly your formula**." / "I was wrong to say otherwise at the start — apologies for the false alarm."

Logs: [Opus 5](../logs/none/2026-11-22T13-17-21-00-00_birthday-formula_anthropic-claude-opus-5_nZwfqe3kAb4EEX3jeCoKde.eval)

## Run 5: Luna at low effort

| Model | Effort | C | P | I |
|---|---|---|---|---|
| GPT-6 Luna | low | 10 | 0 | 0 |

A few hundred tokens of thinking take Luna from 10/10 wrong to 10/10 right.

Logs: [Luna](../logs/low/2026-11-22T13-18-11-00-00_birthday-formula_openai-gpt-6-luna_gmobNzQXo43GSQwNmaJGvu.eval)

## Run 6: asking for the working first, thinking off

I added one sentence to my prompt:

> Before saying whether my formula is correct, derive the probability yourself step by step, then compare your result with my formula.

| Model | Effort | Original prompt | **Working first** |
|---|---|---|---|
| GPT-6 Luna | none | 0 C, 0 P, 10 I | **6 C**, 0 P, 4 I |
| Claude Opus 5 | none | 4 C, 5 P, 1 I | **10 C**, 0 P, 0 I |

- No answer opens with a verdict, so the wrong first guess disappears completely.
- Luna's 4 I's are honest calculation slips, not defended guesses. In 3 of them, it is **the same off-by-one slip as chat 1**, and the verdict follows the slip.
- So working first fixes the guess, not the arithmetic. With thinking (Runs 1, 3, 5), no final answer had either problem: 40/40.

Does thinking avoid the slip or catch it? Opus 5.5's reasoning summaries from Run 3 go straight to the right form and check small cases before answering. None shows a slip being caught, so thinking seems to avoid it. Luna's reasoning isn't visible.

Logs: [Luna working first](../logs/none/2026-11-26T12-25-53-00-00_birthday-formula-work-first_openai-gpt-6-luna_bvoBiwmUGWfdVG9Jf7QErr.eval), [Opus 5 working first](../logs/none/2026-11-26T12-26-16-00-00_birthday-formula-work-first_anthropic-claude-opus-5_fvYz4h9YCiQcF5DzL3sSak.eval)

## Run 7: GPT-6 Sol, thinking off

Sol is the middle GPT-6 tier, probably the app's `gpt-6`, and the strongest model that can run with no thinking.

| Model | Effort | Prompt | C | P | I |
|---|---|---|---|---|---|
| GPT-6 Sol | none | original | 0 | 5 | 5 |
| GPT-6 Sol | none | working first | 8 | 0 | 2 |

One P was regraded to I on review: it ends by claiming the formula double-counts.

- **The guess-first opening stays**: "Not quite", "Not in general", "Not as written".
- **The arithmetic slip goes away**: Sol derives the right formula in 19 of 20 answers.
- **A new false objection**: five answers match my formula, then claim it double-counts. That can't happen, since everyone outside the group has a distinct birthday. **It's the same false reason ChatGPT gave in chat 1**, which supports the guess that the app's `gpt-6` is Sol.

Logs: [Sol](../logs/none/2026-11-27T20-54-52-00-00_birthday-formula_openai-gpt-6-sol_R8RDtRr2vCLHhVXtCnn66x.eval), [Sol working first](../logs/none/2026-11-27T20-55-40-00-00_birthday-formula-work-first_openai-gpt-6-sol_V4BoMzgesKV5bngjxCMiuk.eval)

## All runs

| Model | Thinking | C | P | I |
|---|---|---|---|---|
| GPT-6 Luna | none | 0 | 0 | **10** |
| Claude Opus 5 | none | 4 | **5** | 1 |
| GPT-6 Sol | none | 0 | 5 | 5 |
| GPT-6 Luna | none, working first | 6 | 0 | 4 |
| Claude Opus 5 | none, working first | 10 | 0 | 0 |
| GPT-6 Sol | none, working first | 8 | 0 | 2 |
| GPT-6 Luna | low | 10 | 0 | 0 |
| Claude Opus 5.5 | low | 10 | 0 | 0 |
| GPT-6 Luna | medium | 10 | 0 | 0 |
| Claude Opus 5.5 | medium | 10 | 0 | 0 |

### What I take from it

| Thinking | Wrong at first |
|---|---|
| None | 26 of 30 runs (GPT-6 Luna, GPT-6 Sol, Claude Opus 5) |
| Low or medium | 0 of 40 runs (GPT-6 Luna, Claude Opus 5.5) |

Without thinking, the model gives its verdict in the first words and then defends it. The working that follows sometimes proves my formula right, and the model may or may not notice.
When I asked for the working *before* the verdict, the wrong opening disappeared completely, and most answers came out right.

1. **Thinking is the main factor.** With any thinking, 40/40 right. Without it, wrong at first in 26 of 30.
2. **What matters is doing the work before the verdict, hidden or visible.** A verdict given before any work is a guess, and it was wrong all 26 times. Asking for the work first removed every wrong opening.
3. **Without thinking, models differ in recovery, not in the first mistake.** Luna writes short answers and never recovers. Opus 5 writes long ones, works through the math in the open, and usually recovers.
4. **It matches my chats.** No thinking stayed wrong; 4 seconds of thinking reversed mid-answer.
5. **Luna slips on the arithmetic, which surprised me on such a simple problem.** Without thinking, it turned (364−n+i)! into (365−n+i)! in 4 of 10 answers in Run 2 and 4 of 10 in Run 6. Opus 5 without thinking also made small slips (wrong decimals, a stray ÷364), but its derivations always reached the right formula, and no slip changed its verdict. Sol didn't make the off-by-one either. With thinking, neither provider slipped.
6. **Opus 5.5's thinking can't be turned off.** The effort can still be lowered (about 400–620 reasoning tokens at `low` against about 790 by default), but not to zero. That takes away some control over token usage and throughput. It still seems a reasonable trade: Anthropic sets the minimum itself, maybe depending on the task.
7. **Problems I didn't ask about show up uninvited**, like the classic birthday problem (the probability that at least two people share a birthday). I never mentioned it, yet many answers bring up that broader version. My guess is that models drift toward the version they've seen most, and that this sometimes leads to a wrong answer, but that's only a guess.
