# aggr.py -- adds up the summaries of ndcount.py (the files given as arguments)
import sys
tot = {}
mult = 0
for fn in sys.argv[1:]:
    for line in open(fn):
        if line.startswith('modulus'):
            mult += int(line.split(':')[1].split('multisets')[0])
            n = int(line.split()[1].rstrip(','))
            continue
        a = [x.strip() for x in line.split('|')]
        if len(a) != 13 or not a[0][0].isdigit():
            continue
        d, m = [int(x) for x in a[0].split()]
        even = (m % 2 == 0)
        key = (d, 'even m' if even else 'odd m')
        t = tot.setdefault(key, dict(divs=0, pos=0, nsbp=0, nsbp_pos=0, nsbq_pos=0, maxnd=0, rb=0.0, rs=0.0, ro=0.0, rC=0.0, rnew=0.0, rJ=None, ms=set()))
        t['ms'].add(m)
        t['divs'] += int(a[1]); t['pos'] += int(a[2]); t['nsbp'] += int(a[3]); t['nsbp_pos'] += int(a[4]); t['nsbq_pos'] += int(a[5])
        t['maxnd'] = max(t['maxnd'], int(a[6]))
        for k, i in (('rb', 7), ('rs', 8), ('ro', 9), ('rC', 10), ('rnew', 11)):
            t[k] = max(t[k], float(a[i]))
        if a[12] != 'none':
            t['rJ'] = float(a[12]) if t['rJ'] is None else max(t['rJ'], float(a[12]))
print('files:', len(sys.argv) - 1, ' multisets in all:', mult)
print('d | m | pairs (B, d) | n_d > 0 | NSB(p) holds | NSB(p) holds, n_d > 0 | NSB(q) holds, n_d > 0 | max n_d | bad/A6 basis | bad/A6 p-1 largest | bad/one place | n_d/2^m T_C | n_d/2^m new_k | n_d/2^m T_J')
S = dict(divs=0, pos=0, nsbp=0, nsbp_pos=0, nsbq_pos=0)
for key in sorted(tot):
    t = tot[key]
    for k in S:
        S[k] += t[k]
    print('%d | %s %s | %d | %d | %d | %d | %d | %d | %.4f | %.4f | %.4f | %.4f | %.4f | %s' % (
        key[0], key[1], sorted(t['ms']), t['divs'], t['pos'], t['nsbp'], t['nsbp_pos'], t['nsbq_pos'], t['maxnd'],
        t['rb'], t['rs'], t['ro'], t['rC'], t['rnew'], t['rJ']))
print('all: pairs %(divs)d, with n_d > 0: %(pos)d, NSB(p) holds: %(nsbp)d, NSB(p) holds and n_d > 0: %(nsbp_pos)d, NSB(q) holds and n_d > 0: %(nsbq_pos)d' % S)
