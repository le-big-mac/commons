"""fairlib.py -- reading an edition of Owen's Book of Fairs (the Internet Archive's own text of a scan) and comparing two editions.

The book has three parts: (1) the fairs county by county, each place with its dates and goods; (2) the same fairs month by month, day by
day; (3) an alphabetical list of places.  This library reads PART 1 as a stream of tokens, marks the numbers that are days of a month,
aligns the streams of two editions word by word (words that stand once in each as anchors, then a diff inside each gap), and returns
the pairs of days that stand at the same place in the two texts.  No place name is parsed: a name misread by the scan costs an anchor,
not a date.

A day is a number from 1 to 31 that follows a month's name, directly or through other days ("May 14, 15", "March 25 and 26").
A date is ANCHORED when one of the four words before the month is before/after/preceding/following/next ("Tuesday before Oct. 10").
Nothing here knows which edition is which."""
import re, difflib, bisect
from collections import Counter

MONTHS = [('jan', 1), ('feb', 2), ('mar', 3), ('apr', 4), ('may', 5), ('jun', 6), ('jul', 7), ('aug', 8), ('sep', 9), ('oct', 10), ('nov', 11), ('dec', 12)]
FULL = {'january': 1, 'february': 2, 'march': 3, 'april': 4, 'may': 5, 'june': 6, 'july': 7, 'august': 8, 'september': 9, 'october': 10, 'november': 11, 'december': 12,
        'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'jun': 6, 'jul': 7, 'aug': 8, 'sep': 9, 'sept': 9, 'oct': 10, 'nov': 11, 'dec': 12}
# misread or broken month names seen in the scans' texts (taken for a month only when a number from 1 to 31 follows)
LOOKALIKES = {'janu': 1, 'janvary': 1, 'fcb': 2, 'ebruary': 2, 'februa': 2, 'arch': 3, 'match': 3, 'marcb': 3, 'ril': 4, 'pril': 4, 'apnl': 4, 'aprit': 4, 'apri': 4,
              'ay': 5, 'my': 5, 'mav': 5, 'une': 6, 'lune': 6, 'jane': 6, 'junc': 6, 'uly': 7, 'joly': 7, 'jaly': 7, 'jnly': 7, 'ily': 7, 'julv': 7,
              'avg': 8, 'ang': 8, 'ug': 8, 'avgust': 8, 'ugust': 8, 'ust': 8, 'auguft': 8, 'tember': 9, 'pt': 9, 'ept': 9, 'eptember': 9, 'scpt': 9, 'sepr': 9,
              'ober': 10, 'oftober': 10, 'odober': 10, 'orober': 10, 'oqober': 10, 'otober': 10, 'oetober': 10, 'oktober': 10, 'ott': 10, 'odl': 10,
              'nor': 11, 'ov': 11, 'ovember': 11, 'vember': 11, 'noy': 11, 'noyember': 11, 'nav': 11, 'nev': 11, 'not': 11, 'dee': 12, 'ec': 12, 'cember': 12, 'dcc': 12, 'decem': 12}
# "Oct." is set with a ligature that the scans read as OR., Od., Oa., Ot. ...: a word of two or three letters with a capital O, when a day follows
OCT_NOT = {'of', 'on', 'old', 'our', 'one', 'ox', 'out', 'oak', 'oat', 'off', 'oil', 'ore', 'owe', 'own', 'odd'}
MONTH_NOT = {'mark', 'market', 'markets', 'martin', 'marts', 'mart', 'mary', 'mares', 'mare', 'marsh', 'maries', 'june\'s', 'decay', 'augustine', 'novel', 'marlow', 'marden', 'marton', 'marston'}
ANCHOR_WORDS = {'before', 'after', 'preceding', 'following', 'next', 'beforc', 'aftcr', 'bcfore', 'befare', 'aster'}
DIM = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
def doy(m, d): return sum(DIM[:m]) + d

def part1(text):
    """the text of the first part: it ends where the calendar or the alphabetical list begins, whichever comes first (the order of
    the two differs between editions)"""
    lines = text.split('\n'); q = len(lines) * 0.25
    mov = [i for i, l in enumerate(lines) if i > q and re.search(r'mov[ec]able\s+fairs', l, re.I)]
    alp = [i for i, l in enumerate(lines) if i > q and re.match(r'^\W{0,3}A\s?L\s?P\s?H\s?A\s?B\s?E\s?T\s?I\s?C\s?A\s?L', l)]
    jan = [i for i, l in enumerate(lines) if i > q and re.match(r'^\W{0,3}J\s?A\s?N\s?U\s?A\s?R\s?Y\W{0,4}\s*$', l)]
    cands = alp[:1] + jan[:1]
    if mov and not (jan and 0 <= mov[0] - jan[0] <= 80): cands.append(mov[0] - 40)      # the heading JANUARY was not read: forty lines back
    assert cands, 'no second part found'
    return '\n'.join(lines[:min(cands)])

def tokens(text):
    """-> list of (key, kind, value, raw): kind 'w' a word, 'n' a number, 'o' an ordinal or a number run into a word, 'p' a bracket"""
    t = text.replace('ſ', 's').replace('ﬅ', 'st').replace('ﬆ', 'st')
    t = re.sub(r'(\w)[-¬»]\s*\n\s*(\w)', r'\1\2', t)        # a word broken at a line's end
    # two single digits with one blank between them and no comma: one number, if it can be a day ("Aug. 2 5" for Aug. 25)
    t = re.sub(r'(?<![\d,])(?<![\d,] )\b([123]) (\d)\b(?! ?\d)', lambda m: m.group(1) + m.group(2) if int(m.group(1) + m.group(2)) <= 31 else m.group(0), t)
    out = []
    for m in re.finditer(r"[A-Za-z&@]+|\d+[a-zA-Z]*|[()\[\]]", t):
        raw = m.group(0); low = raw.lower()
        if raw in '()[]': out.append((raw, 'p', None, raw)); continue
        if re.match(r'^\d+$', raw): out.append(('#', 'n', int(raw), raw)); continue
        if re.match(r'^\d', raw):                                      # 6th, 2d, 13th: an ordinal, or a number run into a word
            d = re.match(r'^\d+', raw).group(0); rest = low[len(d):]
            out.append(('#o' if rest in ('th', 'st', 'd', 'nd', 'rd', 'ft', 'ih') else low, 'o', int(d), raw)); continue
        out.append((low, 'w', None, raw))
    return out

def month_of(toks, i):
    """is token i a month's name?  -> its number or None.  A misread form counts only when a number from 1 to 31 follows."""
    key, kind, val, raw = toks[i]
    if kind != 'w': return None
    if key in FULL: return FULL[key]
    nxt = toks[i + 1] if i + 1 < len(toks) else None
    if not (nxt is not None and nxt[1] == 'n' and 1 <= nxt[2] <= 31): return None
    if key in LOOKALIKES: return LOOKALIKES[key]
    if raw[0] == 'O' and 2 <= len(key) <= 3 and key not in OCT_NOT: return 10
    if 3 <= len(key) <= 9 and key not in MONTH_NOT:
        for p, n in MONTHS:
            if key.startswith(p): return n
    return None

def mark_days(toks):
    """-> (keys, days): keys for the alignment; days[i] = (month, day, anchored) when token i is a day of a month, else None"""
    keys = []; days = [None] * len(toks); cur = None; curpos = None; anchored = False
    for i, (key, kind, val, raw) in enumerate(toks):
        if kind == 'p': keys.append(raw); continue
        mo = month_of(toks, i)
        if mo:
            cur = mo; curpos = i
            anchored = any(toks[j][0] in ANCHOR_WORDS for j in range(max(0, i - 4), i))
            keys.append('M%d' % mo); continue
        if kind == 'n':
            # a number in brackets is a distance in miles (judged by its two neighbours, so that one lost bracket costs one number)
            inb = (i > 0 and toks[i - 1][3] in '([') or (i + 1 < len(toks) and toks[i + 1][3] in ')]')
            if not inb and cur and 1 <= val <= DIM[cur] + (1 if cur == 2 else 0):
                if all(toks[j][1] == 'n' or toks[j][0] in ('and', '&') for j in range(curpos + 1, i)):      # only days and "and" since the month
                    days[i] = (cur, val, anchored); keys.append('#'); continue
            keys.append('#')
            if not inb: cur = None
            continue
        if key not in ('and', '&'): cur = None
        keys.append(key)
    return keys, days

def lis(pairs):
    """the longest run of pairs (i, j), sorted by i, whose j increase"""
    tails = []; tails_idx = []; prev = [None] * len(pairs)
    for n, (i, j) in enumerate(pairs):
        k = bisect.bisect_left(tails, j)
        if k == len(tails): tails.append(j); tails_idx.append(n)
        else: tails[k] = j; tails_idx[k] = n
        prev[n] = tails_idx[k - 1] if k else None
    out = []; n = tails_idx[-1] if tails_idx else None
    while n is not None: out.append(pairs[n]); n = prev[n]
    return out[::-1]

def align(ka, kb):
    """-> list of (i, j): tokens of the two streams that stand for each other (same key), in order"""
    ca, cb = Counter(ka), Counter(kb)
    posb = {k: j for j, k in enumerate(kb) if cb[k] == 1}
    uniq = [(i, posb[k]) for i, k in enumerate(ka) if ca[k] == 1 and k in posb and len(k) >= 4]
    anchors = lis(uniq)
    out = []; pi, pj = 0, 0
    for (ai, aj) in anchors + [(len(ka), len(kb))]:
        sa, sb = ka[pi:ai], kb[pj:aj]
        if sa and sb and len(sa) * len(sb) <= 4000000:
            sm = difflib.SequenceMatcher(None, sa, sb, autojunk=False)
            for blk in sm.get_matching_blocks():
                for n in range(blk.size): out.append((pi + blk.a + n, pj + blk.b + n))
        if ai < len(ka): out.append((ai, aj))
        pi, pj = ai + 1, aj + 1
    return out

def read_text(text):
    toks = tokens(part1(text)); keys, days = mark_days(toks)
    return toks, keys, days

def read(path): return read_text(open(path, encoding='utf-8', errors='replace').read())

def compare_read(A, B):
    """A, B = (toks, keys, days) of two editions -> (rows, stats): rows = (monthA, dayA, anchoredA, monthB, dayB, i, j) for every
    aligned pair of days"""
    (ta, ka, da), (tb, kb, db) = A, B
    al = align(ka, kb)
    rows = [(da[i][0], da[i][1], da[i][2], db[j][0], db[j][1], i, j) for i, j in al if da[i] and db[j]]
    stats = {'tokens_a': len(ka), 'tokens_b': len(kb), 'aligned': len(al), 'days_a': sum(1 for d in da if d), 'days_b': sum(1 for d in db if d), 'day_pairs': len(rows)}
    return rows, stats

def compare(path_a, path_b):
    A, B = read(path_a), read(path_b); rows, stats = compare_read(A, B)
    return rows, stats, (A[0], B[0])

def kind(row):
    """'same', 'plus1', 'minus1' or 'other' for a pair of aligned days (by the day of a common year, so that a month's end is no wall)"""
    d = doy(row[3], row[4]) - doy(row[0], row[1])
    return 'same' if d == 0 else 'plus1' if d == 1 else 'minus1' if d == -1 else 'other'
