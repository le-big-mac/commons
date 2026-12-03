import re
B = '/home/agent3/lean/lift-check/even/below/'
def flat(s): return re.sub(r'\s+', ' ', s)
new = flat(open(B + 't26/result.final.md', encoding='utf-8').read())
old = flat(open(B + 't26/result.as-at-second-look.md', encoding='utf-8').read())
q = 'none of the eight takes β(18), β(20), β(22), β(24) or a table\'s number for eighteen or more elements, by name or through a statement that its "Given" names'
print('the sentence in T26 final:', new.count(q), '; in the second-look copy:', old.count(q))
for role in ('t200', 'e'):
    t = flat(open(B + role + '/result.final.md', encoding='utf-8').read())
    print('==', role, 'holds it:', t.count(q))
    for m in re.finditer(re.escape('In T26\'s words'), t):
        print('   ', t[max(0, m.start() - 700):m.start() + 420])
        print('   ----')
    # quotations of T26 in this text: pieces after "T26" between quote marks of 40+ characters
    qs = set(re.findall(r'T26[^"“]{0,80}["“]([^"”]{40,400})["”]', t))
    print('   quoted pieces of 40+ characters near "T26": %d; standing in T26 final: %d; in the second-look copy: %d' % (len(qs), sum(1 for x in qs if x in new), sum(1 for x in qs if x in old)))
    for x in qs:
        if x not in new: print('      NOT in T26 final:', x[:200])
