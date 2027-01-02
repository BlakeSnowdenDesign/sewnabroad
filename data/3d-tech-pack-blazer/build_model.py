#!/usr/bin/env python3
"""Original parametric visualization mesh, not an apparel pattern or fit simulation.
Generates a named-node GLB, data manifest, CSV schedules, and standalone HTML viewer.
Meters; Y up; Z front; X wearer-right/viewer's-right when viewed from back.
"""
from pathlib import Path
import json, math, struct, csv
import numpy as np
from PIL import Image
import io
ROOT=Path(__file__).resolve().parent
TAU=math.pi*2
P=[]
M={
 'wool':dict(en='Worsted wool blend shell',vi='Vải ngoài len pha',color=[0.455,0.345,0.255],rough=.92,texture=True,role='Shell',role_vi='Vải ngoài'),
 'lapel':dict(en='Matching wool — lapel / collar',vi='Len đồng bộ — ve và cổ áo',color=[.48,.365,.265],rough=.92,texture=True,role='Shell',role_vi='Vải ngoài'),
 'edge':dict(en='Matching wool — edge / welt',vi='Len đồng bộ — mép và viền túi',color=[.349,.255,.183],rough=.90,texture=True,role='Shell',role_vi='Vải ngoài'),
 'lining':dict(en='Cupro-like twill lining concept',vi='Lót twill kiểu cupro (đề xuất)',color=[.206,.187,.169],rough=.72,texture=False,role='Lining',role_vi='Lớp lót'),
 'canvas':dict(en='Woven chest canvas concept',vi='Vải dựng ngực dệt (đề xuất)',color=[.73,.63,.43],rough=1,texture=True,role='Interfacing',role_vi='Dựng áo'),
 'felt':dict(en='Shoulder pad / sleeve-head wadding',vi='Đệm vai / bông đầu tay',color=[.64,.55,.43],rough=1,texture=True,role='Interfacing',role_vi='Dựng áo'),
 'pocket':dict(en='Lightweight pocketing concept',vi='Vải lót túi nhẹ (đề xuất)',color=[.50,.43,.34],rough=.95,texture=True,role='Pocketing',role_vi='Lót túi'),
 'button':dict(en='Dark horn-look button',vi='Nút màu sừng tối',color=[.106,.077,.049],rough=.47,texture=False,role='Trim',role_vi='Phụ liệu'),
 'thread':dict(en='Tonal seam / thread marker',vi='Đường may / chỉ đồng màu',color=[.23,.16,.11],rough=.95,texture=False,role='Seam',role_vi='Đường may'),
 'label':dict(en='Woven brand label concept',vi='Nhãn dệt (đề xuất)',color=[.78,.72,.59],rough=.9,texture=True,role='Trim',role_vi='Phụ liệu'),
}
GROUPS=[
 ('front','Front shell','Thân trước','Shaped front panels, chest and waist suppression.','Thân trước tạo dáng ngực và eo.'),
 ('back','Back shell','Thân sau','Center-back seam, tailored back and twin vent treatment.','Đường giữa lưng, thân sau và xử lý hai đường xẻ.'),
 ('side','Side body','Thân sườn','Side shaping and balance between front and back.','Tạo dáng sườn, cân bằng thân trước và sau.'),
 ('sleeve','Two-piece sleeves','Tay áo hai mảnh','Set-in sleeves with upper and under-sleeve pieces.','Tay ráp gồm mảnh tay trên và mảnh tay dưới.'),
 ('lapel','Notch lapels','Ve chữ K','Rolled lapel and facing; single-breasted two-button stance.','Ve cuộn và nẹp ve; một hàng hai nút.'),
 ('collar','Upper / under collar','Cổ trên / cổ dưới','Curved collar with stand and roll around the neck.','Cổ cong có chân cổ và đường cuộn quanh cổ.'),
 ('pocket','Pockets & welts','Túi và viền túi','Two flap hip pockets and an angled chest welt.','Hai túi hông có nắp và một túi ngực viền xéo.'),
 ('fastener','Buttons & closures','Nút và khuy','Two front buttons and four cuff buttons per sleeve.','Hai nút thân trước và bốn nút mỗi cửa tay.'),
 ('canvas','Chest canvas','Dựng ngực','Separate proposed interlining below the front shell.','Lớp dựng ngực đề xuất dưới vải ngoài thân trước.'),
 ('pad','Shoulder support','Đệm vai','Shaped shoulder pads shown as independent layers.','Đệm vai tạo hình hiển thị như các lớp riêng.'),
 ('lining','Body & sleeve lining','Lót thân và tay','Independent interior lining surfaces, including sleeves.','Bề mặt lót riêng bên trong thân và tay.'),
 ('bag','Pocket bags','Bao túi','Independent internal pocketing behind openings.','Vải bao túi riêng phía sau miệng túi.'),
 ('facing','Facings & hem','Nẹp và gấu','Internal front facing and hem allowances represented visually.','Nẹp trong thân trước và gấu được biểu diễn trực quan.'),
 ('seam','Seam paths','Đường ráp','Visible seam path markers; not an isolated stitch diagram.','Đường ráp hiển thị; không phải sơ đồ mũi may riêng.'),
 ('label','Interior label','Nhãn trong','Illustrative label placement; no final branding artwork.','Vị trí nhãn minh họa; chưa có thiết kế nhãn cuối.'),
]
G={x[0]:dict(id=x[0],en=x[1],vi=x[2],desc=x[3],desc_vi=x[4]) for x in GROUPS}
# Smooth, approved-data-independent sculpt envelope. Widths, depths and front/back center shifts.
rings=np.array([[0,.244,.137,.008],[.085,.248,.138,.006],[.17,.24,.130,.004],[.28,.225,.116,.000],[.38,.229,.127,.002],[.49,.252,.145,.001],[.59,.265,.147,-.003],[.66,.261,.131,-.005],[.70,.240,.115,-.006],[.735,.158,.094,-.008],[.766,.086,.070,-.007],[.778,.082,.066,-.007]])
def cubic(x,xs,ys):
 # Hermite slopes with monotonic clamp: smoother contour without overshoot.
 xs=np.asarray(xs);ys=np.asarray(ys)
 j=max(0,min(len(xs)-2,int(np.searchsorted(xs,x)-1)));h=xs[j+1]-xs[j];u=np.clip((x-xs[j])/h,0,1)
 delta=np.diff(ys)/np.diff(xs)
 def slope(k):
  if k==0:return delta[0]
  if k==len(xs)-1:return delta[-1]
  a,b=delta[k-1],delta[k]
  return 0 if a*b<=0 else 2*a*b/(a+b)
 return (2*u**3-3*u*u+1)*ys[j]+(u**3-2*u*u+u)*h*slope(j)+(-2*u**3+3*u*u)*ys[j+1]+(u**3-u*u)*h*slope(j+1)
