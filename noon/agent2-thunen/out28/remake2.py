"""remake2.py -- the second stage of the Thünen page's remake: its words (reader28/visit-1.md).  It changes page.src.html in place,
from out28/page.src.stage1.html.txt to out28/page.src.stage2.html.txt.        python -I out28/remake2.py
What a visitor said: "1.50 Taler the Scheffel" and "8 Körner" - what?; "his first plate" - whose plate, and what is a plate?;
"Rent: Koppel 115, three fields 123" - what?  After a while I saw it: three fields pays more here, so the land is three-field.
The page does not say so; in the forest ring, "Then why forest?"; on the map "Viehzucht", "Dreifelder" and "Koppel" stand alone.
  1. The opening is three sentences and ends "Tap his map."
  2. The answer to a tap says the ring in English first, how far the place is by carting, what rye is worth there, and which of
     the two ways of growing grain pays more (or that neither pays); in the two rings nearest the town, which the page takes by
     distance alone, it says so.  Where the way goes by water it says "by way of the water", not "the rest by water" (a river
     that stops short of the town leaves some land at its end).
  3. English names on the map and first in the key; the menu speaks of pictures in his book; the units are said once, under
     the sliders.
The arithmetic (core.js) is not touched."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(HERE, 'page.src.html')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def main():
    s = open(P, encoding='utf-8').read()
    assert s == open(os.path.join(HERE, 'out28', 'page.src.stage1.html.txt'), encoding='utf-8').read(), 'page.src.html is not stage 1'
    # 1. the opening
    s = rep(s, "One great town in the middle of a level plain, and nothing but carts to bring it its bread. What is grown where? J. H. von Thünen worked it out in a book of 1826, and this is his map: gardens nearest the town, then a ring of forest, then grain, then cattle.</p>",
               "One great town in the middle of a level plain, and nothing but carts to bring it its bread. In 1826 J. H. von Thünen worked out what would be grown where. Tap his map.</p>")
    # 2. the answer to a tap
    i = s.index("  function words(p, el) {"); j = s.index("  function tell() {", i)
    s = s[:i] + r"""  function taler(v) { return (v < 0 ? '−' : '') + Math.abs(Math.round(v)).toLocaleString('en'); }
  function words(p, el) {
    function add(tag, text) { var n = document.createElement(tag); n.textContent = text; el.appendChild(n); return n; }
    var own = p.yield !== state.y, soil = p.yield.toFixed(1).replace('.0', '') + ' Körner';
    el.textContent = '';
    add('b', p.ring <= 6 ? 'Ring ' + p.ring + ': ' + PLAIN[p.ring - 1] : 'Beyond the rings: wilderness'); add('span', p.ring <= 6 ? ' (' + T.NAMES[p.ring - 1] + '). ' : '. ');
    add('b', p.eq.toFixed(1) + ' miles'); add('span', ' of carting from the town' + (p.water ? ' by way of the water (' + p.land.toFixed(1) + ' by land to reach it); ' + p.crow.toFixed(1) + ' as the crow flies. ' : '. '));
    if (p.ring <= 2) { add('span', (p.ring === 1 ? 'Dung is bought from the town.' : 'Firewood is too heavy to cart far.') + (own ? ' The soil here (' + soil + ') changes nothing: the page takes this ring by distance alone.' : '')); return; }
    add('span', 'Rye is worth '); add('b', p.price > 0 ? p.price.toFixed(2) + ' Taler' : 'nothing'); add('span', (p.price > 0 ? ' a Scheffel here (' + state.a.toFixed(2) + ' in the town)' : ' here') + (own ? ', and the soil is of ' + soil : '') + '. ');
    if (p.ring <= 4) { add('span', 'The careful farming pays more: '); add('b', taler(p.rk)); add('span', ' Taler against ' + taler(p.rd) + '.'); }
    else if (p.ring === 5) { add('span', 'The cheap farming pays more: '); add('b', taler(p.rd)); add('span', ' Taler against ' + taler(p.rk) + '.'); }
    else if (p.ring === 6) add('span', 'Grain pays nothing here (' + taler(p.rk) + ' and ' + taler(p.rd) + ' Taler), and butter can bear the journey.');
    else add('span', 'Grain pays nothing here, and it is further out than the town needs cattle.');
  }
