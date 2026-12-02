"""a table of the runs from the output files (every number is read from a file, none typed; the version of the program is told by the seed
in the file name: I ran seeds 1, 11, 21, 31 with the first version, 5, 12 to 16, 22, 41, 42 with the second, 3 and 61 to 76 with the third,
4 and 80 on with the fourth).  One line for each family; the lines of the single runs are in the files."""
import glob, re, os
def version(fn):
    m = re.search(r'-(\d+)\.out$', fn); seed = int(m.group(1)) if m else 5
    if seed in (1, 11, 21, 31): return 1
    if seed in (5, 12, 13, 14, 15, 16, 22, 41, 42): return 2
    if seed == 3 or 61 <= seed <= 76: return 3
    if seed >= 100: return 5
    return 4
fam = {}; tot = {}; ypairs = 0; unfinished = []
for fn in sorted(glob.glob('*.out')):
    if fn.startswith('recount') or fn.startswith('three22'): continue
    s = open(fn).read()
    if 'no assertion failed' not in s: unfinished.append(fn); continue
    def g(pat):
        m = re.search(pat, s); return int(m.group(1)) if m else 0
    if fn.startswith('o15'):
        print('o15 (Fact O15, fifteen elements; %s): multisets %d; with a bad signing %d' % (fn, g(r'multisets: (\d+);'), g(r'with a bad signing: (\d+)'))); continue
    mode = re.search(r'MODE (\w+) seed', s).group(1); v = version(fn)
    nums = [g(r'  multisets: (\d+)'), g(r"multisets with N' not empty: (\d+)"), g(r'S3II: signings with at least two minimal divisors: (\d+)'),
            g(r'the largest \|Exc\|: (\d+)'), g(r'largest number of minimal divisors of a signing: (\d+)')]
    ypairs += g(r'\(Y\): pairs of divisors tested: (\d+)') + g(r'\(Y2\): pairs of divisors tested: (\d+)')
    f = fam.setdefault(mode, {'files': [], 'n': [0, 0, 0], 'mx': 0, 'mm': 0})
    f['files'].append('%s (v%d)' % (fn[:-4], v))
    for i in range(3): f['n'][i] += nums[i]
    f['mx'] = max(f['mx'], nums[3]); f['mm'] = max(f['mm'], nums[4])
    t = tot.setdefault(v, [0, 0, 0, 0]); t[0] += 1
    for i in range(3): t[i + 1] += nums[i]
for mode in sorted(fam):
    f = fam[mode]
    print("%s: %s: multisets %d; with N' not empty %d; signings with at least two minimal divisors %d; largest |Exc| %d; largest number of minimal divisors %d" % (
        mode, ', '.join(f['files']), f['n'][0], f['n'][1], f['n'][2], f['mx'], f['mm']))
for v in sorted(tot): print("version %d, all its runs: %d runs; multisets %d; with N' not empty %d; signings with at least two minimal divisors %d" % (v, tot[v][0], tot[v][1], tot[v][2], tot[v][3]))
print('(Y), (Y2): pairs of divisors tested, all runs (a pair is counted for every multiset): %d' % ypairs)
errs = [fn for fn in glob.glob('*.err') if os.path.getsize(fn) > 0]
print('every run ended with "no assertion failed": %s; error files that are not empty: %s' % ('yes' if not unfinished else 'NO: ' + ', '.join(unfinished), ', '.join(errs) if errs else 'none'))
kinds = {}; t2 = {}
for fn in glob.glob('*.out'):
    s = open(fn).read()
    for m in re.finditer(r"^    (\(\(.*?\), \d+\)): (\d+)   e\.g\. on Z_(\d+), minimal divisors (\[[^\]]*\])", s, re.M):
        k = m.group(1); kinds.setdefault(k, [0, None]); kinds[k][0] += int(m.group(2))
        if kinds[k][1] is None: kinds[k][1] = 'on Z_%s, minimal divisors %s (%s)' % (m.group(3), m.group(4), fn)
    for m in re.finditer(r"Fact T'': largest number of signings bad at 5\^i e'' and not at 5\^i, under (\([^)]*\)): (\d+)", s):
        t2[m.group(1)] = max(t2.get(m.group(1), 0), int(m.group(2)))
print('kinds of signings with two minimal divisors (the primes of each minimal divisor; |sum|): signings, summed over the runs (a multiset met twice counts twice); an example')
for k in sorted(kinds): print('  %s: %d; %s' % (k, kinds[k][0], kinds[k][1]))
print("Fact T'': the largest number of signings bad at some 5^i e'' and not at 5^i in one multiset, by the list: " + '; '.join('%s: %d' % (k, t2[k]) for k in sorted(t2) if t2[k]) + '; 0 under the eight other lists')
