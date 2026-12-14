layout(location=0) in vec3 vertex;
layout(location=1) in vec3 norm;
layout(location=2) in vec2 uv0;
layout(location=3) in vec4 a;
layout(location=4) in vec4 b;
layout(location=5) in vec4 c;
layout(location=6) in vec4 color;
uniform vec3 fish;
uniform mat4 vp,model,sunvp;
uniform float time,playback;
uniform int group;
out vec3 pos,N,L,base;
out vec2 uv;
flat out int mat;
void main(){
    mat=int(color.w+.5);base=color.xyz;uv=uv0;
    mat3 m=transpose(mat3(a.xyz,b.xyz,c.xyz));
    vec3 p=m*vertex+vec3(a.w,b.w,c.w);
    vec3 n=transpose(inverse(m))*norm;
    n=dot(n,n)<1.e-12?vec3(0.,0.,1.):normalize(n);
    L=p;
    if(group==218){
        float k=step(1.5,c.w), seed=fract(c.w);
        float age=playback-mix(-.27,1.73,k)-.21*seed;
        float life=clamp(age/((.57+b.w*1.03)*(mat==0?1.38:1.)),0.,1.);
        float h=4.*life*(1.-life)*(.18+b.w*mix(1.95,1.29,k));
        float r=.26+life*(.36+1.79*seed);
        vec3 delta=p-vec3(a.w,b.w,c.w);
        if(mat==0){
            float j=life*7.;
            delta.yz=mat2(cos(j),sin(j),-sin(j),cos(j))*delta.yz;
        }
        p=delta*(smoothstep(0.,.09,life)*(1.-smoothstep(.72,1.,life)))+
            vec3(-.29+r*cos(a.w),mix(-.78,-.083,k)+r*sin(a.w),h-.05);
    }
    if(group==130){
        float amt=smoothstep(1.61,5.,length(p.xy));
        p.z+=amt*.49*sin(2.69*time+.87*p.x+p.y);
        p.y+=amt*.36*cos(2.45*time-.68*p.x+.5*p.y);
        p.x+=amt*.29*sin(2.18*time-.83*p.x+p.z);
    }
    if(mat==67){
        p.x+=.38*uv.y*uv.y*sin(time*1.72+p.z*.8+a.w);
        p.y+=.21*uv.y*uv.y*cos(time*1.9+b.w);
    }
    if(mat==76||mat==77){
        p.z+=mod(c.w+time*(mat==76?.43:1.04),20.)-c.w;
        p.x+=.38*sin(time*1.63+.9*p.z+a.w);
    }
    if(mat==78||mat==79){
        float phase=time*2.9+b.w;
        vec3 q=p-vec3(a.w,b.w,c.w);
        p.xy+=q.xy*(.106*sin(phase)+.014*cos(4.*phase));
        p.z+=.57*sin(phase*.56)+.138*cos(phase)-.091*sin(phase)*q.z;
        p.x+=.47*sin(time+q.z*.97+c.w)+.13*sin(phase+3.1*q.z)*min(1.,abs(q.z));
    }
    if(mat==80||mat==81){
        vec3 mid=vec3(a.w,b.w,c.w);
        p.y+=.24*sin(time*8.46+vertex.x*3.+c.w)*max(0.,-vertex.x-.51);
        vec3 offset=vec3(3.21*sin(time*.89+c.w*.18),.47*sin(time*1.18+a.w),.64*sin(time*1.33+b.w*.51));
        if(c.w>10.&&b.w>52.&&b.w<80.)offset.z+=1.;
        if(b.w>73.&&b.w<89.&&c.w<9.5){
            float evade=smoothstep(39.02,39.58,time)*(1.-smoothstep(41.38,41.96,time));
            offset.z-=3.17*evade;
            offset.x+=1.38*evade;
        }
        if(b.w>34.&&b.w<46.&&a.w>0.){
            float evade=smoothstep(25.28,26.86,time)*(1.-smoothstep(28.71,29.96,time));
            float ceiling=7.75+.248*(b.w-37.)+.144*sin(a.w*2.+time*2.);
            offset.z+=evade*max(0.,ceiling-(mid.z+offset.z));
        }
        float avoid=1.-smoothstep(.59,2.38,distance(mid+offset,fish));
        offset.z+=avoid*1.83;
        p+=offset;
    }
    if(mat==94){
        float age=clamp((time-23.9-float(group-180)*.515+.094)/.62,0.,1.);
        vec3 seeds=vec3(a.w,b.w,c.w);
        p=(p-seeds)*sin(age*3.14159)*1.61+vec3(seeds.x,seeds.y,.29+seeds.z)*(age*2.35)-vec3(0.,0.,age*age*1.5);
    }
    if(mat==89){
        p.y+=uv.y*(.46*cos(uv.y*7.53+time*2.7+a.w)+.136*sin(uv.x*13.+time*2.4));
        p.x+=.143*uv.y*sin(uv.y*4.+time*1.72);
    }
    if(mat==85){
        vec3 seed=vec3(a.w,b.w,c.w);
        float age=fract(seed.y+time*.97);
        float power=smoothstep(35.74,36.16,time);
        p=(p-seed)*(1.-age)*power+vec3(seed.x*(.72+age),-.6-age*4.,seed.z*(.6+age*.73));
    }
    if(mat==86){
        float age=time-42.12-b.w*.28;
        float r=3.74+age*(4.*c.w-2.6);
        p=(p-vec3(a.w,b.w,c.w))*smoothstep(0.,.11,age)*(1.-smoothstep(.77,1.52,age))
          +vec3(sin(a.w+age*.43)*r,-age*(c.w*6.),cos(a.w+age*.43)*r);
    }
    if(mat==84){
        float age=mod(float(group-153),3.)*.119;
        float e=time-(time<27.?23.95:(time<40.?33.02:41.65))-age;
        p.xy=mix(normalize(p.xy),p.xy,.48*(1.-smoothstep(.49,1.08,e)));
        p.z*=1.-smoothstep(.49,1.08,e);
    }
    if(group==1){
        float clockTime=time+(528.-84.*6.2831853)/-8.*smoothstep(62.,66.,time);
        if(playback<6.)clockTime+=.41*sin(playback*1.6)*(1.-smoothstep(2.96,5.68,playback));
        if(playback>9.6&&playback<14.5)clockTime+=.251*sin((playback-10.)*2.7)*smoothstep(9.6,10.8,playback)*(1.-smoothstep(12.8,14.5,playback));
        if(playback>92.3)clockTime+=(playback-92.3)*.417*smoothstep(92.3,94.,playback);
        float t=clockTime*8.+p.y*3.4;
        float amp=.028+.26*pow(max(0.,-p.y/1.76),1.85);
        p.x+=sin(t)*amp;
        n.y-=n.x*(cos(t)*3.4*amp-.18*sin(t)*max(0.,-p.y));
        p.z+=.11*sin(t*1.1-.4*6.2831853*smoothstep(63.25,66.,time))*pow(abs(p.x)*1.5,2.);
    }
    if(mat==50||mat==51||mat==52){
        float age=time-(53.22+(37.-b.w)*.226);
        if(mat==50)p.z-=2.*(1.-smoothstep(-.4,.09,age));
        else {
            p.z+=-.43+max(0.,age+.33)*.93;
            p.x+=.21*sin(age*1.52+b.w);
        }
    }
    if(mat==48)p.z+=.13*sin(time*4.+p.x*6.+p.y);
    if(mat==49){
        float v=fract(b.w+time*.63);
        p=p-vec3(a.w,b.w,c.w)+vec3(a.w,41.01+2.77*v+.83*v*v+.57*c.w,-10.*v*v+.1*c.w);
    }
    if(mat==40){
        vec3 seed=vec3(a.w,b.w,c.w);
        p+=seed*(.71+.28*sin(time*3.+a.w*7.));
    }
    if(mat==42){
        vec3 seed=vec3(a.w,b.w,c.w);
        float age=fract(seed.y+time*.697);
        vec3 d=(p-seed)*(1.-age)*smoothstep(33.81,34.41,time)*(1.-smoothstep(60.2,61.51,time));
        float r=.52+age*(1.9*seed.z+.5);
        p=d+vec3((group==56?1.:-1.)*r*(1.+seed.x*.31),-.52-age*5.31,age*seed.x*1.28+.18*sin(age*7.+c.w*6.28));
    }
    if(mat==44){
        float age=fract(time*.84+b.w);
        float rad=3.78-1.42*age;
        p=(p-vec3(a.w,b.w,c.w))*smoothstep(61.43,62.76,time)*(1.-smoothstep(64.39,65.62,time))
          +vec3(rad*cos(a.w),rad*sin(a.w),.15+age*(1.-age)*6.43);
    }
    if(mat==45){
        float age=(time-61.43-.87*b.w);
        vec3 d=p-vec3(a.w,b.w,c.w);
        float r=(1.03+3.1*c.w)*age;
        float angle=a.w*3.14159+.8*age;
        float h=age*(3.52+4.4*c.w)-3.5*age*age;
        p=d*smoothstep(.01,.18,h)+vec3(r*cos(angle),r*sin(angle),h);
    }
    if(mat==37){
        float events[9]=float[9](6.36,12.9,21.9,28.01,33.85,39.5,46.5,53.,61.65);
        float age=time-events[group-40]+.06;
        vec3 origin=vec3(a.w,b.w,c.w);
        p=(p-origin)*(1.4-1.39*age)+origin*(.18+age*(3.25-1.66*age));
        p.z+=age-1.75*age*age;
    }
    if(group==3){
        p.z+=.044*sin(uv.y*117.-time*6.4+uv.x*12.);
    }
    if(group==4){
        vec3 seeds=vec3(a.w,b.w,c.w);
        vec3 delta=p-seeds;
        float age=fract(time*(1.39+seeds.z*.31)+seeds.x);
        float side=sign(seeds.y);
        float spray=.91+.34*smoothstep(10.,11.,time);
        float size=smoothstep(3.72,4.35,time)*(1.-smoothstep(27.5,29.24,time))*(1.-.84*smoothstep(19.72,20.36,time)*(1.-smoothstep(24.,24.51,time)));
        p=delta*(.1+.44*sin(age*3.14159))*size+vec3(side*(.21+age*(.054+abs(seeds.y)*.88))*spray,-.44-age*(1.2+seeds.z*2.7),-.074+age*(1.-age)*seeds.z*2.*spray-.28*age);
        if(seeds.z<.39)p.z=-.106+.041*sin(age*12.);
    }
    if(mat==16){
        p.z+=.0;
        p.x+=sin(time*2.3+p.z)*.36;
        p.y+=.31*sin(time+p.x);
        p.z+=mod(c.w-time*.58,6.)-c.w;
    }
    if(mat==24){
        float bend=abs(p.x-a.w);
        if(gl_InstanceID==12)p.z+=3.63*smoothstep(15.,16.12,time)*(1.-smoothstep(17.,18.,time));
        p.z+=bend*sin(time*5.4+a.w+b.w)*.58;
        p.x+=time*1.13;
        p.y-=time*.56;
        p.z+=.45*sin(time*1.57+a.w);
    }
    if(mat==17){p.x+=3.8*(time-22.);p.z+=.23*sin(p.y+time*3.7);}
    if(mat==17){
        vec3 mid=vec3(a.w+3.8*(time-22.),b.w,c.w);
        vec3 d=mid-fish;
        float proximity=1.-smoothstep(.72,2.4,length(d));
        p.z+=proximity*1.35*(d.z>.04?1.:-1.);
    }
    if(mat==18){p.z+=-15.3+mod(c.w+time*1.6,5.25)-c.w;}
    if(group==7){
        p.z+=.28*abs(p.x)*sin(3.21*time+.61*abs(p.x))+.27*sin(p.y*2.+time*4.)*max(-p.y-1.,0.);
    }
    if(group==8){
        p.z+=sin((time-30.)*1.54+p.y*.28)*pow(max(0.,-p.y/12.),2.)*1.84;
        p.z+=max(0.,abs(p.x)-4.)*.39*sin((time-28.)*1.26+p.x*.15);
    }
    if(mat==23){p.x+=3.5*(time-31.);p.z+=sin(time*2.+p.y)*.6;}
    if(mat==7)p.xy+=vec2(.022,.012)*sin(p.x+time*2.7+p.y*2.+p.z*2.);
    pos=(model*vec4(p,1)).xyz;
    N=normalize(mat3(model)*n);
    gl_Position=vp*vec4(pos,1);
}
