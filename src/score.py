"""High Tide | Little Current. Original stereo score and procedural foley."""
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io.wavfile import write
S=48000
T=99
N=S*T
rng=np.random.default_rng(7461)
twopi=np.pi*2
music,fx,drums=[np.zeros((2,N)) for i in range(3)]
out=Path(__file__).parent.parent/'out'
def axis(d):
    return np.arange(round(d*S))/S
def freq(note):return 440.*2**((note-69)/12)
def wave(t):return np.sin(twopi*t)
def smooth(t,a,b):
    v=np.clip((t-a)/(b-a),0,1)
    return v*v*(3.-2*v)
def noise(n,lo,hi):
    sos=signal.butter(2,[lo,hi],fs=S,btype='band',output='sos')
    v=signal.sosfilt(sos,rng.normal(size=n))
    return v/max(.0001,np.std(v))
# All original cues at and after the second submerged bar move by 24 seconds.
harbour_clock=True
original_mix=True
def add(track,t0,v,pan=0):
    if harbour_clock and t0>=21.8:t0+=24.
    if original_mix:t0+=6. if t0>=7.66 else 3.
    i=round(t0*S)
    if i>=N:return
    if i<0:v=v[-i:];i=0
    m=min(len(v),N-i)
    if m<=0:return
    v=v[:m]
    track[0,i:i+m]+=v*np.sqrt(.5-.5*pan)
    track[1,i:i+m]+=v*np.sqrt(.5+.5*pan)
def tone(at,note,dur,amp,kind='felt',pan=0):
    hz=freq(note)
    t=axis(dur)
    p=t*hz
    v=rng.uniform(-1.,1.)
    if kind=='felt':
        y=wave(p)+.43*wave(p*2.002+.035)*np.exp(-2*t)+.18*wave(3.008*p)*np.exp(-4.2*t)+.061*wave(4.022*p)*np.exp(-7*t)
        y=.75*y+.25*wave(p*.998)
        env=smooth(t,0,.009)*np.exp(-t*(1.9+hz*.0011))
        env*=1.-smooth(t,dur*.69,dur)
    elif kind=='chime':
        y=wave(p)+.31*wave(p*2.736)*np.exp(-t*4.)+.36*wave(p*1.003)+.075*wave(p*4.77)*np.exp(-5*t)
        env=smooth(t,0,.004)*np.exp(-t*2.51)*(1.-smooth(t,dur*.62,dur))
    elif kind=='pluck':
        y=wave(p+.17*(1-np.exp(-21*t)))+.43*wave(2*p)*np.exp(-7*t)+.24*wave(3*p)*np.exp(-11*t)+.17*wave(4.11*p)*np.exp(-21*t)
        env=smooth(t,0,.003)*np.exp(-t*(6.+.003*hz))*(1-smooth(t,dur*.78,dur))
    elif kind=='air':
        vibrato=.053*wave(t*(4.81+.34*v))*smooth(t,.08,.51)
        q=p+vibrato+.24*np.exp(-41*t)
        y=wave(q)+.19*wave(q*2+.06)+.071*wave(q*3)+noise(len(t),750,3800)*.013
        env=smooth(t,0,.081)*(1-smooth(t,dur*.46,dur))*(.91+.09*wave(4.71*t))
    elif kind=='cello':
        q=p+.028*wave(5*t)*smooth(t,0,.37)
        y=wave(q)+.48*wave(2.001*q)+.2*wave(3*q+.2)+.079*wave(4*q)+.055*wave(5*q)
        env=smooth(t,0,.175)*np.exp(-.51*t)*(1-smooth(t,dur*.67,dur))
    else:
        y=0.
        for j in [-1,0,1]:
            q=p*(1+j*.0032)+.061*wave((4.7+v*.32+j*.29)*t+.33*j)+rng.random()
            y+=.42*(wave(q)+.26*wave(2.*q)+.16*wave(3*q)+.09*wave(4*q)+.035*wave(6*q))
        env=smooth(t,0,min(.51,dur*.29))*(1-smooth(t,dur*.56,dur))*(.93+.055*wave(2.1*t))
    add(music,at,y*env*amp,pan)
