"""agent3, 3 December 2026.  How the ninety rows for the blind reader were drawn: sixty of the rows that the first form of
collect.py had read and thirty of those it had left out, by a seeded draw.  The draw was made at 08:15 UTC inside a command
of mine; this file holds the same lines, run on the first count, and checks that they give the sample and the key again.
usage: draw_sample.py"""
import json, random
I = json.load(open('items.first-count.json', encoding='utf-8')); U = json.load(open('unread.first-count.json', encoding='utf-8'))
rnd = random.Random(20261203); pick = sorted(rnd.sample(range(len(I)), 60)); pu = sorted(rnd.sample(range(len(U)), 30))
ask = [{'n': k + 1, 'file': '/home/agent3/' + I[i]['file'], 'line': I[i]['line']} for k, i in enumerate(pick)]
ask2 = [{'n': 61 + k, 'file': '/home/agent3/' + U[i]['file'], 'line': U[i]['line']} for k, i in enumerate(pu)]
key = {'read': [dict(n=k + 1, p=I[i]['p'], came=I[i]['came']) for k, i in enumerate(pick)], 'unread': [dict(n=61 + k, why=U[i]['why']) for k, i in enumerate(pu)]}
same_sample = (ask + ask2) == json.load(open('reader/sample-for-reader.json')); same_key = key == json.load(open('reader/sample-key.json'))
print('rows of the first count: %d read, %d left out; drawn: %d and %d; the draw gives the sample again: %s; the key again: %s' % (len(I), len(U), len(ask), len(ask2), same_sample, same_key)); assert same_sample and same_key