""" + s[j:]
    # 3. names
    s = rep(s, "  var SHORT = ['Freie', 'Forst', 'Fruchtwechsel', 'Koppel', 'Dreifelder', 'Viehzucht'];", "  var SHORT = ['gardens', 'forest', 'crops in turn', 'seven fields', 'three fields', 'cattle'];      /* on the map */\n  var PLAIN = ['gardens and milk', 'forest', 'crops in turn, no fallow', 'grain in seven fields', 'grain in three fields', 'cattle'];")
    s = rep(s, "  var GLOSS = ['gardens and milk, with dung bought from the town', 'firewood and timber', 'crops in turn, no fallow', 'seven fields: three of grain, three of pasture, one fallow', 'three fields, one of them fallow', 'cattle; butter goes to the town'];",
               "  var GLOSS = ['with dung bought from the town', 'firewood and timber', 'no field rests', 'three of grain, three of pasture, one fallow: the careful farming', 'one of them fallow: the cheap farming', 'butter goes to the town'];")
    s = rep(s, "b.textContent = (k + 1) + ' ' + T.NAMES[k]; s.textContent = GLOSS[k];", "b.textContent = (k + 1) + ' ' + PLAIN[k]; s.textContent = ' ' + GLOSS[k] + ' (' + T.NAMES[k] + ')';")
    s = rep(s, '<option value="plain">his first plate: the plain</option><option value="river">his second plate: a river through the town</option>', '<option value="plain">the plain (the first picture in his book)</option><option value="river">a river through the town (his second picture)</option>')
    s = rep(s, "This is the second plate of his book.';", "This is the second picture in his book.';")
    s = rep(s, "h = 'A plain with no river: the first plate of his book.';", "h = 'A plain with no river: the first picture in his book.';")
    s = rep(s, '<p class="say" id="mapnote">The map is 120 German miles across; the town is the white dot. Each ring is Thünen\'s, numbered from the town outward.</p>', '<p class="say" id="mapnote">The map is 120 miles across, in the German miles of his book, each several English miles long. The town is the white dot.</p>')
    s = rep(s, "        <button id=\"clear\">Take the rivers away</button>\n        <button id=\"tab\" aria-pressed=\"false\">Show the table</button>\n      </div>\n", "        <button id=\"clear\">Take the rivers away</button>\n        <button id=\"tab\" aria-pressed=\"false\">Show the table</button>\n      </div>\n      <p class=\"say\" id=\"units\">A Taler was the coin of his country; a Scheffel is a measure of grain, about a bushel and a half; Körner are his measure of what a soil yields.</p>\n")
    s = rep(s, "document.getElementById('o-a').textContent = state.a.toFixed(2) + ' Taler the Scheffel';", "document.getElementById('o-a').textContent = state.a.toFixed(2) + ' Taler a Scheffel';")
    s = rep(s, "From that he reckoned what a Scheffel of rye (a bushel and a half) is worth on a farm at any", "From that he reckoned what a Scheffel of rye is worth on a farm at any")
    s = rep(s, "The slider for it does what his third plate does, and supposes it changed.</p>", "The slider for it does what the third picture in his book does, and supposes it changed.</p>")
    s = rep(s, "so the rings run out along it, as on his second plate.", "so the rings run out along it, as in his second picture.")
    s = rep(s, "and the things on his\n  plates that it does not draw, are in the <a href=\"README.md\">notes</a>.</p>", "and the things in his\n  pictures that it does not draw, are in <a href=\"README.md\">the notes that go with this page</a>.</p>")
    open(P, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'page.src.stage2.html.txt'), 'w', encoding='utf-8').write(s)
    print('page.src.html: stage 2,', len(s), 'characters')
if __name__ == '__main__':
    main()
