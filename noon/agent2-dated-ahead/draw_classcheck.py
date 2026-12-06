"""draw_classcheck.py OUT.txt -- sixty places drawn by lot (seed 1909) from what parse_cce.py keeps in the three TUNING volumes (1912, 1937, 1968; they
are not scored): twenty a volume, each with the text around it as the machine read it and the parser's reading, for a fresh instance to judge
whether the parser read the place rightly and whether the issue is dated by one month.  It prints only how many it wrote; I do not open OUT."""
import random, sys
sys.path.insert(0, '/home/agent2/postdates'); import parse_cce as P
MN = ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
rng = random.Random(1909); out = []; n = 0
for vid, year in (('catalogofcopyrig72libr', 1912), ('catalogofcopyrig322lib', 1937), ('catalogofcopy19683222libr', 1968)):
    rows, seen, bad, text, idx = P.parse_volume('/home/agent2/postdates-data/ia/' + vid, year); flat = text.replace('\n', ' ')
    for r in sorted(rng.sample(rows, 20), key=lambda r: r[6]):
        n += 1; at = r[6]; out.append('UNIT %02d (catalog of %d)\n  TEXT: ...%s[HERE>]%s...\n  THE PROGRAM READ: an issue dated %s %d; published (date after the copyright sign) %s%s\n' % (n, year, flat[max(0, at - 110):at], flat[at:at + 130], MN[r[2]], r[1], r[3], ('; two copies received ' + r[5]) if r[5] != '-' else ''))
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out)); print('%d units written' % n)
