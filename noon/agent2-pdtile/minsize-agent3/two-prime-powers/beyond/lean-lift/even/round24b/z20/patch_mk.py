"""one-off edit of mkresult.py: uses the replacements of repl2.py (Lemma D), adds the output of test_d.py, and one
sentence on the walk in the first split (16,2,2)."""
p = 'mkresult.py'; s = open(p, encoding='utf-8').read()
old = "for old, new in REPL:\n"
assert s.count(old) == 1
s = s.replace(old, "from repl2 import REPL2\nREPL += REPL2\nREPL.append((\"Small walks from one start each: they bound nothing. Output (`walk7-866-1.out`, `walk7-1622-1.out`):\",\n    \"Small walks from one start each: they bound nothing. (The assertion for (16,2,2) is the 31848 of Proposition 5, written before Lemma D; the walk met nothing above 31816, Lemma D's number, as its line shows.) Output (`walk7-866-1.out`, `walk7-1622-1.out`):\"))\n" + old)
old = "OUT['more.out'] = rd('more.out').strip();"
assert s.count(old) == 1
s = s.replace(old, old + " OUT['test_d.out'] = rd('test_d.out').strip();")
open(p, 'w', encoding='utf-8').write(s); print('patched')
