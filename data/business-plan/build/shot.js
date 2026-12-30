const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const w of[1280,390]){const p=await b.newPage({viewport:{width:w,height:900}});p.on('console',m=>console.log('C',m.text()));p.on('pageerror',e=>console.log('E',e.message));
await p.route('**/pdf.js/3.11.174/**',r=>r.fulfill({path:'/tmp/n/package/build/'+r.request().url().split('/').pop(),contentType:'text/javascript',headers:{'access-control-allow-origin':'*'}}));
await p.goto('file:///tmp/q/page.html');await p.waitForTimeout(1500);
await p.click('.sa-nav a[href="#written"]');await p.waitForTimeout(2500);await p.screenshot({path:`v${w}.png`});
for(let i=0;i<19;i++){await p.evaluate(i=>document.querySelectorAll('.pg')[i].scrollIntoView(),i);await p.waitForTimeout(250)}
console.log(w,await p.evaluate(()=>[document.querySelectorAll('.pg canvas').length,document.documentElement.scrollWidth,[...document.querySelectorAll('.pg a')].map(a=>a.href.slice(0,60)).length,document.querySelector('#plan').scrollHeight]));
await p.evaluate(()=>document.querySelectorAll('.pg')[1].scrollIntoView());await p.screenshot({path:`x${w}.png`});
await p.evaluate(()=>document.querySelectorAll('.pg')[0].scrollIntoView({block:'center'}));await p.screenshot({path:`y${w}.png`});
await p.evaluate(()=>document.querySelectorAll('.pg')[1].querySelectorAll('a')[1].click());await p.waitForTimeout(300);console.log('research shown',await p.evaluate(()=>!document.getElementById('research').hidden))}
await b.close()})()
;(async()=>{const b=await require('playwright').chromium.launch();for(const w of[1280,980,390]){const p=await b.newPage({viewport:{width:w,height:900}});await p.goto('file:///tmp/q/page.html',{waitUntil:'domcontentloaded'});await p.addStyleTag({content:'.sa-r{opacity:1!important;transform:none!important}'});await p.waitForTimeout(800);console.log(w,await p.evaluate(()=>{const n=document.querySelector('.sa-nav');return[n.scrollWidth,n.clientWidth,document.documentElement.scrollWidth]}));await(await p.$('#competition')).screenshot({path:`c${w}.png`})}await b.close()})()
