"""Ferry landing and the duck who greets the player at the canal lip."""
from forms import *
from flight import curve

# Absolute bottom of the map pin, shared with the geometry.
post=np.array([-14.7,64.4,-8.25])
sea='055080';cyan='03c9cf';coral='ff4838';oak='a14a22';yellow='ffbf0b'
def landing():
    def put(sh,x,y,z,size,c,m=0,r=None):
        add(sh,post+[x,y,z],size,c,m,r,210)
    def wood(a,b,r,c,m=0):rod(post+a,post+b,r,c,m,210)
    for i in range(25):
        x=.28-i*.314
        w=1.65 if i<10 else .86
        put('box',x,1.19,-1.118,(.151,w,.114),['cd7138','e0954e','d68541'][i%3])
        if i<10:
            for y in [-.283,2.669]:put('cyl',x,y,-.985,(.026,.026,.015),gold,1)
    for y in [-.462,2.842]:
        put('box',-1.11,y,-1.16,(1.59,.058,.176),sea)
        put('box',-1.11,y,-1.047,(1.59,.063,.029),ivory)
    for x,y in [(0,0),(-2.39,0),(0,2.41),(-2.39,2.41),(-4.89,.52),(-4.89,1.86)]:
        put('cyl',x,y,-1.53,(.139,.139,1.34),sea)
        for k in range(3):put('cyl',x,y,-.84+.24*k,(.15,.15,.053),ivory)
        put('cyl',x,y,-.198,(.174,.174,.059),gold,1)
        put('orb',x,y,-.105,(.149,.149,.112),gold,1)
    for y in [0,2.41]:
        for i in range(10):
            def rope(j):return (-.239*j,y,-.31-.251*sin(j*pi/10))
            wood(rope(i),rope(i+1),.027,'ffcf7e')
    # A canvas roof covers the shore end. Keep the seaward end clear.
    for x in (-2.47,-4.75):
        for y in (.49,1.93):
            wood((x,y,-1.04),(x,y,.61),.065,oak)
            put('orb',x,y,.603,.11,gold,1)
    for j in range(9):
        x=-4.89+.31*j
        col=coral if j%2==0 else ivory
        for sign in (-1,1):
            put('box',x,1.21+sign*.512,.729,(.156,.583,.06),col,0,(-.454*sign,0,0))
            put('ball',x,1.21+sign*1.022,.447,(.159,.062,.167),col)
    for x,y in [(-2.,.29),(-1.54,.29),(-2.,.76)]:
        put('cyl',x,y,-.73,(.218,.218,.268),oak)
        for z in (-.905,-.553):put('ring',x,y,z,.224,gold,1)
    for j in range(10):
        put('ball',-2.+.14*cos(3.88*j),.29+.126*sin(3.88*j),-.451+j*.008,.062,yellow)
    put('rim',-.98,-.538,-1.14,(.39,.38,1.),coral,0,(pi/2,0,0))
    for j in range(4):
        put('box',-.98+.39*cos(j*pi/2),-.543,-1.14+.39*sin(j*pi/2),(.074,.131,.071),ivory)
landing()

