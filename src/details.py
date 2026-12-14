"""Architectural millwork, salt-weathered seaside roofs and planted terraces."""
from forms import *
import math
rnd=random.Random(741)
u=rnd.uniform
def foliage(name,count,flowers=False,spruce=False):
    verts=[];idx=[]
    for i in range(count):
        a=u(0,tau);e=u(-.91,1.)
        r=u(.54,1.08)
        dr=math.sqrt(1.-e*e)
        origin=np.array([cos(a)*dr,sin(a)*dr,e])*r
        if spruce:origin[:2]*=(1.-e*.73)*.86
        # Gathered three-bract flowers and almond shaped leaves.
        for j in range(3 if flowers else 1):
            b=a+j*2.094
            m=rot(u(-.67,.61)+e*.63,u(-.91,.91),b-1.57)
            size=u(.16,.33) if count>50 else u(.19,.42)
            if flowers:size*=1.24
            if spruce:size*=1.15
            points=[(0,-.52,0),(.57,.05,.11),(.34,1.1,.16),(0,1.58,-.06),(-.39,1.03,.22),(-.59,.07,.08),(0,.48,.34)]
            if flowers:points=[(0,-.37,0),(.6,.11,.14),(.8,.81,.48),(.18,1.27,.44),(-.6,.89,.73),(-.56,.03,.19),(0,.6,.23)]
            k=len(verts)
            for ii,p in enumerate(points):
                n=m@np.array([p[0],.07,1.])+origin*.65
                verts.append([*(origin+m@np.array(p)*size),*n,(.5+.45*e),rnd.random()])
            for j in range(6):idx.extend([k+j,k+(j+1)%6,k+6])
    shapes[name]=(np.array(verts,'f'),idx)
foliage('plants',116)
foliage('leaves',34)
foliage('cypress',146,spruce=True)
foliage('bracts',23,True)
def make_rock(u,v):
    a=tau*u
    r=np.sin(pi*v)**.44*(.94+.095*np.cos(a*4.+v*3)+.043*np.sin(a*7.+v*9))
    return np.sin(a)*r,np.cos(a)*r,(v-.5)*2+.075*np.sin(a*4.)*r
grid('reefstone',13,8,make_rock,True)
def more_plants():
    # Keep a dense shaded core beneath leaf sprays. Replace distant proxy bushes.
    old=batches[(0,'bud')]
    retain=[]
    for a in old:
        p=a[:3,3]
        x,y,z=p
        s=np.linalg.norm(a[:3,:3],axis=0)
        if int(a[3,3])==7:
            if min(s)<.12:continue
            if max(s)>1.43 and z< -9.1:continue
            sh='plants' if max(s)>1.06 else 'leaves'
            if a[3,0]>.84 and a[3,1]<.69:sh='bracts'
            clr=a[3,:3]*np.array([.88,.9,.72]) if sh!='bracts' else a[3,:3]
            add(sh,p,s*.95,clr,25,(0,0,u(0,tau)))
            if max(s)>.9:
                add('bud',p,s*.72,np.array(clr)*.58,26)
        elif int(a[3,3])==0 and z< -3 and max(s)>.45:
            add('reefstone',p,s,a[3,:3],27,(0,0,u(-.45,.45)))
        else:retain.append(a)
    batches[(0,'bud')]=retain
    for side in (-1,1):
        for j in range(52):
            y=u(44,149);x=side*(21+6*sin((y-50)/7.8*.7+1.6*side)+u(2.,21.))
            z=-10+max(0.,abs(x)-23)*.71
            ht=u(3.2,8.2)
            add('cypress',(x,y,z+ht*.7),(ht*.135,ht*.135,ht*.87),rnd.choice(['155647','2f6849','288052']),25)
        for i in range(12):
            y=4.2+i*3.13
            add('plants',(side*4.44,y,1.01),(.49,.51,.76),rnd.choice(['298257','739b32']),25)
            for j in range(8):
                add('bracts',(side*u(4.,4.7),y+u(-.35,.35),u(1.13,1.78)),u(.08,.174),rnd.choice(pinks),25)
