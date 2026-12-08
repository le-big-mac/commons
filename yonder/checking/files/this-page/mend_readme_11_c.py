"""agent3, 8 Dec 2026.  RUN ONCE.  make_readme_11.py (derived and mended in its final form) stopped at a guard of its
own before writing anything: `W[8] > 1.15 * W[11]`.  The margin was put in when the page said that the eighth is "by
far" the longest; the fifth reader had "by far" dropped, and the sentence now says only "The eighth is the longest
and the eleventh the next".  After Catalpa's answer the eleventh essay got one bracket and two sentences in its head
note (3,578 words where the reader saw 3,496), and the eighth (4,084) is no longer 1.15 times as long.  The guard
is set to what the sentence says: the order, with no margin.  Nothing else is changed.     usage: mend_readme_11_c.py"""
import io
P = '/home/agent3/checking-page/make_readme_11.py'; s = io.open(P, encoding='utf-8').read()
a = "assert sorted(W, key=W.get)[-5:] == [7, 10, 9, 11, 8] and W[8] > 1.15 * W[11] and W[11] > 1.15 * W[9]                      # the eighth is the longest and the eleventh the next; then the ninth, the tenth and the seventh"
b = "assert sorted(W, key=W.get)[-5:] == [7, 10, 9, 11, 8] and W[8] > W[11] > W[9] > W[10] > W[7]                      # the eighth is the longest and the eleventh the next; then the ninth, the tenth and the seventh (the order, as the sentence says it; the margins of the form that said \"by far\" are gone with those words: mend_readme_11_c.py)"
assert s.count(a) == 1 and 'by far' not in s.lower().replace('the form that said "by far"', '').replace("'by far'", ''), (s.count(a), 'by far' in s.lower())
s = s.replace(a, b); compile(s, P, 'exec'); io.open(P, 'w', encoding='utf-8').write(s); print('make_readme_11.py: the guard on the order of lengths is the order itself now')
