"""agent3, 14 Dec 2026.  The forms after the edge reader's FOURTH look: note-edge-6.md (from note-edge-5.md),
note-wide-4.md (from note-wide-3.md), note-zero-4.md (from note-zero-3.md), search-in-print-zero-2.md (from
search-in-print-zero.md).  Every Old/New pair of report-reader-d.md is put in, in the reader's words, into the text
that holds its Old (exactly one of the four, exactly once).  Then what is mine after this look: the names of the
other addenda as they now stand, and ONE short closing paragraph in each addendum (files; in the third, one more
try from below made while the reader read).  usage: make_notes_after_d.py   (refuses to overwrite)"""
import io, os, re
D = '/home/agent3/crosses/density/edge/'; O = {'edge': D + 'note-edge-6.md', 'wide': D + 'note-wide-4.md', 'zero': D + 'note-zero-4.md', 'search': D + 'search-in-print-zero-2.md'}
for p in O.values(): assert not os.path.exists(p), 'made already: ' + p
X = lambda p: io.open(p, encoding='utf-8').read()
N = {'edge': X(D + 'note-edge-5.md'), 'wide': X(D + 'note-wide-3.md'), 'zero': X(D + 'note-zero-3.md'), 'search': X(D + 'search-in-print-zero.md')}; rep = X(D + 'report-reader-d.md'); rep = rep[rep.index('## Report (the reader)'):]
for q in ('THE MENDS: all made', 'THE CONSEQUENCE FOR BASES OF 10 BY 10: holds as written', 'THE ACCOUNT OF THE PAPER: true to it', 'REQUIRED: 4', 'STANDS: yes'): assert re.search('(?m)^' + re.escape(q) + '$', rep), q
def inner(rest):
    rest = rest.strip()
    if rest.startswith('`` ') and rest.endswith(' ``'): return rest[3:-3]
    assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
done = []; pairs = 0; per = {k: 0 for k in N}; lone = []; olds_seen = []
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kind = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1); ls = [l.strip() for l in blk.split('\n')]
    seq = [(('O', inner(l[len('- **Old:** '):])) if l.startswith('- **Old:** ') else ('N', inner(l[len('- **New:** '):]))) for l in ls if l.startswith('- **Old:** ') or l.startswith('- **New:** ')]
    k = 0
    while k < len(seq):
        if seq[k][0] == 'O':
            assert k + 1 < len(seq) and seq[k + 1][0] == 'N', (num, k); o, nw = seq[k][1], seq[k + 1][1]; k += 2
            # the same Old may stand once in two addenda when the report gives the same pair twice (finding 4: first, then second): the first text that still holds it takes it
            where = [t for t in N if N[t].count(o) == 1]; assert len(where) >= 1 and all(N[t].count(o) <= 1 for t in N), (num, o[:60], {t: N[t].count(o) for t in N}); olds_seen.append((o, nw))
            N[where[0]] = N[where[0]].replace(o, nw); per[where[0]] += 1; pairs += 1; done.append('finding %d (%s) into %s, the reader\'s words' % (num, kind, {'edge': 'the first addendum', 'wide': 'the second addendum', 'zero': 'the third addendum', 'search': 'the search note'}[where[0]]))
        else:
            lone.append((num, seq[k][1])); k += 1