def ring(y):
 return np.array([cubic(y,rings[:,0],rings[:,i]) for i in range(1,4)])
def deform(y,th):
 # low amplitude drape creases, mirrored-ish without noisy silhouette
 a=.0015*math.sin(11*th+5*y)*math.sin(8*y+2*th)+.0010*math.sin(22*th-16*y)*math.exp(-((y-.37)/.22)**2)
 return a
def body(y,th,off=0):
 rx,rz,zc=ring(y); w=deform(y,th)
 return np.array([(rx+off+w)*math.sin(th),y,(rz+off+w)*math.cos(th)+zc])
def opening(y):
 return np.interp(y,[0,.07,.32,.405,.49,.59,.66,.735,.778],[.027,.022,.015,.016,.13,.29,.44,.62,.70])
def panel(y0,y1,a,b,cut=False,off=0,sign=1,ny=38,nu=29):
 def fn(u,v):
  quarter=.043*(1-u)**3 if cut and y0<.03 else 0
  y=y0+quarter+(y1-y0-quarter)*v
  aa=opening(y) if cut else a
  t=aa+(b-aa)*u
  return body(y,sign*t,off)
 return grid(fn,nu,ny)
def grid(fn,nu,nv):
 v=[fn(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)];t=[]
 for j in range(nv):
  for i in range(nu):
   a=j*(nu+1)+i;b=a+1;c=a+nu+1;d=c+1;t.extend([[a,b,d],[a,d,c]])
 return np.array(v,float),np.array(t,np.int32)
def polygon(pts, surf=None, subdivisions=4):
 # triangular fan; subdivide center-to-edge for smoothed curved surface.
 pts=np.array(pts,float); center=np.mean(pts,axis=0); vv=[];tt=[]
 for i in range(len(pts)):
  a,b=pts[i],pts[(i+1)%len(pts)];base=len(vv);n=subdivisions
  for row in range(n+1):
   for k in range(row+1):
    q=center*(1-row/n)+a*((row-k)/n)+b*(k/n)
    vv.append(surf(*q) if surf else q)
  for row in range(n):
   for k in range(row+1):
    x=base+row*(row+1)//2+k;z=base+(row+1)*(row+2)//2+k
    tt.append([x,z,z+1])
    if k<row:tt.append([x,z+1,x+1])
 return np.array(vv,float),np.array(tt,np.int32)
def join(*meshes):
 v=[];f=[];i=0
 for vv,ff in meshes:v.extend(vv);f.extend(ff+i);i+=len(vv)
 return np.array(v),np.array(f,np.int32)
def normals(v,t,orient=None):
 n=np.zeros_like(v)
 fn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
 for i in range(3):np.add.at(n,t[:,i],fn)
 l=np.linalg.norm(n,axis=1);n/=np.maximum(l[:,None],1e-10);n[l<1e-10]=[0,1,0]
 return n
def add(id,g,ename,vname,mat,mesh,expl,notes='',notesvi='',poms=()):
 v,t=mesh
 # GL double-sided surfaces; normalize and preserve per mesh
 n=normals(v,t)
 c=v.mean(0)
 # UV mapping: fabric scale is illustrative 1m coordinate tiling; texture repeats
 uv=np.column_stack([v[:,0]*7+v[:,2]*2,v[:,1]*7])
 P.append(dict(id=id,group=g,en=ename,vi=vname,material=mat,positions=np.round(v,6).ravel().tolist(),normals=np.round(n,6).ravel().tolist(),uv=np.round(uv,6).ravel().tolist(),indices=t.ravel().tolist(),explode=list(expl),center=np.round(c,5).tolist(),notes=notes,notes_vi=notesvi,poms=list(poms)))
def frontZ(x,y,offset=0):
 rx,rz,zc=ring(y);return zc+rz*math.sqrt(max(.025,1-(x/rx)**2))+offset
def frontpoly(points,side=1,offs=.006,bulge=0):
 return polygon(points,lambda x,y:np.array([side*x,y,frontZ(x,y,offs+bulge*math.sin(math.pi*min(1,max(0,x/.23))))]),7)
def curve_tube(points,r=.0015,segments=7):
 p=np.array(points);vs=[];ts=[]
 for i,x in enumerate(p):
  tangent=p[min(i+1,len(p)-1)]-p[max(0,i-1)]; tangent/=max(np.linalg.norm(tangent),1e-9)
  ref=np.array([0.,1,0]) if abs(tangent[1])<.9 else np.array([0.,0,1])
  e=np.cross(tangent,ref);e/=max(np.linalg.norm(e),1e-9);q=np.cross(tangent,e)
  for j in range(segments):vs.append(x+r*(math.cos(TAU*j/segments)*e+math.sin(TAU*j/segments)*q))
 for i in range(len(p)-1):
  for j in range(segments):
   a=i*segments+j;b=i*segments+(j+1)%segments;c=(i+1)*segments+j;d=(i+1)*segments+(j+1)%segments;ts.extend([[a,b,d],[a,d,c]])
 return np.array(vs),np.array(ts,np.int32)
def surf_band(x0,x1,y0,y1,side,off=.007):
 return grid(lambda u,v:np.array([side*(x0+(x1-x0)*u),y0+(y1-y0)*v,frontZ(x0+(x1-x0)*u,y0+(y1-y0)*v,off)]),20,5)
