# Referee j22a, second look.  (1) every quotation of the revised text held against the files it
# can come from; the NEW ones (not among the quotations of the text as returned) listed with
# where they stand.  (2) T20's Remark 18: final against the copy as at T20's second looks and
# against the copy as returned.  (3) the sums of the remarks F1 to F7 and of the marked sums.
# (4) sentences that still tell the old state.  (5) the author's account against the text.
import re, sys
E = '/home/agent3/lean/lift-check/even/'
def norm(s): return re.sub(r'\s+', ' ', s).strip()
def rd(p): return open(p, encoding='utf-8').read()
NEW = E + 'roundj/j22/result.as-at-second-look.md'
OLD = E + 'roundj/j22/result.as-returned.md'
fin = {
 'T22': 'round22/t22/', 'R18a': 'round22/r18a/', 'R1444': 'round22/r1444/', 'R1264': 'round22/r1264/',
 'R1084': 'round22/r1084/', 'R1066': 'round22/r1066/', 'R886': 'round22/r886/', 'N22': 'round23/n22/',
 'T18': 'round19/t18/', 'T20': 'round20/t20/', 'R10': 'rows18/r10/', 'R14a': 'rows18/r14a/', 'R8': 'rows18/r8/',
 'T14': 'fifteen/t14/', 'R16a': 'round20/r16a/', 'R1064': 'round20/r1064/', 'R866': 'round20/r866/',
 'R18b': 'round22/r18b/', 'T12': 'twelve/t12/', 'T16': 'seventeen/t16/', 'N1': 'nine/n1/',
}
F = {k: norm(rd(E + v + 'result.final.md')) for k, v in fin.items()}
other = {
 'brief22': 'round22/brief-twenty-two-COMMON.md', 'briefJ': 'roundj/brief-j-COMMON.md',
 'rep-j22b': 'roundj/report-referee-j22b.md',
 'rep-t20a-2': 'round20/report-referee-t20a-2.md', 'rep-t22b-2': 'round22/report-referee-t22b-2.md',
 'rep-r18a1': 'round22/report-referee-r18a1.md', 'rep-r18a2': 'round22/report-referee-r18a2.md',
 'rep-r18a3': 'round22/report-referee-r18a3.md', 'rep-r18a1-2': 'round22/report-referee-r18a1-2.md',
 'rep-r18a2-2': 'round22/report-referee-r18a2-2.md', 'rep-r18a3-2': 'round22/report-referee-r18a3-2.md',
 'rep-r1444a': 'round22/report-referee-r1444a.md', 'rep-r1444a-2': 'round22/report-referee-r1444a-2.md',
}
for k, v in other.items():
    F[k] = norm(rd(E + v))
for k in ('w18', 'u20'):
    F[k.upper() + '(title)'] = norm(rd(E + 'round22/' + k + '/result.final.md').split('\n')[0])
note = rd('/home/agent3/pq2/rule/beyond-up-sets.md').split('\n')
hd = [i for i, l in enumerate(note) if re.match(r'^#{1,3} ', l)]
s41 = [i for i in hd if re.match(r'^#{1,3} +41[\.\s:]', note[i])]
assert len(s41) == 1
lvl = len(note[s41[0]]) - len(note[s41[0]].lstrip('#'))
nxt = [i for i in hd if i > s41[0] and (len(note[i]) - len(note[i].lstrip('#'))) <= lvl]
F['section41'] = norm('\n'.join(note[s41[0]:nxt[0] if nxt else len(note)]))

def quotes(path):
    out = []
    for i, l in enumerate(rd(path).split('\n'), 1):
        if l.startswith('> '): out.append((i, 'block', norm(l[2:])))
        for m in re.finditer(r'“([^”]*)”', l):
            out.append((i, 'curly', norm(m.group(1))))
    return out
def runs(q, text, minw=4):
    w = q.split(' '); out = []; i = 0
    while i < len(w):
        j = i
        while j < len(w) and ' '.join(w[i:j + 1]) in text: j += 1
        if j - i >= minw:
            out.append((True, ' '.join(w[i:j]))); i = j
        else:
            if out and not out[-1][0]: out[-1] = (False, out[-1][1] + ' ' + w[i])
            else: out.append((False, w[i]))
            i += 1
    return out
what = sys.argv[1] if len(sys.argv) > 1 else 'all'

