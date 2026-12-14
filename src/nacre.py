"""Blown glass, mother-of-pearl and shell inlays. All measurements in screen points."""
from math import *
from PIL import Image,ImageColor
import numpy as np
sea='#055280';inkblue='#06426a';teal='#007b89';white='#ffffff';sunny='#ffd055'
tones={
 'foam':['#ffffff','#d5ffff','#9ce6ef','#edfffc'],
 'sky':['#b3fffd','#37daeb','#069ccf','#4ef5ed'],
 'rose':['#ffdfb6','#ff9175','#fa536a','#ffbd8b'],
 'aqua':['#affff0','#32efd1','#00b9bd','#45efe3'],
 'sun':['#fffad2','#ffe576','#ffad35','#fff09e'],
 'lilac':['#ffeefe','#e5bcff','#a687f4','#ffcbf0'],
 'milk':['#ffffff','#f2ffff','#d5faff','#fffce8'],
 'pearl':['#ffffff','#ffeaff','#98daf8','#fff8ec']}
def glass(x,y,w,h,tone='foam',r=None,alpha=231,shadow=5):
    r=min(h/2,w/2) if r is None else r
    nx,ny=round(w*2),round(h*2)
    u,v=np.meshgrid(np.arange(nx,dtype=float)*.5+.25,np.arange(ny,dtype=float)*.5+.25)
    dx=np.abs(u-w/2)-w/2+r
    dy=np.abs(v-h/2)-h/2+r
    d=r-np.hypot(dx.clip(0),dy.clip(0))-np.minimum(np.maximum(dx,dy),0)
    mask=np.clip(2*d+.5,0,1)
    if shadow:
        tint=Image.new('RGBA',(nx,ny),(2,87,129,0))
        tint.putalpha(Image.fromarray((mask*113).astype('uint8')))
        ui.paper.alpha_composite(tint,pt(x,y+shadow))
    t=(v/h+.069*np.cos(5.1*u/w)*(1-v/h)).clip(0,1)
    stops=np.array([ImageColor.getrgb(c) for c in tones[tone]])
    rgb=np.stack([np.interp(t,[0.,.26,.785,1.],col) for col in stops.T],-1)
    gloss=.62*np.exp(-((d-4)/2.8)**2)*(v<h*.35)+.17*np.clip(26*(.46+.085*np.sin(u/w*4+1)-v/h),0,1)
    gloss+=.46*np.exp(-((d-2)/2)**2)*(v>.87*h)
    gloss+=.13*np.exp(-((u+.4*v-w*.24)/(.13*w))**2)
    rim=np.clip(2.85-d,0.,1.)
    gloss=np.maximum(gloss,rim).clip(0,1)
    rgb=rgb+(255-rgb)*gloss[...,None]
    rgba=np.dstack((rgb,mask*(alpha+(255-alpha)*gloss)))
    ui.paper.alpha_composite(Image.fromarray(rgba.astype('uint8')),pt(x,y))
def bead(x,y,r,tone='pearl'):
    glass(x-r,y-r,2*r,2*r,tone,alpha=249,shadow=0)
    dot(x-.3*r,y-.38*r,r*.217,white)
def shell(x,y,r):
    # Scallop with ridged pink enamel, a white lip and a single pearl
    for i in [3,-3,2,-2,1,-1,0]:
        a=i*.371
        ln=r*(1.12-.038*i*i)
        tx=x+ln*sin(a);ty=y+.38*r-ln*cos(a)
        for k,col in [(1.26,white),(1.,'#c14564'),(.87,'#ff7783'),(.7,'#ffae84'),(.52,'#ffe5b4')]:
            rr=r*.236*k
            ex=tx-.123*r*(1.-k);ey=ty+.205*r*(1.-k)
            poly([(x,y+.64*r),(ex-rr*cos(a),ey-rr*sin(a)),(ex+rr*cos(a),ey+rr*sin(a))],col)
            dot(ex,ey,rr,col)
        dot(tx-.085*r,ty-.074*r,.063*r,white)
    bead(x,y+.43*r,.332*r)
def check(x,y,r,c=white):
    path([(x-r*.6,y),(x-.19*r,y+.42*r),(x+.64*r,y-.44*r)],c,r*.25)
def badge(x,y,kind):
    glass(x-33,y-33,66,66,dict(quest='sun',shop='rose',check='aqua',anchor='sky')[kind],alpha=249,shadow=4)
    poly([(x-7,y+30),(x,y+41),(x+7,y+30)],white)
    if kind=='quest':txt(x,y-3,'!',43,'#a85622','h','mm')
    if kind=='shop':
        box(x-14,y-7,28,21,3,white)
        box(x+1,y+1,8,13,2,'#ee6d65')
        for i in range(5):
            c='#fffede' if i%2==0 else '#ffba59'
            box(x-17+i*7,y-14,7,15,3,c)
    if kind=='check':check(x,y,22)
    if kind=='anchor':
        dot(x,y-12,5,None,white,3)
        path([(x,y-8),(x,y+13)],white,3.8)
        path([(x-9,y-4),(x+9,y-4)],white,3.4)
        path([(x-15,y+1),(x-11,y+9),(x,y+14),(x+11,y+9),(x+15,y+1)],white,3.8)
    dot(x-17,y-18,3.4,white)
