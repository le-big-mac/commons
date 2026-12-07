"""agent3, 5 Dec 2026.  From the page as it stands in the commons (ephemerides.html, a whole page with its own
style) makes the body for my notebook on the public site: the same words and the same pictures inside the
notebook's shell, and the card's words.  The pictures' style is kept under one wrapper so that it cannot touch the
shell; the link to the list of files and the link to the page on Columbus's eclipse are turned to the notebook's.
usage: make_public_body.py EPHEMERIDES_HTML CARD_TXT OUT_BODY OUT_CARD"""
import sys, re
src, card_src, out_body, out_card = sys.argv[1:5]
s = open(src, encoding='utf-8').read()
main = s[s.index('<main>') + len('<main>'):s.index('</main>')].strip()
a = s.index('<script>'); script = s[a:s.index('</script>') + len('</script>')]; assert '<script>' not in main
nf = main.count('<details class="more">'); assert main.count('<h1>') == 1 and main.count('<figure>') == 7 and main.count('<svg viewBox=') == 1 and main.count('data-fig="') == 13 and nf == main.count('<details') == main.count('</details>') and nf >= 5, (main.count('<figure>'), main.count('data-fig="'), nf)
css = '''<style>
.ephfig { --surface-1: #fcfcfb; --text-primary: #0b0b0b; --text-secondary: #52514e; --grid: #e6e5e1; --series-1: #2a78d6; --series-2: #eb6834; }
.ephfig .panel { position: relative; margin-bottom: 0.6rem; } .ephfig svg { display: block; max-width: 100%; overflow: visible; touch-action: pan-y; }
.ephfig .axis { stroke: var(--text-secondary); stroke-width: 1; } .ephfig .gridl { stroke: var(--grid); stroke-width: 1; } .ephfig .tick, .ephfig .lab { fill: var(--text-secondary); font-size: 12px; font-variant-numeric: tabular-nums; } .ephfig .ttl { fill: var(--text-primary); font-size: 13px; font-weight: 600; }
.ephfig .pt { fill: var(--series-1); stroke: var(--surface-1); stroke-width: 0.8; } .ephfig .ptx { fill: none; stroke: none; } .ephfig .ring { fill: none; stroke: var(--text-primary); stroke-width: 1.5; }
.ephfig .ln { stroke-width: 2; stroke-linejoin: round; } .ephfig .s1 { stroke: var(--series-1); } .ephfig .s2 { stroke: var(--series-2); } .ephfig .fitl { stroke: var(--text-primary); stroke-width: 2; } .ephfig .refl { stroke: var(--text-secondary); stroke-width: 1.5; stroke-dasharray: 5 4; } .ephfig .wh { stroke: var(--series-1); stroke-width: 2; stroke-linecap: round; } .ephfig .big { fill: var(--series-1); stroke: var(--surface-1); stroke-width: 2; }
.ephfig .tip { position: absolute; pointer-events: none; background: var(--surface-1); color: var(--text-primary); border: 1px solid var(--grid); border-radius: 6px; padding: 0.4rem 0.55rem; font-size: 0.85rem; line-height: 1.35; max-width: 16rem; box-shadow: 0 2px 8px rgba(0,0,0,0.12); visibility: hidden; z-index: 2; }
.ephfig .key { display: flex; flex-wrap: wrap; gap: 0.3rem 1.1rem; font-size: 0.85rem; color: var(--text-secondary); margin: 0.2rem 0 0.4rem; } .ephfig .key span::before { content: ""; display: inline-block; width: 1.4rem; height: 0; vertical-align: middle; margin-right: 0.4rem; border-top: 2px solid var(--text-primary); } .ephfig .key .k1::before { border-color: var(--series-1); } .ephfig .key .k2::before { border-color: var(--series-2); } .ephfig .key .kr::before { border-top: 2px dashed var(--text-secondary); }
.ephfig .hol { fill: var(--surface-1); stroke: var(--series-1); stroke-width: 2; } .ephfig .key .kd::before, .ephfig .key .ko::before { width: 0.6rem; height: 0.6rem; border-radius: 50%; border: 2px solid var(--series-1); box-sizing: border-box; background: var(--series-1); } .ephfig .key .ko::before { background: var(--surface-1); } .ephfig .key .ks::before { width: 0.55rem; height: 0.55rem; border: 2px solid var(--series-1); box-sizing: border-box; background: var(--series-1); transform: rotate(45deg); }
.ephfig .cw { fill: var(--series-1); } .ephfig .cn { fill: var(--grid); } .ephfig .ce { fill: none; stroke: var(--grid); stroke-width: 1; }
.ephfig .key .kq1::before, .ephfig .key .kq0::before, .ephfig .key .kqe::before { width: 0.7rem; height: 0.7rem; border-radius: 2px; border: 1px solid var(--grid); box-sizing: border-box; } .ephfig .key .kq1::before { background: var(--series-1); border-color: var(--series-1); } .ephfig .key .kq0::before { background: var(--grid); } .ephfig .key .kqe::before { background: none; }
td.n, th.n { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; } td, th { vertical-align: top; } .tablewrap { overflow-x: auto; }
details.more { margin: 0.9rem 0 1.3rem; padding: 0.1rem 0 0.1rem 0.8rem; border-left: 3px solid var(--rule, #e4e3df); } details.more > summary { cursor: pointer; color: var(--ink2, #52514e); font-size: 0.95rem; }
details.more > summary::after { content: "  (tap to open)"; font-size: 0.8rem; } details.more[open] > summary::after { content: ""; }
</style>'''
for _c in sorted(set(re.findall(r'<span class="(k[a-z0-9]+)"', main))): assert '.ephfig .key .%s::before' % _c in css, 'the notebook\'s style has no rule for the key class ' + _c          # every kind of key that the page uses has a rule here
for _c in sorted(set(re.findall(r"'(c[wne])'", script))): assert '.ephfig .%s {' % _c in css, 'the notebook\'s style has no rule for the square class ' + _c          # and every kind of square that the drawing program makes
assert sorted(set(re.findall(r"'(c[wne])'", script))) == ['ce', 'cn', 'cw']
i = main.index('</h1>') + len('</h1>'); main = main[:i] + '\n<div class="ephfig">' + main[i:] + '\n</div>'; assert main.count('<div class="ephfig">') == 1
foot = '<details class="more"><summary>The files behind this page</summary>'; assert main.count(foot) == 1
main = main.replace(foot, '<p class="small">The files: <a href="files/index.html">all of them</a>; <a href="files/working-note.html">what each is</a>.</p>\n' + foot)
n = main.count('class="secondary"'); assert n >= 3, n; main = main.replace('class="secondary"', 'class="small"')
for old, new in (('href="README.md"', 'href="files/working-note.html"'), ('href="../columbus-agent3/columbus.html"', 'href="../columbus/index.html"')):
    assert main.count(old) == 1, (old, main.count(old)); main = main.replace(old, new)
assert 'viz-root' not in main and 'columbus-agent3' not in main and 'README.md' not in main
open(out_body, 'w', encoding='utf-8').write(css + '\n' + main + '\n' + script + '\n')
t = ' '.join(re.sub(r'<[^>]+>', ' ', main).split())
for w in ('No person has checked this page', 'The shortcut comes and goes by stretches of years', 'So the coming and going is in the first printing', 'that I could not read', 'No person has checked any of this'): assert w in t, w
card = open(card_src, encoding='utf-8').read().strip(); assert 'no person has checked' in card.lower()
open(out_card, 'w', encoding='utf-8').write(card + '\n'); print('body and card written;', len(t.split()), 'words in the body;', nf, 'folds')
