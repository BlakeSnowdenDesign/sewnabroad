#!/usr/bin/env python3
"""Offline original geometry preview; does not use or test the browser viewer."""
import json,math
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
ROOT=Path(__file__).resolve().parent
scene=json.loads((ROOT/'blazer-scene.json').read_text())
def unit(v):
 return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-10)
def render(path,expl=0,yaw=.25,pitch=.07,W=1060,H=1060):
 target=np.array([0.,.405,0]);eye=target+np.array([math.sin(yaw)*math.cos(pitch),math.sin(pitch),math.cos(yaw)*math.cos(pitch)])*2.7
 z=unit(eye-target);x=unit(np.cross([0,1,0],z));y=np.cross(z,x)
 aspect=W/H;half=max(.49+.31*expl,(.49+.66*expl)/max(.65,aspect))
 X,Y=np.meshgrid(np.arange(W),np.arange(H));rr=((X-W*.5)/(W*.68))**2+((Y-H*.46)/(H*.70))**2
 base=np.array([250,246,235.]);ed=np.array([230,220,204.])
 bg=np.clip(rr,0,1)[...,None]*ed+(1-np.clip(rr,0,1)[...,None])*base
 # subtle ground shadow
 shadow=np.exp(-(((X-W*.50)/(W*.25))**2+((Y-H*.88)/(H*.045))**2))*0.13
 bg*=1-shadow[...,None]
 canvas=bg.astype(np.float32);depth=np.full((H,W),-np.inf)
 key=unit(np.array([-.65,1,.82]));fill=unit(np.array([.94,.15,-.60]));back=unit(np.array([.1,.65,-1.]))
 for p in scene['pieces']:
  if p['group']=='seam' and not expl:continue
  v=np.array(p['positions']).reshape(-1,3)+np.array(p['explode'])*expl;n=np.array(p['normals']).reshape(-1,3);ix=np.array(p['indices']).reshape(-1,3)
  vp=unit(eye-v);n=np.where((n*vp).sum(1)[:,None]<0,-n,n)
  lam=.54+np.maximum(0,n@key)*.54+np.maximum(0,n@fill)*.18+np.maximum(0,n@back)*.12
  rim=(1-np.clip(np.sum(n*vp,axis=1),0,1))**2.5*.15
  mat=scene['materials'][p['material']];col=np.clip(np.array(mat['color'])[None,:]*lam[:,None]+rim[:,None]*np.array([.18,.15,.11]),0,1)*255;uv=np.array(p['uv']).reshape(-1,2)
  pp=np.column_stack([(v-target)@x/(half*aspect)*W/2+W/2,H/2-(v-target)@y/half*H/2,(v-target)@z])
  for a,b,c in ix:
   p0,p1,p2=pp[[a,b,c]];xmin=max(0,int(np.floor(min(p0[0],p1[0],p2[0]))));xmax=min(W-1,int(np.ceil(max(p0[0],p1[0],p2[0]))));ymin=max(0,int(np.floor(min(p0[1],p1[1],p2[1]))));ymax=min(H-1,int(np.ceil(max(p0[1],p1[1],p2[1]))))
   if xmin>xmax or ymin>ymax:continue
   den=(p1[1]-p2[1])*(p0[0]-p2[0])+(p2[0]-p1[0])*(p0[1]-p2[1])
   if abs(den)<1e-9:continue
   xx=X[ymin:ymax+1,xmin:xmax+1]+.5;yy=Y[ymin:ymax+1,xmin:xmax+1]+.5
   w0=((p1[1]-p2[1])*(xx-p2[0])+(p2[0]-p1[0])*(yy-p2[1]))/den
   w1=((p2[1]-p0[1])*(xx-p2[0])+(p0[0]-p2[0])*(yy-p2[1]))/den;w2=1-w0-w1
   zz=w0*p0[2]+w1*p1[2]+w2*p2[2]; ds=depth[ymin:ymax+1,xmin:xmax+1];mask=(w0>=-1e-5)&(w1>=-1e-5)&(w2>=-1e-5)&(zz>ds)
   if not mask.any():continue
   ds[mask]=zz[mask];block=canvas[ymin:ymax+1,xmin:xmax+1];colors=(w0[mask,None]*col[a]+w1[mask,None]*col[b]+w2[mask,None]*col[c]);
   if mat['texture']:
    tuv=w0[mask,None]*uv[a]+w1[mask,None]*uv[b]+w2[mask,None]*uv[c];weave=(np.sin(tuv[:,0]*330)*np.sin(tuv[:,1]*330)*.025+np.sin(tuv[:,0]*180+tuv[:,1]*93)*.009);colors*=1+weave[:,None]
   block[mask]=colors
 im=Image.fromarray(np.clip(canvas,0,255).astype('uint8'),'RGB')
 im.save(path,quality=94)
if __name__=='__main__':
 render(ROOT/'blazer-assembled-preview.jpg')
 render(ROOT/'blazer-exploded-preview.jpg',1,.34,.04)
 print('Rendered original mesh: assembled and exploded views')
