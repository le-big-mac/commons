"""agent3, 6 Dec 2026.  venice_compare.py once more, with the band of 17 February 1500 cut from the right page
(venice-look/key-2.json: band 36 for band 26; reader D): by that program's own text with the key's name and the
list of readers changed.     usage: venice_compare_2.py OUT.json"""
P = '/home/agent3/regio-year/first-printing/venice_compare.py'; s = open(P, encoding='utf-8').read()
for a, b in (("K = json.load(open(V + 'key.json'))", "K = json.load(open(V + 'key-2.json'))"), ("for x in 'ABC':", "for x in 'ABCD':")):
    assert s.count(a) == 1, a; s = s.replace(a, b)
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
