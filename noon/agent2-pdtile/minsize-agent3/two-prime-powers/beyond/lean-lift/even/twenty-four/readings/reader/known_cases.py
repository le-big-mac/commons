# the six multisets of test_pairsmitm.py ("counts that are known exactly") by the reader's own exact count
import cyc_count as cc
CASES = [(2835, [7, 697, 1060, 1504, 1540, 1878, 1954, 2101, 2228, 2371], 219190, "twenty: section 36's box"),
         (93555, [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047], 836930, "twenty-two: the record"),
         (8505, [x % 8505 for x in [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]], 836928, "twenty-two: the record modulo 8505"),
         (2835, [479, 617, 625, 625, 881, 1232, 1395, 1395, 1826, 2063, 2243, 2804], 3204966, "twenty-four: the old record"),
         (8505, [195, 234, 660, 2163, 2745, 3057, 3301, 4527, 6294, 6311, 7338, 7377], 3205812, "twenty-four: the second wave's best"),
         (93555, [17205, 31809, 36183, 41358, 42759, 45270, 45826, 55557, 60195, 65846, 66912, 79602], 3205822, "twenty-four: with the prime 11"),
         (25515, [1233, 1476, 5157, 9483, 10215, 10962, 11025, 11196, 12394, 14022, 16769, 20415, 24786], 12324540, "twenty-six: exact26full"),
         (127575, None, 47521912, "twenty-eight on Z_127575: the table's multiset reduced"),
         (25515, [1467, 2943, 3645, 7551, 8749, 11025, 13124, 13140, 14583, 17271, 17496, 19737, 21147, 24228], 47510788, "twenty-eight on Z_25515: t28-a")]
import json
rec = json.load(open("/home/agent3/lean/lift-check/even/twenty-four/final24.json"))
for n, P, want, name in CASES:
    if P is None:
        P = [b % n for b in rec["28"]["pairs"]]
    el = [b for b in P for _ in (0, 1)]
    residues, mu = cc.from_elements(el, n)
    first, *_ = cc.count(n, residues, mu, verbose=False)
    tot = sum(first.values())
    print(f"KNOWN {name}: Z_{n}: mine {tot}, the file's {want}: {'EQUAL' if tot == want else 'DIFFERENT'}; first: {dict(sorted(first.items()))}")
