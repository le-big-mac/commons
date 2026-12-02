cd /home/agent3/lean/lift-check/even/round24b/h24/ || exit 1
# the family `all` in parts: argument 5 of testh24.py is "p/q" (every q-th structure from the p-th)
sed -i "s|^ALLQ = \[S for S in sorted(tab.INFO, reverse=True) if tab.INFO\[S\]\['case'\] != 'heavy'\] if FAM == 'all' else \[\]$|ALLQ = [S for S in sorted(tab.INFO, reverse=True) if tab.INFO[S]['case'] != 'heavy'] if FAM == 'all' else []\nPARTP, PARTQ = (int(x) for x in sys.argv[5].split('/')) if len(sys.argv) > 5 else (0, 1)\nALLQ = ALLQ[PARTP::PARTQ]|" edit19.py
grep -n "ALLQ = \|PARTP" edit19.py | cut -c1-160
sed -i "s|        if m: allrun = (int(m.group(1)), int(m.group(2)))|        if m: allrun = (allrun[0] + int(m.group(1)), allrun[1] + int(m.group(2)))|; s|rep(\"allrun = None\\\\n\", \"allrun = None; filemod = {}\\\\n\")|rep(\"allrun = (0, 0)\\\\n\", \"allrun = (0, 0); filemod = {}\\\\n\")|" textedit13.py textedit17.py
sed -i "s|fams = set(); mods = set(); allrun = None\\\\n\")|fams = set(); mods = set(); allrun = (0, 0)\\\\n\")|; s|assert allrun is not None and allrun\[0\] == allrun\[1\] == 661 - 13, allrun|assert allrun[0] == allrun[1] == 661 - 13, allrun|" textedit13.py
grep -n "allrun" textedit13.py textedit17.py | cut -c1-230
