"""agent3, 13 Dec 2026.  The forms of the two edge addenda after their reader's second look: note-edge-4.md (from
note-edge-3.md) and note-wide-2.md (from note-wide.md).  Every Old/New pair of report-reader-b.md is put in, in the
reader's words, into the note that holds its Old (exactly one of the two, exactly once).  Then, in each note, one
closing paragraph of mine names what I add after this look.
usage: make_notes_after_b.py   (refuses to overwrite)"""
import io, os, re
D = '/home/agent3/crosses/density/edge/'; O1, O2 = D + 'note-edge-4.md', D + 'note-wide-2.md'; assert not os.path.exists(O1) and not os.path.exists(O2), 'made already'
X = lambda p: io.open(p, encoding='utf-8').read()
N = {'edge': X(D + 'note-edge-3.md'), 'wide': X(D + 'note-wide.md')}; rep = X(D + 'report-reader-b.md'); rep = rep[rep.index('## Report (the reader)'):]
def inner(rest):
    rest = rest.strip()
    if rest.startswith('`` ') and rest.endswith(' ``'): return rest[3:-3]
    assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
done = []; pairs = 0
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kind = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1); ls = [l.strip() for l in blk.split('\n')]
    olds = [inner(l[len('- **Old:** '):]) for l in ls if l.startswith('- **Old:** ')]; news = [inner(l[len('- **New:** '):]) for l in ls if l.startswith('- **New:** ')]; assert len(olds) == len(news), num
    for o, nw in zip(olds, news):
        where = [k for k in N if N[k].count(o) == 1]; assert len(where) == 1 and sum(N[k].count(o) for k in N) == 1, (num, o[:60], {k: N[k].count(o) for k in N})
        N[where[0]] = N[where[0]].replace(o, nw); done.append('finding %d (%s) into the %s addendum, the reader\'s words' % (num, kind, 'first' if where[0] == 'edge' else 'second')); pairs += 1
assert pairs == 23, pairs          # 1, 1, 2, 2, 1, 3, 3, 1, 2, 4, 1, 2 for the findings 1 to 12
# ---- mine, after the second look
e = N['edge']; assert e.rstrip().endswith('and does not print the largest entries (its finding 9).') and 'read by the same reader at its second look' in e
e = e.rstrip('\n') + ("\n\n*After the second look (mine; nobody has read these lines):* beside this addendum lie the second look's brief and report (`brief-reader-b.md`, `report-reader-b.md`), the program that made this form (`make_notes_after_b.py`) and the form before it (`note-edge-3.md`); "
                      "and a second addendum, `note-wide-2.md`, which carries the reckoning to a corner region one row wider and gets a twenty-fifth of a cell where this one has a third.\n")
wd = N['wide']; o = '- **Lemma 3 becomes:**'; assert wd.count(o) == 1; wd = wd.replace(o, '- **Lemma 3 becomes (M, N ≥ 2W + 2):**')
assert wd.rstrip().endswith('`exact5_b.py`, `exact5-w5-box100.out`.')
wd = wd.rstrip('\n') + ("\n\n*After the reading (mine; nobody has read these lines):* \"(M, N ≥ 2W + 2)\" in the point on Lemma 3 of section 2, which the reader asked for without giving words (its finding 14); and this paragraph. Files added: `brief-reader-b.md`, `report-reader-b.md` (the brief, and the report as it came), `note-wide.md` (the form the reader read), `make_note_wide.py`, `make_notes_after_b.py`. "
                        "The reader's own programs and print-outs of this look are in `reader-1/work/` beside this addendum (their names begin with `rdr2_`). The reader showed besides, with a short proof, that the number cannot rise with the width (its report, finding 1), and counted the fillings of width 6. "
                        "I have left my programs as the reader read them: the heads of `wide.py`, `reopt.py` and `check5.py` still say \"home only\" or \"in no note\" (its finding 14), and `check5.py` takes Lambda from the file without asking that it be 63/25, prints the largest size of Φ and not the least (which is 0), and asks of the count of fillings only that it be more than 0 (its finding 13).\n")
for name, t in (('edge', e), ('wide', wd)): assert 'Read by nobody yet' not in t and t.count('nobody has read these lines') == 1, name
assert 'Read once, hard, by the reader of the first addendum' in wd and 'proved in fractions that 21 is the least' in e and 'If the number were 0 at some width Wd' in wd
for f in ('brief-reader-b.md', 'report-reader-b.md', 'reader-1/work/rdr2_walk4_exact.out', 'reader-1/work/rdr2_trials_w5.out', 'reader-1/work/rdr2_anneal.out', 'reader-1/work/rdr2_tiling_beam_w5.out', 'reader-1/work/rdr2_walk4.out', 'reader-1/work/rdr2_count_w6.out'): assert os.path.exists(D + f), f
io.open(O1, 'w', encoding='utf-8').write(e); io.open(O2, 'w', encoding='utf-8').write(wd)
print('written note-edge-4.md (%d words) and note-wide-2.md (%d words); %d pairs:' % (len(e.split()), len(wd.split()), pairs)); print('\n'.join('  ' + d for d in done))
