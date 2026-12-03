# asmadd26.py : the blocks of the revision after the referees' reports (called by assemble26.py): the tables of the
# two statements, the numbers of statement (I), and the quotations that the revision adds, each cut or asserted at its source.
import os
import re
import datetime
import inputs26
from inputs26 import text, one
import core26
from core26 import Z, build, share5, fmt5

BASE = inputs26.BASE


def flat(path):
    return text(path).replace('\n', ' ')


def sp(s):
    return '(' + ','.join(str(t) for t in s) + ')'


def add(G, inp, full, env, HERE):
    EV = list(range(26, 39, 2))
    C, envC = build(inp, upto=38, start=18, osvariant='given13')
    rows = ['| m | first splits | NP(m) (J) | largest row, (I) and (II) | E | S′ (by) | III \\ F_0 in (I) | **X_I(m)** | room (I) | share (I) | III \\ F_0 in (II) | **X_II(m)** | room (II) | share (II) |',
            '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for m in EV:
        a, b = C[m], full[m]
        ta = [x for x in a['rows'] if x['number'] == a['big']]
        tb = [x for x in b['rows'] if x['number'] == b['big']]
        assert len(ta) == 1 and len(tb) == 1 and ta[0]['split'] == tb[0]['split']
        ta, tb = ta[0], tb[0]
        assert (ta['E'], ta['II'], ta['rule']) == (tb['E'], tb['II'], tb['rule']) and a['X'] ** 2 * m < 4 ** m and b['X'] ** 2 * m < 4 ** m
        rows.append('| %d | %d | %d | %s | %d | %d (%s) | %d | **%d** | %d | %s | %d | **%d** | %d | %s |' % (
            m, a['nrows'], a['NP'], sp(ta['split']), ta['E'], ta['II'],
            ta['rule'].split(',')[0].strip('()') if ta['rule'][0] == '(' else 'rule D', ta['III'], a['X'], a['limit'] - a['X'],
            fmt5(share5(a['X'], m)), tb['III'], b['X'], b['limit'] - b['X'], fmt5(share5(b['X'], m))))
    G['SEVEN2'] = '\n'.join(rows)
    rows = ['| r | first splits | NU(r) | b_I(r) | at | os_I(r) | at | b(r) in (II) | os(r) in (II) | at |',
            '|---|---|---|---|---|---|---|---|---|---|']
    for r in range(19, 38, 2):
        a, b = C[r], full[r]
        rows.append('| %d | %d | %d%s | %d | %s | %d | %s | %d%s | %d | %s |' % (
            r, a['nrows'], a['NU'], ' (T24 "Given")' if r <= 23 else ' = U(%d)' % r, a['b'], ' '.join(sp(s) for s in a['bigrows']), a['os'],
            ' '.join(sp(s) for s in a['osrows']), env.bd[r], ' (T24 "Given")' if r <= 23 else '', env.osd[r], ' '.join(sp(s) for s in b['osrows'])))
    G['ODD2'] = '\n'.join(rows)
    G['XLIST_I'] = ', '.join('X_I(%d) = %d' % (m, C[m]['X']) for m in EV)
    G['XLIST_II'] = ', '.join('X_II(%d) = %d' % (m, full[m]['X']) for m in EV)
    G['EVEN_I'] = ', '.join(str(envC.bd[r]) for r in (18, 20, 22, 24))
    G['BLIST_I'] = '; '.join('r = %d: %d, %d, %d' % (r, C[r]['b'], C[r]['os'], C[r]['NU']) for r in range(19, 38, 2))
    G['NROWS_I'] = str(sum(C[m]['nrows'] for m in range(18, 39)))
    G['PCT_I38'] = '%.2f' % (100.0 * (C[38]['limit'] - C[38]['X']) / C[38]['limit'])
    G['PCT_II36'] = '%.2f' % (100.0 * (full[36]['limit'] - full[36]['X']) / full[36]['limit'])
    assert envC.osd[15] == 3538 and envC.osd[17] == 13072
    big, _ = build(inp, upto=42, start=18, osvariant='given13')
    parts = []
    for m in (40, 42):
        r = big[m]
        over = [t for t in r['rows'] if t['number'] + Z(m) > r['limit']]
        parts.append('at %d the largest row is %s with the share %s, and the number of rows above the bound is %d of %d' % (
            m, ' '.join(sp(s) for s in r['bigrows']), fmt5(share5(r['X'], m)), len(over), r['nrows']))
    G['BEYOND_I'] = '; '.join(parts)
    # ---- quotations added by the revision
    R = text(inputs26.RTXT)
    T = text(inputs26.T24)
    J24 = text(inputs26.J24)
    J18 = text(inputs26.J18)
    ta = text(BASE + 'below/report-referee-ta.md')
    tb = text(BASE + 'below/report-referee-tb.md')

    def lit(name, s, src, times=1):
        assert src.count(s) == times, (name, src.count(s))
        G[name] = s
    lit('Q_TA', "a program of my own, written from R's words before I opened the author's programs or `tables/`, gives every number of Theorem T26 (a) and (b) and of the two tables of part 0", ta)
    lit('Q_TB', "The recursion takes at each size only numbers of smaller sizes and its own NP or NU, every first split falls under one rule, the roundings are R's, "
        "and a program of my own, written from R's Statements 1, 2 and 4, gives the author's number in each of the 1406 rows and the seven X(m), which close in integers.", tb)
    assert "I found no rule applied otherwise than R states it." in ta
    assert '54 rows differ only in how one and the same number is split between E and "II other"' in ta and '1406 rows, 0 differences' in tb
    lit('Q_S4HEAD', 'its "Given" and its clauses (Halves) and (At twenty-four) are changed after those looks, and the changes are read by nobody', R)
    lit('Q_R4', 'with Remark O7, formed recursively: 0, 2, 18, 74, 268, 954, 3538, 13072, 49036, 184582, 701110', R)
    assert R.count('**The odd rules against the exact values**') == 1
    lit('Q_OSLE_COUNT', "the 269 first splits of the odd m from 3 to 23, row by row; with Remark O7 the largest number of (O6) is at most the largest row's number "
        "and at most the exact b(m) for each of these m.", R)
    lit('Q_OSLE_LIMIT', "a pair (O(r), os(r)) taken from two sources (an exact b(r) beside the rule's os(r), for r ≥ 25): there the clause (os) lets O(r) stand for an os(r) that is larger.", R)
    lit('Q_L213', 'So os(21) ≤ max(65016, 215998) = 215998', T)
    assert '† the first number is by the Rules alone' in T
    G['Q_86337'] = 'traced through these two rows (21,3) stays closed only while b(19) ≤ 86337 and b(18) ≤ 86337'
    assert T.count(G['Q_86337']) >= 1
    G['Q_T24NP'] = one(r"(\*\*NP\(r\)\*\* = [0-9, ]+ for r = 2, 4, …, 24 \([^)]*\), \(8\.4\), \(8\.6\), \(8\.8\), N1's Lemma N,[^;]*?\*\*N24's Lemma N24\*\*\))", T).replace('**', '')
    G['Q_T24NU'] = one(r"(\*\*NU\(r\)\*\* = [0-9, ]+ for r = 1, 3, …, 23 \(.*?T23's Lemma B23\))", T).replace('**', '')
    G['Q_T24OS'] = one(r"(\*\*os\(r\)\*\* = 0, 2, 8, 30, 124, 626, 4384 for r = 3, 5, …, 15 as T20's Theorem A20 and T22's Theorem A22 list them)", T).replace('**', '')
    G['Q_J18NONE'] = one(r'(the values β\(2\), …, β\(17\), which T18 takes “as the brief states them” \(none is joined)', J18) + '; […])'
    lit('Q_J24PART', 'In particular: with (1), T24\'s Theorem A24, the numbers b(18), b(20), b(22) of its "Given", which are β(18), β(20), β(22) "as the briefs give them": '
        'three values, each joined from several final texts in a section of the coordinator\'s working note, written out there with a "Given" part by the coordinator and by no fresh author', J24)
    lit('Q_E6', 'And the values behind the other statements that T24 is given are not traced: referee j24a names O21, T21 and T23, and referee j24b says that it did not check '
        '"whether T19\'s, T21\'s and T23\'s theorems are themselves given a joined value".', J24)
    lit('Q_E6D', 'N24 has 219190 once, as a count in a self-test; N22 has β(22) twice, each time to say that it tells nothing about it, and 219190 and 836930 in tests and counts, none in a "Given".', J24)
    t20 = flat(BASE + 'round20/t20/result.final.md')
    t22 = flat(BASE + 'round22/t22/result.final.md')
    t18 = flat(BASE + 'round19/t18/result.final.md')
    lit('Q_T20RULES', 'By the Rules alone, with Lemma N20: 35 closed; open: (8,6,6): 40012', t20)
    assert 'the upper end is 219190/1048576 ≤ β(20) ≤ 220294/1048576, carried by the row (16,2,2)' in t20
    assert '57604/262144 ≤ β(18) ≤ 57898/262144' in t18
    assert '| 155772; 145740 † | 851172 |' in t22 and '| 593440; 557536 † |' in T
    # the numbers of form C stand in none of: the plan, R, J, this text as returned
    for nm, s in (('plan', text(BASE + 'below/plan/plan-below.md')), ('R', R), ('J', text(inputs26.JTXT)), ('as returned', text(os.path.join(HERE, 'result.as-returned.md')))):
        for n in ('59092', '224768', '861204', '3297596', '44519516880'):
            assert n not in s, (nm, n)
    for k, f in (('T_RET', 'result.as-returned.md'), ('T_REV', 'edit10.py'), ('T_SECOND', 'result.as-at-second-look.md'), ('T_REV2', 'formd26.py')):
        G[k] = datetime.datetime.fromtimestamp(os.path.getmtime(os.path.join(HERE, f)), datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')
    # ---- after the second looks
    ta2 = text(BASE + 'below/report-referee-ta-2.md')
    tb2 = text(BASE + 'below/report-referee-tb-2.md')
    planfull = text(BASE + 'below/plan/plan-below.md')
    G['Q_TA2'] = one(r'\n(Statement \(I\) stands by my own program: every number of \(I\) \(a\), \(b\), \(c\) is reproduced and [^\n]*? holds for the seven sizes\.)', ta2)
    lit('Q_TB2', 'Statement (I) is what my program found, in every number and every row.', tb2)
    lit('Q_PLAN24', 'By the Rules alone at 24, with the exact inputs: 0.96290, against the exact 0.93619', planfull)
    assert 'the author is right at the source, and I was wrong' in tb2 and 'Three changes are required' in ta2 and 'Four wording changes are required' in tb2
    G['GEN_TRACE'] = text(os.path.join(HERE, 'gen-trace.md'))
    G['NRES_D'] = str(sum(1 for l in text(os.path.join(HERE, 'formd26.out')).split('\n') if l.startswith('RESULT')))
    fd = text(os.path.join(HERE, 'formd26.out'))
    assert 'FAILED CHECKS: none' in fd and 'FAILS' not in fd.replace('FAILED CHECKS', '')
    t21 = text(BASE + 'round21/t21/result.final.md').split('\n')[17]
    t23 = text(BASE + 'round23/t23/result.final.md').split('\n')[31]
    for l in (t21, t23):
        assert l.startswith('- The numbers for few elements') and l.rstrip().endswith('Lemma B17 (seventeen: |N| ≤ 4448).')
    extra = ta + tb + ta2 + tb2 + t18 + t20 + t22 + J24 + J18 + text(os.path.join(HERE, 'formc26.out')) + fd + G['GEN_TRACE']
    for f in sorted(os.listdir(os.path.join(HERE, 'tables-I'))):
        extra += text(os.path.join(HERE, 'tables-I', f))
    return extra
