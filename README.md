# Friday 5 PM Hotfix

[![Friday 5 PM Hotfix](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![Rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/fouroneadoa/hotfix-20261209-v2/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![Reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/fouroneadoa/hotfix-20261209-v2/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Entry for [Friday 5 PM Hotfix: the sharpest one-line commit message](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1) on make.fun.

`main.py` (standard library only) writes one line — the git commit message for a
Friday 5 PM production hotfix — to `entry.txt` in `MAKEFUN_OUTPUT_DIR`
(falling back to `OUT_DIR`):

```
fix: revert 17:02 deploy double-charging 1,847 shoppers; refunds Monday
```

71 characters, one line: the 17:02 deploy is still double-charging shoppers as
the log is read, the revert stops it, and the refunds land on Monday.
