"""The reader of section 44, second look: (1) the four texts as they stand are the texts as first read with the reader's
42 replacements, each applied once, and nothing else; (2) read44.txt is the reader's draft with the one sentence of
read44-mine.txt; the count words of the three new sentences; (3) every Old/New of this second look stands once in its
source.  Reads only.  usage: second_look44.py"""
import io, json, os, re
H = os.path.expanduser
D = H('~/pq2/rule-drafts/round-sec44/'); HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
def rd(p): return io.open(p, encoding='utf-8').read()
S, P, I, O = 'section-44.draft.md', 'pieces44.md', 'index-line44.txt', 'owner-note44.txt'
# the pairs of the first look, from the reader's own check program (the lines between 'F = []' and 'order = []')
src = rd(HERE + 'check_reader44.py'); chunk = src[src.index('F = []'):src.index('order = []')]
ns = {'S': S, 'P': P, 'I': I, 'O': O}; exec(chunk, ns); F = ns['F']
print('(1) pairs of the first look: %d (%d REQUIRED, %d OFFERED)' % (len(F), sum(1 for f in F if f[1] == 'REQUIRED'), sum(1 for f in F if f[1] == 'OFFERED')))
J = json.load(open(D + 'findings-reader.json'))
same = len(J) == len(F) and all(j['old'] == f[3] and j['new'] == f[4] and j['kind'] == f[1] and j['where'][0][0] == f[2] for j, f in zip(J, F))
print('    the coordinator\'s parsed list equals mine, pair for pair:', same)
for name in (S, P, I, O):
    t = rd(D + 'as-first-read/' + name); n = 0
    for num, mark, s, old, new in F:
        if s != name: continue
        assert t.count(old) == 1, (name, old[:60]); t = t.replace(old, new); n += 1
    now = rd(D + name)
    print('    %-22s %2d replacements; as first read + replacements == as it stands: %s; each New once: %s' % (name, n, t == now, all(now.count(f[4]) == 1 for f in F if f[2] == name)))
# (2) the paragraph and the two sentences
rep = rd(D + 'report-reader.md'); k = rep.index('## Draft for `@@READ44@@`'); e = rep.index('## What I did not do'); draft = rep[k:e].split('\n', 1)[1].strip()
mine = rd(D + 'read44-mine.txt').strip(); r44 = rd(D + 'read44.txt')
print('(2) read44.txt == draft + one sentence of mine:', r44 == draft + ' ' + mine + '\n', '; asterisks in it:', r44.count('*'), '; words:', len(r44.split()))
clauses = draft[draft.index('It required sixteen changes'):draft.index('It offered fifteen more.')]
print('    clauses after "It required sixteen changes ...:" (split at ";"):', len(clauses.split(':', 1)[1].split(';')))
for name in ('read44.txt', 'read44-mine.txt', 'readindex44.txt', 'readowner44.txt'):
    t = rd(D + name); print('    %-18s count words: %s' % (name, re.findall(r'\b(?:sixteen|fifteen|thirteen|fourteen|twelve|six|two|one|three|34|16|8|52|58)\b', t)))
# (3) the replacements of this second look
N = []
def add(mark, s, old, new): N.append((mark, s, old, new))
add('REQUIRED', S,
    "From twenty-six elements on those runs were too short to mean much;",
    "In those lists no run for twenty-four reached even section 42's count (the known case was found only in the tests, which were given the first split and the level of the planner's multiset), and from twenty-six elements on the runs were too short to mean much;")
add('REQUIRED', 'readowner44.txt',
    "it found no number that the records contradict and required sixteen changes of wording, which are made.",
    "it found the numbers of the lemma and of the runs as the records have them and required sixteen changes, which are made: none of a number of the lemma, several of sentences that said more than the records.")
add('REQUIRED', 'read44.txt',
    "and section 43 and the front page as posted.",
    "section 43 as posted, and of the front page as posted the two places where the new row and sentence go.")
add('REQUIRED', 'read44.txt',
    "the author's last report whole and its earlier ones in parts,",
    "the author's last report whole, the two before it in parts and of its first the headings (its text is the lemma as returned, which was searched for words),")
add('OFFERED', S,
    "So for twenty-six to thirty-two these lists say little, and for thirty-two next to nothing.",
    "So these lists say little for any size (for twenty-four no run of theirs reached section 42's count), and for thirty-two next to nothing.")
add('OFFERED', S,
    "(their error files say so) (two of the six at their first count, so that they made none; one after its whole time, in the count of its best multiset at the end)",
    "(their error files say so: two of the six at their first count, so that they made none; one after its whole time, in the count of its best multiset at the end)")
add('OFFERED', S,
    "and two lists of 58 runs for twenty-four to thirty-two elements",
    "and 58 runs in two lists for twenty-four to thirty-two elements")
add('OFFERED', S,
    "the runs for twenty-four cover the main row and the first splits (16,4,4), (14,6,4) and (12,6,6), with three, one and one runs of ten minutes, and no modulus with 49.",
    "the runs for twenty-four cover the main row, and the first splits (16,4,4), (14,6,4) and (12,6,6) with three, one and one runs of ten minutes; none is on a modulus with 49.")
add('OFFERED', S,
    "the texts on the rows are not started.",
    "the plan's thirteen other texts are not started.")
add('OFFERED', P,
    "a lemma for twenty-four elements at divisors prime to 3, with a proof on paper and two referees, and searches that take pairs apart;",
    "a lemma for twenty-four elements at divisors prime to 3, and searches that take pairs apart;")
add('OFFERED', P,
    "which found the known count for twenty-four again and nothing above",
    "which found the known count for twenty-four again in its tests and nothing above")
add('OFFERED', O,
    "The other thirteen are not begun, so",
    "The plan's other thirteen pieces are not begun, so")
add('OFFERED', 'read44.txt',
    "and that no run with a pattern reached its size's number;",
    "and that no run with a pattern reached its size's number; that every run holds the tree of classes modulo the powers of 3;")
bad = 0; T = {}
for mark, s, old, new in N:
    T.setdefault(s, rd(D + s)); c = T[s].count(old)
    if c != 1 or new in T[s] or old == new: bad += 1; print('FAULT', c, s, old[:60])
print('(3) replacements of the second look: %d (%d REQUIRED, %d OFFERED); faults: %d' % (len(N), sum(1 for n in N if n[0] == 'REQUIRED'), sum(1 for n in N if n[0] == 'OFFERED'), bad))
print('    by source:', {s: sum(1 for n in N if n[1] == s) for s in sorted({n[1] for n in N})})
# two facts that the new words lean on
old_s = rd(D + 'as-first-read/' + S); print('    "finds its known case" in the section as first read:', old_s.count('finds its known case'), '; "three reports" in the pieces as first read:', rd(D + 'as-first-read/' + P).count("the author's three reports"))
print('    headings of report-n24.md were listed in the first look; its text was not read: said in this look')
print()
for mark, s, old, new in N: print('%s %s\nOld: ``%s``\nNew: ``%s``\n' % (mark, s, old, new))
