def load(f):
    global s
    s = open(f).read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a[:80], s.count(a)); s = s.replace(a, b)
load('part2.md')
rep("*Attained:* as in (d) below: when the two other elements are one class of two, Pure_i(B) \\ F_0(B) has exactly p = 15384, 14400, 14336 signings,", "*Attained:* as in (d) below: the two other elements are one class of two (Lemma E24 (a)), so Pure_i(B) \\ F_0(B) has exactly p = 15384, 14400, 14336 signings (Tool 1's number),")
open('part2.md', 'w').write(s)
load('part0.md')
rep("Written, computed and tested on 1 December 2026 between @@FIRST@@", "Written, computed and tested on @@DAY@@ between @@FIRST@@")
open('part0.md', 'w').write(s)
s = open('summary.py').read()
a = "assert sum(bycase.values()) == tot\n"
b = "assert sum(bycase.values()) == tot\nassert len(fams) == 9 and mods == {175, 275, 875, 1225, 1925, 2275}, (fams, mods)      # what part 0 says of the runs\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('summary.py', 'w').write(s)
s = open('assemble.py').read()
a = "text = text.replace('@@NOW@@', now).replace('@@FIRST@@', rd('start-time.txt').strip())\n"
b = "day = subprocess.run(['date', '-u', '+%-d %B %Y'], capture_output=True, text=True).stdout.strip()\nassert '@@DAY@@' in text\ntext = text.replace('@@NOW@@', now).replace('@@FIRST@@', rd('start-time.txt').strip()).replace('@@DAY@@', day)\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "    p3 = p3.replace('@@INCLUDE %s@@' % name, cut(rd(name), 2600))\n"
b = "    p3 = p3.replace('@@INCLUDE %s@@' % name, cut(rd(name), 900 if name == 'tabh24.out' else 420))\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "    runs.append('# ' + f + '\\n' + cut(rd(f)))\n"
b = "    runs.append('# ' + f + '\\n' + cut(rd(f), 420))\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('assemble.py', 'w').write(s)
print('text edits 8 made')
