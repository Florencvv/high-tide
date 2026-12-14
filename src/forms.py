import numpy as np, math, random
from math import sin,cos,pi,sqrt
import gl
rng=random.Random(236)
R=rng.uniform
pick=rng.choice
tau=pi*2
shapes={}
batches={}
def grid(name,n,m,fn,flip=False):
    a,b=np.meshgrid(np.linspace(0,1,n+1),np.linspace(0,1,m+1))
    v=np.stack(np.broadcast_arrays(*fn(a,b)),axis=-1)
    du,dv=np.gradient(v,axis=(1,0))
    N=np.cross(du,dv)
    N/=np.maximum(1e-10,np.linalg.norm(N,axis=-1,keepdims=True))
    if flip:N*=-1
    vs=np.concatenate([v,N,a[...,None],b[...,None]],axis=-1)
    ix=(np.arange(m)[:,None]*(n+1)+np.arange(n)).ravel()
    shapes[name]=vs,(ix[:,None]+[0,1,n+1,1,n+2,n+1]).ravel()
def base():
    for s,n,m in [('ball',18,12),('orb',44,28),('bud',8,5),('pea',5,4)]:
        def sphere(u,v):
            a=u*tau;b=(v-.5)*3.1414
            return np.cos(a)*np.cos(b),np.sin(a)*np.cos(b),np.sin(b)
        grid(s,n,m,sphere)
        v=shapes[s][0]
        v[:,:,3:6]=v[:,:,:3]
    for name,n,k in [('cyl',22,1),('post',10,1),('spire',26,.001),('pot',18,1.35),('rod',48,1)]:
        def cylinder(u,v):
            r=np.interp(v,[0,.25,.75,1],[0.001,1,k,0.001])
            return r*np.cos(u*tau),r*np.sin(u*tau),np.clip(v*4-2,-1,1)
        grid(name,n,4,cylinder)
        vert=shapes[name][0]
        vert[1:-1,:,3]=np.cos(vert[1:-1,:,6]*tau)
        vert[1:-1,:,4]=np.sin(vert[1:-1,:,6]*tau)
        vert[1:-1,:,5]=(1-k)*.5
    vv=[];ii=[]
    for i in range(3):
        for s in [-1,1]:
            q=len(vv)
            for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]:
                vv.append([*np.roll([s,x,y],i),*np.roll([s,0,0],i),x,y])
            ii.extend(q+j for j in [0,1,2,2,3,0])
    shapes['box']=np.array(vv),ii
    for name,r in [('ring',.045),('wire',.015),('rim',.12)]:
        grid(name,56,9,lambda u,v:((1+r*np.cos(v*tau))*np.cos(u*tau),(1+r*np.cos(v*tau))*np.sin(u*tau),r*np.sin(v*tau)))
    grid('leaf',4,6,lambda u,v:((u*2-1)*np.sin(pi*v)**.7,v*2-1, .32*np.sin(v*pi)+.16*abs(u*2-1)))
    grid('arch',32,1,lambda u,v:(np.cos(u*pi),v*2-1,np.sin(u*pi)))
    grid('half',40,8,lambda u,v:((1+.065*np.cos(v*tau))*np.cos(u*pi),.065*np.sin(v*tau),(1+.065*np.cos(v*tau))*np.sin(u*pi)),True)
    grid('spandrel',32,1,lambda u,v:(u*2-1,0.,np.sqrt(np.maximum(0,1-(u*2-1)**2))*(1-v)+v))
def rot(rx=0,ry=0,rz=0):
    a,b,c,d,e,f=cos(rx),sin(rx),cos(ry),sin(ry),cos(rz),sin(rz)
    return np.array([[c*e,b*d*e-a*f,a*d*e+b*f],[c*f,b*d*f+a*e,a*d*f-b*e],[-d,c*b,c*a]])
def col(x):
    return [int(x[i:i+2],16)/255 for i in (0,2,4)] if type(x)==str else x
def add(shape,p,s,color,mat=0,ang=None,group=0):
    tr=rot(*ang) if isinstance(ang,tuple) else ang
    if tr is None:tr=np.eye(3)
    a=np.empty((4,4),'f')
    a[:3,:3]=tr*s
    a[:3,3]=p
    a[3,:3]=col(color);a[3,3]=mat
    batches.setdefault((group,shape),[]).append(a)
def rod(a,b,r,color,mat=0,group=0,shape='post'):
    d=np.subtract(b,a)
    h=np.linalg.norm(d)
    if h<.0001:return
    add(shape,(d+2*np.asarray(a))*.5,(r,r,h*.5),color,mat,(0,math.acos(d[2]/h),math.atan2(d[1],d[0])),group)
