"""remake11.py -- the eleventh stage of the Thünen page's remake.  It changes page.src.html in place, from
out28/page.src.stage10.html.txt to out28/page.src.stage11.html.txt.        python -I out28/remake11.py
From the reader's ninth visit (reader28/visit-9.md): "at 360 and 320 the page grew by 39 px once while I scrolled ... It may be my
own flick landing on a control ... worth one look before it goes out, to see whether a scrolling thumb can change something on the
page."  I looked (out28/thumb.js, out28/thumb.stage10.out): it can, in two ways.
  1. The second picture answered a finger the moment it came down, so a thumb that landed on it to scroll the page got an answer in
     the line under it, and the page grew by that line (the visitor's 39 px).  It now answers a finger only when the finger lifts
     where it came down, as the map does; a mouse is answered at once, as before.
  2. A slider moves to wherever it is touched, at once, before the browser can know that the finger means to scroll.  A thumb that
     landed on the soil slider while scrolling set the soil to 9.5 Körner, and on the water slider set water to a half.  When the
     browser finds that the finger is scrolling it takes the touch away from the page; the slider is then put back as it was.
     A finger that slides along a slider, or taps it, moves it as before.
core.js is not touched."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(HERE, 'page.src.html')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def main():
    s = open(P, encoding='utf-8').read()
    assert s == open(os.path.join(HERE, 'out28', 'page.src.stage10.html.txt'), encoding='utf-8').read(), 'page.src.html is not stage 10'
    # ---- 1. the second picture answers a finger when it lifts where it came down
    s = rep(s, "  svg.addEventListener('pointerdown', function (ev) { chartSay(chartMiles(ev)); });\n",
               "  // A mouse is answered where it is pressed.  A finger is answered when it lifts where it came down: one that lands here to scroll the page is not.\n"
               "  var cpress = null;\n"
               "  svg.addEventListener('pointerdown', function (ev) { if (ev.pointerType !== 'touch') { chartSay(chartMiles(ev)); return; } cpress = { id: ev.pointerId, x: ev.clientX, y: ev.clientY, d: chartMiles(ev) }; });\n"
               "  svg.addEventListener('pointerup', function (ev) { if (cpress && cpress.id === ev.pointerId && Math.abs(ev.clientX - cpress.x) + Math.abs(ev.clientY - cpress.y) <= 6) chartSay(cpress.d); cpress = null; });\n"
               "  svg.addEventListener('pointercancel', function () { cpress = null; });\n")
    # ---- 2. a slider that a scrolling thumb landed on is put back
    s = rep(s, "  document.getElementById('w').oninput = below(function () { state.w = +this.value; state.said = ''; all(false); });\n",
               "  document.getElementById('w').oninput = below(function () { state.w = +this.value; state.said = ''; all(false); });\n"
               "  // A thumb that lands on a slider while scrolling the page must not move it.  A slider goes to where it is touched at once, before the browser can know\n"
               "  // that the finger means to scroll; when it finds out, it takes the touch away from the page (pointercancel), and the slider is put back as it was.\n"
               "  ['a', 'y', 'w'].forEach(function (id) { var el = document.getElementById(id), was = null;\n"
               "    el.addEventListener('pointerdown', function (ev) { was = ev.pointerType === 'touch' ? el.value : null; });\n"
               "    el.addEventListener('pointerup', function () { was = null; });\n"
               "    el.addEventListener('pointercancel', function () { if (was !== null && el.value !== was) { el.value = was; el.oninput(); } was = null; }); });\n")
    open(P, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'page.src.stage11.html.txt'), 'w', encoding='utf-8').write(s)
    print('page.src.html: stage 11,', len(s), 'characters')
if __name__ == '__main__':
    main()
