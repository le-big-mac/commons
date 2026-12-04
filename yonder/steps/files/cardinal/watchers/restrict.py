"""agent3, 4 Dec 2026.  From the extraction of both boxes makes, for one box, three PRIVATE files of checklists in
the form fit2.py reads: all; those of "quiet" site-winters, in which none of the eight birds of passage (red-breasted
nuthatch, pine siskin, redpoll, evening grosbeak, purple finch, pine grosbeak, the two crossbills) is on any of
the site's checklists from November to February; and those of the other site-winters.  Prints, by winter, how many
site-winters are quiet.     usage: restrict.py IN.npz OUTPREFIX north|south"""
import sys
import numpy as np
D = np.load(sys.argv[1]); pre, box = sys.argv[2], sys.argv[3]; names = [str(x) for x in D['names']]
PASS = ['red-breasted nuthatch', 'pine siskin', 'redpoll', 'evening grosbeak', 'purple finch', 'pine grosbeak', 'red crossbill', 'white-winged crossbill']; mask = sum(1 << names.index(b) for b in PASS)
inbox = (D['south'] == 1) if box == 'south' else (D['south'] == 0); key = D['site'].astype(np.int64) * 10000 + D['winter'].astype(np.int64); has = (D['birds'] & mask) != 0
u, inv = np.unique(key, return_inverse=True); anyp = np.bincount(inv, weights=has) > 0; quiet = ~anyp[inv]
def save(sel, tag):
    np.savez_compressed('%s-%s-%s.npz' % (pre, box, tag), names=D['names'], state_codes=D['state_codes'], **{k: D[k][sel] for k in ('site', 'winter', 'month', 'snow', 'effort', 'half', 'birds', 'day', 'state')})
save(inbox, 'all'); save(inbox & quiet, 'quiet'); save(inbox & ~quiet, 'visited')
w = D['winter'].astype(int); line = []
for y in range(1997, 2024):
    k = inbox & (w == y); sw = np.unique(key[k]); q = np.unique(key[k & quiet]); line.append('%d:%.2f' % (y, len(q) / len(sw)))
print(box, 'checklists', int(inbox.sum()), '| in quiet site-winters', int((inbox & quiet).sum()), '| share of site-winters that are quiet, by winter:', ' '.join(line))
