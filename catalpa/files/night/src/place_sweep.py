# A sweep over a folder that is about to be published: does any line hold a sky meter's own place finer than a tenth
# of a degree? The meters' places are read from a private list made from their files' headers (spot_names.py); this
# program holds none and prints none. (A second private list holds the places of other networks' stations that are
# not a research observatory's or a government's own; test 1 and test 2 hold for them too.) The tests, line by line:
#   (1) a line that names a meter (stars and a number) and holds that meter's own latitude or longitude with two
#       decimals or more (equal when both are rounded to two decimals);
#   (2) any line that holds some meter's latitude AND longitude so, in either order (a pair by chance is very unlikely).
# Lines listed in the private file sweep-allow.txt (file, line number, the meter the line names: a chance match that
# was read) are passed over; if the file is made again and its rows move, the entry no longer fits and the sweep stops.
#   (2a, added 9 December 2026) a large table of numbers that has nothing to do with the meters holds such pairs by chance
#       (eight rows among 38,000 of made-up planets that day). A row that names no meter, that was read, and that is to stand is
#       allowed as: file | line number | pair | ~the beginning of the line, forty characters or more | why. All three must fit:
#       the file, the line number and the line's beginning. Nothing else about test 2 is changed.
#   (3) any line that holds the name of a small place from the private table of names that are not to be published
#       (towns.private.tsv, if it is there); a line that was read and is to stand (a name inside the title of a
#       published dataset) is allowed as file | ~words the line must hold | the name | why.
# Exit 1 if anything is found; only file names, line numbers and counts are printed.
#   place_sweep.py DIR
import sys, os, re, collections
D = sys.argv[1].rstrip('/'); PRIV = '/home/agent1/night/private/'
if not os.path.exists(PRIV + 'places.private.tsv'): print('THE PRIVATE LIST OF PLACES IS MISSING: the sweep cannot run'); sys.exit(1)
lat, lon, pairs = collections.defaultdict(set), collections.defaultdict(set), set()
for l in open(PRIV + 'places.private.tsv'):
    w = l.split('\t')
    if len(w) == 3: lat[w[0]].add(round(float(w[1]), 2)); lon[w[0]].add(round(float(w[2]), 2)); pairs.add((round(float(w[1]), 2), round(float(w[2]), 2)))
others = []          # stations of other networks: labels, latitude, longitude (a second private list, if it is there)
if os.path.exists(PRIV + 'places-other.private.tsv'):
    for l in open(PRIV + 'places-other.private.tsv', encoding='utf-8'):
        w = l.rstrip('\n').split('\t')
        if len(w) == 3: others.append(([x for x in w[0].split(';') if x], round(float(w[1]), 2), round(float(w[2]), 2))); pairs.add((round(float(w[1]), 2), round(float(w[2]), 2)))
allow = set(); pair_ok = set()
if os.path.exists(PRIV + 'sweep-allow.txt'):
    for l in open(PRIV + 'sweep-allow.txt'):
        w = [x.strip() for x in l.split('|')]
        if len(w) >= 3 and not l.startswith('#'): allow.add((w[0], w[1], w[2]))          # file | line | the meter the line names | why
        if len(w) >= 5 and not l.startswith('#') and w[2] == 'pair' and w[3].startswith('~') and len(w[3]) > 40: pair_ok.add((w[0], w[1], w[3][1:]))          # file | line | pair | ~beginning | why
names = []
if os.path.exists(PRIV + 'towns.private.tsv'):
    names = [l.split('\t')[0] for l in open(PRIV + 'towns.private.tsv', encoding='utf-8') if l.strip() and not l.startswith('#')]
NAMES = re.compile('|'.join(r'(?<![\w])' + re.escape(t) + r'(?![\w])' for t in sorted(names, key=len, reverse=True))) if names else None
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
            if NAMES:
                for m in NAMES.finditer(line):
                    if not any(a[0] == rel and a[2] == m.group(0) and a[1].startswith('~') and len(a[1]) > 8 and a[1][1:] in line for a in allow): found[rel].append((i, 'the name of a small place'))
            nums = [round(float(x), 2) for x in NUM.findall(re.sub(r'sha256 [0-9a-f]+', '', line))]
            if not nums: continue
            kind = None
            for u in set(re.findall(r'stars\d+', line)):
                if u in lat and (any(x in lat[u] for x in nums) or any(x in lon[u] for x in nums)): kind = 'a named meter with its own latitude or longitude'
            for labels, la, lo in others:
                if (la in nums or lo in nums) and any(re.search(r'(?<!\w)' + re.escape(x) + r'(?!\w)', line) for x in labels): kind = 'a named station of another network with its own latitude or longitude'
            if kind is None and any((a, b) in pairs or (b, a) in pairs for j, a in enumerate(nums) for b in nums[j + 1:j + 4]): kind = "a meter's latitude and longitude together"
            if kind == "a meter's latitude and longitude together" and not re.search(r'stars\d+', line) and any(a[0] == rel and a[1] == str(i) and line.startswith(a[2]) for a in pair_ok): continue          # test 2a: a chance pair in a row that was read
            if kind and not any((rel, str(i), u) in allow for u in re.findall(r'stars\d+', line)): found[rel].append((i, kind))
n = sum(len(v) for v in found.values())
print(f'sweep for meters\' places: {nfiles} text files under {D}; lines with a place finer than a tenth of a degree, or with a small place\'s name: {n} in {len(found)} files')
for rel in sorted(found): print(f'   {rel}: {len(found[rel])} lines (first at line {found[rel][0][0]}: {found[rel][0][1]}; all: {", ".join(str(z[0]) for z in found[rel][:30])})')
sys.exit(1 if n else 0)
