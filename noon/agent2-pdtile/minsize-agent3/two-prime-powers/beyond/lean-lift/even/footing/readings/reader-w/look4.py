"""Reader of the words, second look: (1) what the picture's counts would be with the eight takings read in place put in;
(2) does each Old of the second look stand exactly once in its source?  Reads only; prints."""
import json, io, os
F = os.path.expanduser('~/lean/lift-check/even/footing/'); R = os.path.expanduser('~/pq2/rule-drafts/round-sec49/')
D = json.load(io.open(F + 'map-data.json', encoding='utf-8')); order = D['order']; pos = {r: i for i, r in enumerate(order)}
E = {(e['a'], e['b']) for e in D['edges']}
EIGHT = [('O21', 'N2'), ('T15', 'N2'), ('T17', 'N2'), ('O23', 'T12'), ('O23', 'T16'), ('W18', 'T12'), ('R1086', 'N1'), ('R866', 'N1')]
assert all(k not in E for k in EIGHT) and len(set(EIGHT)) == 8
def clo(Es, r):
    adj = {}
    for a, b in Es: adj.setdefault(a, set()).add(b)
    seen = set(); st = [r]
    while st:
        v = st.pop()
        for w in adj.get(v, ()):
            if w not in seen: seen.add(w); st.append(w)
    return seen
E2 = E | set(EIGHT)
print('with the eight: squares', len(E2), '; behind J24', len(clo(E2, 'J24') - {'J24'}), '(now', len(clo(E, 'J24') - {'J24'}), '); above the diagonal', len([k for k in E2 if pos[k[1]] > pos[k[0]]]), '; pairs', sorted((a, b) for a, b in E2 if (b, a) in E2 and pos[a] < pos[b]))
print('J24 names directly:', len([k for k in E2 if k[0] == 'J24']), '; texts on a circle:', sorted(r for r in order if r in clo(E2, r)))
S, P, I, O = R + 'section-49.draft.md', R + 'pieces49.md', R + 'index-line49.txt', R + 'owner-note49.txt'
M = F + 'make_map.py'; R49, RO = R + 'read49-candidate.txt', R + 'readowner49-candidate.txt'
OLD = [
 (S, 'The three are left in the picture (without them 51 texts still stand behind J24); the other 527 squares are read by nobody.'),
 (S, "the other 527 are a program's reading of names, read by nobody."),
 (S, 'Of the 571 squares of the picture 24 were read in place by the two instances (the takings'),
 (M, 'The other 527 squares are read by nobody.'),
 (I, 'the other 527 are read by nobody'),
 (P, 'A third fresh instance read twenty of these in place, drawn by a seeded program, and found that seventeen are of that kind and three are not; the other 527 are read by nobody.'),
 (R49, 'Its sample: seventeen of twenty squares that nobody had read are takings'),
 (R49, 'The replacements of both were made by program, word for word: 51 pairs; 12 were left out where the two readers named one stretch (one wording taken, or the two joined) and one was not made (it asked for a time to be looked up, and the time stood);'),
 (S, 'and neither instance looked for one (the reader of the words of this section).'),
 (I, '(17 takings, 3 not, left in)'),
 (RO, 'seventeen were right in the sense that one text does take something from the other.'),
 (S, 'T23 and O23 stand behind J24 through one square only, T24 → T23, which is the square of the second way'),
 (M, 'The picture "Which text rests on which": the 58 final texts'),
 (M, 'of B (given.json, made by given.py).'),
 (M, 'Apart from that pair no text rests, through any chain of "Given" lines, on itself'),
 (S, 'each in a remark; no statement rests on itself)'),
 (S, "The picture is also short: three of the 24 takings were not in the program's reading, and 11 further namings that both instances' graphs have are not squares and were read in place by nobody. (the reader of the words of this section; the 11 counted again by me from the two graphs: O21 → N2, O23 → T12, O23 → T16, R1086 → N1, R20a → R18a, R866 → N1, T15 → N2, T17 → N2, T24 → R14a, T24 → R8, W18 → T12)."),
 (M, 'and it does not read every form in which a text is named.'),
 (S, 'and neither instance has seen it.'),
 (S, '(O23 names T23 twice and takes nothing of it;'),
 (RO, 'I had written that 52 of the picture'),
 (P, 'what the first changed after the second reading is unread.'),
 (S, 'My own program had the same fault until its fourth version.'),
 (R49, 'By a program of its own it also found that the picture lacks 11 namings that both instances'),
]
bad = 0
for f, o in OLD:
    n = io.open(f, encoding='utf-8').read().count(o); bad += n != 1
    print(n, os.path.basename(f), '|', o[:80])
print('not exactly once:', bad, 'of', len(OLD))
out = io.open(R + 'apply_first_reading.out', encoding='utf-8').read().split('\n')
made = [l for l in out if ': words pair' in l or ': numbers pair' in l]; made = [l for l in made if not l.startswith('LEFT OUT')]
print('pairs made', len(made), '; of them with a clause, a joining or a shortening:', len([l for l in made if 'WITH' in l or 'SHORTENED' in l]), '; LEFT OUT', len([l for l in out if l.startswith('LEFT OUT')]), '; NOT MADE among them', len([l for l in out if 'NOT MADE' in l]), '; MINE lines', len([l for l in out if ': MINE:' in l]))
