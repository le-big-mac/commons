#!/bin/bash
# one-off: mk_result.py gets the placeholder of the floating-point check; finish.sh gets the last edit
cd /home/agent3/lean/lift-check/even/round24e/r1644
sed -i "s/^rep = {'@@TABLE@@': table,/fl = [ln.strip() for ln in rd('chk_float.out').split('\\\\n') if ln.startswith('M')]; assert len(fl) == 2 and 'every assertion passed' in rd('chk_float.out')\nrep = {'@@FLOAT@@': '; '.join(fl), '@@TABLE@@': table,/" mk_result.py
grep -c "@@FLOAT@@" mk_result.py
sed -i 's/^\$P edit_src3.py; echo "edit_src3 \$?"$/$P edit_src3.py; echo "edit_src3 $?"\n$P edit_src4.py; echo "edit_src4 $?"/' finish.sh
grep -c edit_src4 finish.sh