def thump(t0,amp):
    t=axis(.77)
    y=(wave(47*t+2.01*(1.-np.exp(-23*t)))+.33*wave(91*t)*np.exp(-6*t))*.96
    y+=noise(len(t),140,2100)*.19*np.exp(-63*t)
    add(drums,t0,amp*y*smooth(t,0,.004)*np.exp(-7.3*t))
def sus(at,keys,duration,gain):
    for i,k in enumerate(keys):
        tone(at+i*.012,k,duration+(.08*i),gain*(1.-.065*i),'silk',(-1)**i*(.25+.102*i))
    tone(at,keys[0]-12,duration,gain*1.08,'cello',-.12)
def phrase(arr,gain,voice):
    for i,(at,n,d) in enumerate(arr):
        tone(at,n,d,gain*(.89+.12*np.cos(i*1.8)),voice,.14*np.sin(i*1.63))
def wash(at,dur,lo,hi,amp,attack=.3,pan=0):
    t=axis(dur)
    y=noise(len(t),lo,hi)*smooth(t,0,attack*dur)*(1-smooth(t,attack*dur,dur))
    add(fx,at,y*amp,pan)
def splash(at,power=1.):
    for side in (-1,1):
        wash(at-.012,.87,440,9900,.056*power,.069,.51*side)
        wash(at,.53,97,690,.103*power,.12,.19*side)
        wash(at+.133,1.67,1300,6200,.019*power,.15,.65*side)
    for j in range(61):
        dt=rng.exponential(.23)
        f=rng.uniform(410,2400)
        t=axis(rng.uniform(.037,.135))
        y=wave(f*t*(1.+3.*t))*smooth(t,0,.003)*np.exp(-47*t)
        add(fx,at+dt,power*y*rng.uniform(.007,.032),rng.uniform(-1.,1.))
def bell_run(at,notes,gain,spacing):
    for i,k in enumerate(notes):tone(at+i*spacing,k,2.4,gain*(1-.5*i/len(notes)),'chime',.53*np.sin(i*1.54))
# Two D major phrases. A six-note motif returns above the lighthouse.
for at,k in [(0,50),(.42,57),(.72,62),(1.4,66),(2,43),(2.28,50),(2.51,55),(2.74,59),(3,62),(3.21,66),(3.5,69),(3.71,74)]:
    tone(at,k,2.8,.118,'felt',-.35+.48*(at%1.))
bell_run(.07,[78,81,86],.063,.31)
sus(-.22,[50,57,62,66],2.96,.046)
sus(1.93,[43,50,59,62],2.43,.052)
chords=[(4,[47,54,62,66]),(6,[43,50,59,62]),(8,[50,57,62,66]),(10,[45,52,61,64]),(11,[43,55,59,62]),(13,[50,57,62,66]),(15,[47,54,62,69]),(17,[43,55,59,66]),(19,[45,52,59,64]),(20,[47,54,62,66]),(22,[43,50,59,62]),(24,[40,52,55,62]),(26,[45,52,57,64]),(28,[38,50,57,66]),(30,[43,50,59,62]),(31,[38,50,57,66])]
for i,(at,chord) in enumerate(chords):
    dt=(chords[i+1][0]-at if i<15 else 2)
    lift=(11<=at<20 or 24<=at)
    quiet=20<=at<24
    sus(at-.167,chord,dt+.56,.056 if quiet else .091 if lift else .051)
    for j in range(dt*4):
        k=chord[[0,2,1,3,2,3,1,2][j%8]]
        if quiet:continue
        tone(at+j*.25,k+(12 if j%4 else 0),.67,(.105 if j%4==0 else .075)*rng.uniform(.8,1.1),'pluck',.44*(-1)**j)
    if lift:
        tone(at,chord[0],dt+1.,.112,'felt',0)
    if not quiet and at<31:
        thump(at,.217 if lift else .133)
        if dt==2 and at<28:
            thump(at+1.49,.092)
            wash(at+.971,.21,520,4900,.026,.072,.16)
        for j in range(dt*2):
            wash(at+.244+j*.5,.135,5800,11800,.011,.062,(-1)**j*.51)
