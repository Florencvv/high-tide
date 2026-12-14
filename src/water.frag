in vec3 pos,N,L,base;
in vec2 uv;
flat in int mat;
out vec4 frag;
uniform vec3 fish;
uniform sampler2D mirrored;
float dist(float z){return .045/(1.-z*.99991);}
void main(){
    vec3 v=normalize(eye-pos);
    vec2 p=pos.xy;
    float t=time;
    float r=length(fish.xy-p);
    float k=exp(-r*1.72-abs(pos.z-fish.z)*1.6);
    if(mat==13||mat==14){
        float sec=mat==13?10.64+9.80*uv.y:23.79+4.97*uv.y;
        float dt=time-sec;
        if(dt<-.052||dt>8.)discard;
        float fade= smoothstep(-.05,.34,dt)*(1.-smoothstep(6.3,8.,dt));
        fade*=mat==13?(1.-smoothstep(19.91,20.37,time)):smoothstep(23.86,24.09,time);
        if(mat==14) fade*=1.-smoothstep(28.38,29.28,time);
        if(fade<.003)discard;
        float x=abs(2.*uv.x-1.);
        vec2 st=gl_FragCoord.xy/textureSize(scene,0);
        vec2 flow=vec2(uv.x*15.,uv.y*65.-time*4.);
        float foam=fbm(flow*vec2(2.4,.58));
        float wave=sin(uv.x*26.+3.*sin(uv.y*19.-t)+time+foam*2.);
        vec3 under=texture(scene,st+vec2(wave,foam-.5)*.014).rgb;
        float edge=smoothstep(.72,.99,x+foam*.16);
        vec3 water=mix(vec3(.012,.63,.94),vec3(.13,1.,.93),foam+.18*wave);
        vec3 c=mix(under,water,.4+.26*foam);
        c+=.19*pow(max(0.,wave),5.)*foam;
        c+=.27*glow(flow*.46);
        c=mix(c,vec3(1.,1.,.95),edge*(.32+.67*foam));
        c+=.32*smoothstep(.84,.91,x+.06*wave+.12*(foam-.5));
        c=mix(texture(scene,st).rgb,c,fade);
        frag=vec4(c,1.);
        return;
    }
    if(mat==22){
        vec2 coord=p*.18+time*.12;
        float g=fbm(coord*.72);
        vec3 ocean=mix(vec3(.012,.19,.63),vec3(.14,.93,.97),g);
        ocean+=.27*glow(coord*.71)+.18*smoothstep(.61,.76,g);
        float shafts=fbm(vec2(19.*v.x+2.7*v.z+t*.2,1.1*v.z));
        ocean+=vec3(.56,.88,1.)*pow(shafts,4.)*2.;
        ocean+=.38*pow(max(dot(-v,sun),0.),6.);
        float m=smoothstep(24.,30.,time)*(1.-smoothstep(36.8,41.45,time))*smoothstep(.012,.42,-v.z);
        vec3 roof=mix(sky(-v),ocean,m);
        if(t>28.55 && t<35.96){
            float show=smoothstep(28.55,29.89,t)*(1.-smoothstep(32.,33.87,t));
            vec3 beam=normalize(vec3(-.25,.78,.62));
            float arc=length(-v-beam);
            float aureole=.39*exp(-arc*5.)+.58*exp(-arc*14.)+2.42*(1.-smoothstep(.064,.074,arc));
            roof=roof*(1.-show*.37)+vec3(1.,.84,.49)*aureole*show;
            float radius=distance(pos.xy,vec2(19.,139.))+.84*fbm(p*.37);
            float u=t-32.59;
            float wave=exp(-abs(radius-u*31.)*.21)+.4*exp(-abs(radius-u*31.+4.)*.52);
            float gift=smoothstep(0.,.39,u)*(1.-smoothstep(1.37,3.32,u));
            roof+=gift*(vec3(.31,.18,.016)+wave*vec3(1.27,.64,.19)*(.52+g));
        }
        frag=vec4(roof,1.);
        return;
    }
    vec2 w=vec2(0.);
    for(int j=0;j<5;j++){
        float i=float(j);
        vec2 d=vec2(cos(i*2.7+.3),sin(i*2.7+.3));
        float a=dot(d,p)*(3.+i*i*1.7)+t*(1.4+i*.83);
        w+=d*cos(a)*(.036-i*.0052);
    }
    w+=(noise(p*8.+t*.73)-.5)*.032;
    w+=normalize(p-fish.xy)*k*.23*sin(r*23.-t*12.);
    vec3 n=normalize(vec3(w,1.));
    if(v.z<0.)n=-n;
    vec2 st=gl_FragCoord.xy/textureSize(scene,0);
    float D=dist(gl_FragCoord.z);
    float Z=dist(texture(depth,st).r);
    vec2 uv2=st+w*.106*sat((Z-D)*2.);
    if(dist(texture(depth,uv2).r)<D)uv2=st;
    vec3 under=texture(scene,uv2).rgb;
    float thick=max(0.,dist(texture(depth,uv2).r)-D);
    vec3 deep=mix(vec3(.006,.70,.78),vec3(.008,.375,.72),smoothstep(3.,20.,thick));
    float shadowing=shadow(pos);
    if(v.z<0.){
        float f=smoothstep(.02,.62,abs(pos.z-eye.z));
        frag=vec4(mix(under,vec3(.024,.70,.9),.25*f)+.102*glow(p)*f,1.);
        return;
    }
    vec3 col=mix(under*vec3(.69,1.,1.),deep*mix(.81,1.,shadowing),1.-exp(-thick*.384));
    vec3 ray=reflect(-v,n);
    float fres=.055+.68*pow(1.-abs(dot(n,v)),3.3);
    vec3 ref=sky(ray);
    vec3 mirroredColor=texture(mirrored,st+w*vec2(.087,.22)).rgb;
    float onset=pos.z< -5.?smoothstep(10.73,11.38,time):1.-smoothstep(10.26,10.72,time);
    if(time>42.)onset=pos.z< -5.?1.-smoothstep(52.22,52.8,time):smoothstep(52.8,53.42,time);
    if(distance(mirroredColor,vec3(.2,.8,1.))>.008)ref=mix(ref,mirroredColor,onset);
    fres=.084+fres*.92;
    float glint=pow(max(0.,dot(ray,normalize(vec3(.27,.58,.7)))),44.);
    col+=vec3(1.,.96,.82)*glint*pow(noise(p*14.+time*.91),6.)*3.1*shadowing;
    col=mix(col,ref,fres);
    float h=max(0.,dot(ray,sun));
    col+=light*shadowing*(pow(h,220.)*.65+pow(h,1700.)*4.);
    float foam=(1.-smoothstep(.0,.21,thick))*(.31+.52*noise(p*30.+t))+k*.33*noise(p*50.-t);
    col=mix(col,vec3(1.,1.04,1.03),foam);
    vec3 finalColor=fog(col,pos);
    if(pos.z< -5.)finalColor=mix(under,finalColor,smoothstep(.02,.43,abs(pos.z-eye.z)));
    frag=vec4(finalColor,texture(scene,uv2).a);
}
