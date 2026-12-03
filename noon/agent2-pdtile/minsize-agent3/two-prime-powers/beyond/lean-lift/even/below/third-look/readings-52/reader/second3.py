"""Second look: the briefs' sentences on what is taken of T26 and of J; the group words of the section, a sentence
to a line; uniqueness of the Old stretches of the second report; quotations of the New stretches."""
import io, re
S = '/home/agent3/pq2/rule-drafts/round-sec52/'
T = '/home/agent3/lean/lift-check/even/below/third-look/'
def rd(p): return io.open(p, encoding='utf-8').read()
def flat(s): return re.sub(r'\s+', ' ', s).strip()
def sents(par): return [s for s in re.split(r'(?<=[.;:!?])\s+(?=[A-Z("*`\[|−\-0-9])', par) if s.strip()]
for f, pat in (('brief-third-look-t26.md', r'no later text takes'), ('brief-third-look-j.md', r'Lemma J1 \(i\)'), ('brief-third-look-sb.md', r'Theorem 5 \(iii\)')):
    t = flat(rd(T + f)); print('==', f)
    for s in sents(t):
        if re.search(pat, s): print('  *', s[:560])
sec = rd(S + 'section-52.draft.md')
print('== group words in the section')
for para in sec.split('\n\n'):
    head = para[:40].replace('\n', ' ')
    for s in sents(flat(para)):
        if re.search(r'\bnine\b|\bninth\b|\beleven\b|\btwelve\b|\btwelfth\b|\bthe eight\b|\beight\b|\bthree more\b|\bFour things\b|\ball eleven\b', s):
            print('[%s] %s' % (head[:28], s[:330]))
print('== Old stretches of the second report')
src = {f: rd(S + f) for f in ('section-52.draft.md', 'pieces52.md', 'index-line52.txt', 'owner-note52.txt')}
OLD = [
 ('section-52.draft.md', 'One thing came out that nobody had seen: the number taken as the third sum is carried only by the line that was new.'),
 ('section-52.draft.md', 'Those three are what the texts under the joined statements take of it.'),
 ('section-52.draft.md', 'Four things that reports say outside their numbered findings are not in my counts:'),
 ('section-52.draft.md', 'a dated bracket stands there too.'),
 ('section-52.draft.md', 'The three reports together have no finding of the first kind, 5 on what is given and 24 others.'),
 ('section-52.draft.md', '(by my count 11)'),
 ('section-52.draft.md', 'that table tells the sentence\'s standing.'),
 ('section-52.draft.md', 'a change made in one part and not in another). **The one clause.** In the text'),
 ('section-52.draft.md', 'What it did not have: that the third sum is carried only by the new line,'),
 ('pieces52.md', 'and the Rules for every even size read whole by a twelfth: no lemma'),
 ('pieces52.md', 'and the Rules for every even size read whole by a twelfth, with counts of its own: they stand.'),
 ('pieces52.md', 'as a first look, by a twelfth (section 52)'),
 ('section-52.draft.md', 'none of the eleven checked an unchanged proof again, but for that one paragraph;'),
 ('section-52.draft.md', '**What they found right.** Each of the eight says'),
 ('section-52.draft.md', 'the ninth and the look at the text for 202 elements on also name slips'),
 ('owner-note52.txt', '(I first sent nine and left three texts out as not needed for the result.'),
 ('section-52.draft.md', 'Before the nine were started I sealed what I expected'),
 ('section-52.draft.md', '**What is given, short or wrong: the ten.**'),
]
for f, o in OLD: print(src[f].count(o), f[:12], o[:80])
rep = {d: flat(rd(T + 'report-third-look-%s.md' % d)).replace('**', '') for d in ('sb', 'j', 't26')}
QU = [('sb', 'by the exact expression T/(1 − q) of the final text and by the printed bracket'), ('sb', 'It needs none'), ('j', 'Nothing outside this text is missing.'), ('t26', 'The theorem is not touched'), ('t26', 'Nothing reaches (I) by it'), ('t26', 'E carries T200\'s sentence'), ('sb', 'With J\'s upper bound'), ('sb', 'The text does not print the value'), ('t26', 'all seven required changes are made'), ('sb', 'Point 4, new mathematics: holds.'), ('j', 'Point 4 (new mathematics): holds.'), ('t26', 'New mathematics in the changes: holds'), ('j', 'I went once through the proof of Lemma J1, (F2), the evenness line and the proof of Remark J7.'), ('sb', 'Every required change is made as asked or made otherwise and rightly; none is left unmade.'), ('j', 'Point 2 (what was required): holds.'), ('sb', 'N, the one text that takes from inside the proof, takes it in the form it now has.')]
for d, q in QU: print(rep[d].count(flat(q)), d, q[:80])
note = flat(rd(S + 'note.candidate.md'))
for q in ['(its own tracing, at its second look, read by nobody; no proof read)', 'traced the "Given" lines of the eight lemma texts and of the statements that they name']:
    print(note.count(q), 'in the candidate note:', q[:80])
