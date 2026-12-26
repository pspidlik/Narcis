const {chromium}=require('playwright');const [h,o,w,hh]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+hh}});
await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:o});await b.close()})();
