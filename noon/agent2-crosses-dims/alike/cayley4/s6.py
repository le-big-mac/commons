"""s6.py -- reading graphs in sparse6 (B. McKay's format; https://users.cecs.anu.edu.au/~bdm/data/formats.html, read on 13 December 2026 for
the earlier census).  decode(line) gives the list of edges (pairs x < v) and n; adjacency(line) the 0/1 matrix.  The fields of 1 + k
bits are cut out by numpy; the walk along them (the format's running vertex) is a plain loop.
A second, slow reader written bit by bit (decode_slow) stands beside it for the test: both must give the same edges."""
import numpy as np
def header(b):
    assert b[0] == 58, 'not a sparse6 line'          # ':'
    if b[1] != 126: return int(b[1]) - 63, 2
    assert b[2] != 126, 'a graph of more than 258047 points'
    return ((int(b[2]) - 63) << 12) | ((int(b[3]) - 63) << 6) | (int(b[4]) - 63), 5          # (whole numbers of Python: the bytes' own type would overflow at the shift; found by the test against the slow reader, 15 December 2026)
def decode(line):
    b = np.frombuffer(line.strip(), dtype=np.uint8); n, at = header(b); k = max(1, int(n - 1).bit_length())
    six = (b[at:] - 63).astype(np.uint8); bits = ((six[:, None] >> np.arange(5, -1, -1)) & 1).astype(np.int64).reshape(-1)
    m = len(bits) // (k + 1); f = bits[:m * (k + 1)].reshape(m, k + 1); bb = f[:, 0]; x = f[:, 1:] @ (1 << np.arange(k - 1, -1, -1, dtype=np.int64))
    edges = []; v = 0
    for flag, xi in zip(bb.tolist(), x.tolist()):
        if flag: v += 1
        if v >= n: break
        if xi > v: v = xi
        else: edges.append((xi, v))
    return n, edges
def decode_slow(line):
    s = line.strip().decode('ascii'); assert s[0] == ':'; c = [ord(ch) - 63 for ch in s[1:]]
    if c[0] <= 62: n = c[0]; data = c[1:]
    else: n = (c[1] << 12) | (c[2] << 6) | c[3]; data = c[4:]
    k = max(1, (n - 1).bit_length()); bits = [(y >> i) & 1 for y in data for i in (5, 4, 3, 2, 1, 0)]; v = 0; edges = []; i = 0
    while i + 1 + k <= len(bits):
        flag = bits[i]; x = 0
        for t in bits[i + 1:i + 1 + k]: x = (x << 1) | t
        i += 1 + k
        if flag: v += 1
        if v >= n: break
        if x > v: v = x
        else: edges.append((x, v))
    return n, edges
def adjacency(line, dtype=np.float64):
    n, edges = decode(line); A = np.zeros((n, n), dtype=dtype); e = np.array(edges, dtype=np.int64)
    A[e[:, 0], e[:, 1]] += 1; A[e[:, 1], e[:, 0]] += 1
    return A
def neighbours(line):
    n, edges = decode(line); nbr = [[] for _ in range(n)]
    for x, v in edges: nbr[x].append(v); nbr[v].append(x)
    return nbr
