"""agent3, 5 Dec 2026.  Three sentences of the page set right after my own reading of the build: the whole
shortcut is what 1498 shows, but three other late years do not rule it out; a rank correlation "as large either
way" is a rise or a fall; and the Moon's paragraph now has two stretches.  Run once.   usage: mend_19.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; t = open(H + 'page-template.html', encoding='utf-8').read(); m = open(H + 'make_page.py', encoding='utf-8').read()
def sub(s, old, new): assert s.count(old) == 1, old[:50]; return s.replace(old, new)
t = sub(t, "The whole shortcut fits 1498 alone, the year in which I first saw it.</p>", "Only 1498, the year in which I first saw it, comes out at the whole shortcut (@@s98@@); of the other years, 1502, 1504 and 1505 could just pass for it.</p>")
t = sub(t, "gives as steady a rise about once in @@odds18@@ times.", "gives as steady a rise or fall about once in @@odds18@@ times.")
t = sub(t, "gives so steady a rise about once in @@odds22@@ times.", "gives so steady a rise or fall about once in @@odds22@@ times.")
t = sub(t, "it mostly does so by a minute or two of arc, but one stretch has a plain shape. From 6 January", "it mostly does so by a minute or two of arc, but in the two years read whole one stretch has a plain shape. From 6 January")
m = sub(m, "assert max(ALL22, key=wsh) == '1498' and wsh('1498') > 0.9 and Y22['1498']['without_to'] > 1.0 and sorted(wsh(y) for y in ALL22)[-2] < 0.85          # \"The whole shortcut fits 1498 alone\"",
        "assert max(ALL22, key=wsh) == '1498' and wsh('1498') > 0.9 and sorted(wsh(y) for y in ALL22)[-2] < 0.85 and sorted(y for y in ALL22 if Y22[y]['without_to'] >= 1.0) == ['1498', '1502', '1504', '1505']; V['s98'] = pc(wsh('1498'))          # \"Only 1498 ... comes out at the whole shortcut; ... 1502, 1504 and 1505 could just pass for it\"")
open(H + 'page-template.html', 'w', encoding='utf-8').write(t); open(H + 'make_page.py', 'w', encoding='utf-8').write(m); print('four sentences and one check changed')
