"""get-text.py ID [ID...] -- the Internet Archive's plain OCR text of a scan (ID_djvu.txt), paced; each into ~/quote-data/sources/ID.txt"""
import sys, os
sys.path.insert(0, os.path.expanduser('~/wear'))
import ia
for i in sys.argv[1:]:
    out = os.path.expanduser('~/quote-data/sources/%s.txt' % i)
    if os.path.exists(out): print(i, 'on disk'); continue
    print(i, ia.get('https://archive.org/download/%s/%s_djvu.txt' % (i, i), out))
