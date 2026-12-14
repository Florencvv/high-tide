"""High resolution HUD typography, inventory icons and illustrated navigation."""
from pathlib import Path
import math,os
from math import sin,cos,pi,tau
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from flight import curve
import gl as gl
scale=2
W=2048
paper=Image.new('RGBA',(W*scale,W*scale))
draw=ImageDraw.Draw(paper)
navy='#062037'; deep='#041a2f'; ink='#10304a';blue='#165265'
ivory='#fff7de';gold='#ffce6d';dim='#badbdc';mint='#7bffe1';ice='#e1ffff'
fy={'s':'seguisb.ttf','b':'segoeuib.ttf','c':'constan.ttf','i':'constani.ttf','d':'georgia.ttf','x':'segoeui.ttf'}
fonts={}
shapes={}
x=y=bottom=0
def section(label,w,h):
    global x,y,bottom,ox,oy
    if x+w+2>W:x=0;y=bottom+3
    assert y+h+1<W,(label,y,h)
    ox=x+1;oy=y+1
    shapes[label]=(ox,oy,w,h)
    x+=w+3;bottom=max(bottom,y+h+1)
def pt(x,y):return round((ox+x)*scale),round((oy+y)*scale)
def bounds(x,y,w,h):return (*pt(x,y),*pt(x+w,y+h))
def font(k,n):
    if (k,n) not in fonts:fonts[k,n]=ImageFont.truetype(str(Path(os.environ['WINDIR'])/'Fonts'/fy[k]),int(n*scale))
    return fonts[k,n]
def txt(x,y,title,n,c=ivory,k='s',anchor='lm',spacing=0,stroke=0):
    f=font(k,n)
    if spacing:
        if anchor=='mm':x-=(sum(f.getlength(ch) for ch in title)/scale+(len(title)-1)*spacing)*.5
        for ch in title:
            draw.text(pt(x,y),ch,font=f,fill=c,anchor='lm')
            x+=f.getlength(ch)/scale+spacing
    else:draw.text(pt(x,y),title,font=f,fill=c,anchor=anchor,stroke_width=round(stroke*scale),stroke_fill=deep)
def box(x,y,w,h,r,c,line=None,b=1):
    draw.rounded_rectangle(bounds(x,y,w,h),radius=r*scale,fill=c,outline=line,width=max(1,round(b*scale)))
def dot(x,y,r,c,line=None,b=1):
    draw.ellipse(bounds(x-r,y-r,2*r,2*r),fill=c,outline=line,width=max(1,round(b*scale)))
def path(points,c,w=2):
    draw.line([pt(*p) for p in points],fill=c,width=round(w*scale),joint='curve')
def poly(points,c,line=None,b=1):
    draw.polygon([pt(*p) for p in points],fill=c)
    if line:path(points+[points[0]],line,b)
def gem(x,y,r,c,line=None,b=1):
    poly([(x,y-r),(x+r,y),(x,y+r),(x-r,y)],c,line,b)
def star(x,y,r,c=gold,n=4):
    poly([(x+sin(i*pi/n)*r*(.36 if i%2 else 1),y-cos(i*pi/n)*r*(.36 if i%2 else 1)) for i in range(2*n)],c)
def coin(x,y,r):
    dot(x,y,r,'#ae5118',ivory,1)
    dot(x,y-r*.05,r*.935,'#ffb937','#ffdf81',2)
    dot(x,y,r*.79,'#123747','#994b12',1)
    dot(x,y,r*.719,'#086475',gold,1)
    for i in range(12):
        a=tau*i/12
        dot(x+sin(a)*r*.865,y+cos(a)*r*.865,.043*r,ivory)
    for i in range(7):
        a=(i-3)*.338
        c=gold if i%2==0 else '#ffab33'
        l=r*(.86-.032*(i-3)**2)
        q=(x+l*sin(a),y+r*.28-l*cos(a))
        path([(x,y+.32*r),q],c,.176*r)
        dot(*q,r*.09,c)
    dot(x,y+.28*r,.154*r,ivory,'#d38320',1)

import sys
import nacre,ornament
nacre.paint(sys.modules[__name__])
ornament.plates(sys.modules[__name__])
def prepare():
    data=np.ascontiguousarray(paper,dtype=np.uint8)
    gl.ActiveTexture(33984+20)
    tex=gl.gen(gl.GenTextures);gl.BindTexture(3553,tex)
    for i,v in [(10240,9729),(10241,9729),(10242,33071),(10243,33071)]:gl.TexParameteri(3553,i,v)
    gl.TexImage2D(3553,0,32856,*paper.size,0,6408,5121,data.ctypes.data)
    src=''.join('const vec4 '+name+'=vec4('+','.join(str(v)+'.' for v in rect)+');\n' for name,rect in shapes.items())
    print('UI atlas height',bottom,flush=True)
    return src
def markers(s,vp):
    def projected(point,a):
        p=vp@np.array([*point,1.])
        if p[3]<.5:return [0.,0.,0.]
        x,y=p[:2]/p[3]
        return [960*(1+x),540*(1-y),a*float(curve(.91,.67,abs(x)))*float(curve(.96,.74,abs(y)))]
    def ramp(a,b,d=.31):
        return float(curve(a,a+d,s)*(1.-curve(b-d,b,s)))
    pico=projected([-3.45,19.86,2.25+.091*sin(4*s)],ramp(7.72,10.65)+ramp(84.48,87.36))
    shop=projected([4.32,31.9,2.33+.073*sin(4*s)],ramp(8.13,10.)+ramp(13.71,15.29))
    from harbour import post,sailor
    # The tip in the 76 x 83 sprite sits 35.5 points below its centre.
    # Mask the interval during which the overhead stream crosses the sightline.
    port=projected(post,ramp(16.76,18.066,.192)+ramp(21.12,23.04,.237))
    port[1]-=35.5*.84
    duck=projected(sailor(s)+[0.,0.,1.824],ramp(15.27,16.91,.198)+ramp(81.47,82.73,.19))
    duck[1]-=35.5*.749
    return dict(picoPin=pico,shopPin=shop,portPin=port,duckPin=duck)
