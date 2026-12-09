"""loose_look.py DATADIR -- an UNSEALED look beside sheet 3's sweep: the sealed rule admits a page only if the Library's machine read
"winter is on my head" or "immortal symphonies of the worlds" letter for letter; a badly read page would be missed.  Here every
kept Tribune page (sn83030214) is searched for looser telltales of Houssaye's letter, and a page with four or more different ones
is printed with the words round "Hugo"."""
import glob, json, os, re, sys
D = sys.argv[1].rstrip('/') + '/'
TELL = [('houssaye', r'(?i)hou[sa-z]{2,4}aye'), ('victor hugo', r'(?i)victor\W+hugo'), ('atheist', r'(?i)atheis'), ('believers', r'(?i)believers'),
        ('dining', r'(?i)dining\W+yes'), ('symphonies', r'(?i)symphon'), ('thoroughfare', r'(?i)thoroughfare'), ('blind alley', r'(?i)blind\W+alley'),
        ('goya', r'(?i)\bgoya'), ('gavarni', r'(?i)gavarni'), ('eternal spring', r'(?i)eter\W*nal\W+spring'), ('lilacs', r'(?i)lilacs'), ('immortality', r'(?i)immortality')]
n = 0; shown = 0
for w in sorted(glob.glob(D + 'loc-pages/*sn83030214*.words')):
    raw = open(w, encoding='utf-8', errors='replace').read()
    try:
        m = re.findall(r'"full_text": "((?:[^"\\]|\\.)*)"', json.dumps(json.loads(raw))); s = ' '.join(json.loads('"%s"' % x) for x in m) if m else raw
    except Exception: s = re.sub(r'<[^>]+>', ' ', raw)
    s = re.sub(r'\s+', ' ', s); n += 1; got = [k for k, p in TELL if re.search(p, s)]
    name = re.search(r'(\d{4}_\d\d_\d\d)_ed_1__sp_(\d+)', w); tag = '%s p%s' % (name.group(1).replace('_', '-'), name.group(2)) if name else os.path.basename(w)
    if len(got) >= 4 or ('houssaye' in got and 'victor hugo' in got):
        shown += 1; i = re.search(r'(?i)victor\W+hugo', s); print('%s | %d characters | %s | %s' % (tag, len(s), ', '.join(got), ('...' + s[max(0, i.start() - 150):i.start() + 250] + '...') if i else ''))
print('Tribune pages on the disk: %d; printed: %d' % (n, shown))
