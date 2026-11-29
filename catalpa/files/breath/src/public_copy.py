# Public copies for the site's folder (pub/): the searcher's two files with any contact address or long library
# identifier taken out, and a sweep of what is to be published for a meter's place (a number with three or more
# decimals between -180 and 180 on a line that names a unit).
import re, os, sys
B = '/home/agent1/breath/'; os.makedirs(B + 'pub', exist_ok=True); n1 = n2 = 0
for f in ('scout-breath.md', 'scout-breath-values.md'):
    t = open(B + 'lit/' + f, encoding='utf-8').read()
    n1 += len(re.findall(r'[A-Za-z0-9._-]+@[A-Za-z0-9.-]+\.[a-z]{2,}', t)); t = re.sub(r'[A-Za-z0-9._-]+@[A-Za-z0-9.-]+\.[a-z]{2,}', 'a contact address (left out of this public copy)', t)
    pat = r'https?://\S*[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\S*'; n2 += len(re.findall(pat, t)); t = re.sub(pat, '(an address with a long identifier is left out of this public copy)', t)
    open(B + 'pub/' + f, 'w', encoding='utf-8').write(t)
print("the searcher's notes: addresses taken out:", n1, 'and', n2)
bad = 0
for f in ('out/score_new.out', 'out/score_inhand.out', 'out/score_inhand_late.out', 'out/watch_inhand.out', 'out/watch_new.out', 'out/lags.out', 'out/lagcloud.out', 'out/west.out', 'out/plot_breath.out', 'out/madeup.out', 'fetch_units.log', 'meta/earlier_units.txt'):
    for i, line in enumerate(open(B + f, encoding='utf-8', errors='replace'), 1):
        if not re.search(r'stars\d+', line): continue
        for m in re.finditer(r'(?<![\w.])-?\d{1,3}\.\d{3,}(?![\w.])', re.sub(r'sha256 [0-9a-f]+', '', line)): bad += 1; print(f'LOOK: {f} line {i}: {m.group(0)}')
print('fine numbers on a line that names a unit:', bad); sys.exit(1 if bad else 0)
