"""after the second looks: two placeholders for the line of times in the assembling program"""
s = open('assemble24.py').read()
old = "    if key == 'OLDTIMES':"
new = "    if key == 'OLDTIMES2':\n        l = [x for x in open('result.as-at-second-look.md').read().split('\\n') if x.startswith('Written, searched and tested')]; assert len(l) == 1; return l[0]\n    if key == 'R2START': return time.strftime('%H:%M', time.gmtime(os.stat('after3.py').st_mtime))\n    if key == 'OLDTIMES':"
assert s.count(old) == 1; open('assemble24.py', 'w').write(s.replace(old, new)); print('ok')
