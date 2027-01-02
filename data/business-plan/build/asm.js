function asm(s,src,dec,fc,b,view){const cut=(a,z,r)=>{const i=s.indexOf(a),j=s.indexOf(z,i);if(i<0||j<0)throw Error(a);s=s.slice(0,i)+r+s.slice(j)};
cut('.wr{display:grid','</style></head>','#written{max-width:848px;margin:0 auto;padding:40px 16px 60px}.pg{position:relative;aspect-ratio:612/792;background:#fff;box-shadow:0 1px 3px #0a1d2626,0 14px 34px -18px #0a1d2655;margin:0 0 20px;overflow:hidden}.pg canvas{position:absolute;inset:0;width:100%;height:100%}.pg a{position:absolute;display:block}.pg a:focus-visible{outline:2px solid #1757ab}.tl{position:absolute;inset:0;overflow:hidden;line-height:1;text-align:initial;-webkit-text-size-adjust:none;text-size-adjust:none}.tl span,.tl br{color:transparent;position:absolute;white-space:pre;cursor:text;transform-origin:0 0}.tl ::selection{background:#1757ab44}\n');
cut('#written">','</a>','#written">Full plan');
cut('<section id="written">','<footer>','');
const e='</footer></div>';if(s.split(e).length!==2)throw Error('footer');
s=s.replace(e,()=>'</footer>\n<section id="written" aria-label="Business plan PDF"></section></div>');
return s.replace(/<\/body><\/html>\s*$/,()=>'<script type="text/plain" id="ps">'+src+'</script>\n<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>\n<script>\n'+dec+'\nconst PF='+fc+',PB="'+b+'";\n'+view+'\n</script></body></html>')}
