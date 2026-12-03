# Look-ups at the sources for the last replacements of text a (Theorem L).  Reads only; line breaks taken out.
import re, sys, difflib, hashlib
B = '/home/agent3/lean/lift-check/even/below/'
def rd(p): return open(p, encoding='utf-8').read()
def norm(s):
    s = s.replace('\\*', '\x00').replace('*', '').replace('\x00', '\\*')
    return re.sub(r'\s+', ' ', s)
SRC = {}
for role in ['r', 't200', 'n1', 'l1']:
    for v in ['final', 'as-at-second-look', 'as-returned']:
        SRC[(role, v)] = rd(B + role + '/result.' + v + '.md')
L2 = rd(B + 'l2a/result.final.md'); L2old = rd(B + 'l2a/result.as-at-second-look.md')
print('A. sha256 of the final texts'); 
for role in ['r', 't200', 'n1', 'l1', 'l2a']:
    print('  ', role, hashlib.sha256(open(B + role + '/result.final.md', 'rb').read()).hexdigest())
def part(text, start_re, end_re):
    lines = text.split('\n'); out = []; on = False
    for ln in lines:
        if not on and re.match(start_re, ln): on = True; out.append(ln); continue
        if on and re.match(end_re, ln): break
        if on and ln.strip(): out.append(ln)
    return out
PARTS = {'r': (r'^## 2\. ', r'^## 3\. '), 't200': (r'^## 2\. ', r'^## 3\. '), 'n1': (r'^## 2\. ', r'^## 3\. '), 'l1': (r'^## 2\. ', r'^## 3\. ')}
print('\nB. statement parts (## 2. up to ## 3.), as at the second looks against final: lines that differ')
for role in ['r', 't200', 'n1', 'l1']:
    a = part(SRC[(role, 'as-at-second-look')], *PARTS[role]); b = part(SRC[(role, 'final')], *PARTS[role])
    sa, sb = set(a), set(b)
    print('  %s: %d lines at second look, %d final; %d of the second-look lines stand word for word; %d final lines new or changed' % (role, len(a), len(b), sum(1 for x in a if x in sb), sum(1 for x in b if x not in sa)))
    for x in b:
        if x not in sa:
            # nearest old line
            best = max(a, key=lambda y: difflib.SequenceMatcher(None, y[:300], x[:300], autojunk=False).ratio())
            aw, bw = best.split(), x.split()
            sm = difflib.SequenceMatcher(None, aw, bw, autojunk=False)
            print('    FINAL LINE: %s …' % x[:110])
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag != 'equal':
                    print('       [%s] - %s\n            + %s' % (tag, ' '.join(aw[i1:i2])[:700], ' '.join(bw[j1:j2])[:1500]))
print('\nC. statement lines, as returned against final')
def stand(role, start_re, end_re, label):
    a = part(SRC[(role, 'as-returned')], start_re, end_re); b = part(SRC[(role, 'final')], start_re, end_re)
    sb = set(b); sa = set(a)
    st = [x for x in a if x in sb]
    print('  %s: %d lines as returned, %d stand word for word, %d do not; final has %d lines, %d not in as-returned' % (label, len(a), len(st), len(a) - len(st), len(b), sum(1 for x in b if x not in sa)))
    for x in a:
        if x not in sb: print('      differs (as returned): %s' % x[:120])
    return a, b
# T200: the two statements = from the line "**Theorem T200 (I\*)" to "## 3."
stand('t200', r'^\*\*Theorem T200 \(I\\\*\)', r'^## 3\. ', "T200's two statements (from the head of (I*) to part 3)")
stand('t200', r'^## 2\. ', r'^## 3\. ', "T200's part 2 with its heading")
stand('n1', r'^\*\*Theorem N ', r'^\*\*Remark N6', "N's Theorem N (head to before Remark N6)")
a, b = stand('l1', r'^## 2\. ', r'^## 3\. ', "L1's part 2 with its heading")
print('     L1 final part 2 lines not in the text as returned:')
sa = set(a)
for x in b:
    if x not in sa: print('        %s' % x[:140])
