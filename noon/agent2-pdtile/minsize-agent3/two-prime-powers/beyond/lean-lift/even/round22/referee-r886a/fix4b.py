s = open('fix4.py').read()
a = '''old = """                triples=Counter(), byE=Counter(), maxE=Counter(), argE={}, metG=Counter())"""
new = """                triples=Counter(), byE=Counter(), maxE=Counter(), argE={}, metG=Counter(),
                above16096=Counter(), above_values=Counter(), at16096=Counter())"""'''
b = '''old = """argE={}, metG=Counter())"""
new = """argE={}, metG=Counter(),
                above16096=Counter(), above_values=Counter(), at16096=Counter())"""'''
assert s.count(a) == 1
open('fix4.py', 'w').write(s.replace(a, b))