def sleeve(v,th,side,off=0):
 # A-pose set-in sleeve, shaped at shoulder, elbow and cuff
 ys=[.701,.675,.60,.48,.34,.215,.116]
 xs=[.173,.248,.284,.316,.347,.369,.386]
 zs=[-.017,-.008,.004,.012,.025,.034,.041]
 r1=[.013,.081,.092,.083,.074,.066,.060]
 r2=[.015,.088,.093,.085,.073,.065,.060]
 ts=np.linspace(0,1,len(ys));v=float(v)
 x=cubic(v,ts,xs)*side;y=cubic(v,ts,ys);z=cubic(v,ts,zs)
 va=max(0,v-.001);vb=min(1,v+.001)
 dx=(cubic(vb,ts,xs)-cubic(va,ts,xs))*side;dy=cubic(vb,ts,ys)-cubic(va,ts,ys);norm=max(math.hypot(dx,dy),1e-8)
 e=np.array([-dy/norm,dx/norm,0.]);rz=np.array([0,0,1.])
 ra=cubic(v,ts,r1)+off;rb=cubic(v,ts,r2)+off
 fold=.0025*math.sin(v*23+th*2)*math.exp(-((v-.66)/.20)**2)+.0006*math.sin(th*10+v*17)
 return np.array([x,y,z])+(ra+fold)*math.cos(th)*e+(rb+fold)*math.sin(th)*rz
def sleevepanel(side,lo,hi,off=0):
 return grid(lambda u,v:sleeve(v,lo+(hi-lo)*u,side,off),30,36)
def disk(center,r,thickness=.005):
 # extruded round, front-facing button
 c=np.array(center);v=[];t=[];n=28
 for z in [-thickness/2,thickness/2]:
  for j in range(n):
   th=j*TAU/n;v.append(c+[r*math.cos(th),r*math.sin(th),z])
 for j in range(n):t.extend([[j,(j+1)%n,n+(j+1)%n],[j,n+(j+1)%n,n+j]])
 v.extend([c+[0,0,-thickness/2],c+[0,0,thickness/2]])
 for j in range(n):t.extend([[2*n,(j+1)%n,j],[2*n+1,n+j,n+(j+1)%n]])
 return np.array(v),np.array(t,np.int32)
def ellipsoid(center,radii):
 return grid(lambda u,v: np.array(center)+np.array(radii)*np.array([math.cos(TAU*u)*math.sin(math.pi*v),math.cos(math.pi*v),math.sin(TAU*u)*math.sin(math.pi*v)]),24,12)
