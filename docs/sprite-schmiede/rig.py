"""Krawallgotchi Sprite-Schmiede: Einzelbild -> Teile mit Gelenken -> Posen -> Atlas nach Sprite-Vertrag v2.
Quelle in Bildpunkten (200x240), intern U-fach vergroessert. Jeder Zielpunkt = Mehrheit aus 8x8 Proben, nur Palettenfarben."""
import cv2,numpy as np,json,sys
from math import sin,cos,pi,radians
from sklearn.cluster import KMeans
U=4; SS=8; GY=221; CX=99.5
src=cv2.imread('crop.png'); H,W=src.shape[:2]
def pm(p,f=5): # Polygon in 5x-Koordinaten
    m=np.zeros((H*U,W*U),np.uint8); cv2.fillPoly(m,[(np.array(p)*U/f).round().astype(int)],1); return m.astype(bool)
g=cv2.resize(np.load('mask.npy').astype(np.float32),None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC)>.5
yy,xx=np.mgrid[0:H*U,0:W*U]; y5=yy*5/U; x5=xx*5/U
g&=(y5<865)&~((y5<424)&((x5>612)|(x5<382))&(y5>395))
cloth=pm([(388,712),(450,722),(550,722),(606,712),(612,765),(626,800),(640,852),(622,846),(604,866),(592,838),(578,846),(566,885),(546,935),(528,925),(516,950),(505,1002),(490,960),(478,938),(466,946),(446,900),(436,905),(420,862),(396,838),(384,866),(368,852),(382,800),(392,765)])
legL=pm([(366,845),(415,855),(414,960),(417,1030),(427,1052),(420,1072),(395,1090),(362,1108),(296,1106),(294,1092),(330,1066),(372,1046),(376,1020),(364,952),(347,938),(350,890)])
legR=pm([(586,850),(632,852),(646,890),(646,942),(633,958),(632,1040),(662,1062),(702,1092),(698,1106),(625,1108),(588,1082),(568,1056),(568,1034),(584,1010),(580,940),(585,890)])
up=cv2.resize(src,None,fx=U,fy=U,interpolation=cv2.INTER_CUBIC)
up=cv2.addWeighted(up,1.5,cv2.GaussianBlur(up,(0,0),4),-.5,0)
r2=lambda x,y:(x5-x)**2+(y5-y)**2
eyes=(r2(410,238)<52**2)|(r2(586,238)<52**2)
# ---------- Palette
def ramp(*h): return [tuple(int(c[i:i+2],16) for i in(0,2,4)) for c in h]
def lum(im): return (im[...,2]*.35+im[...,1]*.5+im[...,0]*.15)
SK={'gruen':ramp('101a0c','1c2e12','2b4718','3d6120','527c29','6a9833','86b341','a5cc58','c6e07c'),
    'orange':ramp('1e0b08','3a1510','5a2418','7c3522','9c4a2c','b96339','d17f4a','e59d62','f3bd84')}
