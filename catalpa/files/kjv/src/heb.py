# The Hebrew Bible verse by verse as sequences of (lemma, parsing), from the Open Scriptures Hebrew Bible (morphhb), with each verse given its King James reference.
# usage: python3 -I heb.py DATA_DIR OUT_DIR   -> OUT_DIR/hebrew.tsv (book, chapter, verse in the King James numbering; words; the signature), OUT_DIR/heb.out
# A verse's signature is the sequence of its words' lemma and parsing (so spelling with or without vowel letters does not count; a different form of a word does).
import sys, os, re, hashlib, collections, xml.etree.ElementTree as ET
DATA, OUT = sys.argv[1], sys.argv[2]; NS = '{http://www.bibletechnologies.net/2003/OSIS/namespace}'
BOOKS = 'Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal'.split()
vm = {}; partial = set()
for v in ET.parse(f'{DATA}/VerseMap.xml').getroot().iter('{http://www.APTBibleTools.com/namespace}verse'):
    if v.get('type') == 'full': vm[v.get('wlc')] = v.get('kjv')
    else: partial.add(v.get('wlc'))
rows = []; log = collections.Counter()
for b in BOOKS:
    root = ET.parse(f'{DATA}/{b}.xml').getroot()
    for v in root.iter(NS + 'verse'):
        ref = v.get('osisID')
        if ref in partial: log['verses left out because the two numberings split them'] += 1; continue
        k = vm.get(ref, ref); words = []
        for w in v:                                    # the words of the running text only: a word inside a note (a reading from the margin) is not a child of the verse
            if w.tag == NS + 'w': words.append((re.sub(r'\s+', '', w.get('lemma') or ''), w.get('morph') or ''))
        kb, kc, kv = k.split('.'); sig = hashlib.sha1(' '.join(f'{l}|{m}' for l, m in words).encode()).hexdigest()[:16]; lem = hashlib.sha1(' '.join(l for l, m in words).encode()).hexdigest()[:16]
        rows.append((kb, int(kc), int(kv), len(words), sig, lem)); log['verses'] += 1
with open(f'{OUT}/hebrew.tsv', 'w') as f:
    f.write('book\tchapter\tverse\twords\tsig\tlemsig\n'); [f.write('\t'.join(str(x) for x in r) + '\n') for r in rows]
seen = collections.Counter((r[0], r[1], r[2]) for r in rows)
with open(f'{OUT}/heb.out', 'w') as f:
    f.write('; '.join(f'{k}: {v}' for k, v in log.items()) + f'; references given to two verses: {sum(1 for v in seen.values() if v > 1)}\n')
print(open(f'{OUT}/heb.out').read())
