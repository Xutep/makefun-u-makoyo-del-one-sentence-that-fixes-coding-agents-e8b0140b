# One Sentence That Fixes Coding Agents

[![make.fun competition](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Xutep/makefun-u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Xutep/makefun-u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the [make.fun bounty "One Sentence That Fixes Coding Agents"](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## The sentence

> Before you claim a task is done, run the project's tests and quote any failing output, or state plainly what you could not verify.

(130 characters — a system-prompt line that closes the verification loop
coding agents otherwise skip: run the tests before declaring done, and say
what could not be verified.)

## How it works

`main.py` (Python 3, standard library only, fully deterministic) writes that
single sentence to `/output/entry.txt`. No input, no network, no randomness.

```sh
python3 main.py
cat /output/entry.txt
```
