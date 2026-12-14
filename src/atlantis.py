"""The drowned district. Fluted towers, carved viaducts, kelp and reef."""
from forms import *
from lagoon import route,curve,lerp
from math import *
rr=random.Random(92173)
U=rr.uniform
C=rr.choice
sea='12768a'; blue='163d65'; sand='ffe0ad'; jade='35d7bd'; copper='d7743f';pink='ff5b83';sun='ffb341'
def A(name,p,s,c,m=60,r=None,g=120): add(name,p,s,c,m,r,g)
def R(a,b,r,c,m=60,g=120): rod(a,b,r,c,m,g)
def disk(p,r,h,c,m=60,g=120): A('cyl',p,(r,r,h),c,m,None,g)
def hoop(p,r,b,c,m=61,g=120,angle=(pi/2,0,0)):A('ring',p,(r,r,b),c,m,angle,g)
def bell(u,v):
    a=tau*u
    r=np.cos(v*1.57)**.62*(1.+.139*np.sin(v*pi*1.66))*(1.+.044*np.cos(16*a))
    return r*np.cos(a),r*np.sin(a),v
grid('lotus',64,16,bell)
def scallop(u,v):
    a=u*pi
    r=1.-.31*v
    return np.cos(a)*r,np.zeros_like(u),np.sin(a)*r
grid('voussoir',52,2,scallop)
def tower(x,y,r,h,deep):
    tone=C([ivory,sand,'ffbb84','92eece','9ce0d4'])
    cap=C([sea,'009888','07acc8','045588','ef625d','1181b0'])
    n=max(1,int(h/(r*.94)))
    n=min(n,5)
    disk((x,y,h*.49-.44),r,h*.51+.48,tone,63)
    disk((x,y,.33),r*1.17,.54,blue)
    for k in range(n):
        z=h*(k+.12)/n; hh=h/n
        disk((x,y,z),1.114*r,r*.087,sea)
        disk((x,y,z+.08*r),1.14*r,.04*r,gold,61)
        if deep and k%2:continue
        for i in range(10 if not deep else 7):
            a=tau*i/(10 if not deep else 7)+k*.075
            def pt(rad,dz):
                return x+rad*r*sin(a),y-rad*r*cos(a),z+hh*dz
            A('box',pt(.986,.435),(.166*r,.047*r,hh*.258),blue,60,(0,0,a))
            A('half',pt(.99,.679),(.169*r,.05*r,.177*r),blue,60,(0,0,a))
            A('box',pt(1.026,.43),(.105*r,.017*r,hh*.21),C(['ffd580','6afff3','fff5cc']),62,(0,0,a))
            if not deep:
                A('post',pt(1.054,.441),(.02*r,.02*r,hh*.234),gold,61)
                A('box',pt(1.016,.181),(.208*r,.12*r,.033*r),gold,61,(0,0,a))
                A('post',(x+1.042*r*sin(a+.314),y-1.042*r*cos(a+.314),z+.49*hh),(.059*r,.059*r,.49*hh),ivory)
                A('half',pt(1.052,.684),(.201*r,.036*r,.214*r),gold,61,(0,0,a))
    for j in range(3):disk((x,y,h+j*.081*r),r*(1.16-.047*j),.045*r,[blue,gold,ivory][j],61 if j==1 else 60)
    A('lotus',(x,y,h+.148*r),(r*1.12,r*1.12,r*1.22),cap,64)
    A('spire',(x,y,h+1.55*r),(.158*r,.158*r,.45*r),gold,61)
    A('orb',(x,y,h+1.89*r),.112*r,jade,62)
    if deep:return
    for i in range(16):
        a=tau*i/16
        p=(x+1.08*r*sin(a),y+1.08*r*cos(a),h+.22*r)
        A('leaf',p,(.122*r,.42*r,.065*r),gold,61,(1.27,0,-a))
        A('pea',(x+1.17*r*sin(a),y+1.17*r*cos(a),h+.053*r),.058*r,jade,62)
