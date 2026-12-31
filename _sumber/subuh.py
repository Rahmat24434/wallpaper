# Wallpaper "Subuh di Sungai": pegunungan berkabut, hutan Kalimantan, jukung. python3 wp.py <skala> <keluar.png>
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
sc=float(sys.argv[1]); W,H=int(2160*sc),int(4800*sc); R=np.random.default_rng(11); SS=2
def hx(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)],float)/255
def up(a,w,h): return np.asarray(Image.fromarray(a.astype('f4')).resize((w,h),Image.BICUBIC))
def fbm(w,h,nx,ny,o,seed):
    r=np.random.default_rng(seed); t=np.zeros((h,w),'f4'); a=1; s=0
    for k in range(o):
        t+=a*up(r.random((max(2,ny*2**k)+3,max(2,nx*2**k)+3)),w,h); s+=a; a*=.5
    t/=s; return np.clip((t-t.min())/(t.max()-t.min()),0,1)
def lin(n,o,seed,rough=.5):
    r=np.random.default_rng(seed); x=np.linspace(0,1,n); t=np.zeros(n); a=1
    for k in range(o):
        m=3*2**k+2; p=r.random(m); xi=x*(m-1); i=np.minimum(xi.astype(int),m-2); f=xi-i; f=f*f*(3-2*f); t+=a*(p[i]*(1-f)+p[i+1]*f); a*=rough
    return (t-t.min())/(t.max()-t.min())
Y=np.linspace(0,1,H)[:,None]; X=np.linspace(0,1,W)[None,:]
# langit
st=[(0,'#0b2733'),(.16,'#12404c'),(.33,'#2f7072'),(.45,'#8fae95'),(.53,'#f0d3a0'),(.60,'#fbe3b8'),(1,'#fbe3b8')]
img=np.stack([np.interp(Y[:,0],[s[0] for s in st],[hx(s[1])[c] for s in st]) for c in range(3)],-1)[:,None,:].repeat(W,1)
sx,sy=.63,.487; d=np.sqrt((X-sx)**2+((Y-sy)*H/W)**2)
sun=hx('#fff1cf')
for rad,a in((.62,.30),(.32,.34),(.17,.30)): g=(a*np.exp(-(d/rad)**2*2))[...,None]; img=img*(1-g)+hx('#ffd58c')*g
m=(1/(1+np.exp((d-.092)*W/2.2)))[...,None]; img=img*(1-m)+sun*m
# awan tipis
c=fbm(W,H,2,34,5,3); c=np.clip((c-.52)*3,0,1)*np.exp(-((Y-.36)/.11)**2); c=c[...,None]*.42; img=img*(1-c)+hx('#f6cf9b')*c
# bintang
n=170; xs=R.random(n)*W; ys=(R.random(n)**1.5)*.27*H
s=Image.new('L',(W,H)); D=ImageDraw.Draw(s)
for x,y in zip(xs,ys): r=(.9+R.random()**4*2.6)*sc; D.ellipse((x-r,y-r,x+r,y+r),fill=int(70+R.random()*150))
g=np.asarray(s,'f4')[...,None]/255*np.clip(1-Y/.29,0,1)[...,None]; img=img*(1-g)+hx('#fff6e0')*g
HOR=.655
def crown(D,x,y,w,r,k):  # tajuk pohon dari gumpalan daun
    for _ in range(k):
        a=r.random()*2*np.pi; q=r.random()**.5; px=x+np.cos(a)*q*w; py=y+np.sin(a)*q*w*.42-(1-q)*w*.18; s=w*(.05+r.random()*.12); D.ellipse((px-s,py-s*.75,px+s,py+s*.75),fill=255)