# exterior shell: separate angled front, side and rear panels.
for s,lr,vi in [(-1,'L','trái'),(1,'R','phải')]:
 ex=s
 add('front_'+lr,'front',f'Front shell {lr}',f'Thân trước {vi}','wool',panel(0,.778,0,1.18,True,0,s),(.12*s,.015,.23), 'Shaped front with V opening and single-breasted lower closure.','Thân trước tạo dáng, mở chữ V và cài một hàng nút.',('T01','T03','T04','T38'))
 add('side_'+lr,'side',f'Side body {lr}',f'Thân sườn {vi}','wool',panel(0,.778,1.18,1.90,False,0,s),(.30*s,.015,0),'Separately named side panel; join to front and back in CAD.','Mảnh sườn riêng; cần ráp thân trước và sau trong CAD.',('T04','T24'))
 # Back panel extends to neck, slight central vent split lower edge
 add('back_'+lr,'back',f'Back shell {lr}',f'Thân sau {vi}','wool',panel(0,.778,1.90,math.pi-.008,False,0,s),(.11*s,0,-.27),'Center-back join and double-vent design intent.','Ráp giữa lưng và ý đồ hai đường xẻ.',('T02','T07','T41'))
 add('upper_sleeve_'+lr,'sleeve',f'Upper sleeve {lr}',f'Mảnh tay trên {vi}','wool',sleevepanel(s,-.36,3.35),(.36*s,.06,.04),'Two-piece sleeve upper; sleeve pitch and cap still unverified.','Mảnh tay trên; độ xoay và đầu tay chưa xác minh.',('T16','T18','T19','T43'))
 add('under_sleeve_'+lr,'sleeve',f'Under sleeve {lr}',f'Mảnh tay dưới {vi}','wool',sleevepanel(s,3.35,TAU-.36),(.42*s,-.035,-.11),'Independent under-sleeve piece.','Mảnh tay dưới riêng.',('T16','T18','T20'))
 # Notch lapels: expressive true curved surface, split roll band behind main face
 lap=[(.035,.383),(.091,.516),(.153,.625),(.136,.648),(.177,.680),(.095,.734),(.062,.684),(.023,.405)]
 add('lapel_'+lr,'lapel',f'Notched lapel {lr}',f'Ve chữ K {vi}','lapel',frontpoly(lap,s,.013,.018),(.24*s,.055,.40),'Notch lapel roll; geometry is a sculpt, not verified turn of cloth.','Ve chữ K cuộn; hình học minh họa, chưa kiểm tra độ lật vải.',('T38','T39','T40'))
 # collar stand and roll around back and neck side
 a0=.69 if s>0 else .69
 col=grid(lambda u,v: (lambda th: np.array([(.083+.040*v)*math.sin(s*th), .778-.042*v+(.009*math.sin(th)),(-.007)+(.071+.045*v)*math.cos(th)]))(a0+(math.pi-a0)*u),35,8)
 add('collar_'+lr,'collar',f'Upper collar {lr}',f'Cổ trên {vi}','lapel',col,(.08*s,.25,-.08),'Collar roll and upper-collar surface, separate from lapel.','Đường cuộn và bề mặt cổ trên, tách khỏi ve.',('T25','T27','T28'))
 under=grid(lambda u,v: (lambda th: np.array([(.080+.038*v)*math.sin(s*th), .774-.043*v+(.009*math.sin(th)),-.007+(.068+.040*v)*math.cos(th)]))(a0+(math.pi-a0)*u),25,5)
 add('under_collar_'+lr,'collar',f'Under collar {lr}',f'Cổ dưới {vi}','edge',under,(.14*s,.34,-.14),'Undercollar shown independently for explanation.','Cổ dưới hiển thị riêng để giải thích.',('T25','T27'))
 # Front facings behind lapels and opening
 facing=[(.022,.05),(.067,.05),(.078,.40),(.173,.64),(.115,.726),(.103,.62),(.036,.40)]
 add('facing_'+lr,'facing',f'Front facing {lr}',f'Nẹp trong thân trước {vi}','wool',frontpoly(facing,s,-.017),(.10*s,-.13,.48),'Inner facing; edge allowance and joining method pending.','Nẹp trong; chừa đường may và phương pháp ráp chưa chốt.',('A19','A23'))
 # canvas front layer inset; shoulder pads
 canvas=[(.043,.34),(.185,.35),(.218,.48),(.211,.59),(.164,.668),(.146,.683),(.091,.58)]
 add('canvas_'+lr,'canvas',f'Chest canvas {lr}',f'Dựng ngực {vi}','canvas',frontpoly(canvas,s,-.022),(.27*s,.16,.08),'Proposed floating chest canvas; supplier and tailoring method unconfirmed.','Dựng ngực nổi đề xuất; chưa chốt nhà cung cấp và phương pháp may.',('T45',))
 add('pad_'+lr,'pad',f'Shoulder pad {lr}',f'Đệm vai {vi}','felt',ellipsoid([s*.174,.672,-.008],[.064,.013,.066]),(.27*s,.25,0),'Illustrative shoulder pad shape; thickness and compression pending.','Hình đệm vai minh họa; chưa chốt độ dày và độ nén.',('T07','T42'))
 # inner body lining and sleeve lining
 add('front_lining_'+lr,'lining',f'Front lining {lr}',f'Lót thân trước {vi}','lining',panel(.023,.755,.03,1.28,True,-.017,s),(.49*s,-.055,.14),'Independent front lining; ease and hem jump need CAD review.','Lót thân trước riêng; cần kiểm tra độ dư và độ chùng gấu.',('T01','T03'))
 add('back_lining_'+lr,'lining',f'Back lining {lr}',f'Lót thân sau {vi}','lining',panel(.025,.755,1.28,math.pi,False,-.018,s),(.47*s,-.06,-.19),'Lining drape and center-back pleat not simulated.','Chưa mô phỏng độ rủ hoặc ly lưng lót.',('T02','T03'))
 add('sleeve_lining_'+lr,'lining',f'Sleeve lining {lr}',f'Lót tay {vi}','lining',sleevepanel(s,0,TAU,-.014),(.62*s,-.05,-.12),'Independent sleeve lining; attachment and ease pending.','Lót tay riêng; chưa chốt ráp và độ dư.',('T16','T18'))
 # pocket flap, welt strip, internal pouch: distinct mesh layers
 ppts=[(.072,.285),(.209,.285),(.204,.242),(.076,.242)]
 add('flap_'+lr,'pocket',f'Hip pocket flap {lr}',f'Nắp túi hông {vi}','lapel',frontpoly(ppts,s,.012),(.35*s,-.10,.25),'Flap pocket cover; pocket width and location are provisional.','Nắp túi; rộng và vị trí túi là đề xuất.',('A01','A03','A04','A05','A06'))
 add('welt_'+lr,'pocket',f'Hip pocket welt {lr}',f'Viền túi hông {vi}','edge',surf_band(.073,.210,.281,.293,s,.015),(.37*s,-.06,.32),'Welt / opening edge; cut dimensions pending.','Viền / miệng túi; chưa chốt kích thước cắt.',('A01','A04','A05'))
 bag=[(.075,.277),(.207,.277),(.20,.125),(.11,.093),(.065,.145)]
 add('bag_'+lr,'bag',f'Hip pocket bag {lr}',f'Bao túi hông {vi}','pocket',frontpoly(bag,s,-.026),(.37*s,-.26,.09),'Pocket bag behind visible opening; not a tested volume.','Bao túi phía sau miệng; chưa kiểm tra sức chứa.',('A01','A02','A03'))
 # hem facing strips
 add('hem_'+lr,'facing',f'Hem facing {lr}',f'Nẹp gấu {vi}','wool',grid(lambda u,v:body((.047*max(0,1-(.035+3.095*u)/.66)**3)+.038*v,s*(.035+3.095*u),-.008),44,6),(.22*s,-.23,0),'Inner hem facing as concept; actual fold allowance pending.','Nẹp gấu minh họa; chưa chốt lượng gập.',('A23','T06'))
 # four decorative cuff buttons, with independent nodes, exact visible approximate placement
 for i in range(4):
  v=.83+i*.039; pt=sleeve(v,math.pi/2 if s>0 else math.pi/2,s,.004)
  add(f'cuff_button_{lr}_{i+1}','fastener',f'Cuff button {lr} {i+1}',f'Nút tay {vi} {i+1}','button',disk(pt,.0072,.004),(.51*s,-.20,.31),'Horn-look cuff button; supplier unconfirmed.','Nút tay kiểu sừng; chưa chốt nhà cung cấp.',('A08','A09'))
 # Outline along front edge, shoulder and arm/sides; shown in seam mode only to preserve natural view.
 pts=[body(y,s*opening(y),.002) for y in np.linspace(.018,.748,45)]
 add('front_seam_'+lr,'seam',f'Front edge path {lr}',f'Đường mép trước {vi}','thread',curve_tube(pts,.001),(.12*s,.015,.23),'Visual front-edge path, not a manufacturing seam drawing.','Đường mép trước minh họa, không phải bản vẽ đường may sản xuất.',('A19','A20'))
 for a,label,offset in [(1.18,'side-front',(.12*s,.015,.23)),(1.90,'side-back',(.11*s,0,-.27))]:
  pts=[body(y,s*a,.0014) for y in np.linspace(.012,.705,38)]
  add(label+'_'+lr,'seam',f'{label} seam {lr}',f'Đường ráp sườn {vi}','thread',curve_tube(pts,.0011),offset,'Visual seam path; edge correspondence requires pattern geometry.','Đường ráp minh họa; cần rập để xác định cặp mép.',('A19','T24'))
 # vent edge on rear near side (visual marker only)
 pts=[body(y,s*(2.12+.025*y),.002) for y in np.linspace(.006,.188,18)]
 add('vent_'+lr,'seam',f'Back vent line {lr}',f'Đường xẻ lưng {vi}','thread',curve_tube(pts,.0015),(.11*s,0,-.27),'Twin back vent indicated by path only; not a cut-open vent.','Hai đường xẻ lưng chỉ biểu diễn bằng đường; chưa tạo đường xẻ mở.',('T41',))
