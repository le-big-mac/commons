import sys, ast
for fn in sys.argv[1:]:
    for line in open(fn):
        r = ast.literal_eval(line)
        if r['S'] or r['W'] or r['Np']:
            print('%-40s n=%d out %6d S %4d (S5 %s) W %6d N\' %5d XW %5d Z %5d C%s N\'(A) %s,%s A(A) %s,%s Exc %s,%s two %s,%s list5 %s same5 %s' % (
                r['label'][:40], r['n'], r['total_out'], r['S'], r.get('S5'), r['W'], r['Np'], r['XW'], r['Z'], r['splitC'], r['NpA'], r['NpAb'], r['AA'], r['AAb'], r['excA'], r['excAb'], r['twoA'], r['twoAb'], r.get('list5'), r.get('same5')))
