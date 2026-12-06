# The other unit: the rule for a Roman field with its band moved to 740-770 m, country by country.  Roads only.   look_755.py COUNTRY [COUNTRY ...]
import sys, os, csv
D = os.path.expanduser('~/roman/out/fields/'); LO, HI = 740.0, 770.0
for c in sys.argv[1:]:
    out = []
    for r in csv.DictReader(open(D + c + '.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if float(r['R']) < 0.35: continue
        e = LO <= float(r['eS']) <= HI; n = LO <= float(r['nS']) <= HI; both = e and n; one = (e and float(r['eA']) >= 0.5 and float(r['ekm']) >= 40) or (n and float(r['nA']) >= 0.5 and float(r['nkm']) >= 40)
        if both or one: out.append((float(r['lat0']), float(r['lon0']), 'both' if both else 'one', float(r['R']), float(r['eS']), float(r['nS']), float(r['nT'])))
    print(c, len(out), 'fields with the rule moved to 740-770 m')
    for o in sorted(out): print(f'   {o[0]:.1f} {o[1]:.1f} {o[2]:4s} cross {o[3]:.2f}; spacing along the arm nearest east {o[4]:6.1f} m, nearest north {o[5]:6.1f} m; bearing {((o[6] + 45) % 90) - 45:+.1f}')
