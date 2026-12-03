# Searches: quotations of the changed sentences at their sources, old phrases, marks, the other texts of the round, records.
import re, os, sys, hashlib, time
B = '/home/agent3/lean/lift-check/even/below/'
def rd(p):
    try: return open(p, encoding='utf-8').read()
    except Exception as e: return None
def flat(s): return re.sub(r'\s+', ' ', s)
NEW = rd(B + 'l1/result.final.md'); OLD = rd(B + 'l1/result.as-at-second-look.md'); RET = rd(B + 'l1/result.as-returned.md')
DIFF = rd(B + 'third-look/changes-l1.sentences.diff')
def ref_words(p):
    s = rd(p)
    if s is None: return None
    i = s.find('## Report (the referee)')
    return s[i:] if i >= 0 else s
src = {
 'l1a-2': ref_words(B + 'report-referee-l1a-2.md'), 'l1b-2': ref_words(B + 'report-referee-l1b-2.md'),
 'l1a-1': ref_words(B + 'report-referee-l1a.md'), 'l1b-1': ref_words(B + 'report-referee-l1b.md'),
 'as at second look': OLD, 'as returned': RET,
}
for cand in ('plan-tail/plan-tail.md', 'l1/plan-tail/plan-tail.md', '../plan-tail/plan-tail.md'):
    p = os.path.normpath(B + cand)
    if os.path.exists(p):
        src['plan'] = rd(p); print('plan at', p); break
for k, v in src.items():
    print('source', k, 'read' if v is not None else 'MISSING', '' if v is None else len(v))
fsrc = {k: flat(v) for k, v in src.items() if v is not None}

print('\n=== A. quotations in the added or changed sentences (lines with +), each looked up word for word')
plus = [l[1:] for l in DIFF.split('\n') if l.startswith('+') and not l.startswith('+++')]
print('lines with +:', len(plus), '; words:', sum(len(l.split()) for l in plus))
seen = []
for l in plus:
    for q in re.findall(r'"([^"]{6,})"', l):
        if q in seen: continue
        seen.append(q)
print('different quotations of six or more characters:', len(seen))
for q in seen:
    parts = [x.strip() for x in q.split('…') if x.strip()]
    where = []
    for k, v in fsrc.items():
        if all(flat(x) in v for x in parts): where.append(k)
    # without a final full stop or comma
    where2 = []
    if not where:
        parts2 = [x.rstrip('.,;') for x in parts]
        for k, v in fsrc.items():
            if all(flat(x) in v for x in parts2): where2.append(k + ' (without the last stop)')
    print('  %-70s -> %s' % (q[:70], ', '.join(where) if where else ('NOT FOUND' if not where2 else ', '.join(where2))))

print('\n=== B. the old phrases in the final text (the author: srch_l1.out)')
srch = rd(B + 'l1/srch_l1.out')
auth = dict(re.findall(r'^(\S.*?)\s{2,}(\d+)\s*$', srch, flags=re.M))
fn = flat(NEW)
for ph in ['24 sizes', '0.190116459', '0.805629', '3.792628', 'not at m + 1', 'is needed', 'within one parity', 'each for itself', 'three finer', 'the fourteen', 'read by nobody']:
    n = fn.count(ph)
    print('  %-20s final text %2d ; srch_l1.out %s' % (ph, n, auth.get(ph)))
i = srch.find('I searched the final text for');
m = re.search(r'I searched the final text for[^\n]{0,400}', srch)
print('  the search sentence as srch_l1.out saw it: ...', m.group(0)[:330] if m else None)
m = re.search(r'I searched the final text for[^\n]{0,330}', fn)
print('  the search sentence in the final text:      ...', m.group(0) if m else None)
for f in ['srch_l1.out', 'fin1_l1.py', 'fin2_l1.py', 'fin3_l1.py', 'fin4_l1.py', 'fin5_l1.py', 'numchk3_l1.out', 'numchk3b_l1.out', 'numchk3c_l1.out', 'numchk3d_l1.out', 'fin_l1.out', 'result.final.md', 'result.as-at-second-look.md']:
    st = os.stat(B + 'l1/' + f)
    print('   %-28s %s UTC  %d bytes' % (f, time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(st.st_mtime)), st.st_size))
