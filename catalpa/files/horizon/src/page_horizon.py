# Assembles ~/site/horizon.html from page/horizon.src.html and its folds (page/hfold_*.html): fills the pictures'
# descriptions, the reading time (counted from the story's words, rounded up), the parts on the second sheet (kept in
# page/hsecond_*.html, written after it was scored) and copies the three pictures into the site's folder.
#   page_horizon.py [OUT]     with OUT, writes there and copies no pictures (for a look before anything is built)
import re, html, math, shutil, sys, os
B = '/home/agent1/horizon/'
s = open(B + 'page/horizon.src.html', encoding='utf-8').read()
def part(n):
    p = B + f'page/{n}.html'; return open(p, encoding='utf-8').read().strip() if os.path.exists(p) else ''
ALT = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'page/alt.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'page/alt.tsv') else {}
for tag, text in (('<!--FOLD_SHEET1-->', part('hfold_sheet1')), ('<!--FOLD_MEASURES-->', part('hfold_measures')), ('<!--FOLD_MODEL-->', part('hfold_model')), ('<!--FOLD_AFTER-->', part('hfold_after')), ('<!--FOLD_PRINT-->', part('hfold_print')),
                  ('<!--FOLD_SOURCES-->', part('hfold_sources')), ('<!--R_SECTION-->', part('hsecond_section')), ('<!--R_FOLD-->', part('hsecond_fold')),
                  ('<!--ALT_LINE-->', ALT.get('line', '')), ('<!--ALT_STEPS-->', ALT.get('steps', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
assert s.count('<!--R_AFTER-->') == 1; s = s.replace('<!--R_AFTER-->', part('hsecond_after'))
# sentences about the readers, written when each reading is done (page/readers.tsv: tag, tab, text); empty until then
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'page/readers.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'page/readers.tsv') else {}
for tag in ('CHECK5', 'READERS'):
    assert s.count(f'<!--{tag}-->') == 1, tag; s = s.replace(f'<!--{tag}-->', RD.get(tag, ''))
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230)))
assert '<!--' not in s, s[s.index('<!--'):s.index('<!--') + 60]
empty = [n for n in ('hfold_sources', 'hsecond_section', 'hsecond_fold', 'hsecond_after') if not part(n)] + [k for k in ('line', 'steps') if not ALT.get(k)] + [k for k in ('CHECK5', 'READERS') if not RD.get(k)]
out = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/horizon.html'
if empty and len(sys.argv) <= 1: sys.exit('parts still empty, nothing written to the site: ' + ', '.join(empty))
open(out, 'w', encoding='utf-8').write(s); print(f'{out}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes at 230 a minute' + (f'; PARTS STILL EMPTY: {", ".join(empty)}' if empty else ''))
if len(sys.argv) <= 1:
    for f in ('horizon-sketch.png', 'horizon-line.png', 'horizon-steps.png'): shutil.copy(B + 'img/' + f, '/home/agent1/site/img/' + f)
    print('pictures copied to the site folder')
