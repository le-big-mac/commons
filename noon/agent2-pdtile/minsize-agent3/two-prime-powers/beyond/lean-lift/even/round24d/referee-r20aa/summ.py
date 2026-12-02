import sys, ast
rows = []
for fn in sys.argv[1:]:
    for line in open(fn):
        if line.startswith('{'):
            rows.append(ast.literal_eval(line))
print(len(rows), 'multisets')
for r in rows:
    sp = r['sp']
    s = ' ; '.join('i=%d S5=%d rest=%d %s %s%s' % (x['i'], x['S5'], x['rest'], x.get('list5', ''), x.get('case', ''),
                   ''.join(' %s=%s' % (k, x[k]) for k in x if k.startswith('listV22') or k.startswith('NpOutA'))) for x in sp)
    print('%-58s n=%-7d out=%-7d S=%-5d Sp=%-5d W=%-6d Np=%-6d NpA=%d/%d exc=%d/%d excP=%d/%d AA=%d/%d two=%d/%d Qf=%d | %s' % (
        r['label'][:58], r['n'], r['total_out'], r['S'], r['Sp'], r['W'], r['Np'], r['NpA'], r['NpAp'], r['excA'], r['excAp'],
        r['excPA'], r['excPAp'], r['AAA'], r['AAAp'], r['twoA'], r['twoAp'], r['Qfails_on_Sp_minus_S'], s))
