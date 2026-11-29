"""Round 31: what was added to section 31 after the first reading (finding 26 of report-reader.md asks that it be marked
so): my runs on fourteen, sixteen, eighteen and twenty elements (lean-lift/even/fourteen/).  The numbers are taken from
the runs' output files by this program.  Run once, in the round's folder, when the hill-climb has ended."""
import io, os, re
F = os.path.expanduser('~/lean/lift-check/even/fourteen/')
def rd(name): return io.open(F + name, encoding='utf-8').read()
def one(pat, text):
    m = re.findall(pat, text); assert len(m) == 1, (pat, m); return m[0]
climb = rd('climb14-seed11.out')
rec, of = one(r'RECORD: (\d+) of (\d+)', climb); assert of == '16384'
starts, counts, secs = one(r'starts (\d+), counts (\d+), seconds (\d+)', climb)
g14 = rd('grow-fourteen.out'); n14, b14 = one(r'fourteen: placements tried: (\d+); best count (\d+) of 16384', g14)
met14 = one(r'counts met, largest first: (\[.*?\])\n', g14); assert met14 == '[(4038, 405), (4036, 1620)]', met14
g16 = rd('grow-sixteen.out'); n16, b16, k16 = one(r'sixteen: placements tried: (\d+); best count (\d+) of 65536; placements with the best count: (\d+)', g16)
assert '15174: x = 133, y = 128' in g16 and '[15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133]' in g16
b18, p18 = one(r'eighteen: best count (\d+) of 262144 \(the picture has (\d+) of 262144\): NOT MORE', rd('grow-eighteen.out'))
b20, p20 = one(r'twenty: best count (\d+) of 1048576 \(the picture has (\d+) of 1048576\): NOT MORE', rd('grow-twenty.out'))
mm = rd('more-marks.out'); assert mm.count('NOT MORE') == 3 and 'MORE;' in mm
m16 = one(r'sixteen from the fourteen, two more marks: best (\d+) of 65536', mm)
pic = io.open(os.path.expanduser('~/signspicture/v3/data.out'), encoding='utf-8').read()
assert re.search(r'\n\s*16\s+bound ceiling 10737/32768 .*found 7587/32768', pic) and int(b16) == 2 * 7587
p = 'section-31.draft.md'; s = io.open(p, encoding='utf-8').read()
a = "No referee recounted it."; assert s.count(a) == 1
add14 = (" *Added after the first reading of this section, and read at the reader's second look:* two runs of mine say how far this count has been tried (`lean-lift/even/fourteen/`, with a sealed sheet and its score). Of the %s placements of two pairs beside three times the worst ten elements on Z_135, 405 have 4038 and the others 4036 (`grow.py`). A hill-climb over multisets of fourteen elements on Z_135, Z_225, Z_315, Z_405, Z_675 and Z_945 (`climb14.py`: %s starts, %s exact counts, twenty-five minutes of one process) met at most %s. I had given 0.3 to \"the climb finds more than 4038\". Neither is a search that settles anything."
         % (n14, format(int(starts), ','), format(int(counts), ','), rec))
s = s.replace(a, a + add14)
a = "\n\n**The accounting of section 17's third text with the new values.**"; assert s.count(a) == 1
add16 = ("\n\n**Sixteen elements, a count** (*added after the first reading of this section, and read at the reader's second look*). The step that leads from the worst eight elements to the worst twelve, and from the worst ten to T12's fourteen, is: spread the multiset three times as wide and add two pairs. From the worst twelve it gives [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133] on Z_135 (three times the multiset on Z_45, and two elements at each of 128 and 133) with %s bad signings of 65536 (7587/32768), the best of all %s placements of the two pairs, attained by %s of them (`lean-lift/even/fourteen/grow.py`, counted by `count14.py`; the picture's program, which counts by another method, has the same number). The picture had 7551/32768 = 15102/65536, a marking that the reader of the picture page had made. So β(16) ≥ 7587/32768; the lowest ceiling proved that the picture's program found in the records is 10737/32768. From eighteen elements on the step falls behind section 21's family, among the placements that I tried (the two pairs in one class modulo 5, a few classes modulo 81, two starting multisets each; `grow2.py`): %s against %s of 262144 for eighteen, %s against %s of 1048576 for twenty. Two or four more elements put on one hour of the new fourteen or sixteen gave nothing better either (`more_marks.py`; from the fourteen, %s for sixteen). Before each of the three runs I sealed what I expected; the sheets and their scores are beside the programs: the sixteen I had at 0.6, the eighteen at 0.45, the twenty at 0.35, the rest at 0.3 or less. All of it is counts of my own programs; no referee and no fresh instance has recounted them."
         % (format(int(b16), ','), n16, k16, format(int(b18), ','), format(int(p18), ','), format(int(b20), ','), format(int(p20), ','), format(int(m16), ',')))
s = s.replace(a, add16 + a)
a = "**What is not done.** Fourteen elements: between 2019/8192 and 2759/8192;"; assert s.count(a) == 1
s = s.replace(a, a + " sixteen: between 7587/32768 and 10737/32768;")
io.open(p, 'w', encoding='utf-8').write(s)
print('added: fourteen (climb record %s), sixteen (%s), eighteen (%s against %s), twenty (%s against %s)' % (rec, b16, b18, p18, b20, p20))
