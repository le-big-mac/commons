r"""R20b, after the reports: four last corrections found when reading the text as put together.
usage: revise_e.py"""
import io
def rd(f): return io.open(f, encoding='utf-8').read()
def wr(f, s): io.open(f, 'w', encoding='utf-8').write(s)
def sub(f, old, new):
    s = rd(f); assert s.count(old) == 1, (f, s.count(old), old[:70]); wr(f, s.replace(old, new))
sub('p3.md', 'By row of Statement 9, over both runs (formed by `mkresult.py` from the lines of the multisets with X_W > 31848; "bound" is the row\'s sum, which the program asserts):', 'By row of Statement 9, over both runs (formed by `mkresult.py` from the lines of the multisets with X_W > 31848; "bound" is the row\'s sum, which the program asserts). (This table is as returned: its bounds are those of Statement 9 as it stood then; since the reports the rows on two classes and the row "none of the four" have smaller numbers, which the runs of the last section of this part assert.)')
sub('p3b.md', 'By row (from the lines with X_W > 31848 of these two runs; "bound" is the sum of Statement 9⁺, which the program asserts):', 'By row (from the lines with X_W > 31848 of these two runs; "bound" is the sum of Statement 9⁺, which the program asserts; as returned: since the reports the rows on two classes read 501450, 501322, 501202 and the row of the odd lists 500242):')
sub('p8.md', "I searched the text for 500526: the other places (Statement 13's last sentence, the proof, `tables24b.py`) tell it for a class of 3-split (16,2,2) and stand.", "I searched the text and the programs for 500526: Statement 13's last sentence tells it for a class C of 3-split (16,2,2) and stands; the line that `tables24b.py` prints for it said \"(beta) with it\" and now says for which class.")
sub('tables24b.py', "(beta) with it: %d'", "(beta) for a class of 3-split (16,2,2), with it: %d'")
print('four last corrections made')
