"""one-off edit of mkresult.py: the marks LEADSQUOTE and LEADS (inside add-tests.md) for the last replacements"""
s = open('mkresult.py').read()
a = "('ADDTESTS', 'add-tests.md'), ('ADDPART8', 'add-part8.md'),"
assert s.count(a) == 1
s = s.replace(a, "('ADDTESTS', 'add-tests.md'), ('LEADSQUOTE', 'leads-quote.md'), ('LEADS', 'leads-lines.md'), ('ADDPART8', 'add-part8.md'),")
open('mkresult.py', 'w').write(s); print('mkresult edited')
