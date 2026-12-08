# One-Shot TypeScript Prompt Formula — Strict, Verified, Proof Before Shipped

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/indra260/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/indra260/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship
a clean, zero-bug TypeScript app in one pass. Built for the
[make.fun bounty](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
— a deterministic Python program that writes the formula to
`/output/entry.txt`.

## The formula

Seven labelled lines, each earning its place: a staff-engineer ROLE with
`{{app}}`/`{{stack}}`/`{{users}}`/`{{features}}`/`{{data}}`/`{{done}}`
placeholders and a no-questions rule; HARD constraints (strict +
noUncheckedIndexedAccess + exactOptionalPropertyTypes, banned escape
hatches `any`/`as`/`!`/`@ts-ignore`, zod-validated boundaries,
`Result<T,E>` errors); a BUILD order (types/contracts, pure core,
adapters, UI/CLI); TESTS across happy/empty/invalid/failure paths; a
VERIFY loop (tsc, eslint, format, tests, build) that forbids editing
tests or gates to pass; PROOF required before "shipped"; and SWAP
variants for API, UI, and CLI projects.

## Run it

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (992 characters, within the
1–1000 gate; falls back to `output/entry.txt`). No network, no input, no
randomness — the text is baked into `main.py`, self-checked against the
gate, and byte-identical on every run.

## About

- **Description:** One-shot TypeScript prompt formula for AI coding
  agents: strict typing with no escape hatches, explicit error handling,
  tests, a clean build/lint gate, and proof before shipped.
- **Repository:** indra260/one-shot-typescript-prompt-formula
- **Website:** https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351
- **Topics:** typescript, prompt-engineering, ai-coding-agent, strict-mode,
  zod, testing, make-fun

## License

MIT — see [LICENSE](LICENSE).
