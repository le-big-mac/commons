"""Role O23.  One-off edit of part 3: three references made exact."""
s = open('p3.md').read()
for old, new in [
 ('| yes (final program), for every D counted, that is D = B less u_2', '| yes (from the second version on), for every D counted, that is D = B less u_2'),
 ('in the multisets drawn with ALLB (their number is in `test-o23c-22.out`); (d) for every D counted |', 'in the multisets drawn with ALLB (their number is in the block of numbers above); (d) for every D counted |'),
 ('(with single elements or without; the shapes without a subclass of two that were met are in the outputs) | yes |', '(with single elements or without; the shapes without a subclass of two that were met are in the block of numbers above) | yes |'),
]:
    assert s.count(old) == 1, old; s = s.replace(old, new)
open('p3.md', 'w').write(s)
s = open('p3.md').read()
for old, new in [
 ('a test modulo two primes (`least23-x.out`, below) |', 'a test modulo two primes (`least23-x.out`, above) |'),
 ('(the largest N_11 and N_13 met are in the lines "the largest met")', '(the largest N_11 and N_13 met are in the line "the largest met")'),
 ('are in the lines "the largest met" (`cnt_not5`, `cnt_o3_other`, `cnt_other_split`), each far below its bound;', 'are in the line "the largest met" (`cnt_not5`, `cnt_o3_other`, `cnt_other_split`), the first two far below their bounds, the third (and the search, below the candidates) close to the row (19,3,1);'),
 ('(the lists "by 3-split" say which, and how often) |', '(the line "multisets by 3-split" above says which, and how often) |'),
 ('**Whether each constant is met** (from the outputs above):', '**Whether each constant is met** (from the blocks above):'),
]:
    assert s.count(old) == 1, old; s = s.replace(old, new)
open('p3.md', 'w').write(s)
s = open('p3.md').read(); old = 'the family `powers` reached the 3-split (15,7,1) on a modulus with 27).'
assert s.count(old) == 1; s = s.replace(old, old + ' The family `five` was not run.'); open('p3.md', 'w').write(s)
