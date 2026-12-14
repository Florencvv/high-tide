"""Hand-built wind towers, lantern regatta, aqueduct spillway and waterwheels."""
from forms import *
from flight import curve
import math
rr=random.Random(926)
u=rr.uniform
teal='0081a5';copper='b74a20';timber='703c20'
def A(obj,p,s,c,m=0,r=None,group=70):add(obj,p,s,c,m,r,group)
def B(a,b,r,c,group=70):rod(a,b,r,c,0,group)
def mass(x,y,z,r):
    A('cyl',(x,y,z-.57),(r,r,.67),'eece93',28)
    for i in range(25):
        a=tau*i/25
        w=rr.uniform(.41,.89)
        A('reefstone',(x+.59*r*cos(a),y+.59*r*sin(a),z-r*.33),(r*.442,r*.45,r*w),'e1a270',27)
        p=x+.9*r*cos(a);q=y+.9*r*sin(a)
        A('plants',(p,q,z+.022),(.95,.83,.73),rr.choice(greens),25)
        for k in range(rr.randint(1,5)):
            height=k*.32
            A('leaves',(p+.59*cos(a),q+.59*sin(a),z-height),(.44,.42,.49),'3e7531',25)
            A('bracts',(p+.79*cos(a),q+.79*sin(a),z-height),(.32,.33,.31),rr.choice(pinks),25)
        if i%4==0:A('cypress',(p,q,z+1.29),(.45,.41,2.1),'167859',25)
    for k in range(3):A('ring',(x,y,z-1.-k*.39),(1.04*r,1.04*r,1.19),gold,1)
    A('spire',(x,y,z-r*.86),(.51*r,.51*r,r*.742),teal,32,(pi,0,0))
    A('orb',(x,y,z-r*1.63),.43,gold,1)
def windmill(x,y,z,i):
    tint=rr.choice([teal,'0766b0','db3d29'])
    mass(x,y,z,4.81)
    A('pot',(x,y,z+3.99),(1.82,1.82,3.98),ivory,28,(pi,0,0))
    A('spire',(x,y,z+9.47),(2.31,2.31,1.68),tint,32)
    for j in range(22):
        a=j*tau/22
        for h,r in [(1.81,2.35),(4.97,2.08),(6.92,1.934)]:
            if j%2==0:
                p=np.array([x+r*sin(a),y+r*cos(a),z+h])
                A('box',p,(.207,.083,.49),ink,30,(0,0,-a))
                A('box',p+[0,0,-.52],(.29,.18,.069),tint,28,(0,0,-a))
                A('half',p+[0,0,.49],(.24,1.,.28),gold,1,(0,0,-a))
            A('post',(x+2.6*sin(a),y+2.6*cos(a),z+3.75),(.047,.047,.61),timber)
        A('post',(x+2.12*sin(a),y+2.12*cos(a),z+7.61),(.041,.041,.44),tint)
    for r,h,c in [(2.42,.4,tint),(2.65,3.18,ivory),(2.63,4.34,timber),(2.16,7.19,tint),(2.27,8.0,gold)]:
        A('ring',(x,y,z+h),(r,r,1.71),c,1 if c==gold else 28)
    A('ball',(x,y,z+11.21),.19,gold,1)
    g=71+i
    for j in range(8):
        a=tau*j/8
        d=np.array([sin(a),0,cos(a)])
        q=np.array([cos(a),0,-sin(a)])
        B(d*.16,d*5.26,.048,timber,g)
        B(d*1.68+q*.18,d*5.+q*1.25,.031,timber,g)
        for k in range(11):
            h=1.62+k*.31
            w=(h-1.)*.143
            A('box',d*h+q*w,(w,.035,.16),tint if k in [1,9] else ivory,33,(0,a,0),g)
            if k%3==0:B(d*h,d*h+q*(2.*w),.023,gold,g)
        A('ball',d*5.22,.087,gold,1,None,g)
    A('ball',(0,0,0),.47,tint,32,None,g)
    A('ball',(0,.39,0),.22,gold,1,None,g)
mills=[(28.,113.,28.67),(43.,103.,27.),(18.9,98.,24.12),(33.5,83.,23.),(11.,89.,25.64),(-8.,74.,24.),(-23.,91.,19.),(57.,67.,20.)]
for i,p in enumerate(mills):windmill(*p,i)
def balloon(j):
    shade=rr.choice(['e33724','fa7149','0bb9b2','0068a9','de2f5b'])
    def panel(a,b):
        ang=tau*a
        r=np.sin(pi*b)**.53*(.85+.36*b)*(1.+.022*np.cos(ang*16))
        return np.cos(ang)*r,np.sin(ang)*r,(b-.5)*2.65
    if not j:grid('balloon',128,44,panel)
    g=80+j
    A('balloon',(0,0,0),1.,shade,46,None,g)
    for z,r in [(-1.11,.45),(-.83,.721),(.866,.918),(1.277,.31)]:
        A('wire',(0,0,z),r,gold,1,None,g)
    for k in range(8):
        a=k*tau/8
        B((.27*sin(a),.27*cos(a),-1.85),(.56*sin(a),.56*cos(a),-1.02),.007,timber,g)
    A('pot',(0,0,-1.92),(.21,.21,.188),timber,31,None,g)
    A('post',(0,0,-1.74),(.27,.27,.031),gold,1,None,g)
    A('spire',(0,0,-1.36),(.086,.086,.2),'ff8e27',39,None,g)
