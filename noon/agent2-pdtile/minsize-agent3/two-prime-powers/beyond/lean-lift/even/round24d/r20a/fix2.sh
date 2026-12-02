set -e
# gen2.py must not import gen.py (which writes its families when run): give it its own crt
awk '{ if ($0 == "from gen import crt") { print "\n\ndef crt(rs, ms):\n    x, M = 0, 1\n    for r, m in zip(rs, ms):\n        t = ((r - x) * pow(M, -1, m)) % m\n        x += M * t\n        M *= m\n    return x" } else print }' gen2.py > gen2.tmp && mv gen2.tmp gen2.py
grep -n "from gen import\|^def crt" gen2.py || true