CL=ramp('17120a','2c2314','443720','5e4c2d','7a653d','978052')
EY=ramp('0c0a04','4a3a08','8f7a18','d4c234','f6ec6a','fffbd0')
TO=ramp('8d8468','d9d0ac','fbf6dc')
ME=ramp('14161a','2a2e35','474d57','6d7580','99a2ab','cbd3d6'); RO=ramp('4a2110','7d3a18','b05a24')
GL=ramp('ff3b1e','ffb060'); OUT=ramp('0a0806')
def palette(s): return [(0,0,0)]+OUT+SK[s]+CL+EY+TO+ME+RO+GL
o0=1;oS=2;oC=oS+9;oE=oC+6;oT=oE+6;oM=oT+3;oR=oM+6;oG=oR+3
def quant(L,lo,hi,base,n,gam=1.): t=np.clip((L-lo)/(hi-lo),0,1)**gam; return (base+np.minimum((t*n).astype(int),n-1)).astype(np.uint8)
L=lum(up.astype(np.float32))
sk=quant(L,24,176,oS,9,.95); idx=sk.copy()
eq=quant(L,30,215,oE,6); idx[eyes]=eq[eyes]
hsv=cv2.cvtColor(up,cv2.COLOR_BGR2HSV); tooth=(hsv[...,1]<105)&(L>125)&(y5>300)&(y5<355)&(x5>400)&(x5<600)
idx[tooth]=quant(L,90,205,oT,3)[tooth]
ci=quant(L,18,112,oC,6)
# ---------- Teile
P={}
def part(n,m,im=idx): a=np.where(m,im,0).astype(np.uint8); P[n]=a
earcut=r2(500,225)>158**2
earL=g&(x5<362)&(y5<310)&(r2(505,225)>146**2); earR=g&(x5>640)&(y5<310)&(r2(495,225)>146**2)
head=g&(y5<408)&~(earcut&(y5<305)&((x5<348)|(x5>652)))
part('ohrL',earL);part('ohrR',earR);part('kopf',head)
armL=pm([(300,400),(382,408),(378,470),(372,548),(345,600),(330,650),(322,900),(200,900),(230,600)])&g&(y5>408)
armR=pm([(700,400),(612,408),(622,470),(628,548),(655,600),(668,650),(676,900),(800,900),(770,600)])&g&(y5>408)
part('oberL',armL&(y5<642));part('unterL',armL&(y5>612));part('oberR',armR&(y5<642));part('unterR',armR&(y5>612))
torso=g&(y5>385)&(x5>352)&(x5<648)&~(armL&(y5>505))&~(armR&(y5>505))&~((y5<420)&((x5<430)|(x5>570)))
t=np.where(torso,idx,0).astype(np.uint8)
def stretch(a,row5,n5,col=None): # Teil an einer Kante verlaengern, damit unter dem Nachbarteil nie eine Luecke entsteht
    r=int(row5*U/5); n=int(n5*U/5)
    if n<0: a[r+n:r]=np.where(a[r+n:r]==0,a[r],a[r+n:r])
    else: a[r:r+n]=np.where(a[r:r+n]==0,a[r-1],a[r:r+n])
stretch(t,722,60);P['rumpf']=t
P['schurz']=np.where(cloth,ci,0).astype(np.uint8)
for n,m in(('beinL',legL),('beinR',legR)):
    a=np.where(m,idx,0).astype(np.uint8);r0=int(876*U/5);v=1 if n=='beinL' else -1
    for i in range(1,int(110*U/5)):                       # Oberschenkel laeuft unter dem Schurz schraeg zur Huefte weiter
        a[r0-i]=np.roll(a[r0-i%12],int(v*i*.45))
    a[:r0-int(105*U/5)]=0;P[n]=a
# Lider
lid=np.zeros_like(idx)
for x in(410,586):
    m=r2(x,238)<47**2; lid[m]=oS+5; lid[m&(y5<215)]=oS+6; lid[m&(abs(y5-250-((x5-x)/14)**2*-1)<7)]=oS
P['lid']=lid
HALB=lid.copy();HALB[y5>232]=0;HALB[(HALB>0)&(y5>222)]=oS;P['lidhalb']=HALB
# ---------- Bionik: Unterarm und Unterschenkel, sitzt auf denselben Gelenken wie das Fleisch
def zeichne(fn):
    a=np.zeros_like(idx);fn(lambda pts,c:cv2.fillPoly(a,[(np.array(pts)*U/5).round().astype(int)],int(c)),lambda x,y,r,c:cv2.circle(a,(int(x*U/5),int(y*U/5)),int(r*U/5),int(c),-1));return a