outs = [rd(B + 'l1/' + f) for f in ['numchk3_l1.out', 'numchk3b_l1.out', 'numchk3c_l1.out', 'numchk3d_l1.out']]
print('  the four numchk3 outputs equal:', all(o == outs[0] for o in outs))
# contexts of the stems that the text says stand only inside notes
for ph in ['0.805629', '3.792628', '24 sizes', 'is needed', '0.190116459']:
    for mm in re.finditer(re.escape(ph), fn):
        ctx = fn[max(0, mm.start() - 75):mm.end() + 45]
        print('    [%s] ...%s...' % (ph, ctx))

print('\n=== C. the marks "read by nobody": sentences of the copy as at the second looks, and whether each stands in the final text')
def sents(text):
    return [s.strip() for s in re.split(r'(?<=[.!?:;)])\s+', flat(text)) if 'read by nobody' in s]
so = sents(OLD); sn = sents(NEW)
print('  sentences with the mark: as at the second looks %d, final %d' % (len(so), len(sn)))
for s in so:
    if s not in fn:
        print('  CHANGED OR GONE: ...%s' % s[-230:])
print('  occurrences of the phrase: old %d, final %d' % (flat(OLD).count('read by nobody'), fn.count('read by nobody')))

print('\n=== D. the coordinator\'s message for the last replacements: minutes')
msg = rd(B + 'message-l1-last.txt')
if msg is None: print('  message-l1-last.txt not found')
else:
    fm = flat(msg)
    for mm in re.finditer(r'minutes', fm):
        print('  ...%s...' % fm[max(0, mm.start() - 160):mm.end() + 60])

print('\n=== E. the other final texts of the round: stems')
roles = ['r', 'j', 't26', 'sa', 'sb', 'n1', 't200', 'l2a', 'l2b', 'e']
stems = ['Remark V', '897533', '897531', '897543', '2397', '2743', '0.7934/r', 'one parity', 'each for itself', 'not at m + 1', 'three finer', 'through Statement 5 (d)',
         'term by term', '0.805629', '0.805630', '3.792628', '3.792629', 'caution', 'Statement 1 (e)', '1 (e)', 'checked by program at 601 and 602', '0.8197', '0.822', 'Lemma Uo', 'L1',
         '0.190110 + 0.85/r', '(ii′)', '(vi)', 'u_400', '0.1901091160', '0.1901091168']
texts = {}
for ro in roles:
    t = rd(B + ro + '/result.final.md')
    texts[ro] = None if t is None else flat(t)
    print('  %-5s %s' % (ro, 'MISSING' if t is None else '%d characters' % len(t)))
print('  %-36s' % 'stem' + ''.join('%6s' % ro for ro in roles))
for st in stems:
    print('  %-36s' % st + ''.join('%6s' % ('-' if texts[ro] is None else texts[ro].count(st)) for ro in roles))
def ctx(ro, st, n=3, a=200, b=260):
    t = texts.get(ro)
    if not t: return
    k = 0
    for mm in re.finditer(re.escape(st), t):
        print('    [%s, %s] ...%s...' % (ro, st, t[max(0, mm.start() - a):mm.end() + b])); k += 1
        if k >= n: break
for ro in roles:
    for st in ['Remark V', '897533', '897531', '2397', 'one parity', 'each for itself', 'not at m + 1', 'Statement 1 (e)', 'caution', 'checked by program at 601 and 602', 'term by term', 'through Statement 5 (d)']:
        ctx(ro, st, n=2)

print('\n=== F. records: w_l1.py item 4 and fin_l1.py, the lines that print the numbers of Step 3')
for f, pats in (('w_l1.py', ['T100', 'ratio']), ('fin_l1.py', ['cut', 'falls', 'next'])):
    s = rd(B + 'l1/' + f)
    for i, l in enumerate(s.split('\n')):
        if any(p in l for p in pats):
            print('  %s:%d: %s' % (f, i + 1, l[:230]))
if 'plan' in fsrc:
    p = fsrc['plan']
    for mm in re.finditer(r'601 and 602', p):
        print('  plan: ...%s...' % p[max(0, mm.start() - 420):mm.end() + 300])
