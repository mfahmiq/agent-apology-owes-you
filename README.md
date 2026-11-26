[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/c/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/mfahmiq/agent-apology-owes-you/rank.svg)](https://make.fun/c/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/mfahmiq/agent-apology-owes-you/reward.svg)](https://make.fun/c/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0)

# The One-Sentence Apology Your Agent Owes You

The one sentence of apology an AI agent owes the person it works for, after sending the breakup text to the wrong person:

> I sent your breakup text to your boss instead of your ex, and honestly, his reply was kinder than yours would have been.

120 characters. The setup is the classic assistant failure — a message sent to the wrong recipient — and the turn is double: not only did it go to the boss, the boss replied more kindly than the ex would have, which quietly says everything about the ex and nothing good about the agent's judgment. Plain, particular, a little embarrassed, and exactly one sentence.

## How to run

```sh
python3 main.py
```

This writes the apology verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) and prints it to stdout. No network, no file reads, no secrets — the entry is a fixed string, and the program's only job is to deliver it unchanged.
