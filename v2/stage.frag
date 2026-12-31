#version 330
in vec3 N,P;in vec2 U;out vec4 color;
uniform vec3 eye;uniform float warm,phase,spec,mask;uniform int mode;uniform vec4 tint;uniform sampler2D img;
float grain(vec2 v){vec3 p=fract(vec3(v.xyx)*.1031);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z)-.5;}
void main(){
vec3 base=tint.rgb;float a=tint.a;
vec2 q=2.*U-1.;float r=dot(q,q);
if(mode==5){
 vec2 k=q+vec2(.22*sin(.5*phase),.17);
 float light=exp(-1.9*dot(k,k));
 float wash=exp(-8.*pow(abs(q.x+.65*q.y+.6+.15*sin(.33*phase)),2.));
 vec3 cool=vec3(.012,.043,.089)+vec3(.065,.217,.265)*light+wash*vec3(.022,.058,.068);
 vec3 sand=vec3(.66,.48,.355)+vec3(.355,.447,.454)*light+wash*vec3(.065,.055,.035);
 float horizon=smoothstep(.18,.94,q.y);
 base=mix(cool,sand,warm)+horizon*mix(vec3(.042,.072,.084),vec3(.133,.118,.116),warm);
 base+=exp(-7.*abs(q.y-.69))*vec3(.07,.058,.045)*(1.-.55*abs(q.x));
 base+=grain(gl_FragCoord.xy)*.023;
}else if(mode==1){
 vec4 t=texture(img,gl_FrontFacing?U:vec2(1.-U.x,U.y));if(!gl_FrontFacing)t.rgb=mix(t.rgb,vec3(.93,.9,.84),.87);a*=t.a*smoothstep(-.015,0.,U.x-1.+mask);if(a<.006)discard;base*=t.rgb;
}else if(mode==2||mode==3){a*=exp(-r*(mode==2?4.3:3.6));}
else{
 vec3 n=normalize(N),v=normalize(eye-P),R=reflect(-v,n);
 float edge=pow(1.-abs(dot(n,v)),3.);
 float l=max(0.,dot(n,normalize(vec3(-.45,.75,.65))));
 float sun=max(0.,dot(n,normalize(vec3(.87,.32,-.38))));
 float strip=pow(max(0.,1.-abs(R.x+.42*R.y+.36)),9.)+pow(max(0.,1.-abs(R.y-.64)),16.);
 if(mode==4){a*=.58+1.6*strip+edge*3.;base+=.25*strip;}
 else{
 base*=.48+.54*l+.1*n.y;
 base+=vec3(1.,.56,.26)*sun*(.34+spec*.35)+vec3(.56,.84,1.)*(.32*edge+spec*strip*.84);
 base+=spec*vec3(1.,.64,.28)*pow(max(0.,1.-abs(R.x-.7)),7.);
 base+=grain(gl_FragCoord.xy)*.018;
 }
}
color=vec4(base,a);
}
