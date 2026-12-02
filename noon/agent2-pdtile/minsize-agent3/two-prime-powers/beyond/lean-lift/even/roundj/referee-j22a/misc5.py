# Referee j22a: five small checks.
# (1) the WHOLE statements of the six theorems of my part (all items) against the copies as
#     returned and as at the second looks; (2) every sum, product and maximum in the quoted
#     blocks of my part formed again; (3) stems in section 41; (4) the stems of the ten roles in
#     the "Given" paragraphs and "Given" lines of the five row texts and T22; (5) which phrases
#     in straight quotes stand typed in the author's template.
import re
E = '/home/agent3/lean/lift-check/even/'
def norm(s): return re.sub(r'\s+', ' ', s).strip()
def rd(p): return open(p, encoding='utf-8').read()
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
print('=== (1) whole theorem statements against the copies')
heads = {'t22': '**12. Theorem A22', 'r1444': '**7. Theorem R1444', 'r1264': '**5. Theorem R1264', 'r1084': '**5. Theorem R1084',
         'r1066': '**6. Theorem R1066', 'r886': '**6. Theorem R886'}
for r, h in heads.items():
    L = rd(E + 'round22/%s/result.final.md' % r).split('\n')
    i0 = [i for i, l in enumerate(L) if l.startswith(h)]
    assert len(i0) == 1, (r, len(i0))
    i = i0[0]; par = [L[i]]; i += 1
    while i < len(L) and L[i].strip() and not L[i].startswith('**') and not L[i].startswith('|') and not L[i].startswith('#'):
        par.append(L[i]); i += 1
    if r == 't22':
        par = [L[i0[0]]]         # the head; the table is held by splitrules.py
    q = norm(' '.join(par))
    for name in ('as-returned', 'as-at-second-look'):
        t = norm(rd(E + 'round22/%s/result.%s.md' % (r, name)))
        if q in t:
            print(' ', r, h, '(%d lines, %d words): whole in the copy %s' % (len(par), len(q.split()), name))
        else:
            new = [s for ok, s in runs(q, t) if not ok]
            print(' ', r, h, '(%d lines, %d words): NOT whole in the copy %s; words not placed there:' % (len(par), len(q.split()), name))
            for s in new: print('      ‖', s[:400])
print('=== (2) sums in the quoted blocks of my part')
J = rd(E + 'roundj/j22/result.as-returned.md').split('\n')
mine = [i for i in range(1, len(J) + 1) if (39 <= i <= 63) or (81 <= i <= 145) or (175 <= i <= 195) or (209 <= i <= 229) or (245 <= i <= 281) or (29 <= i <= 37 and i != 31)]
n_ok = n_bad = 0
seen = set()
def ev(expr):
    e = expr.replace('·', '*').replace('−', '-')
    if not re.fullmatch(r'[0-9+\-*() ,max]+', e): return None
    try: return eval(e, {'__builtins__': {}}, {'max': max})
    except Exception: return None
for i in mine:
    s = J[i - 1]
    for m in re.finditer(r'((?:max\()?[0-9][0-9·+\-−, ()]*[0-9)])\s*=\s*\**(\d+)', s):
        lhs, rhs = m.group(1).strip(), int(m.group(2))
        if not re.search(r'[+·−\-]|max', lhs): continue
        # balance brackets
        while lhs.count('(') > lhs.count(')') and lhs.startswith('('): lhs = lhs[1:]
        while lhs.count(')') > lhs.count('('): lhs = lhs[:-1].rstrip()
        v = ev(lhs)
        if v is None: continue
        key = (lhs, rhs)
        if key in seen: continue
        seen.add(key)
        if v == rhs: n_ok += 1
        else:
            n_bad += 1; print('   DIFFERENT, line', i, ':', lhs, '=', rhs, 'mine', v)
