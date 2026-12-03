"""fetch-papers.py SET OUT.json Y0 Y1 -- for every fragment of a set the number of newspaper pages of Chronicling America (Library of
Congress) that hold it between the years Y0 and Y1; one request every six seconds, answers kept on disk.  It prints nothing about
the counts.  A fragment with a hyphen or an apostrophe is searched as it stands."""
import sys, os, json, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loc, fowler19
which, out, y0, y1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
if which == 'fowler': frags = [f for p in fowler19.PAIRS for f in p[4] + p[5]]
elif which == 'pilot': frags = [f for p in fowler19.PILOT for f in p[1] + p[2]]
else: frags = [f for r in csv.DictReader(open(which, encoding='utf-8')) for f in (r['right_frags'] + '|' + r['wrong_frags']).split('|') if f]
P = {}
for i, f in enumerate(dict.fromkeys(frags)):
    P[f] = loc.pages(f, y0, y1); print('fragment %d done' % (i + 1), flush=True)
json.dump(P, open(out, 'w'))
print('%d fragments counted in the newspapers of %d to %d and written to %s (no count printed)' % (len(P), y0, y1, out))
