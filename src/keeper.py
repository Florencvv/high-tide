"""Coral keeper and articulated scallop. All local axes are Z up."""
from atlantis import *
from scipy.interpolate import CubicSpline
hot='ff482e'; melon='ff7959';berry='d91c53'
def K(name,p,s,c,m=70,r=None,g=130):A(name,p,s,c,m,r,g)
def keeper():
    def hood(u,v):
        a=u*tau; b=v*pi-.5*pi
        r=np.cos(b)*(1.+.22*np.sin(b)+.03*np.cos(8*a)*np.cos(b))
        return 2.26*np.sin(a)*r,-2.*np.cos(a)*r+.42*np.sin(b),np.sin(b)*2.59+.86
    grid('hood',96,60,hood)
    K('hood',(0,0,0),1.,hot)
    K('orb',(0,-.16,-.54),(2.03,1.58,1.02),hot)
    for s in (-1,1):
        for k in range(4):
            K('orb',(s*(1.79+.41*k),-.04+.27*k,.76+.19*k),(.58,.42,.71-.093*k),melon,70,(0,s*(.42+.17*k),-.4*s))
        K('orb',(s*1.,-1.42,.51),(.98,.78,1.05),hot)
        K('orb',(s*1.14,-1.937,-.105),(.54,.154,.193),berry,71,(0,-s*.06,s*.32))
        for j in range(3):K('ball',(s*(1.07+j*.145),-2.117+.046*j,-.09+.051*sin(2.*j)),(.046,.037,.05),sand,62)
        # Eye assemblies turn with the head, pupils track the visitor separately.
        g=131+int(s>0)
        K('orb',(0,0,0),(.71,.424,.776),'ffeec0',71,None,g)
        K('orb',(0,-.052,.023),(.653,.46,.704),'22143b',72,None,g)
        K('orb',(0,-.26,-.021),(.551,.302,.584),'00a4c7',72,None,g)
        K('orb',(0,-.322,.051),(.478,.293,.502),'071331',72,None,g)
        K('orb',(-.167,-.581,.272),(.158,.069,.154),ivory,62,None,g)
        K('ball',(.153,-.59,.05),(.071,.044,.074),ivory,62,None,g)
        K('orb',(.017,-.574,-.152),(.214,.046,.069),'1179bb',71,None,g)
        for k in range(4):
            a=s*(.38+.18*k)
            K('leaf',(s*(.55+.074*k),-.08,.49-.109*k),(.079,.245,.09),'761842',71,(pi/2,a,0),g)
        for k in range(8):
            a=k*.28
            K('ball',(s*(.94+.54*cos(a)), -2.046+.15*cos(a),1.26+.269*sin(a)),(.143,.113,.113),berry,70)
    for j in range(13):
        f=j/12-.5
        K('ball',(f*.56,-1.828+.057*f*f,-.315+.39*f*f),.059,'5c1e39',71)
    # A gold filigree crown and luminescent blue cabochon.
    for z,r,h in [(2.63,1.94,.83),(2.76,1.86,.51),(2.93,1.66,.47)]:
        K('ring',(0,.29,z),(r,.91*r,h),gold,61)
    for i in range(14):
        a=i*tau/14
        K('leaf',(1.72*sin(a),.31-1.55*cos(a),3.11),(.306,.651 if i%2 else .889,.224),gold,61,(1.922,0,a))
        K('orb',(1.87*sin(a),.31-1.71*cos(a),3.16+.352*(i%2==0)),.128,jade,62)
    for p,s,c,m in [((0,-1.521,2.52),(.47,.23,.601),gold,61),((0,-1.68,2.52),(.331,.22,.464),'38ffff',74)]:
        K('orb',p,s,c,m)
    for j in range(5):K('leaf',((j-2)*.24,-1.71,1.92-.093*abs(j-2)),(.122,.293,.117),'ffd374',61,(1.25,0,.2*(j-2)))
    # Eight distinct sweeps. Make a parallel frame along each arm for the suckers.
    paths=[
    [(-1.3,0,-.71),(-2.21,-.31,-.85),(-3.26,-.71,.12),(-3.8,-1.16,1.98),(-4.81,-1.64,2.51),(-5.44,-1.97,1.7),(-4.87,-2.14,1.56)],
    [(-.71,-.25,-.68),(-1.91,-1.52,-1.28),(-3.47,-2.31,-1.48),(-4.96,-2.55,-.87),(-5.15,-3.22,.19),(-4.63,-3.57,.26)],
    [(-.61,.28,-.85),(-1.5,.87,-1.98),(-3.49,.62,-2.93),(-5.,-.47,-2.87),(-5.41,-1.06,-2.13),(-4.61,-1.44,-2.22)],
    [(-.54,-.84,-.81),(-1.13,-1.81,-1.98),(-1.41,-2.98,-2.66),(-2.61,-3.68,-3.2),(-3.62,-3.81,-2.57),(-3.35,-3.91,-1.96)],
    [(.36,-.62,-.69),(.18,-1.62,-1.78),(-.65,-2.1,-2.78),(-.13,-2.57,-3.47),(.79,-2.41,-3.65),(1.34,-2.27,-3.13)],
    [(1.,.52,-.72),(2.02,.52,-1.9),(3.86,.38,-2.47),(5.3,-.24,-2.88),(5.86,-1.19,-2.),(5.1,-1.55,-1.94)],
    [(1.,-.51,-.74),(2.09,-.91,-1.26),(3.94,-1.54,-1.58),(4.97,-1.62,-.76),(5.22,-1.78,.35),(4.61,-1.96,.31)],
    [(1.,.41,-.49),(2.41,.2,-.91),(3.3,-.43,.44),(3.53,-1.19,1.58),(4.39,-1.74,2.35),(5.28,-2.07,1.69),(4.73,-2.26,1.43)]]
    for j,ps in enumerate(paths):
        path=CubicSpline(np.linspace(0,1,len(ps)),np.array(ps))
        def axis(v):
            d=path(v,1); d/=np.linalg.norm(d,axis=-1,keepdims=True)
            side=np.cross(d,[0,-1,.21])
            side/=np.linalg.norm(side,axis=-1,keepdims=True)
            face=np.cross(side,d)
            return side,face,d
        def rad(v):return .69*(1.-v)**.88+.046
        def tube(u,v):
            side,face,d=axis(v)
            a=u*tau
            q=path(v)+rad(v)[...,None]*(side*np.sin(a)[...,None]+face*np.cos(a)[...,None])
            return q[...,0],q[...,1],q[...,2]
        name='keeperArm'+str(j);grid(name,24,90,tube)
        K(name,(0,0,0),1.,hot,73)
        K('ball',ps[-1],.047,hot,70)
        for v in np.linspace(.22,.96,27):
            side,face,d=axis(v)
            for s in [-1,1]:
                n=face*.897+side*.44*s
                q=path(v)+rad(v)*n
                m=np.stack([d,np.cross(n,d),n],axis=1)
                r=rad(v)*.255
                K('ring',q,(r,r,r*6.86),'ffe0a6',71,m)
                K('bud',q-n*r*.19,(r*.86,r*.86,r*.38),'c33e56',71,m)
