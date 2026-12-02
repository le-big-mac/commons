"""prove-m7.py ITEMSROOT ITEM... -- a direct proof of M7 for some scans: the Archive's hOCR file gives, at the head of each of its pages, the name
of the picture file the page was read from.  For each scan, entry I of the OCR's page index (I = the table's first leaf as the finder gave it):
the bytes at that entry's place in ID_hocr.html (one small ranged request) and the picture file named there; beside it shift.txt (0 or 1) as
leaf0.py wrote it.  M7 says: the picture file's number is I + shift."""
import csv, gzip, json, os, re, subprocess, sys, time
root = sys.argv[1]; T = {}
for f in ('/home/agent2/wear/tables.csv', '/home/agent2/wear/tables-23.csv'):
    for r in csv.DictReader(open(f)):
        if r['found'] == 'table': T[r['identifier']] = r
ok = n = 0
for it in sys.argv[2:]:
    d = os.path.join(root, it); P = json.load(gzip.open(os.path.join(d, 'hocr_pageindex.json.gz'), 'rt')); i = int(T[it]['first']); sh = open(os.path.join(d, 'shift.txt')).read().split()[0]
    a = P[i][2]; r = subprocess.run(['curl', '-s', '-L', '-m', '60', '-A', 'research-script/1.0', '-r', '%d-%d' % (a, a + 700), 'https://archive.org/download/%s/%s_hocr.html' % (it, it)], capture_output=True)
    t = r.stdout.decode('utf-8', 'replace'); m = re.search(r'_(\d{4})\.(?:jp2|tif|jpg)', t); pp = re.search(r'ppageno (\d+)', t); time.sleep(1.5); n += 1
    num = int(m.group(1)) if m else None; good = num is not None and num == i + int(sh); ok += good
    print('%-32s OCR entry %4d  shift.txt %s  the hOCR page names picture file %s%s  %s' % (it[:32], i, sh, m.group(0) if m else '(none found)', ' (ppageno %s)' % pp.group(1) if pp else '', 'as M7 says' if good else 'NOT as M7 says'))
print('%d of %d scans: the picture file named is the OCR entry plus the shift' % (ok, n))
