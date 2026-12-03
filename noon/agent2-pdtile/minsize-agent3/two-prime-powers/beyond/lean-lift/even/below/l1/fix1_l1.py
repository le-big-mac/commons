# fix1_l1.py : corrections of wording in result.md after misc_l1.out (each replacement must match exactly once).
s = open("result.md").read()
reps = [
 ("1.253314² = 1.570796… < π/2 (`b_l1.out`, in fractions)", "1.253314² = 1.570795982596 < 1.5707963267 < π/2 (`b_l1.out`, in fractions; `misc_l1.out`)"),
 ("by hand: 2^(−98/3) = 2^(−32)·2^(−2/3) < 2.3284·10^(−10)·0.63 = 1.467·10^(−10); times 200·25.13 gives 7.38·10^(−7); divided by 0.194: 3.8·10^(−6))",
  "by hand: 2^(1−101/3) = 2^(−32)·2^(−2/3) < 2.3284·10^(−10)·0.63 < 1.467·10^(−10); times 200·25.13 (√(201π) = 25.1289) this is below 7.38·10^(−7); divided by 0.194 it is below 3.81·10^(−6))"),
 ("(the integer square root of the numerator times 10^80, plus one)", "(the integer square root at forty decimal places, plus one unit of the last place)"),
 ("Shares: 0.238679307 (25)", "Shares, to the nearest: 0.238679307 (25)"),
 ("0.190318203 (3801, to the nearest), 0.190188500 (10001)", "0.190318203 (3801), 0.190188500 (10001)"),
 ("72 to 96 (Remark F4, Statement 3 with its numbers, Statement 4)", "72 to 96 (Remark F4, Statement 3 with its numbers, Statement 4; of the long lines 95 and 96 the first 1800 characters)"),
 ("line breaks taken out, for 55 stems)", "line breaks taken out, for the 53 stems that the program lists)"),
 ("Found: \"⌈r/2⌉\" in R3 only in its Lemma P (\"j = ⌈r/2⌉ ≥ 2\")", "Found: \"⌈r/2⌉\" in R3 twice, in the proof of its Lemma P and in a later proof (\"j = ⌈r/2⌉ ≥ 2\" both times; `misc_l1.out`)"),
 ("(last twelve digits and the share; at 2001 and 4001 too, `ufar_l1-test.out`)", "(last twelve digits and the share, compared by me in the two outputs; at 2001 and 4001 too, `ufar_l1-test.out`)"),
 ("a factor between 1 and (1/2)/c_r, which grows like √(πr/8) (8.9 at r = 201, 62.7 at 10001)", "a factor between 1 and (1/2)/c_r, which grows like √(πr/8) ((1/2)/c_r = 8.9175 at r = 201, 62.6735 at 10001; `misc_l1.out`)"),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps))
