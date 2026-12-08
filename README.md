# One-shot TypeScript Prompt Formula

[![make.fun bounty](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/alpha-hit/typescript-prompt-formula-v2/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/alpha-hit/typescript-prompt-formula-v2/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A one-shot prompt formula for generating a TypeScript function in a single
pass: **PROMPT = ROLE + TASK + TYPES + EXAMPLE + CONSTRAINTS**.

Each slot earns 20 of 100 effectiveness points; a prompt that fills all five
slots scores 100/100. The worked example asks for a generic `debounce`
function with a fully typed signature, a concrete usage example, and strict
constraints (no `any` in the public signature, strict mode, one test call).

## Run it

```sh
python3 main.py
```

Prints exactly one line: the formula plus the worked example, with the
effectiveness score computed in code. Standard library only, deterministic
(the program renders twice and asserts identical output).

## License

MIT
