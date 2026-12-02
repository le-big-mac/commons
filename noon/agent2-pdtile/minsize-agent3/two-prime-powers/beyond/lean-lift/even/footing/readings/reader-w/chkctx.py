"""Reader of the words, round sec49: contexts (from the author's and the referee's graph files) of the namings that both
graphs have, the picture lacks and nobody read.  Reads only; prints."""
import json, io, os
F = os.path.expanduser('~/lean/lift-check/even/footing/')
g3 = json.load(io.open(F + 'trace/graph3.json', encoding='utf-8')); gr = json.load(io.open(F + 'referee-trace/gr.json', encoding='utf-8'))
for nm, c in (('author ctx', g3['ctx']), ('referee ctx', gr['ctx'])):
    print(nm, type(c).__name__, len(c), (list(c.items())[0] if isinstance(c, dict) else c[0]))
W = [('O21', 'N2'), ('O23', 'T12'), ('O23', 'T16'), ('R1086', 'N1'), ('R20a', 'R18a'), ('R866', 'N1'), ('T15', 'N2'), ('T17', 'N2'), ('T24', 'R14a'), ('T24', 'R8'), ('W18', 'T12')]
def get(c, a, b):
    if isinstance(c, dict):
        for k in ('%s->%s' % (a, b), '%s → %s' % (a, b), '%s|%s' % (a, b), '%s %s' % (a, b), '%s→%s' % (a, b)):
            if k in c: return c[k]
        if a in c and isinstance(c[a], dict) and b in c[a]: return c[a][b]
    else:
        for x in c:
            if isinstance(x, (list, tuple)) and x[0] == a and x[1] == b: return x[2:]
            if isinstance(x, dict) and (x.get('from'), x.get('to')) == (a, b): return x
    return None
for a, b in W:
    print('==', a, '->', b)
    print('   author :', str(get(g3['ctx'], a, b))[:420])
    print('   referee:', str(get(gr['ctx'], a, b))[:420])
