from forms import *
from flight import path
from town import tree
for name,t0,t1,width in [('silk',10.64,20.44,1.56),('rise',23.79,28.76,1.36)]:
    def strip(u,v):
        t=t0+(t1-t0)*v
        p=path(t)
        d=path(t+.042)-path(t-.042)
        d/=np.linalg.norm(d,axis=2,keepdims=True)
        cross=np.cross(d,[0,0,1.])
        cross/=np.linalg.norm(cross,axis=2,keepdims=True)
        n=np.cross(cross,d)
        x=(u*2.-1)
        w=width*(1+.12*np.sin(v*13.)+.08*np.sin(v*28.)+.02*np.sin(v*74.))
        if name=='rise':w=w*(1-.82*v**6)
        p=p+cross*(x*w)[...,None]+n*(- .24+.185*x**4+.07*np.sin(23.*v+x*3.)+.042*np.cos(v*68.+x*7.))[...,None]
        return p[:,:,0],p[:,:,1],p[:,:,2]
    grid(name,44,350,strip)
    add(name,(0,0,0),1,'ffffff',13 if name=='silk' else 14,None,3)
def spray():
    for k in range(860):
        a,b,c=R(.01,.99),R(-1,1),R(0,1)
        size=.007+.033*c*c
        add('pea',(a,b,c),(size,size,size*R(1,2.1)),pick(['aafcff','ffffff','fff4c2','69eeff']),15,None,4)
    for k in range(360):
        add('leaf',(R(-3.64,3.64),R(6,39),R(.06,6)),(R(.018,.083),.084,.069),pick(pinks+['ffe34d','ffffff']),16,(R(-2,2),0,R(-3,3)),5)
spray()
def wildlife():
    for i in range(42):
        x=R(-18,17);y=R(68,113)
        if abs(x)<4.4:continue
        color=pick(['ffd977','f4846d','227eaa','6bbe8f','28b4b1'])
        add('bud',(x,y,-15.86),(2.7,2.6,1.84),color,10)
        for k in range(12):
            p=x+R(-2,2);q=y+R(-1,1)
            h=R(.3,1.95)
            add('bud',(p,q,-14.5),(.21,.22,h),pick(['f34962','ff754c','ffb542','db1368','109988','74b746']),2)
            for s in (-1,1):
                rod((p,q,-14.13),(p+s*.27,q,-14.17+h*.64),.085,'ff6961')
    for j in range(290):
        x=R(-16,16);y=R(75,117)
        add('bud',(x,y,-15.56),(R(.15,.83),R(.1,.45),R(.1,.55)),pick(['ffa177','efcb82','fb8f88','a8eab3']),10)
    for j in range(3):
        for i in range(60):
            x=R(-8,8);y=93+j*4+R(-2.2,2.2);z=-12.74+.83*j+sin(x*.58)+R(-.66,.66)
            c=pick(['ffb93d','ff7c15','f8faef','4fe0ff'])
            add('bud',(x,y,z),(.14,.04,.063),c,17,None,6)
            add('spire',(x-.15,y,z),(.083,.012,.055),gold,17,(0,pi/2,0),6)
    for j in range(170):
        x=R(-9,9);y=R(77,114)
        add('bud',(x,y,R(-15.3,-10.04)),R(.012,.065),'adeeff',18,None,6)
    def ray(u,v):
        x=u*2-1
        return 3.41*x,(v-.5)*2.65*(1-abs(x)**.63)-abs(x)*.94,.39*np.sin(v*pi)*(1-abs(x))-.24*np.sin(x*pi)**2
    grid('manta',82,32,ray)
    add('manta',(0,0,0),1,'075c88',19,None,7)
    for s in (-1,1):
        add('ball',(s*.36,.61,.077),(.19,.62,.18),'1582a6',19,None,7)
        add('bud',(s*.43,.89,.185),.079,'011136',4,None,7)
        add('ball',(s*.29,1.23,.09),(.092,.53,.12),'1392bb',19,(.23,0,.26*s),7)
    for i in range(17):
        rod((0,-1.-i*.18,0),(0,-1.18-i*.18,0),.052-i*.002,'004671',19,7)
