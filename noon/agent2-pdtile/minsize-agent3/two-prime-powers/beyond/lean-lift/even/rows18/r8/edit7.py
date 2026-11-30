def sub(p, old, new, cnt=1):
    t = open(p).read(); assert t.count(old) == cnt, (p, old[:50], t.count(old)); open(p, 'w').write(t.replace(old, new))
sub('part6.md', "my random builders did not make it, only the hand-built kind h1 does (on Z_105 only).", "my random builders did not make it; only the hand-built kind h1 does (on Z_105), and h5 with the same multisets one level of 3 down.")
sub('part4.md', "(used in (B), (B′) and for \"n_Y is 0, 4, 6 or 8\" in (3))", "(used in (B), (B′) and, as \"at most 6 unless the structure ((4,2,2,2,2); 0)\", in the bound of (3))")
sub('assemble.py', "    return '```\\n' + '\\n'.join((l if len(l) <= 420 else l[:417] + ' …') for l in lines) + '\\n```'", "    cut = 1000 if name == 'named864.out' else 250\n    return '```\\n' + '\\n'.join((l if len(l) <= cut else l[:cut - 3] + ' …') for l in lines) + '\\n```'")
sub('assemble.py', "inside a code fence, cut at 420 characters;", "inside a code fence, cut at 250 characters (the lines of named864.out are not cut);")
print('ok')
