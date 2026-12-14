"""Broad-phase review of the submerged route using sampled geometry."""
import numpy as np
from scipy.spatial import cKDTree
import render as r
from forms import batches,shapes
import lagoon, voyage
times=np.arange(1224,2775)/60
P=np.array([voyage.lenses(t+6,*lagoon.shot(t))[:2] for t in times])
def check(p,name):
    tree=cKDTree(p)
    d,idx=tree.query(P)
    for k in [0,1]:
        mask=d[:,k] < [2.05,1.18][k]
        for sub in np.split(np.where(mask)[0],np.where(np.diff(np.where(mask)[0])>9)[0]+1):
            if len(sub)==0:continue
            i=sub[d[sub,k].argmin()]
            print(['fish','cam'][k],name,'time',round(times[i],3),'gap',round(d[i,k],2),'pt',np.round(p[idx[i,k]],2))
for (g,s),b in batches.items():
    if g!=120 or s in ('pea','bud','tang','finlet') or s.startswith('filament'):continue
    M=np.array(b)
    M=M[(np.abs(M[:,0,3])<18)]
    vs=shapes[s][0][...,:3].reshape(-1,3)
    v=vs[::max(1,len(vs)//290)]
    points=np.einsum('ijk,nk->inj',M[:,:3,:3],v)+M[:,None,:3,3]
    check(points.reshape(-1,3),s)

# The crown, arms and shell move in local space. Apply the same phase offsets as
# scene.vert before checking their distance to the chase camera and the koi.
from keeper import pose
def sample_actor(group):
    pts=[]
    for (g,s),b in batches.items():
        if g!=group:continue
        vs=shapes[s][0][...,:3].reshape(-1,3)
        v=vs[::max(1,len(vs)//(420 if len(b)==1 else 12))]
        M=np.array(b)
        pts.append((np.einsum('ijk,nk->inj',M[:,:3,:3],v)+M[:,None,:3,3]).reshape(-1,3))
    return np.concatenate(pts)
def smooth(a,b,x):
    k=np.clip((x-a)/(b-a),0.,1.)
    return k*k*(3.-2*k)
def arms(p,t):
    q=p.copy()
    x,y,z=q.T
    f=smooth(1.61,5.,np.hypot(x,y))
    z+=f*.49*np.sin(2.69*t+.87*x+y)
    y+=f*.36*np.cos(2.45*t-.68*x+.5*y)
    x+=f*.29*np.sin(2.18*t-.83*x+z)
    return q
def guardian():
    parts={i:sample_actor(i) for i in [130,133,134]}
    closest={'arms':99,'shell':99,'camera':99}
    for t in np.arange(28*60,40*60)/60:
        fish,eye,_,_,_,M=lagoon.shot(t)
        transforms={}
        pose(t,transforms,[],r.transform,fish)
        for group,p in parts.items():
            local=arms(p,t) if group==130 else p
            T=transforms[group]
            world=local@T[:3,:3].T+T[:3,3]
            name='arms' if group==130 else 'shell'
            closest[name]=min(closest[name],np.linalg.norm(world-fish,axis=1).min())
            closest['camera']=min(closest['camera'],np.linalg.norm(world-eye,axis=1).min())
    print('Koi centre and camera distances',closest)
guardian()
def school():
    for name in ['medusa','tang']:
        M=np.array(batches[120,name])
        sz=np.abs(M[:,0,0])
        x,y,z=M[:,:3,3].T
        near=[(999,0),(999,0)]
        for t,actors in zip(times,P):
            if name=='medusa':
                a=x+.47*np.sin(t+z)+.13*np.sin(2.9*t+y)
                b=y
                c=z+.57*np.sin(.56*(t*2.9+y))+.138*np.cos(t*2.9+y)
            else:
                a=x+3.21*np.sin(t*.89+z*.18)
                b=y+.47*np.sin(t*1.18+x)
                c=z+.64*np.sin(t*1.33+y*.51)+((z>10)&(y>52)&(y<80))
                evade=smooth(39.02,39.58,t)*(1-smooth(41.38,41.96,t))*((y>73)&(y<89)&(z<9.5))
                c-=3.17*evade
                a+=1.38*evade
                rise=smooth(25.28,26.86,t)*(1-smooth(28.71,29.96,t))*((y>34)&(y<46)&(x>0))
                c+=rise*np.maximum(0.,7.75+.248*(y-37.)+.144*np.sin(x*2.+t*2.)-c)
                c+=1.83*(1.-smooth(.59,2.38,np.linalg.norm(np.stack([a,b,c],axis=1)-actors[0],axis=1)))
            for k,actor in enumerate(actors):
                d=np.linalg.norm(np.stack([a,b,c],axis=1)-actor,axis=1)-sz*1.19
                near[k]=min(near[k],(float(d.min()),round(float(t),3)))
        print(name,'closest to koi and camera',near)
school()
