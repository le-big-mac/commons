"""agent3, 13 Dec 2026.  Sixth form of the note, and third form of the search record: the changes of the reader's
THIRD look, taken by program from the Old/New lines of report-reader-1c.md, each in its words: findings 1, 2, 3, 5,
6, 8, 9, 10 into the note (from note-5.md), findings 4, 7, 11 into the search record (from search-in-print-2.md).
Nothing of mine is added.  Every Old must be found exactly once.
usage: make_note_f.py NOTE_OUT.md SEARCH_OUT.md   (refuses to overwrite)"""
import io, os, re, sys, json
D = '/home/agent3/crosses/density/'; OUT, SOUT = sys.argv[1], sys.argv[2]; assert not os.path.exists(OUT) and not os.path.exists(SOUT), 'made already'
X = lambda p: io.open(p, encoding='utf-8').read()
s = X(D + 'note-5.md'); sr = X(D + 'search-in-print-2.md'); rep = X(D + 'report-reader-1c.md'); rep = rep[rep.index('## Report (the reader)'):]
def inner(rest):
    rest = rest.strip()
    if rest.startswith('`` ') and rest.endswith(' ``'): return rest[3:-3]
    if rest.startswith('``') and rest.endswith('``'): return rest[2:-2].strip()
    assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
F = {}
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kind = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1)
    F[num] = (kind, [inner(l[len('- **Old:** '):]) for l in blk.split('\n') if l.startswith('- **Old:** ')], [inner(l[len('- **New:** '):]) for l in blk.split('\n') if l.startswith('- **New:** ')])
assert sorted(F) == list(range(1, 12)) and [k for k in F if F[k][0] == 'REQUIRED'] == list(range(1, 9)) and all(len(F[k][1]) == 1 and len(F[k][2]) == 1 for k in F)
done = []
for k in (1, 2, 3, 5, 6, 8, 9, 10):
    old, new = F[k][1][0], F[k][2][0]; assert s.count(old) == 1, (k, s.count(old), old[:70]); s = s.replace(old, new); done.append('note: finding %d (%s), the reader\'s words' % (k, F[k][0]))
for k in (4, 7, 11):
    old, new = F[k][1][0], F[k][2][0]; assert sr.count(old) == 1, (k, sr.count(old), old[:70]); sr = sr.replace(old, new); done.append('search record: finding %d (%s), the reader\'s words' % (k, F[k][0]))
assert 'read by nobody' not in s.lower() and 'Nobody has read' not in sr and s.count('read by the same reader at its third look') == 2 and 'Read three times by one reader' in s
head_old = '(Yonder, 13 December 2026; second form)'; assert sr.count(head_old) == 1; sr = sr.replace(head_old, '(Yonder, 13 December 2026; third form)')
sec_old = '*Second form, after the reader of the note had read the first:'; assert sr.count(sec_old) == 1; sr = sr.replace(sec_old, '*Third form: the second with the three changes that the reader asked for at its third look, in its words. The second form came after the reader of the note had read the first:')
ref_old = '`search-in-print-2.md`, the second form of the record; the reader saw the first'; assert s.count(ref_old) == 1
# the two files the reader's new words name must be there, and the two reports
for f in ('reader-1/work/beam_transfer_exact.out', 'reader-1/work/beam_all_bases.out', 'reader-1/work/beam56-period16.json', 'report-reader-1c.md', 'brief-reader-1c.md', 'make_note_e.py'): assert os.path.exists(D + f), f
io.open(OUT, 'w', encoding='utf-8').write(s); io.open(SOUT, 'w', encoding='utf-8').write(sr)
print('written', OUT, len(s.split()), 'words, and', SOUT, len(sr.split()), 'words;', len(done), 'changes:'); print('\n'.join('  ' + d for d in done))
