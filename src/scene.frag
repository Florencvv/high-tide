in vec3 pos,N,L,base;
in vec2 uv;
flat in int mat;
out vec4 frag;
uniform float clipZ;
void main(){
    if(pos.z<clipZ)discard;
    vec3 v=normalize(eye-pos),n=dot(N,N)<1.e-10?vec3(0.,0.,1.):normalize(N),c=base;
    if(dot(n,v)<0.)n=-n;
    float spec=.035,ex=50.;
    vec2 a=pos.xy+pos.z*vec2(.73,.39);
    if(mat>=91&&mat<=94){
        float rim=pow(1.-clamp(dot(n,v),0.,1.),2.);
        float flash=pow(max(0.,dot(n,normalize(v+vec3(-.44,-.64,.62)))),26.);
        float ray=pow(max(0.,cos(L.x*4.+L.z*2.-time*6.)),19.);
        vec3 col=base*(.74+.39*n.z+.17*n.x+rim*.27+.24*abs(n.y));
        if(mat==91)col+=vec3(.31,.137,.025)+vec3(1.,.86,.42)*(flash*.93+.17*ray);
        if(mat==92)col=base*.66+rim*.13;
        if(mat==93)col=base*1.35+vec3(.31,.31,.23)*(ray+.44);
        if(mat==94)col=base*1.94;
        frag=vec4(mix(col,fog(col,pos),.45),1.);return;
    }
    if(mat>=60){
        float dist=length(pos-eye);
        float rim=pow(1.-clamp(dot(n,v),0.,1.),2.);
        float sh=shadow(pos+n*.027);
        float diffuse=max(0.,dot(n,sun))*sh;
        vec3 h=normalize(v+sun);
        float gleam=pow(max(0.,dot(n,h)),48.)*sh;
        vec2 caustic=vec2(pos.x-.38*pos.z,pos.y+.53*pos.z);
        float k=glow(caustic*.84);
        vec3 paint=base;
        vec3 emission=vec3(0);
        if(mat==60||mat==63){
            paint*=.86+.17*fbm(a*5.)+.072*noise(a*71.);
            if(mat==63)paint*=.82+.18*smoothstep(.011,.05,fract(pos.z*2.7));
        }
        if(mat==61){paint*=.87+.34*reflect(-v,n).z;gleam*=3.;emission+=base*.145;}
        if(mat==62){emission=base*1.17+.12;paint*=.46;}
        if(mat==64){
            paint*=.82+.18*cos(uv.x*100.53);
            if(fract(uv.y*17.+.21*sin(uv.x*100.53))<.089)paint*=.57;
            if(fract(uv.x*16.)<.061 || uv.y<.078)paint=vec3(1.,.72,.24);
        }
        if(mat==65){
            vec2 tile=pos.xy*.88;
            vec2 g=abs(fract(tile)-.5);
            float path=min(abs(pos.x-8.8*exp(-pow(abs((pos.y-36.)/11.),2.))),abs(pos.x+8.8*exp(-pow(abs((pos.y-36.)/11.),2.))));
            paint=mix(vec3(.09,.43,.57),vec3(.154,.679,.7),hash(floor(tile)));
            if(max(g.x,g.y)>.48)paint*=.48;
            if(abs(length(g)-.35)<.027)paint+=vec3(.1,.18,.12);
            if(path>3.4)paint=mix(paint,vec3(.87,.75,.49)*(.64+.54*fbm(a*.58)),smoothstep(3.4,4.,path));
            if(abs(path-3.19)<.16)paint=vec3(.97,.68,.22);
        }
        if(mat==70||mat==73){
            float speck=fbm(L.xz*4.4+L.y);
            paint=mix(vec3(.82,.079,.26),vec3(1.,.51,.124),smoothstep(-2.2,3.8,L.z+speck*.71));
            if(mat==73)paint=mix(paint,vec3(1.,.657,.37),1.-smoothstep(.067,.115,min(uv.x,1.-uv.x)));
            paint=mix(paint,vec3(1.,.81,.47),.77*smoothstep(.71,.767,speck));
            emission=paint*.28+vec3(.39,.091,.012)*rim;
            gleam*=.7;
        }
        if(mat==71){emission+=base*.21;}
        if(mat==72){emission=base*.25;rim*=.19;gleam*=.21;k*=.12;}
        if(mat==74){
            vec3 q=reflect(-v,n);
            paint=mix(vec3(1.,.473,.689),vec3(.224,.953,1.),smoothstep(-.79,.86,q.z));
            emission=vec3(.33,.56,.58)+.49*pow(max(0.,dot(n,v)),4.)+.27*rim;
            gleam*=2.;
        }
        if(mat==75){
            float f=.5+.5*cos(34.*3.14159*uv.x);
            paint=mix(vec3(.68,.19,.52),vec3(1.,.734,.55),.66*f+.32*uv.y);
            paint=mix(paint,vec3(.31,.97,.99),rim*.71);
            emission=paint*.19;gleam*=1.71;
        }
        if(mat==66){emission=base*.34;paint*=1.09;}
        if(mat==67){paint*=.71+.29*uv.y+.091*sin(uv.x*73.);emission=base*.2;}
        if(mat==68){paint*=.7+.51*fbm(a*3.);}
        if(mat>=76 && mat<=81){
            if(dist<1.38)discard;
            if(mat==76){if(dist<2.1)discard;emission=base*.71;}
            if(mat==77){
                float f=abs(dot(v,n));
                if(f>.62&&dot(n,sun)<.77)discard;
                frag=vec4(fog(vec3(.32,.68,.86)+rim*.83+gleam,pos),1.);return;
            }
            if(mat==78||mat==79){
                float rib=pow(.5+.5*cos(uv.x*87.96),8.);
                paint=mix(base,vec3(.21,.57,.97),.55*uv.y);
                emission=paint*.31+base*(.71*rim+.27*rib)+.36*pow(1.-uv.y,8.);
                if(mat==79)emission=base*(.48+.38*sin(time*3.1+uv.y*17.));
                k*=.48;
            }
            if(mat==80){
                if(abs(uv.y-.44)<.064||abs(uv.y-.702)<.045||uv.y<.252)paint=vec3(.99,.88,.68);
                if(uv.y>.74 && uv.y<.87 && abs(sin(uv.x*6.28)-.25)<.29)paint=vec3(.04,.04,.16);
            }
        }
        if(mat==89){
            vec2 q=(uv-vec2(.5,.42))*vec2(1.,2.46);
            float a=atan(q.y,q.x);
            float d=length(q);
            float rimline=min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y)*2.1);
            if(rimline<.052 || abs(rimline-.096)<.01 || d<.118 || abs(d-.226-.053*cos(8.*a))<.037)paint=vec3(1.,.776,.28);
            paint*=.86+.14*cos(uv.x*11.+time*2.+uv.y*7.);
            emission=paint*.25;
        }
        if(mat==90){
            vec3 e=base.r>.98&&base.b>.88?vec3(2.,2.,1.4):vec3(2.6,.92,.065);
            frag=vec4(fog(e*(.92+.19*cos(time*8.-pos.y*.91)),pos),1.);return;
        }
        if(mat==88){
            float phi=6.283*uv.x+uv.y*8.-time*2.35;
            float m=fbm(vec2(cos(phi),sin(phi))*(1.+uv.y*1.6)+uv.y*3.);
            vec3 c1=mix(vec3(.019,.37,.79),vec3(.11,1.17,1.4),smoothstep(.21,.62,m));
            c1+=pow(max(0.,cos(48.*uv.y+9.*m+time*5.)),5.)*.46;
            c1+=.91*(1.-smoothstep(.0,.68,uv.y))+.71*smoothstep(.88,1.,uv.y);
            frag=vec4(fog(c1,pos),1.);return;
        }
        if(mat==82){
            float f=smoothstep(42.08,42.23,time);
            emission=mix(vec3(.82,.231,.114),vec3(.11,1.54,1.41),f);
            paint*=.57;
        }
        if(mat==83){
            float swirl=sin(uv.y*63.+.7*sin(uv.x*21.));
            paint*=.81+.16*swirl;
            if(uv.x<.054||uv.y<.22)paint=vec3(.93,.52,.11);
            if(abs(uv.y-.16)<.024||abs(uv.y-.69)<.012)emission=vec3(1.72,.79,.19);
        }
        if(mat==84||mat==85||mat==86||mat==87){
            if(dist<1.17)discard;
            if(mat==87){
                float age=time-(35.48+10.98*uv.y);
                if(age<.076||age>1.18||abs(uv.x-.5)>.49*smoothstep(.08,.27,age)*(1.-smoothstep(.38,1.18,age)))discard;
            }
            if(mat==84){
                float age=time-(time<27.?23.95:(time<40.?33.02:41.65))-float(group-153)*.119;
                if(abs(uv.y-.5)>.5*(1.-smoothstep(.39,1.03,age)))discard;
            }
            frag=vec4(fog(base*vec3(1.36,1.48,1.36),pos),1.);return;
        }
        vec3 rgb=paint*(vec3(.50,.73,.85)*(.8+.24*n.z)+light*(diffuse*.68+.07));
        rgb+=vec3(.64,.98,1.)*(rim*.146+.43*gleam)+emission;
        rgb+=vec3(.35,.68,.52)*k*(.17+.47*sh)*(.61+.39*n.z);
        frag=vec4(fog(rgb,pos),1.);return;
    }
    if(mat==0){
        c*=.948+.068*fbm(a*4.)+.042*noise(a*65.);
    }
    if(mat==50||mat==51||mat==52){
        if(pos.z<.052 || distance(pos,eye)<.49)discard;
        if(mat==51)frag=vec4(base*vec3(2.45,1.29,.88)*(.82+.18*cos(uv.x*56.)),1.);
        else frag=vec4(1.43,.931,.22,1.);
        return;
    }
    if(mat==46){
        c=mix(c,vec3(1.,.945,.768),step(.5,fract(uv.x*8.)));
        float band=abs(uv.y-.5);
        if(band<.035 || abs(band-.31)<.014)c=vec3(.99,.625,.135);
        if(abs(band-.068)<.015)c=vec3(.02,.232,.375);
        c*=.93+.064*cos(uv.x*6.283*16.);
    }
    if(mat==47){
        float n=fbm(vec2(uv.x*34.,uv.y*5.-time*6.));
        float w=fbm(vec2(uv.x*71.,uv.y*7.-time*7.));
        vec3 flow=mix(vec3(.006,.48,.68),vec3(.19,.91,.94),n);
        flow=mix(flow,vec3(.96,1.,1.),smoothstep(.608,.816,n*.68+w*.56+pow(uv.y,8.)));
        frag=vec4(fog(flow,pos),1.);return;
    }
    if(mat==48||mat==49){
        frag=vec4(.71,.99,1.,1.);return;
    }
    if(mat==41){
        float age=time-(33.68+20.69*uv.y);
        if(age<.06||age>1.47||time>55.62)discard;
        float n=smoothstep(.06,.24,age)*(1.-smoothstep(.59,1.47,age));
        n*=smoothstep(.76,3.2,distance(pos,eye))*(1.-smoothstep(.46,1.34,age));
        if(abs(uv.x-.5)>n*.49 || n<.01)discard;
        frag=vec4(base*vec3(1.23,1.18,1.11),1.);return;
    }
    if(mat==38||mat==39){
        if(group==60){frag=vec4(1.36,.891,.24,1.);return;}
        float shine=group>=50&&group<=52?smoothstep(0.,.21,time-(group==50?39.5:group==51?46.5:53.)):0.;
        if(mat==39)frag=vec4(mix(vec3(2.6,1.56,.31),vec3(.39,2.1,2.7),shine),1.);
        else frag=vec4(mix(vec3(.026,.39,.45),vec3(.21,1.64,1.74),shine),1.);
        return;
    }
    if(mat==40||mat==42||mat==44){
        if(distance(pos,eye)<.95)discard;
        frag=vec4(base*vec3(1.97,1.57,1.4),1.);return;
    }
    if(mat==37||mat==36){
        if(mat==37 && distance(pos,eye)<.9)discard;
        frag=vec4(base*vec3(2.4,1.58,1.2),1.);
        return;
    }
    if(mat==15||mat==18){
        if(distance(pos,eye)<.75) discard;
        vec3 d=reflect(-v,n);
        frag=vec4(mix(vec3(.25,.8,.94),base,.62)+.48*pow(1.-abs(dot(v,n)),2.)+.54*max(0.,d.z),1.);
        return;
    }
    if(mat==16 && length(eye-pos)<.51)discard;
    if(mat==24){c=vec3(1.,.992,.96);}
    if(mat==19){
        float dots=hash(floor(L.xy*9.));
        c=mix(c,vec3(.39,.91,1.),smoothstep(.88,.96,dots));
        if(v.z<0.)c=vec3(.9,.95,1.);
    }
    if(mat==20||mat==21){
        vec2 st=L.xy+L.z*vec2(.81,.17);
        float pat=fbm(st*1.7);
        c=mix(vec3(.025,.19,.48),vec3(.04,.77,.86),pat*.64+.14*L.z+.22);
        float z=L.z+.89+.17*sin(L.y*.68)+.58*(pat-.55);
        float belly=1.-smoothstep(-.4,.02,z);
        c=mix(c,vec3(.94,.97,.975)*(.89+.11*sin(L.x*5.2+L.y*.74)),belly);
        c+=.38*glow(st*.75);
        vec2 grid=vec2(atan(L.z,L.x)*4.3,L.y*1.4);
        grid+=.26*sin(grid.yx*2.6);
        float stars=1.-smoothstep(.036,.105,length(fract(grid)-.5));
        c=mix(c,vec3(1.,.92,.58),stars*step(.4,hash(floor(grid)))*step(.15,z));
        if(mat==21)c=mix(vec3(.91,.967,.98),vec3(.016,.44,.69),smoothstep(.12,.23,uv.x)*.91);
        spec=.36;
    }
    if(mat==35){
        float r=fbm(vec2(pos.x*3.,pos.z*.37+time*3.1));
        frag=vec4(fog(mix(vec3(.08,.58,.67),vec3(1.,1.,.97),smoothstep(.31,.77,r)),pos),1.);
        return;
    }
    if(mat==25){
        c*=.77+.22*uv.x+.14*uv.y;
        spec=.083;
    }
    if(mat==27||mat==28){
        float g=fbm(4.*a+noise(a*17.));
        c*=.78+.31*g+.09*noise(a*65.);
        if(mat==27){
            float veins=smoothstep(.32,.44,noise(vec2(a.x,9.*pos.z+.31*noise(a))));
            c*=.91+.14*veins;
            c=mix(c,vec3(.22,.37,.115),smoothstep(.41,.9,n.z+.36*(g-.6))*.8);
        }
    }
    if(mat==29){
        vec2 tx=vec2(dot(pos.xy,vec2(.73,1.)),pos.z)*4.;
        vec2 g=fract(tx)-.5;
        float rose=abs(length(g)-.27-.152*cos(6.*atan(g.y,g.x)));
        c=mix(c,vec3(.98,.91,.72),1.-smoothstep(.04,.07,rose));
        spec=.44;
    }
    if(mat==30){
        vec3 ray=reflect(-v,n);
        c=mix(c,sky(ray),.13+.17*smoothstep(-.1,.4,ray.z));
        c+=vec3(.045,.066,.094)*noise(ray.xz*4.);
        spec=.86;ex=135.;
    }
    if(mat==31)c*=.85+.22*noise(vec2((pos.x+pos.y)*76.,pos.z*2.7));
    if(mat==32){
        float a=atan(n.y,n.x)*9.;
        float row=fract(asin(clamp(n.z,-1.,1.))*13.);
        c*=.93+.09*cos(a*3.)+.014*cos(6.28*row);
        if(row<.06)c*=.92;
        spec=.39;
    }
    if(mat==33)c*=.954+.04*sin(93.*a.x)+.026*sin(68.*a.y);
    if(mat==1){spec=1.6;ex=85.;c*=vec3(1.,.9,.68);}
    if(mat==2){spec=.55;ex=105.;}
    if(mat==3){
        vec2 st=L.xy*3.+vec2(0,L.z)*1.75;
        float x=fbm(st*1.45+13.);
        float pigment=smoothstep(.525,.54,x);
        pigment=max(pigment,1.-smoothstep(.135,.145,length((L.xy-vec2(0,.63))*vec2(1.,1.12))));
        c=mix(vec3(1.,.993,.959),vec3(1.,.218,.085),pigment);
        c=mix(c,vec3(.036,.16,.29),smoothstep(.662,.687,fbm(st*1.6+6.)));
        spec=.64;ex=110.;
    }
    if(mat==4){spec=2.;ex=145.;}
    if(group==1&&mat==4&&base.r<.05){
        vec2 q=vec2(dot(n,vec3(-.51,.85,0.)),n.z);
        float rings=sin(260.*atan(q.y,q.x)+22.*noise(q*17.));
        c+=vec3(.027,.09,.16)*(.5+.5*rings)*smoothstep(.15,.83,length(q));
        vec2 z=vec2(q.x+.34-.55*(time>64.?time-66.:time),q.y-.28);
        float tail=(1.-smoothstep(.02,.08,abs(z.y+.085*sin(6.*z.x))))*step(-.5,z.x)*step(z.x,-.16);
        float body=1.-smoothstep(.112,.129,length(z*vec2(.41,1.)));
        float fin=1.-smoothstep(.033,.06,length((z+vec2(.04,.087))*vec2(.47,1.)+vec2(0.,-.64*z.x)));
        c=mix(c,vec3(.06,.41,.69),max(body,max(fin,tail))*.94);
    }
    if(mat==5){frag=vec4(2.,2.,2.,group==1?0.:1.);return;}
    if(mat==6){
        c=mix(vec3(1.,.26,.08),vec3(1.,.8,.4),pow(uv.y,2.1));
        c=mix(c,vec3(1.,.98,.82),smoothstep(.78,.89,uv.y));
        c*=.94+.06*cos(uv.x*310.);
        spec=.28;
    }
    if(mat==8){
        vec2 q=pos.xy*3.8;
        c=mix(c,vec3(.93,.985,1.),hash(floor(q))*.68);
        if(min(fract(q.x),fract(q.y))<.035)c*=.68;
    }
    if(mat==12){
        vec2 cliff=vec2(dot(pos.xy,vec2(.73,.81)),pos.z);
        float ledge=fbm(cliff*vec2(.26,.061))+.125*noise(cliff*vec2(1.7,.3));
        c=mix(vec3(.25,.33,.32),vec3(.86,.74,.58),smoothstep(.21,.76,ledge));
        float grass=smoothstep(.35,.68,n.z+fbm(cliff*.64)*.69);
        c=mix(c,mix(vec3(.058,.30,.24),vec3(.51,.68,.26),fbm(a*.16)),grass);
        c*=.81+.38*noise(cliff*vec2(1.4,1.31));
        c*=.81+.38*fbm(a*.58);
    }
    if(mat==11){
        vec2 tx=pos.xy*3.4;
        c*=.93+.075*cos(6.283*tx.x)+.05*cos(tx.y*6.28);
    }
    if(mat==10)c*=.81+.2*fbm(a*2.);
    vec3 h=normalize(v+sun);
    float sh=shadow(pos+n*.033);
    float diff=max(0.,dot(n,sun))*sh;
    float edge=pow(1.-sat(dot(n,v)),3.);
    vec3 refl=reflect(-v,n);
    vec3 amb=mix(vec3(.50,.73,.78),vec3(.69,.8,.99),n.z*.5+.5);
    vec3 lit=amb*(.83+.14*n.z)+light*diff*.59;
    if(group==0){
        float ao=mix(1.,openSky(pos+n*.126),1.-smoothstep(74.,104.,distance(eye,pos)));
        vec3 skyFill=mix(vec3(.64,.74,.84),vec3(.71,.81,1.),n.z*.5+.5);
        skyFill+=vec3(.056,.026,.008)*(1.-abs(n.z));
        lit=skyFill*(.841+.122*n.z)*mix(ao,1.,.19)+light*diff*.62;
        lit+=vec3(.022,.057,.044)*exp(-abs(pos.z-(pos.y<41.?0.:-10.))*.54);
        if(mat==25)lit+=vec3(.20,.17,.086)*(.2+.8*sh);
    }
    if(mat==6||mat==7)lit+=vec3(.21,.17,.06)*(1.-diff);
    vec3 col=c*lit;
    if(mat==24)col*=1.33;
    if(mat==0||mat==11){
        col*=.89+.11*smoothstep(-10.,-7.8,pos.z);
        col+=vec3(.024,.024,.016)*noise(a*27.);
    }
    if(mat==1)col=c*(.55+diff*.84+smoothstep(-.25,.25,refl.z)*.46);
    col+=spec*sh*pow(max(dot(h,n),0.),ex)*light;
    col+=edge*vec3(.46,.79,1.)*min(.42,spec*.45+.05);
    if(mat>=1&&mat<=4)col+=spec*.28*smoothstep(.46,.54,refl.z)*vec3(.69,.94,1.);
    float water=pos.y<42.?0.:-10.;
    float dz=pos.z-water;
    if(dz<1.6){
        float k=glow(a+dz*.48)*(1.-smoothstep(-.38,1.6,dz));
        col+=vec3(.34,.48,.41)*k*(.35+.65*sh);
    }
    if(group>=211&&group<=217&&mat==0){
        col=mix(col,c*vec3(1.09,.962,.974),.56)+vec3(.11,.083,.05)*edge;
    }
    if(any(isnan(col))||any(isinf(col)))col=base*.71;
    frag=vec4(fog(col,pos),group==1?0.:1.);
}