def bioarm(sg,ex,ey,wx,wy):
    def f(p,c):
        d=np.array([wx-ex,wy-ey],float);l=np.hypot(*d);d/=l;q=np.array([-d[1],d[0]])
        A=lambda s,t:tuple(np.array([ex,ey])+d*s*l+q*t)
        def rohr(s0,s1,b,cs): 
            p([A(s0,-b-5),A(s1,-b-5),A(s1,b+5),A(s0,b+5)],oM)
            n=len(cs)
            for i,k in enumerate(cs): p([A(s0+.02,-b+2*b*i/n),A(s1-.02,-b+2*b*i/n),A(s1-.02,-b+2*b*(i+1)/n),A(s0+.02,-b+2*b*(i+1)/n)],k)
        M=oM;hell=[M+4,M+5,M+3,M+2] if sg<0 else [M+2,M+3,M+5,M+4]
        rohr(-.10,.98,8,hell);                                   # Kolben
        rohr(.10,.60,21,[M+3,M+4,M+3,M+2]);rohr(.66,.80,16,[oR+2,oR+1,oR])
        p([A(.22,-12),A(.34,-12),A(.34,6),A(.22,6)],oR+1)
        c(*A(.48,8),5,M+5);c(*A(.48,-10),5,M)
        c(*A(0,0),25,M);c(*A(0,0),20,M+3);c(*A(0,-4),12,M+4);c(*A(0,0),7,oG)   # Ellenbogengelenk
        c(*A(1.03,0),19,M);c(*A(1.03,0),14,M+3)
        for t in(-1,0,1): # Klaue
            p([A(1.05,t*15-9),A(1.05,t*15+9),A(1.36,t*20+8),A(1.62,t*13),A(1.36,t*20-8)],M);p([A(1.1,t*15-4),A(1.1,t*15+4),A(1.34,t*20+3),A(1.54,t*13),A(1.34,t*20-3)],M+4 if t*sg<=0 else M+3)
    return zeichne(f)
P['bio_unterL']=bioarm(-1,297,628,283,745);P['bio_unterR']=bioarm(1,703,628,717,745)
def biobein(p,c):
    M=oM
    p([(552,790),(590,790),(636,890),(588,890)],M);p([(558,790),(584,790),(628,885),(594,885)],M+2);p([(564,790),(572,790),(610,885),(600,885)],M+4)
    p([(592,930),(608,930),(608,1050),(592,1050)],M);p([(596,930),(604,930),(604,1050),(596,1050)],M+4)
    p([(612,930),(638,930),(634,1050),(608,1050)],M);p([(617,935),(633,935),(629,1045),(613,1045)],oR+1);p([(617,935),(623,935),(619,1045),(613,1045)],oR+2)
    c(614,915,31,M);c(614,915,25,M+3);c(608,908,14,M+4);c(614,915,8,oG)
    p([(578,1040),(640,1040),(706,1090),(706,1108),(572,1108)],M);p([(584,1046),(637,1046),(690,1086),(584,1086)],M+3);p([(584,1046),(637,1046),(650,1056),(584,1056)],M+5);p([(582,1092),(700,1092),(700,1102),(582,1102)],M+1)
    for x in(600,625,650): c(x,1074,5,M+1)
P['bio_beinR']=zeichne(biobein)
def mutter(p,c):
    p([(500+34*cos(i*pi/3),500+34*sin(i*pi/3)) for i in range(6)],oM);p([(500+28*cos(i*pi/3),500+28*sin(i*pi/3)) for i in range(6)],oM+4);p([(500+28*cos(i*pi/3),500+28*sin(i*pi/3)) for i in range(4)],oR+1);c(500,500,13,oM)
