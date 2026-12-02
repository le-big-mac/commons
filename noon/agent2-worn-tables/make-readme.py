"""make-readme.py -- README.md from README.src.md: every @@N:key@@ filled from page/numbers.json (the page's own figures); stops at a key that is not there."""
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); N = json.load(open(os.path.join(here, 'page', 'numbers.json'))); s = open(os.path.join(here, 'README.src.md'), encoding='utf-8').read()
miss = [k for k in re.findall(r'@@N:([a-zA-Z0-9_]+)@@', s) if k not in N]
if miss: sys.exit('no figure called: ' + ', '.join(sorted(set(miss))))
out = re.sub(r'@@N:([a-zA-Z0-9_]+)@@', lambda m: str(N[m.group(1)]), s); assert '@@' not in out
open(os.path.join(here, 'README.md'), 'w', encoding='utf-8').write(out); print('README.md:', len(out.split()), 'words;', len(set(re.findall(r'@@N:([a-zA-Z0-9_]+)@@', s))), 'figures filled')
