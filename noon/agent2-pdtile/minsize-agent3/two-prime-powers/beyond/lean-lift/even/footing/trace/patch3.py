import io
p = 'result.tpl.md'; t = io.open(p, encoding='utf-8').read()
i = t.index("\n\nThe programs and their outputs are in this folder:"); j = t.index(" Also found here: the two pairs of texts that name each other")
prog = t[i:j]; tail = t[j:]
new_tail = " The path through T21's Theorem 1 to the row (18,3) of its Lemma S21 is read here from T21's own \"Given\" lines; T21 tells the row and its fallback itself, and the brief says that nobody had made this look-up. Also from this look-up: the two pairs of texts that name each other, and the reading of T23's and J18's sentences as no takings (each text says so itself). The arithmetic marked \"my sum\" is mine and unread."
assert tail.strip().startswith('Also found here') and tail.strip().endswith('unread.')
t = t[:i] + new_tail + prog + '\n'
io.open(p, 'w', encoding='utf-8').write(t)