P['mutter']=zeichne(mutter)
# ---------- Mathe
def T(x,y): return np.array([[1,0,x],[0,1,y],[0,0,1.]])
def R(d): a=radians(d);return np.array([[cos(a),-sin(a),0],[sin(a),cos(a),0],[0,0,1.]])
def S(x,y): return np.diag([x,y,1.])
def um(px,py,rot=0,dx=0,dy=0,sx=1,sy=1): return T(px+dx,py+dy)@R(rot)@S(sx,sy)@T(-px,-py)
J=dict(hals=(99.5,79),huefte=(99.5,150),schL=(70,94),schR=(129.5,94),elL=(59.4,125.6),elR=(140.6,125.6),haL=(54,163),haR=(145,163),ohL=(70,48),ohR=(130,48),beL=(78,170),beR=(122,170))
D=dict(x=0,y=0,rot=0,hock=0,neig=0,atem=0,kopf=0,kx=0,ky=0,ohrL=0,ohrR=0,aL=0,uL=0,aR=0,uR=0,bLy=0,bRy=0,bLx=0,bRx=0,welle=0,wamp=1.5,schwung=0,lid=0,wurf=None,px=99.5,py=GY)
KANTE=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))
def bild(pose,zw,zh,sc,bio=(),nur=None,anker=6):
    """zw/zh Zelle, sc = Zielpunkte je Quellpunkt, nur='bionik' liefert nur diese Ebene (verdeckt durch den Koerper bleibt verdeckt)."""
    p={**D,**pose};w,h=zw*SS,zh*SS;can=np.zeros((h,w),np.uint8);lay=np.zeros((h,w),np.uint8)
    V=S(SS*sc,SS*sc);V=T(w/2,(zh-anker)*SS)@V@T(-CX,-GY)
    B=um(p['px'],p['py'],p['rot'],p['x'],p['y'])
    k=p['hock'];HU=B@T(0,k)
    TO_=HU@um(*J['huefte'],p['neig'],0,0,1+p['atem']*.012,1+p['atem']*.012)
    KO=TO_@um(*J['hals'],p['kopf'],p['kx'],p['ky'])
    def mal(n,M,eb=0,rand=None):
        a=P[n]
        A=(V@M@S(1/U,1/U))[:2]
        q=cv2.warpAffine(a,A,(w,h),flags=cv2.INTER_NEAREST)
        if rand is not None: # dunkle Kante nur weg vom Gelenk
            m=(q>0).astype(np.uint8);d=cv2.dilate(m,KANTE).astype(bool)&(m==0);j=(V@M@np.array([*rand,1]))[:2];Y,X=np.mgrid[0:h,0:w]
            d&=((X-j[0])**2+(Y-j[1])**2)>(17*sc*SS)**2; can[d]=o0;lay[d]=eb
        can[q>0]=q[q>0];lay[q>0]=eb
    for s,b in(('L','beL'),('R','beR')):
        n='bein'+s;e=0
        if n in bio:n,e='bio_'+n,1
        ly=p['b'+s+'y'];top=170+k+0; bot=GY+ly   # Bein spannt sich zwischen Huefte und Fuss
        sy=(bot-top)/(GY-170); mal(n,B@T(p['b'+s+'x'],0)@T(0,bot)@S(1,max(.25,sy))@T(0,-GY),e)
    mal('ohrL',KO@um(*J['ohL'],p['ohrL']));mal('ohrR',KO@um(*J['ohR'],p['ohrR']))
    mal('rumpf',TO_)
    # Schurz: Zeilen wandern als Welle nach unten, oben fest am Bund
    a=P['schurz'];z=np.arange(a.shape[0])/U;f=np.clip((z-148)/52,0,1);dx=(f*p['wamp']*np.sin(p['welle']-f*2.6)+f*f*p['schwung'])*U
    mx=(np.arange(a.shape[1])[None]-dx[:,None]).astype(np.float32);my=np.repeat(np.arange(a.shape[0],dtype=np.float32)[:,None],a.shape[1],1)
    P['_s']=cv2.remap(a,mx,my,cv2.INTER_NEAREST);mal('_s',HU@um(*J['huefte'],p['neig']*.4))
    mal('kopf',KO)
    if p['lid']: mal('lid' if p['lid']==1 else 'lidhalb',KO)
    if p['wurf'] and p['wurf']!='hand': mal('mutter',T(*p['wurf'])@S(1.5,1.5)@T(-100,-100))
    G={}
    for s in'LR':
        O=TO_@um(*J['sch'+s],p['a'+s]);N=O@um(*J['el'+s],p['u'+s]);n='unter'+s;e=0
        if n in bio:n,e='bio_'+n,1
        if e: mal('ober'+s,O,0,J['sch'+s]);mal(n,N,1,J['el'+s])
        else: mal(n,N,0,J['el'+s]);mal('ober'+s,O,0,J['sch'+s])
        G['hand'+s]=N@np.array([*J['ha'+s],1]);G['schulter'+s]=O@np.array([*J['sch'+s],1]);G['ellbogen'+s]=N@np.array([*J['el'+s],1])
        if p['wurf']=='hand' and s=='R': q=G['handR'];mal('mutter',T(q[0],q[1])@S(1.5,1.5)@T(-100,-100))
    for n,q,M in(('kopf',(99.5,18),KO),('hals',J['hals'],KO),('brust',(99.5,110),TO_),('huefte',J['huefte'],HU)): G[n]=M@np.array([*q,1])
    # ---- Abstimmung 64 Proben je Punkt
    N=48;b=can.reshape(zh,SS,zw,SS).transpose(0,2,1,3).reshape(zh,zw,-1);z=np.stack([(b==i).sum(-1) for i in range(N)],-1)
    v=z.astype(float);v[...,0]=0;v[...,oT+1:oT+3]*=1.5;v[...,oE+4:oE+6]*=1.15;v[...,oE]*=1.25;v[...,oG]*=2
    out=v.argmax(-1).astype(np.uint8);voll=z[...,0]<32;out[~voll]=0
    m=voll.astype(np.uint8);d=cv2.dilate(m,np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))-m;out[d==1]=o0
    lb=(lay.reshape(zh,SS,zw,SS).transpose(0,2,1,3).reshape(zh,zw,-1).sum(-1)>=20)
    if nur=='bionik':
        q=lb&voll; q=q|(cv2.dilate(q.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool)&(out==o0));out=np.where(q,out,0)
    pt={n:[round(float((V@q)[0]/SS),1),round(float((V@q)[1]/SS),1)] for n,q in G.items()}
    return out,pt
