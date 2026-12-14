in vec2 st;
uniform float focus;
out vec4 frag;
// Convex lenses in three planes. Evaluate motion in film space so a
// change of world coordinates cannot move the foam between samples.
vec3 lenses(vec3 src,vec2 q,float phase,float force,float stepSize,float layer){
    vec2 p=q/stepSize+vec2(.8*layer,-phase*(1.9+.43*layer));
    vec2 tile=floor(p);
    float h=hash(tile+layer*7.);
    vec2 x=fract(p)-.5+vec2(.15*sin(phase*5.+h*30.),.21*cos(h*18.+phase));
    float size=.072+.244*h*h;
    float d=length(x)/size;
    if(d>=1.065)return src;
    vec2 n=x/size;
    float edge=1.-smoothstep(.96,1.055,d);
    float glint=exp(-92.*dot(n-vec2(-.38,.54),n-vec2(-.38,.54)));
    float rim=exp(-22.*abs(d-.87));
    float strip=pow(max(0.,dot(n,vec2(-.46,.86))),4.);
    vec3 col=mix(src,vec3(.02,.43,.82),.19+.166*n.y);
    col+=vec3(.76,.97,1.)*(glint*1.35+rim*(.36+1.65*strip)+.43*pow(max(0.,-n.y),5.));
    return mix(src,col,edge*force);
}
void main(){
    vec2 px=1./textureSize(scene,0);
    vec3 a=texture(scene,st).rgb;
    vec3 shine=vec3(0);
    for(int j=0;j<12;j++){
        float i=float(j);
        vec2 d=vec2(cos(2.4*i),sin(2.4*i))*(i+1.)*.00095;
        shine+=max(vec3(0),texture(scene,st+d).rgb-1.)*.034;
    }
    float z=.045/(1.-texture(depth,st).r*.99991);
    float ao=0.;
    for(int j=0;j<20;j++){
        float i=float(j);
        vec2 d=vec2(cos(2.4*i)*.5625,sin(2.4*i))*(i+1.)*.00155;
        float b=.045/(1.-texture(depth,st+d).r*.99991);
        float ff=(z-b)/z;
        ao+=smoothstep(.004,.012,ff)*(1.-smoothstep(.02,.144,ff));
    }
    float coc=clamp(abs(1.-focus/z)*.0015,0.,.0026);
    coc*=1.-.73*smoothstep(.6,3.,focus);
    vec3 b=vec3(0);
    for(int j=0;j<12;j++){
        float i=float(j);
        vec2 d=vec2(cos(2.4*i)*.5625,sin(2.4*i))*sqrt((i+.5)/12.);
        b+=texture(scene,st+coc*d).rgb;
    }
    a=mix(a,b/12.,.81);
    // With Esc open, the koi acts as a live mascot. Its mesh writes a zero
    // matte. Exclude it from both the blurred background and the gather taps.
    float pause=smoothstep(92.28,93.08,playback);
    if(pause>.001 && texture(scene,st).a>.5){
        vec3 sum=vec3(0);float w=0.;
        float radius=mix(.014,.028,1.-smoothstep(.29,.64,st.x));
        float spin=hash(floor(gl_FragCoord.xy)) * 6.2832;
        for(int j=0;j<64;j++){
            float i=float(j)+.5;
            float ca=spin+2.4*i;
            vec2 d=vec2(cos(ca)*.5625,sin(ca))*sqrt(i/64.);
            vec4 tap=texture(scene,st+d*radius*pause);
            float gain=step(.992,tap.a)*(1.-i*.0134);
            sum+=tap.rgb*gain;w+=gain;
        }
        vec3 milk=mix(vec3(.12,.75,.91),vec3(.69,1.,1.),st.y);
        a=mix(a,mix(w<1.?a:sum/w,milk,.18+.18*(1.-st.x)),pause);
        ao*=1.-pause;
        shine*=1.-pause;
    }
    a*=1.-ao*.017;
    a+=shine;
    float dive=exp(-pow(abs(time-20.40)*9.,2.))+exp(-pow(abs(time-24.13)*9.,2.));
    float bubbles=noise(st*vec2(36.,20.)+time*2.);
    if(deep==0)a=mix(a,vec3(.56,.94,1.),dive*(.082+.18*bubbles));
    if(deep>0){
        float l=clamp(z/32.,0.,1.);
        float x=st.x+(st.y-.5)*.24+sin(st.y*2.+time*.5)*.031;
        float shafts=pow(fbm(vec2(x*19.+time*.39,st.y*1.4+time*.11)),3.);
        a+=vec3(.28,.65,.59)*shafts*(.14+l)*(.37+st.y);
        a+=vec3(.05,.21,.23)*pow(max(0.,st.y),4.)*l;
    }
    float phase=playback-(playback<40.?26.4:(playback<53.1?52.25:54.13));
    if(abs(phase)<.695){
        vec2 q=(st-.5)*vec2(1.777,1.);
        bool breach=playback>53.1;
        float foam=1.-smoothstep(.034,.59,abs(phase));
        float d=length(q);
        if(playback>50.){
            float spin=(breach?.19:2.9*d+phase*2.7);
            q=mat2(cos(spin),sin(spin),-sin(spin),cos(spin))*q+vec2(.18,-.043);
        }
        vec2 n=vec2(d*4.-phase*4.,sin(atan(q.y,q.x)*9.+d*3.));
        float churn=fbm(q*6.+vec2(n.y*.087,-phase*3.));
        if(!breach){
            float w=1.-smoothstep(.022,.114+churn*.176,abs(phase));
            float arc=d+.28*(churn-.5)-phase*.86;
            float lit=smoothstep(.33,.56,churn)*.56+exp(-abs(arc-.37)*17.)*.46;
            vec3 c=mix(vec3(.021,.35,.68),vec3(.16,.96,1.13),smoothstep(.14,.79,d));
            c+=vec3(.91,.83,.68)*lit;
            a=mix(a,c,w);
        }
        a=lenses(a,q,phase,foam*.71,.084,1.);
        a=lenses(a,q,phase,foam,.229,2.);
        a=lenses(a,q,phase,foam*(breach?.54:.86),.46,3.);
    }
    float gate=min(abs(playback-69.51),min(abs(playback-76.51),abs(playback-83.01)));
    float punch=exp(-gate*17.);
    float gift=exp(-abs(playback-63.85)*4.3);
    vec2 radial=(st-.5)*vec2(1.778,1.);
    a+=vec3(1.,.79,.32)*(punch*(.108+.33*length(radial))+.159*gift);
    if(playback>62.6 && playback<65.4){
        float hw=playback-62.6;
        float arc=length(radial-vec2(.135,.065))-.84*hw;
        float cloud=fbm(st*vec2(13.,6.)+vec2(-hw,.1));
        a+=vec3(1.,.74,.26)*(.25+.75*cloud)*exp(-abs(arc+.11*(cloud-.5))*15.)*smoothstep(.08,.47,hw);
    }
    if(any(isnan(a))||any(isinf(a)))a=vec3(.11,.48,.54);
    a=mix(vec3(dot(a,vec3(.22,.7,.08))),a,1.12);
    a=(a-.45)*1.09+.45;
    a=min(a,.82)+.18*(1.-exp(-max(vec3(0),a-.82)*5.56));
    a*=1.025-.14*dot(st-.5,st-.5);
    a=navigation(interfaceLayer(flare(a,st),st),st);
    frag=vec4(a+.007*(hash(gl_FragCoord.xy)-.5),1.);
}