# chest welt left side (wearer's left = positive x when viewing front from +Z)
p=[(.074,.531),(.184,.548),(.188,.529),(.077,.512)]
add('chest_welt','pocket','Breast welt pocket','Túi ngực viền','edge',frontpoly(p,1,.010),(.24,.09,.27),'Angled chest welt.','Viền túi ngực xéo.',('A01','A04','A05'))
add('chest_bag','bag','Breast pocket bag','Bao túi ngực','pocket',frontpoly([(.076,.53),(.184,.547),(.175,.39),(.083,.37)],1,-.025),(.28,.08,.04),'Pocket bag behind chest welt; no proven capacity.','Bao túi sau viền ngực; chưa kiểm tra thể tích.',('A02','A03'))
# front buttons + button holes markers; closed front stance
for i,y in enumerate([.385,.302]):
 c=[-.012,y,frontZ(.012,y,.012)]
 add('front_button_'+str(i+1),'fastener',f'Front button {i+1}',f'Nút trước {i+1}','button',disk(c,.0105,.006),(-.06,-.08,.48),'Two-button stance; button count proposed.','Một hàng hai nút; số nút đề xuất.',('A08','A09'))
 # represent buttonhole as line on opposite front, small marker
 pts=[[.012+j*.004,y,frontZ(.012+j*.004,y,.005)] for j in range(6)]
 add('buttonhole_'+str(i+1),'fastener',f'Buttonhole {i+1}',f'Khuyết nút {i+1}','thread',curve_tube(pts,.0013,6),(.06,-.08,.43),'Visual buttonhole marker; construction/length review required.','Dấu khuyết nút minh họa; cần kiểm tra kích thước.',('A10',))
# Label inside back neck on front-facing surface of rear shell
add('neck_label','label','Interior neck label','Nhãn cổ trong','label',grid(lambda u,v:np.array([-.035+.07*u,.702+.026*v,-.078]),12,5),(0,.21,.20),'Placeholder woven label; no final logo or legal content.','Nhãn dệt mẫu; chưa có logo hoặc nội dung pháp lý.',('A15',))
# centered back seam
pts=[body(y,math.pi,.0015) for y in np.linspace(.012,.755,50)]
add('center_back_seam','seam','Center-back seam path','Đường ráp giữa lưng','thread',curve_tube(pts,.0011),(0,0,-.29),'Visual indicator; verified edge pairing pending.','Đường minh họa; chưa xác minh cặp mép.',('A19','T02'))

# Stable data for selectable sample measurements; grades are illustrative and not a grade rule.
# id, en, vi, S, M, L, tolerance, method EN, VI, 3D anchor path (meters; display-only)
Q=[]
def q(id,en,vi,vals,tol,method,mvi,path,group):
 Q.append(dict(id=id,en=en,vi=vi,values=dict(zip(['S','M','L'],vals)),unit='cm',tol_plus=tol,tol_minus=tol,method=method,method_vi=mvi,path=path,group=group,status='proposed',basis='finished sample target unless stated; not measured from mesh'))