def rgba(ix,skin='gruen'):
    pal=np.array(palette(skin)+[(0,0,0)]*60,np.uint8)[ix];return np.dstack([pal,np.where(ix>0,255,0).astype(np.uint8)])
# ---------- Posen
def idle(n):
    r=[]
    for i in range(n):
        t=2*pi*i/n;r.append(dict(atem=1.6*sin(t),hock=1+sin(t+pi)*1.0,ky=-1.3*sin(t-.7),kopf=1.2*sin(t-1),ohrL=5*sin(t-1.5),ohrR=-5*sin(t-1.5),aL=2.5+2.5*sin(t-.6),aR=-2.5-2.5*sin(t-.6),uL=2*sin(t-1.2),uR=-2*sin(t-1.2),welle=t,wamp=3.2))
    return r
def gehen():
    r=[]
    for i in range(6):
        t=2*pi*i/6;s=sin(t);r.append(dict(hock=1.5+1.5*cos(2*t),rot=2.5*s,x=1.5*s,bLy=-11*max(0,s),bRy=-11*max(0,-s),bLx=-1*max(0,s),bRx=1*max(0,-s),kopf=-3*s,ky=-1.5*cos(2*t-.6),ohrL=7*cos(2*t-1.2),ohrR=-7*cos(2*t-1.2),aL=5-10*s,uL=-14*max(0,s),aR=-5-10*s,uR=14*max(0,-s),welle=t,wamp=4,schwung=-5*s))
    return r
nah=[dict(hock=2,neig=-5,aR=-22,uR=-25,kopf=-2,ohrL=-4,ohrR=2,aL=6,x=-1),
 dict(hock=6,neig=-11,x=0,aR=-105,uR=-60,aL=14,uL=-20,kopf=5,ohrL=6,ohrR=9,schwung=-4),
 dict(hock=3,neig=1,x=-2,aR=-122,uR=-14,aL=10,uL=-30,ohrL=6,ohrR=-6,schwung=-7),
 dict(hock=8,neig=11,x=-7,aR=-74,uR=48,aL=30,uL=-25,kopf=-5,ohrL=15,ohrR=-12,schwung=6,bRx=5),
 dict(hock=7,neig=9,x=-6,aR=-42,uR=30,aL=22,uL=-12,kopf=-4,ohrL=5,ohrR=-8,schwung=8,bRx=4),
 dict(hock=2,neig=3,x=-1,aR=-14,uR=6,aL=8,kopf=-1,ohrL=-3,ohrR=0,schwung=2)]
