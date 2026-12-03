# need_r.py, part (4): the pattern is anchored at the start of the line (it had matched the line of S' "with rule D")
s = open('need_r.py', encoding='utf-8').read()
old = "mm = re.search(rf'rule D \\(table\\), three {par} classes +(\\d+) +(\\d+) ', tx)"
assert s.count(old) == 1
s = s.replace(old, "mm = re.search(rf'^rule D \\(table\\), three {par} classes +(\\d+) +(\\d+) ', tx, re.M)")
open('need_r.py', 'w', encoding='utf-8').write(s)
