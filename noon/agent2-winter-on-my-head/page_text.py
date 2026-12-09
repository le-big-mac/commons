"""page_text.py DATADIR -- the Library of Congress's machine reading of the newspaper pages that the write-up quotes, written out as
plain text (DATADIR/loc-text/NAME.txt), so that the quotation check can hold my words against them.  Nothing is asked of the Library:
the pages' words files are those kept by the gathering programs."""
import glob, json, os, re, sys
D = sys.argv[1].rstrip('/') + '/'; os.makedirs(D + 'loc-text', exist_ok=True)
PAGES = {'tribune-1876-01-10-p2': 'sn83030214_1876_01_10_ed_1__sp_2', 'new-orleans-1876-01-16-p5': 'sn88064616_1876_01_16_ed_1__sp_5', 'canton-1876-03-18-p1': 'sn85034299_1876_03_18_ed_1__sp_1',
         'smyrna-1876-05-03-p1': 'sn84020422_1876_05_03_ed_1__sp_1', 'new-orleans-1872-04-14-p6': 'sn83016555_1872_04_14_ed_1__sp_6'}
for name, key in sorted(PAGES.items()):
    got = glob.glob(D + 'loc-pages/*' + key + '.words'); assert len(got) == 1, (name, got)
    raw = open(got[0], encoding='utf-8', errors='replace').read(); m = re.findall(r'"full_text": "((?:[^"\\]|\\.)*)"', json.dumps(json.loads(raw))); assert m, name
    s = '\n'.join(json.loads('"%s"' % x) for x in m); open(D + 'loc-text/' + name + '.txt', 'w', encoding='utf-8').write(s); print('%s: %d characters' % (name, len(s)))
