p = open('part4.md').read()
a = "Before calling them mine I searched the twelve files named at the end of part 3 for"
b = "Before calling them mine I searched twelve files (the texts T12, T13, T14, T15, T16, T17, each its `result.final.md`; T18 as returned; N1 and N2; the three referees' reports on T18) for"
assert a in p; p = p.replace(a, b, 1)
a = "Theorem B14, Corollary D, the head of Remark D′, Fact Q: read."
b = "Theorem B14, Corollary D, the head of Remark D′, Fact Q: read. Of the proof of Theorem A14 I read its first line, the rows with one or two classes up to (8,6) (they say \"II ⊂ N′(B)\" for two classes and what III is)"
assert a in p; p = p.replace(a, b, 1)
a = " Of the proofs I read the proof of the row (10,2,2) whole"
b = " and the proof of the row (10,2,2) whole"
assert a in p; p = p.replace(a, b, 1)
open('part4.md', 'w').write(p)
z = open('part0.md').read()
a = "The times and the numbers of multisets are in part 3, by command."
b = "The times and the numbers of multisets are in part 3, by command. @@times@@"
assert a in z; z = z.replace(a, b, 1); open('part0.md', 'w').write(z)
s = open('assemble.py').read()
a = "def rep(m):\n    key = m.group(1)\n"
b = '''def times():
    import time, glob
    t0 = min(os.path.getmtime(f) for f in glob.glob('*.py')); f = lambda t: time.strftime('%H:%M UTC', time.gmtime(t))
    return 'Written, searched and tested between %s (the time stamp of my first file) and %s on %s (by command, when this text was put together).' % (f(t0), f(time.time()), time.strftime('%d %B %Y', time.gmtime()))
def rep(m):
    key = m.group(1)
    if key == 'times': return times()
'''
assert a in s; s = s.replace(a, b, 1); open('assemble.py', 'w').write(s); print('ok')
