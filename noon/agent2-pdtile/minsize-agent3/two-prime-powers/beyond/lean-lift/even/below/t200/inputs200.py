# inputs200.py -- every number that is taken from a text is read here by program, one match asserted for each pattern.
# Nothing is typed.  Read only.
import re, hashlib

BASE = '/home/agent3/lean/lift-check/even'
F_T24 = BASE + '/round24e/t24/result.final.md'
F_T26 = BASE + '/below/t26/result.final.md'
F_R = BASE + '/below/r/result.final.md'
F_SA = BASE + '/below/sa/np-star.tsv'
SA_SHA = '30dbbb8e68a53efb7f3ac0acef851822131181a764eb41bab1d6d05a14e6ce93'


def _one(pat, text, what):
    ms = re.findall(pat, text)
    assert len(ms) == 1, (what, pat, len(ms))
    return ms[0]


def _ints(s):
    return [int(w) for w in re.findall(r'\d+', s)]


def t24_given():
    """b(1..23), NP(2..24), NU(1..23), os(3..21) of the paragraph "Given" of T24."""
    text = open(F_T24, encoding='utf-8').read()
    paras = [p for p in text.split('\n') if p.startswith('**Given** (by name and place')]
    assert len(paras) == 1
    g = paras[0]
    b = _ints(_one(r'\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23', g, 'b'))
    assert len(b) == 23
    npv = _ints(_one(r'\*\*NP\(r\)\*\* = ([0-9, ]+) for r = 2, 4, …, 24', g, 'NP'))
    assert len(npv) == 12
    nu = _ints(_one(r'\*\*NU\(r\)\*\* = ([0-9, ]+) for r = 1, 3, …, 23', g, 'NU'))
    assert len(nu) == 12
    os_ = _ints(_one(r'\*\*os\(r\)\*\* = ([0-9, ]+) for r = 3, 5, …, 15', g, 'os'))
    assert len(os_) == 7
    o17, o19 = _one(r'os\(17\) = (\d+) and os\(19\) = (\d+)', g, 'os17')
    o21 = _one(r'os\(21\) = (\d+) \(trivial', g, 'os21')
    B = {r: b[r - 1] for r in range(1, 24)}
    NP = {2 * i + 2: npv[i] for i in range(12)}
    NU = {2 * i + 1: nu[i] for i in range(12)}
    OS = {2 * i + 3: os_[i] for i in range(7)}
    OS[17] = int(o17); OS[19] = int(o19); OS[21] = int(o21)
    return B, NP, NU, OS


def t24_table():
    """The printed table of T24: 61 rows; for each the five columns that the Rules give (the first number of a cell)."""
    lines = open(F_T24, encoding='utf-8').read().split('\n')
    head = [i for i, l in enumerate(lines) if l.startswith('| 3-split | equal sums | II other | III | N′ | row |')]
    assert len(head) == 1
    rows = {}
    i = head[0] + 2
    while lines[i].startswith('| ('):
        cells = [c.strip() for c in lines[i].split('|')[1:-1]]
        split = tuple(_ints(cells[0]))
        first = [int(re.match(r'(\d+)', c).group(1)) for c in cells[1:6]]
        two = [(';' in c) for c in cells[1:6]]
        rows[split] = (first, two)
        i += 1
    assert len(rows) == 61
    return rows


def t26_numbers():
    """J's NP(26..38) as T26's theorem has them, T26's seven X_I, b_I(18..24) and the odd triples of statement (I)."""
    text = open(F_T26, encoding='utf-8').read()
    a = text.index('**Theorem T26 (I) (no value for eighteen')
    z = text.index('**Theorem T26 (II) (with the values')
    st = text[a:z]
    J = _ints(_one(r'NP\(26\), …, NP\(38\) = ([0-9, ]+);', st, 'J'))
    assert len(J) == 7
    xs = _one(r'X_I\(26\) = (\d+), X_I\(28\) = (\d+), X_I\(30\) = (\d+), X_I\(32\) = (\d+), X_I\(34\) = (\d+), '
              r'X_I\(36\) = (\d+), X_I\(38\) = (\d+);', st, 'X_I')
    be = _ints(_one(r'b_I\(18\), b_I\(20\), b_I\(22\), b_I\(24\) = ([0-9, ]+)\.', st, 'b_I even'))
    assert len(be) == 4
    tri = re.findall(r'r = (\d+): (\d+), (\d+), (\d+)[;.]', st)
    odd = {int(r): (int(b), int(o), int(u)) for r, b, o, u in tri}
    assert sorted(odd) == list(range(19, 38, 2)), sorted(odd)
    o15, o17 = _one(r'every multiset of fifteen \(seventeen\) elements has at most (\d+) \((\d+)\) bad signings', st, 'os15')
    return ({26 + 2 * i: J[i] for i in range(7)}, {26 + 2 * i: int(xs[i]) for i in range(7)},
            {18 + 2 * i: be[i] for i in range(4)}, odd, int(o15), int(o17))


def r_U():
    """R's printed U(5), U(7), ..., U(39) and its counts of patterns."""
    text = open(F_R, encoding='utf-8').read()
    m = _one(r'U\(m\) for m = 5, 7, …, 39 \(`psi3_r\.py`, exact fractions\): ([0-9, ]+) \(from ([0-9, ]+) patterns\)', text, 'U')
    u = _ints(m[0]); c = _ints(m[1])
    assert len(u) == 18 and len(c) == 18
    return {5 + 2 * i: u[i] for i in range(18)}, {5 + 2 * i: c[i] for i in range(18)}


def sa_rows():
    """NP*(m) and NP°(m), m = 10, 12, ..., 200, of sa's table; its sha256 is checked."""
    raw = open(F_SA, 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == SA_SHA
    lines = raw.decode('utf-8').rstrip('\n').split('\n')
    head = lines[0].split('\t')
    i_m = head.index('m'); i_s = head.index('NP*(m)')
    cand = [i for i, h in enumerate(head) if h.startswith('NP° (without Lemma J, J′)')]
    assert len(cand) == 1
    i_c = cand[0]
    star, circ = {}, {}
    for l in lines[1:]:
        f = l.split('\t')
        m = int(f[i_m]); star[m] = int(f[i_s]); circ[m] = int(f[i_c])
    assert sorted(star) == list(range(10, 201, 2))
    return star, circ


if __name__ == '__main__':
    B, NP, NU, OS = t24_given()
    print('T24 Given b', B); print('NP', NP); print('NU', NU); print('os', OS)
    print('T24 table rows', len(t24_table()))
    print('T26', t26_numbers())
    print('R U', r_U())
    s, c = sa_rows()
    print('sa NP*', [(m, s[m]) for m in (10, 24, 26, 28, 40, 100, 200)])
    print('sa NP°', [(m, c[m]) for m in (10, 24, 26, 28, 40, 100, 200)])
