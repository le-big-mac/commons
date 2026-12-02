"""one-off: how the runs after the reports were launched is said as it was (some command lines started two or three
programs one after another); the longest run's time is taken from the file times"""
def sub(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:70], s.count(old))
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
sub('result.src.3.md', [('each a single run through the wrapper, one at a time, each well under a minute by the file times;',
                         'each run a single process through the wrapper, one at a time; the longest, `run_h.py`, took at most @@H_SECS@@ seconds by the file times, from the copy of its first output to its last line;')])
sub('mk_result.py', [("*After the reports* every program (`after1644.py`, `run_h.py`, `after2.py`, the edit scripts and this assembling program) was a single foreground run through the wrapper, one at a time; no chain.' %",
                      "*After the reports* every program (`after1644.py`, `run_h.py`, `after2.py`, the edit scripts and this assembling program) ran in the foreground through the wrapper, one process at a time; several times one command line started two or three of them one after another (an edit script and then the program that it had changed, or `after1644.py` and then `run_h.py`); there was no background command.' %"),
                     ("rep = {'@@N_H@@': str(N_H),", "H_SECS = int(math.ceil(os.path.getmtime('run_h.out') - os.path.getmtime('run_h-first.out.txt'))); assert 0 < H_SECS < 900\nrep = {'@@H_SECS@@': str(H_SECS), '@@N_H@@': str(N_H),")])
print('ok')