q('T01','Body length (HPS)','Dài áo từ điểm vai cao',[72,74,76],1,'High shoulder point to finished hem, straight.','Từ điểm vai cao đến gấu, đo thẳng.',[[.085,.74,.153],[.085,.005,.153]],'front')
q('T02','Center back length','Dài giữa lưng',[70.5,72.5,74.5],1,'Base of back collar to hem along center back.','Từ chân cổ sau đến gấu giữa lưng.',[[0,.754,-.160],[0,0,-.160]],'back')
q('T03','Half chest','Ngang ngực 1/2',[51,54,57],1,'Laid flat, 2.5 cm below armhole.','Đặt phẳng, dưới vòng nách 2,5 cm.',[[-.26,.52,.165],[.26,.52,.165]],'front')
q('T04','Half waist','Ngang eo 1/2',[46,49,52],1,'Laid flat, at defined waist level.','Đặt phẳng, tại đường eo.',[[-.225,.285,.158],[.225,.285,.158]],'front')
q('T06','Half hem sweep','Ngang gấu 1/2',[51,54,57],1,'Laid flat, across finished lower edge.','Đặt phẳng, ngang mép gấu.',[[-.244,.007,.166],[.244,.007,.166]],'front')
q('T07','Across shoulder','Ngang vai',[44,46,48],.6,'Shoulder seam to shoulder seam across back.','Từ đường vai này đến đường vai kia qua lưng.',[[-.235,.706,-.12],[.235,.706,-.12]],'pad')
q('T14','Armhole depth','Sâu nách',[24,25,26],.6,'HPS to underarm level vertically.','Đo dọc từ vai cao đến dưới nách.',[[.24,.72,.041],[.24,.48,.041]],'sleeve')
q('T15','Armhole circumference','Chu vi vòng nách',[48,50,52],.8,'Follow sewn armhole seam on flat garment.','Theo đường ráp vòng nách trên áo đặt phẳng.',[[.23,.72,.07],[.30,.64,.09],[.26,.49,.05]],'sleeve')
q('T16','Sleeve length','Dài tay',[61.5,63,64.5],.8,'From shoulder seam through elbow to cuff.','Từ đường vai qua khuỷu đến cửa tay.',[[.265,.699,.077],[.35,.38,.08],[.40,.115,.08]],'sleeve')
q('T18','Half upper arm','Ngang bắp tay 1/2',[17,18,19],.6,'Flat sleeve, at defined bicep level.','Tay áo đặt phẳng, ngang bắp tay.',[[.207,.57,.105],[.393,.57,.105]],'sleeve')
q('T19','Half elbow','Ngang khuỷu tay 1/2',[14.5,15.5,16.5],.5,'Flat sleeve, at elbow landmark.','Tay áo đặt phẳng, tại khuỷu.',[[.275,.355,.115],[.435,.355,.115]],'sleeve')
q('T20','Half cuff opening','Ngang cửa tay 1/2',[12.5,13,13.5],.5,'Flat finished closed cuff.','Cửa tay thành phẩm đặt phẳng và cài.',[[.326,.116,.092],[.458,.116,.092]],'sleeve')
q('T24','Side seam length','Dài đường sườn',[47,48.5,50],.8,'From underarm junction to hem.','Từ giao điểm nách đến gấu.',[[.255,.48,.013],[.244,0,.013]],'side')
q('T25','Collar height','Cao cổ',[3.7,3.8,3.9],.3,'Center back collar height on garment.','Cao cổ tại giữa lưng.',[[0,.758,-.10],[0,.796,-.10]],'collar')
q('T27','Collar stand height','Cao chân cổ',[2.6,2.7,2.8],.3,'At center-back stand, design intent.','Tại chân cổ giữa lưng.',[[0,.758,-.10],[0,.785,-.10]],'collar')
q('T28','Neckline circumference','Chu vi vòng cổ',[39,40.5,42],.5,'Measure along neckline seam, excluding lapels.','Theo đường ráp vòng cổ, không tính ve.',[[-.085,.767,.003],[0,.767,-.09],[.085,.767,.003]],'collar')
q('T38','Lapel width','Rộng ve áo',[8,8.5,9],.4,'Perpendicular from roll line to edge at widest point.','Vuông góc từ đường cuộn đến mép rộng nhất.',[[.075,.62,.18],[.16,.62,.16]],'lapel')
q('T39','Notch drop from HPS','Hạ khuyết ve',[10,10.5,11],.5,'Vertical drop from HPS to notch landmark.','Đo dọc từ vai cao đến khuyết ve.',[[.085,.74,.16],[.136,.645,.17]],'lapel')
q('T40','Lapel break point drop','Hạ điểm gập ve',[35,36.5,38],.6,'Vertical from HPS to top button stance.','Đo dọc từ vai cao đến nút trên.',[[.085,.74,.17],[.015,.385,.17]],'lapel')
q('T41','Back vent length','Dài xẻ sau',[18,19,20],.5,'From hem to vent top; twin vents, target only.','Từ gấu đến đầu xẻ; hai xẻ, chỉ là mục tiêu.',[[.19,0,-.145],[.19,.19,-.145]],'back')
q('T42','Shoulder slope drop','Độ hạ vai',[3.8,4,4.2],.4,'Pattern landmark target; not calculated from mesh.','Thông số mục tiêu của rập; không đo từ lưới.',[[.085,.766,.01],[.24,.70,.01]],'pad')
q('T43','Sleeve cap height','Cao đầu tay',[15.2,15.8,16.4],.5,'On flat sleeve pattern, cap crest to bicep line; draft.','Trên rập tay phẳng, từ đỉnh đến đường bắp tay; sơ bộ.',[[.24,.72,.06],[.29,.56,.08]],'sleeve')
q('T45','Front chest dart uptake','Lượng chiết ly ngực',[1.5,1.7,1.9],.3,'Draft pattern target; verify by tailoring and fit.','Mục tiêu rập sơ bộ; xác minh bằng thử áo.',[[.11,.48,.151],[.127,.49,.151]],'canvas')
q('A01','Hip pocket opening','Dài miệng túi hông',[13.5,14,14.5],.4,'Finished welt opening, each side.','Miệng viền túi thành phẩm mỗi bên.',[[.073,.29,.15],[.21,.29,.12]],'pocket')
q('A02','Hip pocket bag depth','Sâu bao túi hông',[17,18,19],.5,'Pocket opening to bottom of bag.','Từ miệng túi đến đáy bao.',[[.139,.28,.14],[.139,.10,.14]],'bag')
q('A03','Pocket bag width','Rộng bao túi',[14.5,15,15.5],.5,'Width of pocket bag at widest point; proposed.', 'Rộng bao túi tại điểm rộng nhất; đề xuất.',[[.065,.19,.14],[.215,.19,.14]],'bag')
q('A04','Hip pocket horizontal placement','Vị trí ngang túi hông',[7,7.5,8],.5,'From front center to inner pocket opening.','Từ giữa thân trước đến mép trong túi.',[[0,.29,.168],[.075,.29,.168]],'pocket')
q('A05','Hip pocket drop','Độ hạ túi hông',[43,45,47],.6,'HPS to top pocket opening vertically.','Đo dọc từ vai cao đến miệng túi.',[[.14,.734,.16],[.14,.285,.16]],'pocket')
q('A06','Flap depth','Cao nắp túi',[4.2,4.5,4.8],.3,'From flap seam to finished lower edge.','Từ đường ráp nắp đến mép dưới.',[[.14,.285,.17],[.14,.242,.17]],'pocket')
q('A08','Front button spacing','Khoảng cách nút trước',[8,8.3,8.6],.3,'Center to center, front closure.','Từ tâm nút trên đến tâm nút dưới.',[[-.012,.385,.178],[-.012,.302,.178]],'fastener')
q('A09','Front button diameter','Đường kính nút trước',[2.1,2.1,2.1],.1,'Proposed trim diameter; no supplier selected.','Đường kính phụ liệu đề xuất; chưa chọn nhà cung cấp.',[[-.0225,.385,.17],[-.0015,.385,.17]],'fastener')
q('A10','Buttonhole length','Dài khuyết nút',[2.4,2.4,2.4],.15,'Finished buttonhole allowance; test with actual trim.','Dài khuyết thành phẩm; thử với nút thực tế.',[[.01,.385,.17],[.034,.385,.17]],'fastener')
q('A19','Body seam allowance','Chừa đường may thân',[1,1,1],.2,'Proposed pattern allowance, not model seam thickness.','Chừa đường may rập đề xuất, không phải độ dày lưới.',[[.23,.42,.09],[.24,.42,.09]],'seam')
q('A20','Edge topstitch offset','Khoảng cách đường diễu',[.2,.2,.2],.1,'Proposed offset from finished edge; not a stitch sample.','Khoảng cách đề xuất từ mép thành phẩm; không phải mẫu mũi may.',[[.015,.36,.162],[.017,.36,.162]],'seam')
q('A23','Hem turnback','Độ gập gấu',[3.5,3.5,3.5],.3,'Proposed cut-to-fold distance, not approved.','Khoảng cách mép cắt đến nếp gập đề xuất.',[[.18,0,.17],[.18,.035,.17]],'facing')
q('A15','Label width','Rộng nhãn',[7,7,7],.2,'Placeholder woven label, dimensions pending final artwork.','Nhãn dệt mẫu; chờ thiết kế cuối.',[[-.035,.718,-.06],[.035,.718,-.06]],'label')
Q.append(dict(id='A01-CH',en='Chest welt opening',vi='Dài miệng túi ngực',values={'S':11,'M':11.5,'L':12},unit='cm',tol_plus=.4,tol_minus=.4,method='Finished angled breast welt opening.',method_vi='Miệng viền túi ngực xéo thành phẩm.',path=[[.074,.531,.16],[.184,.548,.12]],group='pocket',status='proposed',basis='Proposed design target; not measured from mesh'))

