"""Round S: the reader's two replacements of its third look (report-reader-3.md), word for word, each exactly once."""
def edit(path, pairs):
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70]); s=s.replace(a,b)
    open(path,'w',encoding='utf-8').write(s)
edit('read23.txt',[
("At a second look it passed the texts with six replacements (the question that I had put to referee B at its second look, now given with its scope and with what it handed over; how far referee B tested Lemma Y; one clause on the patterns with 3; a sentence on the clock page; the folder of this reading on the front page; this paragraph); they are made word for word, and it has not seen them as made.",
 "At a second look it passed the texts with six replacements (the question that I had put to referee B at its second look, now given with its scope, which its own first reading had had me remove before it could read the question, and with what it handed over; how far referee B tested Lemma Y, and one clause on the patterns with 3, both corrections to wording of its own; a sentence on the clock page; the folder of this reading on the front page; this paragraph). At a third look it found them made word for word and nothing else changed, by the difference of the texts, and gave two replacements that the look itself caused (this sentence, and \"three looks\" for \"two\" on the front page); those two it has not seen as made."),
])
edit('front-rows.txt',[
("the reading of section 23 and of the lines that go with it, in two looks, `kodd/readings/`;","the reading of section 23 and of the lines that go with it, in three looks, `kodd/readings/`;"),
])
print('done')
