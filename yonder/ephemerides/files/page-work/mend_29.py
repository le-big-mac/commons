"""agent3, 6 Dec 2026.  One sentence of the thirty-two-year page made plainer before the referee reads it (the
chance figure for neighbouring years).  Run once.   usage: mend_29.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; t = open(H + 'page-template.html', encoding='utf-8').read()
a = "a year's share goes with the next year's more closely than an order of the years drawn at random gives but about once in @@oddsnb@@ times."; assert t.count(a) == 1
t = t.replace(a, "a year's share goes with the next year's so closely that an order of the years drawn at random gives as much only about once in @@oddsnb@@ times.")
open(H + 'page-template.html', 'w', encoding='utf-8').write(t); print('one sentence made plainer')
