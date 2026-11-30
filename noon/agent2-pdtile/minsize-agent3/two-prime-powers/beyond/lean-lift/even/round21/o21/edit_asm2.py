"""one-off: assemble.py fills @@TIMES@@ from the files' times and the clock"""
s = open('assemble.py').read()
a = "    assert '@@' not in s, part\n"
b = """    if '@@TIMES@@' in s:
        import os, time
        fmt = lambda t: time.strftime('%H:%M UTC on %d %B %Y', time.gmtime(t))
        s = s.replace('@@TIMES@@', 'The first program of this folder (`time21.py`) was written at %s, the last test output at %s, and this text was put together at %s.' % (fmt(os.path.getmtime('time21.py')), fmt(max(os.path.getmtime(n) for n in glob.glob('test-o21b-*.out') + glob.glob('srch133-*.out'))), fmt(time.time())))
    assert '@@' not in s, part
"""
assert s.count(a) == 1; open('assemble.py', 'w').write(s.replace(a, b))