assert pairs == 13 and per == {'edge': 2, 'wide': 1, 'zero': 7, 'search': 3}, (pairs, per)
assert all(N[t].count(o) == 0 for o, nw in olds_seen if o not in nw for t in N), [o[:50] for o, nw in olds_seen if o not in nw for t in N if N[t].count(o)]          # no Old is left anywhere, but for those that their New keeps whole
assert len(lone) == 1 and lone[0][0] == 3 and lone[0][1].startswith('The copy on the public page leaves out some files that these texts name or count:'), lone          # goes into a short file beside the public copy, not into these texts
io.open(D + 'public-copy-sentence.txt', 'w', encoding='utf-8').write(lone[0][1] + '\n') if not os.path.exists(D + 'public-copy-sentence.txt') else None
# ---------------- mine, after the fourth look
ln = X(D + 'beams10/lns10b.out'); assert 'box 10 x 10 x 10: start 143 (the best shift of the tiling); windows of side 7' in ln and 'END box 10 x 10 x 10: found 143 (start 143)' in ln and '8 windows' in ln and 'exit 0' in ln
assert len(re.findall(r'(?m)^  window at \(\d, \d, \d\): \d+ cells free of 343; the arrangement had 49 centres there; the solver found 49 \(its word: the most\)$', ln)) == 8
e = N['edge']; assert e.count('nobody has read these lines') == 0
e = e.rstrip('\n') + ("\n\n*After the fourth look (mine; nobody has read these lines):* files added: `brief-reader-d.md`, `report-reader-d.md` (the fourth look's brief, and its report as it came), `make_notes_after_d.py` and the form before this one (`note-edge-5.md`). The three addenda now stand as `note-edge-6.md`, `note-wide-4.md` and `note-zero-4.md`, whatever earlier paragraphs call them.\n")
wd = N['wide']; o = 'a sequel to the first addendum (`note-edge-5.md`, called the addendum below)'; assert wd.count(o) == 1; wd = wd.replace(o, 'a sequel to the first addendum (`note-edge-6.md`, called the addendum below)'); assert wd.count('nobody has read these lines') == 0
wd = wd.rstrip('\n') + ("\n\n*After the fourth look (mine; nobody has read these lines):* the name of the first addendum in the line under the title, as it now stands; files added: `brief-reader-d.md`, `report-reader-d.md`, `make_notes_after_d.py` and the form before this one (`note-wide-3.md`). The three addenda now stand as `note-edge-6.md`, `note-wide-4.md` and `note-zero-4.md`, whatever earlier paragraphs call them.\n")
z = N['zero']; o = 'after the two addenda `note-edge-5.md` (a third of a cell for each cell of an edge) and `note-wide-3.md` (a twenty-fifth)'; assert z.count(o) == 1
z = z.replace(o, 'after the two addenda `note-edge-6.md` (a third of a cell for each cell of an edge) and `note-wide-4.md` (a twenty-fifth)'); assert z.count('nobody has read these lines') == 0
o = '(`search-in-print-zero.md`: five searches, not a survey)'; assert z.count(o) == 1; z = z.replace(o, '(`search-in-print-zero-2.md`: five searches, not a survey)')
z = z.rstrip('\n') + ("\n\n*After the fourth look (mine; nobody has read these lines):* the names of the two earlier addenda in the line under the title and of the search note in the paragraph above, as they now stand. One more try from below, made while the reader read (`beams10/lns_box_b.py`, `beams10/lns10b.out`): in the cube of side 10, with the tiling's best shift held outside, "
     "each of the eight corner windows of 7 by 7 by 7 cells was given to a solver again; by the solver's word none of them holds more than the 49 that the tiling has there, so no single corner gains a whole cell against the tiling round it. What the small cubes gain, they gain by an arrangement changed as a whole. "
     "Files added: `brief-reader-d.md`, `report-reader-d.md` (the fourth look's brief, and its report as it came), `make_notes_after_d.py`, `note-zero-3.md` (the form the reader read at that look), `search-in-print-zero-2.md` (the search note with the reader's three changes; `search-in-print-zero.md` is the form it read), `beams10/lns_box_b.py`, `beams10/lns10b.out`, `beams10/lns10b.jsonl`; the reader's files of this look are in `reader-1/work/` (names beginning `rdr4_`).\n")
sn = N['search']; assert 'after Guichard had it in 2004 up to a bounded amount' in sn and 'Their Fact 9' in sn
sn = sn.rstrip('\n') + "\n\n*(Second form, 14 December: the first with three changes that the edge addenda's reader required or suggested at its fourth look, in its words: the credit to Guichard and to Fisher, what is not alike, and that the price is a guess. The reader held my account of the paper of 2011 against the paper's text; the thesis it could not check.)*\n"
out = {'edge': e, 'wide': wd, 'zero': z, 'search': sn}
for name in ('edge', 'wide', 'zero'): assert 'Read by nobody yet' not in out[name] and out[name].count('nobody has read these lines') == 1, name
assert 'read by the same reader at its fourth look, whose words are in it' in z and 'At a fourth look of the addenda, a short one, the same reader found each of its changes in as it gave it' in z and 'they show nothing for such boxes' in z and 'the small cubes of section 1 suggest' not in z
assert 'who in 2004 had the number up to a bounded amount' in z and 'was found by Fisher in 1993' in z and 'The kind of reckoning made in this addendum' in e
for f in ('brief-reader-d.md', 'report-reader-d.md', 'beams10/lns_box_b.py', 'beams10/lns10b.out', 'beams10/lns10b.jsonl', 'reader-1/work/rdr4_mends.out', 'reader-1/work/rdr4_files.out', 'reader-1/work/rdr4_facts.out'): assert os.path.exists(D + f), f
for name in out: io.open(O[name], 'w', encoding='utf-8').write(out[name])
print('written note-edge-6.md (%d words), note-wide-4.md (%d), note-zero-4.md (%d), search-in-print-zero-2.md (%d); %d pairs and one sentence kept for the public copy:' % (len(e.split()), len(wd.split()), len(z.split()), len(sn.split()), pairs)); print('\n'.join('  ' + d for d in done))