phrase([(4.,74,.65),(4.5,78,.52),(4.88,81,.88),(5.74,78,.47),(6,79,.71),(6.51,76,.58),(7,74,1.),(8,69,.65),(8.5,74,.56),(9,78,.94),(9.75,76,.7),(10.25,73,.65)],.115,'air')
phrase([(11,74,1.28),(12,79,.61),(12.48,81,.54),(13,85,.93),(13.75,81,.72),(14.31,78,.72),(15,83,1.35),(16,81,1.21),(17,79,1.58),(18.42,78,.78),(19,76,1.)],.119,'air')
phrase([(11,62,2.),(13,66,2.),(15,69,2.),(17,67,2.2),(19,64,1.3),(24,64,1.33),(25,67,1.17),(26,69,1.98),(28,74,2.63),(30,71,1.),(31,69,2.11)],.109,'silk')
bell_run(10.49,[62,67,71,74,79,83,86],.086,.092)
bell_run(15,[78,81,86],.06,.25)
for at,k in [(20.31,62),(20.87,69),(21.32,74),(21.9,78),(22.54,76),(22.98,71),(23.37,67)]:tone(at,k,2.,.071,'felt',-.37+.57*(at%1))
for j in range(16):
    k=[52,55,59,62,64,67,71,74,57,61,64,69,73,76,81,85][j]
    tone(24+j*.24,k,1.41,.109,'felt',.45*np.cos(j*.81))
bell_run(27.84,[62,69,74,78,81,86],.079,.115)
phrase([(28.14,78,1.23),(29,81,1.28),(30,79,1.),(31,74,2.19)],.115,'air')
tone(31.,62,2.6,.153)
tone(31.07,69,2.6,.085)
tone(31.17,78,2.6,.073,'chime')
# Fountain, wings, pitched droplets and spray.
for j in range(52):
    t=axis(.24)
    hz=rng.uniform(650,2750)
    add(fx,rng.uniform(0.,3.45),wave(hz*t*(1.+t*1.3))*np.exp(-32*t)*smooth(t,0,.004)*.025,rng.uniform(-.75,.75))
for at,p in [(3.77,.66),(4.86,.94),(10.96,.87),(19.9,1.32),(24.05,1.41),(28.13,.77)]:splash(at,p)
for i in [-1,1]:
    wash(-1,5.21,1700,8000,.013,.26,i*.73)
    wash(3.8,7.92,600,7300,.026,.31,i*.64)
    wash(10.12,10.,240,5600,.018,.49,i*.79)
    wash(19.77,4.52,49,543,.042,.19,i*.5)
    wash(23.62,5.45,340,7400,.034,.63,i*.58)
    wash(28.1,5.4,183,4000,.016,.28,i*.57)
for at in [3.51,5.87,8.94,10.48,16.53,19.34,23.54,27.56]:
    wash(at,.96,100,1470,.037,.58,-.32)
    wash(at+.18,.79,1100,6600,.019,.55,.42)
for j in range(48):
    t=axis(.23)
    hz=rng.uniform(207,1420)
    add(fx,rng.uniform(20.24,23.9),wave(hz*t*(1.+t*1.7))*np.exp(-31*t)*smooth(t,0,.003)*.029,rng.uniform(-.77,.77))
for j in range(4):
    t=axis(.8)
    f=rng.uniform(730,1140)
    y=wave(f*(t+.14*np.sin(t*5.)/5.-.23*t*t))*smooth(t,0,.062)*(1-smooth(t,.23,.69))
    add(fx,11.74+.377*j,.025*y,.6-.36*j)
# The deep call opens as the camera clears the crown.
t=axis(4.5)
phase=np.cumsum(70.+49*smooth(t,0,1.31)-62*smooth(t,1.3,4.)+1.29*wave(t*3.1))/S
call=(wave(phase)+.63*wave(2*phase)+.2*wave(3*phase))*smooth(t,0,.98)*(1-smooth(t,1.22,4.4))
add(fx,28.44,.115*call,-.17)
# Two rising notes confirm a small spark. The same interval grows at each gate.
for i,at in enumerate([6.36,12.9,21.9,39.5,46.5,53.]):
    if i==2:continue
    n=[79,81,83,79,81,86][i]
    bell_run(at,[n-12,n-5,n],.081 if i<3 else .101,.063)
    tone(at+.02,n-12,.52,.113,'pluck')
    wash(at-.23,.59,900,7400,.018,.43,.27)
