"""Draws every faceted illustration of the site into public/images.

    pip install numpy scipy shapely
    python3 scripts/illustrations.py

A shape is a silhouette plus two or three colours. facets() splits it into
triangles, runs the colours along one axis and lights it from the upper right.
Output is repeatable: each drawing starts from the same random seed.
"""
import os
import numpy as np, random, colorsys
from shapely import affinity as A
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union
from scipy.spatial import Delaunay
OUT=os.path.join(os.path.dirname(__file__),'..','public','images')
def seed(): random.seed(11); np.random.seed(11)
def hx(h):
    c=np.array([int(h[i:i+2],16) for i in (1,3,5)],float)
    if h in('#ffffff','#ffe9c9'): return c
    g=c@np.array([.3,.59,.11]); c=g+(c-g)*.62
    return c*.84+np.array([214,170,180])*.16
def limb(*ps):  # (x,y,r)
    return unary_union([unary_union([Point(a[:2]).buffer(a[2]),Point(b[:2]).buffer(b[2])]).convex_hull for a,b in zip(ps,ps[1:])])
def facets(poly,cols,step=21,amp=.34,axis=(.5,1)):
    """triangulate a silhouette; colour runs along the axis, light comes from upper right"""
    out=[]; poly=poly.simplify(1.3)
    if poly.geom_type!='Polygon': poly=max(poly.geoms,key=lambda g:g.area)
    L=poly.exterior.length; n=max(8,int(L/step))
    edge=[poly.exterior.interpolate(i*L/n) for i in range(n)]
    pts=[(p.x,p.y) for p in edge]+list(poly.exterior.coords)[:-1:4]
    x0,y0,x1,y1=poly.bounds; inner=poly.buffer(-step*.38); tries=0; ins=[]
    while tries<900:
        tries+=1; p=(random.uniform(x0,x1),random.uniform(y0,y1))
        if inner.contains(Point(p)) and all((p[0]-q[0])**2+(p[1]-q[1])**2>(step*.8)**2 for q in ins): ins.append(p)
    P=np.array(pts+ins); C=[hx(c) for c in cols]; ax=np.array(axis)/np.linalg.norm(axis)
    pr=P@ax; lo,hi=pr.min(),pr.max(); cx,cy=(x0+x1)/2,(y0+y1)/2
    # smooth silhouette underneath hides seams
    d='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in poly.exterior.coords[:-1])+'Z'
    base='#%02x%02x%02x'%tuple(int(v*.8) for v in C[len(C)//2]); out.append(f'<path d="{d}" fill="{base}"/>')
    for t in Delaunay(P).simplices:
        tri=Polygon(P[t]).intersection(poly)
        if tri.is_empty or tri.geom_type!='Polygon' or tri.area<2: continue
        c=tri.centroid; u=np.clip(((c.x*ax[0]+c.y*ax[1])-lo)/(hi-lo+1e-6)+random.uniform(-.13,.13),0,1)*(len(C)-1)
        i=min(int(u),len(C)-2) if len(C)>1 else 0
        col=C[i]*(1-(u-i))+C[i+1]*(u-i) if len(C)>1 else C[0]
        l=.55*((c.x-cx)/(x1-x0+1))-.35*((c.y-cy)/(y1-y0+1))+random.uniform(-.5,.5); l*=amp*1.15
        col=col*(1+l) if l<0 else col+(255-col)*l*.75
        f='#%02x%02x%02x'%tuple(int(v) for v in np.clip(col,0,255))
        q='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in tri.exterior.coords[:-1])+'Z'
        out.append(f'<path d="{q}" fill="{f}" stroke="{f}" stroke-width=".5"/>')
    return ''.join(out)
def shoe(a,ang,cols):
    s=Polygon([(-13,-12),(9,-14),(20,-3),(43,5),(46,15),(-15,16),(-19,2)]).buffer(2)
    from shapely import affinity as A
    m=lambda g:A.translate(A.rotate(g,ang,origin=(0,0)),a[0],a[1])
    sole=m(Polygon([(-19,12),(47,12),(44,21),(-15,21)]))
    return facets(sole,['#ffffff','#ffe9c9'],16,.12)+facets(m(s),cols,15)
def runner(j,skin,top,short,sho,hair,band,style):
    o=[]; T=lambda a,b,c,r:limb((*a,r[0]),(*b,r[1]),(*c,r[2]))
    H,S=j['hip'],j['sh']
    def leg(k,dim):
        kn,an,ang=j[k]; sk=[skin[-1],skin[-2]] if dim else skin
        o.append(shoe(an,ang,sho))
        o.append(facets(T(H,kn,an,(25,17,9.5)),sk,20,axis=(0,1)))
        calf=((kn[0]*.62+an[0]*.38)-3,kn[1]*.62+an[1]*.38)
        o.append(facets(limb((*kn,15.5),(*calf,16),(*an,9)),sk,18))
        o.append(facets(limb((*an,10.5),(an[0]*.8+kn[0]*.2,an[1]*.8+kn[1]*.2,11.5)),['#ffffff','#ffd23f'],14,.15))
        m=(H[0]*.4+kn[0]*.6,H[1]*.4+kn[1]*.6)
        o.append(facets(limb((*H,30),(*m,27)),short[::-1] if dim else short,20))
    def arm(k,dim):
        e,h=j[k]; sk=[skin[-1],skin[-2]] if dim else skin
        o.append(facets(T(S,e,h,(17,11.5,8)),sk,17,axis=(1,.3)))
        o.append(facets(Point(h).buffer(12.5),sk,11))
        m=(S[0]*.5+e[0]*.5,S[1]*.5+e[1]*.5)
        o.append(facets(limb((*S,21),(*m,17.5)),top[::-1] if dim else top,16))
    arm('farm',1); leg('fleg',1)
    o.append(facets(limb((S[0]+4,S[1]-14,13),(S[0]+13,S[1]-38,12)),[skin[-1],skin[0]],14))
    ch=(S[0]*.65+H[0]*.35+5,S[1]*.65+H[1]*.35)
    leg('nleg',0)
    o.append(facets(limb((S[0],S[1]+4,27),(*ch,33),(H[0]+2,H[1]-6,27)),top,23,axis=(.3,1)))
    if style=='curl': arm('narm',0)
    hx_,hy=S[0]+20,S[1]-60
    head=Polygon([(hx_+x,hy+y) for x,y in [(-24,-22),(-8,-33),(13,-31),(24,-19),(26,-8),(36,5),(27,9),(28,16),(24,20),(23,28),(12,34),(-4,24),(-19,17),(-27,0)]]).buffer(1.5)
    if style=='long': hp=[(-5,-36),(16,-35),(24,-22),(6,-14),(-4,4),(-12,22),(-34,30),(-66,24),(-92,36),(-78,14),(-104,8),(-74,-4),(-88,-20),(-52,-18),(-30,-30)]
    elif style=='curl': hp=[(24,-20),(30,-33),(20,-44),(6,-42),(-4,-52),(-16,-43),(-30,-44),(-33,-31),(-44,-22),(-36,-10),(-40,2),(-27,8),(-18,-2),(-10,-14)]
    else: hp=[(26,-20),(34,-34),(14,-40),(-2,-50),(-10,-40),(-34,-46),(-30,-32),(-50,-26),(-34,-16),(-46,-2),(-27,2),(-16,-10)]
    hp=Polygon([(hx_+x,hy+y) for x,y in hp])
    o.append(facets(head,skin,13)); o.append(facets(hp,hair,15,.42,axis=(1,.2)))
    b=Polygon([(hx_+x,hy+y) for x,y in [(-29,-12),(26,-22),(28,-12),(-28,-1)]]); o.append(facets(b,band,14,.2))
    g=Polygon([(hx_+x,hy+y) for x,y in [(4,-9),(29,-10),(31,-1),(20,4),(8,2)]]); o.append(facets(g,['#ffd23f','#ff7a1a'],11,.3))
    if style!='curl': arm('narm',0)
    return ''.join(o)

win=dict(hip=(0,0),sh=(16,-128),nleg=((66,56),(48,150),6),fleg=((-22,92),(-112,112),62),narm=((84,-186),(112,-262)),farm=((-46,-188),(-88,-266)))
a=dict(hip=(0,0),sh=(24,-124),nleg=((78,44),(74,140),-14),fleg=((-34,86),(-128,82),78),narm=((-40,-84),(4,-26)),farm=((72,-74),(118,-122)))
c=dict(hip=(0,0),sh=(24,-124),nleg=((-22,92),(-104,128),52),fleg=((82,38),(70,134),4),narm=((60,-66),(110,-108)),farm=((-38,-92),(-20,-34)))
R=lambda x,y,s,g:f'<g transform="translate({x} {y}) scale({s})">{g}</g>'
sh=lambda x,y,w:f'<path d="M{x-w} {y}L{x-w*.3} {y-9}L{x+w*.8} {y-6}L{x+w} {y+3}L{x} {y+11}Z" fill="#1c0b52" opacity=".35"/>'

left=lambda:runner(c,['#ffb48a','#e0457b','#5b2a9d'],['#19c3d6','#2f6bff','#6a2be0'],['#ff5a36','#ffb000'],['#ffd23f','#ff5a36'],['#ff3d8b','#ff8a1f','#ffd23f'],['#ffffff','#bff4ff'],'long')
right=lambda:runner(a,['#ffd0a6','#ff7a59','#a02c8c'],['#ff3d8b','#c026d3','#5b21b6'],['#19c3d6','#2459e8'],['#7cf0e0','#19a7d6'],['#10207a','#2f6bff','#19c3d6'],['#ffd23f','#ff8a1f'],'short')
middle=lambda:runner(win,['#2fb5d8','#2358b8','#1b2a78'],['#ffd23f','#ff8a1f','#f0385a'],['#7a1fc4','#e0288c'],['#ff3d8b','#ffb000'],['#1b1464','#6a2be0','#e0288c'],['#ff5a36','#ffd23f'],'curl')
def rr(x,y,w,h,r): return box(x+r,y+r,x+w-r,y+h-r).buffer(r)
def save(n,w,h,b): open(f'{OUT}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{b}</svg>')
def shadow(x,y,w,c='#29244f'): return f'<path d="M{x-w} {y}L{x-w*.3} {y-9}L{x+w*.8} {y-6}L{x+w} {y+3}L{x} {y+11}Z" fill="{c}" opacity=".25"/>'
P=['#6a2be0','#c026d3','#ff3d8b']; B=['#19c3d6','#2f6bff','#6a2be0']; O=['#ffd23f','#ff8a1f','#f0385a']; I=['#2b2a86','#1b1464','#2b2a86']; W=['#ffffff','#ffe9c9']
def avatar(cx,cy,r,skin,top,bg,hair):
    c=Point(cx,cy).buffer(r); s=r/50
    body=Point(cx,cy+58*s).buffer(40*s).intersection(c); st=max(8,17*s)
    return (facets(c,bg,st*1.25,.2)+facets(body,top,st)+facets(box(cx-9*s,cy+4*s,cx+9*s,cy+26*s),[skin[-1],skin[1]],st*.8)
      +facets(A.scale(Point(cx,cy-8*s).buffer(20*s),1,1.18),skin,st*.75)
      +facets(Polygon([(cx+x*s,cy+y*s) for x,y in [(-23,-6),(-25,-24),(-12,-37),(4,-40),(20,-34),(25,-20),(22,-6),(16,-18),(0,-22),(-14,-18)]]),hair,st*.7))
def tick(cx,cy,s,col='#ffffff'): return f'<path d="M{cx-11*s} {cy}L{cx-3*s} {cy+9*s}L{cx+13*s} {cy-10*s}" fill="none" stroke="{col}" stroke-width="{5.5*s}" stroke-linejoin="bevel"/>'
S1=['#ffd0a6','#ff7a59','#a02c8c']; S2=['#2fb5d8','#2358b8','#1b2a78']

def view(n,box_,b): open(f'{OUT}/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box_}">{b}</svg>')
# homepage: the three runners
seed(); s=sh(150,574,110)+sh(425,612,150)+sh(722,578,110)
s+=R(142,424,1.04,left())+R(728,424,1.04,right())+R(425,400,1.36,middle()); view('runners','0 -92 870 742',s)
# one runner, for the hobbies page
seed(); view('runner','-20 -40 320 420',shadow(155,358,118)+R(146,212,1,right()))
# raised arms, for the resume page
seed(); view('finish','-10 -14 310 474',shadow(152,440,118)+R(146,276,1,middle()))
# phone
seed(); g=shadow(230,596,170); ph=rr(80,20,290,566,40); g+=facets(ph,I,46,.3); g+=facets(rr(98,42,254,522,26),['#ffffff','#ffe9c9','#ffb48a'],52,.12)
for i,(a) in enumerate([(S1,B,O,P),(S2,O,P,['#ff5a36','#ffd23f']),(S1,P,B,I)]):
    y=130+i*150; g+=avatar(158,y,46,*a)
    g+=facets(rr(222,y-28,106,18,8),['#6f4678','#4c3568'],30,.16)+facets(rr(222,y+4,76,16,7),['#8f5078','#6f4678'],30,.16)
    if i<2: g+=facets(Point(194,y+32).buffer(19),B,12,.22)+tick(194,y+32,.75)
save('phone',450,620,g)
# profile badge
seed(); g=shadow(200,306,120)+avatar(200,150,124,S1,P,O,I)
ring=Point(200,150).buffer(136).difference(Point(200,150).buffer(108)).intersection(Polygon([(200,150),(20,215),(20,330),(380,330),(380,215)])); g+=facets(ring,B,22,.24)
g+=facets(Point(296,232).buffer(37),B,17,.24)+tick(296,232,1.45); save('badge',400,330,g)
# golf
seed(); g=shadow(200,306,170); hill=Polygon([(20,300),(48,262),(110,232),(190,222),(275,232),(345,258),(382,300)]).buffer(4)
g+=facets(hill,['#19c3d6','#2459e8','#6a2be0'],30,.3)+facets(A.scale(Point(196,246).buffer(26),1,.26),I,14,.2)
g+=facets(box(192,26,200,246),W,24,.12)+facets(Polygon([(200,28),(318,66),(200,112)]),O,22,.34)
g+=facets(Point(284,238).buffer(21),W,12,.2); save('golf',400,330,g)
# checklist
seed(); g=shadow(200,306,130); t=lambda q:A.rotate(q,-5,origin=(200,160)); g+=facets(t(rr(92,28,216,266,18)),['#ffffff','#ffe9c9','#ffd0a6'],38,.1)
g+=facets(t(rr(150,12,100,34,12)),I,18,.3)
for i,c in enumerate([P,O,B]):
    y=92+i*66; q=t(rr(116,y-20,40,40,9)); g+=facets(q,c,14,.26)
    if i<2: g+=tick(q.centroid.x,q.centroid.y,1)
    g+=facets(t(rr(172,y-8,[104,84,98][i],16,7)),['#8f5078','#6f4678'],24,.18)
save('list',400,330,g)
seed()
# three sheets fanned: now in front, next and later behind
g=shadow(225,316,170)
def sheet(x,y,rot,c,w=190,h=236): return A.rotate(rr(x,y,w,h,18),rot,origin=(x+w/2,y+h))
g+=facets(sheet(196,50,15,0),['#6f86d6','#2f6bff','#6a2be0'],40,.24)
g+=facets(sheet(134,44,3,0),['#c026d3','#ff3d8b'],40,.24)
f=sheet(66,52,-8,0); g+=facets(f,['#ffffff','#ffe9c9','#ffd0a6'],38,.1)
t=lambda q:A.rotate(q,-8,origin=(161,288))
for i,(c,w) in enumerate([(O,92),(P,72),(B,84)]):
    y=106+i*62; q=t(rr(90,y-19,38,38,9)); g+=facets(q,c,14,.26)
    if i==0: g+=tick(q.centroid.x,q.centroid.y,1)
    g+=facets(t(rr(142,y-8,w,16,7)),['#8f5078','#6f4678'],24,.18)
save('nownextlater',450,340,g)

# otis and leah: two people sharing one week
seed(); g=shadow(225,316,185); g+=facets(rr(48,34,354,196,20),['#ffffff','#ffe9c9','#ffd0a6'],44,.1)
g+=facets(rr(48,34,354,42,16),['#6a2be0','#c026d3','#ff3d8b'],34,.26)
for i in range(7):
    x=64+i*46.5
    for j in range(3):
        c=[None,O,None,P,None,B,None][(i*3+j*2)%7]
        g+=facets(rr(x,88+j*30,38,23,6),c or ['#ffd0a6','#e9c3c0'],18,.24 if c else .08)
g+=avatar(150,240,66,S1,P,O,I)+avatar(300,240,66,S2,O,P,['#ff5a36','#ffd23f'])
save('otis-and-leah',450,340,g)
