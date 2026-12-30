import pypdf,re,zlib,io,sys,subprocess
from pypdf.generic import *
from PIL import Image
r=pypdf.PdfReader('plan.pdf');w=pypdf.PdfWriter()
def S(d,**k):
    s=StreamObject();s._data=d
    for a,b in k.items(): s[NameObject('/'+a)]=b
    return s
def lit(b):  # canonical string -> hex w/o leading 00s kept
    return b
TOK=re.compile(rb'\((?:\\.|[^\\()])*\)|\[|\]|-?[\d.]+|[^\s\[\]()]+',re.S)
def clean(d):
    d=re.sub(rb'/\w+\s*(?:<<.*?>>)?\s*(?:BDC|BMC)|\bEMC\b',b' ',d,flags=re.S) if False else d
    return d
def unesc(t):
    t=t[1:-1];o=bytearray();i=0
    while i<len(t):
        c=t[i]
        if c==92:
            n=t[i+1:i+2]
            m=re.match(rb'[0-7]{1,3}',t[i+1:i+4])
            if m:o.append(int(m[0],8)&255);i+=1+len(m[0]);continue
            o+={b'n':b'\n',b'r':b'\r',b't':b'\t',b'b':b'\b',b'f':b'\f'}.get(n,n);i+=2;continue
        o.append(c);i+=1
    return bytes(o)
def mini(d):
    d=re.sub(rb'/\w+\s*<<[^>]*>>\s*BDC|/\w+\s+BMC|(?<=[\s])EMC(?=[\s/]|$)',b'\n',d)
    def tj(m):
        b=m[1];parts=[]
        for t in re.finditer(rb'\((?:\\.|[^\\()]|\((?:\\.|[^\\()])*\))*\)|-?[\d.]+',b,re.S):
            t=t[0]
            if t[:1]==b'(':
                u=unesc(t).hex().encode()
                if parts and parts[-1][0]=='s':parts[-1]=('s',parts[-1][1]+u)
                else:parts.append(('s',u))
            elif abs(float(t))>1.5:parts.append(('n',t))
        return b'['+b''.join(b'<'+v+b'>' if k=='s' else v for k,v in parts)+b']TJ'
    d=re.sub(rb'(?<=[ \n\]mTdJ])\[((?:\((?:\\.|[^\\()]|\((?:\\.|[^\\()])*\))*\)|[-\d.\s])*)\]\s*TJ',tj,d,flags=re.S)
    return re.sub(rb'\s*\n\s*',b'\n',d)
memo={}
def cl(o):
    if isinstance(o,IndirectObject):
        if o.idnum in memo:return memo[o.idnum]
        t=o.get_object()
        if t.get('/Subtype')=='/Image' if isinstance(t,dict) else False:
            im=Image.frombytes('RGB',(t['/Width'],t['/Height']),t.get_data()).quantize(24,dither=0)
            im.convert('RGB').save('dia.png');W,H=im.size
            pal=bytes(im.getpalette()[:72]).ljust(72,b'\0')
            px=im.tobytes()
            n=S(px,Type=NameObject('/XObject'),Subtype=NameObject('/Image'),Width=NumberObject(W),Height=NumberObject(H),BitsPerComponent=NumberObject(8),ColorSpace=ArrayObject([NameObject('/Indexed'),NameObject('/DeviceRGB'),NumberObject(23),ByteStringObject(pal)]))
            return memo.setdefault(o.idnum,w._add_object(n))
        ref=memo[o.idnum]=w._add_object(NullObject())
        n=cl(t);w._replace_object(ref,n);return ref
    if isinstance(o,StreamObject):
        n=S(o.get_data())
        for k,v in o.items():
            if k not in('/Filter','/DecodeParms','/Length'):n[NameObject(k)]=cl(v)
        return n
    if isinstance(o,dict):return DictionaryObject({NameObject(k):cl(v) for k,v in o.items() if k not in('/StructParents','/StructParent','/Parent')})
    if isinstance(o,list):return ArrayObject([cl(x) for x in o])
    return o
links=[]
for i,p in enumerate(r.pages):
    q=w.add_blank_page(612,792)
    q[NameObject('/Resources')]=cl(p['/Resources'])
    q[NameObject('/Contents')]=w._add_object(S(mini(p.get_contents().get_data())))
    for a in p.get('/Annots',[]):
        a=a.get_object();links.append((i,[float(x) for x in a['/Rect']],a['/A']['/URI'] if '/A' in a else str(a.get('/Dest')),a.get('/Contents')))
w.compress_identical_objects=lambda *a,**k:None
b=io.BytesIO();w.write(b);b=b.getvalue();open('mini.pdf','wb').write(b)
c=zlib.compressobj(9,8,-15,9);z=c.compress(b)+c.flush();open('mini.z','wb').write(z)
print(len(b),len(z),len(z)*4//3)
for t in ('/Image','font','content'):pass
for l in links:print(l)
