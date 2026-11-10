const {chromium} = require('playwright'); const fs = require('fs');
(async () => {
  const out = process.argv[2]; const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1600, height: 1000}});
  const logs = []; p.on('console', m => { if (m.type() === 'error') logs.push(m.text()); });
  await p.goto('http://localhost:9000/', {waitUntil: 'networkidle'}); await p.waitForTimeout(3000);
  await p.click('button:has-text("Video Settings")').catch(() => {});
  await p.waitForTimeout(800);
  const t0 = Date.now(); await p.click('button:has-text("RENDER")');
  for (let i = 0; i < 600; i++) {   // up to 10 min
    await p.waitForTimeout(1000);
    const txt = await p.$$eval('button', bs => bs.map(b => b.innerText.trim()));
    if (i > 3 && txt.includes('RENDER')) break;   // button returns to RENDER when done (ABORT while rendering)
  }
  console.log('render ms', Date.now() - t0); await p.screenshot({path: out + '/after.png'});
  console.log(logs.filter(l => !l.includes('ERR_CERT')).slice(0, 8).join('\n')); await b.close();
})();
