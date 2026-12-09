"""page_text.py PAGE.html OUT.txt -- the words of a saved article page (an untrusted file: it is read as text, nothing in it is run):
scripts, styles and tags taken out, entities turned into their letters, one paragraph a line."""
import html, re, sys
s = open(sys.argv[1], encoding='utf-8', errors='replace').read()
i = s.find('<div class="article-text"'); i = i if i >= 0 else s.find('<div id="artText"'); s = s[i if i >= 0 else 0:]
s = re.sub(r'(?is)<(script|style|noscript)\b.*?</\1>', ' ', s); s = re.sub(r'(?i)</(p|h[1-6]|li|div|tr|figcaption)>', '\n', s); s = re.sub(r'(?s)<[^>]+>', ' ', s)
s = html.unescape(s); out = [re.sub(r'\s+', ' ', l).strip() for l in s.split('\n')]; out = [l for l in out if l]
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(len(out), 'lines,', sum(len(l.split()) for l in out), 'words')
