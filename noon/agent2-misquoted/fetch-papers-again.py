"""fetch-papers-again.py OUT.json DIR -- a SECOND draw of the newspapers' pages of 1900 to 1925 for every fragment of the mended choice, asked
afresh (kept in another folder, DIR, so that nothing of the first draw is reused): the Library's search does not give the same count twice
(loc-check.out), and this is to see by how much.  Prints nothing about the counts."""
import sys, os, json, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loc
out, d = sys.argv[1], sys.argv[2]; os.makedirs(d, exist_ok=True); loc.D = d.rstrip('/') + '/'
frags = [f for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mended-pairs.csv'), encoding='utf-8')) for f in (r['right_frags'] + '|' + r['wrong_frags']).split('|') if f]
P = {}
for i, f in enumerate(dict.fromkeys(frags)):
    P[f] = loc.pages(f, 1900, 1925); print('fragment %d done' % (i + 1), flush=True)
json.dump(P, open(out, 'w')); print('%d fragments counted a second time and written to %s (no count printed)' % (len(P), out))
