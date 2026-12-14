from pathlib import Path
import numpy as np,sys,time as clock
from math import *
from PIL import Image
import gl as g
import forms as f
src=Path(__file__).parent
out=src.parent/'out'
def unit(v):
    return v/np.linalg.norm(v)
def view(eye,at,roll=0):
    z=unit(np.subtract(eye,at))
    x=unit(np.cross([0,0,1],z));y=np.cross(z,x)
    x,y=x*cos(roll)+y*sin(roll),y*cos(roll)-x*sin(roll)
    a=np.eye(4);a[:3,:3]=np.array([x,y,z]);a[:3,3]=-a[:3,:3]@eye
    return a
def transform(p,r=np.eye(3)):
    a=np.eye(4);a[:3,:3]=r;a[:3,3]=p
    return a
def file(name):return (src/name).read_text('utf-8-sig')
import town, tides, details, quest, returning, skyport
from flight import shot
import lagoon, atlantis, voyage, pico, interface, harbour
def init(width,height):
    global W,H,groups,lit,water,sky,shadow,grade,A,B,C,S,D,bakes,static,sun
    W,H=width,height
    groups=f.compile_all()
    head=file('common.glsl')
    vs=file('scene.vert')
    ss=file('screen.vert')
    shadow=g.Program(vs,'void main(){}')
    lit=g.Program(vs,head+file('scene.frag'))
    water=g.Program(vs,head+file('water.frag'))
    sky=g.Program(ss,head+file('sky.frag'))
    grade=g.Program(ss,head+file('overlay.glsl')+interface.prepare()+file('journal.glsl')+file('grade.frag'))
    A=g.Target(W,H,0);B=g.Target(W,H,2);C=g.Target(W,H,4);S=g.Target(4096,4096,6,True)
    g.ClearColor(.2,.8,1.,1.)
    D=g.Target(W,H,16)
    g.func("BlendColor",None,g.F,g.F,g.F,g.F)
    bakes=[]
    sun=unit(np.array([.46,-.57,.96]))
    static={}
    g.Enable(2929)
    for i,axis in enumerate([sun,[-1.,0.,.49],[1.,0.,.52],[.05,-1.,.62],[.06,1.,.63],[.11,.02,1.],[.6,.6,1.]]):
        r=unit(np.asarray(axis))
        mid=np.array([0.,65.,5.])
        m=np.diag([.011,.010,-.006,1.])@view(mid+r*70.,mid)
        m[2,3]-=.42
        bakes.append(g.Target(6144 if i==0 else 2480,6144 if i==0 else 2480,8+i,True))
        g.Clear(256)
        shadow.use(vp=m,model=np.eye(4),time=0.,group=0)
        for mesh in groups[0]:mesh.draw()
        static['baked'+str(i)]=9+i
        static['m'+str(i)]=m
    print('GL ready',W,H,flush=True)
