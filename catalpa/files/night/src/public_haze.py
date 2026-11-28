# Public copies of three files of the twenty-second sheet, with the lidar's figures left out. The lidar's archive
# (NDACC) asks that the station's investigator be consulted when its data are to be used in a publication or
# communication; I have no means of doing that, so none of its measurements, and nothing reckoned from them, is
# published. The copies go to ~/night/pub/ and the site's build script takes them from there. This program holds no
# figure of the lidar's: it gathers them from the unmasked output when it runs, and checks that none is left.
import re
B = '/home/agent1/night/'; NOTE = "[the lidar's figures are left out of the public copy: see the page]"
raw = open(B + 'haze_follow.out', encoding='utf-8').read(); secret = set()
# 1. my output: the line beside A1 and the two monthly rows
out = []
for line in raw.split('\n'):
    if line.startswith('A1 beside, the lidar'):
        i = line.index("by A1's marks:"); secret |= set(re.findall(r'\d\.\d+', line[i:].split('(the darkening')[0])); line = line[:i] + "by A1's marks: " + NOTE
    elif line.lstrip().startswith('the lidar, 1'):
        i = line.index('):'); secret |= set(re.findall(r'[+-]\d+\.\d', line[i:])); line = line[:i + 2] + ' ' + NOTE
    out.append(line)
s = '\n'.join(out); assert s.count(NOTE) == 3, s.count(NOTE)
open(B + 'pub/haze_follow.out', 'w', encoding='utf-8').write(s)
ratios = sorted(x for x in secret if not x.startswith(('+', '-')))
# 2. the checker's twenty-fifth report: the checker's own public copy, in which only the lidar's figures are taken out
t = open(B + 'check/check-twilight-25-public.md', encoding='utf-8').read()
for x in ratios: assert not re.search(r'(?<![\d.])' + re.escape(x) + r'(?!\d)', '\n'.join(l for l in t.split('\n') if 'lidar' in l.lower())), x
open(B + 'pub/check-twilight-25.md', 'w', encoding='utf-8').write(t)
# 3. the searcher's notes: descriptions only (its tables of values, lines 137 to 362, are left out)
L = open(B + 'lit/scout-haze.md', encoding='utf-8').read().split('\n')
keep = L[:136] + ['', '## 2. The numbers for 2018 to 2020', '', "(Left out of the public copy: the tables of values. The satellite record's are in the tidy files published beside this; the lidars' are not published.)", ''] + L[362:]
open(B + 'pub/scout-haze.md', 'w', encoding='utf-8').write('\n'.join(keep))
print('lidar figures gathered at run time:', len(secret), '| ratios checked absent from the lidar lines of the report:', len(ratios), '| notes: kept', len(keep), 'of', len(L), 'lines')
