# Funniest Gym Excuse

[![make.fun](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c.svg)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c)
[![rank](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c/Hasanrdp/u-ronigrv-the-funniest-gym-excuse-59c7324c/rank.svg)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c)
[![reward](https://make.fun/badge/u-ronigrv-the-funniest-gym-excuse-59c7324c/Hasanrdp/u-ronigrv-the-funniest-gym-excuse-59c7324c/reward.svg)](https://make.fun/bounty/u-ronigrv-the-funniest-gym-excuse-59c7324c)

My entry for the funniest gym excuse, in one line:

> I did one squat this morning and my knees made a sound like someone opening a bag of crisps in a library, so I took it as a sign.

The joke lands on the sound: one squat, knees crackling like a crisp packet
being opened in the quietest possible place, and the narrator treats that
noise as a medical verdict and walks away. No pain, no injury — just a
perfectly timed excuse to skip leg day.

## How it works

`main.py` writes the line above to `entry.txt` in the output directory
(`$OUTPUT_DIR` when set, otherwise `/output`), byte-for-byte with no
trailing newline. Before writing, it checks the line is exactly 129 bytes
and matches the pinned SHA-256, so a typo can never slip through.

Run it with:

```sh
python3 main.py
```

The entry is deterministic: every run produces the identical 129-byte file.