fern=[dict(hock=2,neig=-4,aR=-18,uR=-40,wurf='hand',aL=6,x=-3),
 dict(hock=6,neig=-11,x=0,aR=-112,uR=-62,wurf='hand',aL=26,uL=-10,kopf=6,ohrL=6,ohrR=8,schwung=-4),
 dict(hock=4,neig=-3,x=-2,aR=-138,uR=-10,wurf='hand',aL=22,uL=-20,kopf=2,ohrL=3,ohrR=-3),
 dict(hock=5,neig=9,x=-7,aR=-92,uR=42,wurf=(176,70),aL=14,uL=-25,kopf=-4,ohrL=13,ohrR=-14,schwung=6,bRx=4),
 dict(hock=5,neig=7,x=-5,aR=-45,uR=30,aL=12,kopf=-3,ohrL=4,ohrR=-6,schwung=7,bRx=3),
 dict(hock=2,neig=2,x=-1,aR=-12,uR=4,aL=6,kopf=-1,ohrL=-3,ohrR=1,schwung=2)]
treff=[dict(hock=4,neig=-10,x=5,kopf=-9,aL=22,uL=20,aR=-34,uR=20,ohrL=24,ohrR=6,lid=1,schwung=9),
 dict(hock=3,neig=-5,x=2,kopf=-3,aL=12,uL=8,aR=-14,uR=-8,ohrL=4,ohrR=-2,lid=2,schwung=-3)]
tod=[dict(hock=4,neig=-10,x=5,kopf=-9,aL=24,uL=20,aR=-36,uR=18,ohrL=20,ohrR=14,lid=2,schwung=8),
 dict(hock=16,neig=5,kopf=8,x=-3,aL=10,aR=-10,uL=-6,uR=6,ohrL=-10,ohrR=-14,lid=2,schwung=3),
 dict(hock=27,neig=9,kopf=10,x=-10,aL=16,aR=-4,ohrL=-12,ohrR=-18,lid=1,schwung=6),
 dict(hock=27,rot=42,x=-60,y=-4,neig=8,kopf=9,px=120,aL=36,aR=30,uR=25,ohrL=6,ohrR=60,lid=1,schwung=-8),
 dict(hock=30,rot=82,x=-107,y=-18,neig=4,kopf=4,px=122,aL=12,aR=8,uR=12,ohrL=-20,ohrR=72,lid=1,schwung=-10),
 dict(hock=30,rot=88,x=-107,y=-14,neig=2,kopf=1,px=122,aL=2,aR=8,uR=10,ohrL=-26,ohrR=76,lid=1,schwung=-2)]
ANIM=[('idle',idle(4),4),('walk',gehen(),9),('melee',nah,10),('ranged',fern,10),('hit',treff,8),('death',tod,8)]
def tama(n=24):
    r=idle(n)
    for i in(15,18):r[i]['lid']=2
    for i in(16,17):r[i]['lid']=1
    for i,o in((5,14),(6,-9),(7,5)):r[i]['ohrR']+=o   # Ohr zuckt
    return r

def zelle(pose,zw,zh,sc,bio=()):
    """Rendert mit Ueberbreite und schiebt die Figur nur so weit, dass sie mit 1 px Rand in die Zelle passt."""
    ex=zw//2;ey=zh//4;o,pt=bild(pose,zw+2*ex,zh+ey,sc,bio,anker=6*zh//128+ey)
    ys,xs=np.where(o>0);x0,x1,y1=xs.min()-ex,xs.max()-ex,ys.max()
    assert x1-x0<=zw-3,('zu breit',x1-x0)
    dx=max(0,1-x0) or min(0,zw-2-x1);dy=min(0,zh-2-y1)
    A=np.zeros((zh,zw),np.uint8);A[:]=o[-dy:-dy+zh,ex-dx:ex-dx+zw]
    assert (A>0).sum()==(o>0).sum(),'abgeschnitten'
    return A,{k:[round(v[0]-ex+dx,1),round(v[1]+dy,1)] for k,v in pt.items()},(int(dx),int(dy))
