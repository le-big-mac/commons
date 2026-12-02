"""R10104, after the referees' reports: the pieces of assemble.py that are new (imported by it): section 3.7 of part 3
(formed from the outputs of the revision), the list of the outputs that are older than a program or library they came
from (by the file times), and the assertions that hold the new sentences of the text against the outputs."""
import glob, os, re, time


def rd(f): return open(f).read()
def lines(f): return rd(f).rstrip('\n').split('\n')
def hms(f): return time.strftime('%H:%M:%S', time.gmtime(os.path.getmtime(f)))


def sources(o):
    if o.startswith('tp-') and 'R-' in o: return ['t_r10.py', 'a1010r.py', 'a1010p.py', 'a1010.py', 'fast10.py', 'r10lib.py', 't_pairs10.py', 't_top10.py']
    if o.startswith('tp-topplus'): return ['t_top10.py', 'a1010p.py', 'a1010.py', 'r10lib.py']
    if o.startswith('tp-') and 'plus' in o: return ['t_plus10.py', 't_pairs10.py', 'a1010p.py', 'a1010.py', 'r10lib.py']
    if o.startswith('tp-'): return ['t_pairs10.py', 'a1010.py', 'r10lib.py']
    if o.startswith('tr-'): return ['t_row24.py', 'cnt24.py', 't_pairs10.py', 'a1010.py', 'r10lib.py']
    if o.startswith('built10'): return ['t_built10.py', 'a1010.py', 'r10lib.py']
    if o == 'built24.out': return ['t_built24.py', 't_built10.py', 't_np.py', 'cnt24.py', 'a1010.py', 'r10lib.py']
    if o == 'best-8505.out': return ['cnt24.py', 'a1010.py', 'r10lib.py']
    if o.startswith('sg-'): return ['single24.py', 'cnt24.py', 'a1010.py', 'r10lib.py']
    if o.startswith('sgb-'): return ['single24b.py', 'cnt24.py', 'a1010.py', 'r10lib.py']
    if o == 'nbhd24.out': return ['nbhd24.py', 'single24b.py', 'cnt24.py', 'a1010.py', 'r10lib.py']
    if o == 'caselist.out': return ['a1010.py', 'r10lib.py']
    if o == 'caselist-plus.out': return ['a1010p.py', 'a1010.py', 'r10lib.py']
    if o.startswith('t_lib'): return ['t_lib.py', 'r10lib.py']
    if o == 't_np.out': return ['t_np.py']
    if o == 'rlist.out': return ['a1010r.py', 'a1010p.py', 'a1010.py', 'r10lib.py']
    if o.startswith('after10'): return ['t_after10.py', 'a1010r.py', 'a1010p.py', 'a1010.py', 'fast10.py', 'r10lib.py']
    if o == 'w14.out': return ['t_w14.py', 'r10lib.py']
    if o == 'after24.out': return ['t_after24.py', 'cnt24.py', 'a1010.py', 'r10lib.py']
    return None


def older():
    """the lines of the outputs that are older than one of their sources, and the counts held by them"""
    out = []; npairs = 0; nmult = 0; unknown = []
    for o in sorted(glob.glob('*.out')):
        if o.startswith('assemble'): continue
        s = sources(o)
        if s is None: unknown.append(o); continue
        late = [x for x in s if os.path.getmtime(x) > os.path.getmtime(o)]
        if late:
            first = lines(o)[0] if os.path.getsize(o) else ''
            m = re.match(r'family \S+, seed \d+: (\d+) (pairs|multisets)', first)
            if m and m.group(2) == 'pairs': npairs += int(m.group(1))
            if m and m.group(2) == 'multisets': nmult += int(m.group(1))
            out.append('- `%s` (%s) is older than %s' % (o, hms(o), ', '.join('`%s` (%s)' % (x, hms(x)) for x in late)))
    assert not unknown, unknown
    return out, npairs, nmult


