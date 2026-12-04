# Made-up books for a dry run of the scoring: the real pages and lines, with every token of the words under test given a made-up spelling.
# usage: python3 -I fake.py REAL_OUT FAKE_DIR KIND [SEED]
#   KIND copy : each play has its own drifting preference for each word, which knows nothing of pages (what the copy alone would give)
#   KIND men  : two men. In half of the gatherings one man, drawn by lot, sets every page; in the other half a man is drawn by lot for pages 1 to 6 and again for pages 7 to 12
#               (so the halves have different men in about a quarter of the gatherings). A man keeps his spelling nine times in ten.
#   KIND page : each page leans its own way, to the longer or the shorter form, whoever set it
import sys, os, re, random, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import folio as F
REAL, FAKE, KIND = sys.argv[1], sys.argv[2], sys.argv[3]; rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
os.makedirs(FAKE, exist_ok=True); shutil.copy(REAL + '/pages.tsv', FAKE + '/pages.tsv')
pairs = F.H3 + F.WIDE; form = {}
for i, (a, b) in enumerate(pairs): form[a] = i; form[b] = i
pages, _, _ = F.load(REAL); where = {}
for name, s, n, reg in F.quires():
    for k in range(n): where[s + k] = (name, k + 1, n, reg)
men = {}; pagelean = {}; drift = {}
def man_of(img):
    name, pos, n, reg = where.get(img, ('?', 1, 2, False))
    if name not in men: men[name] = (rng.randrange(2), rng.randrange(2)) if rng.random() < 0.5 else (lambda m: (m, m))(rng.randrange(2))
    return men[name][0 if pos <= n // 2 else 1]
out = open(FAKE + '/lines.tsv', 'w', encoding='utf-8')
with open(REAL + '/lines.tsv', encoding='utf-8') as f:
    out.write(next(f))
    for l in f:
        r = l.rstrip('\n').split('\t')
        if len(r) < 6 or r[4] not in ('l', 'p'): out.write(l); continue
        img = pages[int(r[1])]['img']; play = r[0]
        def sub(m):
            t = m.group(0); i = form.get(t.lower())
            if i is None: return t
            if KIND == 'copy':
                p = drift.setdefault((play, i), rng.random()); p = min(0.98, max(0.02, p + rng.gauss(0, 0.02))); drift[(play, i)] = p
            elif KIND == 'men':
                p = 0.9 if (man_of(img) + (1 if i == 2 else 0)) % 2 == 0 else 0.1        # the first man: doe, goe, here; the second: do, go, heere
            else:
                p = pagelean.setdefault(img, rng.choice((0.25, 0.5, 0.75)))
            return pairs[i][1] if rng.random() < p else pairs[i][0]
        r[5] = re.sub(r"[A-Za-z]+(?:'[A-Za-z]+)*", sub, r[5]); out.write('\t'.join(r) + '\n')
out.close(); print('made', FAKE, KIND)
