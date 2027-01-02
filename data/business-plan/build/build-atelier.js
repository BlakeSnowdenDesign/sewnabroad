// node build.js : base.html + css.css -> live.html ; media prefix is @M@
const fs=require('fs');let s=fs.readFileSync('base.html','utf8');const css=fs.readFileSync('css.css','utf8');
const sub=(a,b)=>{const n=s.split(a).length-1;if(n!==1)throw Error(n+' '+String(a).slice(0,60));s=s.replace(a,()=>b)};
const rng=(a,z,b)=>{const i=s.indexOf(a),j=s.indexOf(z,i);if(i<0||j<0)throw Error(a);s=s.slice(0,i)+b+s.slice(j)};
rng('<link href="https://fonts.googleapis','<style>','<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@200..800&display=swap" rel="stylesheet">\n');
rng(':root{color-scheme','.wr{display:grid',css);
s=s.replace(/<span class="sa-pill">[^<]*<\/span>/g,'');
rng('<svg class="sa-jacket"','<div class="sa-route">','<img class="shot" src="@M@garment.jpg" width="1672" height="941" alt="Sandstone hooded shell jacket in soft window light">\n');
sub('<div class="sa-hero-t">\n<p class="sa-chips">','\n<p class="sa-chips">');sub('<h1>Sewn Abroad','<div class="sa-hero-t"><h1>Sewn Abroad');
sub('<h1>Sewn Abroad <em>','<h1><img class="logo" src="data:image/webp;base64,'+fs.readFileSync('logo.webp','base64')+'" width="640" height="644" alt="Sewn Abroad"> <em>');
sub('in both languages.</p></section>',`in both languages.</p><img src="@M@sketch.jpg" width="836" height="470" alt="Pencil drawing of the same jacket, front and back, on aged paper"></section>
<section class="film" aria-label="From sketch to garment"><video id="fv" src="@M@film.mp4" poster="@M@sketch.jpg" muted playsinline preload="metadata" aria-label="Silent film: a jacket goes from sketch to pattern, engineering, stitching and finished garment"></video><div class="fb"><button type="button" data-t="0" class="on">Sketch</button><button type="button" data-t="2.5">Pattern</button><button type="button" data-t="4.9">Engineering</button><button type="button" data-t="6.9">Stitch</button><button type="button" data-t="9.4">Garment</button><button type="button" id="fp">Play film</button><p>Illustration made with AI, not our own factory.</p></div></section>`);
sub('<section id="services">','<img class="cut" src="@M@pattern.jpg" width="836" height="470" alt="Cut muslin pattern pieces for the jacket laid out with shears and a pincushion" loading="lazy">\n<section id="services">');
sub('<section class="sa-open sa-r">','<section class="sa-open" style="--im:url(@M@stitch.jpg)">');
sub("if('IntersectionObserver'in window){","const fv=$('fv');if('IntersectionObserver'in window){");
sub("document.querySelectorAll('.sa-r').forEach(e=>io.observe(e))}",`document.querySelectorAll('.sa-r,.sa-h,.sa-route').forEach(e=>io.observe(e));
const nv=[...document.querySelectorAll('.sa-nav a')],ns=new IntersectionObserver(a=>a.forEach(x=>{if(!x.isIntersecting)return;nv.forEach(l=>{const o=l.hash==='#'+x.target.id;l.classList.toggle('on',o);if(o)l.parentNode.scrollTo({left:l.offsetLeft-60})})}),{rootMargin:'-30% 0px -65%'});nv.forEach(l=>{const t=document.querySelector(l.hash);if(t)ns.observe(t)});
let st=0;const fo=new IntersectionObserver(a=>{const on=a[0].isIntersecting;if(!on)fv.pause();else if(!st&&!matchMedia('(prefers-reduced-motion:reduce)').matches){st=1;fv.play().catch(()=>{})}},{threshold:.5});fo.observe(fv)}
const fbs=[...document.querySelectorAll('.fb [data-t]')],fl=()=>{$('fp').textContent=fv.ended?'Play again':fv.paused?'Play film':'Pause film'};
fbs.forEach(b=>b.addEventListener('click',()=>{fv.pause();fv.currentTime=+b.dataset.t+(+b.dataset.t&&.5)}));
$('fp').addEventListener('click',()=>fv.paused?fv.play().catch(()=>{}):fv.pause());
for(const e of['play','pause','ended'])fv.addEventListener(e,fl);
fv.addEventListener('timeupdate',()=>{let k=0;fbs.forEach((b,i)=>{if(fv.currentTime>=+b.dataset.t)k=i});fbs.forEach((b,i)=>b.classList.toggle('on',i===k))})`);
fs.writeFileSync('live.html',s);
