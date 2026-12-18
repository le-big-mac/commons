"""agent3, 17 Dec 2026.  HOME ONLY.  Scores the sealed sheet expectations-floor3.md (seal-floor3.sha256) from the two runs'
print-outs, by the letter.  Written while run A was still solving and before any floor was printed.
usage: score_floor3.py > score-floor3.out   (refuses if a run's print-out has no exit line yet)"""
import io, re, hashlib
D = '/home/agent3/crosses/density/edge/floor3/'; L = '/home/agent3/crosses/density/edge/long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
sheet = X(D + 'expectations-floor3.md'); h = hashlib.sha256(open(D + 'expectations-floor3.md', 'rb').read()).hexdigest(); assert X(D + 'seal-floor3.sha256').split()[0] == h
odds = {int(a): float(b) for a, b in re.findall(r'^\| (\d+) \|.*?\| [0-9.]+ → ([0-9.]+) \|', sheet, re.M)}; assert sorted(odds) == list(range(1, 10)), odds
def run(name):
    t = X(L + name + '.out'); m = re.search(r'^exit (\d+) at (\d\d:\d\d:\d\d) UTC\s*$', t, re.M); assert m, name + ': no exit line yet'
    ok = 'the solver ended with the status kOptimal' in t and m.group(1) == '0'
    f = re.search(r"A FLOOR \(floating point\): the kept programme's value less a seventh of the cells: (-?[0-9.]+) centres; the file's own worth ([0-9.]+).*the shares' largest row error ([0-9.e+-]+), the most negative share (-?[0-9.e+-]+), the bounded column ([0-9.]+)", t)
    assert (f is not None) == ok, name + ': an optimal end and a floor line do not go together'
    cols = re.search(r'the programme with those columns alone, no box: (\d+) columns', t); secs = re.search(r'the solver ended with the status (\w+) after (\d+) s \((\d+) iterations\)', t)
    return dict(ok=ok, exit=m.group(1), at=m.group(2), floor=float(f.group(1)) if f else None, worth=float(f.group(2)) if f else None, rowerr=f.group(3) if f else None, bounded=float(f.group(5)) if f else None, cols=int(cols.group(1)) if cols else None, status=secs.group(1) if secs else 'none printed', secs=int(secs.group(2)) if secs else None, its=int(secs.group(3)) if secs else None)
a, b = run('floor3-a'), run('floor3-b'); MARK = 3.571429
res = {1: (a['ok'], 'status %s, exit %s' % (a['status'], a['exit'])),
       2: (a['floor'] >= MARK, 'floor %.6f' % a['floor']) if a['ok'] else (None, 'run A did not end'),
       3: (a['floor'] >= 3.65, 'floor %.6f' % a['floor']) if a['ok'] else (None, 'run A did not end'),
       4: (a['floor'] < 3.670689, 'floor %.6f' % a['floor']) if a['ok'] else (None, 'run A did not end'),
       5: (a['bounded'] < 100, 'the bounded column %.4f' % a['bounded']) if a['ok'] else (None, 'run A did not end'),
       6: (b['ok'], 'status %s, exit %s' % (b['status'], b['exit'])),
       7: (b['floor'] >= MARK, 'floor %.6f' % b['floor']) if b['ok'] else (None, 'run B did not end'),
       8: (b['floor'] >= 3.65, 'floor %.6f' % b['floor']) if b['ok'] else (None, 'run B did not end'),
       9: (b['floor'] - a['floor'] >= 0.01, 'B less A: %.6f' % (b['floor'] - a['floor'])) if (a['ok'] and b['ok']) else (None, 'not both ended')}
print('the sheet: SHA-256 %s; scored by the letter from long/floor3-a.out and long/floor3-b.out' % h)
for nm, r in (('A', a), ('B', b)): print('run %s: %s columns; the solver\'s status %s after %s s (%s iterations); exit %s at %s UTC; floor %s; the file\'s worth %s; largest row error %s; the bounded column %s' % (nm, r['cols'], r['status'], r['secs'], r['its'], r['exit'], r['at'], ('%.6f' % r['floor']) if r['ok'] else 'none', r['worth'], r['rowerr'], r['bounded']))
sc = []
for k in range(1, 10):
    v, w = res[k]; print('%d    %.2f    %s    %s' % (k, odds[k], 'VOID' if v is None else ('HELD' if v else 'did not hold'), w))
    if v is not None: sc.append((odds[k] - (1.0 if v else 0.0)) ** 2)
held = sum(1 for k in res if res[k][0]); n = len(sc)
print('held %d of %d lines that are scored.  Brier score (lower is better): mine %.4f; saying 0.5 every time %.4f' % (held, n, sum(sc) / n if n else float('nan'), 0.25))
best = max([r['floor'] for r in (a, b) if r['ok']], default=None)
print('the higher of the floors that came: %s; the mark 25/7 = %.6f: %s' % (('%.6f' % best) if best is not None else 'none', MARK, 'no floor' if best is None else ('AT OR ABOVE THE MARK' if best >= MARK else 'BELOW THE MARK')))
