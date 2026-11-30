def sub(p, old, new, cnt=1):
    t = open(p).read(); assert t.count(old) == cnt, (p, old[:50], t.count(old)); open(p, 'w').write(t.replace(old, new))
sub('met864.py', "pl = open('t-pairs-2.out').read()", """ex = Counter(); least = 99; structs = 0; complete = 0
for f in ('t-exh14-A.out', 't-exh14-B.out', 't-exh14-C.out', 't-exh14-D.out'):
    for line in open(f):
        line = line.rstrip()
        if line.startswith('structure of 7'):
            structs += 1; complete += 'ALL assignments' in line
        m = re.match(r'^   (.*): (\\d+)$', line)
        if m:
            k = m.group(1).strip()
            if k.startswith('least size'): least = min(least, int(m.group(2)))
            elif k.startswith('largest'): ex[k] = max(ex[k], int(m.group(2)))
            else: ex[k] += int(m.group(2))
t.append("- Statement N14⁺⁺ **exhaustively on Z_35** (`exh14.py`): %d structures of 7 with seven occupied classes (all partitions of fourteen into seven parts), %d of them gone through completely; %d multisets of fourteen elements (one from each orbit of the affine maps of Z_5 and of the permutations of the classes of 7 of equal size); M1 asserted on %d of them (no live level of 5), M2 on %d (five classes of at most five; largest |N′| among them: %d); %d have a class of six or more, and %d of those have a signing of N′ that is neither bad at 5 nor of fourteen equal signs; the least size of the largest class modulo 5 among those is %d. So on Z_35 a signing of N′ outside N_5 and outside the two signings with fourteen equal signs occurs only beside a class of six or more: this is (ii) and (iii) for one level of 5 and of 7, on every such multiset." % (structs, complete, ex['multisets counted (one from each orbit)'], ex['without a live level of 5 (M1 asserted)'], ex['with five classes of at most five (M2 asserted)'], ex["largest |N'| among them"], ex['with five classes, one of six or more (M2 says nothing)'], ex["of them with a signing of N' neither bad at 5 nor of fourteen equal signs"], least))
pl = open('t-pairs-2.out').read()""")
sub('part3.tpl', "7. `test864.py pairs 2 240`", """6b. `exh14.py 840 …`, four runs, outputs `t-exh14-A.out` to `t-exh14-D.out`: **Statement N14⁺⁺ exhaustively on Z_35**: for each of the fifteen partitions of fourteen into seven parts as the sizes of the classes modulo 7 (so that the fourteen are one full group at level 1 of 7), every way to give the elements residues modulo 5, one from each orbit of the affine maps of Z_5 and of the permutations of the classes of 7 of equal size; M1 and M2 asserted for each (the first lines of the fifteen structures):

@@t-exh14-A.out@@^structure
@@t-exh14-B.out@@^structure
@@t-exh14-C.out@@^structure
@@t-exh14-D.out@@^structure

7. `test864.py pairs 2 240`""")
sub('part3.tpl', "- For every multiset A of fourteen elements met (the X ∪ Y of each B on Z_(3m); those of the mode `n14`) (function `check14`):", "- For every multiset A of fourteen elements met (the X ∪ Y of each B on Z_(3m); those of the mode `n14`; and, with the same two assertions in `exh14.py`, every multiset of fourteen elements on Z_35 that meets all seven classes modulo 7) (function `check14`):")
print('ok')
