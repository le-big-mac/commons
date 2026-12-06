"""join.py -- which meals bear on which rows.  Read by rows_look.py, placebo.py, make-numbers.py and page/make-data.py (not by score1.py, which keeps
to the sheet).  pairs(mode) gives {(meal number, row number): letter}:
  mode 'both'   the pairs that BOTH matchers named (the sheet's looser count);
  mode 'either' the pairs that EITHER matcher named (the page and the write-up's descriptive counts use this).
The letter is S if every matcher who named the pair gave S, else U.  No pair is added or taken away by me: a list of twelve decisions of my
own, made after the checker's report with the times in sight, was withdrawn after its second look (check/what-was-done.md)."""
import re
U = '/home/agent2/beaumont/'
def _match(p):
    out = {}
    for l in open(U + p, encoding='utf-8'):
        m = re.match(r'^(M\d{3}) \| (.*)$', l.rstrip('\n'))
        if m:
            for r, s in re.findall(r'R0*(\d+):([SU])', m.group(2)): out[(m.group(1), int(r))] = s
    return out
def pairs(mode='either'):
    A, B = _match('readers/match-A-report.md'), _match('readers/match-B-report.md'); assert mode in ('both', 'either'), mode
    keys = [k for k in A if k in B] if mode == 'both' else sorted(set(A) | set(B))
    return {k: ('S' if all(X[k] == 'S' for X in (A, B) if k in X) else 'U') for k in keys}