def section37(P):
    P('**3.7 After the referees\' reports** (the programs `fast10.py`, `a1010r.py`, `t_after10.py`, `t_r10.py`, `t_w14.py`, `t_after24.py`, `asm_after.py`; run through the wrapper, one process at a time: `rlist.out` and `after10-small.out` as single runs, the others as one chain of runs launched by `chain5.sh` in the background; at the second looks this head ended "read by nobody": what the two referees read then is in part 0 and in the heads of the statements).\n')
    P('*Argument R as numbers* (`a1010r.py`, output `rlist.out`, whole; its second line is ASSERTED):\n')
    for l in lines('rlist.out'): P('- ' + l)
    P('')
    P("*What `a1010r.analyse_r` ASSERTS for every pair that it is given*: all assertions of `analyse` and of `analyse_plus`; in sub-case (iii): (R1) no signing of X is bad at a d = 3^v·e and not at e with j_X < v < j_Y, every signing of N′(Y) has at most 110 partners in step (b), and step (b) has at most 110·|N′(Y)| pairs; (R2) at every level above j_X at most 80 signings of X are bad, step (a) has at most 80 pairs for each signing of O\\*(Y) and each level from j_Y on at which it is bad, and for Y of 3-split (4,4,2), (7,3), (4,3,3) these (signing, level) number at most 32, 36, 36; (R3) for Y of 3-split (6,2,2): the bound of its sub-case, and the 32 partners of each signing of R_8(Y) (if v_6(X) < j_6(Y)) or the 32 partners of sum 0 of each signing of R_8(X) (if v_6(X) ≥ j_6(Y)); the two sharpenings of Lemma A1010⁺ (step (b) empty for (7,3) first with j_3 ≥ j_Y; 11240 + 110·|N′(Y)| for (6,2,2) twice in (iii)); the number of the pair's case by Argument R; and |Π| ≤ 11076 for every pair. The random runs with it are the families marked \"R\" in 3.3 (their last lines have the most partners of one signing of N′(Y) in step (b)). The steps (R1) to (R3) are asserted @@RCOUNT@@ (so worded after referee r10104b\'s second report, its change 1: \"in the runs marked R\" read as all the pairs of those runs).\n")
    P('*The referee\'s pairs, counted again by my counter* (`t_after10.py`; the tables by `fast10.py`, which finds candidates by a random form and holds every candidate against the whole matrix; held against the dense routine on the two classes of r1; the expectations are the referee\'s counts):\n')
    npair = 0
    for f in ('after10-small.out', 'after10-big.out'):
        for l in lines(f):
            if re.match(r'(r\d|q\d|s\d): ', l):
                assert '(the referee\'s count' in l and 'NOT MET' not in l, l
                P('- ' + re.sub(r'X = \[[^\]]*\], Y = \[[^\]]*\]: ', '', l)); npair += 1
    assert npair == 6
    big = rd('after10-big.out'); small = rd('after10-small.out')
    for key, s in (('r8', '|Pi| = 11076 '), ('q8', '|Pi| = 11028 '), ('r1', '|Pi| = 10956 '), ('r2', '|Pi| = 10996 '), ('r4', '|Pi| = 11044 '), ('s4', '|Pi| = 11008 ')):
        l = [x for x in lines('after10-big.out') + lines('after10-small.out') if x.startswith(key + ':')]; assert len(l) == 1 and s in l[0], key
    for key, part in (('r1', '[50, 50]'), ('r2', '[70, 70]'), ('r4', '[94, 94]'), ('r8', '[110, 110]'), ('q8', '[118, 118]'), ('s4', '[104, 104]')):
        l = [x for x in lines('after10-big.out') + lines('after10-small.out') if x.startswith(key + ':')]; assert part in l[0], key
    P('')
    P('*Referee r10104b\'s bound for the weight* (`t_w14.py`, output `w14.out`, whole):\n')
    for l in lines('w14.out'): P('- ' + l)
    assert 'the largest weight is 6720 (ASSERTED)' in rd('w14.out') and 'the largest weight is 6624 (ASSERTED)' in rd('w14.out') and '= 6960 if N_5 is not empty' in rd('w14.out') and '= 14498' in rd('w14.out')
    P('')
    P('*The referees\' multisets of twenty-four elements, counted again over all signings by my counter* (`t_after24.py`, output `after24.out`, whole; all assertions of `cnt24.row`; |III°| ≤ 6·|Π⁻(X, Y)| ASSERTED; the expectations are the referees\' counts):\n')
    a24 = lines('after24.out')
    for l in a24:
        P('- ' + l)
        assert 'NOT MET' not in l
    assert sum(1 for l in a24 if ': MET' in l) == 6 and sum(1 for l in a24 if l.startswith(('c1 ', 'c5 ', 'c7 '))) == 3
    def one(key): 
        x = [l for l in a24 if l.startswith(key)]; assert len(x) == 1, key; return x[0]
    for key, ss in (('n3 ', ['3185244 bad signings on Z_467775', "S' 6736 ", 'III° 65136 ', "N' 27616;", 'modulo 5: [14, 4, 2, 2, 2]']),
                    ('n2 ', ['3185236 bad signings on Z_42525', "N' 27608;"]), ('n1 ', ['3183700 bad signings on Z_8505', "N' 26072;"]),
                    ('the lift of r1', ['III° 65496 ', '|Pi(X, Y)| = 10956,', '|Pi^-(X, Y)| = 10916,', "N' 23760;"]),
                    ('h1 ', ["N' 28872;", 'III° 65136 ', '|Pi(X, Y)| = 10888,', 'modulo 5: [6, 6, 4, 4, 4]']),
                    ('h2 ', ["N' 25344;", 'III° 65376 ', 'modulo 5: [12, 4, 4, 2, 2]']),
                    ('c1 ', ['modulo 5: [12, 6, 2, 2, 2]']), ('c5 ', ['modulo 5: [12, 6, 2, 2, 2]']), ('c7 ', ['modulo 5: [9, 9, 2, 2, 2]'])):
        for s in ss: assert s in one(key), (key, s)
    P('')
    P('*Outputs that are older than a program or library that they came from* (referee r10104b\'s change 4; formed by `asm_after.py` from the file times, UTC, of 2 December 2026, with the programs that each output\'s program loads):\n')
    old, npairs, nmult = older()
    for l in old: P(l)
    P('')
    P('These outputs hold %d of the pairs of classes of 3.3 and %d of the multisets of 3.4 (%d with `tr-liftsmall-21.out`, of which the next sentences speak). `caselist.out` is quoted in 3.3: its program loads `r10lib.py`, but the list uses no routine of it. What changed after them: `r10lib.py` got the sparse routine `lmatrix` (the dense routine, which `t_pairs10.py` uses, did not change); `cnt24.py` got the two assertions on single signings (3.4), and `t_row24.py` a sentence of its head. `tr-liftsmall-21.out` is not in the list by its file time, but its run was begun before `cnt24.py` and `t_row24.py` changed (the referee\'s observation; the file time of an output is the end of its run), so it too ran without the two assertions. `best-8505.out` and the two `built10-first-run…` files are not quoted in this part. Every other output is younger than its program and its libraries.\n' % (npairs, nmult, nmult + int(re.match(r'family \S+, seed \d+: (\d+) multisets', lines('tr-liftsmall-21.out')[0]).group(1))))
