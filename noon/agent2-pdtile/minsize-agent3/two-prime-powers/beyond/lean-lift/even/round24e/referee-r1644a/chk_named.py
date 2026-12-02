# asserts on the recorded results of run_named.py (the counts themselves are in run_named.out)
rs = {}
for line in open('run_named.out'):
    r = eval(line); rs[r['name']] = r
b = rs['best']; assert (b['bad'], b['out'], b['E'], b['SN'], b['IIIo'], b['Np']) == (3204966, 500810, 382096, 8706, 79488, 30520) and b['first'] == {15: 8194, 21: 512} and b['F'] == 8194 == b['pureboth_outside_N'] and b['ZC'] == 2208
m = rs['M1']; assert (m['bad'], m['out'], m['E'], m['SN'], m['IIIo'], m['Np']) == (3201012, 496856, 382096, 4608, 79488, 30664) and m['first'] == {15: 4096, 21: 512} and m['F'] == 4096 == m['pureboth_outside_N'] and tuple(sorted(m['s'], reverse=True)) == (6,6,4,4,4)
m = rs['M2']; assert (m['bad'], m['out'], m['E'], m['SN'], m['IIIo'], m['Np']) == (3198884, 494728, 382096, 4352, 79488, 28792) and m['first'] == {15: 3840, 21: 512} and m['F'] == 3840 == m['pureboth_outside_N'] and tuple(sorted(m['s'], reverse=True)) == (6,6,6,4,2)
d = rs['d6']; assert (d['out'], d['ZC'], d['IIIo'], d['heavy'], d['clause_b']) == (461944, 2218, 36 * 2218, False, False)
print('best, M1, M2, d6: the recorded counts are the text\'s numbers (4096 and 3840 first bad at 15 among them)')
