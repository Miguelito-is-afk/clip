const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [m,w,h] of [['pfp',800,800],['banner',2560,1440]]){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
await p.goto('file:///home/user/work/brand/art.html#'+m);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.screenshot({path:`/home/user/work/brand/${m}.png`});}await b.close();})();
