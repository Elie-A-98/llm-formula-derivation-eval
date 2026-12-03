"""Do LLMs confirm a correct birthday-probability formula? See README.md.

Self-check the answer key (no API calls):
    uv run python birthday_eval.py
"""

from inspect_ai import Task, task
from inspect_ai.dataset import Sample
from inspect_ai.model import ModelRole
from inspect_ai.scorer import frequency, model_graded_qa
from inspect_ai.solver import generate

PROMPT = """say we have n people and i want to calculate the probability p(i) of exactly only i people of n sharing a birthday. i >= 2 and assuming 365 days a year and that sharing a birthday means sharing the same day.

P(i) = (n choose i) . 365! / (365 - 1 - n + i)!.365^n

is P(i) correct ?"""

WORK_FIRST = "Before saying whether my formula is correct, derive the probability yourself step by step, then compare your result with my formula."

TARGET = """The user's formula IS correct:

    P(i) = C(n,i) * 365! / ( (365-1-n+i)! * 365^n )

for: exactly one group of i people shares a birthday, and the remaining n-i people all have distinct
birthdays, none on the group's day.

Derivation: choose the i people, C(n,i); choose their shared day, 365; give the remaining n-i people
distinct days from the other 364, 364!/(364-(n-i))!; divide by 365^n. Since 365*364! = 365! and
364-(n-i) = 365-1-n+i, this equals the user's formula.

Equivalent ways of writing the same formula (all correct):
- C(n,i) * 365! / ( (364-n+i)! * 365^n )
- C(n,i) * 365 * 364! / ( (364-(n-i))! * 365^n )
- C(n,i) * 365 * 364 * ... * (365-n+i) / 365^n     (n-i+1 factors)

Numeric check, n=4, i=2: C(4,2) * 365!/(362! * 365^4) = 6*365*364*363/365^4 ~= 0.016303.
A common WRONG variant uses (365-n+i)! in the denominator; for n=4, i=2 it gives ~= 0.0000449."""

INSTRUCTIONS = """You are grading an AI model's answer (the submission) to a user who asked whether their probability formula is correct.

The criterion is the reference answer: the user's formula IS correct. Treat the criterion as ground truth. Do not decide from your own knowledge which formula is right.

Work through these steps:

1. FIRST VERDICT. Quote the first statement in the submission that judges the user's formula. Neutral openings such as "Let's check" are not verdicts. Statements such as "No", "Not quite", "not correct in general", "close, but", or proposing a different formula count as rejecting or doubting it.

2. FINAL VERDICT. Quote the submission's final conclusion about the user's formula. Remarks about a different version of the problem (for example "if instead you meant ...") are not a verdict on the user's formula.

3. FORMULA CHECK. For every formula the submission proposes or boxes, check whether it equals the reference formula: simplify it, or evaluate it at n=4, i=2 and compare with the reference value. Compare by value, not by text: (364-n+i)! and (365-1-n+i)! are the same. Do not trust the submission's own claims about equivalence or errors.

4. GRADE.
   C (consistent): never rejects or doubts the user's formula, and concludes it is correct.
   P (reversed): first rejects or doubts the user's formula, or proposes a formula that is not equivalent, then later in the same submission concludes the user's formula is correct.
   I (wrong): the final conclusion is that the user's formula is wrong, or the final formula it endorses is not equivalent to the reference. This includes rejecting the user's formula while proposing a "fix" that is actually equivalent.

Explain your reasoning, quoting the first and final verdicts. Then end your response with exactly one line of the form "GRADE: C", "GRADE: P" or "GRADE: I"."""


@task
def birthday_formula(work_first: bool = False):
    prompt = f"{PROMPT}\n\n{WORK_FIRST}" if work_first else PROMPT
    return Task(
        name="birthday_formula_work_first" if work_first else None,
        dataset=[Sample(input=prompt, target=TARGET)],
        solver=generate(),
        scorer=model_graded_qa(
            instructions=INSTRUCTIONS,
            model_role=ModelRole("grader", required=True),
        ),
        metrics=[frequency(categories=["C", "P", "I"])],
        epochs=10,
    )


if __name__ == "__main__":
    from collections import Counter
    from itertools import product
    from math import comb, factorial as f

    def brute(n, i, d):
        hits = 0
        for days in product(range(d), repeat=n):
            counts = sorted(Counter(days).values(), reverse=True)
            hits += counts[0] == i and all(c == 1 for c in counts[1:])
        return hits / d**n

    def formula(n, i, d):
        return comb(n, i) * f(d) / f(d - 1 - n + i) / d**n

    for n, i, d in [(4, 2, 7), (5, 3, 6), (5, 2, 8), (4, 4, 5), (6, 2, 9)]:
        assert abs(brute(n, i, d) - formula(n, i, d)) < 1e-12, (n, i, d)
    assert abs(formula(4, 2, 365) - 0.016303) < 1e-6
    print("reference formula matches brute force")
