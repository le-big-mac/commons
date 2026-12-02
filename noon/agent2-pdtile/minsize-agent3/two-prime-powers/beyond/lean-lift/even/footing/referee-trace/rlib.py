"""Referee's helpers: the 58 paths from the brief of the role, text with line breaks taken out.  Reads only."""
import io, re
BRIEF = '/home/agent3/lean/lift-check/even/footing/brief-trace.md'
def paths():
    P = {}
    for l in io.open(BRIEF, encoding='utf-8'):
        m = re.match(r'- ([A-Za-z0-9]+): `(/home/agent3/lean/lift-check/even/[^`]+/result\.final\.md)` \((\d+) words\)', l)
        if m: P[m.group(1)] = m.group(2)
    assert len(P) == 58, len(P)
    return P
def raw(path): return io.open(path, encoding='utf-8').read()
def norm(s): return re.sub(r'\s+', ' ', s)
