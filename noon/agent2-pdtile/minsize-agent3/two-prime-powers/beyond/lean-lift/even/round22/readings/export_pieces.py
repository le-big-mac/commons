"""One-time: write the small pieces of build_sec41.py's P to pieces41.md (the source from now on), and change the build
to read them from there.  usage: export_pieces.py"""
import io, re
s = io.open('build_sec41.py', encoding='utf-8').read()
i = s.index("GIVEN = "); j = s.index("# ---- the section, from its program's draft")
ns = {}
def opt(name, default): return default
from fractions import Fraction as Fr
X = max(x for x in range(447000, 447300) if x * x * 22 < 2097152**2)
block = s[i:j].replace("EVENELSE.replace(\"section 41's reader of the numbers\", \"the instance that checked the numbers of the note's section 41\")", "'@@EVENCLOCK@@'")
exec(block, {'opt': opt, 'X': X, 'format': format}, ns)
P = ns['P']
out = ["The small pieces of round sec41: each `=== name` line is followed by one piece on one line.  build_sec41.py puts each into its page.", ""]
for k, v in P.items():
    assert '\n' not in v; out += ['=== ' + k, v, '']
io.open('pieces41.md', 'w', encoding='utf-8').write('\n'.join(out))
new = ('def read_pieces():\n    L = load(\'pieces41.md\').split(\'\\n\'); P = {}\n    for n, l in enumerate(L):\n        if l.startswith(\'=== \'): P[l[4:].strip()] = L[n + 1]\n    return P\n'
       'P = read_pieces(); assert len(P) == %d\n'
       'for k in P:\n    P[k] = P[k].replace(\'@@EVENELSE@@\', opt(\'evenelse41.txt\', \'@@EVENELSE@@\')).replace(\'@@EVENCLOCK@@\', opt(\'evenclock41.txt\', \'@@EVENCLOCK@@\')).replace(\'@@READCLOCK@@\', opt(\'readclock41.txt\', \'@@READCLOCK@@\')).replace(\'@@READSIGNS@@\', opt(\'readsigns41.txt\', \'@@READSIGNS@@\'))\n'
       'assert format(X, \',\') in P[\'clock-sqrt\']\n') % len(P)
s2 = s[:i] + new + s[j:]
s2 = s2.replace("The small pieces are written here, in P; each stands\nonce in its page.", "The small pieces are in pieces41.md (one a line, under its name); each stands\nonce in its page.")
io.open('build_sec41.py', 'w', encoding='utf-8').write(s2)
print(len(P), 'pieces written; marks in them:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', '\n'.join(P.values())))))
