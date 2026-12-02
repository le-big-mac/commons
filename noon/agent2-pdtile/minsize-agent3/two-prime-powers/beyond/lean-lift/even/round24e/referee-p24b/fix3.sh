# replaces the convoluted line of edit3.py by a plain one (text edit of my own script, before it is run)
perl -0pi -e 's/                    return \[\(3 \*\* K3 \* pow\(3 \*\* K3, -1, 5\).*?for p in pat\]\n/                    return [crt(0, K3, (p * (m \/\/ 5)) % m, m) for p in pat]\n/s' edit3.py
perl -0pi -e 's/from reflib import Cls, rand_class, count_pairs, O12, O10, M10, M12, B\n/from reflib import Cls, rand_class, count_pairs, crt, O12, O10, M10, M12, B\n/' pairs_ref.py
grep -n 'return \[crt' edit3.py; grep -n '^from reflib' pairs_ref.py