def tree(D,x,y,h,r,k=130):
    lean=(r.random()-.5)*h*.1; tw=max(1.2,h*.016); D.polygon([(x-tw*1.5,y+h*.1),(x+tw*1.5,y+h*.1),(x+lean+tw*.6,y-h*.86),(x+lean-tw*.6,y-h*.86)],fill=255)
    kind=r.random(); w=h*(.2+r.random()*.14)
    for j in range(5):
        a=(j-2)/2*w*.8; D.line((x+lean*.75,y-h*.68,x+lean+a,y-h*(.9+r.random()*.07)),fill=255,width=max(1,int(tw*.7)))
    crown(D,x+lean,y-h*.95,w,r,k)
    if kind>.45: crown(D,x+lean+w*(.7 if kind>.7 else -.7),y-h*.78,w*.5,r,k//2)
def layer(base,amp,seed,o,rough,tr,th,tk):
    w,h=W*SS,int(H*.34)*SS; top=base-.24; l=(lin(w,o,seed,rough)-.5)*amp; yy=(base-l-top)*H*SS
    M=Image.new('L',(w,h)); D=ImageDraw.Draw(M); D.polygon([(0,h)]+[(i,yy[i]) for i in range(0,w,3)]+[(w,yy[-1]),(w,h)],fill=255); r=np.random.default_rng(seed+50)
    if th:
        for i in range(0,w,max(2,int(th*W*SS*.10))): s=th*W*SS*(.10+r.random()*.16); D.ellipse((i-s,yy[i]-s*.8,i+s,yy[i]+s),fill=255)   # tekstur tajuk
        for _ in range(tr): i=int(r.random()*(w-1)); tree(D,i,yy[i],th*W*SS*(.45+r.random()**2*.75),r,tk)
    M=np.asarray(M.resize((W,h//SS),Image.LANCZOS),'f4')/255; F=np.zeros((H,W),'f4'); t=int(top*H); e=min(H,t+M.shape[0]); F[t:e]=M[:e-t]; F[e:]=1; return F
Ls=[(.545,.075,21,7,.52,0,0,0,'#a9b796','#f4d9a8'),(.572,.060,5,7,.5,0,0,0,'#7f9f8b','#ecd2a2'),(.598,.045,33,6,.5,120,.028,30,'#4f7f79','#dcc89c'),(.622,.034,8,6,.5,70,.06,60,'#2b5d60','#b9bb95'),(.645,.022,14,5,.5,42,.125,150,'#133f47','#6f978a')]
for q,(b,a,s,o,ro,tr,th,tk,c1,c2) in enumerate(Ls):
    F=layer(b,a,s,o,ro,tr,th,tk)[...,None]; dep=np.clip((Y-(b-a*.55))/(.05+.014*q),0,1)**1.3
    n=fbm(W,H,3,26,4,60+q); mist=np.clip(dep*(.55+.75*n),0,1)[...,None]*(.95-.09*q)
    col=hx(c1)*(1-mist)+hx(c2)*mist; lit=(np.exp(-((X-sx)/.30)**2)*.16)[...,None]*(1-q*.14); col=col*(1-lit)+hx('#ffdf9e')*lit; img=img*(1-F)+col*F
# burung enggang jauh
B=Image.new('L',(W*SS,H*SS//2)); D=ImageDraw.Draw(B)
for bx,by,s,f in((.30,.395,.038,.9),(.375,.408,.029,.45),(.225,.418,.025,.75)):
    x,y,s=bx*W*SS,by*H*SS,s*W*SS
    P=lambda L:[(x+u*s,y+v*s) for u,v in L]
    D.polygon(P([(-.62,.05),(-.2,-.07),(.25,-.09),(.55,-.05),(.80,.02),(.56,.03),(.25,.09),(-.2,.08),(-.66,.13)]),fill=255); D.polygon(P([(.44,-.06),(.52,-.13),(.67,-.05)]),fill=255)
    D.polygon(P([(-.12,-.02),(.22,-.04),(.06,-.62*f-.12),(-.22,-.98*f),(-.36,-.92*f),(-.30,-.5*f)]),fill=255); D.polygon(P([(.02,-.02),(.26,-.04),(.34,-.55*f-.1),(.20,-.84*f),(.08,-.8*f)]),fill=255)
B=np.asarray(B.resize((W,H//2),Image.LANCZOS),'f4')/255*.86; img[:H//2]=img[:H//2]*(1-B[...,None])+hx('#1d4a50')*B[...,None]
# air: pantulan dengan riak
h0=int(HOR*H); hw=H-h0; v=np.arange(hw)/hw; per=1/(v+.045); rng=np.random.default_rng(4)
rip=np.zeros((hw,W),'f4'); xx=np.linspace(0,1,W)
for k in range(26):
    f=rng.uniform(5,60); a=rng.uniform(-3,3); ph=rng.random()*6.28; rip+=np.sin(ph+per[:,None]*f*.9+ xx[None,:]*a*(2+12*v[:,None]))/(1+f*.03)
rip/=rip.std(); soft=fbm(W,hw,3,30,4,91)
src=h0-1-(v[:,None]*hw*.60*np.ones((1,W)))-rip*(3+46*v[:,None])*sc*1.1; src=np.clip(src,0,h0-1).astype(int); xi=np.clip(np.arange(W)[None,:]+rip*(2+16*v[:,None])*sc,0,W-1).astype(int)
wat=img[src,xi]; dk=np.clip(.10+v*1.02,0,.90)[:,None,None]; wat=wat*(1-dk)+hx('#0a2a33')*dk
gl=np.exp(-((X-sx)/(.055+.16*v[:,None]))**2)*np.clip(rip-.35,0,1.6)/1.6*np.exp(-v[:,None]*2.6)*.95; wat=wat*(1-gl[...,None])+hx('#ffe2a4')*gl[...,None]
mm=(np.exp(-v*17)[:,None]*(.62+.5*soft)).clip(0,.92)[...,None]; wat=wat*(1-mm)+hx('#a9bda0')*mm; img[h0:]=wat
k=int(.012*H); a=np.exp(-((np.arange(-3*k,3*k))/k)**2)[:,None]*(.55+.4*fbm(W,6*k,4,2,3,77)); z=img[h0-3*k:h0+3*k]; img[h0-3*k:h0+3*k]=z*(1-a[...,None]*.75)+hx('#c9cda4')*a[...,None]*.75
# jukung, pendayung bertanggui, lampu
cx,cy,u=.36*W,.727*H,.20*W; S2=3; bw,bh=int(u*2.6),int(u*1.5); J=Image.new('L',(bw*S2,bh*S2)); D=ImageDraw.Draw(J); o=(bw*S2/2,bh*S2*.72); q=u*S2
P=lambda L:[(o[0]+a*q,o[1]+b*q) for a,b in L]
t=np.linspace(-1,1,60); D.polygon(P([(a,-.055-.15*abs(a)**3.2) for a in t]+[(a*.97,.085-.235*abs(a)**2.6) for a in t[::-1]]),fill=255)
D.polygon(P([(-.52,-.04),(-.50,-.27),(-.43,-.36),(-.33,-.36),(-.27,-.27),(-.18,-.05)]),fill=255)   # badan
D.polygon(P([(-.42,-.40),(-.35,-.40),(-.34,-.34),(-.43,-.34)]),fill=255); D.ellipse((*P([(-.435,-.49)])[0],*P([(-.335,-.37)])[0]),fill=255); D.polygon(P([(-.62,-.415),(-.50,-.475),(-.385,-.535),(-.27,-.475),(-.15,-.415),(-.27,-.402),(-.5,-.402)]),fill=255)   # kepala, tanggui
D.line(P([(-.45,-.31),(-.30,-.20),(-.17,-.23)]),fill=255,width=int(q*.045)); D.line(P([(-.40,-.30),(-.27,-.34),(-.15,-.37)]),fill=255,width=int(q*.04))
D.line(P([(-.13,-.50),(-.20,.15)]),fill=255,width=int(q*.018)); D.polygon(P([(-.192,.05),(-.165,.06),(-.175,.24),(-.20,.27),(-.225,.24)]),fill=255)
for a,s in((.12,.075),(.24,.085),(.36,.07),(.18,.06),(.30,.06)): D.ellipse((*P([(a-s,-.10-s*1.25)])[0],*P([(a+s,-.10+s*.7)])[0]),fill=255)   # muatan
D.line(P([(.60,-.08),(.60,-.40)]),fill=255,width=int(q*.014)); D.line(P([(.60,-.40),(.66,-.40)]),fill=255,width=int(q*.012)); D.rounded_rectangle((*P([(.635,-.385)])[0],*P([(.685,-.31)])[0]),int(q*.01),fill=255)
J=np.asarray(J.resize((bw,bh),Image.LANCZOS),'f4')/255; x0,y0=int(cx-bw/2),int(cy-bh*.72); wl=int(bh*.72+.045*u)
A=J.copy(); A[wl:]=0; rf=np.zeros_like(J); L=bh-wl
z=img[y0:y0+bh,x0:x0+bw]
ho=int(u*.95); zz=img[y0+wl:y0+wl+ho,x0:x0+bw]; rr=(np.arange(ho)*.62).astype(int); sh=np.clip(np.arange(bw)[None,:]+(np.sin(np.arange(ho)/ (7*sc+1))*5+np.sin(np.arange(ho)/(3.1*sc+1))*3)[:,None]*sc*2*np.linspace(.4,2.2,ho)[:,None],0,bw-1).astype(int)
rf=J[np.clip(wl-rr,0,bh-1)[:,None],sh]*np.linspace(.8,.0,ho)[:,None]; img[y0+wl:y0+wl+ho,x0:x0+bw]=zz*(1-rf[...,None])+hx('#0a2a33')*rf[...,None]
img[y0:y0+bh,x0:x0+bw]=z*(1-A[...,None])+hx('#0a252d')*A[...,None]
lx,ly=(cx+.66*u)/W,(cy-.347*u)/H; d=np.sqrt((X-lx)**2+((Y-ly)*H/W)**2)
for rad,a in((.10,.40),(.035,.65),(.0085,1.)): g=np.clip(a*np.exp(-(d/rad)**2),0,1)[...,None]; img=img*(1-g)+hx('#ffb347' if rad>.02 else '#fff0c4')*g
yy=(Y-(cy+.05*u)/H); g=np.where(yy>0,np.exp(-yy/.035)*np.exp(-((X-lx)/(.008+yy.clip(0)*.35))**2),0); g[h0:]*=np.clip(.45+.6*rip,0,1.2); g=np.clip(g*.85,0,1)[...,None]; img=img*(1-g)+hx('#ffbe5c')*g
# daun pakis di sudut bawah (bingkai)
M=Image.new('L',(W*SS,H*SS//2)); D=ImageDraw.Draw(M); r=np.random.default_rng(6); oy=H*SS//2
def frond(x,y,ang,L,bend,wd):
    N=46; px,py=x,y; a=ang
    for i in range(N):
        a+=bend/N; nx,ny=px+np.cos(a)*L/N,py+np.sin(a)*L/N; D.line((px,py,nx,ny),fill=255,width=max(2,int(L*.007*(1-i/N)+2)))
        t=i/N; l=L*wd*np.sin(np.pi*min(1,t*.93+.07))**.8
        for sd in(-1,1):
            b=a+sd*(1.15-.35*t); tx,ty=nx+np.cos(b)*l,ny+np.sin(b)*l+l*.10; b2=b+np.pi/2; w=min(L*.0085,l*.075); mx,my=(nx*.55+tx*.45),(ny*.55+ty*.45); D.polygon([(nx,ny),(mx+np.cos(b2)*w,my+np.sin(b2)*w),(tx,ty),(mx-np.cos(b2)*w,my-np.sin(b2)*w)],fill=255)
        px,py=nx,ny
w=W*SS
for x,y,a,L,b,wd in((-.05,1.0,-1.25,.62,.75,.20),(-.06,.98,-.80,.60,.70,.19),(.02,1.03,-1.55,.46,-.35,.2),(-.08,.90,-1.0,.42,.9,.2),(.06,1.04,-.75,.42,.6,.2),(1.07,.99,-2.05,.50,-.8,.20),(1.09,.95,-2.5,.40,-.6,.19),(1.0,1.04,-1.8,.36,-.5,.2)):
    frond(x*w,oy-(1-y)*w,a,L*w,b,wd)
M=np.asarray(M.resize((W,H//2),Image.LANCZOS),'f4')/255; t=H-H//2; f=M[...,None]*.96; yy=np.linspace(0,1,H//2)[:,None,None]; col=hx('#0d3a40')*(1-yy)+hx('#051a20')*yy; img[t:]=img[t:]*(1-f)+col*f
# penyelesaian: vinyet, butir halus supaya gradasi tidak bergaris
vg=(1-.20*np.clip(((X-.5)/.5)**2*.6+((Y-.5)/.5)**4*.6,0,1))[...,None]; img=img*vg
img+=np.random.default_rng(1).normal(0,.0075,(H,W,1)); Image.fromarray((np.clip(img,0,1)*255+.5).astype('u1')).save(sys.argv[2],optimize=True); print(W,H)
