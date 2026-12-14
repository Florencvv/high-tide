"""Second movement. A relay of sunlight above the coast."""
from forms import *
from quest import gates
from flight import path,curve,lerp,shot
import math
random2=random.Random(2383)
rnd=random2.uniform
def hoops():
    for j in range(3):
        g=50+j
        def put(name,p,s,c,m=1,a=None):add(name,p,s,c,m,a,g)
        for radius,thickness,color,mat in [(1.291,.78,'e08a22',1),(1.222,.69,'009d99',38),(1.159,.73,'c67a28',1),(1.083,1.08,'ffdd97',39),(1.,.51,'ffbf2a',1)]:
            put('ring',(0,0,0),(radius,radius,thickness),color,mat)
        for i in range(32):
            a=i*tau/32
            s=np.array([sin(a),cos(a),0])
            r=1.35 if i%4==0 else 1.324
            put('spire',s*r,(.06,.046,.33 if i%4==0 else .134),gold,1,(-pi/2,0,-a))
            put('ball',s*1.223+[0,0,.052],.032,ivory,39)
            if i%4==0:
                put('ring',s*1.46,(.078,.151,.35),gold,1,(0,0,-a))
                put('ball',s*1.46,(.048,.107,.049),'16b6bf',38,(0,0,-a))
            if i%2==0:
                put('ball',s*.981,(.028,.051,.035),'ff9933',39,(0,0,-a))
        for s in [-1,1]:
            for n in range(4):
                put('leaf',(s*(1.59-.068*n),-.157*n,0),(.099,.32-.031*n,.024),[ivory,gold,'07c5b1',gold][n],1,(0,0,s*(-1.13-n*.31)))
hoops()
def energy():
    for j in range(3):
        add('wire',(0,0,0),(.32,.321,.76),gold,39,(pi*j/3,0,j*.69),54)
    add('orb',(0,0,0),.165,'ffce37',39,None,54)
    for i in range(8):
        a=tau*i/8
        add('spire',(.234*cos(a),0,.234*sin(a)),(.057,.041,.139),'ff9c21',39,(0,pi/2-a,0),54)
    for i in range(150):
        add('pea',(rnd(-1.,1.),rnd(-1.,1.),rnd(-1.,1.)),rnd(.008,.028),'ffde5a',40,None,54)
    # A narrow aurora behind the fins, with two independently twisting golden edges.
    for sign in (-1,1):
        for j in range(6):
            def ribbon(u,v):
                t=33.68+20.69*v
                q=path(t)
                tang=path(t+.042)-path(t-.042)
                tang/=np.linalg.norm(tang,axis=2,keepdims=True)
                x=np.cross(tang,[0,0,1.])
                x/=np.linalg.norm(x,axis=2,keepdims=True)
                z=np.cross(x,tang)
                bend=sign*(.455+.106*j+.041*np.sin(277.*v+j)+.094*np.cos(86.*v))
                radius=.013+.034*(j==2)+.044*(j==1)
                q=q+x*(bend+(u-.5)*radius)[...,None]+z*(.09*np.sin(v*99.+j*.41)-.104+.127*np.cos(128.*v+sign*.71))[...,None]
                return q[:,:,0],q[:,:,1],q[:,:,2]
            name='stream'+str(sign)+'x'+str(j)
            grid(name,1,712,ribbon)
            add(name,(0,0,0),1,['52f6ff','00e6cc','fff8a0','ffbd25','fde881','fff9e6'][j],41,None,55)
    for j in range(2):
        for i in range(560):
            a=i*.037
            add('bud',(rnd(-1,1),rnd(.01,1),rnd(.01,1)),rnd(.006,.026),'ffd245' if i%3 else '99ffff',42,None,56+j)
energy()
def ending():
    for i in range(36):
        a=i*tau/36
        n=np.array([sin(a),cos(a),0])
        for ring,r in [(0,2.52),(1,3.56)]:
            add('leaf',n*r,(.118 if ring==0 else .158,.432,.28),gold,39,(0,0,-a),60)
        add('ball',n*2.99,.052,'ffb630',39,None,60)
        if i%3==0:
            for n0 in range(16):
                # Bright points run along arcing fountain jets.
                add('pea',(a,n0/16.,.01),.043,'60ffff',44,None,61)
    for r in [1.971,2.036,3.25,3.94]:
        add('wire',(0,0,0),(r,r,1.11),gold,39,None,60)
    for i in range(625):
        add('leaf',(rnd(-1,1),rnd(0,1),rnd(0,1)),(.043,.097,.047),random2.choice(pinks+[ivory,gold]),45,(rnd(-1,1),0,rnd(-3,3)),62)
ending()
def apply(t,models,solid,T,fish):
    if t<29:return
    for j,e in enumerate(gates):
        if not e-5.7<t<e+(.84 if j==2 else .32):continue
        axis=path(e+.057)-path(e-.057)
        z=-axis/np.linalg.norm(axis)
        x=np.cross([0,0,1],z);x/=np.linalg.norm(x)
        y=np.cross(z,x)
        r=(2.51,2.92,1.33)[j]
        alpha=curve(e-5.7,e-4.9,t)
        spin=.096*(t-e)+.51*curve(e,e+.42,t)
        models[50+j]=T(path(e),np.stack([x,y,z],axis=1)@rot(0,0,spin)*(r*alpha*(1.+.72*curve(e+.02,e+.32,t)+(1.9*curve(e+.23,e+.56,t) if j==2 else 0.))))
        solid.append(50+j)
    if 31.89<t<61.98:
        # Light travels from below the whale's chin into the koi's orbit.
        center=fish+np.array([.78*sin(t*4.7),.67*cos(t*4.7),.62+.23*cos(t*4.7)])
        amp=curve(31.89,32.36,t)*(1.-curve(61.18,61.98,t))
        start=np.array([6.43*(t-31.)+6.85,135.81+.38*(t-31.),34.18+.48*sin(t*1.55)])
        weight=curve(32.16,33.85,t)
        center=lerp(start,center,weight)+np.array([0.,-1.6,1.15])*sin(weight*pi)
        amp*=1.47-.983*weight
        models[54]=T(center,rot(t*1.7,t,-.81*t)*amp)
        solid.append(54)
    if 33.71<t<56.65:
        models[55]=np.eye(4);solid.append(55)
    if 33.8<t<61.54:
        for i in (56,57):
            models[i]=models[1]
            solid.append(i)
    if t>61.43:
        alpha=curve(61.43,62.76,t)*(1.-curve(64.39,65.62,t))
        if alpha>.001:
            models[60]=T([0,0,.034],rot(0,0,t*.32)*alpha)
            models[61]=models[62]=np.eye(4)
            solid.extend([60,61,62])
