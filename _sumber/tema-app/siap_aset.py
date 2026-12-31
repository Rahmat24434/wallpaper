import re,sys,glob,os
from fontTools.svgLib.path import parse_path
from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont
from fontTools import subset
from xml.etree import ElementTree as E
L='/home/claude/elemen-libs/node_modules/lucide-static/icons/'
G=dict(telepon='phone',kontak='user-round',pesan='message-circle',kamera='camera',galeri='image',setelan='settings',peramban='globe',jam='clock',kalender='calendar-days',kalkulator='calculator',berkas='folder',musik='music',peta='map-pin',surat='mail',toko='shopping-bag',video='circle-play',catatan='notebook-pen',perekam='mic',cuaca='cloud-sun',kesehatan='heart-pulse',dompet='wallet',kompas='compass',radio='radio',tema='palette',awan='cloud',bahasa='languages',aman='shield-check',panggilvideo='video',cari='search',sim='smartphone-nfc',unduh='download',kembali='arrow-left')
o=[]
for n,f in G.items():
    t=E.parse(L+f+'.svg').getroot(); p=RecordingPen()
    for e in t.iter():
        k=e.tag.split('}')[-1]; g=lambda a,d=0: float(e.get(a,d))
        if k=='path': d=e.get('d')
        elif k=='circle' : d=f"M{g('cx')-g('r')} {g('cy')}a{g('r')} {g('r')} 0 1 0 {2*g('r')} 0a{g('r')} {g('r')} 0 1 0 {-2*g('r')} 0z"
        elif k=='rect': x,y,w,h=g('x'),g('y'),g('width'),g('height'); r=g('rx',e.get('ry',0)); d=f"M{x+r} {y}h{w-2*r}a{r} {r} 0 0 1 {r} {r}v{h-2*r}a{r} {r} 0 0 1 {-r} {r}h{-(w-2*r)}a{r} {r} 0 0 1 {-r} {-r}v{-(h-2*r)}a{r} {r} 0 0 1 {r} {-r}z" if r else f"M{x} {y}h{w}v{h}h{-w}z"
        elif k=='line': d=f"M{g('x1')} {g('y1')}L{g('x2')} {g('y2')}"
        elif k in('polyline','polygon'): d='M'+e.get('points')+('z' if k=='polygon' else '')
        else: continue
        parse_path(d,p)
    s=[n]; F=lambda q:'%g'%round(q,2); cur=(0,0)
    for c,a in p.value:
        if c=='moveTo': s+=['M']+[F(v) for v in a[0]]; cur=a[0]
        elif c=='lineTo': s+=['L']+[F(v) for v in a[0]]; cur=a[0]
        elif c=='curveTo': s+=['C']+[F(v) for q in a for v in q]; cur=a[-1]
        elif c=='qCurveTo': q=a[0]; b=a[-1]; assert len(a)==2; s+=['C']+[F(v) for v in (cur[0]+2/3*(q[0]-cur[0]),cur[1]+2/3*(q[1]-cur[1]),b[0]+2/3*(q[0]-b[0]),b[1]+2/3*(q[1]-b[1]),*b)]; cur=b
        elif c=='closePath': s.append('Z')
    o.append(' '.join(s))
open('assets/glif.txt','w').write('\n'.join(o)); print(len(o),'glif')
FS='/home/claude/huruf-libs/node_modules/@fontsource/'
H={'bebas':('bebas-neue',400),'quicksand':('quicksand',700),'orbitron':('orbitron',700),'serif':('dm-serif-display',400),'space':('space-grotesk',500),'josefin':('josefin-sans',300),'titan':('titan-one',400),'garamond':('cormorant-garamond',500),'raleway':('raleway',200),'comfortaa':('comfortaa',600),'inter':('inter',700)}
for n,(f,w) in H.items():
    c=[x for x in glob.glob(FS+f+f'/files/*-latin-*-normal.woff2') if 'ext' not in x]; b=[x for x in c if f'-{w}-' in x] or [min(c,key=lambda x:abs(int(re.search(r'-(\d+)-normal',x)[1])-w))]
    t=TTFont(b[0]); t.flavor=None; q=subset.Options(); q.layout_features=['kern','lnum']; s=subset.Subsetter(q); s.populate(text='0123456789.: abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'); s.subset(t); t.save(f'assets/huruf/{n}.ttf')
from fontTools.varLib import instancer
for n,w in (('jakarta',600),('jakarta-tebal',800)):
    t=TTFont('/home/claude/hub/aset/plus-jakarta-sans-latin-wght-normal.woff2'); t=instancer.instantiateVariableFont(t,{'wght':w}); t.flavor=None; t.save(f'assets/huruf/{n}.ttf')
print({f:os.path.getsize(f) for f in glob.glob('assets/huruf/*')})
