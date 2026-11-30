"""Section 34, after the second look of the reader of the numbers (report-reader-numbers-2.md): its three required
replacements and its offered one, word for word.  usage: apply_second_look_numbers.py"""
import io, os
done = []
def rep_in(path, a, b, tag):
    s = io.open(path, encoding='utf-8').read()
    assert s.count(a) == 1, (tag, s.count(a), a[:70])
    io.open(path, 'w', encoding='utf-8').write(s.replace(a, b)); done.append(tag)
D = 'section-34.draft.md'
rep_in(D, "Given also the text's Proposition T2′ and the reader's runs over the multisets with 65524 (316 kinds of its first family and 184 of its second, with lifts of at most 130964 and 131004; runs that nobody has read), it is exactly 131044.",
       "Given also the text's Proposition T2′ with its proof (who has 65524, what the bad signings of those multisets are, and that every other multiset has at most 65522) and the reader's runs over the multisets with 65524 (316 kinds of its first family and 184 of its second, one multiset built and counted from the definition for each kind and none at other levels or with further primes, with lifts of at most 130964 and 131004; runs that nobody has read), it is exactly 131044.",
       'second look, numbers: the limits of "exactly 131044"')
rep_in(D, "(the starts from that multiset ended 24 and 30 below it)", "(the best starts from that multiset, on Z_255255 and on Z_4849845, ended 24 and 30 below it)", 'second look, numbers: the best starts')
rep_in(D, "in 2 starts of 17 and in 3 of 10", "at thirteen in 2 of the 17 starts of the run with 12000 steps a start and in none of the 66 of the run with 3000, at fifteen in 3 starts of 10", 'second look, numbers: the calibration')
rep_in(os.path.expanduser('~/lean/lift-check/even/round19/score-even19.md'), "(`mine/lift19_131044-count.out` is my count of it)", "(`mine/lift19_131044-count.out` is my count of it, carried to Z_9699690)", 'second look, numbers (offered): the score\'s addition')
print(len(done), 'replacements made:'); [print('  ', d) for d in done]