B=[
 ['MAT-SHELL','Wool-blend twill shell','Vải ngoài twill len pha','wool','55% wool / 45% polyester; 260 gsm; TBD supplier','55% len / 45% polyester; 260 gsm; chưa chọn NCC','m',None,'Proposed composition and weight; no swatch'],
 ['MAT-LINING','Cupro-like lining','Vải lót kiểu cupro','lining','100% cupro proposal; 75 gsm; TBD','Đề xuất 100% cupro; 75 gsm; chưa chốt','m',None,'Proposed only; actual fabric required'],
 ['MAT-CANVAS','Chest canvas / undercollar','Dựng ngực / cổ dưới','canvas','Woven hair canvas concept; 120 gsm target','Dựng dệt đề xuất; mục tiêu 120 gsm','m',None,'Construction and supplier unapproved'],
 ['MAT-PAD','Shoulder pad','Đệm vai','felt','8 mm nominal design target; pair','Mục tiêu dày 8 mm; một cặp','pair',1,'Thickness not modeled/verified'],
 ['MAT-POCK','Pocketing','Vải bao túi','pocket','Cotton-blend woven 105 gsm concept','Vải dệt cotton pha 105 gsm đề xuất','m',None,'Consumption pending CAD marker'],
 ['TRIM-FRONT','Front buttons','Nút thân trước','button','21 mm horn-look; dark brown','21 mm kiểu sừng; nâu đậm','each',2,'Unspecified SKU'],
 ['TRIM-CUFF','Sleeve buttons','Nút tay','button','14 mm horn-look; dark brown','14 mm kiểu sừng; nâu đậm','each',8,'Unspecified SKU'],
 ['TRIM-THREAD','Thread','Chỉ may','thread','Tonal thread; type/count TBD','Chỉ đồng màu; loại/cỡ chưa chốt','m',None,'Actual thread/seam test required'],
 ['TRIM-LABEL','Interior brand label','Nhãn trong','label','70 × 26 mm placeholder; artwork TBD','70 × 26 mm mẫu; thiết kế chưa chốt','each',1,'No brand artwork or care label approved'],
]
BOM=[dict(id=a,en=b,vi=c,material=d,spec=e,spec_vi=f,unit=g,quantity=h,status='proposed',notes=i) for a,b,c,d,e,f,g,h,i in B]
# Concept operation list: no isolated stitch samples.
OPS=[
 ('Canvas preparation','Chuẩn bị dựng ngực','Prepare proposed canvas and shoulder support; approve methods first.','Chuẩn bị dựng và đệm vai; xác nhận phương pháp trước.',['canvas','pad']),
 ('Shell shaping','Tạo dáng thân','Join and shape front, side and back panels; verify edge pairs and ease.','Ráp và tạo dáng thân trước, sườn, sau; kiểm tra cặp mép và độ dư.',['front','side','back']),
 ('Pocket construction','May túi','Build welt and flap pocket assemblies with pocket bags.','Ráp túi viền, nắp túi và bao túi.',['bag','pocket']),
 ('Collar and lapel','Ráp cổ và ve','Shape collar and front facings, establish roll and notch.','Tạo dáng cổ và nẹp; xác định đường cuộn và khuyết ve.',['collar','lapel','facing']),
 ('Sleeve setting','Ráp tay','Join upper and under sleeve; set into armscye with verified cap ease.','Ráp tay trên, tay dưới và tra tay; xác minh độ dư đầu tay.',['sleeve']),
 ('Lining and finishing','Lót và hoàn thiện','Attach lining, hems, vents and trims; press, fit and inspect.','Ráp lót, gấu, xẻ và phụ liệu; là, thử và kiểm tra.',['lining','fastener','label','seam'])
]
operations=[dict(en=a,vi=b,desc=c,desc_vi=d,groups=e) for a,b,c,d,e in OPS]
for g in G.values():
 g['poms']=[q['id'] for q in Q if q['group']==g['id']]
 g['pieces']=[p['id'] for p in P if p['group']==g['id']]
