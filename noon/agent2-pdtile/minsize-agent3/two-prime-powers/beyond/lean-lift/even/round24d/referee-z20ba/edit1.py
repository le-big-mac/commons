p = 'ra10.py'; s = open(p).read()
old = """            cnt = {}
            for a in d2[:10]: cnt[a] = cnt.get(a, 0) + 1
            big = max(cnt, key=cnt.get)"""
new = """            topdig = d3 if (lev == 3 and len(set(d2)) == 1) else d2
            cnt = {}
            for a in topdig[:10]: cnt[a] = cnt.get(a, 0) + 1
            big = max(cnt, key=cnt.get)"""
assert s.count(old) == 1; s = s.replace(old, new)
old2 = "                if t < len(d2) and d2[t] == big and kk < 6: r.append(six[kk]); kk += 1"
new2 = "                if t < len(topdig) and topdig[t] == big and kk < 6: r.append(six[kk]); kk += 1"
assert s.count(old2) == 1; s = s.replace(old2, new2)
open(p, 'w').write(s)