print('\nD. quotations and stems (count of places; line breaks and bold marks taken out)')
Q = [
 ('t200', 'no os(15), os(17)'),
 ('t200', 'No number of the text as returned has changed, and no clause of (a), (b), (c) of either statement'),
 ('t200', 'No number of a numbered statement has changed'),
 ('t200', "Without `kpairs/p2`'s Lemma J (ii) and Lemma J′ (and then without Lemma A4): |N′(B)| ≤ 2^m·U°(m), where U°(m) has Direct(p, j, m) + Σ_att T_C(d\\*, m) in the place of the maximum, and NP°(m) := 2·⌊2^(m−1)·U°(m)⌋."),
 ('t200', 'sa\'s final text writes no inequality "|N′(B)| ≤ NP°(m)"'),
 ('t200', 'sa, Theorem A, its second inequality, with Theorem B (b), and one line drawn here'),
 ('t200', "Given: sa's Theorem A, its second inequality; (H) of R's Facts."),
 ('t200', 'the first seventeen of its list'),
 ('t200', 'the numbers are those of (I\\*)'),
 ('t200', 'the smaller number is taken, as (O5) says'),
 ('t200', 'b(1), …, b(17), NP(2), …, NP(24), NU(1), …, NU(23) and os(3), …, os(13)'),
 ('t200', 'what is changed or added after the second looks has been read by nobody'),
 ('t200', 'Added after the second looks'),
 ('t200', 'inputs200.out'), ('t200', 'inputs200.py'), ('t200', '4384'), ('t200', '22, 28, 78'),
 ('n1', 'Theorem N (a) and (b) give, for every even r > 200, a bound ν̄(r)·C(r, r/2) by a step function that does not rise: for (a) 0.016281 for 202 ≤ r ≤ 398, 0.015891 for 400 ≤ r ≤ 1000, 0.015667 from 1002 on'),
 ('n1', 'Theorem N (a) and (b) give NP(r) ≤ ν̄(r)·Z(r) for every even r > 200'),
 ('n1', 'for the texts that take the theorem: what rises and what does not'),
 ('n1', "Form (a) takes no lemma of `kpairs/p2`, so no transferred lemma; it is not free of the limit texts' weights"),
 ('n1', '|N′(B)| ≤ ν°(m₀)·C(m, m/2), and ν°(202) < 0.016281, ν°(400) < 0.015891, ν°(1002) < 0.015667'),
 ('n1', 'for every even m ≥ m₀'),
 ('n1', 'Let m₀ ∈ {202, 400, 1002}'),
 ('n1', 'the signings whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3'),
 ('n1', 'what the last replacements changed has been read by nobody'),
 ('n1', 'read by nobody'),
 ('l1', 'Let r be odd, r ≥ 201. Then:'),
 ('l1', 'keeping the parities apart, each family with the check at the first size of its own parity, is safe'),
 ('l1', 'For a text that takes Statements 1, 2 and 6'),
 ('l1', 'Statements 6 and 7 are about the number U(r). That U(r) bounds anything is not proved here: it is R\'s Statement 3'),
 ('l1', 'for all integers m ≥ 1 and 0 ≤ t ≤ m − 1'),
 ('l1', 'Changed after the second looks'),
 ('l1', 'U(r)/M(r) ≤ ū(r) := 0.190110 + 0.85/r'),
 ('r', 'for any r'),
 ('r', 'for the clause (os): Statement 2 with (O6), Remark O7 (with Remark F4)'),
 ('r', 'the last replacements'), ('r', 'have been read by nobody'), ('r', 'Remark O7'), ('r', '22, 28, 78'),
]
for role, q in Q:
    c = [norm(SRC[(role, v)]).count(norm(q)) for v in ['as-returned', 'as-at-second-look', 'final']]
    inl2 = norm(L2).count(norm(q))
    print('  [%s] returned %d, second look %d, final %d | in text a final: %d | %s' % (role, c[0], c[1], c[2], inl2, q[:95]))
print('\nE. every quoted string of text a (final), 20 characters or more: where it stands')
qs = []
for ln in L2.split('\n'):
    for m in re.finditer(r'"([^"]{20,})"', ln): qs.append(m.group(1))
seen = set(); nq = 0
OTH = {'l2aa-2': rd(B + 'report-referee-l2aa-2.md'), 'l2ab-2': rd(B + 'report-referee-l2ab-2.md'), 'l2ac-2': rd(B + 'report-referee-l2ac-2.md'), 'text-a-second-look': L2old}
newq = set()
for ln in L2old.split('\n'):
    for m in re.finditer(r'"([^"]{20,})"', ln): newq.add(m.group(1))
for q in qs:
    if q in seen: continue
    seen.add(q); nq += 1
    where = []
    for role in ['r', 't200', 'n1', 'l1']:
        f = norm(SRC[(role, 'final')]).count(norm(q)); s2 = norm(SRC[(role, 'as-at-second-look')]).count(norm(q))
        if f or s2: where.append('%s final %d / second look %d' % (role, f, s2))
    for k, t in OTH.items():
        c = norm(t).count(norm(q))
        if c: where.append('%s %d' % (k, c))
    tag = 'NEW ' if q not in newq else 'old '
    print('  %s%s | %s' % (tag, '; '.join(where) if where else 'NOWHERE among the four finals, the three second reports, the second-look copy', q[:110]))
print('  quoted strings:', nq)
