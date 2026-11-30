# tools

- `convert.py` turns `source/*.md` (the script, exported from the Docs script) into `game/prologue.rpy`,
  `game/chapter1-5.rpy`, `game/variables.rpy` and `game/images.rpy`. Run `python3 tools/convert.py source game`.
- `patches.py` holds the small, explicit fixes the converter applies to the script first (making a nested
  branch explicit, naming a flag a later scene checks, and so on). Every patch must match exactly once.
- `autoplay_test.rpy` plays the whole game with random choices and logs every label and menu.
  Copy it into `game/`, run with `SYC_AUTOTEST=1 SYC_SEED=<n> SYC_LOG=/tmp/run.log`, then delete it again.
- `screenshot_test.rpy` renders each screen to `/tmp/shot_*.png` when run with `SYC_SCREENS=1`.
  Same copy-in, copy-out rule.