def compile_all():
    groups={}
    for (group,name),instances in batches.items():
        groups.setdefault(group,[]).append(gl.Mesh(*shapes[name],instances))
    batches.clear()
    return groups
base()
gold='ffc258';ivory='fff9e6';red='ff4724';ink='112c46'
def koi():
    def K(shape,p,s,c,m=2,ang=None):add(shape,p,s,c,m,ang,1)
    def profile(y):
        return np.interp(y,[-1.09,-.94,-.77,-.5,-.20,.05,.22,.38,.55,.69,.79,.855,.88],[.032,.073,.102,.18,.27,.325,.335,.325,.273,.207,.147,.079,.014])
    def body(u,v):
        y=v*1.97-1.09
        r=profile(y)
        return r*np.sin(u*tau),y,r*np.cos(u*tau)*1.12
    grid('body',92,108,body)
    K('body',(0,0,0),1,ivory,3)
    for j in range(17):
        y=.29-j*.0735
        r=profile(y)
        for i in range(16):
            a=(i+.5*(j%2))*tau/16
            n=np.array([sin(a),0,cos(a)])
            tang=(profile(y+.025)-profile(y-.025))/.05
            t=rot(0,a,0)@rot(math.atan(tang),0,0)
            p=np.array([n[0]*r,y,n[2]*r*1.12])
            K('ball',p+n*.003,(r*.23,.092,.012),ivory,3,t)
    for y,r,th in [(.385,.32,.022),(.422,.311,.009),(-.89,.084,.013),(-.84,.09,.007)]:
        K('ring',(0,y,0),(r,r*1.12,th/.045),gold,1,(pi/2,0,0))
    K('ring',(0,.85,-.019),(.09,.058,.24),gold,1,(pi/2,0,0))
    for sign in (-1,1):
        p=np.array([sign*.223,.605,.08])
        side=np.array([sign*.82,.49,.28])
        a=(0,1.285*sign,.54*sign)
        K('orb',p,.114,ink)
        K('rim',p+.041*side,.103,gold,1,a)
        K('orb',p+.055*side,.087,'00839b',4)
        K('orb',p+.089*side,.061,'051736',4)
        K('ball',p+.13*side+[0,0,.03],.019,'ffffff',5)
        for j in range(6):
            b=.24*j+.23
            K('ball',(sign*.341*sin(b),.355,.377*cos(b)),.014,gold,1)
        last=(.071*sign,.812,-.035)
        for j in range(1,21):
            t=j/20
            pt=(sign*(.071+.37*t),.813+.065*sin(4*t)-.24*t*t,-.035-.15*sin(3*t))
            rod(last,pt,.013-.007*t,gold,1,1)
            last=pt
        K('ball',last,.018,gold,1)
    K('ball',(0,.48,.334),(.085,.108,.023),gold,1,(-.37,0,0))
    K('orb',(0,.483,.35),(.057,.071,.032),'00dada',4,(-.37,0,0))
    for side in (-1,1):
        for mode in ('tail','arm','top'):
            if mode=='top' and side==-1:continue
            def fin(u,v):
                if mode=='tail':
                    return side*(.008+.56*u**1.3*v+.09*np.sin(pi*v)), -.94-v*(.43+.4*u**1.3+.04*np.sin(23*u)*v**5),.05*np.sin(u*6+v*5)*v+.12*v*u
                if mode=='arm':
                    return side*(.28+(.31+.19*u)*np.sin(v*1.65)), .21-.24*u-(.27+.32*u)*v**1.3,-.033+.13*np.sin(4*v+u)*v
                return .018*np.sin(12*u)*v,.29-u*.87-v*.22,profile(.29-u*.87)*1.07+v*(.18*np.sin(u*pi)**.65+.045)
            name=mode+str(side)
            grid(name,54,30,fin)
            K(name,(0,0,0),1,red,6)
            for j in range(7):
                for i in range(10):rod(fin(j/6,i*.1),fin(j/6,i*.1+.1),.006*(1-i*.061),gold,1,1)
    for i in range(2):
        K('wire',(0,.155,.38+i*.011),.086-i*.018,gold,1)