# The whale passes the theme to the soloist.
sus(32.79,[45,52,59,64],1.53,.042)
bell_run(33.07,[64,69,71,76,81,83,88,93],.086,.109)
thump(33.85,.247)
for j in (-1,1):
    wash(32.27,2.77,81,1040,.026,.55,j*.6)
    wash(33.45,3.8,998,5600,.018,.16,j*.72)
# Running eighths and displaced accents. On the descent, drop the rhythm for two bars.
Bm=[47,54,62,66]; G=[43,50,59,62]; D=[50,57,62,66]
A=[45,52,61,64]; Em=[40,52,55,59]; Fm=[42,49,57,61]
route=[D,A,Bm,G,D,A,G,A,Bm,Fm,G,Em,Bm,G,A,A,D,G,Bm,A,G,A,Bm,D,G,Em,A,A]
for j,ch in enumerate(route):
    at=34+j
    quiet=11<=j<14
    u=.48 if quiet else .85 if j<3 else 1.
    if ch!=route[j-1]:
        sus(at-.113,ch,2.47 if ch==route[(j+1)%len(route)] else 1.48,.065*u)
    tone(at,ch[0],1.81,.12*u,'felt',-.22)
    for k,index in enumerate([0,2,1,3]):
        key=ch[index]+(12 if k==1 or (j%2 and k==3) else 0)
        tone(at+k*.25,key,.64,(.122 if k==0 else .094)*u,'pluck',(-1)**k*.45)
    if quiet:continue
    thump(at,.223 if j%2==0 else .146)
    if j%2==0:
        thump(at+.751,.119)
        if j>=14:thump(at+.496,.12)
    else:
        wash(at-.012,.216,450,8400,.032,.039,-.18)
        wash(at+.007,.15,180,1580,.041,.09,.16)
        thump(at+.52,.16)
    for k in range(4):
        wash(at+.13+k*.25,.105,5700,12400,.012 if k%2 else .006,.13,(-1)**k*.59)
    if j in (3,7,9,14,18,22,25,26,27):
        for k in range(4):
            tone(at+k*.25+.128,ch[1+k%3]+12,.382,.049,'pluck',.54)
phrase([(34,74,1.),(34.84,76,.43),(35.2,81,.86),(36,83,1.18),(37,79,.62),(37.49,78,.63),
        (38,74,.68),(38.53,78,.52),(39,81,1.11),(40,83,.92),(40.75,86,.49),(41,85,.99),
        (42,83,1.1),(43,81,.62),(43.5,78,.62),(44,79,1.7)],.101,'air')
phrase([(34,62,2.2),(36,66,2.14),(38,69,2.),(40,71,1.4),(41,69,1.14),
        (42,66,1.21),(43,61,1.21),(44,59,1.35),(45,55,1.31),(46,54,1.79),
        (48,64,2.),(50,66,2.06),(52,71,1.7),(54,74,2.06),(56,71,2.18),
        (58,67,1.52),(59,64,1.33),(60,69,2.22)],.092,'silk')
for i,n in enumerate([88,83,79,76,74,71,66,62,59,55,52,50]):
    tone(45.1+i*.154,n,1.4,.079,'felt',.56*np.cos(i*1.1))
for i in range(12):
    thump(47.12+.071*i,.052+.01*i)
phrase([(48,76,.58),(48.5,81,.62),(49,85,.99),(50,86,1.01),(51,83,.58),(51.5,79,.62),
        (52,78,1.08),(53,76,.71),(53.54,81,.64),(54,83,1.),(55,81,.84),
        (56,78,.64),(56.55,81,.64),(57,86,1.06),(58,83,.58),(58.5,79,.68),
        (59,76,.85),(60,73,.56),(60.5,76,.58),(61,81,.94),(62,86,1.79)],.113,'air')
