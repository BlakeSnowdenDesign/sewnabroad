import pypdf,re,collections,json
r=pypdf.PdfReader('mini.pdf')
F={}
for p in r.pages:
  for k,f in p['/Resources']['/Font'].items():
    f=f.get_object();k=k[1:]
    if k in F:continue
    cm=f['/ToUnicode'].get_data().decode('latin1');U={}
    for B in re.findall(r'beginbfchar(.*?)endbfchar',cm,re.S):
      for x,y in re.findall(r'<(\w+)>\s*<(\w+)>',B):U[int(x,16)]=bytes.fromhex(y).decode('utf-16-be')
    for B in re.findall(r'beginbfrange(.*?)endbfrange',cm,re.S):
      for x,y,z in re.findall(r'<(\w+)>\s*<(\w+)>\s*<(\w+)>',B):
        for j in range(int(x,16),int(y,16)+1):U[j]=bytes.fromhex(z).decode('utf-16-be')if x==y else chr(int(z,16)+j-int(x,16))
    if '/DescendantFonts' in f:W=f['/DescendantFonts'][0].get_object()['/W'];wd={W[0]+i:float(x) for i,x in enumerate(W[1])}
    else:wd={i:float(x) for i,x in enumerate(f['/Widths'])}
    F[k]=(U,wd);inv=collections.defaultdict(list)
    for a,b in U.items():inv[b].append(a)
    print(k,len(U),len(wd),{a:b for a,b in inv.items() if len(b)>1 or len(a)>1})
json.dump({k:[u,w] for k,(u,w) in F.items()},open('F.json','w'))
all=open('all.txt').read()
K=collections.defaultdict(collections.Counter);off=[];sizes=collections.Counter()
def seg(m):
  t=m[0];f,s,x,y=re.match(r'BT/(\w+) ([\d.]+) Tf 1 0 0 -1 ([-\d.]+) ([-\d.]+) Tm',t).groups()
  s=float(s);x=float(x);y=float(y);sizes[f,s]+=1
  segs=[]
  for q in re.finditer(r'(?:([-\d.]+) ([-\d.]+) Td)?(\[.*?\]TJ|\([^)]*\)\s*Tj|<\w*>\s*Tj)',t,re.S):
    if q[1]:x+=float(q[1]);y+=-float(q[2]) if 0 else float(q[2])
    b=q[3];g=[];prev=None;kn=0;w=0
    if b[0]=='(':g=None
    else:
      for h,n in re.findall(r'<(\w+)>|(-?[\d.]+)',b.replace('TJ','')):
        if n:kn+=float(n);continue
        for i in range(0,len(h),4):
          c=int(h[i:i+4],16)
          if prev is not None:K[f][prev,c]+=0;K.setdefault(f+'v',collections.defaultdict(collections.Counter))if 0 else None;V[f][prev,c][kn]+=1
          w+=(F[f][1][c]-(kn if prev is not None else 0))*s/1000;kn=0;prev=c;g.append(c)
    segs.append((x,y,g,w))
  for a,b in zip(segs,segs[1:]):
    if a[2] and b[2]:off.append(round(b[0]-a[0]-a[3],2)) if a[1]==b[1] else off.append('nl')
  return 'T'
V=collections.defaultdict(lambda:collections.defaultdict(collections.Counter))
nt=re.sub(r'BT.*?ET',seg,all,flags=re.S)
print(sizes);print(collections.Counter(off).most_common(40),len(off))
for f in V:
  bad={k:dict(c) for k,c in V[f].items() if max(c)-min(c)>3}
  print(f,len(V[f]),sum(1 for c in V[f].values() if any(c)),len(bad),list(bad.items())[:12])
CB=re.compile(r'q 0.0431 0.0431 0.0431 RG 1 w 4 M 0 J 0 j 21 ([\d.]+) m.*?\nh\nS\nQ\n',re.S)
nt=CB.sub(lambda m:'C%s\n'%m[1],nt);print(len(nt))
nt=re.sub(r'(?m)^(.*)\nf(?= |$)',r'\1 f',nt)
open('nt.txt','w').write(nt);L=collections.Counter(nt.split('\n'));print(len(L));[print(n,l[:200]) for l,n in L.most_common(45)]
