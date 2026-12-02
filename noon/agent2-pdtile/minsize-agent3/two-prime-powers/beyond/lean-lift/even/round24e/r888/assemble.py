"""Role R888.  Puts result.md together from the parts, copying lines and numbers from the output files.
Markers:  @@FILE:name@@  @@GREP:regex:file@@  @@GREPN:n:regex:file@@  @@COUNT:regex:file@@  and named values."""
import re, sys, subprocess, os
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
def rd(name): return open(D + name).read()
CAP = 0
def box(lines, short):
    lines = [l.rstrip() for l in lines]
    if CAP: lines = [l if len(l) <= CAP else l[:CAP] + ' …' for l in lines]
    if short and len(lines) > 6: return f'(a box of {len(lines)} lines of output: in `result.md`)'
    return '```\n' + '\n'.join(lines) + '\n```'
vals = {}
v = 3 * 118 * 59
vals['V118S'] = v; vals['V118T'] = 396162 + 57248 + v + 30928; vals['V118ROOM'] = 501954 - 396162 - 57248 - v; vals['V118NH'] = 396162 + 57248 + v + 17440
g = rd('s888g-118.out')
m = re.search(r'ASSERTED: \(G1\) at most (\d+) <= (\d+)', g); assert m and int(m.group(2)) == v; vals['V118G1'] = int(m.group(1))
m = re.search(r'\(G2\).*largest W: (\d+)', g); vals['V118G2'] = int(m.group(1))
# the seven lists of (V4): asserted against N24 (b)
from s888 import HEAVY
above = [L for L, nb in HEAVY if nb > vals['V118ROOM']]
assert above == [(6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2), (6,6,6,4,2), (8,6,4,4,2), (12,4,4,2,2), (10,6,4,2,2)], above
assert vals['V118T'] > 501954 and vals['V118NH'] <= 501954
d = rd('d11.out')
m = re.search(r"best: the pairs \((\d+), (\d+)\) of D0 share the class; fast count (\d+) , EXACT (\d+)", d); assert m
d11 = int(m.group(4)); out11 = d11 - 2704156
m2 = re.search(r"D0 with 11 \(the best choice\): Z_(\d+)", d); n11 = int(m2.group(1))
blk = d[d.index('D0 on Z_14175'):]
assert 'total bad 3190822; outside F_0 486666 ; E 396162, S\' 6280' in blk and "III \\ F_0 57248, N'(B) 26976; sum of the four 486666" in blk, blk[:600]
if d11 > 3190822:
    vals['D11LINE'] = f'With a level of 11 beside it (the same pairs on Z_{n11} = Z_(81·25·7·11), (4,2^10) modulo 11: the best of the 66 choices of the two pairs that share a class) the count is **{d11}** ({out11} outside F_0; exact, `d11.py`), {d11 - 3189390} above the map\'s multiset.'
    vals['D11SHORT'] = f'With (4,2^10) at 11 beside it, on Z_{n11}: {d11} ({out11} outside "sum 0").'
    vals['LOW'] = out11
else:
    vals['D11LINE'] = f'A level of 11 beside it ((4,2^10) modulo 11, on Z_{n11}; all 66 choices of the two pairs that share a class) adds nothing: the best count is {d11} (`d11.py`).'
    vals['D11SHORT'] = f'A level of 11 ((4,2^10)) adds nothing to it ({d11} at best).'
    vals['LOW'] = 486666
walks = {}
for mo in 'ABCDEFG':
    t = rd(f'walk{mo}-2.out'); m = re.search(r'largest count met (\d+) \(start (\d+)\)', t); assert m, mo
    walks[mo] = (int(m.group(1)), int(m.group(2))); assert ('nothing above the start' in t) == (walks[mo][0] == walks[mo][1])
