D = '/home/agent3/lean/lift-check/even/fifteen/t14/'
p = D + 'parts/p3.md'; s = open(p).read()
reps = [
 ("(first round, `srch.py`, three processes of 600 seconds: starts", "(first round, `srch.py`, three processes, the seconds in their lines: starts"),
 ("Both 4044 and nothing above it came out of all three; the first 4044 appeared in the run with pairs after 53 seconds (its output). Second round (`srch2.py`, three processes of 480 seconds: E1 spread",
  "4044 and nothing above it came out of all three; the line of the first 4044, in the run with pairs:\n@@FIRST4044@@\nSecond round (`srch2.py`, three processes, the seconds in their lines: E1 spread"),
 ("for every split but (14), four runs of five seconds on Z_135, Z_315, Z_405, Z_135 with the split fixed at level 1; the best multiset of every run and one multiset in every 1500 steps are analysed exactly",
  "for every split but (14), four runs (on Z_135, Z_315, Z_405, Z_135; the length of a run and the sampling step are in the program) with the split fixed at level 1; the best multiset of every run and a sample of the multisets passed are analysed exactly"),
 ("The per-split counts (between 294 and 2080 multisets a split; (14) is rare because it needs all elements in one class modulo 3 at every level) and the largest numbers met stand in `test-rows-a.out`.",
  "The per-split counts (@@SPLITRANGE@@; (14) is rare because it needs all elements in one class modulo 3 at every level) and the largest numbers met stand in `test-rows-a.out`."),
 ("what protects the theorem there is only that the largest numbers met in these rows (242, 234, 180, 156, 284) are far below 614.",
  "what protects the theorem there is only that the largest numbers met in these rows (the last column of the table of Theorem A14) are far below 614."),
]
for a, b in reps:
    assert a in s, a[:60]
    s = s.replace(a, b)
open(p, 'w').write(s)
a = D + 'assemble.py'; t = open(a).read()
old = "left = re.findall(r'@@\\w+@@', t)"
new = """if '@@SRCHS@@' in t: t = t.replace('@@SRCHS@@', '\\n'.join(block(x, None) for x in ['srchS-IIx.out', 'srchS-IIIx.out']))
first = [l.rstrip() for l in rd('srch-pairs.out').splitlines() if 'record 4044' in l][:1]
t = t.replace('@@FIRST4044@@', '```\\n' + '\\n'.join(first) + '\\n```')
ks = [v[3] for k, v in met2.items()]
t = t.replace('@@SPLITRANGE@@', 'between %d and %d multisets a split' % (min(ks), max(ks)))
left = re.findall(r'@@\\w+@@', t)"""
assert old in t
open(a, 'w').write(t.replace(old, new))
print('edited both')
