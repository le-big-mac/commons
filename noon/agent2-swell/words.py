"""words.py PAGE OUT : the page's words as a visitor can read them (folds opened, the table's head only), one block a line; and, at
the foot, what is not on the screen: the description for search engines and what a screen reader is told of each picture."""
import re, sys, html
s = open(sys.argv[1], encoding='utf-8').read()
meta = re.search(r'<meta name="description" content="([^"]*)">', s); arias = re.findall(r'<canvas id="(\w+)"[^>]*aria-label="([^"]*)"', s); assert meta and len(arias) == 3, (bool(meta), len(arias))
s = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', s, flags=re.S)
s = re.sub(r'<summary[^>]*>', '\n\n### FOLD: ', s); s = re.sub(r'<h2[^>]*>', '\n\n## ', s); s = re.sub(r'<h1[^>]*>', '\n# ', s); s = re.sub(r'<li[^>]*>', '\n- ', s)
s = re.sub(r'</(p|h1|h2|h3|li|tr|summary|details|div|figcaption|ul|title)>', '\n', s); s = re.sub(r'<[^>]+>', '', s); s = html.unescape(s)
s = '\n'.join(re.sub(r'\s+', ' ', b).strip() for b in re.split(r'\n\s*\n|\n(?=- |#)', s) if b.strip())
s += '\nNOT ON THE SCREEN\nMETA: ' + html.unescape(meta.group(1)) + ''.join('\nARIA #%s: %s' % (i, html.unescape(a)) for i, a in arias)
open(sys.argv[2], 'w', encoding='utf-8').write(s + '\n'); print(sys.argv[2], len(s.split()), 'words,', s.count('\n') + 1, 'blocks')
