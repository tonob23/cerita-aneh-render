import { chromium } from 'playwright-core';
import fs from 'node:fs';
fs.mkdirSync('frames25d',{recursive:true});
const browser=await chromium.launch({args:['--use-gl=swiftshader','--no-sandbox']});
const page=await browser.newPage({viewport:{width:1080,height:1920}});
page.on('console',m=>console.log('PAGE',m.type(),m.text()));
page.on('pageerror',e=>console.log('PAGEERROR',e.message));
await page.goto('file://'+process.cwd()+'/tons25d/scene.html');
await page.waitForFunction(()=>window.ready===true && window.posesReady===true,null,{timeout:120000});
for(let i=0;i<180;i++){
  await page.evaluate(t=>window.renderAt(t),i/30);
  await page.screenshot({path:`frames25d/f${String(i).padStart(4,'0')}.png`});
  if(i%30===0)console.log('frame',i);
}
await browser.close();console.log('frames selesai 180');
