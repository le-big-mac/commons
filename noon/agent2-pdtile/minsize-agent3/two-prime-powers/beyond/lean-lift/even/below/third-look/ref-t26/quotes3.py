# Quotations of the changed sentences against their sources; stale sentences; who takes T26.
import re, os, sys
ROOT = '/home/agent3/lean/lift-check/even/'
B = ROOT + 'below/'
new = open(B + 't26/result.final.md', encoding='utf-8').read()
old = open(B + 't26/result.as-at-second-look.md', encoding='utf-8').read()
def flat(s): return re.sub(r'\s+', ' ', s)
def rd(p): return open(p, encoding='utf-8').read()

print('== 1. the eight "Given" lines at their sources ==')
blk = new[new.index('**The tracing (ADDED AFTER THE SECOND LOOKS'):new.index('**What I read.**')]
items = re.findall(r'- \*\*(N[PU]\(\d+\) = \d+): (\w+), (Lemma \w+)\*\* \(`([^`]+)`, line (\d+)\)\. Head and "Given", whole:\n\n  > (.*)\n', blk)
print('items found:', len(items))
STEMS = [r'β\((1[89]|2[0-4])\)', r'\bb\((1[89]|2[0-4])\)', r'\bO\((1[89]|2[0-4])\)', '57604', '219190', '836930', '3206110', '65526', '248462', '947100',
         r'Theorem A(18|19|2[0-4])', r'Corollary B(18|19|2[0-4])', 'joined', 'as the brief', r'Theorem J', r'Theorem 1\b', r'Lemma S\d+']
srcs = {}
for num, txt, lem, path, line, quote in items:
    p = ROOT + path
    ex = os.path.exists(p)
    if not ex:
        print('  %s %s: source %s NOT FOUND' % (txt, lem, path)); continue
    lines = rd(p).split('\n'); srcs[txt + ' ' + lem] = (p, lines)
    L = lines[int(line) - 1]
    starts = L.startswith(quote)
    # is the quote the head and the whole "Given" (ends at the closing "*" of the Given)?
    rest = L[len(quote):len(quote) + 80] if starts else ''
    occ = sum(1 for l in lines if quote in l)
    hits = [s for s in STEMS if re.search(s, quote)]
    print('  %s %s (%s): line %s begins with the quotation: %s; lines holding it: %d; quotation ends with "*": %s; what follows in the line: %r; stems in it: %s' % (
        txt, lem, num, line, starts, occ, quote.endswith('*'), rest[:60], hits))
    # the number of the lemma in its line or text
    n = num.split('= ')[1]
    print('      number %s in the lemma\'s line: %s' % (n, n in L))

print('\n== 2. "the numbers for few elements" bullets of T21 and T23 ==')
for key in ('T21 Lemma B21', 'T23 Lemma B23'):
    p, lines = srcs[key]
    for i, l in enumerate(lines, 1):
        if 'numbers for few elements' in l and l.lstrip().startswith('- '):
            print('  %s line %d: length %d; ends: %r' % (key, i, len(l), l[-140:]))
            print('     holds "Lemma B17 (seventeen: |N| ≤ 4448)":', 'Lemma B17 (seventeen: |N| ≤ 4448)' in l, '; ends with it (up to the full stop):', l.rstrip().rstrip('.').endswith('Lemma B17 (seventeen: |N| ≤ 4448)'), '; stems:', [s for s in STEMS if re.search(s, l)])
            if not l.rstrip().rstrip('.').endswith('Lemma B17 (seventeen: |N| ≤ 4448)'):
                j = l.index('Lemma B17 (seventeen: |N| ≤ 4448)') if 'Lemma B17 (seventeen: |N| ≤ 4448)' in l else 0
                print('     after it:', repr(l[j:j + 900]))

print('\n== 3. statements of the eight texts whose own "Given" holds a stem of a value for 18+ ; and are they named by the eight "Given" lines ==')
for key, (p, lines) in srcs.items():
    quote = [q for (num, txt, lem, path, line, q) in items if txt + ' ' + lem == key][0]
    named = re.findall(r'(Lemma [A-Z]\w*[′⁺]?|Tools? [\w′]+(?: and [\w′]+)?|Rule R\d+′?|Fact E\d*|Remark [\w.]+|Statement \w+⁺?|Propositions? \w+(?: and \w+)?)', quote.split('*Given:')[1])
    bad = []
    for i, l in enumerate(lines, 1):
        m = re.match(r'\s*(?:- )?\*\*((?:Lemma|Tool|Tools|Rule|Fact|Remark|Statement|Proposition|Theorem|Corollary)[^*]{0,120})\*\*\s*\*Given:([^*]*)\*', l)
        if m:
            hs = [s for s in STEMS if re.search(s, m.group(2))]
            if hs: bad.append((i, m.group(1)[:50], hs))
    print('  %s: names %s' % (key, named))
    for i, h, hs in bad:
        short = re.match(r'((?:Lemma|Tool|Tools|Rule|Fact|Remark|Statement|Proposition|Theorem|Corollary) [\w′⁺.]+)', h)
        nm = short.group(1) if short else h
        print('      line %d  %s  — "Given" holds %s ; named by the lemma\'s "Given": %s' % (i, h, hs, any(nm == x or nm in x for x in named)))

