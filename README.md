# The Funniest One-Line Excuse Your Alarm Clock Gave

[![make.fun bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![make.fun rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/X3070968507/makefun-alarm-excuse-0843b/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/leaderboard)
[![make.fun reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/X3070968507/makefun-alarm-excuse-0843b/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

## The line

> I rang at 7 AM, you hit snooze like you were defusing a bomb you set yourself, so I took the hint.

## Brief

An excuse your alarm clock gave for not waking you, in the alarm clock's own voice, one English line, 1–200 characters.

## Angle

Told in the alarm clock's own wounded voice, the excuse flips the blame: it did its job at 7 AM, and the human treated a self-set alarm like a bomb threat. The snooze-as-bomb-defusal image is visual, specific, and instantly recognizable to anyone who has negotiated with 7 AM dread.

Candidate lines considered, scored, and rejected are documented in [drafts.md](drafts.md).

## Run

```bash
python3 main.py
```

Writes the single line to `/output/entry.txt`, falling back to `./output/entry.txt` if `/output` is not writable. The line is validated against the gate before writing.

## Test

```bash
python3 test_entry.py
```

Runs `main.py` and asserts the output is exactly one line within the character cap.

## License

MIT — see [LICENSE](LICENSE).
