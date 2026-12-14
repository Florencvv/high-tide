"""Pico's floating goldsmith stall."""
from forms import *
from flight import curve
scarlet='ff4528'; red='ae1824';deep='03345a';teal='11bfbe'
origin=np.array([-3.45,19.86,.04])
def craft():
    def put(name,p,s,c,m=0,r=None,g=200):add(name,p,s,c,m,r,g)
    def dowel(a,b,r,c,m=0,g=200):rod(a,b,r,c,m,g)
    for k in range(7):
        put('box',(0.,k*.186-.56,.172),(.94-.039*abs(k-3),.091,.078),['ad5121','cd6b29'][k%2])
    for s in (-1,1):
        for j in range(2):
            put('box',(0,.61*s,.192+j*.064),(.873,.054,.037),gold if j else deep,1 if j else 0)
            put('box',(.846*s,0,.187+j*.073),(.041,.61,.038),gold if j else deep,1 if j else 0)
        put('cyl',(.67*s,0,.046),(.196,.196,.654),deep,0,(pi/2,0,0))
        for y in (-.6,.6): put('ring',(.67*s,y,.049),(.203,.203,.61),gold,1,(pi/2,0,0))
        dowel((.784*s,.421,.181),(.784*s,.421,1.619),.047,'79401e')
        put('orb',(.784*s,.421,1.61),.086,gold,1)
        put('orb',(.784*s,.421,1.817),(.119,.119,.172),'ffdc85',36)
        for z in [1.672,1.927]:put('ring',(.784*s,.421,z),.089,gold,1)
        for i in range(8):
            p=(.62*s+.077*cos(i),-.197+.15*sin(i),.34+.007*i)
            put('cyl',p,(.102,.102,.018),gold,1)
        for i in range(3):
            a=s*(.26+.066*i)
            mid=(s*(.46+.085*i),-.175+i*.177,.47)
            dowel((a,0,.612),mid,.052,scarlet,0,201)
            dowel(mid,(s*(.472+.097*i),-.222+i*.175,.283),.04,red,0,201)
    put('box',(0,-.498,.398),(.79,.12,.143),deep)
    for z in (.27,.542):put('box',(0,-.498,z),(.793,.125,.023),gold,1)
    for j in range(11): put('ball',((j-5)*.136,-.625,.403),(.048,.019,.048),gold,1)
    for i in range(2):
        put('ring',(0,-.643,.41),(.162-i*.043,.152-i*.04,.67),gold,1,(pi/2,0,0))
    put('ball',(0,-.648,.41),.108,teal,4)
    # The merchant wears an indigo cap and jeweller's monocle.
    def crab(name,p,s,c,m=0,r=None):put(name,p,s,c,m,r,201)
    crab('orb',(0,0,.838),(.545,.416,.419),scarlet)
    crab('orb',(0,-.109,.721),(.472,.337,.252),'ffb266')
    for s in [-1,1]:
        crab('orb',(.216*s,-.156,1.047),(.245,.224,.251),'ff5c2d')
        crab('orb',(.216*s,-.292,1.081),(.193,.143,.206),ivory)
        crab('orb',(.202*s,-.385,1.091),(.122,.096,.137),deep,4)
        crab('ball',(.202*s-.031,-.468,1.132),.039,ivory,5)
        crab('ball',(.286*s,-.391,.871),(.096,.028,.052),'f6323e')
        for k in range(3):crab('bud',(.25*s+.042*k*s,-.423,.872),.012,ivory,1)
        g=202+int(s>0)
        put('orb',(0,0,0),(.189,.147,.175),scarlet,0,None,g)
        put('orb',(.084*s,0,.13),(.105,.118,.185),scarlet,0,(0,.24*s,0),g)
        put('orb',(-.098*s,0,.096),(.086,.119,.143),'ff6f36',0,(0,-.45*s,0),g)
        dowel((.34*s,-.116,.62),(.605*s,-.21,.85),.081,red,0,201)
    crab('ring',(-.207,-.467,1.083),(.215,.208,.86),gold,1,(pi/2,0,0))
    for j in range(12):
        crab('ball',(-.418+.066*sin(j*.26),-.414+j*.014,1.054-j*.036),.023,gold,1)
        crab('ball',((j-5.5)*.0196,-.435,.793+.067*((j-5.5)/6.)**2),.019,'651935')
    crab('orb',(.044,.014,1.323),(.442,.35,.148),deep,0,(0,-.132,0))
    crab('ring',(.028,-.004,1.291),(.386,.341,.67),gold,1,(0,-.132,0))
    crab('orb',(.012,-.352,1.319),(.076,.046,.078),gold,1)
    crab('orb',(.012,-.381,1.319),.048,teal,4)
    for j in range(3):crab('leaf',(.326+j*.046,0,1.46),(.057,.199-.024*j,.071),[gold,teal,ivory][j],0,(1.39,.31+j*.29,0))
craft()
def move(s,models,solid,T):
    if not (6.04<s<20.4 or 84.01<s<91.94):return
    coming=s<40.
    show=curve(6.04,6.78,s)*(1.-curve(17.,20.4,s)) if coming else curve(84.01,84.43,s)*(1.-curve(89.3,91.94,s))
    yaw=.91 if coming else 2.04
    M=rot(.028*sin(s*3),.037*sin(s*2.7),yaw)
    p=origin+[0,0,.021*sin(s*4.)-2.8*(1.-show)]
    models[200]=T(p,M)
    bob=.049*sin(s*5.15)
    models[201]=T(p+M@[0,0,bob],M@rot(.09*sin(s*3.),.082*sin(s*4.),.058*cos(s*3.1)))
    for i in (-1,1):
        wave=.12+.08*sin(s*7.+i) if i<0 else .19+.167*sin(s*6.)
        models[202+int(i>0)]=T(p+M@[i*.656,-.214,.818+wave+bob],M@rot(.19*sin(s*7.),i*.49*sin(s*6.2),0))
    solid.extend([200,201,202,203])
