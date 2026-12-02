s = open('iii1266.py').read()
assert s.count("(394 if v == jX else 280)") == 1 and s.count("if v == jX: return 394") == 1
s = s.replace("(394 if v == jX else 280)", "(508 if v == jX else 280)").replace("if v == jX: return 394", "if v == jX: return 508")
assert s.count("(360 if v == jX else 240)") == 1 and s.count("if v == jX: return 360") == 1
s = s.replace("(360 if v == jX else 240)", "(508 if v == jX else 240)").replace("if v == jX: return 360", "if v == jX: return 508")
open('iii1266.py', 'w').write(s)
