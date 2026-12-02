"""Role R888, revision: brings assemble.py up to date (run through the wrapper, with no job running)."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
a = open(D + 'assemble.py').read()
def rep(old, new):
    global a
    assert a.count(old) == 1, (a.count(old), old[:70]); a = a.replace(old, new)
rep("vals['DAY'] = subprocess.run(['date', '-u', '+%-d %B %Y'], capture_output=True, text=True).stdout.strip()\n", "vals['DAY'] = subprocess.run(['date', '-u', '+%-d %B %Y'], capture_output=True, text=True).stdout.strip()\nvals['REVSTART'] = rd('start-revision.txt').strip(); vals['REVEND'] = vals['END']\nassert 'and 06:09 UTC (by command, when the text was put together)' in rd('result.as-returned.md')\n")
i0 = a.index("CAP = 330\n"); i1 = a.index("print('result.md', len(full)")
a = a[:i0] + a[i1:]
rep("print('result.md', len(full), 'characters;', 'message.md', len(short), 'characters; put together at', vals['END'], 'UTC')", "print('result.md', len(full), 'characters; put together at', vals['END'], 'UTC (the short form for the message is no longer made: message.as-returned.md is the message as returned)')")
rep("for name in ('result.md', 'message.md'):\n    t = rd(name)\n", "")
a += '''# ---- the numbers of the revision (after the reports)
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
'''
open(D + 'assemble.py', 'w').write(a)
print('rev_asm: done')
