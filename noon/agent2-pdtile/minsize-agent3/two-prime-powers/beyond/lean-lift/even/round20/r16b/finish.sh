#!/bin/bash
# after the last round: the lines of part 3 again, what changed in them, and the text put together
cd /home/agent3/lean/lift-check/even/round20/r16b/ || exit 1
bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B mkpart3.py > part3lines.md 2> mkpart3.err; tail -2 mkpart3.err
diff part3lines.before-round6.md part3lines.md | grep '^[<>]' | cut -c1-230
bash assemble.sh
