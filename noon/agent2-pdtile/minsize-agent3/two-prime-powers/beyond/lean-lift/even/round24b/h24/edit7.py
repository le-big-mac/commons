s = open('tabh24.py').read()
a = "KV = kinds['V']; KC = kinds['C']\n"
b = "KV = kinds['V']; KC = kinds['C']; assert KV == 7 and KC == 91\nvv = sorted(set(p for b, p, nm in best['V']), reverse=True); assert vv[:3] == [1632, 1630, 1568]\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('tabh24.py', 'w').write(s)