print('  expressions "… = number" formed again:', n_ok + n_bad, '; different:', n_bad)
for (a, b, c) in ((131450, 836882, 48), (130880, 836312, 618), (131154, 836586, 344), (131388, 836820, 110), (130704, 836136, 794), (131166, 836598, 332)):
    assert a + 705432 == b and 131498 - a == c and 836930 - b == c
print('  row number + 705432 and the margins of the five row theorems and of (16,4,2): right')
assert max(1728 + 8206, 2472 + 7714, 2472 + 7998) == 10470 and 100100 + 20880 + 10470 == 131450
assert 100100 + 20880 + max(1728 + 8206, 2736 + 7714, 2736 + 7998) == 131714
print('  (14,4,4) with 2736 for 2472 (R1444, part 6: "without it Lemma W18 (2) (c) would read … 2736"): 131714 > 131498')
assert 36 * 580 == 20880 and 36 * 622 == 22392 and 100100 + 22392 + 10470 == 132962
print('  (14,4,4): 36·580 = 20880; with 622: 22392 and the row 132962 > 131498; the row closes while the number is at most', (131498 - 100100 - 10470) // 36)
print('=== (3) stems in section 41 (cut by program)')
note = rd('/home/agent3/pq2/rule/beyond-up-sets.md').split('\n')
hd = [i for i, l in enumerate(note) if re.match(r'^#{1,3} ', l)]
s41 = [i for i in hd if re.match(r'^#{1,3} +41[\.\s:]', note[i])]
lvl = len(note[s41[0]]) - len(note[s41[0]].lstrip('#'))
nxt = [i for i in hd if i > s41[0] and (len(note[i]) - len(note[i].lstrip('#'))) <= lvl]
S41 = norm('\n'.join(note[s41[0]:nxt[0] if nxt else len(note)]))
for st in ('β(18)', 'β(20)', 'as the brief gives', '9278', '35538', 'Remark B', 'Remark 18', 'joined', '8984', '34434', 'sections 17 and 30 to 37', 'eighteen', 'twenty elements'):
    hits = [m.start() for m in re.finditer(re.escape(st), S41)]
    print('  %-28s hits %d %s' % (st, len(hits), ' | '.join('…' + S41[max(0, h - 90):h + 110] + '…' for h in hits[:3]) if st in ('Remark B', 'sections 17 and 30 to 37') else ''))
print('=== (4) stems of the ten roles in "Given" stretches of T22 and the five row texts')
stems = ['T22', 'R18a', 'R18b', 'W18', 'U20', 'R1444', 'R1264', 'R1084', 'R1066', 'R886', 'round22']
for r in ('t22', 'r1444', 'r1264', 'r1084', 'r1066', 'r886'):
    L = rd(E + 'round22/%s/result.final.md' % r).split('\n')
    own = r.upper()
    for i, l in enumerate(L, 1):
        st = []
        if l.startswith('**Given**') or l.startswith('- From '):
            st.append(l)
        for m in re.finditer(r'\*Given[^*]*\*', l):
            st.append(m.group(0))
        for s in st:
            for stem in stems:
                if stem == own: continue
                for m in re.finditer(re.escape(stem), s):
                    before = s[max(0, m.start() - 12):m.start()]
                    if re.search(r'(Lemma|Theorem|Remark|Statement|Fact|Proposition|Corollary) $', before): continue
                    print('  %s line %d: %s in a "Given" stretch: …%s…' % (r, i, stem, norm(s[max(0, m.start() - 110):m.end() + 110])))
print('  (end of the hits)')
print('=== (5) phrases in straight quotes: typed in the template?')
T = norm(rd(E + 'roundj/j22/result.tmpl.md'))
for ph in ('the theorem is not proved', '40 too many', 'argued from the proofs, not refereed', 'a proof, not a statement',
           '36·622 would not close the row', 'the numbers the proof gives', 'not, by this argument, without both',
           'has been read by nobody', 'as the brief gives them', 'as the brief states them', 'written last, less checked', 'needs least'):
    print('  %-40s stands in result.tmpl.md as typed text: %s' % (ph, ph in T))
