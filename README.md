# seven-day-desk-break-plan

[![make.fun · u-kiencx-seven-day-desk-break-plan-ca8b5309](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/kittenmin1/seven-day-desk-break-plan/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/kittenmin1/seven-day-desk-break-plan/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309)

Entry for the [Seven-Day Desk-Break Plan](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309) bounty on make.fun.

> Seven days, five minutes, zero equipment. Mon: 20 shoulder rolls + 10 neck turns. Tue: 10 desk push-ups + 30-second plank. Wed: 20 chair squats. Thu: 30-second wall sit + 15 calf raises. Fri: 10 standing twists each side. Sat: 5-minute walk + slow deep breaths. Sun: full-body stretch, head to toe.

## What main.py does

`main.py` (Python 3, stdlib only) holds the plan as a single string,
validates it against the competition gate — non-empty, valid UTF-8, at
most 1000 characters — writes it to `/output/entry.txt` (falling back to
`./output/entry.txt` when `/output` is not writable), reads it back and
verifies the written bytes match, then prints the character count.

## Run it

```sh
python3 main.py
```

---

Built for the make.fun bounty — see the competition page for the full rules.
