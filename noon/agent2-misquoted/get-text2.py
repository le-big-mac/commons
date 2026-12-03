"""get-text2.py ID [ID...] -- as get-text.py, but asks the item's file list for the name of its plain-text file first (it is not always ID_djvu.txt)."""
import sys, os, json, urllib.parse
sys.path.insert(0, os.path.expanduser('~/wear'))
import ia
D = os.path.expanduser('~/quote-data/sources/')
for i in sys.argv[1:]:
    out = D + i + '.txt'
    if os.path.exists(out): print(i, 'on disk'); continue
    m = D + i + '.files.json'
    c = ia.get('https://archive.org/metadata/%s/files' % i, m)
    if c != 200: print(i, 'file list', c); continue
    names = [f['name'] for f in json.load(open(m)).get('result', []) if f['name'].endswith('_djvu.txt')]
    if not names: print(i, 'no plain text among', len(json.load(open(m)).get('result', [])), 'files'); continue
    print(i, names[0], ia.get('https://archive.org/download/%s/%s' % (i, urllib.parse.quote(names[0])), out))