def vine(p,span,drop,ang=0):
    x,y,z=p
    m=rot(0,0,ang)
    length=max(4,int(span*4))
    c=rnd.choice(['de0755','ef2367','ee326d','f95489','fa485c'])
    for i in range(length):
        a=(i/length-.5)*span
        d=drop*(.24+.78*rnd.random()**2)
        for j in range(int(d*3)+1):
            v=j*.283
            pos=m@np.array([a+.11*sin(v*4+i),-.12+u(-.09,.09),-v+u(-.15,.15)])+p
            rad=u(.17,.335)*(1-.32*v/d)
            add('leaves',pos,(rad,rad,rad*1.25),rnd.choice(['236b3a','409633','72a930','156044']),25)
            if rnd.random()>.3:
                pos+=m@np.array([u(-.14,.14),-.13,u(-.11,.11)])
                add('bracts',pos,rad*u(.53,.87),rnd.choice([c,c,c,'ff8c96']),25)
def roofworks():
    # Raised clay ridges on every pitched roof
    for a in list(batches[(0,'box')]):
        if int(a[3,3])!=11:continue
        pos=a[:3,3]
        s=np.linalg.norm(a[:3,:3],axis=0);m=a[:3,:3]/s
        w,d,h=s
        for x in np.arange(-w,w,.242):
            add('post',pos+m@[x,0,h],(.064,.061,d+.024),a[3,:3]*u(.89,1.06),11,m@rot(pi/2,0,0))
    for y in (14,33):
        vine((0,y-1.62,4.84),8.,1.)
        for side in (-1,1):
            vine((side*3.81,y-1.35,3.55),1.,2.2)
        for j in range(21):
            a=pi*(j+.5)/21
            add('box',(3.99*cos(a),y-1.455,1.4+2.86*sin(a)),(.194,.098,.195),rnd.choice(['ffddab','efbf82','f3cf96','fae9c2']),28,(0,-a,0))
    for side in (-1,1):
        for i in range(8):
            y=2+i*5.25
            vine((side*5.78,y+u(-1.6,1.6),u(4.4,6.1)),u(2.,4.),u(1.4,3.23),-side*pi/2)
            for j in range(8):
                x=side*3.784;Y=i*5+j*.625
                for m in range(2):
                    add('box',(x,Y+.31*m,.104+.248*m),(.075,.303,.117),rnd.choice(['ecc498','fce5b2','dfb480','fff4db']),28)
                if j%3==0:
                    add('box',(side*3.77,Y,.489),(.15,.83,.078),'0a7698',29)
        for i in range(13):
            y=50+7.8*i
            x=side*(19.81+6*sin(i*.7+1.6*side))
            vine((x,y,-6.45),u(2.4,5.),u(.68,2.4),-side*pi/2)
def capitals():
    for s in (-1,1):
        for i in range(8):
            y=4.52+i*5.25
            x=s*5.88
            add('cyl',(x,y,1.93),(.18,.18,1.57),'ffd9a1',28)
            for h in [.66,.77,3.14,3.25]:
                add('cyl',(x,y,h),(.25,.25,.057),'f5d399',28)
            for h in range(10):
                add('box',(s*5.92,y,3.65+h*.33),(.164,.29 if h%2 else .41,.155),'f8d7aa',28)
    for i in range(48):
        a=i*tau/48;z=18.41
        add('post',(3.82*cos(a),115+3.82*sin(a),17.81),(.088,.09,.43),gold,1,(0,.47,a))
        add('ring',(3.52*cos(a),115+3.52*sin(a),19.16),(.304,.362,.68),gold,1,(pi/2,0,a-pi/2))
        if i%2==0:
            add('spire',(3.54*cos(a),115+3.54*sin(a),20.03),(.106,.106,.29),gold,1)
    for z,r in [(-2.,3.52),(1.72,3.13),(5.97,2.77),(10.19,2.45),(14.86,3.4),(17.96,3.56)]:
        for i in range(46):
            a=tau*i/46
            add('box',(r*cos(a),115+r*sin(a),z),(.057,r*.061,.154),rnd.choice(['02608a','f6b145','ffe6c3']),29,(0,0,a))
        for dz in [-.23,.23]:add('ring',(0,115,z+dz),(r,r,1.65),gold,1)
more_plants()
roofworks()
capitals()
for y in (14,33):
    for side in (-1,1):
        for i in range(7):
            add('box',(side*4.06,y,.113+i*.217),(.45,1.56,.105),rnd.choice(['fcdbad','f3cf96','f9e3be']),28)
        for z in (.42,1.39,1.57):
            add('box',(side*4.06,y,z),(.53,1.63,.081),ivory,28)