def render(t,jx=0.,jy=0.,sample=1,read=True):
    realtime=t
    playback=t=voyage.retime(t)
    movie=t=voyage.clock(t)
    deep=lagoon.E<=movie<lagoon.X
    if movie>=lagoon.X:t=movie-24.
    fish,eye,at,angle,roll,orient=lagoon.shot(t) if deep else voyage.frame(t,playback)

    fish,eye,at,angle,roll,orient=voyage.lenses(realtime,fish,eye,at,angle,roll,orient)
    focus=fish.copy()
    span=23.
    sunvp=np.diag([1/span,1/span,-.01,1.])@view(focus+sun*55,focus)
    sunvp[2,3]-=.55
    V=view(eye,at,roll)
    fl=1/tan(radians(angle)*.5)
    proj=np.array([[fl*H/W,0,0,0],[0,fl,0,0],[0,0,-1.00018,-.090008],[0,0,-1,0]])
    proj[0,2]=jx*2/W;proj[1,2]=jy*2/H
    if playback>92.28:
        proj[0,2]-=.424*voyage.curve(92.28,93.29,playback)
        proj[1,2]-=.125*voyage.curve(93.15,93.57,playback)*(1.-voyage.curve(93.9,94.45,playback))
    vp=proj@V
    kw=dict(**static,**interface.markers(playback,vp),playback=float(playback),deep=int(deep),movie=float(movie),time=float(t),sunvp=sunvp,sun=sun,eye=eye,fish=fish,shadows=7,scene=0,depth=1,right=V[0,:3],up=V[1,:3],fwd=-V[2,:3],aspect=W/H,fl=fl)
    models={0:np.eye(4),1:transform(fish,orient),2:np.eye(4)}
    models.update({3:models[0],4:models[1],5:models[0],6:models[0],7:transform([5.08*(t-21.16),99.63+(t-22.)*.49,-11.16+.135*sin(t*2.3)],f.rot(.12,.16,-1.06)),8:transform([6.1*(t-31.)-6.*max(0.,30.5-t)**2-1.6*max(0.,29.5-t)**3,141.-1.48*(t-31.),35.44+sin(t*1.55)*.76],f.rot(.075,.03,-1.47)),9:models[0],10:models[0],11:models[0]})
    solid=[0,1,11]
    if t<20 or 43<t<65:solid.append(5)
    if 3.65<t<29.4:solid.append(4)
    if 11<t<27:solid.extend([6,7])
    if 25.7<t<39.:
        models[8][:3,3]+=[0.,min(33.,max(t-31.25,0.)**2*.96),min(12.,max(t-31.25,0.)**2*.42)]
        solid.append(8)
    if 22.8<t<41:solid.append(10)
    skyport.moving(t,models,solid,transform)
    returning.apply(t,models,solid,transform,fish)
    quest.update(t,models,solid,transform)
    pico.move(playback,models,solid,transform)
    harbour.play(playback,models,solid,transform)
    if playback<4.2:
        solid.append(218);models[218]=models[0]
    if deep:
        models[120]=np.eye(4)
        solid=[1,120]
        atlantis.animate(t,models,solid,transform,fish)
    elif 22.25<=t<32.8:
        atlantis.companion(t,models,solid,transform,fish)
    def draw(pr,groupset,projection):
        for gr in groupset:
            pr.use(vp=projection,group=gr,model=models[gr],**kw)
            for m in groups.get(gr,[]):m.draw()
    g.Enable(2929)
    S.use();g.Clear(256)
    draw(shadow,solid,sunvp)
    if deep:
        A.use();g.Clear(16640)
        g.Disable(2929);sky.use(**kw);g.DrawArrays(4,0,3)
        g.Enable(2929)
        kw.update(clipZ=-1000.)
        draw(lit,solid,vp)
        return composite(kw,t,fish,eye,sample,read,lagoon.state(t))
    waterline=0. if t<10.72 or t>52.8 else -10.
    mirror=np.diag([1.,1.,-1.,1.]);mirror[2,3]=2.*waterline
    C.use();g.Clear(16640)
    kw.update(eye=(mirror@[*eye,1.])[:3],clipZ=waterline+.014)
    draw(lit,[0,1,11]+[i for i in solid if i>=70],vp@mirror)
    kw.update(eye=eye,clipZ=-1000.,mirrored=4)
    A.use();g.Clear(16640)
    g.Disable(2929);sky.use(**kw);g.DrawArrays(4,0,3)
    g.Enable(2929)
    draw(lit,solid,vp)
    B.copy(A)
    draw(water,[2]+([9] if 24<t<42 else []),vp)
    A.copy(B)
    kw.update(scene=2,depth=3)
    draw(water,[3],vp)
    return composite(kw,t,fish,eye,sample,read,quest.state(t))
def composite(kw,t,fish,eye,sample,read,hud):
    D.use();g.Disable(2929)
    if sample>1:
        g.Enable(3042);g.BlendColor(0.,0.,0.,1./sample);g.BlendFunc(32771,32772)
    grade.use(journal=20,duckPin=kw["duckPin"],picoPin=kw["picoPin"],shopPin=kw["shopPin"],portPin=kw["portPin"],**voyage.hud(t,kw["playback"],hud),playback=kw["playback"],movie=kw["movie"],deep=kw["deep"],scene=0,depth=1,focus=float(np.linalg.norm(eye-fish)),time=float(t))
    g.DrawArrays(4,0,3)
    g.Disable(3042)
    frame=D.pixels() if read else None
    err=g.GetError()
    if err:raise Exception(err)
    return frame
if __name__=='__main__':
    W=int(sys.argv[1])
    init(W,W*9//16)
    for i in sys.argv[2:]:
        start=clock.monotonic()
        img=Image.fromarray(render(float(i)))
        print(i,clock.monotonic()-start,flush=True)
        if W>1200:img=img.resize((1152,648),Image.Resampling.LANCZOS)
        img.save(out/('t'+i+'.jpg'),quality=94)
