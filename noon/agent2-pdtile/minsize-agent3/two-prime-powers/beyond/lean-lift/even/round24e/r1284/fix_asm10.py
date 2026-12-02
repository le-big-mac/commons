s = open('assemble.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
rep("p3 = read('parts/part3.tpl').rstrip('\\n') + '\\n\\n' + read('parts/part3b.tpl')", "p3 = read('parts/part3.tpl').rstrip('\\n') + '\\n\\n' + read('parts/part3b.tpl').rstrip('\\n') + '\\n\\n' + read('parts/part3c.tpl')")
rep("RSTART=rstart, REND=end,", "RSTART=rstart, REND=rend, LSTART=lstart, LEND=end,")
rep("values = dict(METLIST=", '''# ---- after the second looks
m2 = re.search(r'revised after the two reports between (\\d\\d:\\d\\d UTC) and (\\d\\d:\\d\\d UTC)', read('result.as-at-second-look.md')); assert m2 and m2.group(1) == rstart
rend = m2.group(2); lstart = read('started-last.txt').strip().split(' ', 1)[1]
has('last.out', "|Pi| = 10944 = 7440 (type A) + 48 (B1) + 3456 (B2) by both criteria", "(Y modulo 5: [0, 0, 0, 0, 1, 0, 1, 1])", 'no assertion failed')
lo = read('last.out'); assert lo.count("3152356 bad signings; E 382536, S' 0, III° 65664 = 6 * 10944, N' 0") == 5 and lo.count('III° 65760 = 6 * 10960') == 5
assert "(7,5) (as returned): {" in read('hc.out') and 'after the second looks: (r1) 10944' in read('hc.out')
values = dict(METLIST=''')
rep("revision from %s to %s' % (len(text), text.count('\\n'), total_pairs, values['RSTART'], values['REND']))", "revision from %s to %s; last replacements from %s to %s' % (len(text), text.count('\\n'), total_pairs, values['RSTART'], values['REND'], values['LSTART'], values['LEND']))")
open('assemble.py', 'w').write(s)
