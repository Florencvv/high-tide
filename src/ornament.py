"""High Tide pause and rewards. Rounded lettering and sea glass illustrations."""
from math import *
import random
from nacre import glass,bead,shell,check,key,inkblue,sea,teal,white
def plates(ui):
    section,txt,poly,path,gem,box,dot,coin,star,draw,pt=[getattr(ui,x) for x in ('section','txt','poly','path','gem','box','dot','coin','star','draw','pt')]
    rng=random.Random(222)
    def sun(x,y,r):
        for i in range(12):
            a=i*pi/6
            path([(x+k*cos(a)*r,y+k*sin(a)*r) for k in (.88,1.1)],'#ff9d30',r*.088)
        bead(x,y,r*.79,'sun')
    def crest(x,y,k=1.):
        sun(x,y,48*k)
        for i,c in enumerate([white,'#00aed9','#00d1cd']):
            path([(x+j*k*1.6,y+(i*10+12+5*sin(j*.117+i*.4))*k) for j in range(-65+i*8,65-i*8)],c,9*k)
        for j in [-1,1]:
            for i in range(3):bead(x+j*k*(89+i*23),y+k*(-10-i*7),k*(10-3*i),'sky' if i==0 else 'pearl')
    section('BRAND',670,260)
    crest(335,69)
    for dy,col,edge,stroke in [(10,'#018ebd','#0084af',8),(4,white,white,9),(0,'#1ad1d8','#005689',4)]:
        draw.text(pt(335,160+dy),'HIGH TIDE',fill=col,font=ui.font('h',103),anchor='mm',stroke_width=stroke*2,stroke_fill=edge)
    # Foam crossing the wordmark
    x,y=pt(335,160)
    from PIL import Image,ImageDraw
    mask=Image.new('L',(1340,520))
    ImageDraw.Draw(mask).text((670,320),'HIGH TIDE',font=ui.font('h',103),anchor='mm',fill=255)
    for j in range(210):
        h=j/210
        col=(int(100*h+45),int(175+75*h),int(216+33*h))
        ui.paper.paste(col,(*pt(0,218-.5*j),*pt(670,218.5-.5*j)),mask.crop((0,436-j,1340,437-j)))
    for i in range(24):
        xx=rng.uniform(76,590);yy=rng.uniform(126,185)
        if all(mask.getpixel((round(xx*2)+a,round(yy*2)+b)) for a in [-6,0,6] for b in [-6,0,6]):
            dot(xx,yy,rng.uniform(1,2.7),white)
    for x,y,r in [(170,103,10),(80,200,12),(581,140,11),(515,99,15)]:star(x,y,r,white)
    section('PAUSE',322,66)
    glass(6,4,310,52,'milk',alpha=227,shadow=4)
    for j in range(2):box(48+j*10,19,6,22,3,teal)
    txt(181,28,'Game paused',25,sea,'b','mm')
    section('ESCAPE',183,68)
    glass(3,3,175,55);key(15,12,'Esc',57,True);txt(86,29,'Menu',23,inkblue,'b')
    def icon(i,x,y):
        color=['aqua','rose','lilac','sky','aqua','sky'][i]
        bead(x,y,34,color)
        if i==0:
            poly([(x-8,y-15),(x+15,y),(x-8,y+15)],white)
        if i==1:
            for j,c in enumerate(['#ffec93',white,'#a8fff6']):
                x0=x-19+j*13
                poly([(x0,y-14+j%2*4),(x0+13,y-14+(1-j%2)*4),(x0+13,y+13+(1-j%2)*4),(x0,y+13+j%2*4)],c)
            dot(x+6,y-6,7,'#f95858');dot(x+6,y-6,3,white);poly([(x,y-3),(x+6,y+5),(x+12,y-3)],'#f95858')
        if i==2:
            box(x-13,y-15,26,32,5,white)
            box(x-7,y-18,14,7,3,'#7c5dcf')
            check(x,y+1,13,'#8861d2')
        if i==3:
            star(x,y,20,white,8)
            dot(x,y,14,white);dot(x,y,8,'#00a4c4')
        if i==4:
            poly([(x-19,y),(x,y-17),(x+19,y)],white)
            box(x-13,y-3,26,17,2,white);box(x-5,y+4,10,10,3,teal)
        if i==5:
            path([(x-20,y+9),(x+20,y+9)],white,3)
            poly([(x-16,y+11),(x+16,y+11),(x+9,y+17),(x-9,y+17)],white)
            poly([(x-1,y-22),(x-1,y+5),(x-16,y+5)],white)
            poly([(x+3,y-17),(x+3,y+5),(x+17,y+5)],'#ffeb8e')
    for i,title in enumerate(['Continue','Map','Missions','Settings','Explore town','Next mission']):
        for active in range(2):
            section(('ON' if active else 'OFF')+str(i),550,104)
            glass(8,3,531,90,'sun' if active else 'foam',alpha=248 if active else 207,shadow=6)
            icon(i,61,48)
            txt(277,44,title,36,inkblue,'h','mm')
            path([(476,36),(488,48),(476,60)],'#b96015' if active else '#058bad',5)
            if active:star(436,30,9,white);dot(450,27,3,white)
            dot(501,24,4,white);dot(491,19,2,white)
    section('POINTER',78,89)
    for off,col,w in [(4,'#0e6186',4),(0,white,4),(0,'#07517a',1.8)]:
        poly([(x+off,y+off) for x,y in [(8,6),(57,37),(35,40),(50,66),(38,72),(23,45),(8,60)]],col if off else '#fffced',col,w)
    poly([(15,19),(40,34),(25,35),(15,45)],'#25cfde')
    dot(25,35,3,white)
    section('AWARD',682,264)
    for i in range(5):
        x=341+(i-2)*76
        y=82+(abs(i-2)**1.5)*12
        if i==2:shell(x,y,67)
        elif i%2:bead(x+(i-2)*12,y,21,'sun')
        else:star(x,y,14,'#ffb134',5)
    for j in [-1,1]:
        bead(341+121*j,67,13)
        bead(341+143*j,45,7,'rose')
        star(341+78*j,39,12,white)
    for dy,col,edge,w in [(6,'#0183b8','#0183b8',8),(0,inkblue,white,7)]:
        draw.text(pt(341,192+dy),'Mission complete!',font=ui.font('h',64),anchor='mm',fill=col,stroke_width=w*2,stroke_fill=edge)
    section('REPORT',600,270)
    glass(6,5,586,249,'milk',48,226,6)
    for i,(label,n) in enumerate([('Open the gates','3 / 3'),('Collect coins','10 / 10')]):
        y=54+i*60
        bead(57,y,21,'aqua');check(57,y,16,white)
        txt(101,y-3,label,30,inkblue,'b');txt(542,y-3,n,29,teal,'h','rm')
    path([(42,157),(554,157)],'#66d1d2',2)
    star(62,202,36,'#ff9827',8);star(62,202,31,'#ffdf55',8);bead(62,202,14,'aqua')
    txt(101,199,'Sun charm',29,inkblue,'h');txt(542,199,'+250 XP',30,'#007a98','h','rm')
    section('TEASER',561,202)
    glass(3,3,552,187,'milk',42,244,6)
    txt(39,51,'New area',23,teal,'b')
    txt(38,99,'Moon Bay',40,inkblue,'h')
    txt(39,146,'Find the lighthouse',22,sea,'b')
    glass(273,17,265,157,'sky',32,252,4)
    # Miniature Moon Bay postcard
    for i in range(35):dot(rng.uniform(301,515),rng.uniform(25,86),rng.uniform(.7,1.9),white)
    dot(458,68,31,'#fff8c2')
    for i,c in enumerate(['#67bcd2','#349ec7','#217fb7']):
        pathpts=[(281,133)]
        for j in range(83):
            x=281+3*j
            y=106+15*i-56*(cos(j*.039+i*.24)**6)+6*sin(j*.41)+rng.uniform(-1,1)
            pathpts.append((x,min(133,y)))
        poly(pathpts+[(527,133)],c)
    for j in range(46):
        x=rng.uniform(305,492);y=rng.uniform(136,161)
        path([(x,y),(x+rng.uniform(3,24),y)],'#fff3a7' if abs(x-452)<22 else '#8efffa',1.4)
    poly([(333,131),(351,115),(393,114),(409,131)],'#096798')
    poly([(351,116),(360,64),(380,64),(390,116)],white)
    for j in range(2):box(355-j*2,72+j*23,30+j*4,11,0,'#ff6763')
    box(355,51,30,16,1,'#ffee83');poly([(349,52),(370,37),(391,52)],'#ef4f55')
    star(370,60,15,white)
    section('SHELL',150,150);shell(75,81,68)
    section('FLOWER',134,136)
    for i in range(5):
        a=tau*i/5+.26
        for j in range(38):
            t=j/38
            x=67+sin(a)*(38-j);y=68-cos(a)*(38-j)
            dot(x,y,20-12*t,(255,round(250-63*t),round(235-194*t)))
    dot(67,68,10,'#ff9b27');dot(64,65,4,'#fff8a2')
    section('SEASTAR',154,154)
    for i in range(5):
        a=tau*i/5+.21
        for j in range(57):
            u=j/57
            x=77+sin(a)*j;y=77-cos(a)*j
            dot(x,y,24-16*u,'#fb6347')
    for i in range(5):
        a=tau*i/5+.21
        for j in range(58):
            u=j/58
            x=77+sin(a)*j;y=74-cos(a)*j
            dot(x,y,21-16*u,'#ff9569')
        for j in [17,29,40,51]:dot(77+sin(a)*j,74-cos(a)*j,4-j*.038,'#ffe5af')
    dot(77,74,7,'#ffeeb1')
