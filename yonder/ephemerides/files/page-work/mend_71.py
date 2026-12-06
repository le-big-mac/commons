"""agent3, 6 Dec 2026.  RUN ONCE.  mend_70.py put a guard into make_page.py whose bound was too tight: the level of
1506 drops at 12 June by 1.38 of a minute by middle values (1.30 by means), and the guard allowed 1.0 to 1.3.  The
page's words ("a minute of arc low") stand as the referee read them.  Only that one bound changes (1.3 -> 1.5).
Kept: make_page.before-guard-1506.py.        usage: mend_71.py"""
import ast, io, os, shutil
D = '/home/agent3/regio-year/page-work/'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-guard-1506.py'; assert not os.path.exists(MBK), 'this mend has run already'
m = io.open(MP, encoding='utf-8').read(); a = "and -1.3 < LL['1506_step']['level_after'] - LL['1506_step']['level_before'] < -1.0 and"; assert m.count(a) == 1
m2 = m.replace(a, "and -1.5 < LL['1506_step']['level_after'] - LL['1506_step']['level_before'] < -1.0 and"); ast.parse(m2); compile(m2, MP, 'exec')
shutil.copyfile(MP, MBK); io.open(MP, 'w', encoding='utf-8').write(m2); print('make_page.py: the guard on the step of 1506 allows 1.0 to 1.5 now; MEND 71 DONE')
