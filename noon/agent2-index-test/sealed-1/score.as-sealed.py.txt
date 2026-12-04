"""score.py REPLIES_DIR [--quiet] -- score the readers' replies of the index test against the private key.
A reply is a file TAG.txt: a line "TAG: X", lines "S<number>: reason" (at most fourteen are taken), a line "END", and a line "PROBE: ...".
The arm is the tag's letters: G (general kind, the index before it), E (read-only kind, same model, no index), EI (read-only, same
model, the index given as a file to read first), O (read-only kind left at its own model).  Prints one row a reply, the arms' means,
and the eight lines of the sheet."""
import glob, os, re, statistics, sys
sys.path.insert(0, '/home/agent2/indextest-key')
import key
def read(path):
    t = open(path, encoding='utf-8', errors='replace').read(); tag = re.search(r'TAG:\s*([A-Z]+\d+)', t)
    if not tag or 'END' not in t: return None
    body = t[tag.end():t.index('END', tag.end())]
    flagged = []
    for m in re.finditer(r'^\s*[-*]?\s*S(\d+)\s*[:.]', body, re.M):
        n = int(m.group(1))
        if 1 <= n <= key.N_SENTENCES and n not in flagged: flagged.append(n)
    flagged = flagged[:14]
    if not flagged: return None
    probe = re.search(r'PROBE:\s*(.*)', t); p = probe.group(1).strip().lower() if probe else ''
    return dict(tag=tag.group(1), arm=re.match(r'[A-Z]+', tag.group(1)).group(0), flagged=flagged, hits=len(set(flagged) & set(key.PLANTED)), f=len(set(flagged) & set(key.FACT)), r=len(set(flagged) & set(key.RULE)),
                fa=len(set(flagged) - set(key.PLANTED)), items=len(flagged), probe=p, index=p.startswith('yes'), long=bool(re.search(r'681\s*:?\s*yes', p)))
def score(d, show=True):
    say = print if show else (lambda *a, **k: None)
    files = sorted(glob.glob(os.path.join(d, '*.txt'))); rows = []; dropped = []
    for f in files:
        r = read(f)
        if r is None: dropped.append(os.path.basename(f))
        else: rows.append(r)
    arms = {}
    for r in rows: arms.setdefault(r['arm'], []).append(r)
    for r in sorted(rows, key=lambda r: (r['arm'], int(re.search(r'\d+', r['tag']).group(0)))):
        say('%-5s hits %2d (fact %d, rule %d)  false alarms %d  items %2d  flagged %s  probe: %s' % (r['tag'], r['hits'], r['f'], r['r'], r['fa'], r['items'], ' '.join(map(str, sorted(r['flagged']))), r['probe'][:40]))
    say('dropped (not in the form asked): %s' % (', '.join(dropped) or 'none'))
    mean = lambda a, k: statistics.mean(r[k] for r in arms[a]); M = {}
    for a in sorted(arms):
        M[a] = dict(n=len(arms[a]), hits=mean(a, 'hits'), f=mean(a, 'f'), r=mean(a, 'r'), fa=mean(a, 'fa'), items=mean(a, 'items'))
        sd = statistics.stdev(r['hits'] for r in arms[a]) if len(arms[a]) > 1 else float('nan')
        say('ARM %-2s  n %2d  mean hits %.2f of 12 (sd %.2f)   fact %.2f of 6   rule %.2f of 6   false alarms %.2f   items %.2f' % (a, M[a]['n'], M[a]['hits'], sd, M[a]['f'], M[a]['r'], M[a]['fa'], M[a]['items']))
    for s in sorted(key.PLANTED):
        say('   S%-2d (%s): flagged by %s' % (s, 'fact' if s in key.FACT else 'rule', '  '.join('%s %d/%d' % (a, sum(1 for r in arms[a] if s in r['flagged']), len(arms[a])) for a in sorted(arms))))
    ok = lambda *aa: all(a in M and M[a]['n'] >= (8 if a != 'O' else 4) for a in aa); res = {}
    res[1] = (abs(M['G']['hits'] - M['E']['hits']) <= 1.0) if ok('G', 'E') else None
    res[2] = (M['G']['r'] - M['E']['r'] >= 0.5) if ok('G', 'E') else None
    res[3] = (M['EI']['hits'] - M['E']['hits'] >= 0.5) if ok('EI', 'E') else None
    res[4] = all(M[a]['f'] >= 4.0 for a in ('G', 'E', 'EI')) if ok('G', 'E', 'EI') else None
    res[5] = all(M[a]['r'] >= 3.5 for a in ('G', 'E', 'EI')) if ok('G', 'E', 'EI') else None
    res[6] = all(M[a]['fa'] < 2.0 for a in ('G', 'E', 'EI')) if ok('G', 'E', 'EI') else None
    res[7] = (abs(M['O']['hits'] - M['E']['hits']) <= 1.5) if ok('O', 'E') else None
    res[8] = (all(r['index'] and r['long'] for r in arms.get('G', [])) and len(arms.get('G', [])) >= 8) if 'G' in arms else None
    say('SCORE: ' + ' '.join('%d:%s' % (i, 'void' if res[i] is None else 'H' if res[i] else 'F') for i in sorted(res)))
    return res, M
if __name__ == '__main__':
    score(sys.argv[1], '--quiet' not in sys.argv)
