"""Tally of the lines written by rc_kinds.py run MODE.  usage: rc_tally.py MODE EXPECTED_KINDS"""
import sys, json, glob, collections
mode, want = sys.argv[1], int(sys.argv[2])
rs = []
for f in sorted(glob.glob('kinds-%s-*.out' % mode)):
    rs += [json.loads(l) for l in open(f)]
ids = sorted(r['i'] for r in rs)
print('mode %s: %d lines; the kinds numbered 0 to %d each once: %s' % (mode, len(rs), want - 1, ids == list(range(want))))
print('   counts from the definition (count: kinds): %s' % sorted(collections.Counter(r['count'] for r in rs).items()))
print('   moduli: %s' % sorted(collections.Counter(r['n'] for r in rs).items()))
print('   the counted set equals the set that the kind gives by the formulas: %d of %d'
      % (sum(1 for r in rs if r['equal']), len(rs)))
print('   sizes of the sets by the formulas (sizes: kinds): %s'
      % sorted(collections.Counter(json.dumps(r['sizes']) for r in rs).items()))
print('   signings bad at a divisor (divisor: signings), as counted (pattern: kinds): %s'
      % sorted(collections.Counter(json.dumps(r['divs']) for r in rs).items()))
print('   least overlap over the patterns other than the two constant ones (overlap: kinds): %s'
      % sorted(collections.Counter(r['least'] for r in rs).items()))
print('   the largest lift predicted, 2*count - least overlap (value: kinds): %s'
      % sorted(collections.Counter(2 * r['count'] - r['least'] for r in rs).items())[-6:])
lf = [r for r in rs if 'liftcount' in r]
print('   lifts counted from the definition on twice the modulus: %d; equal to 2*count - overlap: %d; the largest: %s'
      % (len(lf), sum(1 for r in lf if r['liftcount'] == r['liftpred']), max([r['liftcount'] for r in lf]) if lf else None))
print('   number of patterns that have the least overlap (number: kinds): %s'
      % sorted(collections.Counter(r['npat'] for r in rs).items()))
print('   seconds, all kinds together: %.0f' % sum(r['sec'] for r in rs))
best = max(rs, key=lambda r: (2 * r['count'] - r['least'], 'liftcount' in r))
print('   a kind with the largest lift: i = %d, X = %s, z = %s, T = %s, count %d, least overlap %d, pattern %d'
      % (best['i'], best['X'], best['z'], best['T'], best['count'], best['least'], best['pat']))
if 'lift' in best:
    print('      its lift on Z_%d: %s: %d bad signings counted from the definition' % (2 * best['n'], best['lift'], best['liftcount']))
low = [r for r in rs if r['least'] == min(x['least'] for x in rs)]
print('   kinds with the least overlap %d, by key of the part at 17: %s' % (low[0]['least'], sorted(str(r['key'][1]) + ' X=' + str(r['X']) + ' z=' + str(r['z']) for r in low)))