fleet=[(45.,119.,39.,2.1),(26.,109.,41.,2.93),(16.,80.,44.2,2.14),(14.,65.,32.,2.95),(4.,78.,26.,2.04),(-5.,48.,19.,3.8)]
fleet+=[(u(-42,66),u(14,62),u(17,42),u(1.37,3.93)) for j in range(19)]
for j in range(len(fleet)):balloon(j)
def basin():
    def curtain(u0,v):
        x=(u0-.5)*7.6
        return x,41.01+2.77*np.sqrt(v)+.83*v+.088*np.sin(78*u0)*v,-.04-v*10.1
    grid('spill',103,62,curtain)
    A('spill',(0,0,0),1,'62ffff',47,None,111)
    for i in range(430):
        A('bud',(u(-4.3,4.3),u(44.,45.23),u(-10.2,-9.6)),u(.047,.189),ivory,48,None,111)
    for i in range(420):
        A('bud',(u(-3.74,3.74),u(0,1),u(0,1)),u(.016,.073),ivory,49,None,111)
    for s in (-1,1):
        for i in range(8):
            x=s*(4.77+i*3.08)
            h=u(-5.,1.)
            for j in range(12):
                z=h+u(-2.,1.5)
                p=x+u(-1.73,1.73);q=u(42.,44.2)
                A('reefstone',(p,q,z-6),(u(.65,1.5),1.37,6.),'e29862',27,None,111)
                A('plants',(p,q,z),(.91,.96,.78),rr.choice(greens),25,None,111)
                for k in range(rr.randint(1,7)):
                    A('leaves',(p,q+.94,z-.64*k),(.61,.51,.76),'2d864b',25,None,111)
                    A('bracts',(p,q+1.34,z-.64*k),.412,rr.choice(pinks),25,None,111)
        g=112 if s==1 else 113
        for h in [-.44,.44]:
            for r in [2.67,3.,3.66]:A('ring',(0,h,0),(r,r,1.96),timber if r!=3. else gold,1,(pi/2,0,0),g)
        for i in range(24):
            a=tau*i/24
            q=np.array([sin(a),0,cos(a)])
            B(q*.22,q*3.58,.092,timber,g)
            A('box',q*3.55,(.084,.72,.44),copper,31,(0,a,0),g)
            A('ball',q*2.7+[0,.49,0],.118,gold,1,None,g)
        A('ball',(0,0,0),.63,gold,1,None,g)
basin()
def moving(t,models,solid,T):
    if 34.18<t<54.45:
        models[70]=np.eye(4);solid.append(70)
        for i,(x,y,z) in enumerate(mills):
            models[71+i]=T([x,y+2.62,z+6.85],rot(0,t*(.56+.07*i),0))
            solid.append(71+i)
        for j,(x,y,z,size) in enumerate(fleet):
            models[80+j]=T([x+1.16*sin(t*.71+j),y+1.1*cos(t*.46+j),z+.85*sin(t*.61+j)],rot(.086*sin(t+j),.067*cos(t*.8+j),.16*t)*size)
            solid.append(80+j)
    if 52.3<t<65.4:
        models[114]=np.eye(4);solid.append(114)
    if 33.9<t<56:
        models[111]=np.eye(4)
        models[112]=T([8.41,46.,-5.8],rot(0,.52*t,0))
        models[113]=T([-8.41,46.,-5.8],rot(0,-.52*t,0))
        solid.extend((111,112,113))
def cliffside():
    # Terrace foundations on the far side of the windmill run.
    for j in range(13):
        y=50+7.8*j
        x=47.8+6*sin(j*.7+1.6)
        height=8.31+6.6*sin(j*.64+.9)
        for k in range(8):
            w=u(-4,4);dx=u(2.,6.)
            h=height-u(.6,5.)
            A('reefstone',(x+dx,y+w,-10),(u(3.2,6.8),u(3.,6.),10+h),'db9769',27)
            A('plants',(x+dx,y+w,h-.47),(1.39,1.31,1.71),rr.choice(greens),25)
    for s in (-1,1):
        for j in range(26):
            x=s*(23.+u(4,21));y=u(-12,39)
            h=u(-5,5)
            A('reefstone',(x,y,-11.),(7.,8.,12+h),'d6966b',27)
            for k in range(8):
                A('plants',(x+u(-3.,3.),y+u(-3.,3.),h),u(1.47,3.8),rr.choice(greens),25)
        for k in range(38):
            x=s*(4.+.55*k)
            z=u(1.3,4.)
            A('plants',(x,42.1,z-1.6),(.62,.85,.98),rr.choice(greens),25,group=111)
            A('bracts',(x,42.61,z-1.6),(.51,.56,.61),rr.choice(pinks),25,group=111)
        for i in range(2):
            x=s*(4.+i*.72)
            A('cyl',(x,43,-5.),(.39,.39,5.81),ivory,28,group=111)
            for z in range(-9,2,2):A('cyl',(x,43,z),(.46,.46,.12),gold,1,group=111)
    for i in range(22):
        for s in [-1,1]:
            x=3.46*s;y=4.8+i*1.6
            if x<0 and abs(y-19.86)<1.17:continue
            A('ball',(x,y,.78),(.074,.074,.113),gold,50,group=114)
            A('ring',(x,y,.76),.112,gold,50,group=114)
    for j in range(70):
        # Paper lanterns on either bank rise as the returning koi passes.
        x=(1 if j%2==0 else -1)*u(2.4,3.73);y=u(.3,37.)
        if x<0 and abs(y-19.86)<1.4:y+=3.21
        p=np.array([x,y,.014])
        A('ball',p,(.137,.137,.2),rr.choice(['ff9831','fff6e6','ff6821']),51,group=114)
        for s in [-1,1]:
            A('post',p+[0,0,s*.164],(.081,.081,.021),gold,52,group=114)
cliffside()
