// lead-lines.js PAGE : how many lines some wordings of the lead take on a phone, and where the hour's slider then ends (budget 612 at 390 wide)
const { chromium } = require('playwright'); const path = require('path');
const C = [
 "The old rhyme is right about three times in five. That is bad news, not good: whatever the weather at seven, eleven is fine (not raining) 85 times in 100. Rain at any other hour stops as soon. Press “any drop” to count the lightest rain too: then the rhyme is wrong more often than right.",
 "The old rhyme is right about three times in five. That is bad news: whatever the weather at seven, eleven is fine (not raining) 85 times in 100. Rain at any other hour stops as soon. With the lightest rain counted too (press “any drop”) it is wrong more often than right.",
 "Right about three times in five. That is bad news: whatever the weather at seven, eleven is fine (not raining) 85 times in 100. And rain at any other hour stops as soon. Count the lightest rain too (press “any drop”) and the rhyme is wrong more often than right.",
 "Right about three times in five; yet whatever the weather at seven, eleven is fine (not raining) 85 times in 100, so rain at seven is bad news. Rain at any other hour stops as soon. Press “any drop”: with the lightest rain counted, the rhyme is wrong more often than right."];
(async () => { const b = await chromium.launch(); const url = 'file://' + path.resolve(process.argv[2]);
  for (const w of [360, 375, 390, 412]) { const c = await b.newContext({ viewport: { width: w, height: 660 } }); const p = await c.newPage(); await p.goto(url); await p.waitForTimeout(150);
    const r = await p.evaluate(C => C.map(t => { const e = document.getElementById('lead'); e.textContent = t; const lh = parseFloat(getComputedStyle(e).lineHeight); return [Math.round(e.getBoundingClientRect().height / lh), Math.round(document.getElementById('hour').getBoundingClientRect().bottom), Math.round(document.getElementById('pic').getBoundingClientRect().bottom)]; }), C);
    console.log('width', w, r.map((x, i) => 'lead ' + i + ': ' + x[0] + ' lines, picture ends ' + x[2] + ', slider ends ' + x[1]).join(' | ')); await c.close(); }
  await b.close(); })();
