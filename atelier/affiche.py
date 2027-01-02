"""Décors de l'écran titre, peints en pixels avec trame de Bayer : « Version Or » (640x270) et menu (480x200)."""
import numpy as np, math, sys; from PIL import Image
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
hx=lambda s:np.array([int(s[i:i+2],16) for i in (1,3,5)],float)
def toile(W,H): y,x=np.mgrid[0:H,0:W]; return x.astype(float),y.astype(float),np.tile(B4,(H//4+1,W//4+1))[:H,:W]
def rampe(v,cols,T,f=1): n=len(cols)-1; i=np.clip(np.floor(np.clip(v,0,1)*n+.5+T*f),0,n).astype(int); return np.array([hx(c) for c in cols])[i]
def bruit(x,seed,o=5,f=.01):
    r=np.random.default_rng(seed); s=np.zeros_like(x); a=1
    for k in range(o): p=r.random(512); u=x*f*2**k; i=np.floor(u).astype(int); t=u-i; t=t*t*(3-2*t); s+=a*(p[i%512]*(1-t)+p[(i+1)%512]*t); a*=.5
    return s/2
def b2(x,y,seed,f=.02,o=4):
    r=np.random.default_rng(seed); s=np.zeros_like(x); a=1
    for k in range(o): p=r.random((128,128)); u,v=x*f*2**k,y*f*2**k; i,j=np.floor(u).astype(int),np.floor(v).astype(int); t,q=u-i,v-j; t,q=t*t*(3-2*t),q*q*(3-2*q); g=lambda a_,b_:p[b_%128,a_%128]; s+=a*((g(i,j)*(1-t)+g(i+1,j)*t)*(1-q)+(g(i,j+1)*(1-t)+g(i+1,j+1)*t)*q); a*=.5
    return s/1.9
def sapin(im,x,y,h,cols,r):
    for k in range(h):
        w=int((k%max(4,h//4)+2)*.5+k*.28)
        for d in range(-w,w+1):
            X,Y=int(x+d),int(y-h+k)
            if 0<=X<im.shape[1] and 0<=Y<im.shape[0]: im[Y,X]=hx(cols[0 if d<-w*.3 else 1 if d<w*.4 else 2])
def or_():
    W,H=640,270; x,y,T=toile(W,H); cx,cy=320,118; d=np.hypot(x-cx,(y-cy)); a=np.arctan2(y-cy,x-cx)
    v=1-d/360+.1*np.cos(a*22+np.sin(d*.02)*.4)*np.clip(d/90,0,1)*np.clip(1.5-d/300,0,1); im=rampe(v,['#3a0c20','#601428','#8c2420','#b84818','#dc7818','#f0a428','#f8cc50','#fce890','#fff8d8'],T)
    im[d<52]=hx('#fffbe8'); m=(d>=52)&(d<56); im[m]=hx('#fff0a8')
    # anneaux de lumière
    for r_,w in ((86,1.2),(92,.7),(132,1)): m=(abs(d-r_)<w)&(np.cos(a*24)>-.6); im[m]=hx('#fff0b0')
    for k,(yy,s,C) in enumerate(((168,3,['#7a2420','#a84420','#d87c28','#f4b848','#fce08c']),(196,8,['#5c1828','#8a3020','#bc5820','#e89430','#f8cc60']),(226,5,['#380c24','#5c1828','#8c3020','#c86420','#f0a838']))):
        n=b2(x+k*200,y*1.9,s,.018); top=yy-46*(bruit(x,s,4,.012)-.5)*2-10*np.abs(np.sin(x*.045+k*2)); m=y>top; c=rampe(np.clip(1-(y-top)/46,0,1)*.75+n*.45-.12,C,T); im[m]=c[m]
    # piton rocheux où se tient la créature
    top=214+np.abs(x-320)**1.55*.016-7*bruit(x,21,5,.05)*2+7; m=(y>top); n=b2(x,y*.7,9,.06,4); c=rampe(.62-(y-top)/70+(n-.5)*.9+np.where((x-320)<0,.1,-.08),['#1c0818','#341024','#5a2024','#8a4020','#c87828','#f4bc50'],T); im[m]=c[m]; e=(y>top)&(y<top+2); im[e]=hx('#fce08c')
    return im
def chateau(im,x0,y0,k,C):
    H,W=im.shape[:2]
    def bloc(x,y,w,h,t=0):
        for j in range(int(h)):
            for i in range(int(w)):
                X,Y=int(x+i),int(y-h+j)
                if 0<=X<W and 0<=Y<H: u=i/w; im[Y,X]=hx(C[0] if u<.3 else C[1] if u<.7 else C[2]); (j%5==4 and (i+j//5*3)%6==0) and im.__setitem__((Y,X),hx(C[2]))
        for i in range(0,int(w),3):
            X,Y=int(x+i),int(y-h-1)
            if 0<=X<W-1 and t==0: im[Y,X:X+2]=hx(C[0])
    def toit(x,y,w,h):
        for j in range(int(h)):
            q=w/2*(j/h)
            for i in np.arange(-q,q+1): X,Y=int(x+i),int(y-h+j); im[Y,X]=hx(C[3] if i<-q*.2 else C[4] if i<q*.5 else C[5])
        im[int(y-h-5):int(y-h),int(x)]=hx(C[5]); im[int(y-h-5):int(y-h-3),int(x)+1:int(x)+4]=hx('#f8d048')
    for dx,w,h,th in ((-26,9,30,15),(22,9,34,16),(-12,11,46,20),(8,10,54,22)): bloc(x0+dx*k,y0,w*k,h*k,1); toit(x0+(dx+w/2)*k,y0-h*k,(w+5)*k,th*k)
    bloc(x0-28*k,y0,60*k,20*k); bloc(x0-3*k,y0,12*k,30*k,1); toit(x0+3*k,y0-30*k,17*k,14*k)
    for dx,dy in ((-8,30),(11,38),(-23,18),(25,22),(2,22)): X,Y=int(x0+dx*k),int(y0-dy*k); im[Y-2:Y+1,X:X+2]=hx('#fff0a0')
    X,Y=int(x0+1*k),int(y0); im[Y-int(9*k):Y,X:X+int(5*k)]=hx('#402838')
def menu():
    W,H=480,200; x,y,T=toile(W,H); hz=118; im=rampe(1-y/hz,['#ffe8a8','#ffc080','#f88c78','#c85c88','#8848a0','#503898','#28287c','#181858'],T); sx,sy=330,100
    d=np.hypot(x-sx,y-sy); g=np.clip(1-np.hypot(x-sx,(y-sy)*1.7)/105,0,1)*.9; L=rampe(g,['#f88c78','#ffb878','#ffdc90','#fff4c0'],T); m=(g+T*.5>.35)&(y<hz); im[m]=L[m]; im[d<15]=hx('#fffbe0')
    r=np.random.default_rng(4)
    for _ in range(70): X,Y=int(r.integers(0,W)),int(r.random()**1.6*62); im[Y,X]=hx('#fff8e0' if r.random()<.6 else '#c8b0f0')
    for s,yy,A,C in ((11,40,15,['#a85890','#e07890','#ffa890','#ffd0a0']),(14,66,13,['#c86888','#f89088','#ffc098','#ffe8b8'])):
        n=b2(x,y*3.2,s,.014,5); q=np.exp(-((y-yy)/A)**2); v=n*q*1.9-.62; m=v+T*.16>.12; c=rampe(v*1.5,C,T); im[m]=c[m]
    for s,b,A,f,C in ((2,hz-2,44,.016,['#a85c98','#c87898','#e898a0']),(7,hz,28,.024,['#6c4490','#885498','#a86ca0'])):
        t=b-A*np.clip(bruit(x,s,5,f)*1.7-.55,0,1); m=(y>t)&(y<hz); gr=np.gradient(t,axis=1); c=rampe(.5+gr*.5-(y-t)*.006,C,T); im[m]=c[m]
    m=y>=hz; w=rampe(.95-(y-hz)/62+.2*np.exp(-((x-sx)/46)**2)+.1*np.sin(y*2.1+np.sin(x*.11+y)*2),['#282870','#383c90','#5858b0','#9868b0','#e89098','#ffd098'],T); im[m]=w[m]
    # collines
    for s,b,A,C,f in ((31,132,16,['#1c4858','#28685c','#40906030'[:7],'#70b868'],.018),(37,152,12,['#143c48','#1c5c4c','#2c8450','#58b054','#98d868'],.013)):
        t=b-A*(bruit(x,s,3,f)*2-1)-(14*np.exp(-((x-385)/80)**2) if s==31 else 0)+(np.clip(1-x/210,0,1)*(-9)); n=b2(x,y*1.6,s+1,.07); v=.85-(y-t)/34+(n-.5)*.7; m=(y>t)&(y>0); c=rampe(v,C,T); im[m]=c[m]; e=(y>t)&(y<t+1.2); im[e]=hx(C[-1])
        if s==31:
            tt=t[0]; chateau(im,392,tt[392]+3,1,['#f8e4c8','#d8b0a8','#9c7898','#5878d0','#3c50a8','#2c3880'])
            for _ in range(46): X=int(r.integers(0,W)); abs(X-392)>40 and sapin(im,X,tt[X]+4+r.integers(0,9),int(r.integers(9,17)),['#3c8858','#246850','#184850'],r)
    # pré du premier plan
    t=163-5*(bruit(x,51,3,.02)*2-1); n=b2(x,y,52,.11); v=.72-(y-t)/60+(n-.5)*.75; m=y>t; c=rampe(v,['#103830','#185838','#28803c','#4cac44','#88d450'],T); im[m]=c[m]; e=(y>t)&(y<t+1.3); im[e]=hx('#c8f078')
    for _ in range(420): X=int(r.integers(1,W-2)); Y=int(t[0][X]+r.random()**.8*(H-t[0][X]-3)); q=hx(r.choice(['#98e058','#1c6038','#68c448'])); Y<H-2 and (im.__setitem__((Y,X),q),im.__setitem__((Y-1,X+int(r.integers(-1,2))),q))
    for _ in range(60):
        X=int(r.integers(2,W-3)); Y=int(t[0][X]+4+r.random()*(H-t[0][X]-8)); c_=hx(r.choice(['#f8f0f8','#f8a0c0','#f8d850','#b8a0f8'])); 
        for a_,b_ in ((0,-1),(0,1),(1,0),(-1,0)): im[Y+b_,X+a_]=c_
        im[Y,X]=hx('#f8c030')
    return im
def scene(ciel, hz, astre, cretes, sol, seed=1, nuages=None, etoiles=0, eau=None, arbres=None, pyr=None):
    W,H=520,216; x,y,T=toile(W,H); im=rampe(1-y/hz,ciel,T); r=np.random.default_rng(seed)
    for _ in range(etoiles): X,Y=int(r.integers(0,W)),int(r.random()**1.4*hz*.8); im[Y,X]=hx('#fffbe8' if r.random()<.5 else '#a8b8f0'); r.random()<.1 and im.__setitem__((Y,min(W-1,X+1)),hx('#c8d0f8'))
    if astre: ax,ay,R,c1,c2=astre; d=np.hypot(x-ax,(y-ay)*1.25); g=np.clip(1-d/(R*6),0,1); m=(g*.9+T*.5>.42)&(y<hz); im[m]=im[m]*.55+hx(c2)*.45; d=np.hypot(x-ax,y-ay); im[d<R]=hx(c1); m=(d<R)&(np.hypot(x-ax-R*.3,y-ay+R*.25)>R*.95); im[m]=hx(c1)*.82+hx(c2)*.18
    for s_,yy,A,C in nuages or []: n=b2(x,y*3.2,s_,.014,5); v=n*np.exp(-((y-yy)/A)**2)*1.9-.62; m=(v+T*.16>.12)&(y<hz); c=rampe(v*1.5,C,T); im[m]=c[m]
    if eau: m=y>=hz; w=rampe(.95-(y-hz)/(H-hz)+.2*np.exp(-((x-(astre[0] if astre else 260))/40)**2)+.1*np.sin(y*2.1+np.sin(x*.11+y)*2),eau,T); im[m]=w[m]
    for k,(s_,b,A,f,C) in enumerate(cretes):
        t=b-A*np.clip(bruit(x,s_,5,f)*1.7-.55,0,1); m=y>t; n=b2(x,y*1.6,s_+1,.06); gr=np.gradient(t,axis=1); c=rampe(.75+gr*.45-(y-t)/60+(n-.5)*.55,C,T); m&=(y<hz+2) if eau else True; im[m]=c[m]; e=(y>t)&(y<t+1.2)&m; im[e]=hx(C[-1])
        if arbres and k==arbres[0]:
            for _ in range(arbres[1]): X=int(r.integers(0,W)); sapin(im,X,int(t[0][X])+4+int(r.integers(0,8)),int(r.integers(arbres[2],arbres[3])),arbres[4],r)
        if pyr and k==pyr[0]:
            for px_,h_ in pyr[1]:
                for j in range(h_):
                    Y=int(t[0][px_])+4-h_+j; w=j*1.05; xs=np.arange(int(px_-w),int(px_+w)+1); xs=xs[(xs>=0)&(xs<W)]; im[Y,xs[xs<px_+w*.25]]=hx(pyr[2][0] if j%5 else pyr[2][1]); im[Y,xs[xs>=px_+w*.25]]=hx(pyr[2][2])
    if sol: s_,b,C=sol; t=b-6*(bruit(x,s_,3,.02)*2-1); n=b2(x,y,s_+1,.1); c=rampe(.7-(y-t)/62+(n-.5)*.75,C,T); m=y>t; im[m]=c[m]; e=(y>t)&(y<t+1.3); im[e]=hx(C[-1])
    return im
SC=dict(
 nuit=dict(ciel=['#3a3a78','#282860','#1a1a4a','#100f34','#080820'],hz=150,astre=(400,42,13,'#f8f4d8','#8890d0'),etoiles=150,cretes=[(61,140,40,.012,['#12122e','#1c1c44','#2a2c5c']),(62,160,26,.018,['#0a1420','#102430','#1c3c44'])],sol=(63,172,['#060c10','#0c1a1c','#16302c','#2a5040']),arbres=(1,40,14,30,['#1c4048','#102830','#081418']),seed=3),
 foret=dict(ciel=['#f8f0b0','#b8e088','#68b870','#388068','#205058'],hz=150,astre=(150,60,16,'#fffce0','#f8f8a0'),cretes=[(71,130,34,.015,['#306848','#4c9058','#78b868']),(72,158,24,.02,['#184834','#287040','#48a048'])],sol=(73,172,['#103020','#1c5430','#349044','#70c850']),arbres=(0,70,26,56,['#58a858','#2c7848','#184c38']),seed=4),
 mer=dict(ciel=['#fff0c0','#a8e8f0','#58c0e8','#3088d0','#1c58a8'],hz=104,astre=(360,40,13,'#ffffff','#f8f8d0'),nuages=[(12,34,14,['#a8d8f0','#d0f0f8','#ffffff','#ffffff'])],cretes=[(81,106,22,.02,['#3878a0','#5098b0','#80c0c0'])],sol=None,eau=['#0c2c68','#144890','#1c70b8','#38a0d8','#80d8f0','#e8fcff'],seed=5),
 desert=dict(ciel=['#ffe8b0','#ffb868','#f08050','#b84c60','#602858'],hz=150,astre=(260,84,20,'#fff8d8','#ffd070'),cretes=[(91,150,26,.01,['#a85038','#d07848','#f0a860']),(92,172,22,.014,['#98502c','#cc803c','#f0b860'])],sol=(93,182,['#7c3c24','#b06830','#dca048','#f8d880']),pyr=(0,[(130,52),(205,34),(400,66)],['#f8c878','#e0a050','#a85c38']),seed=6),
 brume=dict(ciel=['#9898b0','#70708c','#4c4c6c','#30304c','#1c1c30'],hz=150,astre=(300,50,14,'#c8c8d8','#9090a8'),nuages=[(14,60,26,['#585870','#707088','#9090a4']),(15,110,22,['#606078','#848498','#a8a8b8'])],cretes=[(61,140,40,.012,['#3c3c54','#505068','#686880']),(62,162,26,.018,['#2c2c40','#3c3c54','#54546c'])],sol=(63,176,['#1c1c2c','#2c2c40','#404058','#5c5c74']),arbres=(1,36,14,30,['#4c4c64','#38384c','#242434']),seed=3))
if __name__=='__main__':
    o=sys.argv[1]; Image.fromarray(or_().clip(0,255).astype('uint8')).save(o+'/or.webp',lossless=True,method=6); Image.fromarray(menu().clip(0,255).astype('uint8')).save(o+'/pre.webp',lossless=True,method=6)
    for k,v in SC.items(): Image.fromarray(scene(**v).clip(0,255).astype('uint8')).save(f'{o}/{k}.webp',lossless=True,method=6)
