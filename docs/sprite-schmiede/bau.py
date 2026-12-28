from rig import *
from PIL import Image
import os
out='/mnt/data/skruz-sprites';os.makedirs(out,exist_ok=True)
VAR={'fleisch':(),'bionik':('unterL','beinR')}
def atlas(zw,zh,sc,anim,name,skin='gruen'):
    cols=max(len(a[1]) for a in anim)
    for v,b in VAR.items():
        A=np.zeros((zh*len(anim),zw*cols),np.uint8);J={}
        for r,(n,ps,fps) in enumerate(anim):
            J[n]=dict(zeile=r,bilder=len(ps),fps=fps,gelenke=[])
            for c,p in enumerate(ps):
                o,pt,sh=zelle(p,zw,zh,sc,b);A[r*zh:(r+1)*zh,c*zw:(c+1)*zw]=o;J[n]['gelenke'].append(pt)
                if v=='fleisch' and max(map(abs,sh))>3 and zw==96: print('Schub',n,c,sh)
        u=np.unique(A);print(name,v,A.shape,'Farben',len(u)-1);assert len(u)-1<=48
        im=Image.fromarray(A,'P');pal=palette(skin);im.putpalette(sum(map(list,pal),[]));im.info['transparency']=0
        im.save(f'{out}/{name}-{v}.png',transparency=0,optimize=True)
        if v=='fleisch': json.dump(dict(zelle=[zw,zh],anker=[zw//2,zh-6*zh//128],animationen=J),open(f'{out}/{name}.json','w'),separators=(',',':'))
atlas(96,128,.475,ANIM,'skruz-kampf')
T=[('idle',tama(),10)]+[(n,p,f) for n,p,f in ANIM[1:]]
atlas(192,256,.95,T,'skruz-nah')
# Kulisse aus dem Screenshot, Figur durch Nachbarbereich ersetzt
im=cv2.imread('/mnt/data/photo.jpg')[553:1101,73:847].astype(np.float32)
x0,x1=285,490;f=np.zeros(im.shape[:2]);f[295:,x0:x1]=1;f=cv2.GaussianBlur(f,(0,0),7)[...,None]
src2=np.roll(im,205,1);im=im*(1-f)+src2*f
k=cv2.resize(im,(387,274),interpolation=cv2.INTER_AREA);cv2.imwrite('kulisse.png',k)
Image.open('kulisse.png').quantize(200,kmeans=4).save('kulisse.png',optimize=True)
# Pruefblatt
a=Image.open(out+'/skruz-kampf-bionik.png').convert('RGBA');z=Image.new('RGBA',a.size,(58,52,48,255));z.alpha_composite(a);z.resize((a.width*2,a.height*2),0).convert('RGB').save('/mnt/data/_probe_a.png')
Image.open('kulisse.png').convert('RGB').resize((774,548),0).save('/mnt/data/_probe_b.png')
