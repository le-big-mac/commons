import sys, ast
for fn in sys.argv[1:]:
    for line in open(fn):
        r = ast.literal_eval(line)
        print('%-62s out %6d = T %d + S %4d + W %6d + N\' %5d%s | XW %5d Z %5d C%s | S5 %s A(A) %s,%s N\'(A) %s,%s Exc %s,%s two %s,%s | %s %s 7:%s %s' % (
            r['label'][:62], r['total_out'], r['T'], r['S'], r['W'], r['Np'], '' if r['disjoint'] else ' (not disjoint)', r['XW'], r['Z'], r['splitC'], r.get('S5'), r['AA'], r['AAb'], r['NpA'], r['NpAb'],
            r['excA'], r['excAb'], r['twoA'], r['twoAb'], r.get('list5'), r.get('case'), r.get('sizes7'), 'TRADE' if r.get('trade') else ''))
