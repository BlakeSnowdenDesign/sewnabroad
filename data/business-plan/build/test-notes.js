const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const w of[1280,980,390]){const p=await b.newPage({viewport:{width:w,height:900}});p.on('pageerror',e=>console.log('E',e.message));p.on('console',m=>m.type()=='error'&&!/ERR_FAILED/.test(m.text())&&console.log('C',m.text()));
await p.route(u=>u.href.startsWith('http')&&!/pdf\.js/.test(u.href),r=>r.abort());
await p.route('**/pdf.js/3.11.174/**',r=>r.fulfill({path:'/tmp/n/package/build/'+r.request().url().split('/').pop(),contentType:'text/javascript',headers:{'access-control-allow-origin':'*'}}));
await p.route('https://h.test/',r=>r.fulfill({contentType:'text/html',body:`<body style="margin:0"><iframe src="https://e.test/" style="border:0;width:100vw;height:900px;display:block"></iframe><script>let N=[],mode='ok',ins=0;const f=document.querySelector('iframe');const s=()=>f.contentWindow.postMessage({type:'notes',items:N},'*');setTimeout(()=>addEventListener('message',e=>{const m=e.data;if(m.type=='ready')s();if(m.type=='note'){ins++;if(mode=='bad')return f.contentWindow.postMessage({type:'failed'},'*');N.unshift({name:m.name,note:m.note,date:Date.now()});f.contentWindow.postMessage({type:'saved'},'*');s()}}),2500)</script>`}));
await p.route('https://e.test/',r=>r.fulfill({path:'/tmp/q/page.html',contentType:'text/html'}));
await p.goto('https://h.test/');const f=p.frames()[1];await p.waitForTimeout(4500);
console.log(w,'empty:',await f.textContent('#ne'));
await p.screenshot({path:'H'+w+'.png'});await f.click('.b2');await p.waitForTimeout(900);
await f.click('#nb');console.log('blank inserts',await p.evaluate('ins'),await f.textContent('#ns'));
await p.evaluate("mode='bad'");await f.fill('#nt','<img src=x onerror=alert(1)> **hi**\nsecond line '+'x'.repeat(120));await f.click('#nb');await p.waitForTimeout(300);console.log(await f.textContent('#ns'),(await f.inputValue('#nt')).length);
await p.evaluate("mode='ok'");await f.click('#nb');await p.waitForTimeout(300);await f.fill('#nt','I would like to talk about the sampling fee before we show it to a client.');await f.click('#nb');await p.waitForTimeout(300);
console.log(await f.textContent('#ns'),await f.evaluate(()=>[document.querySelectorAll('#nl li').length,document.querySelectorAll('#nl img').length,document.documentElement.scrollWidth,document.querySelectorAll('.pg').length,document.querySelector('.sa-nav').scrollWidth]));
await f.addStyleTag({content:'.sa-nav{position:static!important}'});await(await f.$('#notes')).screenshot({path:`N${w}.png`});await p.close()}await b.close()})()
