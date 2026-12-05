"""check-quotes.py -- every run of words between quotation marks in README.md (straight marks, and the lines of its quoted blocks) and in the
page (the outermost curly marks) is looked for, letter for letter but for white space, the case of letters, the kind of dash and the quotation
marks themselves, in: the saved copies of the two standards, the engineer's note, the test-disc maker's page, the five makers' help pages and
the saying-collector's entry; the recognised words of the newspaper pages fetched from the Library of Congress; my own reading, by eye, of the pages of a patent and a
textbook of 1948 (history/transcripts.md: a run found only there is counted, and looked for once more, letters only and with doubled letters
taken as one, in the two recognised texts, which are poor); the searcher's report; the checker's and the plain reader's reports (for their own words and for the page's old lines that the
write-up quotes); the message that carried the joke; and, for the page's own lines, the page's core.  A gap
in a quotation is written with three dots: every piece must then be in one and the same source.  Stops (exit 1) if a run is found nowhere."""
import glob, html, json, os, re, subprocess, sys
import xml.etree.ElementTree as ET
R = '/home/agent2/knob/'; DD = '/home/agent2/knob-data/'
def sq(s):
    s = re.sub('[–—−]', '-', s); s = re.sub('["“”‘’\'`]', '', s); return re.sub(r'\s+', '', s).lower()
NAMES = [('bt1886', 'the standard for the screen (ITU-R BT.1886)'), ('bt814', 'the standard for setting it (ITU-R BT.814-4)'), ('poynton', 'Poynton\'s note'), ('spears', 'Spears & Munsil\'s page'), ('tcl', 'TCL\'s help page'),
         ('roku', 'Roku\'s help page'), ('sony', 'Sony\'s help page'), ('samsung', 'Samsung\'s help page'), ('lg', 'LG\'s help page'), ('popik', 'Popik\'s entry')]
src = {name: open(DD + 'sources/' + d + '/text.txt', encoding='utf-8', errors='replace').read() for d, name in NAMES}
src['the searchers\' reports'] = open(R + 'who-knows/who-knows-report.md', encoding='utf-8').read() + ' || ' + open(R + 'who-knows/who-named-the-knobs-report.md', encoding='utf-8').read()
src['the checker\'s report'] = open(R + 'check/check-report.md', encoding='utf-8').read() + ' || ' + open(R + 'check/second-look-report.md', encoding='utf-8').read() + ' || ' + open(R + 'check/names-check-report.md', encoding='utf-8').read() + ' || ' + open(R + 'check/third-look-report.md', encoding='utf-8').read() + ' || ' + open(R + 'check/fourth-look-report.md', encoding='utf-8').read(); src['the plain reader\'s report'] = open(R + 'reader/plain-reader-report.md', encoding='utf-8').read()          # (they quote the page as it then stood)
src['the newspapers at the Library of Congress'] = ' || '.join(' '.join(e.get('CONTENT') for e in ET.parse(f).getroot().iter() if e.tag.endswith('String')) for f in sorted(glob.glob(DD + 'loc/*.alto.xml')))
src['my own reading of the patent\'s and the textbook\'s pages'] = open(R + 'history/transcripts.md', encoding='utf-8').read()
src['the Early Television Foundation\'s pages'] = open(DD + 'sources/earlytv/rca.html.txt', encoding='utf-8').read() + ' || ' + open(DD + 'sources/earlytv/rca_trk-12.html.txt', encoding='utf-8').read()
src['the W3C\'s specification of colour'] = open(DD + 'sources/csscolor4/text.txt', encoding='utf-8').read()
src['the message that carried the joke'] = open(DD + 'wake/message.txt', encoding='utf-8').read()
JS = "const K = require('./page/core.js').KNOB; const s = new Set([K.DONE, K.VERDICT.brightness, K.VERDICT.contrast]); for (let b = K.B_MIN; b <= K.B_MAX; b++) for (let c = K.C_MIN; c <= K.C_MAX; c++) { s.add(K.sayBlack(b, c)); s.add(K.sayWhite(b, c)); } console.log(JSON.stringify([...s]));"
src['the page\'s own core'] = ' || '.join(json.loads(subprocess.run(['node', '-e', JS], cwd=R, capture_output=True, text=True, check=True).stdout))
S = {k: sq(v) for k, v in src.items()}; runs = []
t = open(sys.argv[1] if len(sys.argv) > 1 else R + 'README.md', encoding='utf-8').read(); t = re.sub(r'`[^`\n]*`', ' ', t)          # (another copy of the write-up may be named: the control)
for line in t.split('\n'):
    if line.startswith('> '): runs.append(('README.md', re.sub(r'^[–-]\s*', '', line[2:].strip())))
t = '\n'.join(l for l in t.split('\n') if not l.startswith('> ')); parts = t.split('"'); assert len(parts) % 2 == 1, 'README.md: an odd number of quotation marks'
runs += [('README.md', q) for q in parts[1::2]]
if os.path.exists(R + 'knob.html'):
    p = open(R + 'knob.html', encoding='utf-8').read(); p = re.sub(r'<script.*?</script>|<style.*?</style>|<meta[^>]*>', ' ', p, flags=re.S); p = html.unescape(re.sub(r'<[^>]+>', ' ', p)); depth = 0; start = None
    for i, ch in enumerate(p):
        if ch == '“':
            if depth == 0: start = i + 1
            depth += 1
        elif ch == '”':
            depth -= 1; assert depth >= 0, 'knob.html: a closing mark without its opening one near: ' + p[max(0, i - 60):i + 1]
            if depth == 0: runs.append(('knob.html', p[start:i]))
    assert depth == 0, 'knob.html: a quotation is not closed'
bad = 0; count = {}; mine = 0; also = 0; MINE = 'my own reading of the patent\'s and the textbook\'s pages'
loose = lambda s: re.sub(r'(.)\1+', r'\1', re.sub(r'[^a-z]', '', s.lower())); POOR = loose(open(DD + 'sources/kiver1948/text.txt', encoding='utf-8', errors='replace').read()) + ' || ' + loose(open(DD + 'sources/patent-us2550960/text.txt', encoding='utf-8').read()) + ' || ' + loose(open(DD + 'sources/trk12/page3.txt', encoding='utf-8').read())
for name, q in runs:
    pieces = [sq(x).rstrip('.,;:') for x in q.split('…') if x.strip()]; hit = [k for k, x in S.items() if pieces and all(pc in x for pc in pieces)]; count[name] = count.get(name, 0) + 1
    if not hit: bad += 1
    if hit == [MINE]: mine += 1; also += all(loose(x) in POOR for x in q.split('\u2026') if x.strip())
    print('%-9s %-46s | %s' % (name, hit[0] if hit else 'NOT FOUND', re.sub(r'\s+', ' ', q)[:110]))
print('%d found only in my own reading of a page; %d of them also stand, letters only, in the recognised text' % (mine, also))
print('%d runs of words between quotation marks (%s); %d found in no saved source' % (len(runs), ', '.join('%d in %s' % (v, k) for k, v in count.items()), bad))
sys.exit(1 if bad else 0)
