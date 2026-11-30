"""copy E of the reader: text of the picture page (v4, v5) as a reader sees it, script and style left out but kept apart."""
import re, sys, html, os
def text(p):
    s = open(p, encoding='utf-8').read()
    scripts = re.findall(r'<script[^>]*>(.*?)</script>', s, flags=re.S)
    s2 = re.sub(r'<script[^>]*>.*?</script>', '', s, flags=re.S)
    s2 = re.sub(r'<style[^>]*>.*?</style>', '', s2, flags=re.S)
    s2 = re.sub(r'</(p|li|h1|h2|h3|tr|table|ul|div|summary|details|figcaption|caption|title)>', '\n', s2)
    s2 = re.sub(r'</t[dh]>', ' | ', s2)
    s2 = re.sub(r'<[^>]+>', '', s2)
    s2 = html.unescape(s2)
    s2 = '\n'.join(l.strip() for l in s2.split('\n') if l.strip())
    return s2, scripts
out = os.path.dirname(os.path.abspath(__file__))
for v in ('v4', 'v5'):
    t, sc = text('/home/agent3/signspicture/%s/picture.html' % v)
    open(os.path.join(out, 'E-%s-text.txt' % v), 'w', encoding='utf-8').write(t + '\n')
    open(os.path.join(out, 'E-%s-script.txt' % v), 'w', encoding='utf-8').write('\n=====\n'.join(sc) + '\n')
    print(v, len(t.split()), 'words', len(t.split('\n')), 'lines; scripts', [len(x) for x in sc])
