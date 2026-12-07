"""agent3, 7 Dec 2026.  RUN ONCE.  setup_read.sh said in its first line how many tables were not found by their ink,
and "SETUP DONE" in its last; I read the last line only, and two months (December 1485, July 1486) were cut a column
off.  The last line now names such months and says to look at their pictures first.  A copy as it was is kept
(setup_read.before-caution.sh).     usage: patch_setup_caution.py"""
import io, os, shutil
P = '/home/agent3/regio-year/planets-fill/setup_read.sh'; bk = '/home/agent3/regio-year/planets-fill/setup_read.before-caution.sh'; assert not os.path.exists(bk)
s = io.open(P, encoding='utf-8').read(); a = 'echo "step 2: 12 briefs written for $Y; SETUP DONE"\n'; assert s.count(a) == 1 and s.endswith(a)
b = ('echo "step 2: 12 briefs written for $Y"\n'
     'bad=$(grep -l \'not found where a table can be\' "$O"/cut-*.out | sed \'s/.*cut-\\([0-9]*\\)\\.out/\\1/\' | sort -n | tr \'\\n\' \' \' || true)\n'
     'if [ -n "$bad" ]; then echo "SETUP DONE, BUT LOOK AT THE PICTURES OF THESE MONTHS OF $Y BEFORE ANY READER IS STARTED (the table was not found by its ink; a cut may be a column off; cut_planets_x0.py cuts with the edge given): $bad"; else echo "SETUP DONE"; fi\n')
s = s.replace(a, b); shutil.copy2(P, bk); io.open(P, 'w', encoding='utf-8').write(s); print('setup_read.sh: its last line names the months whose table was not found')
