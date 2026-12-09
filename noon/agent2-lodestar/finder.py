"""finder.py count | show [ID ...] -- the passages of the corpus's texts that speak of the Pole Star together with degrees and the pole.

A text is cut into blocks: each paragraph, heading, list item, whole table, line of verse or note of its XML (a note inside a
paragraph is a block of its own and its words are not the paragraph's), its words run together with single spaces, the long s made
s, a line-end hyphen mark dropped, a gap marked by a dot.
A block is a HIT if, in lower case, it has a star word AND a word of measure AND the word pole; it is a NEAR HIT if it has a star word
and a word of measure but not the word pole.  Both are read.
  star word:  north/pole/polar/load/lode/lead star (with or without hyphen or space, old spellings), stella maris, stella polaris,
              polaris, cynosura, lodestar, or the guards (guardes, gards, gardes)
  measure:    degree(s) (degre, degrees, degr.), deg., gr., minute(s), or the sign for degrees
  pole:       pole, poole, pol.
"count" prints for every text ONLY numbers (blocks, blocks with a star word, hits, near hits): it was written to be run BEFORE the sheet
is sealed and shows no word of any text.  "show" prints the hits and near hits themselves, and is for after the seal."""
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import corpus
D = os.path.expanduser('~/lodestar-data/tcp/')
BLOCK = {'p', 'head', 'item', 'table', 'l', 'note', 'label', 'trailer', 'argument', 'salute', 'signed', 'closer', 'opener', 'byline', 'q', 'quote', 'ab', 'figDesc', 'titlePart'}
STAR = re.compile(r"\b(north|northe|pole|polar|load|lode|lead|leade|lod|loade|loode)[- ]?(starr?e?s?|sterr?e?s?)\b|\bstella (maris|polaris)\b|\bpolaris\b|\bcynosur|\bgu?[ae]rdes?\b|\bguards?\b|\bgards?\b")
MEAS = re.compile(r"\bdegre+s?\b|\bdegr?\b|\bdeg\b|\bgr\b|\bgrad[ue]s?\b|\bmin[ui]t|°")
POLE = re.compile(r"\bpoo?le?s?\b|\bpol\b")


def local(tag): return tag.rsplit('}', 1)[-1]


def own_text(e):
    """the words of the element e without those of the blocks inside it (a note inside a paragraph is a block of its own); the inner
    blocks are returned beside the words.  A table is one block with all its cells."""
    out, inner = [], []
    def walk(x):
        t = local(x.tag)
        if t in BLOCK: inner.append(x); out.append(' ')
        elif t == 'g':
            if 'EOLhyphen' not in (x.get('ref') or ''): out.append(x.text or '')
        elif t == 'gap': out.append('•')
        else:
            out.append(x.text or '')
            if t in ('cell', 'row'): out.append(' ')
            for c in x: walk(c)
            if t in ('cell', 'row'): out.append(' | ' if t == 'cell' else ' // ')
        out.append(x.tail or '')
    out.append(e.text or '')
    for c in e: walk(c)
    return re.sub(r'\s+', ' ', ''.join(out)).replace('ſ', 's').strip(), inner


def blocks(path):
    root = ET.parse(path).getroot()
    body = None
    for e in root.iter():
        if local(e.tag) == 'text': body = e; break
    assert body is not None, 'no text element'
    out = []
    def walk(e):
        if local(e.tag) in BLOCK:
            t, inner = own_text(e)
            if t: out.append(t)
            for c in inner: walk(c)
        else:
            for c in e: walk(c)
    walk(body)
    return out


def hits(bl):
    low = [b.lower() for b in bl]
    star = [i for i, b in enumerate(low) if STAR.search(b)]
    hit = [i for i in star if MEAS.search(low[i]) and POLE.search(low[i])]
    near = [i for i in star if MEAS.search(low[i]) and not POLE.search(low[i])]
    return star, hit, near


if __name__ == '__main__':
    mode = sys.argv[1]; want = set(sys.argv[2:])
    B = [b for b in corpus.books() if not want or b['id'] in want]
    tot = [0, 0, 0, 0, 0]
    for b in B:
        f = D + b['id'] + '.xml'
        if not os.path.exists(f): print('%s  %s  NOT FETCHED' % (b['id'], b['date'])); continue
        try: bl = blocks(f)
        except Exception as e: print('%s  %s  COULD NOT BE READ: %s' % (b['id'], b['date'], str(e)[:80])); continue
        star, hit, near = hits(bl); tot[0] += 1; tot[1] += len(bl); tot[2] += len(star); tot[3] += len(hit); tot[4] += len(near)
        if mode == 'count': print('%s  %-9s  %6d blocks  %4d with a star word  %3d hits  %3d near hits' % (b['id'], b['date'], len(bl), len(star), len(hit), len(near)))
        else:
            for i in sorted(hit + near): print('== %s %s (%s) block %d%s\n%s\n' % (b['id'], b['date'], b['author'][:40], i, '' if i in hit else ' NEAR HIT', bl[i]))
    print('FINDER: %d texts read; %d blocks; %d with a star word; %d hits; %d near hits' % tuple(tot))
