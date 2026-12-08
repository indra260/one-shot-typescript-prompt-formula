# Duel — candidate formulas for "One-Shot TypeScript Prompt Formula"

Rubric (judge order): 1) reusable one-shot formula for a clean, zero-bug
TypeScript app; 2) concrete constraints — strict typing, no escape
hatches, explicit error handling, tests, clean build+lint gate as
non-negotiable; 3) verification loop + proof before "shipped";
4) reusability via placeholders/parameters/variants; 5) clarity and
economy, paste-as-written. Hard gate: entry.txt 1–1000 chars.

## Candidates

1. **Labelled 7-line formula (ROLE/HARD/BUILD/TESTS/VERIFY/PROOF/SWAP),
   dense** — staff role, six `{{placeholders}}`, no-questions rule;
   strict+noUncheckedIndexedAccess+exactOptionalPropertyTypes, banned
   `any`/`as`/`!`/`@ts-ignore`, zod boundary parsing, `Result<T,E>`;
   build order; four-path tests; named verify commands with an
   anti-cheat clause (never edit tests/gates to pass); proof list;
   API/UI/CLI swap variants. 992 chars. Hits all five criteria.
2. **Checklist prose ("write clean TypeScript, add tests, make sure it
   builds")** — readable but generic: no named flags, no banned escape
   hatches, no proof. Loses criterion 2 outright to any specific entry.
3. **Mega-prompt with architecture essay + example app baked in** —
   specific, but tied to one stack/app, blows the 1000-char gate, and
   fails criterion 4 (reusability) and 5 (economy).
4. **Verification-only formula (loop + proof, thin constraints)** —
   strong on criterion 3, but "strict" without naming the escape
   hatches lets the agent cast its way green; loses criterion 2, which
   outranks 3.
5. **Placeholder-heavy template with blanks for every rule** — maximally
   reusable, but the developer must author the constraints themselves;
   loses criteria 2 and 5 (not paste-and-go).

## Verdict

**Winner: candidate 1.** It is the only variant that is simultaneously
paste-ready, placeholder-reusable, and concrete where the judge looks
first: named tsconfig flags, an explicit escape-hatch ban list,
boundary validation, typed errors, a command-level verify loop with an
anti-cheat clause, and a proof requirement before "shipped" — plus
one-line API/UI/CLI variants for criterion 4. Candidates 2 and 5 are
too generic, 3 is over-gate and app-bound, 4 concedes the
higher-ranked constraint criterion.

## Char-budget note

Draft v1 measured 1159 chars and tripped the self-check gate; trimmed
in separate revision passes (1159 → 1135 → 1015 → 1003 → 992) by
shortening placeholders and labels, never by dropping a rubric item.
Final: 992 chars, no trailing newline, byte-identical across runs.
