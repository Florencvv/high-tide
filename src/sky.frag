in vec2 st;
out vec4 frag;
void main(){
    vec2 p=st*2.-1.;
    vec3 r=normalize(fwd*fl+right*p.x*aspect+up*p.y);
    frag=vec4(sky(r),1.);
}