assert walks['A'][1] == walks['B'][1] == walks['C'][1] == 3189390 and walks['D'][1] == walks['E'][1] == walks['F'][1] == 3190822 and walks['G'][1] == 3190830
if all(a == b for a, b in walks.values()):
    vals['WALKLINE'] = 'The walks of part 3 (7) (moves of single elements; second digits of 5 and of 7) met nothing above D0 from D0, nothing above 3190830 from D0 with 11, and nothing above 3189390 from the map\'s multiset.'
    vals['WALKSHORT'] = 'Walks by moves of single elements, also with second digits of 5 and of 7, from D0, from D0 with 11 and from the map\'s multiset met nothing above their starts (part 3 (7)).'
else:
    up = ', '.join(f'walk {mo}: {a} from {b}' for mo, (a, b) in walks.items() if a > b)
    vals['WALKLINE'] = f'The walks of part 3 (7) (moves of single elements; second digits of 5 and of 7) met counts above their starts ({up}; fast counts, with the exact recount of the end in part 3 (7)).'
    vals['WALKSHORT'] = f'Walks by moves of single elements met counts above their starts ({up}): part 3 (7).'
bestend = 0
for mo in 'ABCDEFG':
    for m in re.finditer(r'END above the start, exact recount (\d+)', rd(f'walk{mo}-2.out')): bestend = max(bestend, int(m.group(1)))
if bestend - 2704156 > vals['LOW']:
    vals['LOW'] = bestend - 2704156
    vals['WALKLINE'] += f' **The largest exact count of an end is {bestend} ({bestend - 2704156} outside F_0), above D0 and above D0 with 11: the multiset is in part 3 (7).**'
    vals['WALKSHORT'] += f' The largest exact count of an end: {bestend}.'
m = re.search(r"largest \|N'\| of a union that is not large (\d+)", rd('battery-5.out')); nl = int(m.group(1))
for name in ('built888.out', 'd11.out', 'srchs-7-first.out', 'srchs-11.out', 'srchs2-13.out'):
    for mm in re.finditer(r"unions A_12, A_13, A_23: \|N'\| \[(\d+), (\d+), (\d+)\], large lists \[(.*?)\]; pairs", rd(name)):
        ns = [int(mm.group(q)) for q in (1, 2, 3)]; lg = re.findall(r'None|\([^)]*\)', mm.group(4)); assert len(lg) == 3, mm.group(0)
        for x, l in zip(ns, lg):
            if l == 'None': nl = max(nl, x)
vals['NOTLARGE'] = nl; assert nl <= 96
snl = 0
for name in ('built888.out', 'd11.out', 'srchs-7-first.out', 'srchs-11.out', 'srchs2-13.out'):
    L = rd(name).splitlines()
    for i, l in enumerate(L):
        mm = re.search(r"E 396162, S' (\d+) \(T_1", l)
        if mm:
            un = [x for x in L[i:i + 4] if 'unions A_12' in x]; assert len(un) == 1
            if 'large lists [None, None, None]' in un[0]: snl = max(snl, int(mm.group(1)))
vals['SNOLARGE'] = snl
mm = re.search(r"largest \|S'\| of a multiset without a large union: (\d+)", rd('battery-5.out')); assert mm
vals['SNOLARGE'] = max(snl, int(mm.group(1)))
m = re.search(r"largest \|N'\| of one that is not large: (\d+)", rd('u16test-6.out')); vals['NOTLARGE16'] = int(m.group(1)); assert vals['NOTLARGE16'] <= 96
s5 = []
for line in rd('s5max.out').splitlines():
    mm = re.match(r'\((\d+(?:, \d+)*)\) \| (\d+) \| (\d+) \| (\d+) \|', line)
    if mm: s5.append((tuple(int(x) for x in mm.group(1).split(', ')), int(mm.group(4))))
