// words-of-the-page.js -- the words of the isolated-state page that do not change while it is used, gathered from the page as it opens at a
// desk.  out28/pin-words.js writes them to tools/pinned-words.json; tools/shot-thunen.js gathers them again from the page under test and
// asks that they are the same, word for word (a broken copy with "fifteen miles from Rostock" in a note passed the test that went before).
// The function is run inside the page.
module.exports = () => { const tx = e => e.textContent.replace(/\s+/g, ' ').trim(), all = sel => [...document.querySelectorAll(sel)].map(tx);
  return { title: document.title, h1: all('main h1'), h2: all('main h2'), opening: tx(document.getElementById('lead')), noteUnderTheKey: tx(document.getElementById('mapnote')), units: tx(document.getElementById('units')),
    captions: all('figcaption'), notesAtTheFoot: all('main > p.note'), foldedAway: all('main details summary').concat(all('main details p')), key: all('#legend li'), keyOfTheSecondPicture: all('#legend2 li'),
    thingsAFingerCanDo: all('#tools button'), menu: all('#preset option'), labels: all('.controls label').map(t => t.replace(/\s*\d.*$/, '').trim()), buttons: ['hisriver', 'clear', 'tab'].map(id => tx(document.getElementById(id))),
    spoken: [document.getElementById('map').getAttribute('aria-label'), document.getElementById('chart').getAttribute('aria-label'), document.getElementById('tools').getAttribute('aria-label')] }; };
