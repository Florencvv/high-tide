from forms import *
from districts import building
def tree(x,y,z,h):
    add('post',(x,y,z+h*.38),(.053*h,.054*h,.38*h),'80533b')
    for j in range(5):
        a=j*2.39
        add('bud',(x+h*.11*cos(a),y+h*.11*sin(a),z+h*(.6+j*.065)),(h*.22,h*.21,h*.26),pick(greens),7)
def town():
    for side in (-1,1):
        for i in range(-1,8):
            y=2+i*5.25
            building(side*8.15,y,.48,2.55,2.12,R(5.5,10),-side*pi/2,True,i in [2,6] and side==1)
            if i%2==0:
                x=side*4.74
                add('pot',(x,y,.98),(.37,.37,.45),'e56b3c')
                add('ring',(x,y,1.4),(.52,.52,1.3),ivory)
                rod((x,y,1.3),(x,y,2.45),.074,'864c24')
                bouquet(x,y,2.43,.97,True)
            else:
                for j in range(3):
                    x=side*(4.35+.44*j)
                    add('box',(x,y,.86),(.21,.62,.28),'bd642d')
                    for k in range(27):
                        add('bud',(x+R(-.19,.19),y+R(-.58,.58),R(1.13,1.32)),.102,['ffae10','aedd17','ff4522'][j],2)
        for j in range(3):
            for i in range(8):
                y=i*5.46;x=side*(13+5*j)
                add('box',(x,y,-4),(2.6,2.89,6+j*2),'dfa267')
                building(x,y,2+j*2,2.32,2.33,R(4.,12.),-side*pi/2,False,(i+j)%6==0)
        add('box',(side*13.3,19,-6.48),(9.48,22,6.35),'f3c586')
        for k in range(65):
            x=R(2.,24)*side
            add('bud',(x,R(39.8,43),-9),(R(1.1,3.),R(1.,3.),R(3.2,9.3)),pick(['ba794b','df985c','dcaa79']))
    for y in (8,18,24,28,37):
        c=R(4.5,6.1)
        def cord(q):return (q,y+.16*sin(q),c+q*q*.042)
        for j in range(22):
            p=-5.5+j*.5
            rod(cord(p),cord(p+.5),.016,'654638')
            x,w,z=cord(p+.25)
            add('spire',(x,w,z-.245),(.208,.018,.27),pick(['ffd136','ff4734','00bad0',ivory,'0176b2']),0,(pi-.24*cos(x),0,0))
    for j in range(6):
        building(-13.+j*5,-7,.24,2.41,1.78,R(5.,10.),pi,True,j==3)
    for s in (-1,1):
        for row in range(5):
            for j in range(13):
                y=50+7.8*j
                x=s*(23+row*6.2+6*sin(j*.7+1.6*s))
                z=-9.08+row*5.61+R(-.22,1.46)+row*1.72*sin(j*.64+.9*s)
                add('bud',(x,y,-14),(6.1,7.4,z+15),pick(['b07758','e39765','e8b47e']))
                building(x,y,z,R(2.16,3.03),R(2.16,3.),R(4.3,10.45),-s*1.44+R(-.45,.34),row==0,(j+row*2)%7==0)
                tree(x-2*s,y-3.1,z,R(3,8))
                for k in range(4):
                    add('bud',(x+R(-5,5),y+R(-5,5),z-.56),(2.35,2.6,1.78),pick(greens),7)
    for j in range(70):
        a=R(0,tau);r=R(141,260)
        h=R(18,64)
        add('isle',(r*cos(a),80+r*sin(a),-14),(R(23,54),R(19,53),h),pick(['197678','368884','368581']),12,(0,0,a))
def hill(u,v):
    a=tau*u
    b=a+.088*np.sin(7*v)+.023*np.cos(19*v)
    r=(1-v)**.43*(.97+.19*np.sin(b*5.+v*2)+.16*np.cos(a*3.-v)+.072*np.sin(b*14.)+.035*np.sin(b*27.+v*6)+.012*np.cos(44.*a+v*45)+.016*np.sin(73.*v))
    return np.sin(a)*r,np.cos(a)*r,v+.17*np.sin(v*pi)*np.sin(a*4+v*5)+.063*np.sin(pi*v)**.47*np.sin(a*11+v*4)
grid('isle',131,59,hill,True)
town()