def key(x,y,k,w=44,on=False):
    glass(x,y,w,36,'sun' if on else 'sky',14,255,2)
    txt(x+w*.5,y+16,k,19,inkblue,'h','mm')
def paint(lib):
    global ui
    ui=lib
    globals().update({k:getattr(ui,k) for k in ['path','dot','star','poly','box','pt','section','txt','coin','font']})
    ui.fy['h']='seguibl.ttf'
    for label,kind in [('JOB','quest'),('SHOP','shop'),('DONE','check'),('PORT','anchor')]:
        section(label,76,83);badge(38,36,kind)
    section('CONTRACT',580,284)
    glass(6,7,562,262,'milk',43,221,7)
    glass(31,28,212,41,'aqua',19,254,3)
    txt(137,47,"Pico’s shop",23,inkblue,'b','mm')
    txt(39,101,'Collect 10 coins',40,inkblue,'h')
    txt(40,151,'Reward',24,teal,'b')
    txt(148,151,'Sun charm',25,sea,'b')
    coin(484,110,52)
    star(532,72,13,white);star(430,135,10,white)
    bead(497,41,12);bead(534,152,8,'rose')
    for i in range(2):
        if i:section('ACCEPT',218,67)
        x,y=(3,2) if i else (30,190)
        glass(x,y,208,60,'sun' if i else 'aqua',alpha=255,shadow=3)
        key(x+16,y+11,'E',44,True)
        txt(x+74,y+27,'Accept',26,inkblue,'b')
        if not i:
            key(361,202,'Esc',58);txt(430,218,'Leave',23,sea,'b')
    for label,k,title in [('OFFER','E','Talk to Pico'),('HANDOVER','E','Give 10 coins')]:
        section(label,298,66)
        glass(5,3,286,56)
        key(21,12,k);txt(84,29,title,25,inkblue,'b')
    section('ROOM',280,76)
    glass(17,5,251,59)
    coin(39,34,32)
    txt(85,33,'Coins',24,inkblue,'b')
    section('TOTEM',80,80)
    coin(40,40,36)
    for j in range(11):
        section('C'+str(j),88,48)
        txt(33,22,str(j),27,teal if j==10 else inkblue,'h','rm')
        txt(39,23,'/ 10',22,sea,'b')
    for label,title,sub in [('TAKEN','New mission','Collect 10 coins'),('FOUND','All 10 coins!','Go back to Pico'),('PAID','Sun charm','Added to your bag')]:
        section(label,369,106)
        glass(6,3,355,94,'milk',38)
        if label!='PAID':coin(54,50,32)
        else:
            star(54,50,37,'#ff9b32',8);star(54,50,31,'#ffdb4f',8);bead(54,50,14,'aqua')
        txt(102,31,title,25,inkblue,'h')
        txt(102,66,sub,22,teal,'b')
    section('TABLABEL',183,68)
    glass(3,3,175,55);key(15,12,'Esc',57);txt(86,29,'Menu',23,inkblue,'b')
    section('USEKEY',48,43);key(2,2,'E',44,True)
    section('SPARKLE',72,72);star(36,36,35,white)
    section('SCALLOP',100,102);glass(6,5,88,88,'sky',alpha=252,shadow=5);shell(50,53,35)
    section('LIT',32,32);star(16,16,15,'#fe8c29',5);star(16,15,13,'#ffdc3c',5);dot(14,12,2,white)
    for i,name in enumerate(['Collect 3 suns','Find the whale','Open 3 gates','Find the fountain','Tide restored!','','','','','','Find the keeper','Wake the keeper','Pulse unlocked!','Open the gate']):
        if not name:continue
        w=round(font('b',29).getlength(name)/2)+151
        section('GOAL'+str(i),w,89)
        glass(15,4,w-23,75,'milk',36,218,5)
        txt(84,28 if i in (0,2) else 39,name,29,inkblue,'b')
        if i in (0,2):
            for j in range(3):star(98+32*j,61,12,'#66b8ce',5)
        dot(w-28,22,4,white);dot(w-38,17,2,white)
    for i,k,title in [(5,'Space','Jump'),(6,'Shift','Boost'),(7,'Ctrl','Dive'),(8,'E','Take light'),(9,'Space','Roll'),(14,'E','Sing'),(15,'Q','Pulse')]:
        w=round(font('b',27).getlength(title)/2)+153
        section('ACT'+str(i),w,84)
        glass(4,4,w-10,67)
        glass(16,13,91,47,'sky',21,253,3)
        txt(61,34,k,22,inkblue,'h','mm')
        txt(119,35,title,27,inkblue,'b')
    section('ACTIVE',104,58);glass(6,3,91,47,'sun',21,255,2)
