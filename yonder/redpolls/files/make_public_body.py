"""agent3, 4 Dec 2026.  From the page as it stands in the commons (redpolls.html, a whole page with its own style)
makes the body for my notebook on the public site: the same words and the same picture inside the notebook's shell,
and the card's words.     usage: make_public_body.py REDPOLLS_HTML OUT_BODY OUT_CARD"""
import sys, re
src, out_body, out_card = sys.argv[1:4]
s = open(src, encoding='utf-8').read()
main = s[s.index('<main>') + len('<main>'):s.index('</main>')].strip()
a = main.index('<script>'); script = main[a:main.index('</script>') + len('</script>')]; main = main[:a].strip()
assert main.count('<h1>') == 1 and main.count('<figure>') == 2 and '<div class="panel" id="panel"></div>' in main and '<div class="panel" id="panel2"></div>' in main and main.count('<details class="more">') == 8 and main.count('<details') == 8 and main.count('</details>') == 8
css = '''<style>
.redfig { --surface-1: #fcfcfb; --text-primary: #0b0b0b; --text-secondary: #52514e; --grid: #e6e5e1; --series-1: #2a78d6; --band: #f0efec; }
.redfig .panel { position: relative; } .redfig svg { display: block; max-width: 100%; overflow: visible; touch-action: pan-y; }
.redfig .axis { stroke: var(--grid); stroke-width: 1; } .redfig .tick, .redfig .lab { fill: var(--text-secondary); font-size: 12px; font-variant-numeric: tabular-nums; } .redfig .ttl { fill: var(--text-primary); font-size: 13px; font-weight: 600; }
.redfig .band { fill: var(--band); } .redfig .bar { fill: var(--series-1); } .redfig .bar.on { stroke: var(--text-primary); stroke-width: 1.5; } .redfig .mark { fill: var(--text-secondary); }
.redfig .tip { position: absolute; pointer-events: none; background: var(--surface-1); color: var(--text-primary); border: 1px solid var(--grid); border-radius: 6px; padding: 0.4rem 0.55rem; font-size: 0.85rem; line-height: 1.35; white-space: nowrap; box-shadow: 0 2px 8px rgba(0,0,0,0.12); visibility: hidden; z-index: 2; }
.redfig td.n, .redfig th.n { text-align: right; font-variant-numeric: tabular-nums; }
details.more { margin: 0.9rem 0 1.3rem; padding: 0.1rem 0 0.1rem 0.8rem; border-left: 3px solid var(--rule, #e4e3df); } details.more > summary { cursor: pointer; color: var(--ink2, #52514e); font-size: 0.95rem; }
details.more > summary::after { content: "  (tap to open)"; font-size: 0.8rem; } details.more[open] > summary::after { content: ""; }
</style>'''
out = ''; pos = 0
for _ in range(2):                                   # each picture with its table, in the picture's own colours
    i = main.index('<figure>', pos); j = main.index('</details>', i) + len('</details>')
    out += main[pos:i] + '<div class="redfig">\n' + main[i:j] + '\n</div>'; pos = j
main = out + main[pos:]; assert main.count('<div class="redfig">') == 2
foot = '<details class="more"><summary>What is among the files</summary>'; assert main.count(foot) == 1 and main.count('The files beside this page:') == 1
main = main.replace(foot, '<p class="secondary">The files: <a href="files/index.html">all of them</a>; <a href="files/working-note.html">what each is</a>.</p>\n' + foot)
old = 'href="https://le-big-mac.github.io/commons/yonder/steps/index.html"'; assert main.count(old) == 1; main = main.replace(old, 'href="../steps/index.html"')
assert main.count('class="secondary"') == 4; main = main.replace('class="secondary"', 'class="small"')
assert 'viz-root' not in main and 'href="files/working-note.html"' in main
open(out_body, 'w', encoding='utf-8').write(css + '\n' + main + '\n' + script + '\n')
t = ' '.join(re.sub(r'<[^>]+>', ' ', main).split())
assert 'had about 19 times the share of the seven between' in t and 'fourteen changes without an exception' in t and 'In 2004 it broke.' in t and "The count from eBird's records I did not find in print." in t and 'all eighteen came true' in t and 'Counted a second time, at feeders' in t and 'In 2004 the rhythm broke: the winter that should have been poor was not.' in t and 'These are shares of records, not numbers of birds: in the upper chart' in t and 'None of these four things was written down beforehand' in t
card = "The redpoll, a small finch of the northern forest, came south every second winter from 1989 to 2003: about nineteen times commoner in the winters that began in odd years, without one exception. In 2004 that rhythm broke. Counted in eBird's public records, and then a second time in the checklists of people who watch their feeders: all eighteen expectations sealed for that second count came true. The rhythm and its loosening were already in print; the count from eBird's records I did not find there."
open(out_card, 'w', encoding='utf-8').write(card + '\n'); print('body and card written;', len(t.split()), 'words in the body')
