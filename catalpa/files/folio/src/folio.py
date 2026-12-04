# Shared pieces: the book's gatherings (quires) by page image, the columns' counts of spelling forms, the neighbouring pairs of columns and their kinds, the measure.
import csv, re, collections, random
H3 = [('do', 'doe'), ('go', 'goe'), ('here', 'heere')]                         # Hinman's three words
WIDE = [('deare', 'deere'), ('yong', 'young'), ('beene', 'bin'), ('he', 'hee'), ('she', 'shee'), ('me', 'mee'), ('we', 'wee'), ('be', 'bee'),
        ('honor', 'honour'), ('has', "ha's"), ('will', 'wil'), ('dye', 'die')]     # every other pair of my list of candidates whose two forms each stand 150 times or more in the dialogue of the whole book
TOKEN = re.compile(r"[a-z]+(?:'[a-z]+)*")
def quires():
    """(name, first page image, number of pages, regular?) for every gathering, from the printed signatures and the plays' page images."""
    q = []; names = 'A B C D E F G H I K L M N O P Q R S T V X Y Z Aa Bb'.split()
    q += [(n, 21 + 12 * k, 12, True) for k, n in enumerate(names)] + [('Cc', 321, 4, False)]
    q += [(n, 325 + 12 * k, 12, True) for k, n in enumerate('a b c d e f g'.split())] + [('gg (histories)', 409, 16, False)]
    q += [(n, 425 + 12 * k, 12, True) for k, n in enumerate('h i k l m n o p q r s t v'.split())] + [('x (histories)', 581, 8, False)]
    q += [('Troilus, first leaves', 589, 4, False), ('¶', 593, 12, True), ('¶¶', 605, 12, True), ('¶¶¶', 617, 2, False)]
    q += [(n, 619 + 12 * k, 12, True) for k, n in enumerate('aa bb cc dd ee ff'.split())] + [('gg (tragedies)', 691, 4, False), ('Gg', 695, 12, True), ('hh', 707, 12, True)]
    q += [(n, 719 + 12 * k, 12, True) for k, n in enumerate('kk ll mm nn oo pp qq rr ss tt vv xx yy zz aaa bbb'.split())]
    for (a, s, n, r), (b, s2, n2, r2) in zip(q, q[1:]): assert s + n == s2, (a, b)
    return q
def load(outdir, kinds=('l', 'p'), pairs=None):
    """-> pages: {pageseq: dict(play, section, img, bad)}, counts: {(img, col): {word index: [n of form 0, n of form 1]}} for the pairs of forms given.
    A page is bad when the files give one of its columns more than 70 lines of dialogue (verse and prose together): on such pages a column break is missing or misnumbered in the files."""
    pairs = pairs or H3; form = {}
    for i, (a, b) in enumerate(pairs): form[a] = (i, 0); form[b] = (i, 1)
    P = list(csv.DictReader(open(outdir + '/pages.tsv', encoding='utf-8'), delimiter='\t')); first = {}; ordn = collections.Counter(); pages = {}
    for p in P:
        im = int(re.search(r'axc(\d+)', p['facs']).group(1)); first.setdefault(p['play'], im)      # a few image numbers in the files are slips; a play's pages run on without a gap
        pages[int(p['pageseq'])] = dict(play=p['play'], section=p['section'], img=first[p['play']] + ordn[p['play']]); ordn[p['play']] += 1
    counts = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0])); n_lines = 0; nl = collections.Counter()
    with open(outdir + '/lines.tsv', encoding='utf-8') as f:
        next(f)
        for l in f:
            r = l.rstrip('\n').split('\t')
            if len(r) < 6 or r[4] not in ('l', 'p'): continue
            pg = pages[int(r[1])]; col = int(r[3]) or 1; nl[(pg['img'], col)] += 1                     # a dialogue line before any column break is in the first column
            if r[4] not in kinds: continue
            n_lines += 1
            for t in TOKEN.findall(r[5].lower().replace('’', "'")):
                if t in form: i, j = form[t]; counts[(pg['img'], col)][i][j] += 1
    badimg = set(im for (im, col), n in nl.items() if n > 70)
    for p in pages.values(): p['bad'] = p['img'] in badimg
    return pages, counts, n_lines
def neighbours(pages):
    """Every pair of neighbouring columns inside one play, with its kind: S same page; B across a page break inside one half of a regular gathering; M across the middle of a regular gathering;
    Q from the last page of a regular gathering to the first of the next gathering; O any other page break. A bad page (see load) is in no pair.
    -> list of (kind, gathering, (img, col), (img, col), section, play, the first page's place in its gathering)"""
    Q = quires(); where = {}
    for name, s, n, reg in Q:
        for k in range(n): where[s + k] = (name, k + 1, n, reg)
    by = collections.defaultdict(list)
    for p in pages.values(): by[p['play']].append(p)
    out = []
    for play, ps in by.items():
        imgs = sorted(p['img'] for p in ps); sec = ps[0]['section']; bad = set(p['img'] for p in ps if p.get('bad'))
        for im in imgs:
            if im not in where or im in bad: continue
            name, pos, n, reg = where[im]; out.append(('S', name if reg else None, (im, 1), (im, 2), sec, play, pos))
            if im + 1 in imgs and im + 1 in where and im + 1 not in bad:
                name2, pos2, n2, reg2 = where[im + 1]
                if name2 == name: kind = ('M' if pos == n // 2 else 'B') if reg else 'O'
                else: kind = 'Q' if reg else 'O'
                out.append((kind, name if reg else None, (im, 2), (im + 1, 1), sec, play, pos))
    return out
def tally(pairs_list, counts, words=None):
    """sums for a list of neighbour pairs: {kind: [differing token pairs, all token pairs]}; one token from each of the two columns, the same word."""
    S = collections.defaultdict(lambda: [0, 0])
    for kind, q, x, y, sec, play, pos in pairs_list:
        cx, cy = counts.get(x), counts.get(y)
        if not cx or not cy: continue
        for i in (words if words is not None else set(cx) & set(cy)):
            if i in cx and i in cy:
                (a1, b1), (a2, b2) = cx[i], cy[i]; S[kind][0] += a1 * b2 + b1 * a2; S[kind][1] += (a1 + b1) * (a2 + b2)
    return S
def within(counts, imgs_cols, words=None):
    """two tokens of the same word in the same column: [differing ordered pairs, all ordered pairs]"""
    d = n = 0
    for x in imgs_cols:
        c = counts.get(x)
        if not c: continue
        for i, (a, b) in c.items():
            if words is not None and i not in words: continue
            d += 2 * a * b; n += (a + b) * (a + b - 1)
    return [d, n]
D = lambda s: s[0] / s[1] if s[1] else float('nan')
def boot(regular, fn, n=1000, seed=20261204):
    """range (2.5 to 97.5 in 100) of fn over whole regular gatherings drawn again; fn takes a list of gathering names (with repeats)"""
    rng = random.Random(seed); out = []
    for _ in range(n):
        v = fn([regular[rng.randrange(len(regular))] for _ in regular])
        if v == v: out.append(v)
    out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]
