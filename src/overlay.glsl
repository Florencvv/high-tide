uniform int goal,action,collected;
uniform float keyAlpha,held,pulse,boost,hudAlpha;
float disk(float x,float r){return 1.-smoothstep(r-.78,r+.78,x);}
vec3 flare(vec3 a,vec2 st){
    vec2 q=st-.5;
    float theta=atan(q.y,q.x);
    float rad=length(q);
    float edge=smoothstep(.285,.68,rad);
    float rays=pow(noise(vec2(theta*209.,floor(rad*2.7-time*3.1))),10.);
    return a+vec3(.29,.76,1.)*edge*boost*(.084+rays*.61)
            +vec3(1.,.68,.22)*pulse*(.051+.13*edge);
}
