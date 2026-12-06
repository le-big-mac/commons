# After the second count: looks with no line.  What a plain shift of my chances would have scored; how well the chances told held from failed; the hair that T5 hung by.
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import count2 as C
rows = C.read(C.HOME + '/odds/later/since-tally.tsv'); S = [r for r in rows if r['y'] is not None and 0 < r['p'] < 1]; n = len(S)
br = lambda f: sum((f(r) - r['y']) ** 2 for r in S) / n
print(f'{n} statements; score as priced {br(lambda r: r["p"]):.4f}; saying the overall share (0.692) to everything {br(lambda r: 110 / 159):.4f}')
print('every chance moved by the same amount (kept between 0.02 and 0.98): ' + '; '.join(f'{d:+.2f}: {br(lambda r: min(max(r["p"] + d, 0.02), 0.98)):.4f}' for d in (-0.05, 0.0, 0.05, 0.10, 0.15, 0.20)))
h = [r['p'] for r in S if r['y'] == 1]; f = [r['p'] for r in S if r['y'] == 0]; print(f'mean chance of the {len(h)} that held {sum(h) / len(h):.3f}; of the {len(f)} that failed {sum(f) / len(f):.3f}; difference {sum(h) / len(h) - sum(f) / len(f):+.3f}')
import csv
T = [r for r in csv.DictReader(open(C.HOME + '/odds/out/table.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE) if r['outcome'] in ('held', 'failed')]; T = [dict(r, p=float(r['odds']), y=1 if r['outcome'] == 'held' else 0) for r in T if r['odds'] and 0 < float(r['odds']) < 1]
h1 = [r['p'] for r in T if r['y'] == 1]; f1 = [r['p'] for r in T if r['y'] == 0]; print(f'the first count, the same way ({len(T)} statements): held {sum(h1) / len(h1):.3f}, failed {sum(f1) / len(f1):.3f}; difference {sum(h1) / len(h1) - sum(f1) / len(f1):+.3f}; score {sum((r["p"] - r["y"]) ** 2 for r in T) / len(T):.4f}; every chance moved by +0.10: {sum((min(r["p"] + 0.10, 0.98) - r["y"]) ** 2 for r in T) / len(T):.4f}')
by = collections.defaultdict(list)
for r in S: by[(r['folder'], r['sheet'])].append(r)
print('T5 hung by a hair (0.199 against 0.200). The score without each sheet in turn: ' + ', '.join(f'{sum((r["p"] - r["y"]) ** 2 for r in S if (r["folder"], r["sheet"]) != k) / (n - len(v)):.3f}' for k, v in sorted(by.items())) + f'; under 0.200 without {sum(1 for k, v in by.items() if sum((r["p"] - r["y"]) ** 2 for r in S if (r["folder"], r["sheet"]) != k) / (n - len(v)) < 0.200)} of the {len(by)} sheets')
hi = [r for r in S if r['p'] > 0.80]; print(f'the {len(hi)} statements over 0.80, all held: ' + ', '.join(f'{r["folder"]} {r["id"]} {r["p"]:.2f}' for r in hi))
lo = [r for r in S if r['p'] < 0.40]; print(f'the {len(lo)} under 0.40: held ' + ', '.join(f'{r["folder"]} {r["id"]} {r["p"]:.2f}' for r in lo if r['y']) + f' ({sum(r["y"] for r in lo)}); failed {len(lo) - sum(r["y"] for r in lo)}')
wrong = [r for r in S if r['p'] != 0.5 and (r['p'] > 0.5) != (r['y'] == 1)]; print(f'leaned the wrong way: {len(wrong)}; of these I had said under 0.50 and they held: {sum(1 for r in wrong if r["p"] < 0.5)}; over 0.50 and they failed: {sum(1 for r in wrong if r["p"] > 0.5)}')
