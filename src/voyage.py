"""Playback clock, framing and tracked waypoints for Gilded Current."""
from flight import shot,curve,lerp,rot,track,CubicSpline
import numpy as np
from math import *
start=track([[0.,.11],[1.,.93],[2.,1.62],[3.,1.94],[4.67,2.25],[5.3,2.51],[6.,3.],[6.4,3.4]])
# Follow the koi up from the mosaic, then sweep around to its starboard side.
launch=track([
[0,1.65,1.72,1.12,.08,.28,.185,40,6],
[.48,1.85,1.58,.365,.03,.19,.11,42,4],
[1.13,2.65,.43,-.15,.05,.12,.09,48,-4],
[1.98,2.98,-.8,1.41,.03,.11,.08,49,-7],
[2.83,2.58,-1.84,2.16,.0,.22,.11,51,-4],
[3.95,2.32,-1.41,1.96,.0,.14,.07,46,-2],
[5.49,2.58,-.12,1.72,.05,.09,.04,45,-5]],CubicSpline)
dock=track([[9.46,6.46],[9.74,6.74],[10.22,7.071],[10.7,7.174],[12.72,7.318],[13.17,7.44],[13.79,7.87],[14.5,8.5],[14.72,8.72]])
def clock(s):
    if s<6.4:return float(start(s)[0])
    if s<9.46:return s-3.
    if s<14.72:return float(dock(s)[0])
    if s>=92.19:
        k=s-92.19
        return 86.19+1.86*(1.-exp(-k/1.94))+.048*k
    return s-6.
def frame(t,s):
    fish,c,aim,angle,roll,orient=shot(t)
    if s<5.49:
        w=1.-curve(3.22,5.49,s)
        a=launch(s)
        u=min(1.,(s+.17)/2.14)
        fish[2]+=5.91*u*(1.-u) - .136*exp(-((s-2.057)/.142)**2)
        lift=.675*cos(pi*u)*(1.-curve(1.48,2.27,s))+.17*exp(-((s-2.34)/.24)**2)
        orient=rot(lift,-.22*cos(s*3.1+.4)*w,-.15*w*sin(s*2.7))@orient
        c=lerp(c,fish+a[:3],w)
        aim=lerp(aim,fish+a[3:6],w)
        angle=lerp(angle,a[6],w)
        roll=lerp(roll,radians(a[7]),w)
    if 9.45<s<14.9:
        w=curve(9.45,10.94,s)*(1.-curve(12.88,14.9,s))
        c=lerp(c,fish+[2.52,-2.16+.19*(s-11.),1.81],w)
        aim=lerp(aim,[-1.88,19.75,.41],w)
        angle=lerp(angle,46.,w)
        roll*=1-w
        ori=atan2(orient[1,0],orient[0,0])
        orient=rot(.04*w,.085*sin(3.*s)*w,lerp(ori,.97,w))
    if s>=92.28:
        w=curve(92.28,95.26,s)
        # Keep the trailing lobes of the caudal fin inside the basin.
        inset=curve(92.38,93.61,s)*np.array([.59,.78,.062])
        fish+=inset
        c+=inset
        aim+=inset
        a=(s-95.)*.17
        # Move off the overhead orbit without crossing its pole. Keep the
        # mascot in the clear part of the frame as the result card opens.
        angle=lerp(angle,50.,w)+10.5*curve(92.94,93.49,s)*(1.-curve(94.12,95.46,s))
        roll*=1-w
        c=lerp(c,fish+[2.26*cos(a)-.36*sin(a),.36*cos(a)+2.26*sin(a),1.76],w)
        # Ease through the top view with a constant horizontal radius.
        az=lerp(-3.13+(s-92.28)*1.25,.158+a,w)
        k=curve(92.28,93.33,s)
        radius=lerp(1.13,2.29,w)
        c[:2]=lerp(c[:2],fish[:2]+radius*np.array([cos(az),sin(az)]),k)
        aim=lerp(aim,fish-np.array([0.,0.,.035]),k)
        pitch=atan2(orient[2,1],orient[2,2])
        bank=asin(-orient[2,0])
        yaw=atan2(orient[1,0],orient[0,0])
        influence=curve(92.28,93.97,s)
        yaw=lerp(yaw,2.658-.718*(s-92.28),influence)
        orient=rot(lerp(pitch,.037*sin(s*2.),influence),lerp(bank,.068*sin(2.2*s),influence),lerp(yaw,-.66+.54*sin((s-95.)*.43),w))
    return fish,c,aim,angle,roll,orient
def hud(t,s,h):
    if s<4.89:h['hudAlpha']*=float(curve(3.43,4.89,s))
    if 9.48<s<13.9:
        h['keyAlpha']*=float(curve(13.13,13.87,s))
        h['hudAlpha']*=float(1.-curve(9.91,10.8,s)*(1.-curve(13.05,13.85,s)))
    if 84.9<s<87.21:h['keyAlpha']*=float(1.-curve(84.9,85.26,s)*(1.-curve(86.96,87.21,s)))
    if s>91.11:h['hudAlpha']*=float(1.-curve(91.23,92.4,s))
    return h

# The time warp is identity at the beat and has unit slope at both ends.
# Evaluate it before the physics, particle and HUD clocks diverge.
beats=((17.08,.91),(54.13,1.04),(69.5,1.02),(76.5,.9),(83.,.94))
def retime(s):
    for beat,span in beats:
        d=s-beat
        if abs(d)<span:
            return s-.75*d*(1.-(d/span)**2)**3
    return s

def lenses(s,p,c,a,f,r,m):
    if 26.4<=s<29.64:
        k=1.-curve(27.54,29.64,s)
        u=s-26.4
        c=lerp(c,p+np.array([6.-3.2*u,-12.1,10.65]),k)
        a=lerp(a,p+[.64,6.,-2.8],k)
        f=lerp(f,64.,k)
        r=lerp(r,-.077+.051*u,k)
    if 59.02<s<62.68:
        k=curve(59.02,60.29,s)*(1.-curve(61.11,62.68,s))
        u=s-60.
        c=lerp(c,p+[-4.1+1.58*u+6.85*curve(61.,62.23,s),-2.62,-9.6],k)
        a=lerp(a,p+[-4.68+.98*u,5.34,2.1],k)
        f=lerp(f,59.,k)
        r=lerp(r,.09-.073*u,k)
    if 64.93<s<69.2:
        k=curve(64.93,66.68,s)*(1.-curve(67.19,69.2,s))
        u=s-66.
        c=lerp(c,p+[-15.+6.2*u,7.+4.7*u,9.12],k)
        a=lerp(a,p+[2.-1.55*u,-9.,-4.9],k)
        f=lerp(f,67.,k)
        r=lerp(r,-.093+.084*u,k)
    for when,span in beats:
        d=s-when
        if -.19<d<.69:
            hit=curve(-.19,.02,d)*(1.-curve(.02,.69,d))
            f+=hit*(4.73 if when>=69 else 2.84)
            j=.0092*exp(-max(0.,d)*9.)*curve(-.04,.02,d)
            r+=j*sin(d*43.)
            a[2]+=j*np.linalg.norm(c-a)*cos(d*38.)
    return p,c,a,f,r,m
