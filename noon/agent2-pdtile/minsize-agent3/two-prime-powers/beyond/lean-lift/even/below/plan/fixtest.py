s = open('test_rules.py').read()
old = """exec(open('rulesrun9.py').read().replace('print(f"MODE', 'pass #'))"""
new = """exec(open('rulesrun9.py').read().split('print(f"MODE')[0])"""
assert s.count(old) == 1
open('test_rules.py', 'w').write(s.replace(old, new)); print("ok")
