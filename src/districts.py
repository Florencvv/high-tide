from forms import *
import math
# Local axes: +Y points away from the principal facade.
def building(x,y,z,w,d,h,angle,detail,chapel=False):
    near=abs(x)<11 and y<44
    local=random.Random(round(138*x+73*y))
    choose=local.choice
    uniform=local.uniform
    stucco=choose(['f7e7c7','ffe6c5','fff7e6','ffe9c4','fff8da','ffdfb6','f9e3ce','ffbc8f','f7cd96','f2ebd6','f2dec1','e9c6a9','dfecde'])
    if chapel:stucco='fffbef'
    brick=choose(['c25331','cc6541','bf4f20','dc6332','ac3b26'])
    trim=choose(['fff9dd','ffede4','f7e4c2'])
    paint=choose(['18516a','2c716a','085f91','095393','22757d','196384','25777c','1e4375','427464'])
    metal='30484a';wood='99593a'
    glass=choose(['123447','162e34','163850','22404a'])
    blue=choose(['0368a7','157fae','1679b9','065298'])
    M=rot(0,0,angle)
    origin=np.array([x,y,z])
    def put(sh,p,s,c=stucco,m=0,r=None):
        add(sh,origin+M@p,s,c,m,M if r is None else M@rot(*r))
    def box(p,s,c=stucco,m=0):put('box',p,s,c,m)
    def bar(a,b,r,c,m=0):
        rod(origin+M@a,origin+M@b,r,c,m)
    def ledge(Z,q,t,c=trim):
        box((0,0,Z),(w+q,d+q,t),c,28)
    levels=max(2,round(h/3.2))
    H=h/levels
    nx=max(2,round(w*.94))
    rounded=local.random()<.57
    porch=local.random()<.4
    garden=local.random()<.46
    awning=(near and local.random()>.33) or (detail and local.random()>.55)
    col=choose(['df5533','0090a5','f0a92c','ce5646','138a99','d89b58'])
    # Build pierced facades from piers and lintels.
    box((0,.176,h*.5),(w,d-.176,h*.5))
    box((0,0,-.52),(w+.025,d+.035,.535),'c69c76',28)
    for k in range(levels):
        middle=k*H
        sill=middle+H*.212;top=middle+H*.78
        if k>0:ledge(middle,.051,.041)
        for i in range(nx):
            door=k==0 and i==nx//2
            left=-w+i*2*w/nx
            X=left+w/nx
            a=min(.63,w/nx*.52) if not door else min(.76,w/nx*.63)
            low=middle if door else sill
            b=(top-low)*.5
            Z=low+b
            Y=-d
            sidegap=(w/nx-a)/2
            for s in (-1,1):
                box((X+s*(a+sidegap),Y+.176,middle+H*.5),(sidegap+.0004,.176,H*.5))
            box((X,Y+.176,(middle+H+top)*.5),(a,.176,(middle+H-top)*.5))
            if not door:box((X,Y+.176,(low+middle)*.5),(a,.176,(low-middle)*.5))
            box((X,Y+.297,Z),(a,.036,b),glass if not door else paint,30 if not door else 31)
            for s in (-1,1):
                box((X+s*(a+.054),Y-.051,Z),(.062,.066,b+.057),trim,28)
            for h0 in [-1,1]:
                box((X,Y-.059,Z+b*h0),(a+.15,.127 if h0<0 else .089,.06),trim,28)
            box((X,Y+.208,Z),(.025,.033,b),trim if not door else wood)
            for j in range(1,4):
                box((X,Y+.204,low+j*.5*b),(a,.033,.026),trim if not door else wood)
            if rounded or door:
                put('cyl',(X,Y-.024,top),(a,a*.65,.026),paint if door else glass,30,(pi/2,0,0))
                put('half',(X,Y-.098,top),(a+.076,.82,a*.65),trim,28)
                for s in (-1,1):
                    bar((X,Y-.1,top),(X+s*.69*a,Y-.1,top+.45*a),.019,trim)
                box((X,Y-.117,top),(a+.14,.051,.048),trim)
                box((X,Y-.092,top+.628*a),(.089,.11,.105),trim,28)
            else:
                box((X,Y-.076,top+.12),(a+.188,.158,.039),trim,28)
            if door:
                for s in (-1,1):
                    for j in range(3):
                        box((X+s*.44*a,Y+.147,low+.39+j*.585),(a*.34,.03,.241),paint,31)
                        box((X+s*.44*a,Y+.109,low+.39+j*.585),(a*.26,.02,.16),wood,31)
                put('ball',(X+.105,Y+.031,Z),.072,gold,1)
                for j in range(2):
                    box((X,Y-.14-.2*j,low+.054-.127*j),(a+.23,.23,.09),trim,28)
            else:
                for s in (-1,1):
                    ax=min(.245,sidegap*.78)
                    Xs=X+s*(a+ax+.12)
                    box((Xs,Y-.091,Z),(ax,.065,b),paint,31)
                    for dx in [-1,1]:box((Xs+dx*(ax-.021),Y-.16,Z),(.024,.03,b),paint,31)
                    if near or detail:
                        for k2 in range(12):
                            put('box',(Xs,Y-.166,low+b*(k2+.61)/6),(ax-.027,.028,b/17),paint,31,(.35,0,0))
                    box((Xs,Y-.167,Z),(ax,.027,.039),metal)
                    put('bud',(Xs,Y-.219,Z),.029,gold,1)
            if not door and (detail or local.random()<.47) and local.random()>.39:
                box((X,Y-.226,low+.11),(a+.08,.176,.143),brick,28)
                for j in range(5):
                    put('bud',(X+(j-2)*.24,Y-.32,low+.297),(.27,.183,.21),choose(greens),7)
                    put('bud',(X+(j-2)*.24,Y-.415,low+.38),(.16,.131,.163),choose(pinks),7)
        if k>0 and (porch or local.random()<.36):
            Z=middle+.08
            size=w*uniform(.63,.91)
            box((0,-d-.431,Z),(size,.55,.084),trim,28)
            for s in (-1,1):
                box((0,-d-.927,Z+.545+s*.38),(size,.034,.029),metal)
                box((s*size,-d-.48,Z+.91),(.029,.465,.039),metal)
                put('box',(s*.83*size,-d-.394,Z-.32),(.066,.475,.058),wood,31,(.64,0,0))
            count=int(size*8)
            for j in range(count+1):
                X=(j/count-.5)*size*2
                box((X,-d-.924,Z+.51),(.015,.021,.43),metal)
                if detail:
                    put('ring',(X,-d-.93,Z+.56),(.116,.221,.32),metal,0,(pi/2,0,0))
            for j in range(4):
                X=uniform(-size+.29,size-.29)
                put('pot',(X,-d-.47,Z+.38),(.168,.168,.261),brick,28)
                put('bud',(X,-d-.47,Z+.68),(.29,.29,.49),choose(greens),7)
        for s in (-1,1):
            for j in range(3):
                Y=d*(j-1)*.62
                p=(w*s,Y,middle+.51*H)
                box(p,(.036,.47,.763),trim)
                box((s*(w+.048),Y,p[2]),(.027,.39,.69),glass,30)
                for q in (-1,1):
                    box((s*(w+.062),Y+q*.568,p[2]),(.075,.156,.72),paint,31)
                    box((s*(w+.069),Y,p[2]+q*.77),(.159,.57,.047),trim)
                    box((s*(w+.082),Y,p[2]+q*.24),(.019,.37,.025),trim)
                box((s*(w+.083),Y,p[2]),(.02,.022,.7),trim)
    for s in (-1,1):
        for j in range(int(h/.38)):
            put('box',(s*(w-.094),-d+.075,j*.38+.19),(.17+(j%2)*.061,.144,.174),trim,28)
        put('post',(s*(w-.072),-d-.124,h*.5),(.046,.046,h*.5),metal)
    ledge(h-.27,.076,.067)
    ledge(h-.12,.15,.06)
    ledge(h,.21,.065)
    for j in range(int(6*w)):
        box((-w+j*.327,-d-.046,h-.176),(.061,.151,.159),trim,28)
    if chapel:
        radius=min(w,d)*.78
        put('rod',(0,0,h+.64),(radius,radius,.81),ivory)
        put('orb',(0,0,h+1.23),(radius,radius,radius*1.12),blue,32)
        for i in range(16):
            a=tau*i/16
            put('box',(radius*sin(a),radius*cos(a),h+.61),(.124,.049,.413),ink,0,(0,0,-a))
            put('half',(radius*sin(a),radius*cos(a),h+1.01),(.154,.6,.21),trim,0,(0,0,-a))
        for i in range(3):put('ring',(0,0,h+1.13+i*.12),(radius,radius,.97),gold if i==1 else ivory,1)
        top=h+1.23+radius*1.12
        put('spire',(0,0,top+.46),(.12,.12,.65),gold,1)
        put('ball',(0,0,top+.17),.18,gold,1)
    elif not garden:
        for i in [-1,1]:
            put('box',(0,i*d*.51,h+.35),(w+.22,d*.55+.08,.129),brick,11,(-i*math.atan(.71/d),0,0))
        box((.62*w,.23*d,h+.52),(.29,.26,.61),trim)
        box((.62*w,.23*d,h+1.12),(.36,.33,.06),brick)
        for q in [-1,1]:put('post',(.62*w+q*.137,.23*d,h+1.293),(.092,.092,.17),brick)
    else:
        for i in [-1,1]:
            box((0,d*i,h+.23),(w,.1,.23),trim)
            box((w*i,0,h+.23),(.1,d,.23),trim)
        if porch:
            for i in (-1,1):
                for j in (-1,1):box((w*.73*i,d*.72*j,h+1.18),(.072,.072,1.18),wood,31)
                box((0,d*.72*i,h+2.32),(w*.81,.066,.075),wood,31)
            for j in range(13):
                box((w*.123*(j-6),0,h+2.4),(.071,d*.81,.053),wood,31)
                if j%2==0:put('bud',(w*.123*(j-6),-d*.72,h+2.39),(.58,.65,.36),choose(greens),7)
        else:
            box((-.49*w,.28*d,h+.87),(.98,.89,.87))
            box((-.49*w,.28*d,h+1.77),(1.06,1.04,.073),trim)
            box((-.49*w,.28*d-.919,h+.85),(.36,.07,.87),paint,31)
        for i in range(6):
            X=uniform(-.8,.8)*w
            put('pot',(X,-d*.71,h+.42),(.234,.234,.39),brick,28)
            put('bud',(X,-d*.71,h+1.04),(.42,.43,uniform(.42,1.12)),choose(greens),7)
    if awning:
        for j in range(15):
            X=(j-7)*w/8
            c=col if j%2==0 else ivory
            put('box',(X,-d-.76,2.77),(w/15.97,.8,.038),c,33,(.35,0,0))
            box((X,-d-1.49,2.38),(w/15.97,.046,.16),c,33)
            put('bud',(X,-d-1.49,2.27),(w/15.97,.062,.157),c,33)
        for s in (-1,1):
            bar((s*.92*w,-d,1.54),(s*.92*w,-d-1.49,2.48),.032,metal)
            box((s*.92*w,-d-1.48,1.25),(.049,.046,1.24),wood,31)
    elif near:
        for q in (-1,1):
            put('cyl',(w*.84*q,-d-.24,1.46),(.138,.138,1.46),trim,28)
            for j in (.21,2.71,2.92):box((w*.84*q,-d-.24,j),(.241,.239,.069),trim,28)
        box((0,-d-.24,3.04),(w,.49,.089),trim,28)
