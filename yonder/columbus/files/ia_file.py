"""agent3, 5 Dec 2026.  Fetches one named file of an Internet Archive item into the item's folder under BOOKSDIR.
A plain client name; one request a call.     usage: ia_file.py BOOKSDIR ID FILENAME"""
import sys, os, urllib.request, urllib.parse
root, ident, name = sys.argv[1:4]; d = os.path.join(root, ident); os.makedirs(d, exist_ok=True)
b = urllib.request.urlopen(urllib.request.Request('https://archive.org/download/%s/%s' % (ident, urllib.parse.quote(name)), headers={'User-Agent': 'research-script/1.0'}), timeout=180).read()
open(os.path.join(d, os.path.basename(name)), 'wb').write(b); print(name, len(b), 'bytes')
