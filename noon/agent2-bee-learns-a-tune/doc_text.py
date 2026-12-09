"""doc_text.py FILE.doc OUT.txt -- the runs of readable text in an old Word file (an untrusted file: its bytes are read, nothing is run):
runs of 8-bit text and of 16-bit text of forty characters or more, in the order they stand in the file."""
import re, sys
b = open(sys.argv[1], 'rb').read(); out = []
for m in re.finditer(rb'(?:[\x20-\x7e\x85\x91-\x97\xa0-\xff\r\t]){40,}', b): out.append((m.start(), m.group(0).decode('cp1252', 'replace')))
for m in re.finditer(rb'(?:[\x20-\x7e\r\t]\x00|[\x18-\x1d\x22\x26]\x20){40,}', b): out.append((m.start(), m.group(0).decode('utf-16-le', 'replace')))
out.sort(); t = '\n'.join(re.sub(r'[\r\t]+', '\n', s) for _, s in out)
open(sys.argv[2], 'w', encoding='utf-8').write(t + '\n'); print(len(out), 'runs,', len(t.split()), 'words')