def duck():
    def part(sh,x,y,z,size,c,m=0,r=None,g=211):add(sh,(x,y,z),size,c,m,r,g)
    # Inflatable cork float with a striped canvas cover, stitched rope and grab lines.
    def torus(u,v):
        rr=.582+.155*np.cos(tau*v)
        return rr*np.cos(tau*u),rr*np.sin(tau*u),.147*np.sin(tau*v)
    grid('life',96,22,torus)
    part('life',0,0,.139,1.,coral)
    def stripe(u,v):
        a,b,d=torus((u-.5)*.069,v)
        return a*1.011,b*1.011,d*1.045
    grid('stripe',9,20,stripe)
    for i in range(6):
        part('stripe',0,0,.139,1.,ivory,0,(0,0,tau*i/6.))
    part('wire',0,0,.14,(.749,.749,1.49),gold,1)
    part('orb',0,.085,.395,(.455,.448,.419),yellow)
    part('orb',0,-.015,.423,(.388,.437,.326),'fff3b1')
    part('orb',0,.469,.487,(.224,.29,.135),yellow,0,(.59,0,0))
    part('rim',0,-.021,.705,(.375,.381,.778),sea)
    part('ring',0,-.026,.719,(.408,.41,.83),ivory)
    part('orb',0,-.437,.663,(.089,.061,.084),coral)
    for i in [-1,1]:
        part('ball',.081*i,-.44,.563,(.066,.034,.14),coral,0,(0,-.59*i,0))
    # Head, eyes and beak in local coordinates for a separate tracking joint.
    def face(sh,x,y,z,size,c,m=0,r=None):part(sh,x,y,z,size,c,m,r,212)
    face('orb',0,0,0,(.479,.444,.438),'ffce13')
    for s in [-1,1]:
        face('orb',s*.212,-.37,.057,(.107,.072,.135),'231739',4)
        face('orb',s*.214,-.421,.033,(.077,.026,.081),sea,4)
        face('ball',s*.218-.025,-.436,.102,.034,ivory,5)
        face('ball',s*.237,-.442,.05,.014,ivory,5)
        face('orb',s*.329,-.317,-.069,(.092,.029,.045),'ff8053',0,(0,0,.65*s))
    face('orb',0,-.486,-.099,(.195,.132,.066),'69242c')
    face('orb',0,-.472,-.14,(.185,.151,.039),'ff6a0a')
    face('orb',0,-.484,-.058,(.223,.166,.064),'ff8412')
    for i in [-1,1]:face('ball',i*.053,-.546,-.002,(.011,.019,.008),'ac4212')
    # Tilted sailor cap and anchor pin.
    face('orb',.04,.015,.422,(.338,.314,.144),ivory,0,(0,.168,0))
    face('cyl',.031,.02,.362,(.298,.287,.058),sea,0,(0,.168,0))
    face('ring',.045,.012,.405,(.309,.309,.46),gold,1,(0,.168,0))
    face('ball',.057,.012,.558,(.064,.065,.037),sea)
    face('orb',.019,-.281,.394,(.102,.045,.099),sea)
    face('ring',.019,-.316,.432,(.022,.022,.458),gold,1,(pi/2,0,0))
    rod((.019,-.324,.414),(.019,-.324,.333),.012,gold,1,212)
    for s in [-1,1]:
        rod((.019,-.324,.333),(.019+s*.059,-.322,.372),.011,gold,1,212)
        rod((.019,-.324,.393),(.019+s*.034,-.324,.393),.009,gold,1,212)
        g=213+int(s>0)
        part('orb',s*.175,0,0,(.238,.131,.155),yellow,0,None,g)
        for k in range(3):
            part('orb',s*(.355-.024*k),0,.093*(1-k),(.166,.094,.069),'ffda35',0,(0,s*(k-1)*.26,0),g)
