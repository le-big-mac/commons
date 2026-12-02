import io
s = open('iii1266.py').read()
old = """            yield jX, al, [(jX, 16 + 56), (l5, 128)]"""
new = """            # at most 128 in all above j_X (T12's row (7,5)); at most 56 of them below the level l5; the sum is linear in the number below
            for ca in (0, 56): yield jX, al, [(jX, 16 + ca), (l5, 128 - ca)]"""
assert s.count(old) == 1
open('iii1266.py', 'w').write(s.replace(old, new))
