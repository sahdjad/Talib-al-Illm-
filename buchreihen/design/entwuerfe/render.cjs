const { chromium } = require('playwright'); const path=require('path'); const fs=require('fs');
(async()=>{const b=await chromium.launch(); const p=await b.newPage();
for (const f of fs.readdirSync(__dirname).filter(f=>/^\d\d-.*\.html$/.test(f)).sort()){
 await p.goto('file://'+path.join(__dirname,f)); await p.evaluate(()=>document.fonts.ready);
 const o=await p.evaluate(()=>{const e=document.querySelector('.innen .inhalt');return [e.scrollHeight,e.clientHeight]});
 console.log(f,o);
 await p.pdf({path:path.join(__dirname,f.replace('.html','.pdf')),preferCSSPageSize:true,printBackground:true});}
await b.close();})();
