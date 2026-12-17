"""cubic/unpack3.py ARCHIVE OUT-DIR TABLE [follow] -- unpack.py for the census with THREE neighbours (members `cubiccay_<n>.s6`, n even, from
4 to 5000; kept: the multiples of 14, the numbers of points at which three layers can be filled).  unpack.py's head follows.
unpack.py ARCHIVE OUT-DIR TABLE [follow] -- reads the census's archive (a gzip'd tar, one member `quarticcay_<n>.s6` for each number of
points n, one graph a line in sparse6) as a stream, from its beginning, WITHOUT unpacking it to disk: for every member it counts the
lines and the bytes; the members whose number of points the count of the layers allows (a multiple of 23, of 29 or of 110) are written
to OUT-DIR.  The table gets a line a member, as they come.  With "follow" the archive may still be growing (a download in progress):
at the end of what is there the reader waits for more, until a file ARCHIVE.done stands beside it.  The archive is DATA: read, never run;
no member's name is used as a path (the number in it is parsed and the name made again).
A member that is already in OUT-DIR with the right size is not written again (so the program can be started again after a stop)."""
import os, re, sys, tarfile, time
ARCH, OUT, TABLE = sys.argv[1], sys.argv[2], sys.argv[3]; follow = len(sys.argv) > 4 and sys.argv[4] == 'follow'
class Follow:
    def __init__(self, path): self.f = open(path, 'rb'); self.path = path; self.pos = 0
    def read(self, n=-1):
        assert n is not None and n > 0
        while True:
            b = self.f.read(n)
            if b: self.pos += len(b); return b
            if not follow or os.path.exists(self.path + '.done'):
                b = self.f.read(n)          # (once more, for what came in between the read and the look for the mark)
                if b: self.pos += len(b)
                return b
            time.sleep(5)
src = Follow(ARCH); wanted = lambda n: n % 14 == 0
done = {}
if os.path.exists(TABLE):
    for l in open(TABLE, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) == 5 and p[0].isdigit(): done[int(p[0])] = (int(p[1]), int(p[2]))
tab = open(TABLE, 'a', encoding='utf-8'); t0 = time.time(); seen = 0; graphs = 0
try:
    with tarfile.open(fileobj=src, mode='r|gz') as tf:
        for m in tf:
            if not m.isfile(): print('not a plain file, passed over: %r' % m.name[:60], flush=True); continue
            mm = re.fullmatch(r'(?:\./)?cubiccay_(\d+)\.s6', m.name); assert mm, 'a member with another kind of name: %r' % m.name[:80]
            n = int(mm.group(1)); assert 4 <= n <= 5000 and n % 2 == 0; f = tf.extractfile(m); lines = 0; size = 0; last = b'\n'
            keep = wanted(n); target = os.path.join(OUT, 'cubiccay_%d.s6' % n)
            if keep and os.path.exists(target) and os.path.getsize(target) == m.size: keep = False; already = True
            else: already = False
            out = open(target + '.part', 'wb') if keep else None
            while True:
                b = f.read(1 << 22)
                if not b: break
                lines += b.count(b'\n'); size += len(b); last = b[-1:]
                if out: out.write(b)
            if last != b'\n': lines += 1
            assert size == m.size, (n, size, m.size)
            if out: out.close(); os.replace(target + '.part', target)
            seen += 1; graphs += lines
            if n in done: assert done[n] == (size, lines), ('the member differs from what the table has of an earlier pass', n, done[n], size, lines)
            else: tab.write('%d\t%d\t%d\t%s\t%s\n' % (n, size, lines, 'kept' if (keep or already) else '-', time.strftime('%H:%M:%S', time.gmtime()))); tab.flush()
            if keep or seen % 50 == 0: print('%4d members read (%d graphs, %.1f GB of the archive, %.0f s): n = %d, %d graphs, %.1f MB%s' % (seen, graphs, src.pos / 1e9, time.time() - t0, n, lines, size / 1e6, ': KEPT' if keep else ''), flush=True)
    print('THE ARCHIVE IS READ TO ITS END: %d members, %d graphs, %d bytes of archive (%.0f s)' % (seen, graphs, src.pos, time.time() - t0), flush=True)
except (EOFError, tarfile.ReadError) as e:
    print('STOPPED BEFORE THE END of the archive (%s: %s) after %d whole members, %d graphs, %.2f GB of archive read' % (type(e).__name__, str(e)[:80], seen, graphs, src.pos / 1e9), flush=True); sys.exit(3)
