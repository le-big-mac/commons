set -e
f=below24p.py
n=$(grep -n "if row == 'main': print" $f | cut -d: -f1)
sed -i "${n}c\\    if row == 'main': print('   the record of the main row has 3206110 on Z_467775 (the brief); the largest count here %s' % ('EQUALS it' if ex == 3206110 else 'is DIFFERENT from it (%+d)' % (ex - 3206110)))" $f
