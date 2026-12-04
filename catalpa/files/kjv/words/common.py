# Shared reading for the study of rendering choices: the Hebrew verse by verse as lists of units (a lemma with a coarse grammatical class), and the English Bibles verse by verse as sets of keyed words.
import os, re, sys, collections, xml.etree.ElementTree as ET
HOME = os.path.expanduser('~'); sys.path.insert(0, HOME + '/kjv/src')
import eng
BOOKS = eng.BOOKS; DATA = HOME + '/kjv/data/oshb'; NS = '{http://www.bibletechnologies.net/2003/OSIS/namespace}'
def cls(m):
    """a coarse class from a word's own parsing: a verb's stem and form (Vqw), a noun's or adjective's number (Ns, Np, Ap), a proper noun (Np is written NP here), else the part of speech"""
    if m.startswith('V'): return m[:3]
    if m.startswith('Np'): return 'NP'
    if m[:1] in 'NA': return m[:1] + (m[3:4] or '')
    return m[:1]
def hebrew():
    """{(book, ch, v) in the King James numbering: [units in order]}, a unit being "lemma:class"; a reference that two Hebrew verses share is left out; and {unit: its commonest written form}"""
    vm = {}; partial = set()
    for v in ET.parse(f'{DATA}/VerseMap.xml').getroot().iter('{http://www.APTBibleTools.com/namespace}verse'):
        if v.get('type') == 'full': vm[v.get('wlc')] = v.get('kjv')
        else: partial.add(v.get('wlc'))
    out = {}; seen = collections.Counter(); forms = collections.defaultdict(collections.Counter)
    for b in BOOKS:
        for v in ET.parse(f'{DATA}/{b}.xml').getroot().iter(NS + 'verse'):
            r = v.get('osisID')
            if r in partial: continue
            kb, kc, kv = vm.get(r, r).split('.'); k = (kb, int(kc), int(kv)); seen[k] += 1; us = []
            for w in v:
                if w.tag != NS + 'w': continue
                lp = (w.get('lemma') or '').split('/'); mp = (w.get('morph') or '').split('/')
                if mp and mp[0][:1] in 'HA': mp[0] = mp[0][1:]
                lem = re.sub(r'\s+', '', lp[-1]); i = len(lp) - 1
                if not (lem and lem[0].isdigit()) or i >= len(mp): continue          # a bare prefix with a suffix (to him) has no word of its own
                u = lem + ':' + cls(mp[i]); us.append(u); forms[u][re.sub(r'[֑-ׇ/]', '', w.text or '')] += 1          # the written form without points and accents
            out[k] = us
    return {k: v for k, v in out.items() if seen[k] == 1}, {u: c.most_common(1)[0][0] for u, c in forms.items()}
PATH = {'kjv1611': HOME + '/kjv/data/kjb1611', 'kjv1769': HOME + '/kjv/data/bss/kjv.csv', 'bishops': HOME + '/kjv/data/bss/bishops.csv', 'geneva': HOME + '/kjv/data/bss/geneva.csv', 'coverdale': HOME + '/kjv/data/bss/coverdale.csv'}
def english(name):
    """{(book, ch, v): set of keyed words}"""
    W = eng.load_usfm(PATH[name]) if name == 'kjv1611' else eng.load_bss(PATH[name]); return {k: set(v) for k, v in W.items() if v}
def key2(w):
    """the sealed spelling key with more levellings, the same for every version: -es as -s, aun as an, -cion as -tion, ck as k; and four words whose spelling changes
    from book to book inside the Bishops' file (the checker's design read, minor 5): wherfor, therfor, midest, sted"""
    w = w.replace('cion', 'tion').replace('ck', 'k').replace('aun', 'an')
    if len(w) > 3 and w.endswith('es'): w = w[:-2] + 's'
    return FOUR.get(w, w)
FOUR = {'wherfor': 'wherefor', 'therfor': 'therefor', 'midest': 'midst', 'sted': 'stead'}
def english2(name):
    """{(book, ch, v): set of words under key2}"""
    W = eng.load_usfm(PATH[name]) if name == 'kjv1611' else eng.load_bss(PATH[name]); return {k: set(key2(x) for x in v) for k, v in W.items() if v}
SEEN = {'and', 'unto', 'to', 'which', 'that', 'upon', 'on', 'into', 'but', 'saith', 'said', 'also', 'so', 'then', 'now', 'therefor', 'wherefor', 'becaus', 'for'}          # words whose rates by company I had seen
SEEN |= {'moreouer', 'iea', 'iet', 'neither', 'thus', 'euen', 'when', 'if', 'as', 'ther', 'among', 'again'}          # and words I had seen by company as what stands in place of And at the head of a verse
def kin(x, y):
    """two forms of one English word, by a rough rule: one begins with the other, or they share all but the last letter or two of the shorter"""
    a, b = sorted((x, y), key=len); return b.startswith(a) or (len(a) >= 4 and b.startswith(a[:-2]) and len(b) - len(a) <= 3) or (len(a) >= 3 and b.startswith(a[:-1]) and len(b) - len(a) <= 2)
def verses(H):
    """the verses in the order of the books"""
    return sorted(H, key=lambda k: (BOOKS.index(k[0]), k[1], k[2]))
COMPANY = lambda b: 'W' if BOOKS.index(b) < 12 else 'C' if BOOKS.index(b) < 22 else 'O'
