"""T16.  The revision after the reports, third half: part 0 rewritten, part 8 added, a slip sentence of part 7 corrected, and the assembling program taught the new pieces."""
import shutil
shutil.copy('rev/p0.md', 'parts/p0.md'); shutil.copy('rev/p8.md', 'parts/p8.md')
s = open('parts/p7.md').read()
old = " A first copy of the revision's text blocks had the row (13,3) of Remark 13s′ right at once; no run of the revision failed."
assert s.count(old) == 1; open('parts/p7.md', 'w').write(s.replace(old, " No run of the revision failed."))
a = open('assemble.py').read()
def rep(old, new):
    global a
    assert a.count(old) == 1, old[:60]; a = a.replace(old, new)
rep("for k in ('p0', 'p1', 'p2a', 'p2b', 'p2c', 'p3', 'p4', 'p7')}", "for k in ('p0', 'p1', 'p2a', 'p2b', 'p2c', 'p3', 'p4', 'p7', 'p8')}")
rep("+ parts['p4'] + '\\n' + parts['p7']", "+ parts['p4'] + '\\n' + parts['p7'] + '\\n' + parts['p8']")
rep("LIM = {'built16.out': 200, 'test-prime3-hash-42.out': 420}", "LIM = {'built16.out': 200, 'test-prime3-hash-42.out': 420, 'named2.out': 640, 'test-prime3-exact-61.out': 420}")
# the times of the text as returned are read from the copy as returned; the times of the revision by command
rep("t0 = time.strftime('%H:%M', time.gmtime(min(os.path.getmtime(f) for f in os.listdir('.') if os.path.isfile(f)))); t1 = time.strftime('%H:%M', time.gmtime())",
    "ret = open('result.as-returned.md').read(); t0, t1 = re.search(r'between (\\d\\d:\\d\\d) UTC \\(the time stamp of my first file\\) and (\\d\\d:\\d\\d) UTC', ret).groups()\n"
    "r0 = time.strftime('%H:%M', time.gmtime(min(os.path.getmtime(f) for f in ('rev_test_patch.py', 'named2.py', 'e664test.py')))); r1 = time.strftime('%H:%M', time.gmtime())")
rep("parts['p0'] = parts['p0'].replace('@@T0@@', t0).replace('@@T1@@', t1)", "parts['p0'] = parts['p0'].replace('@@T0@@', t0).replace('@@T1@@', t1).replace('@@R0@@', r0).replace('@@R1@@', r1)")
# the fifth column: the referees' multisets (from named2.out) beside my own runs; the daggers of Remarks 13s' and P86'
rep("rows = []\nfor sp, a, b, row in TABLE:\n    x = max(met.get(sp, 0), NAMED.get(sp, 0))\n    rows.append('| (%s) | %s | %s | %s | %d |' % (','.join(map(str, sp)), a, b, '**%d**' % row if row == 2348 else row, x))\n    assert x <= row, (sp, x, row)",
    "ref = {}\nfor l in open('named2.out'):\n    m = re.search(r'referee.*outside F_0 (\\d+);.*3-split \\(([0-9, ]+)\\)', l)\n    if m:\n        sp = tuple(int(x) for x in m.group(2).replace(' ', '').strip(',').split(',')); ref[sp] = max(ref.get(sp, 0), int(m.group(1)))\n"
    "DAG = {(13, 3): ('1886; 1854†', '2022; 1990†'), (8, 6, 2): ('448; 416†', '2304; 2272†')}\nrows = []\nfor sp, a_, b, row in TABLE:\n    x = max(met.get(sp, 0), NAMED.get(sp, 0)); y = ref.get(sp, 0)\n    assert x <= row and y <= row, (sp, x, y, row)\n"
    "    b2, row2 = DAG.get(sp, (b, '**%d**' % row if row == 2348 else str(row)))\n    rows.append('| (%s) | %s | %s | %s | %s |' % (','.join(map(str, sp)), a_, b2, row2, '%d; %d‡' % (x, y) if y > x else str(x)))")
open('assemble.py', 'w').write(a)
open('revision-log.txt', 'a').write('revise3.py: part 0 replaced by rev/p0.md, part 8 added from rev/p8.md, one sentence of part 7 corrected, assemble.py changed in six places (part 8; the two files of the new runs; the times; the fifth column and the daggers).\n')
print('ok')
