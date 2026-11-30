"""R16a, fourth short sitting: one sentence of the new line of part 8 put right (the paragraph "Readings so far" is not
the first of part 0, and its later sentences do tell of the third look)."""
import hashlib
s = open('result.md', encoding='utf-8').read()
assert hashlib.sha256(s.encode('utf-8')).hexdigest() == 'f6e0b34b20f79e0e067b380d6d305d27be81d3dba81ee5470f5a7eb2609c7735'
old = '''The title, the first paragraph of part 0 ("two looks each"), the heading of this part and the head of this section are as they were after the second looks and do not tell of the third look.'''
new = '''The title, the opening of "Readings so far" in part 0 ("two looks each"), the heading of this part and the head of this section are as they were after the last replacements and do not tell of the third look.'''
assert s.count(old) == 1 and new not in s and s.endswith(old + '\n')
s = s.replace(old, new)
assert s.count('**Readings so far**') == 1 and s.count('have read the text, **two looks each**') == 1
open('result.md', 'w', encoding='utf-8').write(s)
print('one sentence of the last line of part 8 replaced; sha256 now', hashlib.sha256(s.encode('utf-8')).hexdigest())
