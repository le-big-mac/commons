# Referee j22a: every quoted block ("> ...") and every phrase in curly quotes of the joining
# text held against the files it can come from (line breaks taken out), against the copies as
# at the second looks, and (the statement blocks) against the copies as returned.
import re, sys, os
E = '/home/agent3/lean/lift-check/even/'
J = E + 'roundj/j22/result.as-returned.md'
def norm(s): return re.sub(r'\s+', ' ', s).strip()
def rd(p): return open(p, encoding='utf-8').read()

src = {
 'T22': E + 'round22/t22/', 'R18a': E + 'round22/r18a/', 'R1444': E + 'round22/r1444/',
 'R1264': E + 'round22/r1264/', 'R1084': E + 'round22/r1084/', 'R1066': E + 'round22/r1066/',
 'R886': E + 'round22/r886/', 'N22': E + 'round23/n22/', 'T18': E + 'round19/t18/', 'T20': E + 'round20/t20/',
}
fin = {k: norm(rd(v + 'result.final.md')) for k, v in src.items()}
sec = {k: norm(rd(v + 'result.as-at-second-look.md')) for k, v in src.items()}
ret = {k: norm(rd(v + 'result.as-returned.md')) for k, v in src.items()}
other = {
 'brief22': norm(rd(E + 'round22/brief-twenty-two-COMMON.md')),
 'briefJ': norm(rd(E + 'roundj/brief-j-COMMON.md')),
 'N1': norm(rd(E + 'nine/n1/result.final.md')),
}
for k in ('R18b', 'W18', 'U20'):
    p = E + 'round22/' + k.lower() + '/result.final.md'
    other[k + '(title line only)'] = norm(rd(p).split('\n')[0])
# of the note: section 41 only (cut by program; nothing else of it is printed or held)
note = rd('/home/agent3/pq2/rule/beyond-up-sets.md').split('\n')
heads = [i for i, l in enumerate(note) if re.match(r'^#{1,3} ', l)]
s41 = [i for i in heads if re.match(r'^#{1,3} +41[\.\s:]', note[i])]
print('headings of the note that begin with 41:', len(s41))
if len(s41) == 1:
    lvl = len(note[s41[0]]) - len(note[s41[0]].lstrip('#'))
    nxt = [i for i in heads if i > s41[0] and (len(note[i]) - len(note[i].lstrip('#'))) <= lvl]
    end = nxt[0] if nxt else len(note)
    other['section41'] = norm('\n'.join(note[s41[0]:end]))
    print('section 41: lines', s41[0] + 1, 'to', end, ';', len(other['section41'].split()), 'words')
allf = {}
allf.update(fin); allf.update(other)

jl = rd(J).split('\n')
quotes = []     # (line number, kind, text)
for i, l in enumerate(jl, 1):
    if l.startswith('> '):
        quotes.append((i, 'block', norm(l[2:])))
    for m in re.finditer(r'“([^”]*)”', l):
        quotes.append((i, 'phrase-in-block' if l.startswith('> ') else 'phrase', norm(m.group(1))))
print('quotations in the joining text:', len(quotes), '; blocks:', sum(1 for q in quotes if q[1] == 'block'),
      '; phrases in curly quotes:', sum(1 for q in quotes if q[1] != 'block'))

def runs(q, text, minw=4):
    """greedy maximal runs of words of q that stand in text; returns list of (found, string)"""
    w = q.split(' ')
    out = []; i = 0
    while i < len(w):
        j = i
        while j < len(w) and ' '.join(w[i:j + 1]) in text:
            j += 1
        if j - i >= minw or (j == len(w) and j > i and out and out[-1][0]) or (j - i >= 1 and j == len(w) and not out):
            out.append((True, ' '.join(w[i:j]))); i = j
        else:
            k = max(j, i + 1) if j - i < minw else j
            # words i..k-1 not placed as a run
            if out and not out[-1][0]:
                out[-1] = (False, out[-1][1] + ' ' + ' '.join(w[i:i + 1]))
            else:
                out.append((False, w[i]))
            i += 1
    return out

notfound = 0
for (ln, kind, q) in quotes:
    where = [k for k, t in allf.items() if q in t]
    line = 'J22 line %3d %-15s %4d chars  in: %-28s' % (ln, kind, len(q), ','.join(where) if where else 'NOWHERE')
    extra = ''
    for k in where:
        if k in sec:
            if q in sec[k]:
                extra += ' | second-look copy of %s: whole' % k
            else:
                r = runs(q, sec[k])
                new = [s for ok, s in r if not ok]
                extra += ' | second-look copy of %s: NOT whole; words not placed there: %s' % (k, ' ‖ '.join(new)[:700])
            if q in ret[k]:
                extra += ' | as returned: whole'
            else:
                r = runs(q, ret[k])
                new = [s for ok, s in r if not ok]
                extra += ' | as returned: NOT whole; words not placed there: %s' % (' ‖ '.join(new)[:900])
    if not where:
        notfound += 1
        # nearest: the final text with the fewest unplaced words
        best = None
        for k, t in allf.items():
            r = runs(q, t)
            n = sum(len(s.split(' ')) for ok, s in r if not ok)
            if best is None or n < best[0]:
                best = (n, k, [s for ok, s in r if not ok])
        extra = ' | nearest: %s, %d words not placed: %s' % (best[1], best[0], ' ‖ '.join(best[2])[:500])
    print(line + ' «' + q[:70] + ('…' if len(q) > 70 else '') + '»' + extra)
print('quotations that stand whole in no file held:', notfound)
