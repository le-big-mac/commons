import io
p = 'result.tpl.md'; t = io.open(p, encoding='utf-8').read()
a = "not looked up in place but K23's. This search is read by nobody."
assert t.count(a) == 1
t = t.replace(a, "of which I read in place only K23's namings of T23 and O23, in that comparison sentence. This search is read by nobody.")
io.open(p, 'w', encoding='utf-8').write(t)
