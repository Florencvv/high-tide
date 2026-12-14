"""Sea fans, living roofs, drifting medusae and shoals."""
from atlantis import *
def growth():
    def kelp(u,v):
        return (.36*np.sin(7.*v)+u-.5)*(.69+.38*v)*np.sin(pi*v)**.59,.18*np.sin(v*9.+u*2.),v
    grid('kelp',5,13,kelp)
    def fan(x,y,z,size,angle):
        tone=C(['ff3b4e','ff7949','ff3c85','ff9268','df59ff'])
        def grow(p,b,l,width,d):
            q=p+np.array([sin(b)*cos(angle),sin(b)*sin(angle),cos(b)])*l
            R(p,q,width,tone,66)
            A('bud',q,width*1.14,tone if d else 'ffc36c',66)
            if d:
                grow(q,b*.8+U(.22,.74),l*U(.63,.91),width*.71,d-1)
                grow(q,b*.8-U(.22,.68),l*U(.63,.91),width*.71,d-1)
                if d>=3:grow(q,b*.46,l*.9,width*.67,d-1)
        grow(np.array([x,y,z]),U(-.46,.46),size*.35,.063*size,4)
    for s in (-1,1):
        for i in range(125):
            y=U(1,125)
            x=s*(U(4.65,8.15)+8.8*exp(-((y-36)/11.)**2))
            if s==1 and 58<y<82:x+=5.92
            if 60<y<69 and s<0:x-=3.
            h=U(.3,1.51)
            for k in range(3):
                d=x+U(-1.1,1.1);v=y+U(-.69,.69)
                A('reefstone',(d,v,.13),(U(.55,1.21),U(.73,1.72),h),C(['075068','463486','148881','077474']),68,(0,U(-.32,.32),U(0,6)))
            if i%2==0:fan(x,y,.62*h,U(1.34,3.54),U(-1.2,1.2))
            for k in range(11):
                a=k*tau/11
                color=C(['00b588','27e68d','75e433','20dfb8'])
                A('kelp',(x+1.06*sin(a),y+.92*cos(a),.25),(.44,.67,U(.92,3.54)),color,67,(U(-.5,.5),U(-.54,.56),a))
            if i%3==0:
                color=C(['f17dcb','f6b640','c75afa','ff766b'])
                for k in range(13):
                    a=tau*k/13;r=U(.05,.17)
                    q=np.array([x+.64*sin(a),y+.71*cos(a),h+.45*U(.1,2.38)])
                    A('post',q-[0,0,.49],(r,r,.52),color,66)
                    A('ball',q,(r,r,.07),'541f81',68)
                    hoop(q,r,.52,'ffcf87',66,120,None)
    # Sea fans grow above balconies. Keep the centre of each lane clear.
    for j in range(120):
        side=C([-1,1]);y=U(2,118.)
        x=side*U(11.6,16.3)
        if 28<y<42 and side==1:x+=3.
        h=U(3,10)
        disk((x,y,h*.5),.64,h*.5,sea,63)
        disk((x,y,h),1.04,.26,gold,61)
        fan(x,y,h,U(1.14,2.93),U(0,2.))
        for i in range(6):
            a=tau*i/6
            A('kelp',(x+.74*sin(a),y+.77*cos(a),h),(.68,.57,U(1.,2.1)),jade,67,(.72,0,a))
    for j in range(3):
        x,y,h,r=[(0,36.8,11.,4.6),(-6,72.,9.85,3.1),(10.8,58.4,8.34,2.82)][j]
        for k in range(26):
            a=tau*k/26
            q=(x+r*sin(a),y+r*cos(a),h-.15)
            fan(*q,U(1.,2.33),-a)
            for m in range(5):A('kelp',q,(.43,.37,U(1.1,3.18)),C([jade,'a5eb46']),67,(U(.2,1.3),U(-.95,.83),-a))
    for k in range(2100):
        pos=(U(-20,20),U(0,126),U(0,18))
        A('pea',pos,U(.009,.051),C(['b2fff6','ffe9a7','78eeff']),76)
    for k in range(530):
        x=C([1,-1])*U(3.76,14.);y=U(3,126)
        A('bud',(x,y,U(0,19)),U(.033,.15),'b5ffff',77)
growth()
def animals():
    # Thin, ribbed bells with eight curling filaments.
    def jelly(u,v):
        a=u*tau; r=np.cos(v*1.565)**.49*(.92+.135*np.sin(v*4.5))*(1.+.037*np.cos(14*a))
        return np.cos(a)*r,np.sin(a)*r,v*.93+.087*np.cos(14*a)*(1.-v)
    grid('medusa',84,21,jelly)
    for j in range(8):
        def thread(u,v):
            a=tau*j/8
            f=a+v*1.6
            r=.66-.34*v+.168*np.sin(v*7.+a)
            return r*np.cos(f)+(.5-u)*.089,r*np.sin(f)+(.5-u)*.066,-v*(1.74+.4*sin(3.*a))
        grid('filament'+str(j),2,26,thread)
    flotilla=[(-6,19.5,11,1.23),(5.4,23.5,11.44,1.38),(-8.1,32,8,2.),(13.7,44,6.11,1.14),(3.1,44,8.7,1.16),(-7,55.,9.,1.16),
              (6.2,63.,10.,1.3),(2.9,74.,10.1,1.26),(11.3,78.,8.,1.43),(-4.3,85.,8.18,1.68),(7.,89.,9.,.88),(-6.,107.,9.7,1.15)]
    for j in range(52):flotilla.append((C([-1,1])*U(7,22),U(4,119),U(10.3,17.),U(.38,1.67)))
    for x,y,z,s in flotilla:
        p=(x,y,z)
        color=C(['ff619d','f997ff','66ffdf','ff9277'])
        A('medusa',p,s,color,78)
        for k in range(8):A('filament'+str(k),p,s,color,79)
    # Striped shoals and forked tails share a centroid in the vertex program.
    def tang(u,v):
        a=u*tau;b=(v-.5)*pi
        return np.sin(b),.26*np.cos(a)*np.cos(b),.565*np.sin(a)*np.cos(b)
    grid('tang',15,11,tang)
    grid('finlet',1,5,lambda u,v:(-1.42+.59*v,.116*np.sin(v*4.),(u-.5)*(1.02-.85*v)))
    for i in range(31):
        x=C([-1,1])*U(4.5,11.); y=U(6.,117.);z=U(3.1,13.2)
        if 54<y<76:z=U(10.5,13)
        if 91.<y<104.:z+=9.
        color=C(['ff9021','ffbc21','4583fb','ff6d55','f7e768'])
        for j in range(21):
            p=(x+U(-3.3,3.3),y+U(-2.2,2.2),z+U(-1.,1.))
            size=U(.117,.284)*(1 if x>0 else -1)
            A('tang',p,size,color,80)
            A('finlet',p,size,'ffca3c',81)
animals()
