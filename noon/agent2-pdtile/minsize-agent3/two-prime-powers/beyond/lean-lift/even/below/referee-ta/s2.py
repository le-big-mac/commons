# Referee ta, T200, second look, run 2: what sa's final text says of the combination text, of J's text and of the tail (line breaks taken out).
import re
t = ' '.join(open('/home/agent3/lean/lift-check/even/below/sa/result.final.md', encoding='utf-8').read().split())
for key in ('combination text', 'Lemma J1', '(F2)'):
    ms = list(re.finditer(re.escape(key), t))
    print('==', key, ':', len(ms), 'places')
    for m in ms[:8]:
        print('   ...', t[max(0, m.start() - 230):m.end() + 200])
new = ' '.join(open('/home/agent3/lean/lift-check/even/below/t200/result.as-at-second-look.md', encoding='utf-8').read().split())
for key in ('√(π/2)', '0.253314', 'fixed point', 'should be expected to change', 'referee ta', 'O5 (R5 number)', 'no value for eighteen', 'nothing of J', 'sa, Theorem B (a): for', "sa's Theorem B gives"):
    ms = list(re.finditer(re.escape(key), new))
    print('== revised text,', key, ':', len(ms), 'places')
    for m in ms[:6]:
        print('   ...', new[max(0, m.start() - 160):m.end() + 160])
