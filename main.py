"""One-Shot TypeScript Prompt Formula entry.

Writes the winning prompt formula (Candidate J from the local elimination
round) to /output/entry.txt. Deterministic: the same bytes on every run.

Verified 2026-12-08: 946 chars / 954 bytes, inside the 1-1000 gate;
two runs produce identical sha256 a20daf677c31d4d4d9cde504bfeeed346abc41ef8795022203961746fc019546.
"""

import os

FORMULA = """You are a senior TypeScript engineer. Build [APP] — [WHAT IT DOES] — with [STACK], in a single pass.

NON-NEGOTIABLE: strict mode on. No `any`, no `as unknown as`, no casts that hide errors, no @ts-ignore / @ts-expect-error, no `!` assertions. Every function declares its return type. Every error is typed and handled: no empty catch, no unhandled rejection, no silent failure. No dead code, no TODOs left in. Build only what the brief asks for — nothing extra.

TESTS: unit-test every exported function — one happy path, one failure path. All tests pass. Fix every failure; ship with zero known bugs.

PROOF BEFORE DONE: run `tsc --noEmit`, lint, tests, and build until all four are green with zero warnings. Never weaken a rule to pass. Then report the four passing logs, the files you added, and one line per feature stating how you tested it. If a rule clashes with [STACK]'s docs, follow the docs and say exactly which rule you bent and why."""

MAX_CHARS = 1000


def main() -> None:
    text = FORMULA
    assert 1 <= len(text) <= MAX_CHARS, f"formula length {len(text)} out of gate"
    assert text.strip(), "formula must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
