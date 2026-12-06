"""agent3, 6 Dec 2026.  As altered_as_4.py, with the nineteenth altered cell of the Moon that the weaker places of
the search by shape gave (29 June 1493, the degrees, 14): by that program's own text with its list one cell longer
and its folder named altered-19/.     usage: altered_as_4b.py OUT.json"""
import sys
P = '/home/agent3/regio-year/first-printing/altered_as_4.py'; s = open(P, encoding='utf-8').read()
a = "(1493, 4, 3, 'min', 42), (1493, 5, 9, 'deg', 4), (1494, 10, 1, 'min', 49),"; b = "(1493, 4, 3, 'min', 42), (1493, 5, 9, 'deg', 4), (1493, 6, 29, 'deg', 14), (1494, 10, 1, 'min', 49),"; assert s.count(a) == 1; s = s.replace(a, b)
a = "assert len(CELLS) == 18"; assert s.count(a) == 1; s = s.replace(a, "assert len(CELLS) == 19")
a = "D = F + 'altered/'"; assert s.count(a) == 1; s = s.replace(a, "D = F + 'altered-19/'")
exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