meta=dict(style='SA-BLZ-CONCEPT-001',revision='V0.1',status='CONCEPT_ONLY',status_vi='CHỈ Ý TƯỞNG',base_size='M',size_range=['S','M','L'],units='m (geometry); cm (provisional measurement schedule)',assumptions=['Original single-breasted 2-button notch-lapel blazer; classic tailored fit; full lining; twin vent design intent.','S/M/L values are hypothetical design targets; the mesh is visual, not generated from those grades.','No approved body chart, fabrics, pattern coordinates, grading or fit data; no cloth simulation.','Vent lines and buttonholes are visual markers only, not opened/cut features.','Materials and quantities are provisional; actual consumption requires pattern marker.','Vietnamese terminology requires factory review.'])
data=dict(meta=meta,materials=M,groups=list(G.values()),pieces=P,measurements=Q,bom=BOM,operations=operations)
# Export compact mesh scene and separate manifest without vertex arrays.
(ROOT/'blazer-scene.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
manifest={**data,'pieces':[{k:v for k,v in p.items() if k not in ('positions','normals','indices','uv')}|{'vertex_count':len(p['positions'])//3,'triangle_count':len(p['indices'])//3} for p in P]}
(ROOT/'blazer-tech-pack.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (ROOT/'blazer-pom.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['POM ID','English','Tiếng Việt','Unit','S proposed','M proposed','L proposed','Tolerance +','Tolerance -','Measurement method EN','Phương pháp VI','Status','Basis'])
 for q in Q:w.writerow([q['id'],q['en'],q['vi'],q['unit'],*[q['values'][s] for s in ['S','M','L']],q['tol_plus'],q['tol_minus'],q['method'],q['method_vi'],q['status'],q['basis']])
with (ROOT/'blazer-bom.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=BOM[0].keys());w.writeheader();w.writerows(BOM)
# glTF 2.0 binary, one named mesh/node per component. Texture appearance not a physics material.
def glb():
 buf=bytearray(); views=[];acc=[]; meshes=[];nodes=[]
 def append(raw,target=None):
  while len(buf)%4:buf.append(0)
  o=len(buf);buf.extend(raw);d={'buffer':0,'byteOffset':o,'byteLength':len(raw)}
  if target:d['target']=target
  views.append(d);return len(views)-1
 def accessor(a,t,typ,target):
  v=append(a.tobytes(),target);d={'bufferView':v,'componentType':t,'count':len(a),'type':typ}
  if typ=='VEC3' and target==34962 and a.ndim==2:d.update(min=a.min(0).astype(float).tolist(),max=a.max(0).astype(float).tolist())
  acc.append(d);return len(acc)-1
 # repeatable original fabric noise texture, neutral and subtle, use baseColorFactor
 rng=np.random.default_rng(42);ii,jj=np.indices((128,128));noise=np.clip(235+7*np.sin(ii*math.pi/2)+6*np.sin(jj*math.pi/2)+rng.normal(0,4,(128,128)),0,255).astype('uint8')
 img=Image.fromarray(np.repeat(noise[:,:,None],3,axis=2),'RGB');out=io.BytesIO();img.save(out,format='PNG');iv=append(out.getvalue())
 mats=[]
 for k,m in M.items():
  pbr={'baseColorFactor':m['color']+[1],'metallicFactor':0,'roughnessFactor':m['rough']}
  if m['texture']:pbr['baseColorTexture']={'index':0}
  mats.append({'name':k,'doubleSided':True,'pbrMetallicRoughness':pbr,'extras':{'en':m['en'],'vi':m['vi'],'status':'proposed'}})
 for p in P:
  v=np.array(p['positions'],dtype='<f4').reshape(-1,3);n=np.array(p['normals'],dtype='<f4').reshape(-1,3);uv=np.array(p['uv'],dtype='<f4').reshape(-1,2);ix=np.array(p['indices'],dtype='<u4')
  ai=accessor(v,5126,'VEC3',34962);ni=accessor(n,5126,'VEC3',34962);ui=accessor(uv,5126,'VEC2',34962);ti=accessor(ix,5125,'SCALAR',34963)
  meshes.append({'name':p['id'],'primitives':[{'attributes':{'POSITION':ai,'NORMAL':ni,'TEXCOORD_0':ui},'indices':ti,'material':list(M).index(p['material'])}],'extras':{'group':p['group'],'en':p['en'],'vi':p['vi']}})
  nodes.append({'name':p['id'],'mesh':len(meshes)-1,'extras':{'group':p['group'],'exploded_translation_m':p['explode'],'status':'concept_only'}})
 # Seam meshes can be toggled in standard viewers, but visible when GLB loads.
 while len(buf)%4:buf.append(0)
 g=dict(asset={'version':'2.0','generator':'SEWNABROAD original procedural concept mesh'},scene=0,scenes=[{'nodes':list(range(len(nodes))),'name':'SEWNABROAD blazer concept'}],nodes=nodes,meshes=meshes,materials=mats,buffers=[{'byteLength':len(buf)}],bufferViews=views,accessors=acc,images=[{'bufferView':iv,'mimeType':'image/png'}],textures=[{'source':0,'sampler':0}],samplers=[{'wrapS':10497,'wrapT':10497,'magFilter':9729,'minFilter':9729}],extras={'status':'CONCEPT_ONLY','axes':'Y up; Z front; meters','source':'Original procedural geometry, not CAD-simulated'})
 js=json.dumps(g,separators=(',',':')).encode();js+=b' '*((-len(js))%4)
 total=12+8+len(js)+8+len(buf)
 (ROOT/'SEWNABROAD-Blazer.glb').write_bytes(struct.pack('<4sII',b'glTF',2,total)+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(buf),b'BIN\0')+buf)
glb()
template=ROOT/'viewer-template.html'
if template.exists():
 out=template.read_text(encoding='utf-8').replace('/*__SEWNABROAD_SCENE__*/',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
 poster=ROOT/'blazer-assembled-preview.jpg'
 if poster.exists():
  import base64
  out=out.replace('/*__POSTER__*/','data:image/jpeg;base64,'+base64.b64encode(poster.read_bytes()).decode())
 else:out=out.replace('/*__POSTER__*/','blazer-assembled-preview.jpg')
 import base64
 out=out.replace('/*__GLB__*/',base64.b64encode((ROOT/'SEWNABROAD-Blazer.glb').read_bytes()).decode())
 (ROOT/'SEWNABROAD-Blazer-Tech-Pack.html').write_text(out,encoding='utf-8')
print(f'{len(P)} components; {len(G)} groups; {len(Q)} POM rows; {len(BOM)} BOM rows; {sum(len(p["indices"])//3 for p in P):,} triangles')
