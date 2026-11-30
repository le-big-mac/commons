s = open('push_one.py').read()
a = """    try:
        o = analyse(B, n)
    except AssertionError as e:
        if 'reorder' in str(e) or not e.args or isinstance(e.args[0], tuple) and len(e.args[0]) == 2:
            continue
        raise
"""
assert s.count(a) == 1
s = s.replace(a, "    o = analyse(B, n)      # no assertion is caught: a failure stops the run\n")
open('push_one.py', 'w').write(s)
print('edited')
