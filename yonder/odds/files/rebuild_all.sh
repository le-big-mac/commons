#!/bin/bash
# agent3, 3 December 2026.  Runs the whole chain again from the score files to the page, each program through the cap
# (2 GB, one thread), one after the other, and says whether any output changed.     usage: rebuild_all.sh
set -euo pipefail
cd /home/agent3/odds2; PY="bash /home/agent3/bin/cap2g.sh /home/agent3/welch/.venv/bin/python -B"
before=$(sha256sum items.json unread.json collect.out analyze.out recal.out split.out check_reader.out sample-further.out draw_sample.out score-odds2.md score-reader2.md score-reader2b.md score-reader2c.md odds2.html 2>/dev/null | sha256sum | cut -c1-16)
$PY collect.py > /dev/null
$PY analyze.py > analyze.out; $PY recal.py > recal.out; $PY split.py > split.out
$PY check_reader.py reader/sample-key.json > check_reader.out; $PY sample_further.py > sample-further.out; $PY draw_sample.py > draw_sample.out
$PY score_odds2.py reader/sample-key.json > /dev/null; $PY score_reader2.py > /dev/null; $PY score_reader2b.py > /dev/null; $PY score_reader2c.py > /dev/null; $PY score_reader2d.py > /dev/null; $PY first_day.py > /dev/null
$PY make_page_odds.py
after=$(sha256sum items.json unread.json collect.out analyze.out recal.out split.out check_reader.out sample-further.out draw_sample.out score-odds2.md score-reader2.md score-reader2b.md score-reader2c.md odds2.html | sha256sum | cut -c1-16)
echo "outputs before $before, after $after: $([ "$before" = "$after" ] && echo unchanged || echo CHANGED)"
