"""agent3, 4 Dec 2026.  Writes expectations-2.md: the words are in sheet2-words.md, the figures of "what I know"
are taken here from the first sheet's summaries, so that none is typed.   usage: make_sheet2.py OUT.md"""
import json, sys, os
H = os.path.dirname(os.path.abspath(__file__)); SW = json.load(open(os.path.join(H, 'summary-winter.json'))); SN = json.load(open(os.path.join(H, 'summary-november.json')))
def st(S, b, span, fit='M0'): return '%+.2f' % S['birds'][b][fit][span]['step']
B, C, A = '2012-2022', '1997-2007', '1997-2011'
known = ('cardinal, 2012 to 2022, November %s, December to February together %s; 1997 to 2007, November %s, the three months %s; 1997 to 2011, the three months %s under M0 and %s under M2. '
         'Junco, 2012 to 2022, November %s, the three months %s; 1997 to 2007, November %s, the three months %s; 1997 to 2011, the three months %s under M0 and %s under M2. '
         'Blue jay, 2012 to 2022, November %s, the three months %s. Titmouse, 2012 to 2022, November %s, the three months %s. White-breasted nuthatch, 2012 to 2022, November %s, the three months %s. '
         'Tree sparrow, 1997 to 2011, the three months %s under M0 and %s under M2. Cardinal, November, 2012 to 2022, under M2: %s. '
         'Birds of the thirteen with a step above zero under M0, 2012 to 2022: %d in November, %d in the three months together'
         % (st(SN, 'northern cardinal', B), st(SW, 'northern cardinal', B), st(SN, 'northern cardinal', C), st(SW, 'northern cardinal', C), st(SW, 'northern cardinal', A), st(SW, 'northern cardinal', A, 'M2'),
            st(SN, 'dark-eyed junco', B), st(SW, 'dark-eyed junco', B), st(SN, 'dark-eyed junco', C), st(SW, 'dark-eyed junco', C), st(SW, 'dark-eyed junco', A), st(SW, 'dark-eyed junco', A, 'M2'),
            st(SN, 'blue jay', B), st(SW, 'blue jay', B), st(SN, 'tufted titmouse', B), st(SW, 'tufted titmouse', B), st(SN, 'white-breasted nuthatch', B), st(SW, 'white-breasted nuthatch', B),
            st(SW, 'american tree sparrow', A), st(SW, 'american tree sparrow', A, 'M2'), st(SN, 'northern cardinal', B, 'M2'),
            sum(SN['birds'][b]['M0'][B]['step'] > 0 for b in SN['birds']), sum(SW['birds'][b]['M0'][B]['step'] > 0 for b in SW['birds'])))
T = open(os.path.join(H, 'sheet2-words.md'), encoding='utf-8').read(); assert T.count('@@KNOWN@@') == 1
open(sys.argv[1], 'w', encoding='utf-8').write(T.replace('@@KNOWN@@', known)); print(known)
