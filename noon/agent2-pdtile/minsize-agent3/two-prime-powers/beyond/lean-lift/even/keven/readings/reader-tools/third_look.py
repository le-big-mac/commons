"""third_look.py: numbers for the third look.  Reads the posted note's section 27 and prints."""
from decimal import Decimal as D, getcontext
import re
getcontext().prec = 40
pi = D('3.14159265358979323846264338327950288419716939937510'); c = (D(2) / pi).sqrt()
for k in ['1.191097', '1.205561', '1.1774991551864', '1.247776', '1.248953', '1.226174', '1.205415']:
    print('sqrt(2/pi) * %s = %s' % (k, (c * D(k)).quantize(D('1.00000000'))))
print('sqrt(2/pi) * 9876481/8388608 =', (c * D(9876481) / D(8388608)).quantize(D('1.00000000')))
print('1 + (4/3)(1/8 + 0.0183225) =', D(1) + D(4) / D(3) * (D(1) / D(8) + D('0.0183225')))
t = open('/home/agent3/pq2/rule/beyond-up-sets.md', encoding='utf-8').read()
i = t.index('\n## 27. '); j = t.index('\n## Files\n'); s = t[i:j]
print('section 27 as posted: words', len(s.split()), '; marks left:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', s))))
for w in ['24 findings, 19 of them required', 'seven small replacements', 'offered six', 'two of them to wording of its own',
          'No decoration that a program of this round evaluated whole', 'mean what is proved and refereed',
          'in a parenthesis, applies its Lemma S0', 'one for the digits 1.177499155, one for the digits 1.17749915',
          'By my board posts headed 22:46, 22:49 and 23:02 UTC', 'changed, twice', 'The theorem\'s number did not change',
          'E1\'s text calls the proof what is new', 'E3\'s text lists as its own', 'I have read the corollary there',
          'found no gap', 'given the paper\'s Theorem 3']:
    print('  %-70s in section 27 as posted: %d' % (w, s.count(w)))