assert [L for L, v in s5] == [L for L, nb in HEAVY]
sums = [nb + v for (L, nb), (L2, v) in zip(HEAVY, s5)]
vals['S5LIST'] = ', '.join(str(v) for L, v in s5); vals['S5SUMS'] = ', '.join(str(x) for x in sums)
assert max(v for L, v in s5) == 6272 and max(sums) == 33256 == 26984 + 6272 and sorted(sums)[-2] == 31824 and sums[8] == 33256 and HEAVY[8][0] == (16, 2, 2, 2, 2)
assert 396162 + 57248 == 453410 and 453410 + 33256 == 486666 and 486674 - 486666 == 8 and 486674 - (453410 + 31824) == 1440
rows = ['| walk | counts | moves that raised the count | moves that left it equal | largest count met | start |', '|---|---|---|---|---|---|']
for mo in 'ABCDEFG':
    m = re.search(r'walk (.): seed (\d+), (\d+) counts in (\d+) s; moves that raised the count (\d+), moves that left it equal (\d+); largest count met (\d+) \(start (\d+)\)', rd(f'walk{mo}-2.out')); assert m and m.group(1) == mo
    rows.append(f'| {mo} | {m.group(3)} | {m.group(5)} | {m.group(6)} | {m.group(7)} | {m.group(8)} |')
vals['WALKTABLE'] = '\n'.join(rows)
vals['START'] = rd('start-time.txt').strip()
vals['END'] = subprocess.run(['date', '-u', '+%H:%M'], capture_output=True, text=True).stdout.strip()
vals['DAY'] = subprocess.run(['date', '-u', '+%-d %B %Y'], capture_output=True, text=True).stdout.strip()
vals['REVSTART'] = rd('start-revision.txt').strip()
mm = re.search(r'and (\d\d:\d\d) UTC \(by command, when the revised text was put together\)', rd('result.as-at-second-look.md')); vals['REVEND'] = mm.group(1)
vals['LASTSTART'] = rd('start-last.txt').strip(); vals['LASTEND'] = vals['END']
assert 'and 06:09 UTC (by command, when the text was put together)' in rd('result.as-returned.md')
def fill(text, short):
    def f_file(m): return box(rd(m.group(1)).splitlines(), short)
    def f_grep(m):
        rx = re.compile(m.group(1).replace('\\|', '|')); return box([l for l in rd(m.group(2)).splitlines() if rx.search(l)], short)
    def f_grepn(m):
        n = int(m.group(1)); rx = re.compile(m.group(2)); L = rd(m.group(3)).splitlines(); out = []
        for i, l in enumerate(L):
            if rx.search(l): out += L[i:i + n + 1]
        assert out; return box(out, short)
    def f_count(m):
        rx = re.compile(m.group(1)); return str(sum(1 for l in rd(m.group(2)).splitlines() if rx.search(l)))
    text = re.sub(r'@@FILE:([^@:]+)@@', f_file, text)
    text = re.sub(r'@@GREPN:(\d+):([^@]+?):([^@:]+)@@', f_grepn, text)
    text = re.sub(r'@@GREP:([^@]+?):([^@:]+)@@', f_grep, text)
    text = re.sub(r'@@COUNT:([^@]+?):([^@:]+)@@', f_count, text)
    for k, val in vals.items(): text = text.replace('@@' + k + '@@', str(val))
    assert '@@' not in text, text[text.index('@@') - 80:text.index('@@') + 80]
    return text
