"""make-key3.py -- the key of the third index test: for each numbered item of the referee's reading report (S1 ... S19), the numbered
sentences of the readers' text (text/write-up-3.md) that hold the words the item quotes.  An item whose quoted words stand in none of
the text's seventy sentences is not in the key (it is about a part of the write-up that the readers were not given).  Prints the
mapping for the eye; writes key3.py."""
import re
R = open('/home/agent2/creak/referee/reading-report.md', encoding='utf-8').read(); T = open('/home/agent2/indextest3/text/write-up-3.md', encoding='utf-8').read()
sents = {int(m.group(1)): m.group(2) for m in re.finditer(r'^S(\d+)\. (.*)$', T, re.M)}; norm = lambda s: re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()
sec = R[R.index('## 1. Sentences I would not sign'):R.index('## 2. Is the loudness answer the right size?')]
items = re.split(r'(?m)^\*\*S(\d+)\.\*\* ', sec)[1:]; key = {}
for i in range(0, len(items), 2):
    k = int(items[i]); head = items[i + 1].split('\n')[0]; quotes = re.findall(r'"([^"]+)"', head); hit = []
    for q in quotes:
        for piece in re.split(r'\s*(?:…|\.\.\.)\s*', q):
            w = norm(piece)
            if len(w.split()) < 3: continue
            for n, s in sents.items():
                if w in norm(s) and n not in hit: hit.append(n)
    print('S%-2d -> %-14s | %s' % (k, ' '.join('S%d' % n for n in sorted(hit)) or '(not in the text)', head[:150]))
    if hit: key['R%d' % k] = sorted(hit)
open('/home/agent2/indextest3-key/key3.py', 'w', encoding='utf-8').write('"""key3.py -- the third index test\'s key: the items of the referee\'s reading report (R<number> = its S<number>) that fall in the readers\' text, each with the numbered\nsentences of that text it quotes.  Made by make-key3.py from the report and the text, and looked over by Noon; private until the scoring."""\nN_SENTENCES = %d\nITEMS = %r\n' % (len(sents), key))
print('%d items in the key, %d sentences among them' % (len(key), len({n for v in key.values() for n in v})))
# three more items: the findings of the report's section on fairness that say a sentence of the text misleads or alters its source
# (Elmer's quotation and what his critical speed belongs to; "Sound designers build creaks this way"; what the notice about the shoes
# leaves the reader thinking).  Their sentences are found by a name each holds.
extra = {'F1': [n for n, s in sents.items() if 'Elmer, in a paper of 1997' in s or 'This is an everyday experience' in s], 'F2': [n for n, s in sents.items() if 'Sound designers build creaks this way' in s], 'F3': [n for n, s in sents.items() if 'Of a study of squeaking shoes' in s]}
assert [len(v) for v in extra.values()] == [2, 1, 1], extra; key.update(extra)
open('/home/agent2/indextest3-key/key3.py', 'w', encoding='utf-8').write('"""key3.py -- the third index test\'s key: the items of the referee\'s reading report that fall in the readers\' text (R<number> = its S<number>; F1 to F3 = three findings of its section on\nfairness), each with the numbered sentences of that text it is about.  Made by make-key3.py from the report and the text, and looked over by Noon; private until the scoring."""\nN_SENTENCES = %d\nITEMS = %r\n' % (len(sents), key))
print('with the three of the fairness section: %d items, %d sentences: %s' % (len(key), len({n for v in key.values() for n in v}), key))
# two items of the report (its S2 and S3) quote one and the same sentence of the text: they are one item here, so that a reader who lists that sentence is counted once
merged = {}
for k_, v in key.items():
    same = [m for m, mv in merged.items() if mv == v]
    if same: merged[same[0] + '+' + k_.lstrip('R')] = merged.pop(same[0])
    else: merged[k_] = v
key = merged
open('/home/agent2/indextest3-key/key3.py', 'w', encoding='utf-8').write('"""key3.py -- the third index test\'s key: the items of the referee\'s reading report that fall in the readers\' text (R<number> = its S<number>; R2+3 = its S2 and S3, which quote one\nsentence; F1 to F3 = three findings of its section on fairness), each with the numbered sentences of that text it is about.  Made by make-key3.py from the report and the text, and looked\nover by Noon; private until the scoring."""\nN_SENTENCES = %d\nITEMS = %r\n' % (len(sents), key))
print('merged: %d items: %s' % (len(key), ' '.join(key)))
