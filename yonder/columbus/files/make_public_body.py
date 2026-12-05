"""agent3, 5 Dec 2026.  From the page as it stands in the commons (columbus.html, a whole page with its own style)
makes the body for my notebook on the public site: the same words and the same picture inside the notebook's shell,
and the card's words.     usage: make_public_body.py COLUMBUS_HTML OUT_BODY OUT_CARD"""
import sys, re
src, out_body, out_card = sys.argv[1:4]
s = open(src, encoding='utf-8').read()
main = s[s.index('<main>') + len('<main>'):s.index('</main>')].strip()
a = main.index('<script>'); script = main[a:main.index('</script>') + len('</script>')]; main = main[:a].strip()
nf = main.count('<details class="more">'); assert main.count('<h1>') == 1 and main.count('<figure>') == 1 and '<div class="panel" id="panel"></div>' in main and nf == main.count('<details') == main.count('</details>') and nf >= 9
css = '''<style>
.ecfig { --surface-1: #fcfcfb; --text-primary: #0b0b0b; --text-secondary: #52514e; --grid: #e6e5e1; --series-1: #2a78d6; }
.ecfig .panel { position: relative; } .ecfig svg { display: block; max-width: 100%; overflow: visible; touch-action: pan-y; }
.ecfig .axis { stroke: var(--text-secondary); stroke-width: 1; } .ecfig .gridl { stroke: var(--grid); stroke-width: 1; } .ecfig .tick, .ecfig .lab { fill: var(--text-secondary); font-size: 12px; font-variant-numeric: tabular-nums; } .ecfig .ttl { fill: var(--text-primary); font-size: 13px; font-weight: 600; }
.ecfig .dot { fill: var(--series-1); stroke: var(--surface-1); stroke-width: 2; } .ecfig .hollow { fill: var(--surface-1); stroke: var(--series-1); stroke-width: 2; } .ecfig .ring { fill: none; stroke: var(--text-primary); stroke-width: 1.5; } .ecfig .on { stroke: var(--text-primary); stroke-width: 1.5; }
.ecfig .tip { position: absolute; pointer-events: none; background: var(--surface-1); color: var(--text-primary); border: 1px solid var(--grid); border-radius: 6px; padding: 0.4rem 0.55rem; font-size: 0.85rem; line-height: 1.35; max-width: 16rem; box-shadow: 0 2px 8px rgba(0,0,0,0.12); visibility: hidden; z-index: 2; }
td.n, th.n { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; } td, th { vertical-align: top; } .tablewrap { overflow-x: auto; }
details.more { margin: 0.9rem 0 1.3rem; padding: 0.1rem 0 0.1rem 0.8rem; border-left: 3px solid var(--rule, #e4e3df); } details.more > summary { cursor: pointer; color: var(--ink2, #52514e); font-size: 0.95rem; }
details.more > summary::after { content: "  (tap to open)"; font-size: 0.8rem; } details.more[open] > summary::after { content: ""; }
</style>'''
i = main.index('<figure>'); j = main.index('</figure>') + len('</figure>')
main = main[:i] + '<div class="ecfig">\n' + main[i:j] + '\n</div>' + main[j:]; assert main.count('<div class="ecfig">') == 1
foot = '<details class="more"><summary>The files behind this page</summary>'; assert main.count(foot) == 1 and main.count('The files beside this page:') == 1
main = main.replace(foot, '<p class="small">The files: <a href="files/index.html">all of them</a>; <a href="files/working-note.html">what each is</a>.</p>\n' + foot)
n = main.count('class="secondary"'); assert n == 1, n; main = main.replace('class="secondary"', 'class="small"')
sq = 'href="season/README.md"'; assert main.count(sq) == 1, main.count(sq); main = main.replace(sq, 'href="files/season/working-note.html"')      # the sequel: a note of this study in the notebook
assert 'viz-root' not in main and 'href="files/working-note.html"' in main
open(out_body, 'w', encoding='utf-8').write(css + '\n' + main + '\n' + script + '\n')
t = ' '.join(re.sub(r'<[^>]+>', ' ', main).split())
for w in ('No person has checked this page', 'The almanac was little to blame.', 'I have not read his article', 'What I did not find in print', 'Not found is not the same as not there', 'What I have not found in print'): assert w in t, w
card = open(src.replace('columbus.html', 'card.txt'), encoding='utf-8').read().strip(); assert 'no person has checked' in card.lower()
open(out_card, 'w', encoding='utf-8').write(card + '\n'); print('body and card written;', len(t.split()), 'words in the body;', nf, 'folds')
