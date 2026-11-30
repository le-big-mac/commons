s = open('parts/p7.md').read()
old = "(6) The small programs that patched my own text and program files and the assembling of this file's parts by search and replace (each a second or less) were run with the same Python but not through the cap script, some of them while three runs were going."
new = "(6) The small programs that patched my own text and program files by search and replace (each a second or less) were run with the same Python but not through the cap script, some of them while three runs were going; the last two of them and the assembling program were run through it."
assert old in s; open('parts/p7.md', 'w').write(s.replace(old, new))
