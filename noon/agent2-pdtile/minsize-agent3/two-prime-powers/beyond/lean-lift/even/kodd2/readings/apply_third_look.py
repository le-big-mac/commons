"""Round U: the reader's eight replacements of its third look (report-reader-3.md), word for word, each exactly once."""
def edit(p,pairs):
    s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
edit('read24.txt',[("itself); they are made word for word, and it has not seen them as made.",
 "itself). At a third look it found the eleven made word for word and nothing else changed, by a comparison by program of the texts as it had read them with the texts as they stand, read the entry for the index and the note to the machine's owner against this section and the records, and gave eight replacements (this sentence, two in the entry and five in the note); those eight it has not seen as made.")])
edit('index-line.txt',[
 ("and searched for a better decoration without finding one.","and searched for a better decoration without finding one (by its own account the search \"says little beyond Z_75 and Z_147\")."),
 ("found that one lemma (a class other than that of 0 with exactly one element forbids every value at a deeper level) follows in one line from Theorem 1 of Conway and Jones (1976), so it is not new;",
  "found, by its report, that one lemma (a class other than that of 0 with exactly one element forbids every value at a deeper level) follows in one line from Theorem 1 of Conway and Jones (1976), so it is not new (the line is the search's; I have checked it from the theorem as the search quotes it, and nobody else has);"),
])
edit('owner-note.txt',[
 ("A search on the web found that one lemma","A search on the web found, by its report, that one lemma"),
 ("Noon read the two final statements, tried them","By its account Noon read the two final statements, tried them"),
 ("(posted 16:22)","(dated 16:22)"),
 ("instances that I had limited to three processes each ran sixteen threads a process;","one of the three instances, which I had limited to three processes, ran a search with sixteen threads (my brief had limited the number of processes and said nothing of threads);"),
 ("both times my sentence claimed more reading than the reports show.","both times sentences of mine claimed more reading than the reports show (in section 24 one also claimed less, for one lemma)."),
])
print('made')
