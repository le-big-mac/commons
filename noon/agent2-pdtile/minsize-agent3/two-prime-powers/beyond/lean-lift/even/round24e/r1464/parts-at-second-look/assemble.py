"""R1464: puts result.md together from the parts, the tables and the output files (the counts in the text of part 3 come
from the outputs through this program; it checks a few sentences of the text against the outputs and says so).
usage: assemble.py"""
import glob, re, subprocess, sys
def sh(cmd): return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.rstrip('\n')
parts = ['part0.md', 'part1.md', 'part2.md', 'part2b.md', 'add_proofs.md', 'p3_a.md', 'p3_b.md', 'p3_c.md', 'part4.md', 'part6.md', 'part7.md', 'part8.md']
text = '\n\n'.join(open(p).read().strip('\n') for p in parts) + '\n'
text = text.replace('@@REMARKL@@', open('remarkL.txt').read().strip()).replace('@@NOTPROVED@@', open('notproved.txt').read().strip())
t12, t3, t4 = (int(open(f).read()) for f in ('total12.txt', 'total3.txt', 'total4.txt'))
errbytes = sum(len(open(f, 'rb').read()) for f in glob.glob('*.err'))
warn = []
if errbytes: warn.append('error files are not empty: %d bytes' % errbytes)
v = open('test_row24-variants.out').read()
m = re.search(r'^V3 = V1 with eleven classes modulo 11, the two pairs of Z in one class.*\n.*\n   bad signings (\d+); outside F_0 (\d+) = 384384 \(E\) \+ (\d+) \(S\' outside N\'\(B\); all of S\': (\d+),.*\+ (\d+) \(III°; III minus F_0: (\d+)\) \+ (\d+) \(N\'\(B\)\)(.*)\n', v, re.M)
assert m, 'the block of V3 was not found'
tot, out, s, sp, iiio, iiif, npb, rest = m.groups()
if (tot, out, s, sp, iiio, iiif, npb, rest.strip()) != ('3197268', '493112', '8160', '8160', '71136', '71136', '29432', ''): warn.append('V3 pieces differ from the text of Remark L: %s' % (m.groups(),))
for f, a in (('walk24-best-61.out', '3196396'), ('walk24-best25-62.out', '3197260')):
    e = [l for l in open(f).read().split('\n') if l.startswith('end:')]
    if not e or ('from %s to %s bad signings' % (a, a)) not in e[0]: warn.append('the walk %s did not end at its start: %s' % (f, e[0][:160] if e else 'no end line'))
n4 = open('t_pairs24-named-4.out').read()
if n4.count('|PP| = 11856') != 2: warn.append('named-4: 11856 not twice')
allpp = [int(x) for f in [g for g in glob.glob('t_pairs24-*.out') if 'fifth form' not in open(g).read()] for x in re.findall(r'largest \|PP\| met +(\d+)', open(f).read())]
if max(allpp) != 11856: warn.append('the largest |PP| met in all runs is %d, not 11856' % max(allpp))
rr = open('test_row24-random-41.out').read()
for key in ('Np', 'out', 'Sp', 'Wp', 'IIIo'):
    mm = re.search(r'largest %s +met: +(\d+)' % key, rr); print('random run: largest', key, mm.group(1) if mm else None)
t5 = int(open('total5.txt').read())
subs = {'@@TOTAL5@@': str(t5), '@@TOTAL123@@': str(t12 + t3), '@@ERRBYTES@@': str(errbytes), '@@TOTAL12@@': str(t12), '@@TOTAL3@@': str(t3), '@@TOTAL4@@': str(t4), '@@TOTALALL@@': str(t12 + t3 + t4), '@@LOWOUT@@': out,
        '@@DEEP644MAX@@': str(max(int(x) for x in re.findall(r'largest \|PP\| met +(\d+)', open('deep644-34.out').read()))),
        '@@NAMED2SENT@@': open('named2sent.txt').read().strip(), '@@METSENT@@': open('metsent.txt').read().strip(), '@@B71376@@': open('b71376.txt').read().strip()}
def fill(text):
    for k, val in subs.items(): text = text.replace(k, val)
    text = re.sub(r'@@FILE:([^@]+)@@', lambda mo: open(mo.group(1)).read().rstrip('\n'), text)
    text = re.sub(r'@@CMD:([^@]+)@@', lambda mo: sh(mo.group(1)), text)
    assert '@@' not in text, text[text.index('@@') - 100:text.index('@@') + 100]
    return text
text = fill(text)
open('result.md', 'w').write(text)
print('result.md written: %d characters, %d lines' % (len(text), text.count('\n')))
# after the reports: checks of the sentences added, against the outputs
af = open('test_row24-after.out').read()
for need in ('bad signings 3120748;', '+ 30928 (N\'(B))', '|N\'(A\')| = 2178', 'all of S\': 8352,', 'W+(A) = 8864, |N\'(A)| = 512'):
    if need not in af: warn.append('not in test_row24-after.out: ' + need)
n3 = open('named3.out').read()
if '|PP| = 11600, case C1' not in n3 or '|PP| = 11856, case C2b (10,2,2) v_Y > j_10, X_10 = (6,2,2), v_Y < j_6' not in n3: warn.append('named3.out differs from the text')
for w in warn: print('WARNING:', w)
print('the checked sentences agree with the outputs' if not warn else '%d warnings' % len(warn))
import sys
sys.exit(0)
mparts = ['part0.md', 'part1.md', 'short2.md', 'short3.md', 'part4.md', 'part6.md', 'part7.md']
mtext = '\n\n'.join(open(p).read().strip('\n') for p in mparts) + '\n'
mtext = mtext.replace('@@REMARKL@@', open('remarkL.txt').read().strip()).replace('@@NOTPROVED@@', open('notproved.txt').read().strip())
mtext = fill(mtext)
open('message.md', 'w').write(mtext)
print('message.md written: %d characters' % len(mtext))
for w in warn: print('WARNING:', w)
if not warn: print('the checked sentences agree with the outputs')
