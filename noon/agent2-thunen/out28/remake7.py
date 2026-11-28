"""remake7.py -- the seventh stage of the Thünen page's remake.  It changes page.src.html in place, from out28/page.src.stage6.html.txt
to out28/page.src.stage7.html.txt.        python -I out28/remake7.py
From the reader's fifth visit (reader28/visit-5.md) and the referee's check of the mending (referee28/mending-report.md).
(With this stage goes the change to core.js made by out28/core-crossings.py, in how rivers are cut into nodes and joined: the referee
found the miles of carting too high by tenths of a mile on a map of ten crossing rivers.)
  1. The five things a finger can do are held under the finger like the sliders: pressing one with a tapped course unfinished makes
     the course a river, the answer may grow, and the button slipped by two or three lines (the referee).
  2. Sentences the referee would still not sign:
     - "his own picture ends the gardens nine or ten miles down the river, and the page lets them run on" was said of a place four
       miles from the town, where his picture has gardens too: it is said only beyond ten miles as the crow flies;
     - "His pictures give this band ... 2.9 miles wide on his plain" was said of any third ring, one on soil a visitor laid too: it
       says "such a band", and gives the width only on the country's own soil (a visitor asked the same);
     - the second picture's key gave rings 3 and 4 to "the careful farming (seven fields)": ring 3 is the third farming.
  3. A visitor: with rich soil laid on a plain that pays for nothing, "the soil of this country pays for no grain" read oddly beside a
     patch of grain: it says "the country's own soil".
  4. A visitor: the notes at the foot had grown to more than two screens.  The three places where the page goes beyond his book (the
     first two rings on richer soil, the joining for ring 3, the sand) are folded away under a line of their own; "them" is "the
     forest's edge"; a comma after "needs".
The arithmetic of the rings is not touched."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = os.path.join(HERE, 'page.src.html')
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)
def main():
    s = open(P, encoding='utf-8').read()
    assert s == open(os.path.join(HERE, 'out28', 'page.src.stage6.html.txt'), encoding='utf-8').read(), 'page.src.html is not stage 6'
    # ---- 1. the five things a finger can do
    s = rep(s, "function (b) { b.addEventListener('click', function () { setTool(this.getAttribute('data-tool')); }); });", "function (b) { b.addEventListener('click', below(function () { setTool(this.getAttribute('data-tool')); })); });      /* below(): a course made a river by this press may lengthen the answer above */")
    # ---- the kept miles: a stretch is kept in a piece of the picture if either of its ends could be the cheapest there, with its whole length to spare
    # (core.js now joins a stretch that is served from both its ends by the cheaper of two ways, and the allowance must cover either)
    s = rep(s, "v = Math.min(net.sg[k] + Math.hypot(cx - net.sx[k], cy - net.sy[k]), net.sg[k] + net.sr[k] * net.sl[k] + Math.hypot(cx - ex, cy - ey)) - (1 + Math.abs(net.sr[k])) * net.sl[k] / 2; if (v <= lim) keeps[ks++] = k; }",
               "v = Math.min(net.sg[k] + Math.hypot(cx - net.sx[k], cy - net.sy[k]), net.sb[k] + Math.hypot(cx - ex, cy - ey)) - net.sl[k]; if (v <= lim) keeps[ks++] = k; }")
    s = rep(s, "A stretch between two nodes is kept if either end is, with half its length to spare.", "A stretch between two nodes is kept if either end is, with its length to spare.")
    # ---- 2. the gardens down the river; such a band
    s = rep(s, "(far ? (p.ring === 1 ? 'By the river this is as near as the gardens beside the town; his own picture ends the gardens nine or ten miles down the river, and the page lets them run on.' : 'By the river this is as near as the forest beside the town.')",
               "(far ? (p.ring === 1 ? 'By the river this is as near as the gardens beside the town' + (p.crow > 10 ? '; his own picture ends the gardens nine or ten miles down the river, and the page lets them run on.' : '.') : 'By the river this is as near as the forest beside the town.')")
    s = rep(s, "(p.ring === 3 ? ' His pictures give this band to a third farming, with no fallow: 2.9 miles wide on his plain.' : '')", "(p.ring === 3 ? ' His pictures give such a band to a third farming, with no fallow' + (own ? '.' : ': 2.9 miles wide on his plain.') : '')")
    s = rep(s, "[RAMP[3], 'the careful farming (seven fields), where it pays more: rings 3 and 4']", "[RAMP[3], 'the careful farming (seven fields), where it pays more: ring 4, and ring 3, which his pictures give to a third farming']")
    # ---- 3. the country's own soil
    s = rep(s, "'At this price the soil of this country pays for no grain, even beside the town.'", "'At this price the country\\'s own soil pays for no grain, even beside the town.'", 2)
    # ---- 4. the notes at the foot
    i = s.index('  <p class="note">Nearest the town are gardens and milk,'); j = s.index('</main>', i)
    s = s[:i] + """  <p class="note">Nearest the town are gardens and milk, and then, which surprises at first, a ring of forest: firewood is too heavy to cart far.
  These two he does not reckon as he does the grain: he supposes the town's dung to reach 4 miles, and takes 7 miles for the forest by way of example.</p>
  <p class="note">The third ring is for a farming with no fallow. By his own reckoning it has no place on a plain of such soil;
  he marks it all the same, to show where it would come under other suppositions, richer soil above all.</p>
  <p class="note">The price of rye in the town is not his to choose: the town must pay the farthest grower whose grain it still needs,
  at least what it costs him to grow it and cart it. The slider for it does what the third picture in his book does, and supposes it changed.</p>
  <p class="note">Draw a river and a mile by water costs a tenth of a mile by land, so the rings run out along it, as in his second picture.</p>
  <p class="note">Lay sand ten miles from the town and it falls to the cattle; lay rich soil far from the town but near a river and it can rise to the third ring. Those
  are his own two examples (a sandy farm ten miles out, a rich one a hundred miles down a river) of what a real country's map would look like:
  "a most interesting and instructive survey", in which the rings "would not follow one another in order, but be mingled in motley" (my translation).</p>
  <details class="note">
    <summary>Three places where the page goes beyond his book</summary>
    <p>The first two rings. The page keeps his 4 and 7 miles in the same proportion to the ploughed plain when a slider changes it. For a change of price that is his own rule;
    for richer soil his figures put the forest's edge further out than the page does (8.8 miles at 10 Körner, where the page has 7.7).</p>
    <p>The third ring's width. His pictures make it 2.9 miles wide on his plain. For soil of 10 Körner he gives it 9.4 miles, shrinking as rye gets cheaper
    and gone at 0.90 Taler; on soil poorer than about 7⅓ Körner his pictures show none. Between those figures the page draws
    straight lines, and that joining is the page's, not his.</p>
    <p>Sand. The page's sand is simply his soil at 4 Körner, poorer than the sand he names: of sandy soil as such he says in passing that it might yield only 6, and that
    his book does not go into kinds of soil. At 6 Körner the farm ten miles out would keep its grain by the page's sums.</p>
  </details>
  <p class="note">The book's numbers that this page reproduces, the other places where it goes beyond the book, and the things in his
  pictures that it does not draw, are in <a href="README.md">the notes that go with this page</a>.</p>
""" + s[j:]
    s = rep(s, "  p.note { color: #c3c2b7; max-width: 860px; margin: 0 0 12px; } h2 { font-weight: normal; font-size: 20px; margin: 22px 0 8px; }\n",
               "  p.note { color: #c3c2b7; max-width: 860px; margin: 0 0 12px; } h2 { font-weight: normal; font-size: 20px; margin: 22px 0 8px; }\n"
               "  details.note { color: #c3c2b7; max-width: 860px; margin: 0 0 12px; } details.note summary { cursor: pointer; color: #f0efec; padding: 4px 0; } details.note p { margin: 8px 0 0; }\n")
    open(P, 'w', encoding='utf-8').write(s); open(os.path.join(HERE, 'out28', 'page.src.stage7.html.txt'), 'w', encoding='utf-8').write(s)
    print('page.src.html: stage 7,', len(s), 'characters')
if __name__ == '__main__':
    main()