for j in range(16):
    k=[67,71,74,79,69,73,76,81,71,74,78,83,74,78,81,86][j]
    tone(54+.25*j,k,1.15,.059,'chime',.53*np.sin(j*1.1))
bell_run(61.38,[57,62,66,69,74,78,81,86],.099,.089)
sus(61.82,[38,50,57,66],3.24,.088)
thump(61.7,.26)
for at,k in [(62.,50),(62.46,57),(62.75,62),(63,66),(63.51,69),(64,74),(64.71,69),(65.2,66)]:
    tone(at,k,2.3,.118,'felt',.38*np.sin(at*4.1))
bell_run(63.03,[78,81,86],.051,.34)
# Air through the sails, short stereo sweeps for the banks and rolls.
for j,at in enumerate([37.31,38.39,39.5,40.44,41.35,42.84,44.8,46.5,49.,50.7,52.16,53.,57.,60.65]):
    side=(-1)**j
    wash(at-.42,1.14,110,1130,.053,.41,side*.73)
    wash(at-.18,.79,540,7100,.022,.37,-side*.65)
    if j in [4,10]:
        t=axis(1.14)
        q=317*t+31*wave(t*.84)
        y=wave(q)*smooth(t,0,.37)*(1-smooth(t,.48,1.14))
        add(fx,at-.14,y*.038,.46*side)
for side in [-1,1]:
    wash(34.5,10.6,530,3800,.017,.32,.78*side)
    wash(43.7,5.17,86,1360,.046,.68,.59*side)
    wash(46.46,6.51,317,7400,.034,.46,.74*side)
    wash(52.,10.4,470,6100,.026,.53,.74*side)
    wash(60.4,6.1,1700,8000,.016,.41,.69*side)
for at,p in [(48.55,.59),(49.74,.81),(51.18,.54),(53.68,.64),(57.1,.48),(60.69,.75),(61.79,1.17)]:
    splash(at,p)
for i in range(49):
    t=axis(.23)
    f=rng.uniform(610,2830)
    add(fx,rng.uniform(62.1,65.82),wave(f*t*(1.+t*1.6))*np.exp(-34*t)*smooth(t,0,.003)*.024,rng.uniform(-.75,.75))
# New movement, on the film clock. The fountain melody becomes a submerged waltz.
harbour_clock=False
def singing(at,n,d,amplitude,drift,pan):
    t=axis(d)
    f=freq(n)*2**((drift*(1.-smooth(t,.0,d*.48))+.18*wave(4.7*t)*smooth(t,0,.4))/12)
    ph=np.cumsum(f)/S
    env=smooth(t,.0,.07)*(1-smooth(t,d*.42,d))
    y=wave(ph)+.25*wave(ph*2.005+.08)+.112*wave(ph*3.)+.023*noise(len(t),380,1870)
    add(fx,at,y*env*amplitude,pan)
    add(fx,at+.242,y*env*amplitude*.239,-pan)
    add(fx,at+.577,y*env*amplitude*.104,-pan*.68)
def wavefront(at,f,power):
    t=axis(1.43)
    ph=np.cumsum(f*(1.+1.9*np.exp(-4.9*t)+.029*wave(3.21*t)))/S
    env=smooth(t,0,.018)*np.exp(-3.74*t)*(1-smooth(t,.61,1.36))
    for j in [-1,1]:
        add(fx,at+.008*j,(wave(ph*(1.+.008*j))+.33*wave(ph*2.))*env*.089*power,j*.61)
        wash(at-.074,1.21,174,2050,.045*power,.21,.76*j)
    thump(at+.055,.244*power)
for j in (-1,1):
    wash(20.64,9.21,48,744,.025,.5,.75*j)
    wash(25.2,12.58,72,525,.022,.38,j*.83)
    wash(33.53,10.4,49,641,.029,.65,j*.66)
    wash(42.89,4.32,81,1200,.048,.53,j*.61)
    wash(45.65,1.23,410,8200,.042,.41,j*.56)
