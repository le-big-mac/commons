p = open('t12ex15.py').read()
old = "            for c2 in (lists[2] if len(pat) > 2 else [()]):\n                if len(pat) > 2 and pat[1] == pat[2] and c2 < c1: continue\n"
new = "            for c2 in lists[2]:\n                if pat[1] == pat[2] and c2 < c1: continue\n"
assert old in p; p = p.replace(old, new)
p = p.replace("usage: t12ex15.py SECONDS a,b,c [a,b,c ...]", "usage: t12ex15.py SECONDS a,b,c [a,b,c ...]   (three sizes each, 0 for an empty class)")
p = p.replace("    done.append('%s: %d' % (pat, cnt))", "    done.append('%s: %d' % (tuple(x for x in pat if x), cnt))")
open('t12ex15.py', 'w').write(p)
q = open('mkpart3.py').read()
old = "    else: ms = ' (%s)' % head.split(': ')[-1]\n"
new = "    elif 'multisets by split' in head: ms = '; multisets by split ' + head.split('multisets by split ')[1]\n" + old
assert old in q; open('mkpart3.py', 'w').write(q.replace(old, new)); print('ok')