parts = [rd('head.md'), rd('part1.md'), rd('part2.md'), rd('part3.md'), rd('part4.md')]
full = '\n'.join(fill(p, False) for p in parts)
open(D + 'result.md', 'w').write(full)
print('result.md', len(full), 'characters; put together at', vals['END'], 'UTC (the short form for the message is no longer made: message.as-returned.md is the message as returned)')
# ---- the numbers of the text against the output files and against arithmetic
def has(num, name): assert re.search(r'(?<![0-9])' + str(num) + r'(?![0-9])', rd(name)), (num, name)
for num in (498162, 484674, 498594, 9680, 216243): has(num, 's888.out')
for num in (498162, 498018, 497034, 496290, 496170, 495786, 495450, 494850, 494218, 494490, 494378, 494330, 493930): has(num, 's888.out')
for num in (11232, 11712, 6624, 5684, 64295, 13630, 18035, 4495, 4608, 3456, 13824): has(num, 's888g.out')
for num in (57248, 49952, 35968, 18944, 52640, 39200, 121287375, 4492125, 103161709, 729, 91125, 55712): has(num, 'g888.out')
for num in (1224, 7232, 3189390, 904, 30920, 6272): has(num, 'built888.out')
for num in (31200, 29768): has(num, 's5max.out')
for num in (326, 353, 405, 2350, 4780, 6085, 8100, 11845, 12152, 12854, 13290, 13935, 3190822): has(num, 'walkD-2.out')
for num in (3190822, 6280, 26976, 486666): has(num, 'd11.out')
assert 396162 + 57248 + 13824 + 30928 == 498162 and 2704156 + 498162 == 3202318 and 501954 - 498162 == 3792 and 3206110 - 3202318 == 3792
assert 396162 + 57248 + 9680 + 26984 == 490074 and 396162 + 57248 + 27744 + 30928 == 512082 and 396162 + 97856 + 13824 + 30928 == 538770
assert 501954 - 396162 - 57248 - 27744 == 20800 and 3190822 - 3189390 == 1432 and 3206110 - 3190822 == 15288 and 3190822 - 2704156 == 486666
assert 2 * (56 ** 3 + 28 ** 3 + 8 ** 3 + 1) == 396162 and 8 * 70 * 70 + 8 * 24 * 70 + 8 * 24 * 24 == 57248 and 3 * 96 * 48 == 13824 and 3 * 136 * 68 == 27744
assert 1224 + 1224 + 7232 == 9680 and 5760 + 864 == 6624 and 6624 + 4608 == 11232 and 2 * 56 * 56 == 6272 and 22880 + 2048 + 6272 == 31200
assert 396162 + 57248 + 13824 + 17440 == 484674 and 484674 < 486666
print('assemble: the numbers of the text were found in the output files or recomputed (asserted)')
for num in (3190830, 26984, 486674): has(num, 'd11.out')
for name in ('srchs-7-first.out', 'srchs-11.out'):
    t = rd(name); assert "largest S' met 6272" in t and not re.search(r"largest S' met (?!6272)", t), name
for z in ('Z_105', 'Z_1155'): assert z in rd('srchs-7-first.out')
for z in ('Z_525', 'Z_735', 'Z_1365'): assert z in rd('srchs-11.out')
print('assemble: done')
for mo in 'BF':
    m = re.search(r'walk (.): seed (\d+), (\d+) counts in (\d+) s; moves that raised the count (\d+), moves that left it equal (\d+);', rd(f'walk{mo}-2.out'))
    assert m and m.group(3) == m.group(6) and m.group(5) == '0', mo
