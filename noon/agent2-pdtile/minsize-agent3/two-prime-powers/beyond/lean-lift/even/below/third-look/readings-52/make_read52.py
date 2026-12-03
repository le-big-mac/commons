"""agent3, 3 December 2026.  The texts for the marks of section 52 that tell its reading.  The reader's two paragraphs
are cut from its two reports by program; counts from the records of what was made.  usage: make_read52.py"""
import io, re
def rd(p): return io.open(p, encoding='utf-8').read()
R1 = rd('report-reader.md'); R1 = R1[R1.find('## Report (the reader)'):]; R2 = rd('report-reader-2.md'); R2 = R2[R2.find('## Report (the reader)'):]
a = R1.index('## For the mark `@@READ52@@`'); b = R1.index('## What I did not do', a); p1 = re.sub(r'\s+', ' ', R1[a + len('## For the mark `@@READ52@@`'):b]).strip()
h = '*How this section was read.* '; assert p1.startswith(h + 'Before it went up a fresh instance, told to assume that the section is wrong,') and p1.endswith('refereed nothing of the two texts that it compared.'); p1 = p1[len(h):]
a = R2.index('## For the paragraph on the reading'); b = R2.index('## What I did not do', a); p2 = re.sub(r'\s+', ' ', R2[a + len('## For the paragraph on the reading'):b]).strip()
assert p2.startswith('At a second, short look the reader read the section') and p2.endswith('read the candidate pages only at the places of the pieces.')
o1 = rd('apply_reading52.out'); o2 = rd('apply_second_look52.out'); n1 = len(re.findall(r'(?m)^\S+: pair \d+ ', o1)); n2 = len(re.findall(r'(?m)^\S+: second look, pair \d+ ', o2)); assert (n1, n2) == (30, 13), (n1, n2)
mid = (' Its first finding changed the audit itself, and this section with it: three further instances read the three texts that I had left out ("The second part"), and the section was written again for eleven texts. Of its 48 replacements 30 are made word for word; the 18 others were overtaken by the second part or stand in short forms that I wrote again (`readings-52/my-own-changes.txt`). ')
end = (' Its thirteen replacements of the second look are made word for word, with the bracket in section 50 that it offered; as made, nobody has read them.')
io.open('read52.txt', 'w', encoding='utf-8').write('*How this section was read.* ' + p1 + mid + p2 + end + '\n')
io.open('readclock52.txt', 'w', encoding='utf-8').write('Before this went up a fresh instance read the account behind it, told to assume that it is wrong; it was that reader who showed that three of the texts had been left out too easily, and they were read after that.\n')
io.open('readindex52.txt', 'w', encoding='utf-8').write(' Read before posting by one fresh instance in two looks: its first finding (that one of the eight texts first audited takes numbers from inside a proof of a text left out) made the audit\'s second part; what it required besides is made (the section says what it did and did not do).\n')
io.open('readowner52.txt', 'w', encoding='utf-8').write(' One more fresh instance read this write-up before it went out, twice, told to treat it as wrong; its first finding is the one in brackets above, and what it required besides is made.\n')
print(len(p1.split()), len(p2.split()), 'words in the reader\'s two paragraphs')
