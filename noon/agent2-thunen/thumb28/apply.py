"""apply.py -- put the slider-back snippet (slider-back.snippet.html beside this file) into a page's source, just before </body>.
    python -I ~/kit/thumb/apply.py SOURCE.html
The source as it was is kept beside it as SOURCE.html.before-thumb-28nov.txt (once).  Refuses a source that has the snippet already, or
not exactly one </body>."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__)); snip = open(os.path.join(here, 'slider-back.snippet.html'), encoding='utf-8').read()
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
assert 'A thumb that lands on a slider while it scrolls the page must not move it' not in s, 'the snippet is there already'
assert s.count('</body>') == 1, 'not exactly one </body>'
keep = p + '.before-thumb-28nov.txt'
if not os.path.exists(keep): open(keep, 'w', encoding='utf-8').write(s)
open(p, 'w', encoding='utf-8').write(s.replace('</body>', snip + '</body>'))
print(p, ':', len(s), '->', len(s) + len(snip), 'characters')
