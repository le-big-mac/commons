"""q15_chain.py -- do the fragments of Future Shock that my later looks brought (mine/Q15-link*.txt) join into one unbroken run, in one and the same
scan, from "phrases it simply:" and the opening quotation mark to "learned how to learn" and the closing mark?  For each scan: its fragments are
laid end to end wherever the last words of one are the first words of another (two words or more); the scan has the chain if one run so joined holds
the psychologist's name before "phrases it simply", an opening mark after it, the sentence "Tomorrow's illiterate ...", and a closing mark after
"how to learn" with no other quotation mark between the two.  Prints FIG lines and the run of one scan."""
import collections, glob, os, re
D = os.path.expanduser('~/quotes-data/mine/'); frags = collections.defaultdict(list)
for f in sorted(glob.glob(D + 'Q15-link*.txt')):
    for ln in open(f, encoding='utf-8'):
        m = re.match(r'   (\S+) \| .*? \| \d* \| (.*)$', ln.rstrip('\n'))
        if m: frags[m.group(1)].append(m.group(2))
tok = lambda s: re.findall(r'[“”"‘’\']|[A-Za-z0-9]+', s.replace('’s', 's').replace("'s", 's').replace('’t', 't').replace("'t", 't'))
key = lambda t: [x.lower() for x in t]
def join(runs):
    runs = [r for r in runs]; changed = True
    while changed:
        changed = False
        for i in range(len(runs)):
            for j in range(len(runs)):
                if i == j: continue
                a, b = runs[i], runs[j]; ka, kb = key(a), key(b)
                if ' '.join(kb) in ' '.join(ka) and len(kb) <= len(ka) and any(ka[k:k + len(kb)] == kb for k in range(len(ka) - len(kb) + 1)): runs.pop(j); changed = True; break
                for o in range(min(len(a), len(b)), 1, -1):
                    if ka[-o:] == kb[:o] and sum(1 for x in kb[:o] if x.isalnum()) >= 2: runs[i] = a + b[o:]; runs.pop(j); changed = True; break
                if changed: break
            if changed: break
    return runs
MARKS = set('“”"‘’\''); whole = []; show = None
for scan in sorted(frags):
    for r in join([tok(x) for x in frags[scan]]):
        k = key(r); s = ' '.join(k)
        if 'gerjuoy' not in k or 'phrases it simply' not in s or 'learned how to learn' not in s or 'tomorrows illiterate will not be the man who cant read' not in s: continue
        i = [n for n in range(len(k) - 2) if k[n:n + 3] == ['phrases', 'it', 'simply']][0] + 3; j = [n for n in range(len(k) - 3) if k[n:n + 4] == ['learned', 'how', 'to', 'learn']][0] + 4
        between = [x for x in r[i:j] if x in MARKS]
        if k.index('gerjuoy') < i and r[i] in MARKS and len(between) == 1 and j < len(r) and r[j] in MARKS:
            whole.append(scan); show = show or (scan, ' '.join(r[k.index('gerjuoy') - 2:j + 1]))
print('FIG scans_with_a_fragment %d' % len(frags)); print('FIG scans_with_the_whole_chain %d' % len(whole)); print('   ' + ' '.join(whole))
if show: print('THE RUN IN %s (words and marks only, as joined):\n   %s' % show)
