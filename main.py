#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula a developer pastes to an AI coding agent
to ship a clean, zero-bug TypeScript app in one pass. Deterministic,
Python 3 stdlib only, no network, no randomness, no input.
"""

import os

FORMULA = (
    "ROLE: Staff TypeScript engineer. Build {{app}} ({{stack}}) for "
    "{{users}}: {{features}}; data {{data}}; done={{done}}. Ask nothing: "
    "log assumptions, safest default, one pass.\n"
    "HARD: strict+noUncheckedIndexedAccess+exactOptionalPropertyTypes. "
    "Ban any/as/!/@ts-ignore; unknown+narrowing, discriminated unions, "
    "exhaustive never. Zod-validate API/env/input: parse, don't trust. "
    "Result<T,E> errors+cause; no cross-module throw/empty catch/"
    "silent fallback. No TODO/stub/prod mocks/secrets/needless deps.\n"
    "BUILD: types/contracts -> pure core -> adapters -> UI/CLI.\n"
    "TESTS: unit core + integration boundaries; happy/empty/invalid/failure; "
    "regression per bug, no tautologies.\n"
    "VERIFY: loop tsc --noEmit, eslint --max-warnings=0, fmt --check, test, "
    "build until green; fix root cause, never edit tests/gates to pass.\n"
    "PROOF: paste outputs/test count/tree/run steps, assumptions, limits. "
    "Red gate = not shipped; say so.\n"
    "SWAP: API=contract tests/status codes; UI=a11y+loading/empty/error; "
    "CLI=exit codes/--help."
)


def main() -> None:
    assert 1 <= len(FORMULA) <= 1000, f"gate: {len(FORMULA)} chars"
    assert FORMULA.strip(), "gate: entry is only whitespace"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(FORMULA)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(FORMULA)
    print(f"wrote {path} ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
