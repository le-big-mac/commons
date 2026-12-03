# edit2.py : edits of core26.py and more26.py (run once)
p = 'core26.py'
s = open(p, encoding='utf-8').read()
old = "def build(inp, upto=38, opt=None, osvariant='smaller', np_over=None, b24=None, nu_over=None, keep_rows=True):"
new = "def build(inp, upto=38, opt=None, osvariant='smaller', np_over=None, b24=None, nu_over=None, keep_rows=True, check_exact=True):"
assert s.count(old) == 1
s = s.replace(old, new)
old = "                assert big >= env.bd[m]                  # the rules are not below the exact value of the \"Given\""
new = "                assert big >= env.bd[m] or not check_exact   # the rules are not below the exact value of the \"Given\""
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)

p = 'more26.py'
s = open(p, encoding='utf-8').read()
a = s.index("v, e2 = build(inp, upto=38, b24=3261692, keep_rows=False)")
b = s.index("print('\\nFAILED CHECKS:'")
new = r'''v, e2 = build(inp, upto=38, b24=3261692, keep_rows=False)
check('with b(24) = 3261692 (T24 Corollary B24) no X(m), m = 26..38, changes', all(v[m]['X'] == full[m]['X'] for m in EV))
check('with b(24) = 3261692 no b(r), r odd 25..37, changes', all(v[m]['b'] == full[m]['b'] for m in range(25, 38, 2)))
print('   os(r) that change with b(24) = 3261692:', [(m, full[m]['os'], v[m]['os'], v[m]['osrows']) for m in range(25, 38, 2) if v[m]['os'] != full[m]['os']])
v, e2 = build(inp, upto=38, b24=2 ** 24, keep_rows=False)
print('with the trivial b(24) = 2^24: X(m) =', [v[m]['X'] for m in EV], 'closes:', [v[m]['closes'] for m in EV])
# the four numbers that T24's Remark B quotes in the places of the joined values: O(18) = 9278 (T18's Theorem A18),
# O(20) = 35538 (T20's Corollary B20), b(22) = 851172 (T22's Corollary B22); and T24's Corollary B24: 3261692
t24 = inputs26.text(inputs26.T24)
q1 = re.findall(r"with T18's own 9278 for O\(18\)", t24)
q2 = re.findall(r"with T20's Corollary B20 \(35538 for O\(20\)\)", t24)
q3 = re.findall(r"with T22's Corollary B22 \(851172 for b\(22\)\)", t24)
q4 = re.findall(r"β\(24\) ≤ 3261692/16777216", t24)
check('the four numbers stand in T24 (Remark B, Corollary B24) as I quote them', len(q1) == 1 and len(q2) == 1 and len(q3) == 1 and len(q4) >= 1,
      str((len(q1), len(q2), len(q3), len(q4))))
inp4 = copy.deepcopy(inp)
inp4['b'][18] = Z(18) + 9278
inp4['b'][20] = Z(20) + 35538
inp4['b'][22] = 851172
v4, e4 = build(inp4, upto=38, b24=3261692, keep_rows=False, check_exact=False)
print('with b(18) = %d, b(20) = %d, b(22) = 851172, b(24) = 3261692 in the places of the four joined values:' % (inp4['b'][18], inp4['b'][20]))
print('   X(m) =', [v4[m]['X'] for m in EV], '; minus mine:', [v4[m]['X'] - full[m]['X'] for m in EV])
print('   shares rounded up:', [fmt5(share5(v4[m]['X'], m)) for m in EV], '; largest rows', [v4[m]['bigrows'] for m in EV])
check('with these four numbers all seven sizes still close', all(v4[m]['closes'] for m in EV))


def closes_x(kind, r, val):
    inp3 = copy.deepcopy(inp)
    kw = {}
    if kind == 'b' and r == 24:
        kw['b24'] = val
    else:
        inp3[kind][r] = val
    v, _ = build(inp3, upto=38, keep_rows=False, check_exact=False, **kw)
    return all(v[m]['closes'] for m in EV), all(v[m]['X'] == full[m]['X'] for m in EV)


todo = [('b', r) for r in (24, 23, 22, 21, 20, 19, 18, 17, 16, 14, 12, 10, 8, 6)] + [('NP', r) for r in (24, 22, 20, 18, 16)] \
    + [('NU', 23), ('NU', 21)]
for kind, r in todo:
    base = env.bd[r] if kind == 'b' else (env.NPd[r] if kind == 'NP' else env.NUd[r])
    out = []
    for which in (0, 1):          # 0: all seven close; 1: no X(m) changes
        lo, hi = base, 2 ** r
        if closes_x(kind, r, hi)[which]:
            out.append('the trivial 2^%d' % r)
            continue
        while hi - lo > 2:
            mid = (lo + hi) // 2
            mid -= mid % 2
            if mid == lo:
                mid += 2
            if closes_x(kind, r, mid)[which]:
                lo = mid
            else:
                hi = mid
        out.append('%d (+%d, %.2f per cent)' % (lo, lo - base, 100.0 * (lo - base) / base))
    print('%s(%d) = %d raised alone: all seven sizes close while it is <= %s; no X(m) changes while it is <= %s' % (kind, r, base, out[0], out[1]))

'''
s = s[:a] + new + s[b:]
open(p, 'w', encoding='utf-8').write(s)
print('edited')