print('assemble: walks B and F: every move left the count equal (asserted)')
# ---- the numbers of the revision (after the reports)
B0 = 396162 + 57248
assert B0 + 3 * 102 * 51 + 30928 == 499944 and 2 * 6018 + 5202 == 17238 and B0 + 17238 + 30928 == 501576 and 501954 - 501576 == 378
assert 118 * 59 == 6962 and min(118 * 51, 102 * 59) == 6018 and 102 * 51 == 5202 and 6962 + 2 * 6018 == 18998 and B0 + 18998 + 29056 == 501464 and B0 + 18998 + 24868 == 497276
assert 3 * 118 * 59 == 20886 and B0 + 20886 + 24868 == 499164 and B0 + 15104 + 30928 == 499442 and B0 + 14352 + 30928 == 498690 and 8142 + 6962 == 15104
assert 396162 + 52640 + 13824 + 30928 == 493554 and 396162 + 39200 + 13824 + 30928 == 480114 and 501954 - 396162 - 20886 - 30928 == 53978 and (32 * 32 - 24 * 24) * 70 == 31360
assert 3 * 80 * 40 == 9600 and 2 * 3840 + 3200 == 10880 and 4608 + 2 * 3840 == 12288 and min(96 * 40, 80 * 48) == 3840
assert B0 + 11712 + 30928 == 496050 and 501954 - 496050 == 5904 and B0 + 9600 + 30928 == 493938 and B0 + 10880 + 30928 == 495218 and B0 + 12288 + 29056 == 494754 and B0 + 13824 + 24868 == 492102
assert B0 + 13824 + 28584 == 495818 and B0 + 13824 + 27904 == 495138 and B0 + 13824 + 27368 == 494602 and B0 + 13824 + 27126 == 494360 and B0 + 9680 + 27368 == 490458
assert 28584 + 1800 == 30384 and 27904 + 3360 == 31264 and 27368 + 6272 == 33640 and 27126 + 2700 == 29826 and B0 + 33640 == 487050 and 27904 > 27658 >= 27616 and 27658 - 27616 == 42
for num in (78,): has(num, 'rev16.out')
for num in (2450, 2486, 3396, 6308): has(num, 'built888.out')
for num in (7572, 9680, 11712): has(num, 's888g.out')
for num in (5730, 501576, 501464, 497276, 499164, 499442, 350, 200, 60): has(num, 'o1.out')
for num in (496050, 494754, 492102): has(num, 'o1b.out')
for num in (216243, 36275, 303, 64295, 112): has(num, 'ident888.out')
for num in (512, 85184, 18944, 49952): has(num, 'g888.out')
for num in (30093,): has(num, 'u16test-6.as-returned.out')
assert vals['NOTLARGE'] == 78 and vals['SNOLARGE'] == 2486 and vals['NOTLARGE16'] == 70, (vals['NOTLARGE'], vals['SNOLARGE'], vals['NOTLARGE16'])
print('assemble: the numbers of the revision recomputed or found in the output files (asserted)')
assert 396162 + 57248 + 31824 == 485234 and 486674 - 485234 == 1440 and 396162 + 57248 + 33256 == 486666
for num in (49952, 18944): has(num, 'built888.out')
assert rd('built888.out').count('as expected (asserted)') >= 12
for num in (49184, 16640): has(num, 'built888.out')
has(37577, 'u16test-6.out'); assert "(0, 37577), (70, 6)]" in rd('u16test-6.out')
assert 'fives' in rd('battery-5.out') and 'no assertion failed' in rd('battery-5.out')
# ---- the numbers of the last replacements (after the second looks)
assert 24024 + 1632 + 2056 == 27712 and 27616 + 192 == 27808 and 22880 + 2176 + 2056 == 27112 and 26984 + 256 == 27240 and 24024 + 1536 + 2056 == 27616 and 22880 + 2048 + 2056 == 26984
assert B0 + 27112 + 6272 == 486794 and B0 + 27240 + 6272 == 486922 and min(27712, 27808) > 27658
assert B0 + 18998 + 24870 == 497278 and B0 + 20886 + 24870 == 499166 and B0 + 11712 + 30784 == 495906 and B0 + 11232 + 30928 == 495570
assert 'six lists, none with a class of twelve or more (asserted); ways in all: 350' in rd('o1lists.out')
assert rd('built888.out').count('every clause asserted') == 22
t = rd('result.md')
for old in ("With the 96 from either source", "but the row rests on its 96", "R886's Statement U16 (i), (ii), repeated).**", "the last sentence of Lemma III888", "read by nobody else", "(M3, D0)", "the formula S5 with its table by list, as returned", "490458 without N24's Proposition P24 (iii)", "given N24's Proposition P24 (iii)", "given also N24's Proposition P24 (iii)", "(referee r888a's, unread)", "(V6), unread)", "any referee's folder;", "after the run of (4′);", "(`built888.py`: 15 multisets", "49952 and 18944 when all three classes have signings in O", "by a referee's count (role R888", "Neither form needs H24, a statement of round24d, or one of N24's two propositions."):
    assert old not in t.replace('as at the second looks: "With the 96 from either source"', ''), old
print('assemble: the numbers of the last replacements recomputed; the old phrases are gone from the text (asserted)')
