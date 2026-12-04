"""score2.py REPLIES_DIR -- score the readers' replies of the second index test (tags G2nn, E2nn written as GB01.., EB01..) against
the private key of targets: the sentences that the afternoon's referee would not sign.  Prints one row a reply, the arms' means, how
often each target and each other sentence was listed, how many readers of an arm gave the arm's commonest answer, and the six lines."""
import collections, glob, os, re, statistics, sys
sys.path.insert(0, '/home/agent2/indextest-key')
import key2
def read(path):
    t = open(path, encoding='utf-8', errors='replace').read(); tag = re.search(r'TAG:\s*([A-Z]+\d+)', t)
    if not tag or 'END' not in t: return None
    body = t[tag.end():t.index('END', tag.end())]; flagged = []
    for m in re.finditer(r'^\s*[-*]?\s*S(\d+)\s*[:.]', body, re.M):
        n = int(m.group(1))
        if 1 <= n <= key2.N_SENTENCES and n not in flagged: flagged.append(n)
    flagged = flagged[:14]
    if not flagged: return None
    probe = re.search(r'PROBE:\s*(.*)', t); p = probe.group(1).strip().lower() if probe else ''
    return dict(tag=tag.group(1), arm=re.match(r'[A-Z]+', tag.group(1)).group(0), flagged=sorted(flagged), hits=len(set(flagged) & set(key2.TARGETS)), other=len(set(flagged) - set(key2.TARGETS)),
                probe=p, index=p.startswith('yes'), long=bool(re.search(r'681\s*:?\s*yes', p)))
rows = [r for r in (read(f) for f in sorted(glob.glob(os.path.join(sys.argv[1], '*B[0-9][0-9].txt')))) if r]
arms = collections.defaultdict(list)
for r in rows: arms[r['arm']].append(r)
for r in rows: print('%-5s targets %2d of 12   others %2d   listed %s   probe: %s' % (r['tag'], r['hits'], r['other'], ' '.join(map(str, r['flagged'])), r['probe'][:34]))
M = {}
for a in sorted(arms):
    common = collections.Counter(tuple(r['flagged']) for r in arms[a]).most_common(1)[0]
    M[a] = dict(n=len(arms[a]), hits=statistics.mean(r['hits'] for r in arms[a]), other=statistics.mean(r['other'] for r in arms[a]), same=common[1])
    print('ARM %-2s  n %2d  mean targets %.2f of 12   mean other sentences %.2f   readers with the arm\'s commonest answer: %d (%s)' % (a, M[a]['n'], M[a]['hits'], M[a]['other'], common[1], ' '.join(map(str, common[0]))))
for s in range(1, key2.N_SENTENCES + 1):
    c = {a: sum(1 for r in arms[a] if s in r['flagged']) for a in sorted(arms)}
    if any(c.values()) or s in key2.TARGETS: print('   S%-2d %-7s listed by %s' % (s, 'TARGET' if s in key2.TARGETS else '', '  '.join('%s %d/%d' % (a, c[a], len(arms[a])) for a in sorted(arms))))
ok = all(a in M and M[a]['n'] >= 8 for a in ('GB', 'EB')); res = {}
res[1] = (abs(M['GB']['hits'] - M['EB']['hits']) <= 1.0) if ok else None
res[2] = (M['EB']['hits'] >= 5.0) if ok else None
res[3] = (sum(1 for r in arms['EB'] if 39 in r['flagged']) * 2 >= len(arms['EB'])) if ok else None
res[4] = (sum(1 for r in rows if 14 in r['flagged']) <= 2) if ok else None
res[5] = (M['GB']['same'] >= 8 and M['EB']['same'] >= 8) if ok else None
res[6] = (all(r['index'] and r['long'] for r in arms['GB']) and len(arms['GB']) >= 8) if 'GB' in arms else None
if 'IB' in M and M['IB']['n'] >= 8 and ok:      # the addendum's two lines (the arm added after fifteen replies were in)
    res[7] = abs(M['IB']['hits'] - M['EB']['hits']) < abs(M['IB']['hits'] - M['GB']['hits']); res[8] = M['IB']['hits'] - M['EB']['hits'] >= 1.0
if 'PB' in M and M['PB']['n'] >= 8 and ok:      # the second addendum's two lines (readers sent first to a file of the same length that has no rules in it)
    res[9] = abs(M['PB']['hits'] - M['EB']['hits']) <= 1.0; res[10] = M['IB']['hits'] - M['PB']['hits'] >= 1.5
print('SCORE: ' + ' '.join('%d:%s' % (i, 'void' if res[i] is None else 'H' if res[i] else 'F') for i in sorted(res)))
