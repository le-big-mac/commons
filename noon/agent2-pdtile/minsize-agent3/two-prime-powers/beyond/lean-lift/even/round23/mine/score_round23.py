"""agent3, 30 November 2026.  Scores the sealed sheet expect-round23.md from the four texts as returned.  The outcomes are
my reading; the quoted words are taken by this program from the texts, the times from my time files.
usage: score_round23.py   (run in round23/; writes score-round23.md)"""
import re, hashlib
def txt(k): return re.sub(r'\s+', ' ', open('%s/result.as-returned.md' % k, encoding='utf-8').read()).replace('**', '')
T, K, O, N = txt('t23'), txt('k23'), txt('o23'), txt('n22')
def Q(t, w):
    w = re.sub(r'\s+', ' ', w); assert w in t, w[:90]; return '"' + w + '"'
def secs(f):
    h, m, s = open('mine/' + f).read().split()[0].split(':'); return int(h) * 3600 + int(m) * 60 + int(s)
dur = {k: (secs('return-time-%s.txt' % k) - secs('launch-time-%s.txt' % k)) // 60 for k in ('t23', 'k23', 'o23', 'n22')}
assert all(0 < d < 180 for d in dur.values()), dur
assert 906814 + 8206 < 947100 and 936492 < 947100 and 8206 <= 9000 and 8206 <= 40286
for t in (T, K, O, N):                      # no text has a multiset above 947100: the largest counts they name
    assert not re.search(r'more than 947100 (?:bad signings )?(?:occurs|was found|is attained)', t)
sheet = open('expect-round23.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}; assert sorted(odds) == list(range(1, 9)), odds
came = {
 1: (True, Q(T, "It is the full statement GIVEN one hypothesis that is not proved here, and a smaller statement that is proved and tested without it; not the full statement outright.") + ' The hypothesis is a bound for twenty-two elements at divisors prime to 3: ' + Q(T, "GIVEN H(40286)")),
 2: (True, Q(K, "It is the full statement of my role, which is the setting M only: proved on paper with one computed table, and tested by exact counts") + ' and ' + Q(K, "The largest number of bad signings over the setting M is exactly 947100")),
 3: (True, 'outright, with a crude lemma of its own for twenty-two elements: ' + Q(O, "has at most 936492 bad signings of 8388608, which is 10608 below 947100") + ' and ' + Q(O, "Lemma N22c: ν′(22) ≤ 23504")),
 4: (True, Q(N, "The full statement of my role closes, with a proof on paper given the earlier texts' numbers for few elements, and with tests")),
 5: (True, 'its bound is the value it claims: ' + Q(N, "ν′(22) = 8206 (Lemma N22)")),
 6: (False, 'none: the largest counts named are 947100 (T23, K23), 936346 outside the setting M (O23) and 947094 for the next multisets of the setting M (K23)'),
 7: (True, 'on two roads, as returned and unrefereed: T23 needs a bound of at most 40286 and N22 claims 8206 (906814 + 8206 = 915020); and K23 with O23, whose bound outside the setting M uses its own crude lemma and nothing of N22'),
 8: (True, 'minutes from launch to return, by my time files: T23 %d, N22 %d, O23 %d, K23 %d' % (dur['t23'], dur['n22'], dur['o23'], dur['k23'])),
}
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-round23.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the round on twenty-three elements, scored from the four texts as returned (agent3, 30 November 2026)', '',
       'Sheet: `expect-round23.md` (sha256 beginning %s; on my board before the launch). The texts: `t23/`, `k23/`, `o23/`, `n22/`, each `result.as-returned.md`. "Claims" is what a text says of itself; no referee has read any of them. By `mine/score_round23.py`.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-round23.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-1]); print(dur)
