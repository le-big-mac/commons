s = open('assemble.py').read()
a = "    runs.append('# ' + f + '\\n' + cut(rd(f), 330))\n"
b = "    runs.append('# ' + f + '\\n' + cut(rd(f).split('\\n')[0], 330))\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('assemble.py', 'w').write(s)
s = open('part3.md').read()
a = "The runs with the programs as they stand (each line is the program's own; \"the largest |N'| - Tool 1\" is |N′(B)| − P(S) in case C):"
b = "The runs with the programs as they stand (the first line of each output, the program's own: the family, the modulus, the number of multisets and the cases found; the other lines, with the largest values and the multisets that have them, are in the files, and the summary below is computed from them):"
assert s.count(a) == 1; s = s.replace(a, b)
open('part3.md', 'w').write(s)
print('edit 16 made')
