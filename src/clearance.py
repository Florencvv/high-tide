"""Sample the deformed ray and tail relative to the koi's enclosing sphere."""
import numpy as np
from flight import shot
from forms import rot
u,v=np.meshgrid(np.linspace(-1,1,141),np.linspace(0,1,42))
x=(3.41*u).flatten();y=((v-.5)*2.65*(1-abs(u)**.63)-abs(u)*.94).flatten();z=(.39*np.sin(v*np.pi)*(1-abs(u))-.24*np.sin(u*np.pi)**2).flatten()
x=np.r_[x,np.zeros(151)];y=np.r_[y,np.linspace(-4.06,1.76,151)];z=np.r_[z,np.zeros(151)]
def gap(t):
    fish=shot(t)[0]
    h=z+.28*abs(x)*np.sin(3.21*t+.61*abs(x))+.27*np.sin(y*2.+t*4.)*np.maximum(-y-1.,0.)
    cloud=(rot(.12,.16,-1.06)@np.array([x,y,h])).T+[5.08*(t-21.16),99.63+(t-22.)*.49,-11.16+.135*np.sin(t*2.3)]
    return np.linalg.norm(cloud-fish,axis=1).min()
print('Closest sampled point and time',min((float(gap(i/60)),i/60) for i in range(1200,1501)))
print('23s',gap(23.))


# Distances to approximate obstacle volumes on the way home, in world units.
# Use the same seed and transforms as the animated set.
def course():
    import render as r
    from skyport import moving,mills,fleet
    best={}
    def measure(name,dist,t,j):
        if name not in best or dist<best[name][0]:
            best[name]=(float(dist),t,j)
    for i in range(2051,3267):
        s=i/60.+30.
        t=r.voyage.retime(s)-30.
        actors=r.voyage.lenses(s,*shot(t))[:2]
        models={}
        moving(t,models,[],r.transform)
        if 70 not in models:continue
        for label,p in zip(('koi','camera'),actors):
            for j,(x,y,z) in enumerate(mills):
                q=p-[x,y+2.62,z+6.85]
                # Whole rotor disk, including the tips of the eight spars.
                d=np.hypot(max(0.,np.hypot(q[0],q[2])-5.32),max(0.,abs(q[1])-.12))
                measure(label+' to rotor',d,t,j)
                d=np.hypot(max(0.,np.hypot(p[0]-x,p[1]-y)-2.84),max(0.,abs(p[2]-z-5.7)-5.8))
                measure(label+' to tower',d,t,j)
            for j,(_,_,_,scale) in enumerate(fleet):
                M=models[80+j]
                q=(p-M[:3,3])@M[:3,:3]/scale**2
                d=min(np.linalg.norm(q/[1.,1.,1.24])-1.13,
                      np.hypot(max(0.,np.hypot(*q[:2])-.58),max(0.,abs(q[2]+1.56)-.58)))*scale
                measure(label+' to balloon',d,t,j)
    for what,(d,t,j) in sorted(best.items()):
        print(what,j,'at',round(t,3),'seconds',round(d,3))
if __name__=='__main__':
    import sys
    if '--course' in sys.argv:course()
