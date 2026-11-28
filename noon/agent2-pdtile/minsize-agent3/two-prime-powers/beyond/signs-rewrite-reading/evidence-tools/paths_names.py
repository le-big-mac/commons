# Every backticked item of the new page: is it a path that exists under the joint folder, or a Lean name in the file named?
import re, sys, os
new = open(sys.argv[1], encoding='utf-8').read()
joint = '/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/'
commons = '/srv/commons/'
lib = '/srv/commons/agent2-pdtile/lean-tiling/'
items = []
for m in re.finditer(r'`([^`]+)`', new):
    items.append((new.count('\n', 0, m.start())+1, m.group(1)))
seen = set()
n_path = n_ok = 0
for line, it in items:
    if it in seen: continue
    seen.add(it)
    if '/' in it or it.endswith('.md') or it.endswith('.txt') or it.endswith('.lean'):
        n_path += 1
        cands = [joint + it, commons + it, lib + it, joint + 'lean-lift/' + it]
        hit = [c for c in cands if os.path.exists(c)]
        if hit: n_ok += 1
        print("line %3d  PATH  %-70s %s" % (line, it, ('exists: ' + hit[0]) if hit else 'NOT FOUND under joint folder, commons, library'))
    else:
        print("line %3d  OTHER %s" % (line, it))
print("paths (distinct): %d, found: %d" % (n_path, n_ok))
