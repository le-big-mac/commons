"""assembles part 3 of the text from the output files (no number of a run is typed by hand)"""
import ast
def L(fn): return open(fn).read().rstrip('\n').split('\n')
def cut(x, k): return x if len(x) <= k else x[:k] + ' …'
def block(*parts): return '```\n' + '\n'.join(parts) + '\n```\n'
def u18run(fn):
    keep = ('assertions:', 'seed ', "signings of N'", 'failures by', 'primes of the least divisor with')
    return '\n'.join(cut(x, 640) for x in L(fn) if x.startswith(keep))
KEYS = ["(7) U18h: A or A' one full group of even sizes at most 8", "(7) Exc not empty for A or A'", "(7) eta or eta' not injective on S", '(8) largest NP met, (4, 4, 4, 4, 4)', '(8) largest NP met, (6, 4, 4, 4, 2)',
        '(8) largest NP met, (6, 6, 4, 2, 2)', '(8) largest NP met, (8, 4, 4, 2, 2)', '(8) largest NP met, (8, 6, 2, 2, 2)', '(9) C meets all five classes: multisets', '(9) a pair over two classes', "(9) largest N'(A) met there",
        '(9) sC > 0 under (4,4,4,4,4)', 'under (4,4,4,4,4), C meets all five: largest S', 'under (4,4,4,4,4): multisets', 'under (4,4,4,4,4): largest BAD', 'outside the five lists (Hypothesis H): multisets',
        'outside the five lists (Hypothesis H): largest NP', 'outside the five lists (Hypothesis H): largest 4 sC + S + NP', 'outside the five lists (Hypothesis H): largest BAD', 'outside (4,4,4,4,4): largest NP',
        'sC > 0', 'BAD = 34434', 'XW = 2208 + sC', 'split level 1', 'split level 2']
def rowrun(fn):
    l = L(fn); out = [l[0], l[1]]
    head, d = l[2].split(': {', 1); d = ast.literal_eval('{' + d)
    out.append('of the third line (keys absent from a run were 0 there): ' + str({k: d[k] for k in KEYS if k in d}))
    head, lst = l[3].split(': [', 1); lst = ast.literal_eval('[' + lst)
    out.append(head + ', the first five: ' + str(lst[:5])); out.append(cut(l[4], 330))
    return '\n'.join(out)
out = [open('r3-head.md').read(), open('r3-t.md').read()]
out.append("**`rows1622.py` and `recount20.py` on the brief's multiset** (the pieces by T18's counter; the count again by a program that shares no code with it):\n\n" + block(cut(L('rows1622-brief.out')[0], 1200), L('recount20.out')[0]))
out.append(open('r3-a.md').read())
out.append("**`tables20.py`** (no counting; every line asserted), its output (long lines cut):\n\n" + block(*[cut(x, 520) for x in L('tables20.out')]))
out.append(open('r3-b.md').read())
out.append(block(*[cut(x, 640) for x in L('cex18.out')[:4]]))
out.append(open('r3-c.md').read())
out.append(block(u18run('u18-plan-11.out'), u18run('u18-tmpl-12.out'), u18run('u18-blocks-13.out')))
out.append(open('r3-d.md').read())
out.append(block(*[cut(x, 520) for x in L('e20-21.out')[:2]], cut(L('e20plan-23.out')[0], 300), *[cut(x, 900) for x in L('e20plan-24.out')], *[cut(x, 600) for x in L('two7-2.out')]))
out.append(open('r3-e.md').read())
out.append(block(rowrun('rowtest-usual-2.out'), rowrun('rowtest-rec-3.out'), rowrun('rowtest-p11-4.out'), rowrun('rowtest-usual-5.out')))
out.append(open('r3-e3.md').read())
out.append(block(*[cut(x, 400) for x in L('fam20-41.out')]))
out.append(open('r3-e2.md').read())
out.append(block(*[cut(x, 600) for x in L('v18-1.out')]))
out.append(open('r3-f.md').read())
out.append(block(*[cut(x, 700) for x in L('n20-tmpl-31.out')], *[cut(x, 700) for x in L('n20-blocks-33.out')]))
out.append(open('r3-f2.md').read())
out.append(block(*[cut(x, 300) for x in L('hcand-7.out')]))
out.append(open('r3-g.md').read())
open('part3-long.md', 'w').write('\n'.join(out))
print('part3-long.md written:', sum(len(x) for x in out), 'characters')
