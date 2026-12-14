"""Iris lock, song, pearl discharge and current tunnel."""
from atlantis import *
from keeper import satellite
def construct():
    grid('whirlpool',128,44,lambda u,v:(v*np.cos(tau*u),.58*(1.-v)**2,v*np.sin(tau*u)))
    A('whirlpool',(-.34,123.,11.25),5.18,ivory,88)
    for r in [5.06,5.21,5.51]:hoop((-.34,123.,11.25),r,1.8,gold,61)
    center=np.array([0.,97.,5.48])
    for s in (-1,1):
        for x in [6.8,8.48]:
            disk((s*x,97.,5.1),1.,5.47,blue,63)
            for i in range(7):
                disk((s*x,97.,i*1.6),1.21,.081,gold,61)
                A('orb',(s*x,95.89,i*1.6+.7),.24,jade,62)
            A('lotus',(s*x,97.,10.4),(1.24,1.24,2.38),sea,64)
    for r,b,c,m in [(5.66,9.3,gold,61),(5.14,12.,blue,60),(4.86,8.,sea,64),(4.48,4.,gold,61),(4.21,6.,blue,61),(3.99,2.1,jade,82)]:
        hoop(center,r,b,c,m)
    for j in range(72):
        a=tau*j/72; n=np.array([sin(a),0,cos(a)])
        for k,r in enumerate([4.22,5.38]):
            p=center+r*n-[0,.417,0]
            A('ball',p,.114 if k else .077,gold if k else jade,82)
            if k and not j%3:
                A('spire',p+.53*n,(.218,.195,.825),gold,61,(0,a,0))
                A('orb',p+.19*n-[0,.147,0],.181,'fe9271',82)
    # Twelve bronze leaves meet at the hub. Each goes into its own pocket.
    def wedge(u,v):
        a=(u-.5)*.541+.33*v
        return 4.1*v*np.sin(a),.28*v,4.1*v*np.cos(a)
    grid('petaldoor',15,24,wedge)
    for j in range(12):
        g=140+j
        def put(name,p,s,c,m,ang=None):A(name,p,s,c,m,ang,g)
        put('petaldoor',(0,0,0),1.,[blue,sea][j%2],83)
        for k in range(10):
            a=.036*k
            put('orb',(k*.401*sin(a),-.021+k*.026,k*.401*cos(a)),.067,gold,61)
        put('leaf',(.41,.073,2.28),(.317,1.,.254),jade,82,(pi/2,.27,0.))
        put('orb',(.84,.113,3.42),.173,gold,61)
    for j in range(3):
        hoop((0,0,0),1+j*.051,.52,'58ffff' if j!=1 else 'ffcd6a',84,153+j,None)
    for j in range(380):
        p=np.array([U(-1,1),U(-1,1),U(-1,1)])
        A('pea',p,U(.006,.026),C([ivory,jade,'ffd451']),85,None,156)
    for j in range(560):
        a=U(0,tau)
        A('bud',(a,U(0,1),U(.3,1)),U(.009,.044),C([jade,ivory,'ffbd57']),86,None,157)
    for i in range(7):
        y=105.2+3.03*i
        z=6.9+.49*i
        for j in range(32):
            a=tau*j/32+i*.08
            p=np.array([.6+5.25*sin(a),y,z+5.25*cos(a)])
            A('leaf',p,(.21,.81,.24),C([gold,jade,'ff8593']),82,(.23,a,0))
            A('orb',p,.071,ivory,62)
        hoop((.6,y,z),5.24,.43,sea,82)
    for s in [-1,1]:
        for i in range(3):
            def ribbon(u,v):
                t=35.48+10.98*v
                q=route(t)
                x=s*(.38+.112*i+.034*u+.073*np.sin(138*v))
                return q[...,0]+x,q[...,1],q[...,2]+.12*np.sin(v*122.+s*i)+.05*i
            name='current'+str(i)+'s'+str(s);grid(name,1,440,ribbon)
            A(name,(0,0,0),1,[jade,ivory,'ffc457'][i],87,None,158)
construct()
def rings(t,models,solid,T,pos,age,axis):
    for i in range(3):
        k=age-.119*i
        if not 0<k<1.08:continue
        r=.064+4.18*k
        models[153+i]=T(pos+axis*k,rot(pi/2,0,0)@np.diag([r,r,.36+.45*k]))
        solid.append(153+i)
def play(t,models,solid,T,fish):
    opened=curve(42.08,43.04,t)
    for j in range(12):
        a=j*tau/12
        shift=4.34*opened
        models[140+j]=T(np.array([0.,97.,5.48])+[shift*sin(a),.67*opened,shift*cos(a)],rot(0,a+.35*opened,0))
        solid.append(140+j)
    if 33.<t<34.56:rings(t,models,solid,T,route(33.)+[0,.83,0],t-33.02,np.array([0,5.66,.56]))
    if 41.6<t<43.1:rings(t,models,solid,T,route(41.65)+[0,1,0],t-41.65,np.array([0,14.4,0]))
    if t>35.74:
        models[156]=T(fish)
        models[158]=np.eye(4)
        solid.extend((156,158))
    if 42.12<t<43.96:
        models[157]=T([0,96.7,5.48])
        solid.append(157)
def ascent(t,models,solid,T,fish):
    if t<32.45:
        u=curve(30.97,32.45,t)
        p=lerp(satellite(t+24,fish),np.array([6.43*(t-31.)+6.85,135.81+.38*(t-31.),34.18+.48*sin(t*1.55)]),u)
        models[135]=T(p,rot(.64*(t+24),.33*(t+24),1.57*(t+24))*(.271+.23*u)*(1.-curve(32.09,32.45,t)))
        solid.append(135)
    if 23.95<t<25.38:
        rings(t,models,solid,T,fish,t-23.95,np.array([0,2.4,.15]))

# The two towers fly different standards. Pearls guide the player into the east canal.
def markers():
    def soft(u,v):
        return (u-.5)*(1.-.16*v),.02*np.cos(u*6.),-v*(1.-.14*abs(2.*u-1.))
    grid('standard',18,24,soft)
    for s in (-1,1):
        for j in [-1,1]:
            x=9.31*s+4.98*j
            A('standard',(x,35.65,7.52),(1.43,1,3.54),['ed3a57','155fab'][int(s<0)],89,None,159)
            R((x-.91,35.65,7.53),(x+.91,35.65,7.53),.063,gold,61,159)
            for k in (-1,1):A('ball',(x+.9*k,35.65,7.53),.118,gold,61,None,159)
    import mint
    for i in range(10):mint.stamp(160+i)
markers()
def lane(t,models,solid,T):
    if 21.04<t<29.96:
        f=curve(21.04,21.8,t)*(1-curve(28.35,29.88,t))
        models[159]=T([0.,0.,(1.-f)*7.52],np.diag([1.,1.,f]))
        solid.append(159)
    for j in range(10):
        e=23.9+j*.515
        import mint
        mint.collect(t,j,e,T,models,solid,route)
