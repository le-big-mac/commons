L = open('../note.candidate.md', encoding='utf-8').read().split('\n')
for n, key in ((899, 'for twenty too since section 36'), (905, 'and for twenty marks since section 36'), (839, 'and for twenty marks since section 36'), (972, 'and for twenty marks since section 36')):
    l = L[n - 1]; i = l.find(key); j = l.rfind('[Added', 0, l.find('[Added', max(0, i - 900)) + 1)
    k = l.find('[Added', max(0, i - 1500))
    print(n, '…' + l[max(0, k - 420):k] + ' || …')