wildlife()
def beacon():
    y=115
    for z,r,h,c in [(-8,5.6,2.1,ivory),(-5,4.2,1.27,'21a9c5'),(-3.4,4,.4,gold),(-1,3.45,2,ivory),(1.2,3.67,.29,'0074a9'),(3.3,3,2,ivory),(5.5,3.3,.28,gold),(7.7,2.64,2,ivory),(9.7,2.9,.26,'0078a6'),(11.9,2.37,2,ivory),(14.2,2.81,.38,gold),(15.1,3.34,.66,'0186bc'),(16.6,2.39,1.,ivory),(17.9,3.45,.31,gold),(18.34,3.95,.22,ivory)]:
        add('cyl',(0,y,z),(r,r,h),c,1 if c==gold else 0)
    for j in range(16):
        a=j*tau/16
        for z,r in [(-1,3.4),(3.3,3.),(7.7,2.63),(11.9,2.36),(16.6,2.39)]:
            add('box',(r*sin(a),y+r*cos(a),z),(.19,.1,.79),ink,0,(0,0,-a))
        add('cyl',(3.53*sin(a),y+3.53*cos(a),19.1),(.054,.054,.75),gold,1)
    add('ring',(0,y,19.84),(3.57,3.57,1.66),gold,1)
    for s in (-1,1):
        add('spire',(s*2.52,y,21.5),(.8,.81,4.1),'008abe',2)
        add('ring',(s*2.52,y,19.4),.79,gold,1)
    for r,c in [(4.25,gold),(4.62,'128fab'),(4.87,gold),(5.09,ivory)]:
        add('ring',(0,y,26.67),(r,r,3.8),c,1,(pi/2,0,0))
    for j in range(36):
        a=tau*j/36
        add('spire',(5.44*cos(a),y,26.67+5.44*sin(a)),(.22,.25,1.25 if j%3==0 else .6),gold,1,(0,pi/2-a,0))
        add('ball',(4.61*cos(a),y-.24,26.67+4.61*sin(a)),.154,ivory,5)
beacon()

def leviathan():
    def W(shape,p,s,c,m=20,r=None): add(shape,p,s,c,m,r,8)
    def back(u,v):
        y=v*24.-14.
        r=np.interp(y,[-14,-12,-10,-6,-2,1,3.8,6,8,9,9.7,10],[.35,.61,.82,1.8,3.12,3.73,3.9,3.68,3.08,2.4,1.52,.1])
        return r*np.sin(u*tau),y,r*np.cos(u*tau)*.96+.55*np.sin(v*3.4)
    grid('whale',100,120,back)
    W('whale',(0,0,0),1,'1571a6')
    for s in (-1,1):
        def wing(u,v):
            return s*(2.85+v*7.7),1.-v*5.+(u-.5)*(2.97*(1.-v**3)+.08),-1.09-.76*np.sin(pi*v)+.41*np.sin(pi*u)*(1-v)
        def fluke(u,v):
            return s*(.08+v*5.36),-13.-v*1.41+(u-.6)*(3.1*(1.-v**2)+.18),.86*v+.22*np.sin(u*pi)
        for tag,fn in [('wing',wing),('fluke',fluke)]:
            name=tag+str(s);grid(name,26,40,fn)
            W(name,(0,0,0),1,'1f9bc2',21)
        for k in range(13):
            v=k/13
            p=wing(.98,v)
            W('ball',p,(.16,.135,.092),'fff1bf',2)
        p=np.array([3.68*s,5.84,.041])
        W('orb',p,.47,'032540',4)
        W('ring',p+[.21*s,0,0],.46,gold,1,(0,pi/2,0))
        W('ball',p+[.421*s,.061,.14],.09,ivory,5)
        for i in range(20):
            def lip(u):
                return (s*3.54*cos(u*1.56),6.12+3.76*sin(u*1.56),-.36-.26*sin(u*pi))
            rod(lip(i/20),lip((i+1)/20),.055,ink,20,8)
    W('spire',(0,-4.3,2.35),(.26,1.32,1.65),'1577ab',20,(-.65,0,0))
    add('plane',(0,100,47.),(260,280,1),'ffffff',22,None,9)
    for i in range(165):
        a,b=R(-19.,37.),R(133,167)
        z=38.2+sin(a*.37)+R(-2.2,2.42)
        add('bud',(a,b,z),(.32,.08,.113),pick([gold,ivory,'fff6d0']),23,None,10)
        add('spire',(a-.34,b,z),(.132,.027,.099),gold,23,(0,pi/2,0),10)
