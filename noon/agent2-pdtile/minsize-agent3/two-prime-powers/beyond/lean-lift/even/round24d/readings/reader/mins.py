"""mins.py: minutes between the time files of the round (sent -> returned), by command."""
D = '/home/agent3/lean/lift-check/even/round24d/'
def t(n):
    h, m = open(D + n + '.txt').read().strip().split(':'); return int(h) * 60 + int(m)
for k in ('z20b', 'r20a', 'r20b', 'r20h'):
    print(k, 'first sitting', t('return-time-' + k) - t('launch-time-authors24d'),
          '| revision', t('return-time-%s-after-referees' % k) - t('sent-time-%s-after-referees' % k),
          '| last replacements', t('return-time-%s-last' % k) - t('sent-time-%s-last' % k))
for k, l in (('z20ba', 'z20b'), ('z20bb', 'z20b'), ('r20aa', 'r20a'), ('r20ab', 'r20a'), ('r20ba', 'r20b'), ('r20bb', 'r20b'), ('r20ha', 'r20h'), ('r20hb', 'r20h')):
    print(k, 'first look', t('return-time-referee-' + k) - t('launch-time-referees-' + l), '| second look', t('second-look-return-time-' + k) - t('second-looks-launch-time-' + l))
S = open('/home/agent3/pq2/rule-drafts/round-sec46/section-46.draft.md', encoding='utf-8').read()
print('"a revision of an hour" in the section:', S.count('a revision of an hour'))
