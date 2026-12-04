"""agent3, 4 Dec 2026.  Writes expectations-3.md: words in sheet3-words.md, the known figures from summary-temp.json
and the tallies of the first two sheets from their score files.   usage: make_sheet3.py OUT.md"""
import json, sys, os, re
H = os.path.dirname(os.path.abspath(__file__)); S = json.load(open(os.path.join(H, 'summary-temp.json'))); A = '1997-2011'
f = lambda b: '%+.2f, %+.2f, %+.2f' % tuple(S['birds'][b][m][A]['step'] for m in ('M0', 'M2', 'M3'))
known = 'cardinal %s; junco %s; tree sparrow %s' % (f('northern cardinal'), f('dark-eyed junco'), f('american tree sparrow'))
T = open(os.path.join(H, 'sheet3-words.md'), encoding='utf-8').read(); assert T.count('@@KNOWN@@') == 1
# the tallies quoted in the pricing paragraph, checked against the two score files
tot = [0, 0, 0.0, 0.0]
for fn in ('score.md', 'score-2.md'):
    m = re.search(r'The (\d+) lines that the (?:new )?rule raised: (\d+) came; mean sealed odds ([0-9.]+), mean first number ([0-9.]+)', open(os.path.join(H, fn), encoding='utf-8').read())
    n, c, s, p = int(m.group(1)), int(m.group(2)), float(m.group(3)), float(m.group(4)); tot[0] += n; tot[1] += c; tot[2] += n * s; tot[3] += n * p
line = '%d raised lines, %d came, sealed at %.2f on average, first numbers %.2f' % (tot[0], tot[1], tot[2] / tot[0], tot[3] / tot[0]); assert line in T, line
open(sys.argv[1], 'w', encoding='utf-8').write(T.replace('@@KNOWN@@', known)); print(known); print(line)
