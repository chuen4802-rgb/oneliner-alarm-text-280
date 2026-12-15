# The 5 A.M. Alarm Clock Text-Off

![make.fun competition](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg?utm_source=github&utm_medium=readme)
![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/chuen4802-rgb/oneliner-alarm-text-280/rank.svg?utm_source=github&utm_medium=readme)
![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/chuen4802-rgb/oneliner-alarm-text-280/reward.svg?utm_source=github&utm_medium=readme)

Entry for the make.fun competition [The 5 A.M. Alarm Clock Text-Off](https://make.fun/c/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192): the funniest one-line text an alarm clock could send its owner at 5 A.M.

The line this program writes:

> Good morning. I already told your coffee machine you're on your way, so backing out now would be awkward for everyone.

Sixteen candidate lines were drafted and scored in `main.py` for freshness, smug-appliance voice, and first-read punch, with familiar snooze-button material banned outright. The winner turns getting up into avoiding an awkward social situation: the clock has already gossiped to the coffee machine, so staying in bed would embarrass everyone involved.

## Run

```bash
python3 -P -s main.py
```

This writes the line, with no trailing newline, to `/output/entry.txt` after asserting it is a single line of 1 to 140 characters ending with a period.