leviathan()
def harbor():
    def sail(u,v):
        return u*(1-v),.34*np.sin(u*pi)*np.sin(pi*v),v
    grid('sail',11,15,sail)
    for i in range(24):
        side=pick([-1,1])
        x=side*R(6.5,15)
        y=R(48,135)
        if abs(x)<10 and y>70 and y<107:continue
        a=R(-.68,.7)
        scale=R(.6,1.23)
        M=rot(0,0,a)*scale
        def piece(ob,p,s,c,m=0):
            add(ob,np.array([x,y,-10.])+M@np.array(p),s,c,m,M)
        piece('ball',(0,0,.03),(1.72,.59,.49),pick(['d85126','006395','a44b32']))
        piece('ball',(0,0,.27),(1.54,.56,.27),ivory)
        piece('post',(0,0,1.78),(.047,.047,1.86),'71482f')
        piece('sail',(.044,0,.69),(1.39,1.,2.74),pick([ivory,'ffc145','ff573c']))
        piece('sail',(-.06,.08,.72),(-1.22,1.,2.24),ivory)
        piece('sail',(0,0,3.54),(-.54,.3,.22),red)
    for s in (-1,1):
        for i in range(14):
            y=50+7.8*i
            x=s*(23+6*sin(i*.7+1.6*s))
            for j in range(15):
                dx=R(-3.3,3.3);dy=R(-2.2,2.2)
                add('bud',(x-3.8*s+dx,y+dy,-10.4),(R(.48,1.04),R(.46,1.34),R(.53,1.36)),pick(['c4a075','e1aa7a','eed8ab']))
            for j in range(9):
                z=R(-9.46,-7.2)
                add('bud',(x-3.02*s+R(-.52,.52),y+R(-3.1,3.1),z),(.62,.54,.52),pick(greens+pinks),7)
            for k in range(9):
                a=tau*k/9
                add('leaf',(x-3.32*s+.83*cos(a),y+2.35+.83*sin(a),-5.73+R(-.44,.34)),(.36,1.36,1.29),pick(greens),7,(-.26,0,a-pi/2))
            add('post',(x-3.32*s,y+2.35,-7.84),(.138,.138,2.17),'9e6335')
    for s in (-1,1):
        for i in range(7):
            x=s*5.7; y=4.8+i*5.23
            rod((x,y,3.64),(x-s*1.63,y,3.64),.034,'2b4862')
            q=x-s*1.58
            rod((q,y,3.64),(q,y,3.14),.021,'2b4862')
            add('spire',(q,y,3.28),(.284,.284,.162),'246780')
            add('pot',(q,y,2.98),(.156,.156,.186),'ffc259',2)
            add('ring',(q,y,2.81),(.174,.174,.31),ink)
            add('ball',(q,y,2.74),.067,gold,1)
    for j in range(44):
        a=tau*j/44
        x=6*cos(a);y=115+6*sin(a)
        add('bud',(x,y,-10.5),(1.3,1.47,R(1,2.6)),pick(['ebc386','bb9373','edc39a']))
        if j%3==0:tree(x,y,-9.6,R(2.6,4.6))
    def gull(u,v):
        x=u*2.-1
        return x,.44*(1.-abs(x))*(v-.5)-.28*x*x,.32*np.sin(abs(x)*pi)
    grid('gull',18,3,gull)
    for j in range(46):
        x=R(-30,4);y=R(59,89)
        z=R(5.1,10.6)
        add('gull',(x,y,z),R(.32,.68),ivory,24,(0,0,R(-.88,-.22)),11)
    for j in range(3):
        for k in range(16):
            a=k*tau/16
            add('ring',(2.98*cos(a),115+2.98*sin(a),4.6*j-.45),.236,gold,1,(pi/2,0,a-pi/2))
harbor()
