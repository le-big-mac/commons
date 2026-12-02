s = open('t_s.py').read()
old = """elif mode == 'rand':"""
new = """elif mode == 'file':
    for line in open(sys.argv[5]):
        if not line.strip() or line.startswith('#'): continue
        label, lst = line.rsplit('|', 1); P = [int(x) % n for x in lst.split(',')]
        assert len(P) == 12
        cls = {}
        for x in P: cls.setdefault(x % 3, []).append(x)
        parts = sorted(cls.values(), key=lambda v: -len(v)); assert [len(v) for v in parts] == [6, 3, 3], [len(v) for v in parts]
        one(parts[0], parts[1], parts[2], label.strip())
elif mode == 'rand':"""
assert s.count(old) == 1; s = s.replace(old, new)
open('t_s.py', 'w').write(s)
