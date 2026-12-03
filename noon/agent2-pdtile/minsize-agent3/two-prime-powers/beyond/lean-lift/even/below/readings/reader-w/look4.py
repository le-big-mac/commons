import re, glob
D = '/home/agent3/pq2/rule-drafts/round-sec50/'
B = '/home/agent3/lean/lift-check/even/below/'
P = '/home/agent3/signspicture/v15/'
h = open(P + 'picture.html', encoding='utf-8').read()
txt = re.sub(r'<[^>]+>', ' ', h); txt = re.sub(r'\s+', ' ', txt)
for w in ('@@', '3 December', 'fifteenth', 'section 50', 'fresh instance', 'blue'):
    ms = [m.start() for m in re.finditer(re.escape(w), txt)]
    print('html-text', repr(w), len(ms))
    for p in ms[:3]:
        print('    …' + txt[max(0, p-230):p+330] + '…')
import os
print('files in v15:', sorted(os.listdir(P))[:30])
# places of three pieces not seen at the first reading
for name, pats in (('note.candidate.md', ['since section 50, on paper and given the texts that its joining text names: β(m)·√m < 0.997356 for every m.', '· section 50: `lean-lift/even/below/`']), ('front.candidate.md', ['| In the night of 2 to 3 December: the share of bad signings'])):
    t = open(D + name, encoding='utf-8').read()
    for p in pats:
        ms = list(re.finditer(re.escape(p), t))
        print('---', name, len(ms), p[:40])
        for m in ms[:1]:
            print('   …' + t[max(0, m.start()-420):m.start()+50].replace('\n', ' ⏎ '))
# sheets recount
tot = mid = midcame = low = 0; nfiles = 0
for f in sorted(glob.glob(B + 'score-*.md')):
    nfiles += 1
    for l in open(f, encoding='utf-8'):
        if not l.startswith('|'): continue
        cells = [c.strip() for c in re.split(r'(?<!\\)\|', l.strip().strip('|'))]
        if len(cells) < 5: continue
        if not re.fullmatch(r'\d+[a-z]?', cells[0]): continue
        try: o = float(cells[2])
        except ValueError:
            print('   unparsed odds', f.split('/')[-1], cells[0], cells[2][:30]); continue
        came = cells[3].lower().startswith('yes')
        tot += 1
        if 0.5 < o < 0.9:
            mid += 1; midcame += came
print('score files', nfiles, 'rows', tot, 'odds above 0.5 and below 0.9:', mid, 'of which came', midcame)
S = open(D + 'section-50.draft.md', encoding='utf-8').read(); Pc = open(D + 'pieces50.md', encoding='utf-8').read(); R = open(D + 'read50-candidate.txt', encoding='utf-8').read(); O = open(D + 'owner-note50.txt', encoding='utf-8').read()
for k, src, o in [('S', S, "up to 200 the joining text's comparison has 0.99049 at every size."), ('S', S, "That is the induction's room; the table's is less:"), ('P', Pc, 'under statement 4 ("Below 1/√m", "Against statement 3", its status and "Where")'), ('R', R, 'the first sentence and the part "Whose is what" of each of the other ten texts'), ('S', S, 'the same step with cruder terms that hold for every size (second author)'), ('P', Pc, 'what the referees required were changes of wording, of what is named as given, of side numbers and of credit, and in places a step or a proof to be added;'), ('S', S, 'I had started them on texts as returned.'), ('S', S, 'a fresh instance read the new version (the page says what it checked).'), ('O', O, 'One more fresh instance read the new version.'), ('O', O, 'now lies below the level 1 for every number of marks.'), ('R', R, 'and each short piece at its place on the candidate pages'), ('S', S, "not theirs but my briefs' are the way"), ('R', R, 'It required seventeen changes, which are made:')]:
    print(k, src.count(o), '|', o[:60])
