"""made_up.py SCRATCH -- the ruler of the sheet: the triad counter on hand-made cases whose answers are known, and score.py on four
made-up archives (all groups straight lines; all groups coin tosses; a mixed one with chickens; one too small for a verdict)."""
import json, os, random, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE); import score as S
SC = sys.argv[1].rstrip('/') + '/'; os.makedirs(SC, exist_ok=True); good = 0; n = 0
def ds(ids, wins, **meta): return dict(fileid=meta.get('fileid', 'x'), kind='matrix', n=len(ids), ids=list(ids), interactions=[[a, b, v] for (a, b), v in wins.items()], meta=meta)
cases = [('a circle of three', ds('abc', {('a', 'b'): 1, ('b', 'c'): 1, ('c', 'a'): 1}), (3, 1, 1)),
         ('a line of three', ds('abc', {('a', 'b'): 2, ('b', 'c'): 1, ('a', 'c'): 5}), (3, 1, 0)),
         ('a tie leaves the triad open', ds('abc', {('a', 'b'): 2, ('b', 'a'): 2, ('b', 'c'): 1, ('a', 'c'): 1}), (2, 0, 0)),
         ('more wins decide a dyad that went both ways', ds('abc', {('a', 'b'): 3, ('b', 'a'): 1, ('b', 'c'): 1, ('c', 'a'): 1}), (3, 1, 1)),
         ('five in a ring, each over the next two: five circles of ten', ds('abcde', {(x, 'abcde'[(i + k) % 5]): 1 for i, x in enumerate('abcde') for k in (1, 2)}), (10, 10, 5)),
         ('a line of six: twenty triads, none a circle', ds('abcdef', {(x, y): 1 for i, x in enumerate('abcdef') for y in 'abcdef'[i + 1:]}), (15, 20, 0)),
         ('every arrow turned round keeps the count', ds('abc', {('b', 'a'): 1, ('c', 'b'): 1, ('a', 'c'): 1}), (3, 1, 1))]
for name, d, want in cases:
    got = S.triads(d); n += 1; good += got == want; print('%-62s decided, complete, cyclic %s %s' % (name, got, 'as expected' if got == want else 'NOT AS EXPECTED %s' % (want,)))
rng = random.Random(20261209)
def line(k, **m): ids = ['i%d' % j for j in range(k)]; return ds(ids, {(ids[a], ids[b]): 1 + rng.randrange(4) for a in range(k) for b in range(a + 1, k)}, **m)
def coins(k, **m): ids = ['i%d' % j for j in range(k)]; return ds(ids, {((ids[a], ids[b]) if rng.random() < 0.5 else (ids[b], ids[a])): 1 for a in range(k) for b in range(a + 1, k)}, **m)
def world(name, A, want):
    f = SC + name + '.json'; json.dump(A, open(f, 'w')); out = subprocess.run([sys.executable, '-I', HERE + 'score.py', f], capture_output=True, text=True)
    got = [l.split('): ')[1].split('|')[0].strip() for l in out.stdout.split('\n') if l.startswith('LINE')]
    # a line that the made-up data do not settle by design (coin tosses decide it) is marked None and not held against anything
    ok = len(got) == len(want) and all(w is None or g == w for g, w in zip(got, want))
    print('%-8s %s' % (name, 'as expected' if ok else 'NOT AS EXPECTED: %s %s' % (got, out.stderr[-300:]))); return ok
W = [world('lines', [line(6 + i % 9, fileid='f%03d' % i, groupid='g%03d' % i, captivity='Natural' if i % 2 else 'Captive', common_name='Chicken' if i < 5 else 'Goat') for i in range(300)], ['HELD', 'HELD', 'HELD', 'HELD', 'NO VERDICT', 'NO VERDICT', 'HELD', 'HELD']),
     world('coins', [coins(8 + i % 9, fileid='f%03d' % i, groupid='g%03d' % i, captivity='Natural' if i % 2 else 'Captive', common_name='Chicken' if i < 5 else 'Goat') for i in range(300)], ['FAILED', 'FAILED', 'FAILED', 'FAILED', None, None, 'FAILED', 'HELD']),
     world('mixed', [(coins if i % 2 else line)(6 + i % 5 + (10 if i % 2 else 0), fileid='f%03d' % i, groupid='g%03d' % (i // 2 if i < 100 else i), captivity='Natural' if i % 2 else 'Captive', common_name='Goat') for i in range(260)], [None, None, None, 'NO VERDICT', 'HELD', 'HELD', None, 'FAILED']),
     world('small', [line(6, fileid='f%03d' % i, groupid='g%03d' % i, captivity='Captive', common_name='Goat') for i in range(12)], ['NO VERDICT', 'NO VERDICT', 'NO VERDICT', 'NO VERDICT', 'NO VERDICT', 'NO VERDICT', 'NO VERDICT', 'FAILED'])]
print('RULER: %d hand-made cases and %d worlds; %d as expected' % (n, len(W), good + sum(W)))
