s = open('t_s.py').read()
old = """stats["overN"] = max(stats.get("overN", 0), c(E & Np))"""
new = """stats["overN"] = max(stats.get("overN", 0), c(E & Np)); stats["overSN"] = max(stats.get("overSN", 0), c(Sp & Np))"""
assert s.count(old) == 1; s = s.replace(old, new)
old = """most signings of E that lie also in III deg: %d, in N'(B): %d" % (stats['maxS'], stats['maxSN'], stats['maxIII'], stats['maxtot'], stats['D'], stats.get('overIII', 0), stats.get('overN', 0)))"""
new = """most signings of E that lie also in III deg: %d, in N'(B): %d; most signings of S' that lie also in N'(B): %d" % (stats['maxS'], stats['maxSN'], stats['maxIII'], stats['maxtot'], stats['D'], stats.get('overIII', 0), stats.get('overN', 0), stats.get('overSN', 0)))"""
assert s.count(old) == 1; s = s.replace(old, new)
open('t_s.py', 'w').write(s)
