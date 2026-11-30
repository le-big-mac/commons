# mk_v.py -- last look: t_trade_v.py = t_trade.py with the clauses of Theorem R866+ (v) and of Remark S1 asserted as well.
s = open('t_trade.py').read()
old1 = "    case = sc.check(r, FAIL, (tag, list(B), n))\n"
assert s.count(old1) == 1
s = s.replace(old1, old1 + "    checkv(r, case, FAIL, (tag, list(B), n))\n")
old2 = "def note(r, case, B, n):\n"
assert s.count(old2) == 1
new2 = '''VST = dict(maxN_not44444=0, n_above1928={}, max_out=0, max_out_12=0, n12both=0, max_SN=0, n_above306={}, n_above448={}, maxS=0)


def checkv(r, case, FAIL, tag):
    """Theorem R866+ (v) and Remark S1"""
    s = r.get('s') if r['one_group'] else None
    def need(c, name):
        if not c:
            FAIL.append((name, tag))
    if s != (4, 4, 4, 4, 4):
        need(r['Np'] <= 2048, "R1 (i): N' <= 2048 unless (4,4,4,4,4)")
        VST['maxN_not44444'] = max(VST['maxN_not44444'], r['Np'])
    if r['Np'] > 1928:
        need(s in ((4, 4, 4, 4, 4), (6, 4, 4, 4, 2)), "R1 (iii): N' > 1928 only under (4,4,4,4,4) or (6,4,4,4,2)")
        VST['n_above1928'][s] = VST['n_above1928'].get(s, 0) + 1
    if s == (12, 2, 2, 2, 2):
        need(r['Np'] <= 1840, "R2: N' <= 1840 under (12,2,2,2,2)")
        need(r['outside'] <= 34084, '(v): at most 34084 under (12,2,2,2,2)')
        need(r['outside'] <= 34068, 'S1: at most 34068 under (12,2,2,2,2)')
        VST['max_out_12'] = max(VST['max_out_12'], r['outside'])
        if case == 'both':
            VST['n12both'] += 1
            need(r['TY'] == 0 and r['TZ'] == 0 and r['Sp'] == r['TX'] and r['Sp'] <= 452, 'S1: T_Y = T_Z empty, S\\' = T_X <= 452')
            need(sorted(r['kX']) == [0, 2, 2, 2, 2] and sorted(r['kY']) == [0, 0, 0, 0, 6] and sorted(r['kZ']) == [0, 0, 0, 0, 6], 'the note: X the four classes of two')
    need(r['Sp'] <= 452, "S1: S' <= 452 on the whole row")
    need(r['Sp'] + r['Np'] <= 2496 and r['outside'] <= 34272, '(v): 2496, 34272')
    need(r['Sp'] + r['Np'] <= 2630 and r['outside'] <= 34406, 'S1: (i) reads 34406')
    if r['outside'] > 34152:
        need(s == (6, 4, 4, 4, 2), '(v): more than 34152 only under (6,4,4,4,2)')
    if r['Sp'] + r['Np'] > 2376:
        need(s == (6, 4, 4, 4, 2), "(v): S' + N' above 2376 only under (6,4,4,4,2)")
    if r['Sp'] > 306:
        VST['n_above306'][s] = VST['n_above306'].get(s, 0) + 1
        need(s == (12, 2, 2, 2, 2), "more than 306 only under (12,2,2,2,2)") if case == 'both' else None
    if r['Sp'] > 448:
        VST['n_above448'][s] = VST['n_above448'].get(s, 0) + 1
        need(s == (12, 2, 2, 2, 2), "more than 448 only under (12,2,2,2,2)")
    VST['max_out'] = max(VST['max_out'], r['outside'])
    VST['max_SN'] = max(VST['max_SN'], r['Sp'] + r['Np'])
    VST['maxS'] = max(VST['maxS'], r['Sp'])


'''
s = s.replace(old2, new2 + old2)
old3 = 'print("FAILURES:", len(FAIL))\n'
assert s.count(old3) == 1
s = s.replace(old3, 'print("clause (v) and Remark S1:", VST)\n' + old3)
open('t_trade_v.py', 'w').write(s)
print('written')
