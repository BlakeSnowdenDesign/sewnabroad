import json,base64
from fontTools.ttLib import TTFont
import zopfli.zlib as Z
F=json.load(open('F.json'))
out=b'';lens=[];chars=[]
t=TTFont('j.ttf')
for k in('cvt ','fpgm','prep'):
  if k in t:del t[k]
for g in t['glyf'].glyphs.values():
  g.expand(t['glyf']);
  if hasattr(g,'program') and not g.isComposite():
    from fontTools.ttLib.tables.ttProgram import Program
    g.program=Program();g.program.fromBytecode(b'')
t.save('j2.ttf')
for f in 'aegj':
  b=open('j2.ttf' if f=='j' else f+'.ttf','rb').read();out+=b;lens.append(len(b))
  U={int(k):v for k,v in F[f][0].items()};W=F[f][1]
  T=TTFont('j2.ttf' if f=='j' else f+'.ttf');u=T['head'].unitsPerEm;hm=T['hmtx'].metrics;go=T.getGlyphOrder()
  bad=[(i,W[str(i)] ,hm[go[i]][0]*1000/u) for i in U if abs(W[str(i)]-hm[go[i]][0]*1000/u)>1]
  print(f,T['maxp'].numGlyphs,max(U),sorted(set(range(1,max(U)+1))-set(U)),bad[:3],u)
  chars.append(''.join(U.get(i,'\uffff') for i in range(1,max(U)+1)))
c=Z.compress(out,numiterations=100);b=base64.b64encode(c).decode()
print(len(out),len(c),len(b),lens);print(chars)
json.dump([lens,chars,b],open('fonts.json','w'),ensure_ascii=False)
