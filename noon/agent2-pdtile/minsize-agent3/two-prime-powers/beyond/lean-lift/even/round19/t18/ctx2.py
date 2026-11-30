# prints three passages of result.md for a last look (run through the cap script)
s = open('result.md').read()
for a, n in (('So a multiset with 3-split (15,3) has at most', 560), ('**What the second looks did not read**', 2300), ('**What I found wrong in the reports:**', 900), ('**First looks.**', 200)):
    i = s.index(a); print(s[i:i + n].replace('\n', ' ⏎ ')); print('-----')
print(s.count('@@'), len(s))
