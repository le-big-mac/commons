# last_r.py before its first run: one more assert on a number typed into Remark T26, and two sentences on J24 made exact
s = open('last_r.py', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)
rep("assert '269 rows: the (O6) number", "assert 'os(23): by (O6) 737202, with Remark O7 701110 (oddrows_r.out), or b(23) = 947100' in nd\nassert '269 rows: the (O6) number")
rep("""its theorem begins "' + Q_JH + '", goes on to name them, and reads: "' + Q_JC + '" Of its standing""",
    """its theorem begins "' + Q_JH + '" (that "Given" goes on; I do not quote the rest) and claims: "' + Q_JC + '" Of its standing""")
rep("""J24's first sentence and the head of its theorem with the first sentence of its "Given" and its claim (the rest of that "Given" passed my screen once, cut; I use nothing of it);""",
    """J24's first sentence and the head of its theorem with the first sentence of its "Given" and its claim (my look-up printed more than that: its title, its first paragraph and the theorem's "Given" in cuts; I quote and use only the lines given in the item on b(24));""")
open('last_r.py', 'w', encoding='utf-8').write(s)
print('ok')
