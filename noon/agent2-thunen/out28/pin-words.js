// pin-words.js -- write the unchanging words of the page, as built, to tools/pinned-words.json, to be read by eye and then held by the test.
//   cd ~/web && node ~/thunen/out28/pin-words.js ~/thunen/thunen.html ~/thunen/tools/pinned-words.json
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs');
(async () => { const collect = require(path.join(path.dirname(path.resolve(process.argv[3])), 'words-of-the-page.js'));
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1100, height: 1500 } }); await p.goto('file://' + path.resolve(process.argv[2])); await p.waitForTimeout(700);
  const words = await p.evaluate(collect); fs.writeFileSync(process.argv[3], JSON.stringify(words, null, 1) + '\n');
  let n = 0; const count = v => { if (typeof v === 'string') n++; else if (Array.isArray(v)) v.forEach(count); }; Object.values(words).forEach(count);
  console.log(Object.keys(words).length + ' kinds, ' + n + ' pieces of wording written to ' + process.argv[3]); await b.close(); })();
