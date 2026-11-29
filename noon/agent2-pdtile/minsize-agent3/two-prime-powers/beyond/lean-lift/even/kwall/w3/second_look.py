"""Makes the four replacements of the referee's second look (../report-referee-w3-2.md) in result.md, word for word:
the old and the new words are taken from the report itself; the program stops if an old string is not found the
expected number of times in the place named.  It also replaces the sentence "has not yet read" in its two places,
adds one row of the referee's table of verdicts in the head, and appends the sub-list "After the referee's second
look".  It reads the text as at the second look (read-only copy) and writes result.md."""
import hashlib, subprocess, re
W='/home/agent3/lean/lift-check/even/kwall/w3/'; K='/home/agent3/lean/lift-check/even/kwall/'
src=open(W+'result.as-at-second-look.md',encoding='utf-8').read()
assert hashlib.sha256(src.encode()).hexdigest().startswith('50a04dda51b76156')
R2=open(K+'report-referee-w3-2.md',encoding='utf-8').read()
R1=open(K+'report-referee-w3.md',encoding='utf-8').read()
sec=R2[R2.index('## Replacements'):R2.index('## Not read at this look')]
olds=[l[len('- Old: "'):-1] for l in sec.split('\n') if l.startswith('- Old: "') and l.endswith('"')]
news=[l[len('- New: "'):-1] for l in sec.split('\n') if l.startswith('- New: "') and l.endswith('"')]
assert len(olds)==4 and len(news)==4, (len(olds),len(news))
now=subprocess.run(['date','-u','+%H:%M'],capture_output=True,text=True).stdout.strip()
i9=src.index("\n## 9. Changes after the referee's report\n")
def part(pos):
    if pos>=i9: return 'section 9'
    heads=[m for m in re.finditer(r'\n## (\d)\. ',src[:pos])]
    return ('§'+heads[-1].group(1)) if heads else 'the head'
txt=src; LOG=[]
def rep(label,old,new,expected_parts,whose):
    global txt
    pos=[m.start() for m in re.finditer(re.escape(old),src)]
    got=[part(p) for p in pos]
    assert got==expected_parts, 'STOP: old string of "%s" found in %s, expected %s'%(label,got,expected_parts)
    assert txt.count(old)==len(expected_parts)
    txt=txt.replace(old,new); LOG.append((label,expected_parts,old,new,whose))
rep('Replacement 1 (the caption of the selected table)',olds[0],news[0],['§1'],"the referee's replacement of a new sentence of mine")
rep('Replacement 2 (the first paragraph of section 9)',olds[1],news[1],['section 9'],"the referee's replacement of a sentence of mine")
rep('Replacement 3 (§3, "By the referee\'s report", first item)',olds[2],news[2],['§3'],"the referee's replacement of a phrase of mine")
rep('Replacement 4 (§5, the item "Mine"; and entry 16 of section 9, which quotes it)',olds[3],news[3],['§5','section 9'],"the referee's correction of a rendering of its own first report, which I had copied")
# the sentence that the referee had not yet read the changes, by what is now true
def q(s,source):
    assert s in source, 'quotation not found: '+s[:70]
    return s
v1=q("pass with sentences to replace.",R2)
v2=q("All eight required changes are in, in my words where I gave words, and right. No statement, constant or proof step is wrong. Four sentences need replacing for exactness: three are the author's new ones, one corrects a rendering of my own first report.",R2)
assert "has **17 places**" in R2
truth=("The referee read them at a second look on 28 November 2026 (by its own diff of the text as returned against the changed text, 17 places). Its verdict, in its words: \""+v1+" "+v2+"\" Its four replacements are made (section 9, \"After the referee's second look\"); it has not read them as made.")
rep('The sentence that the referee had not yet read the changes (asked for by the message that told me of the second look)',"**The referee has not yet read them.**",truth,['the head'],"mine, no longer true")
rep('The same sentence in section 9',"**The referee has not yet read these changes.**",truth,['section 9'],"mine, no longer true")
row=q("Confirmed (15/512 at 9, 1/128 at 27, 1/512 at 15; 19/512 at the powers of 3 alone).",R1)
assert "| Example x_10 ≥ 5/128 | "+row+" |" in R1
rep('The row of the referee\'s table of verdicts that the head left out (asked for by the same message)',
    "reproduced.\"; of the errors in the brief, ",
    "reproduced.\"; the example x_10 ≥ 5/128, \""+row+"\"; of the errors in the brief, ",['the head'],"an omission of mine in the head")
S=["","**After the referee's second look (28 November 2026, "+now+" UTC by `date`).** The second look is `../report-referee-w3-2.md`; it read this text as it stood with the sha256 beginning `50a04dda51b76156` (the author of the brief keeps that text as `result.as-at-second-look.md`). Its verdict, in its words: \""+v1+" "+v2+"\" By its report its own diff of the text as returned against that text has 17 places. It gives four replacements (three of sentences of mine, one of a rendering of its own first report); all four are made word for word by `second_look.py`, which takes the old and the new words from the report itself and stops if an old string is not found in the place named (once each; twice for replacement 4, in §5 and in entry 16 of this section, which the report says should follow it). Besides them, as the message that told me of the second look asked, the sentence that the referee had not yet read the changes is replaced in its two places by what is now true, and the one row of its table of verdicts that the head had left out is added. Nothing else is changed. With replacement 1 made, entry 10 of this section gives the caption as it stood before this replacement. **The referee has not read these replacements as made.**",""]
for label,parts,old,new,whose in LOG:
    S.append("- **%s** (%s). *Place:* %s. *Old:* \"%s\" *New:* \"%s\""%(label,whose,' and '.join(parts),old,new))
out=txt.rstrip('\n')+'\n'+'\n'.join(S)+'\n'
open(W+'result.md','w',encoding='utf-8').write(out)
print('replacements made:',len(LOG),' time stamp',now,' bytes',len(out.encode()),' sha256',hashlib.sha256(out.encode()).hexdigest())
