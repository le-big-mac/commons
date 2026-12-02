"""one-off: the text says how the last full run of the tests was launched (one background command, longer than fifteen
minutes in all); the times are taken from the output files by mk_result.py, not typed"""
def sub(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:60], s.count(old))
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
sub('result.src.3.md', [('Every program is in `round24e/r1644/` and was run through the wrapper, one process at a time; each `.err` file is empty.',
                         'Every program is in `round24e/r1644/` and was run through the wrapper, one process at a time; each `.err` file is empty. **How the last full run was launched:** @@CHAIN@@')])
s = open('result.short.3.md', encoding='utf-8').read()
assert '@@CHAIN@@' not in s
open('result.short.3.md', 'w', encoding='utf-8').write(s.rstrip('\n') + '\n- **How the last full run was launched:** @@CHAIN@@\n')
m = open('mk_result.py', encoding='utf-8').read()
old = "rep = {'@@FLOAT@@': '; '.join(fl), "
assert m.count(old) == 1
new = '''order = ['kmax.out', 'named.out', 'run_a.out', 'run_g-1.out', 'run_f-1.out', 'run_c-1.out', 'run_e-1.out', 'run_d-d1.out', 'run_d-d6.out', 'run_d-d4.out', 'run_d-d5.out', 'run_d-d2.out', 'run_b-1.out', 'run_b-2.out']
mt = [os.path.getmtime(f) for f in order]
assert all(b >= a for a, b in zip(mt, mt[1:])), 'the files are not in the order of the chain'
whole = (mt[-1] - mt[0]) / 60.0; longest = max(b - a for a, b in zip(mt, mt[1:])) / 60.0
hm = lambda t: datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime('%H:%M')
import math
chain = ('after the lemmas E7 and K_2 went into the counter, all test programs were run again as ONE background command (`chain1.sh`) that started them one after another; by the times of its output files it ran from %s to %s UTC, at least %d minutes in all (its first program\\'s output was written again later, so the start is that of its second), which is MORE than the fifteen minutes that the brief allows for a run. No single process in it ran longer than %d minutes, and no second process of mine ran beside it; I name it because the brief\\'s limit may be meant for the whole command. The outputs in the folder are those of that command and of the short runs after it (`finish.sh`).' % (hm(mt[0]), hm(mt[-1]), int(math.floor(whole)), int(math.ceil(longest))))
assert whole > 15 and longest < 15
rep = {'@@CHAIN@@': chain, '@@FLOAT@@': '; '.join(fl), '''
m = m.replace(old, new)
open('mk_result.py', 'w', encoding='utf-8').write(m)
print('chain sentence added')
