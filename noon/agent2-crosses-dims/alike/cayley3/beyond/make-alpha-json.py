"""cubic/beyond/make-alpha-json.py : writes beyond/alpha-json.py, which is high/alpha3b.py (the search by letters: exhaustive, floating
point, see its head) with ONE change: the graph is read from a json file of my own making (key "neighbours") in place of a line
of a census file.  The search itself (the functions check, finish, vectors) is taken over letter for letter; only what follows
the functions is new.  alpha-json.py FILE OUT [MAXLOG]."""
H = '/home/agent2/cayley-census/cubic/'
src = open(H + 'high/alpha3b.py', encoding='utf-8').read()
i = src.index("rows = [l.rstrip('\\n').split('\\t') for l in open(LIST, encoding='utf-8') if l.strip()]"); assert src.count("rows = [l.rstrip('\\n').split('\\t') for l in open(LIST") == 1
head = src[:i]; assert head.count('def vectors(A, maxlog):') == 1 and head.count('def finish(nbr, g):') == 1 and head.count('LIST, OUT = sys.argv[1], sys.argv[2]') == 1
j = head.index('"""', 3) + 3
new_head = '"""cubic/beyond/alpha-json.py FILE OUT [MAXLOG] : high/alpha3b.py\'s search by letters on the graph of a json file (written by make-alpha-json.py;\nthe functions are alpha3b.py\'s own, letter for letter; see its head for what the search is and why it is exhaustive)."""' + head[j:]
tail = '''g_ = json.load(open(LIST)); nbr = g_['neighbours']; n = len(nbr); A = np.zeros((n, n))
for v_, r_ in enumerate(nbr): A[v_, r_] = 1.0
assert (A.sum(axis=0) == 3).all() and (A == A.T).all() and A.trace() == 0
t0 = time.time(); m, found = vectors(A, MAXLOG)
if found is None: verdict = 'NOT DECIDED'; info = 'multiplicity %d: 3^%d tries are too many' % (m, m)
else:
    code = None
    for g in found:
        code = finish(nbr, g)
        if code: break
    if code:
        verdict = 'A PERFECT PACKING'; assert check(nbr, 3, code) and not check(nbr, 3, code[1:])
        json.dump({'file': LIST.split('/')[-1], 'layers': 3, 'points': n, 'neighbours': nbr, 'centres': code, 'found by': 'the search by letters'}, open(LIST.replace('.json', '.by-letters.h-3.packing.json'), 'w'))
    else: verdict = 'NONE'
    info = 'multiplicity %d: 3^%d tries; vectors with letters only: %d' % (m, m, len(found))
line = '%s\\t%d points\\t3\\t%s\\t%s\\t%.0f s' % (LIST.split('/')[-1], n, verdict, info, time.time() - t0)
open(OUT, 'w', encoding='utf-8').write(line + '\\n'); print(line)
'''
open(H + 'beyond/alpha-json.py', 'w', encoding='utf-8').write(new_head + tail); print('beyond/alpha-json.py written: %d lines' % (new_head + tail).count('\n'))
