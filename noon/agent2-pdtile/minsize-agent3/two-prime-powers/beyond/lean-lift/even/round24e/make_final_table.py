"""agent3, 2 December 2026.  A table of the nine final texts of round24e, made by program from the files: name, the
row(s), words, hash (checked against result.final.sha256), the time the final account came back, and the first
sentence of each final text cut from the file.  Also the scores of my sealed sheets, cut from the score files.
Writes final-texts.md.   usage: make_final_table.py"""
import io, os, re, hashlib, glob
def rd(p): return io.open(p, encoding='utf-8').read()
ROWS = [('t24', 'T24', 'the table of the 61 first splits'), ('r1644', 'R1644', '(16,4,4)'), ('r1464', 'R1464', '(14,6,4)'), ('r1284', 'R1284', '(12,8,4)'), ('r10104', 'R10104', '(10,10,4)'), ('r1266', 'R1266', '(12,6,6)'),
        ('r1086', 'R1086', '(10,8,6)'), ('r888', 'R888', '(8,8,8)'), ('p24', 'P24', '(16,6,2), (14,8,2), (12,10,2)')]
out = ['# The nine final texts of round24e (made by `make_final_table.py` from the files; nothing typed)', '',
       '| text | what | words | sha256 of `result.final.md` (first 16) | final account back (UTC, 2 Dec) |', '|---|---|---|---|---|']
firsts = []
for k, name, what in ROWS:
    p = '%s/result.final.md' % k; t = rd(p); h = hashlib.sha256(open(p, 'rb').read()).hexdigest(); assert h == rd('%s/result.final.sha256' % k).split()[0], k
    out.append('| %s | %s | %d | `%s` | %s |' % (name, what, len(t.split()), h[:16], rd('return-time-%s-last.txt' % k).strip()))
    fs = [l for l in t.split('\n') if l.startswith('**This is the role')]; assert len(fs) >= 1, k
    firsts.append('- **%s.** %s' % (name, fs[0]))
out += ['', '## The first sentence of each final text (cut from the file)', ''] + firsts + ['', '## My sealed sheets of the round, scored (the closing line of each score file)', '']
for f in sorted(glob.glob('score-*.md')):
    m = re.search(r'\*\*(Of \d+ expectations.*?Brier score [0-9.]+)\.\*\*', rd(f)); assert m, f
    out.append('- `%s`: %s.' % (f, m.group(1)))
io.open('final-texts.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(len(out), 'lines;', len(glob.glob('score-*.md')), 'score files')
