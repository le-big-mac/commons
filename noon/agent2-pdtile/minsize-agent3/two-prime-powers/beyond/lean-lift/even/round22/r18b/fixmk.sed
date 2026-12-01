s/^out += tl\[:i1\]$/pass/
s/^out.append('\.\.\.')$/pass/
s/^out += tl\[i0:\]$/out += [l for l in tl if 'Bad minus F_0 <=' in l]/
s/here its first block and its last):/here the six lines with the numbers of Theorem R22):/
s/^        if line.startswith('STAT asserted'):$/        if line.startswith('STAT asserted') or line.startswith('STAT kind'):/
s/^        if line.startswith('STAT 3-split'):$/        if line.startswith('STAT 3-split') or line.startswith('STAT asserted'):/
