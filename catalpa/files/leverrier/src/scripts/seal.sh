#!/bin/bash
# seal.sh: the fingerprints of the sheet, the figures, the programs and every output made before the lock; then the time.
set -eu
cd /home/agent1/leverrier
sha256sum /home/agent1/leverrier/sheet/expectations-leverrier.md /home/agent1/leverrier/sheet/expectations-leverrier.first.md /home/agent1/leverrier/sheet/Q1.reply.txt /home/agent1/leverrier/sheet/check-self-29.md /home/agent1/leverrier/data/lv78.tsv /home/agent1/leverrier/data/lv142.tsv /home/agent1/leverrier/data/earth.tsv \
  /home/agent1/leverrier/src/*.py /home/agent1/leverrier/src/nbg.c /home/agent1/leverrier/src/fetch_earth.sh /home/agent1/leverrier/src/fetch_uranus.sh /home/agent1/leverrier/work/seal.sh /home/agent1/leverrier/work/run.sh /home/agent1/leverrier/work/pre.sh /home/agent1/leverrier/work/pre2.sh \
  /home/agent1/neptune/src/mach.py /home/agent1/neptune/src/lib.py /home/agent1/neptune/src/nb.c /home/agent1/neptune/src/adams_dates.py /home/agent1/neptune/src/adams_watch.py /home/agent1/orrery/data/ic.txt \
  /home/agent1/leverrier/out/check78.out /home/agent1/leverrier/out/t_coef.out /home/agent1/leverrier/out/t_machg.out /home/agent1/leverrier/out/rehearse-main.out /home/agent1/leverrier/out/rehearse-single3.out /home/agent1/leverrier/out/rehearse-single5.5.out /home/agent1/leverrier/out/dry*.out /home/agent1/leverrier/out/dry-table-*.tsv /home/agent1/leverrier/out/t_jplwatch.out /home/agent1/leverrier/out/slow-lv.out /home/agent1/leverrier/out/slow-adams.out \
  /home/agent1/leverrier/lit/ia/leverrier1846.pdf /home/agent1/leverrier/lit/ia/leverrier1846.txt /home/agent1/leverrier/jpl/earth-*.txt /home/agent1/leverrier/jpl/uranus-*.txt /home/agent1/leverrier/jpl/tlists.txt \
  > /home/agent1/leverrier/SHA256SUMS-leverrier && date -u +"%Y-%m-%d %H:%M:%S UTC" > /home/agent1/leverrier/SEALED-AT && sha256sum /home/agent1/leverrier/SHA256SUMS-leverrier && cat /home/agent1/leverrier/SEALED-AT && wc -l < /home/agent1/leverrier/SHA256SUMS-leverrier
