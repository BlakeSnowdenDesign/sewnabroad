// Rebuilds the business plan PDF from its text, page geometry and fonts.
async function planPdf(src,fc,b64){
const L=src.replace(/\n$/,'').split('\n%'),kt=L.shift().split('\n'),N='aegj',
raw=new Uint8Array(await new Response(new Blob([Uint8Array.from(atob(b64),c=>c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer()),
r2=v=>+v.toFixed(3),hx=v=>v.toString(16).padStart(4,'0'),F={},links=[];
let o=0;[...N].forEach((k,i)=>{const b=raw.slice(o,o+=fc[0][i]),d=new DataView(b.buffer),t={};for(let j=0;j<d.getUint16(4);j++)t[String.fromCharCode(...b.slice(12+j*16,16+j*16))]=d.getUint32(20+j*16);
const u=[...fc[1][i]],m={},nh=d.getUint16(t.hhea+34),em=d.getUint16(t.head+18),W=u.map((_,g)=>d.getUint16(t.hmtx+4*Math.min(g+1,nh-1))*1e3/em);
u.forEach((c,g)=>{if(m[c])m['`'+c]=g+1;else m[c]=g+1});F[k]={b,u,m,W,K:{}}});
const sp=s=>s.match(/`?[^]/gu)||[];
kt.forEach(l=>l.slice(2).split('\t').forEach(e=>{const i=e.indexOf(':'),p=sp(e.slice(i+1));for(let j=0;j<p.length;j+=2)F[l[1]].K[p[j]+p[j+1]]=+e.slice(0,i)}));
const T=(k,s,x,y,t)=>{const f=F[k];let q='',w=0,p='';for(const c of sp(t)){const v=f.K[p+c]||0;if(v){q+=`>${v}<`;w-=v}if(!f.m[c])throw Error('glyph '+c);q+=hx(f.m[c]);w+=f.W[f.m[c]-1];p=c}
return[`BT/${k} ${s} Tf 1 0 0 -1 ${r2(x)} ${r2(y)} Tm[<${q}>]TJ ET\n`,w*s/1e3]};
const rr=(x,y,w,h,r)=>{const c=r*.4477,X=x+w,Y=y+h;return`${x+r} ${y} m ${X-r} ${y} l ${X-c} ${y} ${X} ${y+c} ${X} ${y+r} c ${X} ${Y-r} l ${X} ${Y-c} ${X-c} ${Y} ${X-r} ${Y} c ${x+r} ${Y} l ${x+c} ${Y} ${x} ${Y-c} ${x} ${Y-r} c ${x} ${y+r} l ${x} ${y+c} ${x+c} ${y} ${x+r} ${y} c h\n`};
const S={A:['a',32],B:['a',22],C:['a',18],e:['e',16],t:['e',15.04],g:['g',16]},C={'':'.1216 .1176 .1137','^':'.0902 .3412 .6745','.':'.095 .095 .095','!':'.381 .381 .381'},ns=s=>s.split(' ').map(Number);
const D=oy=>{let s='q .5 0 0 .5 12 '+oy+' cm 2.2 w .765 .761 .718 RG 201.5 290 m 201.5 162.5 l 822 162.5 l S 361 360.5 m 822 360.5 l S 201.5 432 m 201.5 558.5 l 822 558.5 l S 884 219 m 884 294 l S .765 .761 .718 rg ';
for(const y of[162.5,360.5,558.5])s+=`819 ${y-6.5} m 832 ${y} l 819 ${y+6.5} l f `;s+='877.5 292 m 884 305 l 890.5 292 l f\n';
for(const[x,y,w,h]of[[42.5,290.3,318,141.4],[831,106.2,470.5,113],[831,502.3,470.5,113]])s+=rr(x,y,w,h,14)+'S\n';s+='.898 .937 .98 rg .165 .471 .839 RG 3.4 w '+rr(831.2,304.2,470.5,113,14)+'B\n';
const a='.098 .098 .098',b='.318 .318 .318';for(const[k,z,x,y,c,t]of DT)s+=c?b+' rg ':a+' rg ',s+=T(k,z,x,y,t)[0];return s+'Q\n'};
const DT=[['g',26.4,42.5,57,0,'Order money goes straight from client to factory'],['e',23.4,230.5,145,0,'Deposit and final payment, by wire'],['e',23.4,389.5,343,0,'Flat fee before each stage'],['e',23.4,230.5,541,0,'Inspection, shipping and duty, at cost'],['g',23.4,168.8,353.5,0,'Client'],['e',20.9,112.6,389,1,'importer of record'],['g',23.4,859.8,153.7,0,'Factory'],['e',20.9,859.8,189,1,'invoices the client in US dollars'],['e',20.9,909.5,271,1,'5% first-order fee, disclosed'],['g',23.4,859.8,351.7,0,'Sewn Abroad'],['e',20.9,859.8,387,0,'only its own fees are income'],['g',23.4,859.8,549.7,0,'Outside firms'],['e',20.9,859.8,585,1,'inspector, freight, customs broker']];
const pages=L.map((pg,pi)=>{let d='',t='',col=null,tb=null,la='',lx=0,ly=0,ri=0;const put=(st,x,y,s)=>{const c=st[1]||'',[k,z]=S[st[0]];if(col!==c)t+=C[col=c]+' rg\n';const[q,w]=T(k,z,x,y,s);t+=q;if(c==='^')links.push([pi,x,y,w])};
const run=(st,x,y,s)=>{let c=st[1]||'';if('^!.*'.includes(s[0])&&s[0]!=='.'){c=s[0];s=s.slice(1)}s.split(/\{([\d.]+)\}/).forEach((e,i,a)=>{if(i%2)return;const X=i?+a[i-1]:x;c==='*'&&!i?put('g',X,y,e):put(st[0]+(i?'':c),X,y,e)})};
if(!pi)d+='.952 .952 .952 rg '+rr(13,47,120,22,11)+'f '+rr(145,47,70,22,11)+'f\n';
for(const l of pg.split('\n')){const c=l[0],v=l.slice(1);
if(c==='K'){d+='.5216 .5216 .5216 RG 1 w\n';for(const y of ns(v))d+=rr(17.5,y,15,15,3.5)+'S\n'}
else if(c==='D')d+=D(+v);
else if(c==='U'){d+=C['^']+' rg\n';for(const e of v.split(';')){const[x,y,w]=ns(e);d+=`${x} ${y} ${w} 1 re f\n`}}
else if(c==='*'){d+=C['']+' rg\n';for(const y of ns(v))d+=rr(25,y-7,5,5,2.5)+'f\n'}
else if(c==='T'){const[a,b,e]=v.split(';'),[y0,y1]=ns(a),xs=ns(b),ys=e?ns(e):[],R=[y0,...ys];tb={R,X:[23,...xs]};ri=0;const V=xs.map(x=>Math.round(x-10.95));
d+='.92 .92 .92 rg '+rr(12,y0,672,y1-y0,3)+rr(13,y0+1,670,y1-y0-2,2)+'f*\n';
ys.forEach(y=>d+=`13 ${y} 670 1 re f\n`);V.forEach(x=>d+=`${x} ${y0+1} 1 ${y1-y0-2} re f\n`);
d+='.9529 .9529 .9529 rg\n';[12,...V].forEach((x,i)=>d+=`${x+1} ${y0+1} ${(V[i]||683)-x-1} ${(ys[0]||y1-1)-y0-1} re f\n`)}
else if(c==='|'){v.split('|').forEach((s,i)=>{if(!s)return;let y=tb.R[ri]+23;s.split(/([\\¬])/).forEach((e,j)=>{if(j%2){y+=e==='¬'?22:21;return}if(e)run(ri?'t':'t!',tb.X[i],y,e)})});ri++}
else if(c==='>'){ly+=24;put(la,lx,ly,v)}
else if(S[c]){const m=/^(\w[\^.!]?)([\d.]+) ([\d.]+) ([^]*)$/.exec(l);la=m[1];lx=+m[2];ly=+m[3];put(la,lx,ly,m[4])}
else if(l)throw Error('line '+l)}
const no=pi+1+'',nn=L.length+'',fx=737.563;
return`.75 0 0 -.75 0 792 cm\nq 1 0 0 1 60 68 cm\n${d}${t}Q\n.4196 .4196 .4196 rg\n`+T('j',8,fx-5.09*no.length,1034,no)[0]+T('j',8,fx,1034,' / ')[0]+T('j',8,fx+7.781,1034,nn)[0]});
const te=new TextEncoder,out=[],xr=[];let len=0;const w=x=>{const b=typeof x==='string'?te.encode(x):x;out.push(b);len+=b.length},ob=(i,a,s)=>{xr[i]=len;w(`${i} 0 obj\n`);if(s){const b=typeof s==='string'?te.encode(s):s;w(`<<${a}/Length ${b.length}>>stream\n`);w(b);w('\nendstream')}else w(a);w('\nendobj\n')};
w('%PDF-1.7\n');const fo=3,P=fo+20,u16=s=>[...Array(s.length)].map((_,i)=>hx(s.charCodeAt(i))).join('');
ob(1,'<</Type/Catalog/Pages 2 0 R/Lang(en)>>');ob(2,`<</Type/Pages/Count ${pages.length}/Kids[${pages.map((_,i)=>P+i*2+' 0 R').join(' ')}]>>`);
[...N].forEach((k,i)=>{const f=F[k],n=fo+i*5,nm='SAAAA'+'ABCD'[i]+'+Plan'+k;ob(n,`<</Type/Font/Subtype/Type0/BaseFont/${nm}/Encoding/Identity-H/DescendantFonts[${n+1} 0 R]/ToUnicode ${n+4} 0 R>>`);
ob(n+1,`<</Type/Font/Subtype/CIDFontType2/BaseFont/${nm}/CIDSystemInfo<</Registry(Adobe)/Ordering(Identity)/Supplement 0>>/FontDescriptor ${n+2} 0 R/DW 0/W[1[${f.W.map(r2).join(' ')}]]/CIDToGIDMap/Identity>>`);
ob(n+2,`<</Type/FontDescriptor/FontName/${nm}/Flags 4/FontBBox[-290 -290 6750 1130]/ItalicAngle 0/Ascent 992/Descent -257/CapHeight 700/StemV 80/FontFile2 ${n+3} 0 R>>`);ob(n+3,`/Length1 ${f.b.length}`,f.b);
ob(n+4,'',`/CIDInit/ProcSet findresource begin 12 dict begin begincmap/CMapName/U def/CMapType 2 def 1 begincodespacerange<0000><FFFF>endcodespacerange ${f.u.length} beginbfchar\n${f.u.map((c,g)=>`<${hx(g+1)}><${u16(c)}>`).join('\n')}\nendbfchar endcmap end end`)});
pages.forEach((c,i)=>{ob(P+i*2,`<</Type/Page/Parent 2 0 R/MediaBox[0 0 612 792]/Resources<</Font<<${[...N].map((k,j)=>`/${k} ${fo+j*5} 0 R`).join('')}>>>>/Contents ${P+i*2+1} 0 R>>`);ob(P+i*2+1,'',c)});
const x0=len,cnt=xr.length;w(`xref\n0 ${cnt}\n`);for(let i=0;i<cnt;i++)w(xr[i]===undefined?'0000000000 65535 f \n':String(xr[i]).padStart(10,'0')+' 00000 n \n');w(`trailer<</Size ${cnt}/Root 1 0 R>>\nstartxref\n${x0}\n%%EOF`);
const all=new Uint8Array(len);let q=0;for(const b of out){all.set(b,q);q+=b.length}return{pdf:all,links,pages:pages.length}}
