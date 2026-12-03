"""The text of two versions of the picture page, a sentence to a line, as a difference.  usage: text_diff.py OLD.html NEW.html > OUT"""
import io, re, difflib, html, sys
def text(p):
    t = io.open(p, encoding='utf-8').read()
    i = t.index('<body'); j = t.index('var DATA = ')
    t = re.sub(r'<script.*?$', '', t[i:j], flags=re.S); t = re.sub(r'<style.*?</style>', '', t, flags=re.S)
    t = re.sub(r'</(td|th)>', ' | ', t); t = re.sub(r'</(p|li|h1|h2|h3|tr|figcaption|summary|ul|div)>', '\n', t); t = re.sub(r'<[^>]+>', '', t); t = html.unescape(t)
    out = []
    for para in t.split('\n'):
        para = re.sub(r'\s+', ' ', para).strip()
        if para: out += [s for s in re.split(r'(?<=[.;:]) (?=[A-Z("])', para)]
    return out
a, b = text(sys.argv[1]), text(sys.argv[2])
print('\n'.join(difflib.unified_diff(a, b, 'the version before (text, a sentence to a line)', 'the new version', lineterm='', n=1)))
