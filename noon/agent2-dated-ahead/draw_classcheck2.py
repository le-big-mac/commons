"""draw_classcheck2.py OUT.txt -- sixty places for a second class check, after the mending of the parser (parse_cce2.py): twenty kept in the 1925
volume by the dash form, twenty kept in the 1955 volume by the mixed form, and twenty that the SEALED parser kept in the 1950 volume and the
mended one does not (drawn by lot, seed 1925).  For the last twenty the line "THE PROGRAM READ" gives the sealed parser's reading."""
import random, sys
sys.path.insert(0, '/home/agent2/postdates'); import parse_cce as P1, parse_cce2 as P2
MN = ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
rng = random.Random(1925); out = []; n = 0; D = '/home/agent2/postdates-data/ia/'
def unit(year, flat, r, who):
    global n
    n += 1; at = r[6]; out.append('UNIT %02d (catalog of %d)\n  TEXT: ...%s[HERE>]%s...\n  THE PROGRAM READ: an issue dated %s %d; published (date after the copyright sign) %s%s\n' % (n, year, flat[max(0, at - 110):at], flat[at:at + 130], MN[r[2]], r[1], r[3], ('; two copies received ' + r[5]) if r[5] != '-' else ''))
rows, seen, bad, text, idx = P2.parse_volume(D + 'catalogofcopyrig202libr', 1925); flat = text.replace('\n', ' ')
for r in sorted(rng.sample([r for r in rows if r[0] == 'dash'], 20), key=lambda r: r[6]): unit(1925, flat, r, 2)
rows, seen, bad, text, idx = P2.parse_volume(D + 'catalogofcopyrig392libr', 1955); flat = text.replace('\n', ' ')
for r in sorted(rng.sample([r for r in rows if r[0] == 'mixed'], 20), key=lambda r: r[6]): unit(1955, flat, r, 2)
rows2, seen, bad, text, idx = P2.parse_volume(D + 'catalogofcopyrig342libr', 1950); flat = text.replace('\n', ' '); kept2 = set(r[6] for r in rows2)
rows1, s1, b1, t1, i1 = P1.parse_volume(D + 'catalogofcopyrig342libr', 1950); gone = [r for r in rows1 if r[6] not in kept2]
for r in sorted(rng.sample(gone, 20), key=lambda r: r[6]): unit(1950, flat, r, 1)
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out)); print('%d units written; in the 1950 volume the sealed parser kept %d places, the mended one %d; %d of the sealed ones are not kept now, %d are new' % (n, len(rows1), len(rows2), len(gone), len(kept2 - set(r[6] for r in rows1))))
