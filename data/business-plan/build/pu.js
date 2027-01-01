const fs=require('fs');eval(fs.readFileSync('dec.js','utf8')+';globalThis.pp=planPdf');
let s=fs.readFileSync('enc.txt','utf8').split('\n%');const al=fs.readFileSync('all.txt','utf8').split('\n%%\n'),di=al.findIndex(x=>/\/\w+ Do/.test(x)),dm=/672 0 0 -329 12 (\d+) cm/.exec(al[di]);s[di+1]='D'+(dm[1]-329)+'\n'+s[di+1];fs.writeFileSync('src.txt',s.join('\n%'));
const[l,c,b]=JSON.parse(fs.readFileSync('fonts.json','utf8'));
const A=JSON.parse(fs.readFileSync('ann.json'));
pp(s.join('\n%'),[l,c],b).then(r=>{fs.writeFileSync('new.pdf',r.pdf);
const V=fs.readFileSync('view.js','utf8'),old=JSON.parse(V.match(/const PU=(\[.*?\]);/)[1]);
const PU=r.links.map(([p,x,y,w])=>{const X=(x+60+w/2)*.75,Y=792-(y+68-5)*.75;const m=A.filter(a=>a[0]==p&&a[1][0]-1<=X&&X<=a[1][2]+1&&a[1][1]-1<=Y&&Y<=a[1][3]+1);if(m.length!=1)console.log('MISS',p,x,y,w,m.length);return m[0]&&(/claude\.ai\/artifact\/Tr9/.test(m[0][2])?'#factories':m[0][2].replace('https://',''))});
console.log(r.pdf.length,r.links.length,A.length,r.pages,old.length);let i=0;while(i<PU.length&&old[i]===PU[i])i++;console.log('same until',i,old[i],PU[i]);console.log(PU.slice(i).join('\n'));console.log([...new Set(PU.filter(u=>/claude|^http/.test(u)))]);
fs.writeFileSync('view.js',V.replace(/const PU=\[.*?\];/,()=>'const PU='+JSON.stringify(PU)+';'))})
