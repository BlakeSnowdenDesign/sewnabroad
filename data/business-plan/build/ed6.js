function ed6(s){const cut=(a,z)=>{const i=s.indexOf(a),j=s.indexOf(z,i);if(i<0||j<0||s.indexOf(a,i+1)>=0)throw Error(a);s=s.slice(0,i)+s.slice(j)};
cut('<div class="sa-card sa-r"><h3>The money test</h3>','<div class="sa-card dark sa-r"><h3>What would make this not work</h3>');
const o='<div class="sa-card dark sa-r"><h3>What would make this not work</h3>';if(s.split(o).length!==2)throw Error(o);
return s.replace(o,'<div class="sa-card dark sa-r" style="grid-column:1/-1"><h3>What would make this not work</h3>')}
