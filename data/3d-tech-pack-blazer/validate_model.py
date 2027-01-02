#!/usr/bin/env python3
"""Structural source/GLB validation (not a browser or CAD-fit test)."""
import base64,csv,hashlib,json,math,re,struct
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parent
d=json.loads((R/'blazer-scene.json').read_text());m=json.loads((R/'blazer-tech-pack.json').read_text())
ps=d['pieces']; gs=d['groups']; qs=d['measurements']; b=d['bom']
assert len(ps)==len({x['id'] for x in ps})
assert len(gs)==len({x['id'] for x in gs})
assert len(qs)==len({x['id'] for x in qs})
pids={x['id'] for x in gs};qid={x['id'] for x in qs}
assert {g['id'] for g in gs}=={p['group'] for p in ps}
for p in ps:
 v=np.array(p['positions']).reshape(-1,3);n=np.array(p['normals']).reshape(-1,3);uv=np.array(p['uv']).reshape(-1,2);t=np.array(p['indices']).reshape(-1,3)
 assert len(v)==len(n)==len(uv)
 assert np.isfinite(v).all() and np.isfinite(n).all() and np.isfinite(uv).all()
 assert t.min()>=0 and t.max()<len(v)
 assert np.allclose(np.linalg.norm(n,axis=1),1,atol=.001)
 assert p['material'] in d['materials'] and set(p['poms'])<=qid
 assert p['en'] and p['vi'] and p['group'] in pids
for q in qs:assert set(q['values'])=={'S','M','L'} and q['status']=='proposed' and q['group'] in pids and q['en'] and q['vi']
for g in gs:assert set(g['pieces'])=={p['id'] for p in ps if p['group']==g['id']}
for r in b:assert r['status']=='proposed'
raw=(R/'SEWNABROAD-Blazer.glb').read_bytes();magic,version,total=struct.unpack_from('<4sII',raw,0);assert magic==b'glTF' and version==2 and total==len(raw)
jl,jt=struct.unpack_from('<I4s',raw,12);assert jt==b'JSON';g=json.loads(raw[20:20+jl]);bl,bt=struct.unpack_from('<I4s',raw,20+jl);assert bt==b'BIN\0' and bl==g['buffers'][0]['byteLength'] and len(raw)==28+jl+bl
bin=raw[28+jl:];assert len(bin)==bl
assert len(g['nodes'])==len(g['meshes'])==len(ps)
assert {x['name'] for x in g['nodes']}=={p['id'] for p in ps}
for i,p in enumerate(ps):
 n=g['nodes'][i];mesh=g['meshes'][n['mesh']];prim=mesh['primitives'][0]
 for kind,expect in [('POSITION',len(p['positions'])//3),('NORMAL',len(p['normals'])//3),('TEXCOORD_0',len(p['uv'])//2)]:
  ac=g['accessors'][prim['attributes'][kind]];assert ac['count']==expect;v=g['bufferViews'][ac['bufferView']];assert v['byteOffset']%4==0 and v['byteOffset']+v['byteLength']<=bl
 ac=g['accessors'][prim['indices']];assert ac['count']==len(p['indices']);v=g['bufferViews'][ac['bufferView']];assert v['byteOffset']%4==0 and v['byteOffset']+v['byteLength']<=bl
 actual=np.frombuffer(bin,dtype='<u4',count=ac['count'],offset=v['byteOffset']);assert np.array_equal(actual,p['indices'])
 assert n['extras']['status']=='concept_only'
html=(R/'SEWNABROAD-Blazer-Tech-Pack.html').read_text()
embed=re.search(r"const GLB64='([^']+)';",html);assert embed and base64.b64decode(embed.group(1))==raw
data=re.search(r'const scene=(.*?);\nconst GLB64=',html,re.S).group(1);assert json.loads(data)==d
assert 'data:image/jpeg;base64,' in html and '/*__SEWNABROAD_SCENE__*/' not in html
with (R/'blazer-pom.csv').open(encoding='utf-8-sig') as f:assert len(list(csv.DictReader(f)))==len(qs)
with (R/'blazer-bom.csv').open(encoding='utf-8-sig') as f:assert len(list(csv.DictReader(f)))==len(b)
assert len(m['pieces'])==len(ps)
print(json.dumps({'status':'PASS — structural checks only','named_meshes':len(ps),'groups':len(gs),'triangles':sum(len(p['indices'])//3 for p in ps),'vertices':sum(len(p['positions'])//3 for p in ps),'POM_rows':len(qs),'BOM_rows':len(b),'GLB_bytes':len(raw),'GLB_SHA256':hashlib.sha256(raw).hexdigest(),'GLB_matches_HTML_download':True,'live_browser_test':'not performed; environment blocked local browser/launch','CAD_simulation':'not performed'},indent=2))
