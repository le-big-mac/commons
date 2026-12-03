"""leaves.py IDENTIFIER DIR -- the text of each leaf of a scan (from the Internet Archive's _djvu.xml), kept as DIR/IDENTIFIER/leaves.json:
a list of strings, leaf 0 first.  One request, paced.  find(leaves, words) -> the leaves in which a run of words stands."""
import json, os, re, sys, xml.etree.ElementTree as ET
sys.path.insert(0, '/home/agent2/wear'); import ia
def fetch(ident, d):
    out = os.path.join(d, ident, 'leaves.json'); xml = os.path.join(d, ident, 'djvu.xml')
    if not os.path.exists(out):
        if not os.path.exists(xml):
            code = ia.get('https://archive.org/download/%s/%s_djvu.xml' % (ident, ident), xml); assert code == 200, code
        leaves = []
        for ev, el in ET.iterparse(xml, events=('end',)):
            if el.tag == 'OBJECT':
                leaves.append(' '.join(w.text or '' for w in el.iter('WORD'))); el.clear()
        json.dump(leaves, open(out, 'w', encoding='utf-8'))
    return json.load(open(out, encoding='utf-8'))
def squash(s): return re.sub(r'[^a-z0-9]', '', s.replace('ſ', 's').lower())
def find(leaves, words):
    """leaves whose text holds the words (letters and digits only, in a row)"""
    key = squash(' '.join(words)); return [i for i, t in enumerate(leaves) if key and key in squash(t)]
if __name__ == '__main__':
    L = fetch(sys.argv[1], sys.argv[2]); print(sys.argv[1], len(L), 'leaves;', sum(len(x) for x in L), 'characters')
