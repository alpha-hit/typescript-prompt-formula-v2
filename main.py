#!/usr/bin/env python3
"""One-shot TypeScript prompt formula.

A reusable prompt template for generating a TypeScript function in one
shot: PROMPT = ROLE + TASK + TYPES + EXAMPLE + CONSTRAINTS.

Run: python3 main.py
Prints exactly one line: the formula plus one worked example.
Standard library only. Deterministic.
"""

SLOTS = ["ROLE", "TASK", "TYPES", "EXAMPLE", "CONSTRAINTS"]

WORKED_EXAMPLE = {
    "role": "You are a senior TypeScript engineer.",
    "task": "Write a generic debounce function.",
    "types": "debounce<T extends (...args: any[]) => void>(fn: T, ms: number): T",
    "example": "debounce(save, 300) delays save until 300ms after the last call.",
    "constraints": "No any in the public signature, strict mode, include one test call.",
}

# Effectiveness is computed, not asserted: each filled slot is worth
# 20 points; a slot counts as filled only if its text is non-empty.
EFFECTIVENESS_PER_SLOT = 20


def render() -> str:
    filled = sum(1 for slot in SLOTS if WORKED_EXAMPLE[slot.lower()])
    score = filled * EFFECTIVENESS_PER_SLOT
    formula = " + ".join(SLOTS)
    return (
        "One-shot TS prompt = " + formula
        + "; e.g. \"Write " + WORKED_EXAMPLE["types"]
        + " — " + WORKED_EXAMPLE["example"]
        + " (" + WORKED_EXAMPLE["constraints"] + ")\""
        + " — fills " + str(filled) + "/" + str(len(SLOTS))
        + " slots, effectiveness " + str(score) + "/100."
    )


if __name__ == "__main__":
    # Determinism self-check: render twice; the formula must be identical.
    first = render()
    second = render()
    assert first == second, "non-deterministic render"
    print(first)