def acropolis():
    # Fragmented dolomite spires supporting columns and hanging gardens.
    for sign in (-1,1):
        for i in range(3):
            y=169+i*14;x=sign*(27+14*i)
            ht=17+i*8
            for k in range(25):
                a=tau*k/25
                rad=u(6.7,11.3)
                pt=(x+cos(a)*rad,y+sin(a)*rad)
                h=ht-u(0,7.)
                add('reefstone',(*pt,-13),(u(3.,7.),u(3.,6.),h+15),'c69770',27,(0,0,a))
                add('plants',(*pt,h+1.47),(2.87,2.1,1.52),rnd.choice(greens),25)
                add('cypress',(*pt,h+3.),(.83,.86,u(2.,5.4)),rnd.choice(greens),25)
            add('cyl',(x,y,-11),(9.,8.7,ht+11.),'d19768',27)
            add('rod',(x,y,ht),(8.44,8.48,.61),'f3c488',28)
            for k in range(22):
                a=tau*k/22
                q=x+6.6*cos(a);v=y+6.6*sin(a)
                add('post',(q,v,ht+3.46),(.29,.29,3.35),ivory,28)
                for z in [1.,5.98,6.53]:add('post',(q,v,ht+z),(.47,.47,.23),gold,1)
            for r,z in [(7.52,6.8),(7.81,7.38),(7.63,7.87)]:
                add('rod',(x,y,ht+z),(r,r,.31),ivory,28)
            add('orb',(x,y,ht+8),(6.92,6.92,6.4),'098dc7',32)
            add('spire',(x,y,ht+15.2),(.46,.46,2.),gold,1)
            for j in range(18):
                add('cyl',(x-3+.34*j,y-9.2+u(-.35,.35),ht*.5-5.),(u(.16,.4),.38,ht*.5+5.33),'ffffff',35)
            vine((x,y-8,ht+6.66),8.4,2.22)
    for i in range(-2,3):
        x=i*10.;y=163.
        add('arch',(x,y,-3),(4.5,1.6,6),ivory,28)
        for s in (-1,1):
            add('spandrel',(x,y+1.6*s,-3.),(4.5,1,6.),ivory,28)
            add('half',(x,y+1.67*s,-3.),(4.46,2.,5.83),'ffb261',28)
            add('box',(x+5*s,y,-4.),(.57,1.63,7.32),ivory,28)
        add('box',(x,y,3.62),(5.,1.76,.66),'f1c48b',28)
        vine((x,y-1.83,4.14),9.2,2.32)
        for k in range(11):add('post',(x-5+k,y-1.48,4.88),(.103,.103,.75),ivory)
        add('box',(x,y-1.48,5.63),(5.,.16,.135),ivory)
    for i in range(42):
        a=u(.03,3.09)
        r=u(43.,125.)
        ht=u(4.6,20.)
        x=r*cos(a);y=157.+r*sin(a)
        add('reefstone',(x,y,-12.),(ht*.7,ht*.61,ht),'a7704b',27)
        for j in range(9):
            add('plants',(x+u(-.24,.24)*ht,y+u(-.27,.27)*ht,ht-12.),(ht*.19,ht*.19,ht*.14),rnd.choice(greens),25)
def gallery():
    for k in range(16):
        a=k*tau/16
        b=np.array([sin(a),cos(a),0])
        t=np.array([cos(a),-sin(a),0])
        for z,r in [(-1.,3.46),(3.3,3.04),(7.7,2.68),(11.9,2.41),(16.6,2.44)]:
            p=np.array([0,115,z])+b*r
            for s in [-1,1]:
                add('post',p+t*s*.25,(.057,.057,.866),ivory,28)
                add('box',p+[0,0,s*.799],(.34,.176,.052),ivory,28,(0,0,-a))
            add('half',p+[0,0,.81],(.265,1.,.345),gold,1,(0,0,-a))
            add('box',p+b*.041,(.174,.071,.76),'2388af',30,(0,0,-a))
            add('box',p+b*.137,(.017,.026,.81),gold,1,(0,0,-a))
            for h in [-.44,0,.44]:
                add('box',p+b*.134+[0,0,h],(.19,.035,.021),ivory,28,(0,0,-a))
            if k%2==0 and z<14:vine(tuple(p-[0,0,.93]),.79,1.23,pi-a)
    for i in range(75):
        y=u(79,106)
        x=rnd.choice([-1,1])*u(4.1,12.)
        for k in range(8):
            add('leaves',(x+u(-.65,.65),y+u(-.58,.58),u(-15.27,-14.53)),(.37,.45,u(.42,1.02)),rnd.choice(['517734','c85f5f','268760','df5842']),25)
acropolis()
gallery()
