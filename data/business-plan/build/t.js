const fs=require('fs');eval(fs.readFileSync('dec.js','utf8')+';globalThis.pp=planPdf');
let s=fs.readFileSync('enc.txt','utf8').split('\n%');s[10]='D\n'+s[10];fs.writeFileSync('src.txt',s.join('\n%'));
const[l,c,b]=JSON.parse(fs.readFileSync('fonts.json','utf8'));
pp(s.join('\n%'),[l,c],b).then(r=>{fs.writeFileSync('new.pdf',r.pdf);console.log(r.pdf.length,r.links.length,r.pages)})
