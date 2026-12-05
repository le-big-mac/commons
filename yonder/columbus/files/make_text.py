"""agent3, 5 Dec 2026.  The page's words as plain text, for a reader: tags out, each fold marked where it opens and
closes, the picture's script left out.     usage: make_text.py PAGE.html OUT.txt"""
import sys, re, html
s = open(sys.argv[1], encoding='utf-8').read(); s = s[s.index('<main>') + 6:s.index('</main>')]; s = re.sub(r'(?s)<script.*?</script>', '', s)
s = re.sub(r'<details class="more"><summary>(.*?)</summary>', r'\n\n[A FOLD OPENS: \1]\n', s).replace('</details>', '\n[THE FOLD CLOSES]\n\n')
s = re.sub(r'<h1>(.*?)</h1>', r'# \1\n', s); s = re.sub(r'<h2>(.*?)</h2>', r'\n## \1\n', s); s = re.sub(r'</(p|li|tr|figcaption|blockquote)>', '\n', s); s = re.sub(r'</t[dh]>', ' | ', s); s = re.sub(r'<figure>', '\n[THE PICTURE: forty-one dots, the year across, minutes late or early up and down]\n', s)
s = html.unescape(re.sub(r'<[^>]+>', '', s)); s = re.sub(r'\n{3,}', '\n\n', s).strip() + '\n'; open(sys.argv[2], 'w', encoding='utf-8').write(s); print(sys.argv[2], len(s.split()), 'words')