if what in ('all', 'quotes'):
    print('=== (1) quotations of the revised text')
    qn = quotes(NEW); qo = set(q for _, _, q in quotes(OLD))
    print('quotations: %d (blocks %d, curly %d); of them not among the quotations of the text as returned: %d'
          % (len(qn), sum(1 for q in qn if q[1] == 'block'), sum(1 for q in qn if q[1] == 'curly'),
             sum(1 for q in qn if q[2] not in qo)))
    nowhere = 0
    for (ln, kind, q) in qn:
        if q in qo: continue
        where = [k for k, t in F.items() if q in t]
        if not where:
            nowhere += 1
            best = None
            for k, t in F.items():
                r = runs(q, t); n = sum(len(s.split(' ')) for ok, s in r if not ok)
                if best is None or n < best[0]: best = (n, k, [s for ok, s in r if not ok])
            print('NEW line %3d %-5s NOWHERE «%s» nearest %s, words not placed: %s' % (ln, kind, q[:110], best[1], ' ‖ '.join(best[2])[:300]))
        else:
            print('NEW line %3d %-5s in %-22s «%s»' % (ln, kind, ','.join(where)[:22], q[:150]))
    print('new quotations found whole in no file held:', nowhere)

if what in ('all', 'r18'):
    print('=== (2) T20, Remark 18: final against the copies')
    L = rd(E + 'round20/t20/result.final.md').split('\n')
    par = [l for l in L if l.startswith('**Remark 18 (')]
    assert len(par) == 1
    q = norm(par[0])
    # the quotation in the revised text
    jq = [x for _, k, x in quotes(NEW) if x.startswith('**Remark 18 (')]
    print('the quoted remark in the revised text: %d block(s); whole in T20 final: %s; the same as the whole paragraph: %s (paragraph %d words, quotation %d words)'
          % (len(jq), all(x in F['T20'] for x in jq), jq[0] == q if jq else None, len(q.split()), len(jq[0].split()) if jq else 0))
    for name in ('as-at-second-look', 'as-returned'):
        t = rd(E + 'round20/t20/result.%s.md' % name)
        tn = norm(t)
        old = [l for l in t.split('\n') if l.startswith('**Remark 18 (')]
        print('--- copy %s: paragraphs beginning "**Remark 18 (": %d' % (name, len(old)))
        for o in old: print('    THERE: ' + norm(o))
        r = runs(jq[0] if jq else q, tn)
        print('    of the quoted remark, words not placed in this copy (runs of fewer than four words that stand there):')
        for ok, s in r:
            if not ok: print('      ‖ ' + s)
    # clauses of twelve characters or more, as the author counts
    cl = [c.strip() for c in re.split(r'(?<=[\.;:\(\)])\s+|\(|\)', jq[0]) if c and len(c.strip()) >= 12]
    t2 = norm(rd(E + 'round20/t20/result.as-at-second-look.md'))
    print('    clauses of 12 characters or more by MY cutting (at . ; : and brackets): %d ; not in the second-look copy: %d'
          % (len(cl), sum(1 for c in cl if c not in t2)))
    for c in cl:
        print('      [%s] %s' % ('in ' if c in t2 else 'NEW', c[:160]))

