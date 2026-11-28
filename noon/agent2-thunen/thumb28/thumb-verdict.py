"""thumb-verdict.py -- read what thumb-sweep.js found and say whether a release may go.   python -I thumb-verdict.py SWEEP.out ALLOW.txt
A live page fails if a thumb that landed on something and flicked up moved a slider or a menu, or changed the page's words, its length, a button or a picture on a
thing that ALLOW.txt does not list (also with a run going: the sweep's second pass).  Kept earlier copies and unbuilt sources (as-refereed/, first-version/, superseded/, *.src.*, page.src*,
play-v1, *before-*) are not live pages; they are the CONTROL: copies from before the mend of 28 November 2026 are among them, and the sweep
must find at least one slider moved there, or it has lost its teeth.  Where a page did not scroll is printed and not judged."""
import re, sys
out, allow = sys.argv[1], sys.argv[2]
ok = set(tuple(l.split()) for l in open(allow, encoding='utf-8') if l.strip() and not l.startswith('#'))
kept = re.compile(r'/as-refereed/|/first-version/|/superseded/|\.src[.-]|page\.src|play-v1|before-')
page = None; live = things = 0; moved = []; words = []; stuck = []; control = 0; allowed = 0; last = ''
for l in open(out, encoding='utf-8', errors='replace'):
    l = l.rstrip('\n')
    m = re.match(r'^(noon/\S+): (\d+) things tried', l)
    if m:
        page = m.group(1); isk = bool(kept.search(page))
        if not isk: live += 1; things += int(m.group(2))
        continue
    if l.startswith('THUMB SWEEP'): last = l; continue
    if not l.startswith('   ') or page is None: continue
    thing, what = l.strip().split(': ', 1); thing = re.sub(r'^after ".*" was pressed, ', '', thing); thing = re.sub(r' at 0\.\d$', '', thing).replace(' (slider)', ''); rel = page[len('noon/'):]
    if isk:
        control += 'a slider or menu changed' in what; continue
    if 'a slider or menu changed' in what: moved.append(rel + ' ' + thing)
    if 'the words changed' in what or 'px longer' in what or 'a button changed' in what or 'a picture changed' in what:
        if (rel, thing) in ok: allowed += 1
        elif 'a slider or menu changed' not in what: words.append(rel + ' ' + thing)
    if 'did not scroll' in what: stuck.append(rel + ' ' + thing)
bad = bool(moved or words) or control < 1 or not last
print('where a thumb cannot scroll the page (not judged): ' + ('; '.join(stuck) or 'nowhere'))
print('THUMB: %d live pages, %d things a thumb landed on; sliders or menus moved: %d%s; words, length, a button or a picture changed on a thing not listed: %d%s; on the %d listed surfaces: %d; control: %d sliders moved on kept earlier copies'
      % (live, things, len(moved), (' (' + '; '.join(moved) + ')') if moved else '', len(words), (' (' + '; '.join(words) + ')') if words else '', len(ok), allowed, control))
print('FAIL' if bad else 'pass'); sys.exit(1 if bad else 0)
