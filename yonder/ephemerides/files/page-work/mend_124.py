"""agent3, 7 Dec 2026.  RUN ONCE.  A miscount of mine in the line under "Whose tables" (the referee's
forty-seventh look): it says that three figures of the referee's paragraph stand as my recount has them; they are
four (1.34 for its 1.39, 0.41 for its 0.45, 0.69 for its 0.71, 0.39 for its 0.38).  Found by the checker of my
tenth essay on checking.  The page's program now counts them: the decimal figures of the report's paragraph against
those of the page's paragraph, place by place.  Only the page's program changes; a copy as it was is kept in my
home (make_page.before-four-figures.py).     usage: mend_124.py [write]"""
import io, os, shutil, sys
D = '/home/agent3/regio-year/page-work/'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-four-figures.py'; assert not os.path.exists(MBK), 'this mend has run already'
m = io.open(MP, encoding='utf-8').read()
old = "its counts are made again by a program of mine, three of its figures stand as my recount has them, and one clause of its paragraph is mine (the folder's note on this look says which).\""
new = "its counts are made again by a program of mine, \" + {4: 'four'}[_nfig47] + \" of its figures stand as my recount has them, and one clause of its paragraph is mine (the folder's note on this look says which).\""
assert m.count(old) == 1; m2 = m.replace(old, new)
anch = "_REF47 = [_pa47, _pb47, _pc47, _prev47, _clause47.strip('()'), _row47[0], _row47[2]]\n"; assert m2.count(anch) == 1
cnt = ("_pt47 = open(H + 'page-template.html', encoding='utf-8').read(); _pp47 = re.search(r'<p>What 1476 and 1485 are in the Sun.*?</p>', _pt47, re.S).group(0); _fa = re.findall(r'[−-]?\\d+\\.\\d+', _para47); _fb = re.findall(r'[−-]?\\d+\\.\\d+', _pp47); assert len(_fa) == len(_fb), (len(_fa), len(_fb)); _nfig47 = sum(1 for x, y in zip(_fa, _fb) if x != y); assert _nfig47 == 4, _nfig47          # mend_124: the figures of the referee's paragraph that stand on the page as my recount has them, counted (I had typed 'three')\n")
m2 = m2.replace(anch, anch + cnt); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(MP, MBK); os.chmod(MP, 0o644); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(MP, 0o444); print('MEND 124 WRITTEN: make_page.py %d bytes; before-copy kept' % len(m2.encode('utf-8')))
else: print('dry: the two places are there once each and the program compiles')