wall=['fff0cf','fffcf0','fffdfa','fff8eb','ffe5bf','ffd497']
sea=['0083b9','065cb4','00a7ad','2666b3','20658d']
pinks=['ff2470','fa1661','ff5097','ff85a4','de1264']
greens=['377447','71b939','238851','aed846','4caa49','227153']
def bouquet(x,y,z,r,fruit=False):
    for i in range(13):
        b=R(0,tau);a=R(0,1.3)
        p=(x+r*cos(b)*sin(a),y+r*sin(b)*sin(a),z+r*(cos(a)-.45))
        add('bud',p,(.36*r,.3*r,.275*r),pick(greens),7)
        for k in range(4):
            q=np.array(p)+np.array([R(-.26,.26),R(-.26,.26),R(-.05,.32)])*r
            add('leaf',q,(.105*r,.32*r,.32*r),pick(greens),7,(R(-1,1),0,R(0,tau)))
            if k<=1 and rng.random()<.74:
                q[2]+=.164*r
                if fruit:add('ball',q,(.11*r,.12*r,.15*r),'ffb918',2)
                else:
                    add('bud',q,(.174*r,.15*r,.185*r),pick(pinks),7)
                    for m in range(3):add('pea',q+np.array([.13*cos(m*2.1),.13*sin(m*2.1),.09])*r,(.105*r,.15*r,.1*r),pick(pinks),7)
def plaza():
    add('box',(0,10,-.78),(22,31,.08),'f8ead2',8)
    for r,z,c in [(4.1,-.28,'ffe1a3'),(4,.05,'1470ac'),(4,.24,'fff2cf'),(3.91,.37,'ffbd45')]:
        add('ring',(0,0,z),(r,r,2.7),c,2)
    for i in range(48):
        a=i*tau/48
        p=(4*cos(a),4*sin(a),.30)
        add('box',p,(.205,.245,.054),pick(['fcfcdf','1176be','ffcb47']),2,(0,0,a))
        if i%5==1 and abs(cos(a))>.42:
            bouquet(4.65*cos(a),4.65*sin(a),.58,.81,i%2)
    for r in (.45,.52,1.78,1.89,2.36,2.71,3.54):
        add('wire',(0,0,-.669),(r,r,.47),'0358af',2)
    for i in range(28):
        a=i*tau/28
        for r in [1.18,2.13,3.1]:
            add('ball',(r*cos(a),r*sin(a),-.675),(.44 if r!=2.13 else .19,.09,.019),pick(['0058be','0095c1','ffc03d']),2,(0,0,a+.16))
    for i in range(105):
        a=R(0,tau);r=R(1.48,3.88)
        add('leaf',(r*cos(a),r*sin(a),.036),(.046,.089,.056),pick(pinks+['ffffff','ffffbd']),7,(0,0,a))
    for i in range(9):
        a=R(0,tau);r=R(2.2,3.63)
        add('ball',(r*cos(a),r*sin(a),.078),(.134,.18,.135),'ffbd09',2,(.2,.3,a))
def surfaces():
    grid('plane',1,1,lambda u,v:(2*u-1,2*v-1,0))
    add('plane',(0,19,0),(3.86,22.4,1),'ffffff',9,None,2)
    add('plane',(0,0,0),(4,4,1),'ffffff',9,None,2)
    add('plane',(0,120,-10),(390,300,1),'ffffff',9,None,2)
    add('box',(0,105,-16),(380,290,.5),'f8eab9',10)
    for side in (-1,1):
        for i in range(20):
            y=i*2+2
            x=side*5.8
            add('box',(x,y,-.15),(2,.99,.59),pick(wall))
            add('box',(x,y,.489),(2.09,.985,.068),'ffe9c4')
            if i%3==0:
                add('post',(side*3.93,y,1.03),(.084,.084,.56),pick(sea))
                add('ball',(side*3.93,y,1.61),.106,gold,1)
                bouquet(side*4.54,y,.88,.66,i%2)
    for y in (14,33):
        add('arch',(0,y,1.4),(3.8,1.34,2.6),'ffdea8')
        for s in (-1,1):
            add('spandrel',(0,y+1.33*s,1.4),(3.8,1,2.6),ivory)
            add('half',(0,y+1.37*s,1.4),(3.8,1.42,2.62),'f8bd6b')
            add('box',(0,y,4.24),(4.2,1.4,.24),ivory)
            rod((-4,y+s*1.25,5.32),(4,y+s*1.25,5.32),.068,'185f9c')
            for j in range(17):add('cyl',(j*.5-4,y+s*1.25,4.91),(.053,.053,.41),'1a77ae')
            for i in range(6):
                bouquet(s*(4.04-.62*i),y-1.42,4.58,.68,False)
        for i in range(11):
            a=pi*.05+i*.09*pi
            add('box',(3.81*cos(a),y-1.47,1.4+2.64*sin(a)),(.17,.14,.12),pick(sea),2,(0,-a,0))
koi();plaza();surfaces()