print('\n== 4. the plan ==')
plan = rd(B + 'plan/plan-below.md'); fp = flat(plan)
q = 'By the Rules alone at 24, with the exact inputs: 0.96290, against the exact 0.93619'
print('  quotation in the plan (line breaks taken out):', fp.count(q), '; "3297596" in the plan:', fp.count('3297596'), '; "0.96290":', fp.count('0.96290'))
i = fp.find(q)
if i >= 0:
    print('  context:', fp[max(0, i - 300):i + len(q) + 200])
    # which section
    heads = [(m.start(), m.group(0)) for m in re.finditer(r'\n#+ [^\n]*', plan)]
    pi = plan.find('By the Rules alone at 24')
    print('  section head before it:', [h for s, h in heads if s < pi][-1].strip() if pi >= 0 else 'not found unflattened')

print('\n== 5. referees\' words quoted in the added sentences ==')
ta = flat(rd(B + 'report-referee-ta-2.md')); tb = flat(rd(B + 'report-referee-tb-2.md'))
for src, name, qs in ((ta, 'ta-2', ['Statement (I) stands by my own program: every number of (I) (a), (b), (c) is reproduced and X_I(m)²·m < 4^m holds for the seven sizes.', 'not traced', 'and no other row overtakes them']),
                      (tb, 'tb-2', ['Statement (I) is what my program found, in every number and every row.', 'as far as that tracing reaches', 'and at those of the statements they name', 'in no text that the referee read', 'follows from (I) already, given what (I) is given', 'needs os(21) ≤ 230416 in the row (21,2)', 'in the place of the numbers', 'none of the four joined statements of (II); J\'s numbers stay given Theorem V (a) of a combination text', 'the values that (II) is given, four joined statements, are', 'the proofs searched for the stems, not read', '34 statements one level down', 'Lemma B17 (seventeen: |N| ≤ 4448)'])):
    for x in qs:
        print('  %s: %d  %r' % (name, src.count(x), x[:90]))
fo = flat(old)
for x in ['Everything that is changed or added after the reports, statement (I) with its proof and tests among it, has been read by nobody.', 'statement (I) is.', 'that no text draws', 'the exact values that (II) takes are', 'two programs agree', 'A referee should form the table', 'the one run with four', 'was not run']:
    print('  second-look copy: %d ; final: %d  %r' % (fo.count(x), flat(new).count(x), x[:80]))

print('\n== 6. stems of an older state in the final text, each sentence ==')
fn = flat(new)
sents = re.split(r'(?<=[.;])\s+', fn)
for stem in ['did not trace', 'not traced', 'traced nowhere', 'is unread', 'unread\\.', 'two programs', 'was not run', 'no text draws', 'not yet', 'four N-lemmas', 'form C', 'I did not run', 'no joined statement']:
    hs = [s for s in sents if re.search(stem, s)]
    print('  -- %r: %d sentences' % (stem, len(hs)))
    for s in hs: print('       ', s[:330])

print('\n== 7. counts ==')
fd = rd(B + 't26/formd26.out')
print('  formd26.out: lines beginning "RESULT":', sum(1 for l in fd.split('\n') if l.startswith('RESULT')), '; holding "FAILS":', sum(1 for l in fd.split('\n') if 'FAILS' in l))
print('  "read by nobody" in final:', fn.count('read by nobody'), '; in second-look copy:', fo.count('read by nobody'))
print('  "follows from (I) already" in final:', fn.count('follows from (I) already'), '; with ", given what (I) is given":', fn.count('follows from (I) already, given what (I) is given'))

print('\n== 8. which other final texts of the round name T26 and its numbers ==')
for role in ['r', 'j', 'sa', 'sb', 'l1', 'n1', 't200', 'l2a', 'l2b', 'e']:
    p = B + role + '/result.final.md'
    if not os.path.exists(p):
        print('  %s: no result.final.md' % role); continue
    t = flat(rd(p))
    c = {k: t.count(k) for k in ['T26', '44519516880', '44392644048', '12895052', '11408821218', 'X_I', 'X_II', 'Theorem T26']}
    print('  %-5s' % role, c)
