import pypdf,re,collections
r=pypdf.PdfReader('mini.pdf')
tot=collections.Counter();n=0
allc=b''
for i,p in enumerate(r.pages):
    d=p.get_contents().get_data();allc+=d+b'\n%%\n'
open('all.txt','wb').write(allc)
nt=re.sub(rb'BT.*?ET',b'T',allc,flags=re.S);print(len(allc),len(nt))
print(allc[:1500].decode('latin1'));print(nt[:200]);
i=nt.find(b'%%');print(nt[-1500:].decode('latin1'));print(nt[2500:5000].decode('latin1'))
for k,f in r.pages[1]['/Resources']['/Font'].items():
    f=f.get_object();print(k,{a:(str(b)[:300]) for a,b in f.items()})
    if '/DescendantFonts' in f:
        g=f['/DescendantFonts'][0].get_object();print({a:str(b)[:200] for a,b in g.items()});ff=g['/FontDescriptor']['/FontFile2'];open(k[1:]+'.ttf','wb').write(ff.get_data());print(len(ff.get_data()),str(g['/FontDescriptor'])[:500])
