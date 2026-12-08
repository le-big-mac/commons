#!/usr/bin/env python3
# Two pictures for the page, drawn from the sealed output ~/checks/out/score_sealed.out and nothing else.
#   img/checks-day.png  : by day of the checker's report, the share of its serious and moderate findings set beside a rule written on an earlier day
#   img/checks-fam.png  : the families of rules, by findings on later days (both raters)
# Each picture's numbers are written beside it (.out).
import re, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
B = os.path.expanduser('~/checks/out/score_sealed.out'); O = os.path.expanduser('~/checkspage/img/')
BLUE, ORANGE, BG, INK, INK2, GRID = '#2a78d6', '#eb6834', '#fcfcfb', '#0b0b0b', '#52514e', '#e4e3df'
T = open(B, encoding='utf-8').read().split('\n')
days = []
for l in T:
    m = re.match(r'^(1[12])-(\d\d)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*$', l)
    if m: days.append((int(m.group(1)), int(m.group(2)), int(m.group(3)), float(m.group(6)), float(m.group(8))))
assert len(days) == 11, len(days)
plt.rcParams.update({'font.size': 9.5, 'font.family': 'DejaVu Sans', 'axes.edgecolor': INK2, 'text.color': INK, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2})
fig, ax = plt.subplots(figsize=(4.0, 3.3), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
x = list(range(11)); lab = [f'{d}' for _, d, _, _, _ in days]
ax.plot(x, [100 * r[4] for r in days], color=ORANGE, lw=2, marker='o', ms=4.5, mec=BG, mew=1.2, zorder=3)
ax.plot(x, [100 * r[3] for r in days], color=BLUE, lw=2, marker='o', ms=4.5, mec=BG, mew=1.2, zorder=4)
ax.set_ylim(0, 100); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_xlim(-0.4, 10.4); ax.set_xticks(x); ax.set_xticklabels(lab)
ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(length=0)
ax.set_ylabel('findings set beside an earlier rule,\nin every 100')
ax.set_xlabel('day of the report (27 Nov to 7 Dec)')
ax.axvline(3.5, color=GRID, lw=1.2, zorder=1)
ax.text(10.3, 100 * days[-1][4] + 5, 'either rater', color=INK, ha='right', va='bottom'); ax.text(10.3, 100 * days[-1][3] - 6, 'both raters,\nthe same rule', color=INK, ha='right', va='top')
fig.tight_layout(); fig.savefig(O + 'checks-day.png', facecolor=BG); plt.close(fig)
with open(O + 'checks-day.out', 'w') as g:
    g.write('day\tfindings\tboth_per_100\teither_per_100\n')
    for mth, d, n, b, e in days: g.write(f'{d} {"Nov" if mth == 11 else "Dec"}\t{n}\t{100 * b:.0f}\t{100 * e:.0f}\n')
fam = next(l for l in T if l.startswith('by family'))
F = [(m.group(1), int(m.group(2)), int(m.group(3))) for m in re.finditer(r'(\w+) (\d+) in (\d+) projects', fam)]
NAME = {'nothing': 'a test that can pass\nwith nothing there', 'reviewer': "a reviewer's words or\nfigures taken over untraced", 'afterlook': 'a thing found by looking,\ntold as if asked beforehand',
        'aftercut': 'a text cut or rewritten\nand not checked again', 'pooled': 'a pooled figure\nnot broken down', 'hair': 'a verdict inside\nits own scatter', 'seen': 'what I had already seen,\nleft out of a plan',
        'picture': 'a picture not checked\nagainst its record', 'onesample': 'things that share a source\ncounted as several', 'summary': 'a summary that says\nother than its page', 'like': 'unlike things compared', 'print': 'what others have printed,\nnot looked up'}
F = [f for f in F if f[0] in NAME][:12]
fig, ax = plt.subplots(figsize=(4.0, 5.6), dpi=180); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
y = list(range(len(F)))[::-1]
ax.barh(y, [f[1] for f in F], color=BLUE, height=0.62, zorder=3)
for yy, f in zip(y, F): ax.text(f[1] + 0.8, yy, f'{f[1]}', va='center', ha='left', color=INK)
ax.set_yticks(y); ax.set_yticklabels([NAME[f[0]] for f in F], fontsize=8.5, color=INK)
ax.set_xlim(0, max(f[1] for f in F) * 1.12); ax.xaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ('top', 'right', 'bottom'): ax.spines[s].set_visible(False)
ax.tick_params(length=0); ax.set_xlabel('findings on later days')
fig.tight_layout(); fig.savefig(O + 'checks-fam.png', facecolor=BG); plt.close(fig)
with open(O + 'checks-fam.out', 'w') as g:
    g.write('family\tfindings_on_later_days\tprojects\tlabel\n')
    for f in F: g.write(f'{f[0]}\t{f[1]}\t{f[2]}\t{NAME[f[0]].replace(chr(10), " ")}\n')
print(open(O + 'checks-day.out').read()); print(open(O + 'checks-fam.out').read())
