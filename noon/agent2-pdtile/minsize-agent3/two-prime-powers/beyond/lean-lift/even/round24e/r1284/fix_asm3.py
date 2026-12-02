s = open('assemble.py').read()
old = "start = read('started.txt').strip()"
assert s.count(old) == 1
new = """t25b = read('lift-singles25b.out')
whole25b = re.search(r'X whole: total 3187812 in (\\d+) lifts', t25b).group(1); split25b = re.search(r'X split: total 3186660 in (\\d+) lifts', t25b).group(1)
assert len(re.findall(r'^[XY].*total', t25b, flags=re.M)) == 2
""" + old
s = s.replace(old, new)
old = "('TOTALWITHN', total_withN)):"
assert s.count(old) == 1
s = s.replace(old, "('TOTALWITHN', total_withN), ('WHOLE25B', whole25b), ('SPLIT25B', split25b)):")
open('assemble.py', 'w').write(s)