def span(x,y,w,h,ang=0):
    def P(d,v,z):return x+cos(ang)*d-sin(ang)*v,y+sin(ang)*d+cos(ang)*v,z
    for s in (-1,1):
        p=P(s*w,0,h*.5)
        for z,r,l,c in [(h*.49,.143*w,h*.54,sand),(.53,.218*w,.66,sea),(h-.18,.182*w,.21,sea),(h+.12,.204*w,.083,gold),(h*.26,.165*w,.113,gold)]:
            disk(P(s*w,0,z),r,l,c,61 if c==gold else 60)
        for q in range(8):
            a=q*tau/8
            A('post',(p[0]+.149*w*cos(a),p[1]+.149*w*sin(a),h*.49),(.024*w,.024*w,.46*h),ivory)
        A('spire',P(s*w,0,h+1.55*w),(.136*w,.136*w,.27*w),sea,64)
        A('ball',P(s*w,0,h+1.82*w),.082*w,gold,61)
    top=h+w*1.12
    for i in range(25):
        a=(i+.5)*pi/25
        dx=w*cos(a);dz=w*sin(a)
        A('box',P(dx,0,h+dz),(.188*w,.17*w,.075*w),sand if i%2 else ivory,60,rot(0,-a,ang))
        bottom=h+dz+.065*w
        A('box',P(dx,0,(bottom+top)*.5),(.081*w,.145*w,(top-bottom)*.5+.01),sea,63,(0,0,ang))
        if i%2==0:A('orb',P(1.032*dx,-.175*w,h+1.032*dz),.043*w,jade,62)
        if i%3==0:
            A('post',P((i/12-1)*w,0,top+.138*w),(.026*w,.026*w,.147*w),ivory)
    for v in [-.151,.151]:
        A('voussoir',P(0,v*w,h),w*1.18,blue,60,(0,0,ang))
        for d in [.83,1.15]:
            A('half',P(0,v*w*1.17,h),(w*d,.026*w,w*d),gold,61,(0,0,ang))
    for z,b,c in [(top,.069,sand),(top+.071*w,.031,gold),(top+.279*w,.025,gold)]:
        A('box',P(0,0,z),(1.21*w,.182*w,b*w),c,61 if c==gold else 60,(0,0,ang))
    A('orb',P(0,-.183*w,h+1.05*w),w*.119,gold,61)
    A('orb',P(0,-.236*w,h+1.05*w),w*.09,'30ffed',62)
def district():
    A('box',(0,69,-1.23),(117,101,1.),'68cca9',65)
    for side in (-1,1):
        for row in range(3):
            for i in range(16):
                x=(17.5+row*11+U(-1.6,2.2))*side
                y=-5+9.52*i+U(-1.5,1.5)
                tower(x,y,U(2.28,4.14),U(5,14)+row*4,row>0)
                if i%2==0:span(x+5.25*side,y,4.4,U(3.2,6.1))
        for i in range(15):
            y=4+i*8.46
            if (i not in (2,3,4,5,7,8,9) or (side==-1 and i in (2,4,5,9))) and i not in (11,):
                tower(side*(U(10.2,12.4)+(2.45 if side==1 and y>=68 and y<=76 else 0)),y,U(1.37,2.66),U(4.3,12.5),False)
        span(side*9.31,36.8,5.04,4.09)
        tower(side*10.8,58.4,2.3,8.06,False)
        tower(side*14.91,69.8,3.54,10.15,False)
        span(side*6.79,79.,5.81,5.82)
        span(side*6.79,79.,5.81,12.61)
        for y in [13.,21.5,48.1,54.1,85.,103.,113.]:
            x=side*U(7.81,9.01)
            disk((x,y,1.82),.492,2.27,ivory)
            for z in [.26,.46,3.46,3.77,4.13]:disk((x,y,z),.71,.105,gold if z in [.46,3.77] else sea)
            A('orb',(x,y,4.63),.47,jade,62)
    tower(0.,36.8,3.83,10.64,False)
    tower(-5.,31.,1.7,6.4,False)
    tower(-6.,72.,2.58,9.4,False)
    span(0,17.,7.24,10.)
    span(.1,50.,7.42,5.68)
    span(0.,107.,5.98,5.74)
    for y,r in [(36.8,4.9),(64.,7.61),(97.,6.41)]:
        for i in range(5):hoop((0,y,-.185),r+i*.27,.79,gold if i%2 else sea,61,120,None)
    for j in range(4):
        for i in range(9):tower(-39+9.77*i,132+j*9.,U(2.1,4.),U(6.,22.),True)
district()
import keeper, reef, lock
def animate(t,models,solid,T,fish):
    lock.lane(t,models,solid,T)
    lock.play(t,models,solid,T,fish)
    keeper.pose(t,models,solid,T,fish)
def companion(t,models,solid,T,fish):
    lock.ascent(t,models,solid,T,fish)
