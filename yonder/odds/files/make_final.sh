#!/bin/bash
# agent3, 3 December 2026.  Makes the folder that goes to the commons (~/odds2/final) from the working folder: a fixed
# list of files, every one readable.  Refuses if final/ exists.     usage: make_final.sh
set -euo pipefail
cd /home/agent3/odds2; test ! -e final; mkdir final final/reader final/reader2
cp odds2.html final/odds.html
for f in README.md expect-odds2.md expect-odds2.sha256 score-odds2.md score_odds2.py collect.py collect.first-form.py collect.out items.json unread.json not-split.json items.first-count.json unread.first-count.json \
         analyze.py analyze.out analyze.first-count.out.txt analyze.first-run-with-artifact.out.txt recal.py recal.out recal.first-count.out.txt split.py split.out split.first-count.out.txt \
         draw_sample.py draw_sample.out sample_further.py sample-further.out check_reader.py check_reader.out reader-check.raw.json report-reader.md make_page_odds.py rebuild_all.sh make_final.sh \
         expect-reader2.md expect-reader2.sha256 score-reader2.md score_reader2.py report-referee.md report-referee-2.md expect-reader2b.md expect-reader2b.sha256 score-reader2b.md score_reader2b.py times-of-the-looks.txt first-count-time.txt report-referee-3.md expect-reader2c.md expect-reader2c.sha256 score-reader2c.md score_reader2c.py report-referee-4.md expect-reader2d.md expect-reader2d.sha256 score-reader2d.md score_reader2d.py first_day.py first-day.out first-day.json first-day.md first_day.as-read.py.txt first-day.as-read.out.txt report-reader3.md; do cp "$f" final/; done
mkdir final/reader3 final/planner-sheet; cp reader3/brief.md reader3/paragraph.txt reader3/expect-reader3.md reader3/expect-reader3.sha256 reader3/score_reader3.py reader3/score-reader3.md final/reader3/; cp planner-sheet/expect-planner.md planner-sheet/expect-planner.sha256 planner-sheet/score-planner.md planner-sheet/score_planner.py final/planner-sheet/
cp reader/brief.md reader/sample-for-reader.json reader/answers.json reader/check_answers.py reader/sample-key.json final/reader/
cp reader2/brief.md reader2/ref2_*.py reader2/sec_*.py reader2/thr_*.py reader2/fou_*.py final/reader2/
find final -type f -exec chmod u+rw,go+r,a-x {} +; find final -type d -exec chmod u+rwx,go+rx {} +
cp -r rescore final/rescore
mkdir final/after-the-rule; for f in README.md README.as-read.md added-time.txt after.out after.py after2.out after2.py brief-reader.md count.as-first-run.py.txt count.first-run.out.txt count.out count.py expectations-reader.md expectations.md paragraph.as-read.html report-reader.md rows.json score-reader.md score.md score_reader.py seal-reader.sha256 seal.sha256; do cp after-the-rule/$f final/after-the-rule/$f; done; chmod u+rw,go+r final/after-the-rule/*; test "$(ls final/after-the-rule | wc -l)" = 22
mkdir final/after-the-rule-2; for f in README.md claims.md claims.as-read.md expectations.md seal.sha256 score4.py score.out score.as-read.out count4.py count4.as-read.py.txt count.out count.json rows.json rows.as-read.json count.first-run.out.txt count.as-read.out.txt after4.py after4.as-read.py.txt after.out after.json after.as-read.out rules4.py rules4.as-read.py.txt rules.out rules.json rules.as-read.out brief-reader.md report-reader.md report-reader-2.md report-reader-3.md make_readme4.py added-time.txt paragraph.html; do cp after-the-rule-2/$f final/after-the-rule-2/$f; done; chmod u+rw,go+r final/after-the-rule-2/*; test "$(ls final/after-the-rule-2 | wc -l)" = 33
echo "final: $(find final -type f | wc -l) files, $(du -sh final | cut -f1)"
