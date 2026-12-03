"""Second look, the checks: pairs as made; counts of the three new diffs and all eleven; minutes; quotations of the
section in the reports; the pieces at their places; the paragraph of sb in the new sentence diff."""
import io, re, json
S = '/home/agent3/pq2/rule-drafts/round-sec52/'
T = '/home/agent3/lean/lift-check/even/below/third-look/'
def rd(p): return io.open(p, encoding='utf-8').read()
def flat(s): return re.sub(r'\s+', ' ', s).strip()
J = json.load(io.open(S + 'findings-reader.json', encoding='utf-8'))
files = ['section-52.draft.md', 'pieces52.md', 'index-line52.txt', 'owner-note52.txt']
src = {f: flat(rd(S + f)) for f in files}
old = {f: flat(rd(S + 'as-read/' + f)) for f in files}
ap = rd(S + 'apply_reading52.out').split('\n')
left = set(int(m.group(1)) for l in ap for m in [re.match(r'LEFT TO MY OWN WORDING: pair (\d+)', l)] if m)
print('== 1. pairs: made (New once, Old gone) or not')
made = 0; bad = []
for i, p in enumerate(J):
    o, w = flat(p['old']), flat(p['new'])
    co = {f[:8]: src[f].count(o) for f in files if src[f].count(o)}
    cw = {f[:8]: src[f].count(w) for f in files if src[f].count(w)}
    ob = {f[:8]: old[f].count(o) for f in files if old[f].count(o)}
    st = 'LEFT' if i in left else 'MADE?'
    ok = (i not in left) and sum(cw.values()) == 1 and not co
    if i not in left:
        made += ok
        if not ok: bad.append(i)
    print('%2d %-5s %-8s old now %s new now %s (old as read %s) | %s' % (i, st, p['kind'], co or 0, cw or 0, ob or 0, o[:50]))
print('pairs', len(J), ' left', len(left), ' not left', len(J) - len(left), ' of them New once and Old gone:', made, ' others:', bad)
print('== 2. diffs')
roles = ['r', 'sa', 't200', 'n1', 'l1', 'l2a', 'l2b', 'e', 'sb', 'j', 't26']
W = {}; N = {}
for d in roles:
    L = rd(T + 'changes-%s.sentences.diff' % d).split('\n'); add = [l for l in L if l.startswith('+') and not l.startswith('+++')]
    N[d] = len(add); W[d] = sum(len(l.split()) for l in add)
    print('%-5s %4d %5d' % (d, N[d], W[d]))
print('words: eight', sum(W[d] for d in roles[:8]), ' three', sum(W[d] for d in roles[8:]), ' eleven', sum(W.values()), '; sentences: three', sum(N[d] for d in roles[8:]), ' eleven', sum(N.values()))
def mins(x, y): return (int(y[:2]) * 60 + int(y[3:5])) - (int(x[:2]) * 60 + int(x[3:5]))
t2 = rd(T + 'launch-time-third-look-2.txt').strip(); t1 = rd(T + 'launch-time-third-look.txt').strip()
for d in ('sb', 'j', 't26'): print(d, 'launch', t2, 'back', rd(T + 'return-time-%s.txt' % d).strip(), 'minutes', mins(t2, rd(T + 'return-time-%s.txt' % d).strip()))
print('second launch after the first by minutes:', mins(t1, t2))
print('findings: GIVEN', 10 + 1 + 2 + 2, ' WORDING', 57 + 5 + 10 + 9, ' all', 1 + 10 + 1 + 2 + 2 + 57 + 5 + 10 + 9, '; three: GIVEN', 1 + 2 + 2, 'WORDING', 5 + 10 + 9)
print('== 3. quotations of the section (stretches between double quotes found in a report or in the reader\'s report)')
rep = {d: flat(rd(T + ('report-full-look-r4.md' if d == 'r4' else 'report-third-look-%s.md' % d))).replace('**', '') for d in roles + ['r4']}
rep['reader'] = flat(rd(S + 'report-reader.md')).replace('**', '')
sec = rd(S + 'section-52.draft.md'); paras = sec.split('\n\n')
for k, para in enumerate(paras):
    if not para.startswith('**The second part') and not para.startswith('**In short') and not para.startswith('**The sealed'): continue
    pos = [m.start() for m in re.finditer('"', para)]; i = 0
    while i < len(pos):
        best = None
        for j in range(len(pos) - 1, i, -1):
            s = flat(para[pos[i] + 1:pos[j]])
            if len(s) < 10: continue
            hits = [d for d in rep if s in rep[d]]
            if hits: best = (j, s, hits); break
        if best:
            j, s, hits = best; print('para %d: [%s%s] in %s' % (k, s[:80], '…' if len(s) > 80 else '', hits)); i = j + 1
        else:
            j = i + 1
            if j < len(pos): print('para %d: NOT FOUND as a whole: [%s]' % (k, flat(para[pos[i] + 1:pos[j]])[:90]))
            i += 2
print('== 4. sb paragraph in the author\'s sentence diff')
L = rd(T + 'changes-sb.sentences.diff').split('\n')
a = [l.rstrip() for l in rd('/home/agent3/lean/lift-check/even/below/sb/result.as-at-second-look.md').split('\n') if l.strip()]
b = [l.rstrip() for l in rd('/home/agent3/lean/lift-check/even/below/sb/result.final.md').split('\n') if l.strip()]
def sents(par): return [s for s in re.split(r'(?<=[.;:!?])\s+(?=[A-Z("*`\[|−\-0-9])', par) if s.strip()]
par = [l for l in b if l.startswith('(iii) *Two bounds for c.*')][0]; ssa = set(s for l in a for s in sents(l))
plus = set(l[1:] for l in L if l.startswith('+') and not l.startswith('+++'))
S_ = sents(par)
for s in S_:
    print(('new-by-set ' if s not in ssa else '           ') + ('PLUS-in-diff ' if s in plus else '             ') + s[:70])
print('sentences', len(S_), ' not in the earlier copy (set):', sum(1 for s in S_ if s not in ssa), ' + lines of the diff among them:', sum(1 for s in S_ if s in plus))
