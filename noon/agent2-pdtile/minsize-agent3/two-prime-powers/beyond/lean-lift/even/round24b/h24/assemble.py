"""H24: put result.md together from the parts; the outputs of the programs are copied in by this program, not typed.
usage: assemble.py RUN-OUTPUT-FILES   (part3-summary.md is made before by summary.py from the same files)"""
import subprocess, re, sys
RUNS = sys.argv[1:]                     # the output files of the test runs, in order
def rd(f): return open(f).read()
def famline(text):
    """the line of a run's output that begins with 'family': the family, the modulus, the number of multisets, the cases found"""
    l = [x for x in text.split('\n') if x.startswith('family ')]; assert len(l) == 1, l
    return l[0].split('; with the structure aimed at')[0]
def cut(text, width=1500):
    out = []
    for line in text.rstrip('\n').split('\n'):
        out.append(line if len(line) <= width else line[:width] + ' …')
    return '\n'.join(out)
head = rd('part-title.md'); p0 = rd('part0.md'); p1 = rd('part1.md'); p2 = rd('part2.md'); p3 = rd('part3.md')
for name in re.findall(r'@@INCLUDE (\S+)@@', p3):
    err = rd(name.replace('.out', '.err')).strip(); assert err == '', (name, err)
    p3 = p3.replace('@@INCLUDE %s@@' % name, cut(rd(name), 300 if name == 'tabh24.out' else (330 if name == 'after1.out' else 210)))
for name in re.findall(r'@@FIRSTLINE (\S+)@@', p3):
    err = rd(name.replace('.out', '.err')).strip(); assert err == '', (name, err)
    p3 = p3.replace('@@FIRSTLINE %s@@' % name, '# ' + name + '\n' + cut(famline(rd(name)), 210))
runs = []
for f in RUNS:
    err = rd(f.replace('.out', '.err')).strip()
    assert err == '', (f, err)
    runs.append('# ' + f + '\n' + cut(famline(rd(f)), 210))
p3 = p3.replace('@@RUNS@@', '\n'.join(runs))
p3 = p3.replace('@@SUMMARY@@', rd('part3-summary.md').rstrip('\n'))
runs3 = []
for f in rd('runs3.txt').split():
    err = rd(f.replace('.out', '.err')).strip(); assert err == '', (f, err)
    runs3.append('# ' + f + '\n' + cut(famline(rd(f)), 210))
assert '@@RUNS3@@' in p3 and '@@SUMMARY3@@' in p3
p3 = p3.replace('@@RUNS3@@', '\n'.join(runs3)).replace('@@SUMMARY3@@', rd('part3-summary3.md').rstrip('\n'))
runs4 = []
for f in rd('runs4.txt').split():
    err = rd(f.replace('.out', '.err')).strip(); assert err == '', (f, err)
    e = [x for x in rd(f).split('\n') if x.startswith('   case E+, Statement 3 (e)')]; assert len(e) == 1, (f, e)
    runs4.append('# ' + f + '\n' + cut(famline(rd(f)), 210) + '\n' + cut(e[0], 420))
assert '@@RUNS4@@' in p3 and '@@SUMMARY4@@' in p3
p3 = p3.replace('@@RUNS4@@', '\n'.join(runs4)).replace('@@SUMMARY4@@', rd('part3-summary4.md').rstrip('\n'))
text = '\n'.join([head, p0, p1, p2, p3, rd('part4.md'), rd('part5.md'), rd('part6.md'), rd('part7.md'), rd('part8.md')])
# the line of times as returned is copied from the copy as returned; the times of the revision are read by command
old = [l for l in rd('result.as-at-second-look.md').split('\n') if l.startswith('Written, computed and tested on ')]; assert len(old) == 1 and 'Revised after the reports between' in old[0]
lastnow = subprocess.run(['date', '-u', '+%H:%M UTC on %-d %B %Y'], capture_output=True, text=True).stdout.strip()
lastfirst = subprocess.run(['date', '-u', '-r', 'last-start-time.txt', '+%H:%M UTC on %-d %B %Y'], capture_output=True, text=True).stdout.strip()
assert rd('last-start-time.txt').strip()[:5] == lastfirst[:5], (rd('last-start-time.txt'), lastfirst)
for mark in ('@@SECONDLOOKLINE@@', '@@LASTFIRST@@', '@@LASTNOW@@'): assert text.count(mark) == 1, mark
text = text.replace('@@SECONDLOOKLINE@@', old[0]).replace('@@LASTFIRST@@', lastfirst).replace('@@LASTNOW@@', lastnow)
assert '@@' not in text, re.findall('@@[A-Z]+[^@]*@@', text)
open('result.md', 'w').write(text)
print('result.md written: %d words' % len(text.split()))
