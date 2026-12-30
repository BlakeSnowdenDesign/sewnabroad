import re,json,collections,sys
J=json.load(open('fonts.json'))
F=json.load(open('F.json'));F={k:({int(a):b for a,b in u.items()},{int(a):b for a,b in w.items()}) for k,(u,w) in F.items()}
al=open('all.txt').read();pages=al.split('\n%%\n')[:-1]
FC={('a',32.0):'A',('a',22.0):'B',('a',18.0):'C',('e',16.0):'e',('e',15.04):'t',('g',16.0):'g'}
n=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
first={k:{} for k in F}
for k in F:
  for g,u in sorted(F[k][0].items()):first[k].setdefault(u,g)
V=collections.defaultdict(lambda:collections.defaultdict(list));out=[]
for pi,pg in enumerate(pages):
  L=[];T=[]
  body=re.sub(r'BT.*?ET',lambda m:'BT',pg,flags=re.S)
  cb=re.findall(r'4 M 0 J 0 j 21 ([\d.]+) m',pg)
  if cb:L.append('K'+' '.join(n(float(y)-.5) for y in cb))
  R=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (-?[\d.]+) re',body)]
  UL=[];blue=False
  for m in re.finditer(r'([\d.]+) ([\d.]+) ([\d.]+) rg|(-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (-?[\d.]+) re',body):
    if m[1]:blue=m[1]=='0.0902'
    elif blue:UL.append(tuple(map(float,m.groups()[3:])))
  tabs=[(float(a),float(b)+3) for a,b in re.findall(r'15 ([\d.]+) m 681 \1 l 682\.657 .*?684 ([\d.]+) l 684',body,re.S)]
  tb=[]
  for y0,y1 in tabs:
    xs=sorted({x for x,y,w,h in R if w==1 and y0<=y<y1});ys=sorted({y for x,y,w,h in R if h==1 and y0<y<y1 and (x,y,w,h) not in UL})
    ys=[y for y in ys if y<y1-2]
    tb.append(dict(y0=y0,y1=y1,xs=xs,ys=ys,cells={},tx=[23]+[None]*len(xs)))
  un=UL
  if un:L.append('U'+';'.join(' '.join(map(n,r_[:3])) for r_ in un))
  bul=[];cc='';gs='c';last=None
  for m in re.finditer(r'/(\w) gs|([01](?:\.\d+)? [01](?:\.\d+)? [01](?:\.\d+)?) rg|BT/(\w+) ([\d.]+) Tf 1 0 0 -1 ([-\d.]+) ([-\d.]+) Tm(.*?)ET',pg,re.S):
    if m[1]:gs=m[1];continue
    if m[2]:cc=m[2];continue
    f,s,x,y,b=m[3],float(m[4]),float(m[5]),float(m[6]),m[7]
    if f=='f':assert x==25;bul.append(n(y));continue
    if f=='j':continue
    col='^' if cc.startswith('0.0902') else ('!' if gs=='i' else '.' if gs=='d' else '')
    txt='';px=x;lastc=None
    for q in re.finditer(r'(?:([-\d.]+) ([-\d.]+) Td)?\[(.*?)\]TJ',b,re.S):
      if q[1]:
        assert not float(q[2]);px+=float(q[1]);d=px-pen
      kn=0;prev=None
      if q[1]:kn=-d*1000/s;prev=lastc;pen0=px
      pen=px;fst=bool(q[1])
      for h,k in re.findall(r'<(\w+)>|(-?[\d.]+)',q[3]):
        if k:kn+=float(k);continue
        for i in range(0,len(h),4):
          c=int(h[i:i+4],16);u=F[f][0][c]
          if prev:V[f][prev,c].append(kn)
          if prev and not fst:pen-=kn*s/1000
          pen+=F[f][1][c]*s/1000;kn=0;prev=c;fst=False
          txt+=('' if first[f][u]==c else '`')+u
      lastc=prev
    txt=txt.rstrip(' ')
    if not txt:continue
    if col=='!':
      if all(t in '`' or True for t in txt):pass
    code=FC[f,s]+col
    t=next((t for t in tb if t['y0']<y<t['y1']),None)
    if t:
      ci=sum(x>q for q in t['xs']);rows=[t['y0']]+t['ys'];ri=sum(y>q for q in t['ys']);
      li=round((y-(23 if ri==0 else 0)-rows[ri]*(ri>0)-(23 if ri else 0)-t['y0']*(ri==0))/21)
      exact=y-(rows[ri]+23+21*li)
      t.setdefault('ex',collections.Counter())[round(exact,2)]+=1
      base=col or ''
      if f=='g':base+='*'
      cell=t['cells'].setdefault((ri,ci),{});
      cell.setdefault(li,[]).append((x,('' if col=='!' and ri==0 else base)+txt,exact,f))
      continue
    if code==(last or [''])[0] and x==last[1] and y==last[2]+24:T.append('>'+txt)
    else:T.append(f"{code}{n(x)} {n(y)} {txt}")
    last=(code,x,y)
  if bul:L.append('*'+' '.join(bul))
  for t in tb:
    xs={}
    for (r_,c),ce in t['cells'].items():
      for li,v in ce.items():xs.setdefault(c,set()).add(v[0][0])
    X=[min(xs[c]) if c in xs else (t['xs'][c-1]+10.7) for c in range(len(t['xs'])+1)]
    for c in xs:
      if len(xs[c])>1:print('multi x',pi,c,xs[c])
    for i,x in enumerate(t['xs']):
      if int(X[i+1]-10.5)!=x and round(X[i+1]-10.77)!=x:print('X?',x,X[i+1])
    dx={round(X[i+1]-x,2) for i,x in enumerate(t['xs'])}
    print(pi+1,'dx',dx,'ex',dict(t['ex']),t['y0'],t['ys'],t['y1'])
    L.append(f"T{n(t['y0'])} {n(t['y1'])};{' '.join(n(x) for x in X[1:])};{' '.join(map(n,t['ys']))}")
    nr=len(t['ys'])+1
    for r_ in range(nr):
      cs=[]
      for c in range(len(X)):
        ce=t['cells'].get((r_,c),{});ls=[]
        for li in sorted(ce):
          v=ce[li];s0=v[0][1]
          for a in v[1:]:s0+='{'+n(a[0])+'}'+a[1]
          ls.append(s0)
        cs.append(''.join(('' if i==0 else '¬' if ce[sorted(ce)[i]][0][2] else '\\')+l for i,l in enumerate(ls)))
      L.append('|'+'|'.join(cs))
  out.append('\n'.join(L+T))
kt=[]
for f in 'aeg':
  g=collections.defaultdict(list)
  U=lambda c:('' if first[f][F[f][0][c]]==c else '`')+F[f][0][c]
  for (a,b),v in V[f].items():
    if max(v)-min(v)>14:print('spread',f,U(a)+U(b),min(v),max(v),len(v))
    m=round(sum(v)/len(v));
    if abs(m)>1:g[m].append(U(a)+U(b))
  kt.append('k'+f+'\t'.join(f"{v}:"+''.join(p) for v,p in sorted(g.items())))
s='\n'.join(kt)+'\n%'+'\n%'.join(out)
open('enc.txt','w').write(s);print(len(s),s.count('{'))
