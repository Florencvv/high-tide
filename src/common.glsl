uniform float time,aspect,fl,movie;
uniform int deep;
vec3 pelagic(vec3 r){
    float k=clamp(.42+r.z*.71,0.,1.);
    return mix(vec3(.014,.129,.357),vec3(.048,.782,.858),k)+vec3(.39,.66,.54)*pow(max(0.,dot(r,normalize(vec3(-.32,.68,.67)))),10.);
}
uniform mat4 vp,sunvp;
uniform vec3 eye,right,up,fwd,sun;
uniform sampler2D shadows,scene,depth;
uniform int group;
const vec3 light=vec3(1.,.925,.78);
const vec3 mist=vec3(.74,.915,1.);
float sat(float f){return clamp(f,0.,1.);}
float hash(vec2 p){vec3 a=fract(vec3(p.xyx)*vec3(.1031,.103,.0973));a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float noise(vec2 p){vec2 f=fract(p); f=f*f*(3.-2.*f);vec2 i=floor(p);return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);}
float fbm(vec2 p){return .5*noise(p)+.266*noise(p*2.08)+.15*noise(p*4.2)+.084*noise(p*8.6);}
vec3 sky(vec3 r){
    if(deep>0)return pelagic(r);
    float h=max(r.z,0.);
    vec3 s=mix(vec3(.82,.969,1.),vec3(.052,.51,.952),1.-exp(-h*4.));
    s=mix(s,vec3(.025,.25,.76),sat(h*.86));
    vec2 p=r.xy/(h+.021)*2.8+vec2(time*.03,2.);
    float a=fbm(p*.85+vec2(fbm(p*1.87)));
    s=mix(s,mix(vec3(.82,.92,1.),vec3(1.09,1.05,1.),smoothstep(.48,.71,a)),smoothstep(.515,.648,a)*smoothstep(.015,.16,h));
    float l=max(dot(sun,r),0.);
    return s+light*(.26*pow(l,8.)+.88*pow(l,130.)+4.*pow(l,3000.));
}
uniform sampler2D baked0,baked1,baked2,baked3,baked4,baked5,baked6;
uniform mat4 m0,m1,m2,m3,m4,m5,m6;
float ambientRay(sampler2D sp,mat4 m,vec3 p){
    vec3 q=(m*vec4(p,1.)).xyz*.5+.5;
    float d=(q.z-texture(sp,q.xy).x)*333.;
    return smoothstep(.06,.61,d)*(1.-.7*smoothstep(1.,11.,d));
}
float openSky(vec3 p){
    float n=ambientRay(baked1,m1,p)+ambientRay(baked2,m2,p)+ambientRay(baked3,m3,p)+ambientRay(baked4,m4,p)+ambientRay(baked5,m5,p)*1.6+ambientRay(baked6,m6,p);
    return 1.-.088*n;
}
float shadow(vec3 p){
    vec3 l=(m0*vec4(p,1.)).xyz*.5+.5;
    float farsh=0.;
    for(int j=-1;j<2;j++)for(int i=-1;i<2;i++)farsh+=step(l.z-.00036,texture(baked0,l.xy+vec2(i,j)/6144.).x)/9.;
    farsh=mix(farsh,1.,smoothstep(.467,.496,max(abs(l.x-.5),abs(l.y-.5))));
    if(deep>0)farsh=1.;
    vec3 q=(sunvp*vec4(p,1)).xyz*.5+.5;
    if(any(greaterThan(abs(q-.5),vec3(.499))))return farsh;
    vec2 size=textureSize(shadows,0);
    float v=0.;
    for(int j=-1;j<2;j++)for(int i=-1;i<2;i++)v+=step(q.z-.00027,texture(shadows,q.xy+vec2(i,j)/size).x);
    return mix(v/9.,farsh,smoothstep(.376,.489,max(abs(q.x-.5),abs(q.y-.5))));
}
float glow(vec2 p){
    p+=vec2(.11*sin(time*1.37+p.y*2.4),.15*cos(time*1.25+p.x*2.5));
    float a=sin(p.x*3.7+time)+sin(p.y*4.3-time*.91)+sin((p.x+p.y)*3.+time*.91)+.42*sin((p.x-p.y)*6.7+time*.65);
    return .78*exp(-abs(a)*5.5)+.22*exp(-abs(a)*1.4);
}
vec3 fog(vec3 col,vec3 p){
    float d=distance(eye,p);
    if(deep>0){
        vec3 dir=normalize(p-eye);
        float k=1.-exp(-max(0.,d-5.)*.037);
        col*=exp(-vec3(.021,.004,.002)*max(0.,d-6.));
        return mix(col,pelagic(dir),k);
    }
    float f=1.-exp(-max(0.,d-4.)*.0047);
    vec3 clear=mix(col,mist,f);
    float under=1.-smoothstep(-10.51,-9.62,eye.z);
    return mix(clear,mix(col,vec3(.008,.53,.73),1.-exp(-d*.092)),under);
}
