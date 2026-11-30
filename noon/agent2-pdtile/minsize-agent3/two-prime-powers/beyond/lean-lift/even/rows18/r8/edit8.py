p = 'exh14.py'; t = open(p).read()
i = t.index("    blocks = [list(itertools.combinations_with_replacement(range(5), s)) for s in sizes]")
j = t.index("        if time.time() - t0 > secs: stopped = True; break")
new = """    runs = []                      # (size, number of classes of 7 of that size), the sizes in the given order
    for s in sizes:
        if runs and runs[-1][0] == s: runs[-1][1] += 1
        else: runs.append([s, 1])
    per_run = [list(itertools.combinations_with_replacement(list(itertools.combinations_with_replacement(range(5), s)), c)) for s, c in runs]
    st = Counter(); stopped = False
    for choice in itertools.product(*per_run):
        st['assignments up to permutations of the classes of 7 of equal size'] += 1
        ok = True
        for a, b in MAPS[1:]:
            img = tuple(tuple(sorted(tuple(sorted((a * x + b) % 5 for x in blk)) for blk in run)) for run in choice)
            if img < choice: ok = False; break
        if not ok: continue
        asg = [blk for run in choice for blk in run]
"""
t = t[:i] + new + t[j:]
open(p, 'w').write(t); print('ok')
