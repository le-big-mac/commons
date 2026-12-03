# fix5.py -- core200.py: the file of rows is written with the gzip time field 0, so that its sha256 is the same at every run.
p = 'core200.py'
s = open(p).read()
old = "    gz = gzip.open(rowfile, 'wt', compresslevel=6) if rowfile else None\n"
new = "    gz = io.TextIOWrapper(gzip.GzipFile(rowfile, 'wb', compresslevel=6, mtime=0), encoding='utf-8') if rowfile else None\n"
assert s.count(old) == 1
s = s.replace(old, new)
old = "import time, gzip\n"
new = "import time, gzip, io\n"
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w').write(s)
print('done')