for j in range(261):
    t=axis(.223)
    f=rng.uniform(285.,1549.)
    add(fx,rng.uniform(20.49,47.51),wave(f*t*(1.+t*1.63))*np.exp(-30*t)*smooth(t,0,.004)*rng.uniform(.011,.034),rng.uniform(-.97,.97))
for j,ch in enumerate([G,A,Bm,Fm,G,Em,A,D,Bm,G,Em,A]):
    at=22+j*1.5
    listen=6<=j<=8
    sus(at-.169,ch,2.1,.046 if listen else .069)
    tone(at,ch[0],1.93,.107,'felt',-.22)
    if not listen:
        thump(at,.13)
        thump(at+1.002,.079)
        for k,index in enumerate([0,2,1,3,2,3]):
            n=ch[index]+(12 if k in [1,3,5] else 0)
            tone(at+k*.25,n,1.43,.083,'pluck' if k%3 else 'felt',(-1)**k*.45)
            if k in [1,4]:tone(at+k*.25+.084,ch[3]+12,1.63,.036,'chime',.5*(-1)**k)
    else:
        tone(at+.81,ch[2]+12,1.9,.062,'felt',.34)
phrase([(22,71,1.04),(23,74,.62),(23.55,76,.78),(24.29,81,.85),(25,78,1.31),
        (26.32,74,.61),(27.01,73,.92),(28,71,.62),(28.51,74,1.),(29.5,76,.74),(30.29,71,.92)],.1,'air')
phrase([(22.14,59,1.69),(23.55,61,1.88),(25,62,2.41),(27.6,61,.96),(28.5,59,1.48),(30.,55,1.53)],.075,'silk')
for k in range(7):
    n=[55,59,62,67,71,74,79][k]
    tone(21.3+.116*k,n,1.65,.066,'chime',np.sin(k*1.17)*.41)
for at in [24.62,27.23,37.46,38.55,40.31]:
    wash(at-.42,1.18,190,1540,.046,.53,-.51)
    wash(at-.23,.88,590,3400,.021,.47,.66)
# The player sings three rising syllables. The keeper answers one octave lower.
for i,n in enumerate([69,73,76]):
    singing(33.02+i*.157,n,.64,.094,-2.61 if i==0 else -.56,.46)
for i,n in enumerate([62,66,69]):
    singing(33.71+i*.236,n,.92,.097,1.78,-.46)
bell_run(34.48,[59,62,66,71,74,78,83],.078,.107)
wavefront(35.76,98.,.63)
bell_run(35.81,[71,78,83],.105,.073)
for k,n in enumerate([71,74,78,83,81,78,76,74,71,69,73,76]):
    tone(37.+.25*k,n,1.25,.076,'felt',np.sin(k*1.35)*.39)
for j,ch in enumerate([Bm,Em,A,A,D,A]):
    at=40+j
    sus(at-.141,ch,1.65,.068 if j!=1 else .043)
    thump(at,.209 if j>1 else .111)
    for k,index in enumerate([0,2,1,3]):
        tone(at+.25*k,ch[index]+(12 if k%2 else 0),.84,.098,'pluck',.44*(-1)**k)
    if j>1:
        thump(at+.467,.101)
        wash(at+.224,.16,770,3900,.028,.138,-.27)
phrase([(36.,67,1.46),(37,71,1.42),(38.4,76,1.07),(39,73,.98),(40,74,1.41),(42.14,69,.85),
        (43.,73,.57),(43.48,76,.62),(44.,78,.76),(44.59,81,.69),(45.22,85,.79)],.098,'air')
wavefront(41.65,82.,1.07)
wavefront(47.95,107.,.64)
for j in range(12):
    at=42.08+j*.069
    wash(at,.127,150,2300,.039,.084,np.cos(j*.52)*.7)
    tone(at,[45,52,57,61,64,69][j%6],.33,.056,'pluck',np.sin(j*.5)*.51)
