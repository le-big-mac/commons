# Referee j22a: the short phrases in straight double quotes that stand in the joining text's
# OWN prose (outside its quoted blocks and outside its curly quotations), held against the
# final texts, the copies as at the second looks, the briefs and section 41.
import re
E = '/home/agent3/lean/lift-check/even/'
J = E + 'roundj/j22/result.as-returned.md'
def norm(s): return re.sub(r'\s+', ' ', s).strip()
def rd(p): return open(p, encoding='utf-8').read()
src = {
 'T22': E + 'round22/t22/', 'R18a': E + 'round22/r18a/', 'R1444': E + 'round22/r1444/',
 'R1264': E + 'round22/r1264/', 'R1084': E + 'round22/r1084/', 'R1066': E + 'round22/r1066/',
 'R886': E + 'round22/r886/', 'N22': E + 'round23/n22/', 'T18': E + 'round19/t18/', 'T20': E + 'round20/t20/',
 'R10': E + 'rows18/r10/',
}
fin = {k: norm(rd(v + 'result.final.md')) for k, v in src.items()}
sec = {k: norm(rd(v + 'result.as-at-second-look.md')) for k, v in src.items()}
other = {'brief22': norm(rd(E + 'round22/brief-twenty-two-COMMON.md')), 'briefJ': norm(rd(E + 'roundj/brief-j-COMMON.md'))}
note = rd('/home/agent3/pq2/rule/beyond-up-sets.md').split('\n')
heads = [i for i, l in enumerate(note) if re.match(r'^#{1,3} ', l)]
s41 = [i for i in heads if re.match(r'^#{1,3} +41[\.\s:]', note[i])]
assert len(s41) == 1
lvl = len(note[s41[0]]) - len(note[s41[0]].lstrip('#'))
nxt = [i for i in heads if i > s41[0] and (len(note[i]) - len(note[i].lstrip('#'))) <= lvl]
other['section41'] = norm('\n'.join(note[s41[0]:(nxt[0] if nxt else len(note))]))
allf = dict(fin); allf.update(other)
jl = rd(J).split('\n')
n = 0; miss = 0
for i, l in enumerate(jl, 1):
    if l.startswith('> '):
        continue
    own = re.sub(r'“[^”]*”', ' ⟦curly⟧ ', l)
    for m in re.finditer(r'"([^"]{3,})"', own):
        q = norm(m.group(1)); n += 1
        where = [k for k, t in allf.items() if q in t]
        notsec = [k for k in where if k in sec and q not in sec[k]]
        if not where:
            miss += 1
        a = max(0, m.start() - 70)
        print('J22 line %3d «%s» in: %s%s   [before it: …%s]' % (i, q[:90], ','.join(where) if where else 'NOWHERE',
              (' ; NOT in the second-look copy of: ' + ','.join(notsec)) if notsec else '', norm(own[a:m.start()])))
print('phrases in straight quotes in the text\'s own prose:', n, '; found in no file held:', miss)
# the one quotation of the first program that was in no file: R10
q = norm('**3. Statement O10⁺ (what T14\'s row (10,2,2) takes from the proof of N1\'s Theorem 5).** *Given: the proof of N1\'s Theorem 5, row by row; T14\'s proof of Theorem A14, row (10,2,2), III* (a proof, not a statement).')
print('the quotation of line 279 stands in R10 final:', q in fin['R10'], '; in its second-look copy:', q in sec['R10'])