keeper()
def shell():
    def flute(u,v):
        a=(u-.5)*2.84
        f=1.+.036*np.sin(17*pi*u)**2
        r=(.197+.803*np.cos(a*.74))*v*f
        return 2.68*np.sin(a)*r,-3.38*np.cos(a)*r,(.74+.107*np.cos(34*pi*u))*np.sin(v*pi)**.69*(.76+.24*np.cos(a))
    grid('valve',144,38,flute)
    for i in (0,1):
        g=133+i
        K('valve',(0,0,0),1.,'ffbab5',75,None,g)
        for j in range(117):
            p=flute(j/116.,1.)
            K('ball',p,.054 if j%3 else .085,ivory if j%3 else gold,61,None,g)
    for z,r,h,c in [(.24,3.54,.41,blue),(.77,3.24,.13,gold),(1.,2.86,.19,sea),(1.5,2.01,.54,ivory),(2.,2.53,.14,gold),(2.27,2.38,.26,blue)]:
        disk((.09,63.9,z),r,h,c,61 if c==gold else 60)
    for j in range(24):
        a=j*tau/24
        A('leaf',(.09+2.35*sin(a),63.9-2.35*cos(a),2.31),(.28,.92,.16),C([pink,'ffc879','ff804a']),66,(1.84,0,a))
        A('orb',(.09+2.43*sin(a),63.9-2.43*cos(a),2.23),.123,jade,62)
    K('orb',(0,0,0),.57,'fffde9',74,None,135)
    for i in (0,1):K('wire',(0,0,0),.763+.108*i,gold,61,(.78+i*.51,.32,i*1.4),135)
    for j in range(82):
        a=tau*j/82
        K('pea',((.77+.13*sin(3*a))*sin(a),.78*cos(a),.74*sin(a*4.)),.021+U(0,.026),ivory if j%3 else jade,62,None,135)
shell()
def pose(t,models,solid,T,fish):
    awake=curve(33.07,33.94,t)
    head=np.array([-2.93,69.13,5.46+.85*awake+.107*sin(t*2.14)])
    M=rot(.073*sin(t*1.71)-.22*(1-awake),.077*sin(t*1.9),.29+.37*curve(35.64,38.17,t))
    models[130]=T(head,M)
    solid.extend([130,131,132,133,134])
    for s in [-1,1]:
        pivot=np.array([s*1.03,-1.841,.54])
        blink=1.-.91*exp(-((t-35.64)/.095)**2)
        models[131+int(s>0)]=T(head+M@pivot,M@rot(.125,.02,.08*s+.37*curve(35.23,37.18,t))@np.diag([.965,.93,(.065+.935*awake)*blink]))
    for j in [0,1]:
        open=curve(33.48,34.94,t)
        models[133+j]=T([.09,65.48,3.56],rot(-open*1.41 if j else .038,0,0)@np.diag([1.,1.,1. if j else -1.]))
    if 33.67<t<46.26:
        u=curve(34.84,35.81,t)
        loc=lerp(np.array([.09,63.74,3.52+1.66*curve(33.7,34.92,t)]),satellite(t,fish),u)
        loc[2]+=.84*sin(pi*u)
        scale=(1.-.729*u)*curve(33.67,34.45,t)
        models[135]=T(loc,rot(.64*t,.33*t,1.57*t)*scale)
        solid.append(135)
def satellite(t,fish):
    return fish+np.array([.85*cos(t*3.1),.64*sin(t*3.1),.88+.11*cos(t*3.6)])
