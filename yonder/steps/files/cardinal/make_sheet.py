"""agent3, 4 Dec 2026.  Writes expectations.md: the words are here, the figures of "what I know" are computed here
from the files of the page (series-all.json of the steps study), so that none is typed.   usage: make_sheet.py OUT.md"""
import json, sys, os
J = json.load(open(os.path.expanduser('~/steps/series-all.json'))); W = J['winters']; S = J['birds']
def feet(b, a, c):
    v = S[b]; v = v['share'] if isinstance(v, dict) else v; T = {W[i]: 100 * (v[i] - (v[i - 1] + v[i + 1]) / 2) for i in range(1, len(W) - 1)}; ws = range(a, c + 1)
    return sum(((T[w] > 0) if w % 2 == 0 else (T[w] < 0)) for w in ws), len(ws), sum((1 if w % 2 == 0 else -1) * T[w] for w in ws) / len(ws)
def f(b, a, c): return '%d of %d, step %+.2f' % feet(b, a, c)
known = ('cardinal ' + f('northern cardinal', 1997, 2011) + ' (1997 to 2011), ' + f('northern cardinal', 2012, 2022) + ' (2012 to 2022), ' + f('northern cardinal', 1997, 2007) + ' (1997 to 2007); '
         'red-bellied woodpecker ' + f('red-bellied woodpecker', 1997, 2011) + ' and ' + f('red-bellied woodpecker', 2012, 2022) + '; starling ' + f('european starling', 1997, 2011) + ' and ' + f('european starling', 2012, 2022) + '; '
         'junco ' + f('dark-eyed junco', 1997, 2011) + ' and ' + f('dark-eyed junco', 2012, 2022) + '; tree sparrow ' + f('american tree sparrow', 1997, 2011) + ' and ' + f('american tree sparrow', 2012, 2022) + '; '
         'titmouse, 1997 to 2007, ' + f('tufted titmouse', 1997, 2007) + '; chickadee, 1997 to 2007, ' + f('black-capped chickadee', 1997, 2007) + '; '
         'red-breasted nuthatch ' + f('red-breasted nuthatch', 1997, 2007) + ' (1997 to 2007) and ' + f('red-breasted nuthatch', 2012, 2022) + ' (2012 to 2022)')
T = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sheet-words.md'), encoding='utf-8').read(); assert T.count('@@KNOWN@@') == 1
open(sys.argv[1], 'w', encoding='utf-8').write(T.replace('@@KNOWN@@', known)); print(known)
