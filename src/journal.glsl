uniform sampler2D journal;
uniform float playback;
uniform vec3 picoPin,shopPin,portPin,duckPin;
float fadeInOut(float t,float a,float b,float d){return smoothstep(a,a+d,t)*(1.-smoothstep(b-d,b,t));}
void sprite(inout vec3 c,vec2 p,vec4 rect,vec2 loc,float opacity,float sc){
    vec2 uv=(p-loc)/sc;
    if(opacity<=.001||any(lessThan(uv,vec2(0)))||any(greaterThan(uv,rect.zw)))return;
    vec4 ink=textureLod(journal,(rect.xy+uv)/2048.,0.);
    c=mix(c,ink.rgb,clamp(opacity,0.,1.)*ink.a);
}
void center(inout vec3 c,vec2 p,vec4 rect,vec2 spot,float alpha,float s){
    sprite(c,p,rect,spot-rect.zw*.5*s,alpha,s);
}
vec3 interfaceLayer(vec3 color,vec2 st){
    vec2 p=vec2(st.x,1.-st.y)*vec2(1920.,1080.);
    const vec4 tasks[14]=vec4[14](GOAL0,GOAL1,GOAL2,GOAL3,GOAL4,GOAL0,GOAL0,GOAL0,GOAL0,GOAL0,GOAL10,GOAL11,GOAL12,GOAL13);
    const vec4 keys[11]=vec4[11](ACT5,ACT6,ACT7,ACT8,ACT9,ACT5,ACT5,ACT5,ACT5,ACT14,ACT15);
    if(hudAlpha>0. && p.x<642. && p.y<181.){
        vec2 at=vec2(60.-43.*(1.-hudAlpha),45.);
        sprite(color,p,tasks[goal],at,hudAlpha,1.);
        center(color,p,SCALLOP,at+vec2(32.,43.+2.5*sin(2.4*playback)),hudAlpha,1.+pulse*.081);
        if(goal==0 || goal==2){
            for(int i=0;i<collected;i++)
                center(color,p,LIT,at+vec2(98.+32.*i,61.),hudAlpha,.895+pulse*.145);
        }
    }
    if(keyAlpha>0. && p.x>1430. && p.y>880.){
        vec4 act=keys[action-5];
        vec2 org=vec2(1859.-act.z,949.+(1.-keyAlpha)*21.);
        float scale=1.-held*.069;
        vec2 q=(p-org-act.zw*.5)/scale+act.zw*.5;
        sprite(color,q,act,vec2(0),keyAlpha,1.);
        if(held>0. && q.x>16.&&q.x<107.&&q.y>13.&&q.y<60.){
            vec4 r=textureLod(journal,(ACTIVE.xy+q-vec2(10.,10.))/2048.,0.);
            color=mix(color,r.rgb,held*r.a*smoothstep(.43,.69,color.g));
        }
    }
    return color;
}
// Iridescent film with a broad combined reflection and two sharp highlights.
void bubble(inout vec3 c,vec2 p,vec2 ctr,float r,float a){
    vec2 z=(p-ctr)/r;
    float d=length(z);
    if(d>1.09)return;
    float k=max(1.,r);
    vec3 pearl=.75+.25*cos(z.y*4.+z.x*3.+vec3(.3,2.,4.)+playback*1.03);
    float rim=1.-smoothstep(.0,.28+1./k,abs(d-.931));
    vec3 col=mix(vec3(.64,1.,1.),pearl,rim);
    float glint=smoothstep(.57,.98,dot(z,vec2(-.52,-.89)))*(1.-smoothstep(.8,.97,d));
    float g=1.-smoothstep(.104,.153,length((z+vec2(.41,.59))*vec2(.61,1.3)));
    g+=1.-smoothstep(.035,.099,length(z+vec2(.686,.361)));
    g+=1.-smoothstep(.068,.102,length(z-vec2(.26,.819)));
    float alpha=.057+.57*rim+.24*d*d;
    c=mix(c,col,alpha*a*(1.-smoothstep(1.-1.1/k,1.+1./k,d)));
    c=mix(c,vec3(1.),a*clamp(glint*.87+g,0.,1.));
}
float pop(float x){
    x=clamp(x,0.,1.)-1.;
    return 1.+2.07*x*x*x+1.07*x*x;
}
void pointer(inout vec3 c,vec2 p,vec2 mouse,float amount,float s){
    float dc=playback-2.67;
    float pr=fadeInOut(playback,2.573,2.83,.106);
    if(dc>0.&&dc<.48){
        float w=dc/.48;
        float hit=abs(length(p-mouse)-76.*sqrt(w));
        c=mix(c,vec3(1.,1.,.84),amount*(1.-w)*disk(hit,2.8-1.6*w));
    }
    float sc=s*(1.-.24*pr);
    sprite(c,p,POINTER,mouse-vec2(8.,6.)*sc,amount,sc);
}
void option(inout vec3 c,vec2 p,int j,vec2 pos,float a,float h,float s){
    const vec4 idle[6]=vec4[6](OFF0,OFF1,OFF2,OFF3,OFF4,OFF5);
    const vec4 on[6]=vec4[6](ON0,ON1,ON2,ON3,ON4,ON5);
    s*=1.+h*(.061+.009*sin(playback*6.));
    if(j==0)s*=1.-.086*fadeInOut(playback,2.59,2.84,.103);
    vec2 q=(p-pos)/s;
    if(abs(q.x)>332.||abs(q.y)>83.)return;
    if(h<1.)center(c,q,idle[j],vec2(0),a,1.);
    if(h>.001){
        center(c,q,on[j],vec2(0),a*h,1.);
        float d=length(vec2(max(0.,abs(q.x+1.)-220.),q.y+4.));
        float shimmer=abs(q.x+.52*q.y+380.-760.*fract(playback*.84+float(j)*.31));
        c=mix(c,vec3(1.),a*h*disk(d,43.)*(.17*(1.-smoothstep(0.,36.,shimmer))+.18*disk(abs(shimmer-56.),4.)));
        center(c,q,SPARKLE,vec2(-208.,-31.),a*h,.32+.1*sin(playback*7.));
        center(c,q,SPARKLE,vec2(225.,25.),a*h,.26+.16*cos(playback*7.));
    }
}
vec3 navigation(vec3 c,vec2 st){
    float t=playback;
    vec2 p=vec2(st.x,1.-st.y)*vec2(1920.,1080.);
    float a=fadeInOut(t,10.48,13.43,.234);
    if(t>5.99&&t<24.||t>81.&&t<91.8){
        center(c,p,JOB,duckPin.xy,duckPin.z,.749);
        center(c,p,t<21.?JOB:DONE,picoPin.xy,picoPin.z,.91);
        center(c,p,SHOP,shopPin.xy,shopPin.z,.79);
        center(c,p,PORT,portPin.xy,portPin.z,.84);
        float b=fadeInOut(t,8.94,10.67,.192);
        center(c,p,OFFER,vec2(960.,900.+(1.-b)*24.),b,.977);
        if(t>9.&&t<11.)center(c,p,USEKEY,vec2(856.,898.),fadeInOut(t,10.26,10.64,.073),.977);
        if(a>0.){
            vec2 q=vec2(1169.+(1.-a)*101.,375.);
            sprite(c,p,CONTRACT,q,a,1.15);
            sprite(c,p,ACCEPT,q+vec2(27.,188.)*1.15,a*fadeInOut(t,12.76,13.29,.061),1.15);
        }
        b=fadeInOut(t,13.22,16.31,.27);
        sprite(c,p,TAKEN,vec2(1507.+(1.-b)*48.,56.),b,1.);
        if(t>85.&&t<87.5){
            center(c,p,HANDOVER,vec2(979.,906.),fadeInOut(t,85.26,86.96,.21),1.);
            center(c,p,USEKEY,vec2(873.,904.),fadeInOut(t,86.49,86.92,.06),1.);
        }
        b=fadeInOut(t,86.69,89.83,.24);
        sprite(c,p,PAID,vec2(1507.+(1.-b)*48.,56.),b,1.);
    }
    const vec4 counter[11]=vec4[11](C0,C1,C2,C3,C4,C5,C6,C7,C8,C9,C10);
    if(t>27.&&t<36.||t>84.&&t<87.){
        float b=fadeInOut(t,27.35,35.81,.33)+fadeInOut(t,84.19,86.8,.29);
        float u=(t-29.9)/.515;
        int n=clamp(int(floor(u+.023))+1,0,10);
        float hit=u<0.||u>=10.?0.:sin(3.14159*pow(fract(u),.56));
        vec2 q=vec2(1600.+(1.-b)*54.,53.);
        sprite(c,p,ROOM,q,b,1.);
        center(c,p,counter[n],q+vec2(218.,35.),b,1.+hit*.092);
        if(hit>.01){
            center(c,p,TOTEM,q+vec2(39.,33.),hit,.84+.196*hit);
            center(c,p,SPARKLE,q+vec2(14.+52.*fract(u),17.),hit,.49*hit);
            float e=smoothstep(.03,.81,fract(u));
            vec2 token=mix(vec2(967.,438.),q+vec2(39.,33.),e);
            token.y-=198.*sin(3.14159*e);
            center(c,p,TOTEM,token,b*fadeInOut(fract(u),.015,.82,.16),.49+.34*e);
        }
        b=fadeInOut(t,34.49,35.99,.23);
        sprite(c,p,FOUND,q+vec2(-96.,87.+(1.-b)*13.),b,1.);
    }
    if(t>92.2){
        bool endgame=t>92.;
        float begin=endgame?92.35:.226;
        float dt=t-begin;
        float leave=endgame?0.:smoothstep(2.94,3.54,t);
        float vis=smoothstep(-.044,.28,dt)*(1.-leave);
        if(vis<.001)return c;
        float x=endgame?428.:430.;
        float top=1.-pop(dt/.51);
        vec2 shift=vec2(-163.*leave,62.*top+3.*sin(2.07*t));
        for(int j=0;j<24;j++){
            float id=float(j)+1.;
            float r=5.+45.*pow(fract(id*.618),3.);
            vec2 ctr=vec2(1990.*fract(id*.377)+17.*sin(t*1.5+id),1140.-mod(id*159.3+t*(65.+id*1.75),1210.));
            vec2 m=abs(ctr-vec2(437.,513.))-vec2(298.,377.);
            vec2 k=abs(ctr-vec2(1295.,531.))-vec2(411.,274.);
            bubble(c,p,ctr,r,vis*.95*smoothstep(-19.,36.,max(m.x,m.y))*smoothstep(-48.,13.,max(k.x,k.y)));
        }
        vec2 local=p-shift;
        // A pair of floating ornaments frame the menu, leaving the koi clear.
        center(c,local,SEASTAR,vec2(114.,751.+16.*sin(2.5*t)),vis,.774);
        center(c,local,FLOWER,vec2(708.,343.+10.*cos(t*3.)),vis,.676);
        bubble(c,local,vec2(113.,604.+12.*sin(t*1.9)),24.,vis);
        bubble(c,local,vec2(70.,656.+17.*sin(t*1.9)),12.,vis);
        bubble(c,local,vec2(725.,222.+14.*sin(t*2.9)),26.,vis);
        bubble(c,local,vec2(764.,167.+12.*sin(t*2.9)),10.,vis);
        if(!endgame){
            center(c,local,BRAND,vec2(x,215.),vis,1.079-.17*top);
            center(c,local,PAUSE,vec2(x,368.),vis,.93);
            center(c,local,SHELL,vec2(693.,916.+8.*sin(t*2.6)),vis,.721);
            center(c,local,FLOWER,vec2(625.,935.+8.*cos(t*2.6)),vis,.476);
            float map=fadeInOut(t,1.001,1.793,.142);
            for(int j=0;j<4;j++){
                float y=dt-.033-.058*float(j);
                float rise=1.-pop(y/.452);
                float h=j==0?1.-map:(j==1?map:0.);
                option(c,local,j,vec2(x,498.+float(j)*113.+rise*50.),smoothstep(0.,.223,y)*(1.-leave),h,1.-rise*.205);
            }
            float u=smoothstep(.57,1.26,t),v=smoothstep(1.48,2.14,t);
            vec2 mouse=mix(vec2(1096.,742.),vec2(556.,619.),u);
            mouse.y-=99.*sin(u*3.14159);
            mouse=mix(mouse,vec2(568.,505.),v);
            mouse.x+=29.*sin(v*3.14159);
            mouse+=vec2(-7.,-4.)*smoothstep(2.24,2.577,t);
            pointer(c,p,mouse,fadeInOut(t,.415,3.048,.204),.842);
        }else{
            float up=78.*smoothstep(96.62,97.16,t);
            local.y+=up;
            center(c,local,AWARD,vec2(x,219.),vis,1.-top*.18);
            float q=1.-pop((dt-.297)/.52);
            center(c,local,REPORT,vec2(x,487.+q*46.),smoothstep(.3,.635,dt),1.-.104*q);
            for(int i=0;i<11;i++){
                float id=float(i);
                float k=fract(.65*dt+id*.243);
                vec2 at=vec2(x+344.*cos(id*3.62),297.-k*221.);
                center(c,local,SPARKLE,at,vis*sin(k*3.14),.17+.234*sin(k*3.14));
            }
            float h1=fadeInOut(t,95.03,96.69,.152),h2=smoothstep(96.49,96.69,t);
            for(int j=0;j<2;j++){
                float y=dt-.715-.12*float(j);
                float rise=1.-pop(y/.526);
                option(c,local,4+j,vec2(x,708.+float(j)*122.+rise*59.),smoothstep(0.,.33,y),j==0?h1:h2,1.-rise*.183);
            }
            float teaser=pop((t-96.65)/.49);
            center(c,local,TEASER,vec2(x,997.+28.*(1.-teaser)+sin(t*3.)*3.),smoothstep(96.65,96.91,t),.926-.19*(1.-teaser));
            float u=smoothstep(94.24,95.48,t),v=smoothstep(96.14,96.876,t);
            vec2 mouse=mix(vec2(1164.,577.),vec2(559.,719.),u);
            mouse.y+=117.*sin(u*3.14159);
            mouse=mix(mouse,vec2(571.,836.),v);
            mouse.x-=44.*sin(v*3.14159);
            mouse+=vec2(7.,-5.)*smoothstep(97.25,97.86,t)-vec2(0.,up);
            pointer(c,p,mouse,smoothstep(94.21,94.54,t),.86);
        }
    }
    return c;
}
