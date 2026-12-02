"""R1266, last replacements: N24's own sentences on which of its propositions carries which number, quoted by program
(the file is wrapped: line breaks are taken out before the search).  Prints the sentence of its part 6, the clause of
its Lemma E24, and the "Given" of its Lemma N24; writes the sentence of part 6 to n24-part6.txt."""
import re
s = open('/home/agent3/lean/lift-check/even/round-n24/n24/result.final.md').read()
flat = re.sub(r'\s+', ' ', s)
def sentence(key, left=('. ', '; ', ': '), maxlen=1500):
    i = flat.index(key); assert flat.count(key) == 1, (key, flat.count(key))
    a = max(flat.rfind('. ', 0, i), flat.rfind('.) ', 0, i)) + 2
    b = flat.find('. ', i + len(key)); b = len(flat) if b < 0 else b + 1
    return flat[a:b]
k1 = 'the numbers 28552 and 27096 rest on them'
q1 = sentence(k1)
print("PART 6 (the sentence that holds '%s'):\n%s\n" % (k1, q1))
k2 = '1536 and 2048 since the reports, by Proposition T24'
print("LEMMA E24 (the sentence that holds '%s'):\n%s\n" % (k2, sentence(k2)))
k3 = 'for four num'
i = flat.index('**Lemma N24 (twenty-four elements; divisors prime to 3).**'); j = flat.index('For every multiset B of twenty-four elements on every odd modulus', i)
print("LEMMA N24, its 'Given':\n%s\n" % flat[i:j])
open('n24-part6.txt', 'w').write(q1 + "\n")
# where the part-6 sentence stands
h = [m.start() for m in re.finditer(r'## 6\. ', flat)]
print("the sentence of part 6 begins at character %d of the text without line breaks; headings '## 6. ' at %s" % (flat.index(q1), h))
