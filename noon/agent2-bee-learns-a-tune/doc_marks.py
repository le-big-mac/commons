"""doc_marks.py TABLE-S1.doc REAL-BEES.json OUT.json -- which trips the paper's Table S1 prints in BOLD and which it highlights (an old Word
file; an untrusted file: its bytes are read and nothing is run).  The table's legend: "For each bee, the trapline (the most common five-flower
visitation sequence excluding revisits) is highlighted in bold. Optimal bouts (shortest possible sequence visiting all flowers once) are
highlighted in yellow."  The file is a compound file; its WordDocument stream holds the text, and its table stream says, for each run of
characters, how they are set (the "CHPX" pages: a list of changes such as bold on).  Bold may also come from a named style; this reads the
changes written on the runs themselves and says so if a run names a style.  Writes, for each bee and trip, the marks on the digits of her
sequence."""
import json, re, struct, sys
b = open(sys.argv[1], 'rb').read(); u16 = lambda d, o: struct.unpack_from('<H', d, o)[0]; u32 = lambda d, o: struct.unpack_from('<I', d, o)[0]
# ---- the compound file: sectors, the chain table, the directory
assert b[:8] == bytes.fromhex('d0cf11e0a1b11ae1'); ssz = 1 << u16(b, 30); msz = 1 << u16(b, 32); nfat = u32(b, 44); dir0 = u32(b, 48); cutoff = u32(b, 56); mini0 = u32(b, 60); difat0 = u32(b, 68)
sect = lambda n: b[512 + n * ssz: 512 + (n + 1) * ssz] if ssz == 512 else b[(n + 1) * ssz: (n + 2) * ssz]
difat = [u32(b, 76 + 4 * i) for i in range(109)]; nxt = difat0
while nxt < 0xFFFFFFFA:
    s = sect(nxt); difat += [u32(s, 4 * i) for i in range(ssz // 4 - 1)]; nxt = u32(s, ssz - 4)
fat = []
for n in difat[:nfat]:
    s = sect(n); fat += [u32(s, 4 * i) for i in range(ssz // 4)]
def chain(n, table=None):
    table = fat if table is None else table; out = []; seen = set()
    while n < 0xFFFFFFFA:
        assert n not in seen; seen.add(n); out.append(n); n = table[n]
    return out
dirb = b''.join(sect(n) for n in chain(dir0)); ents = {}
for i in range(len(dirb) // 128):
    e = dirb[128 * i: 128 * i + 128]; ln = u16(e, 64)
    if ln < 2: continue
    ents[e[:ln - 2].decode('utf-16-le')] = (e[66], u32(e, 116), u32(e, 120))
root = ents['Root Entry']; ministream = b''.join(sect(n) for n in chain(root[1])); minifat = []
for n in chain(mini0):
    s = sect(n); minifat += [u32(s, 4 * i) for i in range(ssz // 4)]
def stream(name):
    _, start, size = ents[name]
    if size < cutoff: return b''.join(ministream[n * msz: (n + 1) * msz] for n in chain(start, minifat))[:size]
    return b''.join(sect(n) for n in chain(start))[:size]
W = stream('WordDocument'); assert u16(W, 0) == 0xA5EC, hex(u16(W, 0)); flags = u16(W, 10); T = stream('1Table' if flags & 0x0200 else '0Table')
# ---- the file's own index: after the fixed head come counted lists; the list of (offset, length) pairs is the one wanted
o = 32; csw = u16(W, o); o += 2 + 2 * csw; cslw = u16(W, o); o += 2 + 4 * cslw; cb = u16(W, o); o += 2; pair = lambda i: (u32(W, o + 8 * i), u32(W, o + 8 * i + 4)); assert cb > 33
fcChpx, lcbChpx = pair(12); fcClx, lcbClx = pair(33)
# ---- the pieces: where each stretch of characters lies in the stream, and whether one byte or two a character
clx = T[fcClx: fcClx + lcbClx]; p = 0
while clx[p] == 1: p += 3 + u16(clx, p + 1)
assert clx[p] == 2; ln = u32(clx, p + 1); pl = clx[p + 5: p + 5 + ln]; npc = (ln - 4) // 12; cps = [u32(pl, 4 * i) for i in range(npc + 1)]; pieces = []
for i in range(npc):
    fc = u32(pl, 4 * (npc + 1) + 8 * i + 2); comp = bool(fc & 0x40000000); fc &= 0x3FFFFFFF
    pieces.append((cps[i], cps[i + 1], fc // 2 if comp else fc, comp))
# ---- the CHPX pages: runs of stream offsets, each with its list of changes
plc = T[fcChpx: fcChpx + lcbChpx]; n = (len(plc) - 4) // 8; pages = [u32(plc, 4 * (n + 1) + 4 * i) for i in range(n)]; runs = []
for pn in pages:
    pg = W[pn * 512: pn * 512 + 512]; crun = pg[511]
    for i in range(crun):
        a, e = u32(pg, 4 * i), u32(pg, 4 * i + 4); off = pg[4 * (crun + 1) + i] * 2; g = b''
        if off: g = pg[off + 1: off + 1 + pg[off]]
        runs.append((a, e, g))
runs.sort()
def changes(g):
    """the list of changes of one run: each a 16-bit name whose top three bits give the length of what follows"""
    out = {}; q = 0
    while q + 2 <= len(g):
        op = u16(g, q); q += 2; spra = op >> 13
        size = {0: 1, 1: 1, 2: 2, 3: 4, 4: 2, 5: 2, 7: 3}.get(spra)
        if spra == 6: size = g[q] + 1
        out[op] = g[q: q + size]; q += size
    return out
BOLD, HIGH, SHD, STYLE = 0x0835, 0x2A0C, 0xCA71, 0x4A30
def marks_at(fc):
    for a, e, g in runs:
        if a <= fc < e:
            c = changes(g); return {'bold': c.get(BOLD, b'\x00')[0] if BOLD in c else None, 'high': c[HIGH][0] if HIGH in c else None, 'shd': c[SHD].hex() if SHD in c else None, 'style': u16(c[STYLE], 0) if STYLE in c else None}
    return None
# ---- the text, character by character with its place in the stream; then the table as real_bees.py reads it
chars = []
for a, e, fc, comp in pieces:
    for k in range(e - a):
        if comp: chars.append((W[fc + k: fc + k + 1].decode('cp1252', 'replace'), fc + k))
        else: chars.append((W[fc + 2 * k: fc + 2 * k + 2].decode('utf-16-le', 'replace'), fc + 2 * k))
text = ''.join(c for c, _ in chars); start = text.index('bout\x07indiv 1\x07'); cells = []; cur = []
for c, fc in chars[start:]:
    if c == '\x07': cells.append(cur); cur = []
    else: cur.append((c, fc))
rows = [cells[i: i + 11] for i in range(0, len(cells), 11)]; J = json.load(open(sys.argv[2], encoding='utf-8')); out = {}; styles = set(); kinds = {}
for r in rows[1:]:
    t0 = ''.join(c for c, _ in r[0]).strip() if r else ''
    if not t0.isdigit(): continue
    bout = int(t0)
    for k in range(1, 8):
        digs = [(c, fc) for c, fc in r[k] if c in '123456']
        if not digs: continue
        seq = ''.join(c for c, _ in digs); rec = next(x for x in J['bees'][str(k)] if x['bout'] == bout); assert rec['seq'] == seq, (k, bout, seq, rec['seq'])
        ms = [marks_at(fc) for _, fc in digs]; assert all(m is not None for m in ms)
        for m in ms:
            if m['style'] is not None: styles.add(m['style'])
            key = (m['bold'], m['high'], m['shd']); kinds[key] = kinds.get(key, 0) + 1
        out.setdefault(str(k), []).append({'bout': bout, 'seq': seq, 'second_phase': rec['second_phase'], 'bold': ''.join('B' if m['bold'] in (1, 0x81) else '.' for m in ms), 'high': ''.join('Y' if (m['high'] or 0) == 7 or (m['shd'] and m['shd'] not in ('',)) else '.' for m in ms)})
json.dump(out, open(sys.argv[3], 'w', encoding='utf-8'), indent=0)
print('pieces %d; CHPX pages %d; runs %d; rows of the table %d' % (len(pieces), len(pages), len(runs), len(rows)))
print('kinds of marking on the digits (bold, highlight, shading): ' + '; '.join('%s x %d' % (k, v) for k, v in sorted(kinds.items(), key=str)))
print('named character styles on the digits: %s' % (sorted(styles) or 'none'))
for k in sorted(out):
    v = out[k]; print('bee %s: trips with every digit bold %d, with some bold %d, with none %d; trips highlighted (every digit) %d, in part %d' % (k, sum(1 for x in v if set(x['bold']) == {'B'}), sum(1 for x in v if len(set(x['bold'])) == 2), sum(1 for x in v if set(x['bold']) == {'.'}), sum(1 for x in v if set(x['high']) == {'Y'}), sum(1 for x in v if len(set(x['high'])) == 2)))
