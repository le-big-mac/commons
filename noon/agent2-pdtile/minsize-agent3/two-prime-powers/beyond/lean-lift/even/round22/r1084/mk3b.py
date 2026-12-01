"""R1084: the blocks of part 3: lines of the outputs, cut or put together from their numbers by pattern; no number is typed."""
import re, glob, os


def block(title, lines):
    print(title); print(); print('```')
    for x in lines: print(x)
    print('```'); print()


def pieces_lines(f, classes=False):
    """one line for each multiset of an output of pieces22.analyse"""
    out = []
    for chunk in open(f).read().split('== ')[1:]:
        head = chunk.split('\n')[0]
        name = re.sub(r' \[[^\]]*\]', '', head).strip()
        name = re.sub(r'pairs on Z_8505: +pairs on Z_93555:', '', name).strip()
        tot = re.search(r'bad signings: (\d+) of (\d+); first bad at: ([^\n]*)', chunk)
        pc = re.search(r"\|T\| = (\d+), \|S'\| = (\d+), .*?\|W\| = \|III minus \(F_0 u N'\)\| = (\d+), \|N'\| = (\d+)", chunk)
        line = '%s: %s bad signings; E %s, S\' %s, III° %s, N\' %s' % (name, tot.group(1), pc.group(1), pc.group(2), pc.group(3), pc.group(4))
        if classes:
            cl = re.findall(r'   classes modulo (\d+): (\[[^\]]*\])', chunk)
            line = line.replace(name + ':', name + ' pairs at ' + re.findall(r'\[[^\]]*\]', head)[-1] + ':', 1)
            line += '; classes ' + ', '.join('modulo %s %s' % c for c in cl) + '; first bad at: ' + tot.group(3)
        out.append(line)
    return out


def lines(f, cut=330):
    return [x[:cut] for x in open(f).read().split('\n') if x.strip()]


def search_lines(f):
    s = open(f).read().split('\n')
    k = [re.sub(r'; best per modulus:$', '', x) for x in s if x.startswith('K ')]
    b = [x for x in s if x.startswith('best count of each start')]
    return ['%s: %s; %s' % (f, k[0], b[0])]


def largest_line(f):
    s = open(f).read()
    first = s.split('\n')[0]
    vals = dict(re.findall(r'largest (\w+) met: (\d+)', s))
    names = [('total', 'in all'), ('IIIo', 'III°'), ('S', 'S\''), ('SX', 'S_X'), ('SY', 'S_Y'), ('SZD', 'S_Z u D'), ('Np', 'N\''), ('SandN', 'S\' u N\'')]
    return [first, '   largest values met (each over the run, not together): ' + ', '.join('%s %s' % (lab, vals[k]) for k, lab in names if k in vals)]


def w8_lines(f):
    s = [x for x in open(f).read().split('\n') if x.strip()]
    rows = [x.split(' | ') for x in s[2:] if ' | ' in x]
    return [s[0], '   largest |W(Y)| met, of its bound, by the 3-split of Y (those with a bound above 0; for the five others 0 was met): ' + '; '.join('%s: %s of %s' % (r[0], r[3], r[4]) for r in rows if r[4] != '0')]


def first_blocks():
    block('`build2.py` (output `build2.out`; the planner\'s best multiset of the row on Z_8505 with the levels of its 3-tree changed):', pieces_lines('build2.out'))
    block('The searches (`annealpairs.py 11 SEED SECONDS 30000 BEAT 5,4,2 MODULI`, the coordinator\'s program, unchanged; eleven pairs with five, four, two pairs in the classes 0, 1, 2 modulo 3; of each output its summary lines; every best count was recounted exactly by that program, "EQUAL") and `lvl1.py` (the planner\'s multiset modulo 105):', sum([search_lines(f) for f in ('a105-71.out', 'a-other-72.out', 'a105-74.out') if os.path.exists(f)], []) + [x[:260] for x in open('a-other-72.out').read().split('\n') if x.startswith('   Z_1155')] + lines('lvl1.out', 260))
    block('`lift.py` (outputs `lift-105.out`, `lift-105b.out`; the first search\'s two multisets with 814872 and the second search\'s multiset with 814880, reduced modulo 105, under the 3-tree j_X = 2 < j_Y = 3 < j_6 = 4; ten, ten and four placings of the pairs):', [x[:300] for f in ('lift-105.out', 'lift-105b.out') for x in open(f).read().split('\n') if x.strip() and 'best lift' not in x])
    block('`build3.py`, `build5.py` (outputs `build3-93555.out`, `build5-93555.out`; (a) the planner\'s multiset re-levelled, (b) the first lift of the first search, (c) the lift of the second search\'s multiset; each on Z_93555 with its pairs in eleven different classes modulo 11):', pieces_lines('build3-93555.out', classes=True) + pieces_lines('build5-93555.out', classes=True))
    block('The second counts, by my own criterion (`count2.py`, and `count2b.py`, the same with half the rows; outputs `count2.out`, `count2-c.out`, `count2b-8505.out`, `count2b-93555a.out`, `count2b-93555b.out`, `count2b-93555c.out`):', [re.sub(r' of 4194304 \(second count, my criterion\); first bad at.*$', '', x) for f in ('count2.out', 'count2-c.out', 'count2b-8505.out', 'count2b-93555a.out', 'count2b-93555b.out', 'count2b-93555c.out') for x in lines(f, 600)])


def other_blocks():
    block('`t_cross.py` (output `t_cross.out`):', lines('t_cross.out', 200))
    block('`hc.py` (output `hc.out`; its lines cut at 190 characters):', lines('hc.out', 190))
    block('`t_named.py` (output `t_named.out`; built pairs for the case (C3′) and its neighbours) and `t_pairs3.py` (output `t_pairs-b1-41.out`; the family made for the largest |Π| with N′(X) ≠ ∅):', [re.sub(r'   \(Z_405, X = .*$', '', x)[:330] for x in open('t_named.out').read().split('\n') if x.strip()] + lines('t_pairs-b1-41.out', 420)[:2])
    block('`t_w8.py` (outputs `t_w8-42.out`, `t_w8-43.out`; Fact W8 on eight elements alone; the second run with the assertion of Remark W):', w8_lines('t_w8-42.out') + w8_lines('t_w8-43.out'))
    block('`t_n12.py`, `t_n12b.py` (outputs `t_n12-61.out`, `t_n12b.out`; twelve elements):', lines('t_n12-61.out', 400)[:1] + lines('t_n12b.out', 400))
    block('`t_s.py` (outputs `t_s-named.out`, `t_s-vec-51.out`; level 1, Z_15 and Z_105):', lines('t_s-named.out', 300) + largest_line('t_s-vec-51.out'))
    block('`t_row.py` (outputs `t_row-rec-21.out`, `t_row-pool-22.out`, `t_row-odd-23.out`, `t_row-m25-24.out`; twenty-two elements with their 3-trees):', sum([largest_line(f) for f in sorted(glob.glob('t_row-*.out'))], []))


if __name__ == '__main__':
    first_blocks(); other_blocks()
