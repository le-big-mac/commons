"""H24, after the reports: the assembling program, the new part 0, one note in part 3 (nothing is written unless every replacement applies)."""
FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:90], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('assemble.py')
rep("    p3 = p3.replace('@@INCLUDE %s@@' % name, cut(rd(name), 300 if name == 'tabh24.out' else 210))\n",
    "    p3 = p3.replace('@@INCLUDE %s@@' % name, cut(rd(name), 300 if name == 'tabh24.out' else (330 if name == 'after1.out' else 210)))\n")
rep("p3 = p3.replace('@@SUMMARY@@', rd('part3-summary.md').rstrip('\\n'))\n",
    "p3 = p3.replace('@@SUMMARY@@', rd('part3-summary.md').rstrip('\\n'))\nruns3 = []\nfor f in rd('runs3.txt').split():\n    err = rd(f.replace('.out', '.err')).strip(); assert err == '', (f, err)\n    runs3.append('# ' + f + '\\n' + cut(famline(rd(f)), 210))\nassert '@@RUNS3@@' in p3 and '@@SUMMARY3@@' in p3\np3 = p3.replace('@@RUNS3@@', '\\n'.join(runs3)).replace('@@SUMMARY3@@', rd('part3-summary3.md').rstrip('\\n'))\n")
rep("text = '\\n'.join([head, p0, p1, p2, p3, rd('part4.md'), rd('part5.md'), rd('part6.md'), rd('part7.md')])\n",
    "text = '\\n'.join([head, p0, p1, p2, p3, rd('part4.md'), rd('part5.md'), rd('part6.md'), rd('part7.md'), rd('part8.md')])\n")
rep("""now = subprocess.run(['date', '-u', '+%H:%M UTC'], capture_output=True, text=True).stdout.strip()
assert '@@NOW@@' in text and '@@FIRST@@' in text
day = subprocess.run(['date', '-u', '+%-d %B %Y'], capture_output=True, text=True).stdout.strip()
assert '@@DAY@@' in text
text = text.replace('@@NOW@@', now).replace('@@FIRST@@', rd('start-time.txt').strip()).replace('@@DAY@@', day)
""", """# the line of times as returned is copied from the copy as returned; the times of the revision are read by command
old = [l for l in rd('result.as-returned.md').split('\\n') if l.startswith('Written, computed and tested on ')]; assert len(old) == 1
revnow = subprocess.run(['date', '-u', '+%H:%M UTC on %-d %B %Y'], capture_output=True, text=True).stdout.strip()
revfirst = subprocess.run(['date', '-u', '-r', 'rev-start-time.txt', '+%H:%M UTC on %-d %B %Y'], capture_output=True, text=True).stdout.strip()
assert rd('rev-start-time.txt').strip()[:5] == revfirst[:5], (rd('rev-start-time.txt'), revfirst)
for mark in ('@@ASRETURNEDLINE@@', '@@REVFIRST@@', '@@REVNOW@@'): assert text.count(mark) == 1, mark
text = text.replace('@@ASRETURNEDLINE@@', old[0]).replace('@@REVFIRST@@', revfirst).replace('@@REVNOW@@', revnow)
""")
load('part3.md')
rep("and the sums of Statement 6 (e); 9256. Output:", "and the sums of Statement 6 (e); 9256. Output (of the program as it stands after the reports: as returned its lines on case C5 had 5274 and 4492 and its line on T15's 1204 named case C5 too, and the line that begins \"after the reports\" is new; what the program asserts in addition is said in (6)):")
FILES['part0.md'] = open('part0.new.md').read()
for f, t in FILES.items(): open(f, 'w').write(t)
print('rev6 made in %d files' % len(FILES))
