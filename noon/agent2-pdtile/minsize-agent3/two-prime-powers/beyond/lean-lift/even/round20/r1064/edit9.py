# one-off edit of t_s.py after the reports: Remark R1 of the final table text, as statement 17 uses it: |N'(B)| <= 2048 unless (4,4,4,4,4)
t = open('t_s.py').read()
old = "    assert p['Np'] <= 2178 and (h44444 or p['Np'] <= 2076), (B, n, p['Np'])\n"
assert t.count(old) == 1
open('t_s.py', 'w').write(t.replace(old, old + "    assert h44444 or p['Np'] <= 2048, (B, n, p['Np'])      # after the reports: Remark R1 (i) of the final table text\n")); print('edit made')
