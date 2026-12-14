"""Cast sun crests and shell doubloons. Local normal points toward -Y."""
from forms import *
from flight import curve
brass='cc6013';golden='ffb41d';shine='ffdf72';blue='055b74';enamel='0bb7bc'
def stamp(g,sun=False):
    def item(name,p,r,c,m=91,a=None):add(name,p,r,c,m,a,g)
    side=(pi/2,0,0)
    item('rod',(0,0,0),(1,1,.112),brass,91,side)
    for i in range(48):
        a=tau*i/48
        item('box',(.995*sin(a),0,.995*cos(a)),(.027,.109,.027),shine if i%2 else golden,91,(0,a,0))
    for sign in [-1,1]:
        y=lambda f:f*sign
        item('rod',(0,y(.111),0),(.924,.924,.025),golden,91,side)
        item('rod',(0,y(.139),0),(.734,.734,.013),blue,92,side)
        for r,z,b,c in [(1.,.092,1.4,golden),(.936,.132,1.,shine),(.768,.15,.61,brass),(.713,.174,.75,shine)]:
            item('ring',(0,y(z),0),(r,r,b),c,91,side)
        for i in range(24):
            a=tau*i/24
            p=(.856*sin(a),y(.165),.856*cos(a))
            if i%6==0:item('box',p,(.063,.028,.063),enamel,93,(0,a+.7854,0))
            else:item('bud',p,.033,ivory,91)
        if sun:
            for k in range(12):
                a=tau*k/12
                item('spire',(.42*sin(a),y(.177),.42*cos(a)),(.113,.066,.234 if k%2==0 else .15),shine,91,(0,a,0))
            item('orb',(0,y(.219),0),(.31,.101,.31),'ffba31',93)
        else:
            for i in range(7):
                a=(i-3)*.338
                l=.432-.012*(i-3)**2
                p=(l*sin(a),y(.19),l*cos(a)-.364)
                item('ball',p,(.116,.061,l+.083),shine if i%2==0 else golden,91,(0,a,0))
            item('ball',(0,y(.246),-.363),(.285,.084,.093),golden)
            item('orb',(0,y(.29),-.26),(.142,.088,.142),'ffffe9',93)
    rr=random.Random(384+g)
    if not sun:
        for i in range(28):
            add('bud',(rr.uniform(-1.,1.),rr.uniform(-1.,1.),rr.random()),rr.uniform(.009,.032),rr.choice(['fff98a','ffa90d','fffefa']),94,None,180+g-160)
def collect(t,j,e,T,models,solid,route):
    if t<21.61 or t>=e+.56:return
    rise=curve(21.61,22.58,t)
    s=rise*(1.-curve(e-.127,e+.076,t))
    p=route(e)+[0.,0.,.51+.068*sin(t*4.32+j)]
    d=route(e+.1)-route(e-.1)
    rotz=math.atan2(-d[0],d[1])
    if t<e+.072:
        a=rotz+.79*sin(t*3.86+j*1.1)+tau*curve(e-.26,e+.075,t)
        models[160+j]=T(p,rot(.139*cos(t*3+j),.113*sin(t*3.5+j),a)*s*.36)
        solid.append(160+j)
    if e-.094<t<e+.53:
        models[180+j]=T(p)
        solid.append(180+j)
