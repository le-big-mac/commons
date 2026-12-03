"""check-sayings.py SAYINGS.csv -- checks the table of distinct sayings: every fragment (right_frags and wrong_frags, separated by |) at most
five words as the Ngram Viewer counts them (a hyphened word counts three, a word ending in 's or 'd counts two), with no mark of punctuation
other than a hyphen or an apostrophe inside a word; a row not marked unmeasurable has at least one fragment on each side and no fragment on
both; ids are distinct."""
import sys, csv, re
def tokens(p):
    n = 0
    for w in p.split(): n += 1 + 2 * w.count('-') + (1 if re.search(r"[a-z]'[a-z]+$", w) else 0)
    return n
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); bad = 0; ids = set(); meas = 0
for r in rows:
    if r['id'] in ids: print('id twice:', r['id']); bad += 1
    ids.add(r['id'])
    R = [f.strip() for f in r['right_frags'].split('|') if f.strip()]; W = [f.strip() for f in r['wrong_frags'].split('|') if f.strip()]
    for f in R + W:
        t = tokens(f)
        if any(c in f for c in ',;:.!?()+*/_=<>"') or not 1 <= t <= 5: print('NOT ALLOWED (%d words) in %s: %r' % (t, r['id'], f)); bad += 1
    if r['unmeasurable'].strip():
        continue
    meas += 1
    if not R or not W: print('a side without fragments:', r['id']); bad += 1
    if set(x.lower() for x in R) & set(x.lower() for x in W): print('a fragment on both sides:', r['id']); bad += 1
print('%d sayings, %d of them measurable, %d faults' % (len(rows), meas, bad))