duck()
def seal():
    # The harbour master looks up from the seaward end of the pier.
    fur='dcf7ff'
    def addp(sh,x,y,z,k,c=fur,a=None,m=0,g=215):
        add(sh,(x,y,z),k,c,m,a,g)
    addp('orb',0.,.04,.594,(.48,.503,.624))
    addp('orb',0.,-.107,.562,(.421,.424,.465),ivory)
    for s in (-1,1):
        addp('orb',s*.221,.573,.145,(.207,.423,.14),'96c8ed',(.05,0,-.45*s))
        for j in range(5):addp('ball',s*(.47-.019*j),.02,.504+.087*j,(.031,.065,.044),'82bfdb')
    addp('rim',0.,-.04,.942,(.429,.416,.85),cyan)
    addp('ring',0.,-.04,.925,(.47,.45,.54),sea)
    addp('ball',0.,-.527,.893,(.115,.037,.115),gold,None,1)
    addp('orb',0.,-.084,1.324,(.541,.509,.489),fur,None,0,216)
    for s in (-1,1):
        addp('orb',s*.251,-.526,1.372,(.098,.068,.123),ink,None,4,216)
        addp('ball',s*.251-.019,-.584,1.412,.029,ivory,None,5,216)
        addp('orb',s*.109,-.546,1.214,(.163,.095,.105),ivory,None,0,216)
        addp('orb',s*.337,-.46,1.241,(.091,.056,.049),'ff8f7f',None,0,216)
        for j in range(3):
            rod((.154*s,-.635,1.219-j*.019),(.448*s,-.649,1.268-.079*j),.01,ink,0,216)
    addp('orb',0.,-.64,1.282,(.084,.061,.053),ink,None,0,216)
    addp('orb',0.,-.55,1.151,(.117,.06,.085),'672344',None,0,216)
    addp('orb',-.101,.021,1.674,(.46,.44,.312),coral,(0,-.234,0),0,216)
    addp('rim',-.086,.017,1.625,(.452,.444,.723),'ff772a',(0,-.234,0),0,216)
    addp('orb',-.207,.026,1.964,.128,yellow,None,0,216)
    addp('orb',-.483,.014,.559,(.154,.179,.415),'abd7f2',(0,.616,0))
    addp('orb',.326,0.,0.,(.449,.136,.18),fur,None,0,217)
    for i in range(3):
        addp('orb',.685,0.,.094*(i-1),(.141,.092,.063),'88c6e4',None,0,217)
seal()
def sailor(s):
    return np.array([3.06-.22*curve(14.03,14.93,s),40.23-.12*curve(14.03,14.93,s),.012+.035*sin(s*4.4)])
def play(s,models,solid,T):
    solid.extend([210,215,216,217])
    models[210]=T([0.,0.,0.])
    swivel=curve(18.9,22.94,s)
    pose=rot(0,0,.92+1.04*swivel-1.08*curve(60.,69.,s))
    pivot=post+[-.782,1.687,-.996]
    beak=np.array([0.,-.08,1.34])
    nod=rot(-.318+.065*cos(s*5.),.068*sin(s*3.),.082*sin(s*4.))
    models[215]=T(pivot,pose)
    models[216]=T(pivot+pose@(beak-nod@beak),pose@nod)
    models[217]=T(pivot+pose@[.38,-.046,.721],pose@rot(.09,-.86+.44*cos(10*s),.051))

    wave=curve(14.03,14.93,s)
    turn=curve(15.27,16.91,s)
    p=sailor(s)
    face=rot(.028*sin(s*3),.038*cos(s*3.4),-.267-.83*turn-1.14*curve(62.,70.,s)+1.2*curve(82.01,82.87,s))
    models[211]=T(p,face)
    models[212]=T(p+face@[0,-.054,1.032+.025*sin(5*s)],face@rot(.045*cos(s*4),.072*sin(s*4.),-.198-.125*turn))
    models[213]=T(p+face@[-.381,-.002,.574],face@rot(.05,.72+.45*sin(11.*s)*wave,-.061))
    models[214]=T(p+face@[.339,-.024,.56],face@rot(.038,.661+.118*sin(s*4.),-.211))
    solid.extend([211,212,213,214])


# Deterministic two crowns of water, one at takeoff and one at touchdown.
def spray():
    rnd=np.random.default_rng(905)
    for k in range(2):
        for j in range(455):
            theta=rnd.uniform(-np.pi,np.pi)
            speed=rnd.uniform(.26,1.)**1.21
            petal=j<46
            radius=rnd.uniform(.005,.024)*(.61+speed*.49)
            shape=(.032,.073,.009) if petal else (radius,radius,radius*rnd.uniform(1.,1.8))
            color=rnd.choice(['ff0858','ff508e','ffd51a','fff1df']) if petal else rnd.choice(['29ccff','e2ffff','8cfaff'])
            add('ball',(theta,speed,k*2.+rnd.random()),shape,str(color),0 if petal else 15,tuple(rnd.uniform(-3.,3.,3)),218)
spray()
