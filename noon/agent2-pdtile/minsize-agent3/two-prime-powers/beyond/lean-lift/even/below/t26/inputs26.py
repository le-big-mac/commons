# inputs26.py : every number that the table takes from a text is read here FROM THAT TEXT by program
# (exact integers; no number is typed).  Each reader asserts that it found exactly one place.
import re
from fractions import Fraction

BASE = '/home/agent3/lean/lift-check/even/'
T24 = BASE + 'round24e/t24/result.final.md'
RTXT = BASE + 'below/r/result.final.md'
JTXT = BASE + 'below/j/result.final.md'
J24 = BASE + 'round24e/j24/result.final.md'
J18 = BASE + 'roundj/j18/result.final.md'
J20 = BASE + 'roundj/j20/result.final.md'
J22 = BASE + 'roundj/j22/result.final.md'


def text(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def one(pattern, s, flags=0):
    found = re.findall(pattern, s, flags)
    assert len(found) == 1, (pattern, len(found))
    return found[0]


def ints(s):
    return [int(t) for t in s.replace(' ', '').split(',')]


def t24_given():
    """b(1..23), NP(2..24 even), NU(1..23 odd), os(3..21 odd) of the paragraph "Given" of T24's part 1."""
    s = text(T24)
    par = one(r'\n(\*\*Given\*\* \(by name and place; part 4 says what I read of each\)\.[^\n]*)\n', s)
    bl = ints(one(r'\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23 ', par))
    assert len(bl) == 23
    b = {r: bl[r - 1] for r in range(1, 24)}
    npl = ints(one(r'\*\*NP\(r\)\*\* = ([0-9, ]+) for r = 2, 4, …, 24 ', par))
    assert len(npl) == 12
    NP = {2 * i + 2: npl[i] for i in range(12)}
    nul = ints(one(r'\*\*NU\(r\)\*\* = ([0-9, ]+) for r = 1, 3, …, 23 ', par))
    assert len(nul) == 12
    NU = {2 * i + 1: nul[i] for i in range(12)}
    osl = ints(one(r'\*\*os\(r\)\*\* = ([0-9, ]+) for r = 3, 5, …, 15 ', par))
    assert len(osl) == 7
    os_ = {2 * i + 3: osl[i] for i in range(7)}
    os_[17] = int(one(r'os\(17\) = ([0-9]+) and os\(19\) = [0-9]+ ', par))
    os_[19] = int(one(r'os\(17\) = [0-9]+ and os\(19\) = ([0-9]+) ', par))
    os_[21] = int(one(r'os\(21\) = ([0-9]+) \(trivial', par))
    return b, NP, NU, os_


def t24_table():
    """The 61 rows of the table of T24's Theorem A24: split -> (equal sums, II other, III, N', row);
    where a cell holds two numbers ("a; b †"), the first (the Rules' number)."""
    s = text(T24)
    start = s.index('| 3-split | equal sums | II other | III | N′ | row | row + 2704156 | |')
    end = s.index('So **50 of the 61 first splits are closed')
    rows = {}
    for line in s[start:end].split('\n'):
        if not line.startswith('| ('):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        split = tuple(int(t) for t in cells[0].strip('()').split(','))

        def first(c):
            return int(c.split(';')[0].strip())
        rows[split] = tuple(first(c) for c in cells[1:6])
    assert len(rows) == 61, len(rows)
    return rows


def r_u_list():
    """U(m), m = 5, 7, ..., 39, and the numbers of patterns, as R's Statement 3 prints them."""
    s = text(RTXT)
    m = re.findall(r'U\(m\) for m = 5, 7, …, 39 \(`psi3_r\.py`, exact fractions\): ([0-9, ]+) \(from ([0-9, ]+) patterns\)', s)
    assert len(m) == 1
    u = ints(m[0][0])
    cnt = ints(m[0][1])
    assert len(u) == 18 and len(cnt) == 18
    return {5 + 2 * i: u[i] for i in range(18)}, {5 + 2 * i: cnt[i] for i in range(18)}


def r_odd_largest():
    """The largest rows for m = 5, ..., 23 as R's part 0 prints them (item 2)."""
    s = text(RTXT)
    lst = ints(one(r'the largest rows for m = 5, …, 23 are ([0-9, ]+), never below the exact', s))
    assert len(lst) == 10
    return {5 + 2 * i: lst[i] for i in range(10)}


def j_np():
    """NP(26), ..., NP(38): the row of even numbers of the table under J's (J3)."""
    s = text(JTXT)
    line = one(r'\n(  \| \*\*2·⌊0\.0046355·2\^\(m−1\)⌋\*\* \|[^\n]*)\n', s)
    cells = [c.strip().strip('*') for c in line.strip().strip('|').split('|')]
    vals = [int(c) for c in cells[1:]]
    assert len(vals) == 7
    head = one(r'\n(  \| m \| 26 \| 28 \| 30 \| 32 \| 34 \| 36 \| 38 \|)\n', s)
    assert head
    return {26 + 2 * i: vals[i] for i in range(7)}


def j_np_formula(m):
    """2*floor(0.0046355*2^(m-1)) in exact arithmetic (the formula of (J3))."""
    return 2 * ((46355 * 2 ** (m - 1)) // 10 ** 7)


def joined_values():
    """The numbers of bad signings in the last sentences of Theorems J24, J18, J20, J22 (heads read by program)."""
    out = {}
    for name, path, r, tot in (('J24', J24, 24, 2 ** 24), ('J18', J18, 18, 2 ** 18), ('J20', J20, 20, 2 ** 20),
                               ('J22', J22, 22, 2 ** 22)):
        s = text(path)
        head = one(r'\n(\*\*Theorem ' + name + r'\.\*\* [^\n]*)\n', s)
        v = int(one(r'Then at most ([0-9]+) of the ' + str(tot) + r' signings of B are bad', head))
        last = one(r'(So, given the same, β\(' + str(r) + r'\) = [0-9/ =]+[0-9])\.', head)
        out[r] = (v, head, last)
    return out


if __name__ == '__main__':
    b, NP, NU, os_ = t24_given()
    print('T24 Given b:', b)
    print('T24 Given NP:', NP)
    print('T24 Given NU:', NU)
    print('T24 Given os:', os_)
    tab = t24_table()
    print('T24 table rows:', len(tab), 'first', list(tab.items())[:3])
    u, cnt = r_u_list()
    print('R U:', u)
    print('R odd largest:', r_odd_largest())
    jn = j_np()
    print('J NP:', jn, 'formula agrees:', all(j_np_formula(m) == v for m, v in jn.items()))
    jv = joined_values()
    for r in jv:
        print(r, jv[r][0], '|', jv[r][2], '| head length', len(jv[r][1]))