wash(42.19,1.14,58,324,.054,.33)
bell_run(43.06,[61,64,69,73,76,81],.084,.089)
for j in range(7):wash(44.11+.283*j,.42,280,3600,.038,.49,.59*(-1)**j)
wavefront(46.16,71.,.76)
bell_run(55.48,[62,69,74,78,81],.06,.139)
# A small pitched click answers each path marker.
for j,n in enumerate([69,73,74,78,81,78,73,76,79,83]):
    t0=23.9+j*.515
    tone(t0,n,.65,.065,'pluck',.41*np.cos(j*.81))
    tone(t0+.028,n+12,.53,.026,'chime',.31*np.sin(j*.77))
# Live interface gestures and a three-second musical pause at Pico's shop.
original_mix=False
def pop(at,midi,level,pan=0):
    t=axis(.193)
    f=freq(midi)
    phase=f*(t-.006*(1.-np.exp(-67.*t)))
    signal0=(wave(phase)+.12*wave(phase*2.01))*np.exp(-26*t)*smooth(t,0,.0036)
    add(fx,at,level*signal0,pan)
sus(-.23,[45,52,59,62],3.72,.056)
for j,n in enumerate([57,62,69,76,78,81]):
    tone(.012+j*.42,n,1.93,.117-.007*j,'felt',.32*(-1)**j)
wash(.18,.78,220,2310,.012,.209,-.26)
for at,n in [(10.28,78),(12.79,83),(86.5,81),(95.12,78),(96.58,83)]:
    pop(at,n,.173,-.24)
    tone(at+.021,n-12,.4,.068,'pluck',-.25)
wash(2.7,.67,310,2960,.016,.18,.069)
sus(10.576,[43,50,59,62],2.42,.057)
sus(12.32,[45,52,61,64],1.84,.048)
for j,n in enumerate([55,62,67,71,74,71,69,64,69,73,76,81]):
    tone(10.66+j*.259,n,1.,.092,'felt',.16*(-1)**j)
for j,n in enumerate([69,71,74,78,76]):
    pop(10.739+j*.115,n,.122,-.43)
bell_run(12.842,[69,73,76,81],.071,.103)
bell_run(34.56,[76,79,83],.063,.093)
bell_run(86.731,[74,78,81,86],.082,.092)
wash(92.375,.84,210,2810,.016,.24)
pop(92.718,81,.128)
pop(93.403,86,.086,-.27)
sus(94.8,[43,50,59,62],2.44,.063)
sus(96.59,[50,57,62,66],3.34,.066)
for at,n in [(95.,55),(95.34,62),(95.79,67),(96.04,71),(96.4,74),(96.74,62),(97.07,69),(97.38,74),(97.68,78),(98.12,81)]:
    tone(at,n,2.4,.109,'felt',.23*np.sin(at*5))
bell_run(96.754,[74,81,86],.053,.33)
wash(96.676,.55,470,2390,.012,.21,-.37)
# Fountain leap and landing. Use playback time for these two transients.
splash(-.04,.83)
thump(.021,.192)
bell_run(.062,[74,81,86],.074,.133)
wash(.32,1.52,430,4800,.025,.44,.46)
splash(1.902,.93)
thump(1.937,.175)
for j,n in enumerate([86,81,78,74]):
    pop(2.07+j*.116,n,.082,.48-j*.26)
# The gate motif grows from one low string to a full octave answer.
accents=[(17.08,D,.66),(26.40,G,.9),(51.08,A,.76),(52.25,A,.68),
         (54.13,D,.96),(63.85,D,.85),(69.5,A,1.03),(76.5,Bm,1.08),
         (83.,A,1.23),(91.65,D,1.)]
def bloom(at,ch,power):
    thump(at,.291*power)
    t=axis(1.33)
    # Soft mallet on a pitched membrane, brass and low strings.
    rise=41.*t+1.91*(1.-np.exp(-44*t))
    add(drums,at,power*.206*wave(rise)*smooth(t,0,.005)*np.exp(-4.9*t))
    for j,key in enumerate([ch[0]-12,ch[0],ch[1],ch[2],ch[3]]):
        f=freq(key)
        for side in (-1,1):
            ph=f*t*(1.+side*.0027)+.032*wave(4.5*t)
            brass=wave(ph)+.37*wave(ph*2.002)+.187*wave(ph*3.003)+.102*wave(ph*4.01)
            env=smooth(t,0,.024+j*.009)*np.exp(-t*3.15)*(1-smooth(t,.72,1.29))
            add(music,at+.005*j,(.065-.006*j)*power*brass*env,side*.6)
    wash(at,.94,1560,9430,.031*power,.029,.25)
