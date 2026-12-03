# formd26.py : after the second looks.  (1) the referees' own runs of their second looks, each formed again;
# (2) the "Given" lines of the eight lemma texts whose numbers statement (I) takes for sixteen to twenty-four elements,
# each opened at its source and cut by this program (one head asserted for each), with a search of each line for the
# stems of a value for eighteen or more elements.  Writes gen-trace.md.
import re
import copy
from math import isqrt
import inputs26
from inputs26 import text
import core26
import rowsa26 as A
from core26 import Z, build, share5, fmt5

inp = core26.read_inputs()
EV = list(range(26, 39, 2))
FAIL = []


def check(name, ok, detail=''):
    print('RESULT %-58s %s %s' % (name, 'holds' if ok else 'FAILS', detail))
    if not ok:
        FAIL.append(name)


def sp(s):
    return '(' + ','.join(str(t) for t in s) + ')'


def nearest5(X, m):
    return (isqrt((4 * X * X * m * 10 ** 10) // 4 ** m) + 1) // 2


II_, envII = build(inp, upto=38)
C, envC = build(inp, upto=38, start=18, osvariant='given13')

print('=== (I) with T24 os(15) = 4384 and os(17) = 15344 in the place of the rule\'s (both referees, each alone)')
G, envG = build(inp, upto=38, start=18, osvariant='given')
print('os(15), os(17) taken:', envG.osd[15], envG.osd[17], '; in (I):', envC.osd[15], envC.osd[17])
check('(I) with T24 os(15), os(17): every X(m), b(r), 18 <= r <= 38, and os(r), 19 <= r <= 37, is the same',
      (envG.osd[15], envG.osd[17]) == (4384, 15344) and all(G[m]['b'] == C[m]['b'] and G[m].get('os') == C[m].get('os') and G[m].get('X') == C[m].get('X')
                                                         for m in range(18, 39)))

print('\n=== (I) with one rule switched off (referee ta)')
for nm, opt in (("without (R6'')", A.Opt(R6pp=False)), ('without rule D', A.Opt(D=False)), ("without (R4')", A.Opt(R4p=False)), ('without Remark O7', A.Opt(O7=False))):
    v, _ = build(inp, upto=38, start=18, osvariant='given13', opt=opt, keep_rows=False)
    w, _ = build(inp, upto=38, opt=opt, keep_rows=False)
    print('%s: (I) shares %s, do not close %s; (II) shares %s, do not close %s' % (
        nm, [fmt5(share5(v[m]['X'], m)) for m in EV], [m for m in EV if not v[m]['closes']],
        [fmt5(share5(w[m]['X'], m)) for m in EV], [m for m in EV if not w[m]['closes']]))
    if nm == "without (R6'')":
        check("(I) without (R6''): the share at 34 is 1.07639 ((II): 1.07624); the six others are those of (II)",
              fmt5(share5(v[34]['X'], 34)) == '1.07639' and fmt5(share5(w[34]['X'], 34)) == '1.07624'
              and all(v[m]['X'] == w[m]['X'] for m in EV if m != 34))
    if nm == 'without rule D':
        check('(I) without rule D: 26 to 34 as with it; 36 as in (II)', all(v[m]['X'] == C[m]['X'] for m in EV[:5]) and v[36]['X'] == w[36]['X'],
              'X(38) without rule D: (I) %d, (II) %d' % (v[38]['X'], w[38]['X']))

print('\n=== the largest row with a class of odd size, (I) (referee ta) and (II)')
shI, shII = [], []
for m in EV:
    for res, lst in ((C, shI), (II_, shII)):
        t = max([x for x in res[m]['rows'] if any(c % 2 for c in x['split'])], key=lambda x: x['number'])
        lst.append((sp(t['split']), fmt5(share5(t['number'] + Z(m), m))))
print('(I): ', shI)
print('(II):', shII)
check('(I): shares 0.95086, 0.95362, 0.96459, 0.96482, 0.96422, 0.96433, 0.96417',
      [s for _, s in shI] == ['0.95086', '0.95362', '0.96459', '0.96482', '0.96422', '0.96433', '0.96417'])

print('\n=== J formula at sixteen alone in (I) (referee tb)')
j16 = inputs26.j_np_formula(16)
v, _ = build(inp, upto=38, start=18, osvariant='given13', np_over={16: j16}, keep_rows=False, check_exact=False)
print('NP(16) = %d for 136: shares %s; do not close: %s' % (j16, [fmt5(share5(v[m]['X'], m)) for m in EV], [m for m in EV if not v[m]['closes']]))
check('J formula at sixteen is 302 and alone loses thirty-eight only', j16 == 302 and [m for m in EV if not v[m]['closes']] == [38])

print('\n=== the plan\'s share at twenty-four by the Rules alone (referee ta: it is the share of 3297596)')
plan = text('/home/agent3/lean/lift-check/even/below/plan/plan-below.md')
q = '(By the Rules alone at 24, with the exact inputs: 0.96290, against the exact 0.93619;'
print('the plan has the words once:', plan.count(q) == 1, '; share of 3297596 at 24 to the nearest: %s; of 3206110: %s' % (
    fmt5(nearest5(envC.bd[24], 24)), fmt5(nearest5(inp['b24'], 24))))
check('0.96290 is the share of b_I(24) = 3297596 and 0.93619 that of 3206110, to the nearest; the plan has no "3297596"',
      plan.count(q) == 1 and fmt5(nearest5(3297596, 24)) == '0.96290' and fmt5(nearest5(3206110, 24)) == '0.93619' and '3297596' not in plan and envC.bd[24] == 3297596)

print('\n=== rows of 25 to 38 that differ between (I) and (II) (referee ta: 540 of 1406)')
dnum = dany = 0
for m in range(25, 39):
    for a, b in zip(C[m]['rows'], II_[m]['rows']):
        assert a['split'] == b['split']
        if a['number'] != b['number'] or a.get('os') != b.get('os'):
            dnum += 1
        if any(a[k] != b[k] for k in ('E', 'II', 'III', 'N', 'number')) or a.get('os') != b.get('os'):
            dany += 1
print('rows whose number or os number differs: %d; rows with any term different: %d' % (dnum, dany))
takes1 = sorted((m, sp(t['split'])) for m in range(18, 39) for t in C[m]['rows'] if ('b', 1) in t['takes'])
print('rows of 18..38 in which my functions ask for b(1) = 0: %d (each has a class of one element: %s)' % (
    len(takes1), all(',1)' in s for _, s in takes1)))

# ---------------------------------------------------------------- the eight "Given" lines
print('\n=== the "Given" lines of the eight lemma texts, each opened at its source')
BASE = inputs26.BASE
EIGHT = [('NP(16) = 136', 'T16', 'seventeen/t16/result.final.md', 'Lemma N16'),
         ('NP(18) = 544', 'T18', 'round19/t18/result.final.md', 'Lemma N18'),
         ('NP(20) = 2178', 'T20', 'round20/t20/result.final.md', 'Lemma N20'),
         ('NP(22) = 8206', 'N22', 'round23/n22/result.final.md', 'Lemma N22'),
         ('NP(24) = 30928', 'N24', 'round-n24/n24/result.final.md', 'Lemma N24'),
         ('NU(19) = 16668', 'T19', 'round19/t19/result.final.md', 'Lemma B19'),
         ('NU(21) = 62838', 'T21', 'round21/t21/result.final.md', 'Lemma B21'),
         ('NU(23) = 240278', 'T23', 'round23/t23/result.final.md', 'Lemma B23')]
STEMS = ['β(18)', 'β(19)', 'β(20)', 'β(21)', 'β(22)', 'β(23)', 'β(24)', 'b(18)', 'b(19)', 'b(20)', 'b(21)', 'b(22)', 'b(23)', 'b(24)',
         'O(18)', 'O(19)', 'O(20)', 'O(21)', 'O(22)', 'O(23)', 'O(24)', '8984', '57604', '34434', '219190', '131498', '836930', '501954', '3206110',
         '65526', '248462', '947100', '14401/65536', 'Theorem A18', 'Theorem A20', 'Theorem A22', 'Theorem A24', 'Corollary B18', 'Corollary B20',
         'Corollary B22', 'Corollary B24', 'as the brief gives', 'joined', 'Theorem J']
out = []
allhits = {}
for num, short, rel, lemma in EIGHT:
    lines = [(i, l) for i, l in enumerate(text(BASE + rel).split('\n'), 1) if l.startswith('**' + lemma + ' (') and '*Given:' in l]
    assert len(lines) == 1, (short, lemma, len(lines))
    i, l = lines[0]
    a = l.index('*Given:')
    z = re.search(r'[.)]\*(?:\s|$)', l[a + 1:])
    assert z, short
    head = l[:a].strip()
    seg = l[a:a + 1 + z.end()].strip()
    hits = [s for s in STEMS if s in seg]
    allhits[short] = hits
    print('%s, %s, `%s`, line %d: head %d characters, "Given" %d characters; stems of a value for eighteen or more elements in it: %s' % (
        short, lemma, rel, i, len(head), len(seg), hits if hits else 'none'))
    out.append('- **%s: %s, %s** (`%s`, line %d). Head and "Given", whole:\n\n  > %s %s\n' % (num, short, lemma, rel, i, head, seg))
check('none of the eight "Given" lines holds a stem of a value or of a table for eighteen or more elements', not any(allhits.values()), str(allhits))
# the lists "the numbers for few elements listed above" of T21 and T23 (B21 and B23 name them)
for short, rel in (('T21', 'round21/t21/result.final.md'), ('T23', 'round23/t23/result.final.md')):
    s = text(BASE + rel)
    ls = [(i, l) for i, l in enumerate(s.split('\n'), 1) if 'numbers for few elements' in l and 'Lemma B17' in l and l.lstrip().startswith(('-', '*'))]
    print('%s: lines that hold "numbers for few elements" and "Lemma B17" and begin a bullet or a bold head: %s' % (short, [i for i, _ in ls]))
    for i, l in ls[:2]:
        print('   line %d (first 700 characters): %s' % (i, l[:700]))
        print('   stems in that line: %s' % [st for st in STEMS if st in l])
open('gen-trace.md', 'w', encoding='utf-8').write('\n'.join(out))
print('gen-trace.md written: %d pieces' % len(out))
print('\nFAILED CHECKS:', FAIL if FAIL else 'none')
