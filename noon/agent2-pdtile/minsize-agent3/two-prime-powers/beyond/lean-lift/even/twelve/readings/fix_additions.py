"""Round 31: four corrections of mine to the additions that apply_additions.py wrote (before the second look): how the
step is told, whose the picture's earlier sixteen was, what I had sealed, and the counts of signings without commas."""
import io
def rep(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
p = 'section-31.draft.md'; s = io.open(p, encoding='utf-8').read()
s = rep(s, "The step that leads from the worst eight elements to the worst twelve, and from the worst ten to T12's fourteen, is: spread the multiset three times as wide and add two pairs. From the worst twelve it gives",
        "The worst twelve on Z_45 are a worst eight spread three times as wide and shifted by 2 ({1, 1, 8, 8, 9, 9, 12, 12} on Z_15, with 78 bad signings of 256), with two pairs added; T12's fourteen come from the worst ten in the same way, up to a unit multiple. The same step from the worst twelve gives")
s = rep(s, "The picture had 7551/32768 = 15102/65536, a marking that the reader of the picture page had made.",
        "The picture had 7551/32768 = 15102/65536: fourteen elements of a search recorded in section 17 with two more put on one of their hours by the reader of the picture page.")
s = rep(s, "the sixteen I had at 0.6, the eighteen at 0.45, the twenty at 0.35, the rest at 0.3 or less.",
        "the sixteen I had at 0.6, \"no placement beats 4038\" at 0.75, the eighteen at 0.45, the twenty at 0.35, the climb and the three trials of more elements on one hour at 0.3 or less.")
for a, b in (("with 15,174 bad signings of 65536", "with 15174 bad signings of 65536"), ("57,440 against 57,554 of 262144", "57440 against 57554 of 262144"),
             ("218,412 against 218,838 of 1048576", "218412 against 218838 of 1048576"), ("from the fourteen, 15,166 for sixteen", "from the fourteen, 15166 for sixteen")):
    s = rep(s, a, b)
io.open(p, 'w', encoding='utf-8').write(s)
print('fixed')
