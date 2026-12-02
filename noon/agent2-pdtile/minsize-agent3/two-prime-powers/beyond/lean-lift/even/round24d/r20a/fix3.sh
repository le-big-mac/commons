set -e
grep -n "C\[i\] = (C\[i\] + (n // m3) \* 3 \*\* j1" y20.py | cut -c1-60
