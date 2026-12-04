"""history-read.py LOC-DIR [WORDS-BEFORE WORDS-AFTER] -- the words round "brightness control" (and "brilliance control") on every newspaper page
whose recognised words have been fetched by history-loc.py, earliest first."""
import glob, os, re, sys
import xml.etree.ElementTree as ET
D = sys.argv[1]; B = int(sys.argv[2]) if len(sys.argv) > 2 else 60; A = int(sys.argv[3]) if len(sys.argv) > 3 else 90
for f in sorted(glob.glob(os.path.join(D, '*.alto.xml')), key=lambda f: re.search(r'(\d{4}-\d\d-\d\d)', f).group(1)):
    try: W = [e.get('CONTENT') for e in ET.parse(f).getroot().iter() if e.tag.endswith('String')]
    except Exception: continue
    L = [re.sub(r'[^a-z]', '', w.lower()) for w in W]; hits = [i for i in range(len(L) - 1) if L[i] in ('brightness', 'brilliance') and L[i + 1].startswith('control')]
    print('== %s: %d words, the phrase %d times' % (os.path.basename(f)[:-9], len(W), len(hits)))
    for i in hits[:2]: print('   … ' + ' '.join(W[max(0, i - B):i + A]) + ' …')
