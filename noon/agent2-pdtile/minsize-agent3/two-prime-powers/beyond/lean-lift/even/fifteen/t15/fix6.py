s = open('mkpart3.py').read()
a = "rr = load('run-rows-52.out')\n"
assert s.count(a) == 1
add = r'''P('**Three more runs with two stricter assertions and one more family** (`test15b.py`, made from `test15.py` by `mk_test15b.py`; every assertion of `analyse15` stays; added: under (13,1,1) and heavy at 5, Y_11 ≠ ∅ only with N_11 = ∅ (the sharper half of (E11)); under (13,1,1) and heavy at 7, Y_7 = ∅ if u_1 or u_2 is a single element of 7 (the first sentence of (E7)). The family `nbr`: a multiset of the family `eq` with one, two or three residues changed at random, each modulo one prime power of the modulus.)'); P()
P('| run | family; moduli | multisets | with 3-split (13,1,1) | heavy at 5 with Y_11 ≠ ∅ | heavy at 7 with u_1 or u_2 a single element of 7 | with (i) to (vi) | with exactly 4654 | largest count | largest under (13,1,1) without (i) to (vi) | largest for another split | failures |'); P('|' + '---|' * 12)
for f in sorted(glob.glob('runb-*.out')):
    r = load(f); g = lambda x, d=0: r.get(x, d)
    assert g('with_i_to_vi') == g('with_4654') and r['failures'] == 0
    P('| `%s` | `%s`; %s | %d | %d | %d | %d | %d | %d | %d | %s | %s | %d |' % (os.path.basename(f), r['mode'], mods(r), r['multisets'], g('split_13_1_1'), g('heavy5_with_Y11'), g('heavy7_u_in_S7'), g('with_i_to_vi'), g('with_4654'), g('max_count'), g('max_count_13_1_1_without_i_to_vi', 'none met'), g('max_count_other_split', 'none met'), r['failures']))
P()
'''
s = s.replace(a, add + a)
open('mkpart3.py', 'w').write(s)
c = open('part-c.md').read()
def rep(old, new):
    global c
    assert c.count(old) == 1, old[:40]
    c = c.replace(old, new)
rep("`test15rows.py` with `run-rows-52.out` (the three columns of Lemma S),", "`test15rows.py` with `run-rows-52.out` (the three columns of Lemma S), `mk_test15b.py`, `test15b.py` with `runb-*.out` (two stricter assertions, the family of neighbours),")
rep("`fix3.py`, `fix4.py`, `fix5.py` (changes", "`fix3.py`, `fix4.py`, `fix5.py`, `fix6.py` (changes")
rep("after them the cross-check and the run on moduli with 121 or 169 ran side by side, then the small programs one at a time.", "after them the cross-check and the run on moduli with 121 or 169 ran side by side, then the run on the columns of Lemma S alone, then three runs of `test15b.py` side by side, and the small programs one at a time.")
open('part-c.md', 'w').write(c)
print('ok')
