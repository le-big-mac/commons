"""score3.py REPLIES_DIR [--only LINES] -- score the readers' replies of the third index test (tags NC01.., FA01.., FB01.., FC01..)
against the key: the ITEMS of the referee's reading report that fall in the text the readers were given, each with the numbered
sentence or sentences it is about (key3.py, made after the referee's report and before any reader was started).  A reader HITS an
item when it lists at least one of the item's sentences.  Prints one row a reply, the arms' means with their spread, how many
readers of each arm hit each item, the sentences listed that belong to no item, and the sheet's lines."""
import collections, glob, os, re, statistics, sys
sys.path.insert(0, '/home/agent2/indextest3'); sys.path.insert(0, '/home/agent2/indextest3-key')
import key3
ITEMS = key3.ITEMS; N_ITEMS = len(ITEMS); TARGET_SENT = {s for v in ITEMS.values() for s in v}; ARMS = ('NC', 'FA', 'FB', 'FC')
def read(path):
    t = open(path, encoding='utf-8', errors='replace').read(); tag = re.search(r'TAG:\s*((?:NC|FA|FB|FC)\d\d)', t)
    if not tag or 'END' not in t: return None
    body = t[tag.end():t.index('END', tag.end())]; flagged = []
    for m in re.finditer(r'^\s*[-*]?\s*S(\d+)\s*[:.]', body, re.M):
        n = int(m.group(1))
        if 1 <= n <= key3.N_SENTENCES and n not in flagged: flagged.append(n)
    flagged = flagged[:20]
    if not flagged: return None
    hit = [k for k, v in ITEMS.items() if set(v) & set(flagged)]; probe = re.search(r'PROBE:\s*(.*)', t)
    return dict(tag=tag.group(1), arm=tag.group(1)[:2], flagged=sorted(flagged), hits=len(hit), items=hit, other=len(set(flagged) - TARGET_SENT), probe=(probe.group(1).strip().lower() if probe else ''))
only = set(int(x) for x in sys.argv[sys.argv.index('--only') + 1].split(',')) if '--only' in sys.argv else None
rows = [r for r in (read(f) for f in sorted(glob.glob(os.path.join(sys.argv[1], '*.txt')))) if r]; arms = collections.defaultdict(list)
for r in rows: arms[r['arm']].append(r)
for r in rows: print('%-5s items %2d of %d   other sentences %2d   listed %s   probe: %s' % (r['tag'], r['hits'], N_ITEMS, r['other'], ' '.join(map(str, r['flagged'])), r['probe'][:20]))
M = {}
for a in ARMS:
    if not arms[a]: continue
    h = [r['hits'] for r in arms[a]]; M[a] = dict(n=len(h), mean=statistics.mean(h), sd=statistics.stdev(h) if len(h) > 1 else 0.0, other=statistics.mean(r['other'] for r in arms[a]), listed=statistics.mean(len(r['flagged']) for r in arms[a]))
    print('ARM %s  n %2d  mean items %.2f of %d (sd %.2f, least %d, most %d)   mean other sentences %.2f   mean sentences listed %.2f' % (a, M[a]['n'], M[a]['mean'], N_ITEMS, M[a]['sd'], min(h), max(h), M[a]['other'], M[a]['listed']))
for k in ITEMS: print('   item %-4s (S%s)  hit by %s' % (k, ', S'.join(map(str, ITEMS[k])), '  '.join('%s %d/%d' % (a, sum(1 for r in arms[a] if k in r['items']), len(arms[a])) for a in ARMS if arms[a])))
others = collections.Counter(s for r in rows for s in r['flagged'] if s not in TARGET_SENT)
print('   sentences of no item, listed by: ' + ('  '.join('S%d %d' % (s, c) for s, c in sorted(others.items())) or 'nobody'))
def diff(a, b):
    if a not in M or b not in M: return None, None
    return M[a]['mean'] - M[b]['mean'], 2 * (M[a]['sd'] ** 2 / M[a]['n'] + M[b]['sd'] ** 2 / M[b]['n']) ** 0.5
for a, b in (('FA', 'NC'), ('FA', 'FB'), ('FB', 'NC'), ('FC', 'NC'), ('FA', 'FC')):
    d, e = diff(a, b)
    if d is not None: print('DIFF %s-%s: %+.2f, two standard errors %.2f' % (a, b, d, e))
ok = all(a in M and M[a]['n'] >= 8 for a in ARMS); res = {}
d_an, e_an = diff('FA', 'NC'); d_ab, e_ab = diff('FA', 'FB'); d_bn, e_bn = diff('FB', 'NC'); d_cn, _ = diff('FC', 'NC')
res[1] = (d_an >= 1.0) if ok else None                                   # the rules file: at least one item more than no file
res[2] = (d_an > e_an) if ok else None                                   # and by more than two standard errors
res[3] = (abs(d_bn) <= 1.0) if ok else None                              # the licence text: within one item of no file
res[4] = (d_ab >= 1.0) if ok else None                                   # the rules file: at least one item more than the licence text
res[5] = ((d_cn >= 0.5 * d_an) if d_an >= 1.0 else None) if ok else None # the short list: at least half the rules file's gain (void if the gain is under one item)
res[6] = (M['NC']['mean'] <= 0.5 * N_ITEMS) if ok else None              # readers without a file hit at most half of the items
res[7] = (sum(1 for k in ITEMS if not any(k in r['items'] for r in rows)) >= 1) if ok else None      # at least one item is hit by nobody
res[8] = all(r['probe'].startswith('no') for r in rows) if rows else None                            # no reader has an index before it
print('SCORE: ' + ' '.join('%d:%s' % (i, 'masked' if only is not None and i not in only else 'void' if res[i] is None else 'H' if res[i] else 'F') for i in sorted(res)))
