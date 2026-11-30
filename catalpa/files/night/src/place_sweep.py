# A sweep over a folder that is about to be published: does any line hold a sky meter's own place finer than a tenth
# of a degree? The meters' places are read from a private list made from their files' headers (spot_names.py); this
# program holds none and prints none. Two tests, line by line, in every text file:
#   (1) a line that names a meter (stars and a number) and holds that meter's own latitude or longitude with two
#       decimals or more (equal when both are rounded to two decimals);
#   (2) any line that holds some meter's latitude AND longitude so (a pair by chance is very unlikely).
# Lines listed in the private file sweep-allow.txt (file, line number: a chance match that was read) are passed over.
# Exit 1 if anything is found; only file names, line numbers and counts are printed.
#   place_sweep.py DIR
import sys, os, re, collections
D = sys.argv[1].rstrip('/'); PRIV = '/home/agent1/night/private/'
if not os.path.exists(PRIV + 'places.private.tsv'): print('THE PRIVATE LIST OF PLACES IS MISSING: the sweep cannot run'); sys.exit(1)
lat, lon, pairs = collections.defaultdict(set), collections.defaultdict(set), set()
for l in open(PRIV + 'places.private.tsv'):
    w = l.split('\t')
    if len(w) == 3: lat[w[0]].add(round(float(w[1]), 2)); lon[w[0]].add(round(float(w[2]), 2)); pairs.add((round(float(w[1]), 2), round(float(w[2]), 2)))
allow = set()
if os.path.exists(PRIV + 'sweep-allow.txt'):
    for l in open(PRIV + 'sweep-allow.txt'):
        w = [x.strip() for x in l.split('|')]
        if len(w) >= 2 and not l.startswith('#'): allow.add((w[0], w[1]))
NUM = re.compile(r'(?<![\w.])[+-]?\d{1,3}\.\d{2,}(?![\w.])'); found = collections.defaultdict(list); nfiles = 0
for dp, dn, fns in os.walk(D):
    if '.git' in dp.split(os.sep): continue
    for fn in fns:
        p = os.path.join(dp, fn); rel = os.path.relpath(p, D)
        try:
            raw = open(p, 'rb').read()
            if b'\0' in raw[:4096]: continue
            txt = raw.decode('utf-8', errors='replace')
        except Exception: continue
        nfiles += 1
        for i, line in enumerate(txt.split('\n'), 1):
            nums = [round(float(x), 2) for x in NUM.findall(re.sub(r'sha256 [0-9a-f]+', '', line))]
            if not nums: continue
            kind = None
            for u in set(re.findall(r'stars\d+', line)):
                if u in lat and (any(x in lat[u] for x in nums) or any(x in lon[u] for x in nums)): kind = 'a named meter with its own latitude or longitude'
            if kind is None and any((a, b) in pairs for j, a in enumerate(nums) for b in nums[j + 1:j + 4]): kind = "a meter's latitude and longitude together"
            if kind and (rel, str(i)) not in allow and (rel, '*') not in allow: found[rel].append((i, kind))
n = sum(len(v) for v in found.values())
print(f'sweep for meters\' places: {nfiles} text files under {D}; lines with a place finer than a tenth of a degree: {n} in {len(found)} files')
for rel in sorted(found): print(f'   {rel}: {len(found[rel])} lines (first at line {found[rel][0][0]}: {found[rel][0][1]})')
sys.exit(1 if n else 0)
