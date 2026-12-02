"""one-off edit of final.py: the heading and one sentence of Remark 10 said "three counts"; more counts stand there now."""
p = 'final.py'; s = open(p, encoding='utf-8').read()
old = "# proof of Theorem 6 (b)\n"
add = ('rep("**Remark 10 (the main row: three counts, and what a text on it must show; nothing here is proved).**", "**Remark 10 (the main row: counts on built multisets, and leads for a text on it; nothing here is proved).**")\n'
       'rep("Three counts now answer that for BUILT multisets; they bound nothing.)", "Three counts answered that for BUILT multisets after the first reports, and more were added after the second looks (the end of this remark); they bound nothing.)")\n')
assert s.count(old) == 1; open(p, 'w', encoding='utf-8').write(s.replace(old, add + old)); print('patched')