if what in ('all', 'sums'):
    print('=== (3) sums')
    def chk(name, a, b):
        print('  %-58s %s = %s : %s' % (name, a, b, 'RIGHT' if a == b else 'DIFFERENT'))
        assert a == b, name
    chk('F1: T20 row (18,2) with 9772', 2 * 9772 + 2178, 21722)
    chk('F1: (18,4) with 9772', 6 * 9772 + 8206, 66838)
    chk('F1: (20,2) with 35558', 2 * 35558 + 8206, 79322)
    chk('F1: (20,2) with 40012 (the author\'s)', 2 * 40012 + 8206, 88230)
    assert 40012 <= 61646 and 88230 <= 131498
    print('  F1: 40012 <= 61646 and 88230 <= 131498: True')
    rows = [131498, 131450, 131388, 131166, 131154, 130880, 130704]
    tot = [r + 705432 for r in rows]
    chk('F2: the order of the rows', tot, [836930, 836882, 836820, 836598, 836586, 836312, 836136])
    assert sorted(tot, reverse=True) == tot
    chk('F3: lead at least', 836930 - 836882, 48); chk('F3: lead at most', 836930 - 835916, 1014)
    chk('F4: outside (alpha) with 131378', max(130988, 131390, 131304, 131378) + 705432, 836822)
    chk('F4: below the record', 836930 - 836822, 108); chk('F4: next row (10,6,6)', 131388 + 705432, 836820)
    chk('F5: prime to 11', 87516 + 33728 + 2048 + 8204, 131496); chk('F5: prime to 7', 87516 + 33728 + 2048 + 7694, 130986)
    chk('F5: 7692 + 2', 7692 + 2, 7694); chk('F5: 131496 in all', 131496 + 705432, 836928); chk('F5: 130986 in all', 130986 + 705432, 836418)
    chk('F5: R18b\'s sum 121244 + 2048 + 8204', 121244 + 2048 + 8204, 131496); chk('F5: 87516 + 33728', 87516 + 33728, 121244)
    chk('F6: largest of the other cases and rows', max(131496, 130986, 131390, 131304, 130988, 131450) + 705432, 836928)
    print('  F6 as worded (at most 836882 where 35 does not divide the modulus): needs that case (alpha) cannot occur there; the case numbers 131496 and 130986 alone give only', max(131496, 130986) + 705432)
    chk('marked sum: 2048 + 120', 2048 + 120, 2168)
    chk('marked sum: (iii) with 2168', 87516 + 4 * 8528 + 2168 + 7714, 131510); chk('marked sum: above 131498 by', 131510 - 131498, 12)
    chk('(iii) allows |S| at most', 131498 - 87516 - 4 * 8528 - 7714, 2156)
    chk('Lemma NH row: (iv) with 7998', 87516 + 4 * 8528 + 2178 + 7998, 131804)
    chk('(iv) with 7692', 87516 + 4 * 8528 + 2178 + 7692, 131498)
    chk('(14,4,4) without Lemma W7', 100100 + 20880 + max(1728 + 8206, 2736 + 7714, 2736 + 7998), 131714)
    chk('room of Statement Z14', (131498 - 100100 - 10470) // 36, 581)
    chk('T20 row (18,2) with 9278', 2 * 9278 + 2178, 20734); chk('T20 row (18,2) as printed', 2 * 8984 + 2178, 20146)
    chk('threshold of T20 row (18,2): 2*16128 + 2178', 2 * 16128 + 2178, 34434)
    chk('b(18) threshold', 20548 + 48620, 69168); chk('b(20) threshold', 61646 + 184756, 246402)

if what in ('all', 'stale'):
    print('=== (4) phrases of the old state in the revised text (every hit with its line and surroundings)')
    T = rd(NEW).split('\n')
    stale = ['NEITHER', 'neither joined value', 'two texts of twenty', 'None of this is a value', 'does not say what the row reads',
             'enters the largest term', 'are the same', 'No sentence or number', 'none of them typed', 'none typed', '102 quotations',
             '27 sums', '27 expressions', 'Of the 77', '11 are not whole', 'read by nobody)', 'as returned; read by nobody', '15312',
             'T18\'s and T20\'s own numbers', 'no row needs them', 'Hits: none', 'in few places', 'is asserted by no program',
             'is not as it was returned', '"attained" is a count', 'Too short, in four ways', 'in four ways', 'eight are the texts',
             'The three that carry', 'read by the third', 'by the third', 'N16 or T20', 'no form named', 'Of this text: nobody',
             'the statement of Theorem J22 with its', 'R18a\'s count, and mine', 'not opened by the author', 'five places', 'in five places']
    for st in stale:
        hits = []
        for i, l in enumerate(T, 1):
            s = norm(l)
            for m in re.finditer(re.escape(st), s):
                hits.append((i, s[max(0, m.start() - 110):m.end() + 130]))
        print('  [%s] hits %d' % (st, len(hits)))
        for i, c in hits[:8]:
            print('      line %d: …%s…' % (i, c))

if what in ('all', 'account'):
    print('=== (5) the author\'s account against the text')
    A = rd(E + 'roundj/report-j22-after-referees.md').split('\n')
    Tn = norm(rd(NEW))
    n = 0; miss = 0
    for i, l in enumerate(A, 1):
        if i < 20: continue
        s = norm(l)
        if len(s) < 200: continue
        n += 1
        if s not in Tn:
            miss += 1
            r = runs(s, Tn)
            print('  account line %d (%d words) NOT whole in the text; words not placed: %s' % (i, len(s.split()), ' ‖ '.join(x for ok, x in r if not ok)[:500]))
    print('  long paragraphs of the account from "The new first sentence" on: %d ; not whole in the revised text: %d' % (n, miss))