for at,ch,power in accents:
    if at==51.08:
        # Accelerating drops spiral towards the centre of the vortex.
        thump(at,.21)
        for j in range(13):
            at0=at+.08*j-.0022*j*j
            pos=.68*np.cos(j*.69)
            pop(at0,[62,64,69,71,73,76,81][j%7]+(j//7)*12,.091,pos)
            wash(at0,.19,220,2860,.031,.16,pos)
        wash(at,.82,99,1240,.077,.79)
    else:
        bloom(at,ch,power)
    wash(at-.56,.56,164,1321,.025,.75,-.39)
    if at in (26.4,54.13,91.65):splash(at+.015,.84)
    if at in (69.5,76.5,83.):
        wash(at+.023,1.39,390,5400,.043,.037,-.51)
        for j,key in enumerate(ch):
            tone(at+.044+j*.051,key+24,1.2,.063,'chime',-.56+j*.32)
for j,ch in enumerate(route[:20]):
    u=j/19.
    at=64.+j
    if 11<=j<14:continue
    for k in range(4):
        key=ch[[0,1,2,1][k]]
        tone(at+k*.25,key+12,.51,.027+.026*u,'pluck',(-1)**k*.59)
    if j in (3,4,9,10,16,17,18):
        for k in range(4 if j!=18 else 8):
            thump(at+k/(4 if j!=18 else 8),.048+.036*u)
    tone(at,ch[0],1.2,.036+.027*u,'cello',-.27)
# Soft room with staggered early reflections.
for ch in range(2):
    t=axis(2.23)
    impulse=noise(len(t),155,6300)*np.exp(-3.9*t)*smooth(t,.016,.071)
    impulse*=.218/np.linalg.norm(impulse)
    for delay,val in [(.056,.097),(.127,.109),(.289,.054)]:impulse[round((delay+.01*ch)*S)]+=val
    music[ch]+=signal.fftconvolve(music[ch],impulse)[:N]
t=axis(T)
# A short breath before contact, with the current still audible.
bed=np.interp(t,[0.,6.,14.,21.,26.,28.,35.,38.,41.,44.,49.,51.,55.,60.,63.,64.,69.,72.,76.,78.,82.,83.4,84.8,87.,91.,92.,94.,99.],
                 [.90,.85,.85,.94,.87,.7,.81,.62,.65,.89,.97,1.,1.,.68,.78,.85,1.03,1.03,1.14,.91,1.21,1.36,.98,.69,.88,1.,.79,.71])
for at,ch,power in accents:
    i=round((at-.53)*S);j=round(at*S)
    u=t[i:j]-at
    # Keep the music and water continuous at the lock, last gate and fountain.
    # Retain the same air gestures and seeded noise for all following cues.
    pause=0. if at in (51.08,52.25,83.,91.65) else smooth(u,-.53,-.322)*(1.-smooth(u,-.036,0.))
    music[:,i:j]*=1.-.978*pause
    drums[:,i:j]*=1.-.998*pause
    fx[:,i:j]*=1.-.77*pause
    wash(at-.46,.45,292,1830,.014,.61,.12)
master=(music+drums)*bed+fx*(.73+.19*bed)
# Support the gap between the last pluck and the opening iris.
master*=1.+.624*smooth(t,47.02,47.40)*(1.-smooth(t,47.46,47.7))
master*=smooth(t,0,.035)*(1.-smooth(t,98.49,99.))
master=signal.sosfilt(signal.butter(2,34,btype='high',fs=S,output='sos'),master,axis=-1)
master=.924*np.tanh(master*1.47)
write(out/'Little Current.wav',S,(master.T*32760).astype(np.int16))
print('peak / RMS (dBFS)',20*np.log10(abs(master).max()),20*np.log10(np.mean(master**2)**.5))
