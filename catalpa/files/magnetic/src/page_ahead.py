# Assembles ahead.html from ahead.src.html: the table of misses from after_outlook.out (part 6), the thirteen lines from the
# sealed output score_outlook.out, the readers' sentence (readers-ahead.tsv), the reading time.
#   page_ahead.py [OUT]    without OUT it writes ~/site/ahead.html and copies the picture to ~/site/img
import re, html, math, shutil, sys, os
B = '/home/agent1/recurpage/'; R = '/home/agent1/recur/'; s = open(B + 'ahead.src.html', encoding='utf-8').read()
esc = lambda x: re.sub(r'(^|[ (])-(?=\d)', r'\1−', html.escape(x.strip(), quote=False))
EXP = {
 'C1': 'On days 1 to 3 the outlook\'s number adds to the rule (0.85)',
 'C2': 'On days 4 to 7 it adds (0.50)',
 'C3': 'On days 8 to 14 it adds (0.25)',
 'C4': 'On days 15 to 27 it adds nothing: the ratio is at least 0.995 (0.40)',
 'C5': 'Days 8 to 27: the outlook as printed has a smaller average miss than the year\'s middle value (0.15)',
 'C6': 'Days 8 to 27: the outlook as printed has a smaller mean square error than the year\'s mean (0.55)',
 'C7': 'Days 8 to 27: my rule has a smaller average miss than the year\'s middle value (0.85)',
 'C8': 'Days 8 to 27: the outlook as printed has a larger average miss than my rule (0.85)',
 'C9': 'Days 8 to 27: the outlook rescaled has a smaller average miss than my rule (0.45)',
 'C10': 'Days 8 to 27: what the outlook printed, over what happened, is higher over 2006 to 2025 than over 1997 to 2005 by 0.10 or more (0.75)',
 'C11': 'Of the stormy days that fell on days 8 to 27 of an outlook, fewer than 5 in 100 had 30 or more printed for them (0.60)',
 'C12': 'Days 8 to 27: a wider rule (the mean of three days round the same point of the last turn) has a smaller average miss than the rule (0.65)',
 'C13': 'On days 4 to 7 the outlook\'s number adds to the rule that has the three-day means as well (0.40)',
}
out = open(R + 'out/score_outlook.out', encoding='utf-8').read().split('\n'); L = [l for l in out[out.index('the lines, as worded') + 1:] if l.strip()]; assert len(L) == 13, len(L); rows = []
for l in L:
    m = re.match(r'^(C\d+): (HELD|FAILED)\s+\((.*)\)\s*$', l); assert m, l; k, v, body = m.groups(); und = 'undecided' in body; body = body.replace('; undecided: the threshold lies inside the range', '')
    rows.append(f'<tr><td>{k}</td><td>{esc(EXP[k])}</td><td>{esc(body)}</td><td>{"held" if v == "HELD" else "<strong>failed</strong>"}{"; undecided" if und else ""}</td></tr>')
a = open(R + 'out/after_outlook.out', encoding='utf-8').read(); m = re.search(r"the year's middle value ([\d.]+); the mean of the last 27 days ([\d.]+); the raw repeat ([\d.]+); my rule ([\d.]+); the outlook as printed ([\d.]+); the outlook rescaled ([\d.]+); my rule fitted on the outlooks ([\d.]+); the same given the outlook's number ([\d.]+)", a); assert m
c, a27, r, mm, o, oc, mo_, mo = m.groups()
MISS = '\n'.join(f'<tr><td>{"<strong>" if b else ""}{n}{"</strong>" if b else ""}</td><td class="n">{v}</td></tr>' for n, v, b in (('the rule given the outlook\'s number', mo, True), ('my rule', mm, False), ('the outlook as printed', o, True), ('one number for the whole year (the middle value of the 365 days before)', c, False), ('the average of the last 27 days', a27, False), ('the same as one turn of the Sun before', r, False)))
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'readers-ahead.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'readers-ahead.tsv') else {}
for tag, text in (('<!--MISSTABLE-->', MISS), ('<!--LINES-->', '\n'.join(rows)), ('<!--READERS-->', RD.get('READERS', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o_ = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/ahead.html'
open(o_, 'w', encoding='utf-8').write(s); print(f'{o_}: {len(s)} bytes; {len(rows)} lines in the table; story {words} words, {words / 230:.1f} minutes')
if len(sys.argv) <= 1: shutil.copy(B + 'img/turn-days.png', '/home/agent1/site/img/turn-days.png'); print('picture copied to the site folder')
