"""Small, local Windows desktop OpenGL binding. No runtime package downloads."""
import ctypes as c
from ctypes import wintypes as w
import numpy as np
U,I,F,P,S=c.c_uint,c.c_int,c.c_float,c.c_void_p,c.c_char_p
def bind(lib,name,result,*args):
    f=getattr(lib,name)
    f.argtypes=args
    f.restype=result
    return f
g,d,u=c.windll.opengl32,c.windll.gdi32,c.windll.user32
win=bind(u,'CreateWindowExW',P,U,w.LPCWSTR,w.LPCWSTR,U,I,I,I,I,P,P,P,P)(0,'STATIC','High Tide offscreen',0x80000000,0,0,8,8,None,None,None,None)
assert win
dc=bind(u,'GetDC',P,P)(win)
class PFD(c.Structure):
    _fields_=[('size',c.c_ushort),('ver',c.c_ushort),('flags',U),('fmt',c.c_ubyte),('color',c.c_ubyte),('rest',c.c_ubyte*30)]
pf=PFD(40,1,36,0,32)
ix=bind(d,'ChoosePixelFormat',I,P,P)(dc,c.byref(pf))
assert ix and bind(d,'SetPixelFormat',I,P,I,P)(dc,ix,c.byref(pf))
ctx=bind(g,'wglCreateContext',P,P)(dc)
assert ctx and bind(g,'wglMakeCurrent',I,P,P)(dc,ctx)
proc=bind(g,'wglGetProcAddress',P,S)
print(bind(g,'glGetString',S,U)(7937),bind(g,'glGetString',S,U)(7938),flush=True)
def func(name,result,*args):
    key="gl"+name
    if hasattr(g,key): f=bind(g,key,result,*args)
    else:
        p=proc(key.encode())
        if not p: raise Exception(key+" unavailable")
        f=c.WINFUNCTYPE(result,*args)(p)
    globals()[name]=f
func("GenVertexArrays",None,I,P)
for name,args in dict(BindVertexArray=[U],GenBuffers=[I,P],BindBuffer=[U,U],BufferData=[U,c.c_ssize_t,P,U],EnableVertexAttribArray=[U],VertexAttribPointer=[U,I,U,I,I,P],VertexAttribDivisor=[U,U],DrawElementsInstanced=[U,I,U,P,I],UseProgram=[U],ShaderSource=[U,I,P,P],CompileShader=[U],GetShaderiv=[U,U,P],GetShaderInfoLog=[U,I,P,P],AttachShader=[U,U],LinkProgram=[U],GetProgramiv=[U,U,P],GetProgramInfoLog=[U,I,P,P],Uniform1f=[I,F],Uniform1i=[I,I],Uniform3f=[I,F,F,F],UniformMatrix4fv=[I,I,I,P],ActiveTexture=[U],GenTextures=[I,P],BindTexture=[U,U],TexImage2D=[U,I,I,I,I,I,U,U,P],TexParameteri=[U,U,I],GenFramebuffers=[I,P],BindFramebuffer=[U,U],FramebufferTexture2D=[U,U,U,U,I],ClearColor=[F]*4,Clear=[U],Enable=[U],Disable=[U],Viewport=[I]*4,ReadPixels=[I,I,I,I,U,U,P],DrawBuffer=[U],ReadBuffer=[U],DrawArrays=[U,I,I],BlendFunc=[U,U],DepthMask=[I],BlitFramebuffer=[I]*8+[U,U],Finish=[]).items():func(name,None,*args)
func("CreateShader",U,U)
func("CreateProgram",U)
func("GetUniformLocation",I,U,S)
func("GetError",U)
func("CheckFramebufferStatus",U,U)
def gen(f):
    i=U()
    f(1,c.byref(i))
    return i.value
class Program:
    def __init__(self,v,f):
        self.p=p=CreateProgram()
        ok=I()
        log=c.create_string_buffer(4096)
        for t,src in [(35633,v),(35632,f)]:
            s=CreateShader(t)
            ShaderSource(s,1,c.byref(S(('#version 450 core\n'+src).encode())),None)
            CompileShader(s)
            GetShaderiv(s,35713,c.byref(ok))
            if not ok.value:
                GetShaderInfoLog(s,len(log),None,log)
                raise Exception(log.value.decode())
            AttachShader(p,s)
        LinkProgram(p)
        GetProgramiv(p,35714,c.byref(ok))
        if not ok.value:
            GetProgramInfoLog(p,len(log),None,log)
            raise Exception(log.value.decode())
    def use(self,**kw):
        UseProgram(self.p)
        for key,x in kw.items():
            i=GetUniformLocation(self.p,key.encode())
            if i<0:continue
            if isinstance(x,int):Uniform1i(i,x)
            elif np.isscalar(x):Uniform1f(i,float(x))
            elif len(x)==3:Uniform3f(i,*x)
            else: UniformMatrix4fv(i,1,1,np.ascontiguousarray(x,'f').ctypes.data_as(P))
class Target:
    def __init__(self,W,H,unit,depthOnly=False):
        self.w,self.h=W,H
        self.id=gen(GenFramebuffers)
        self.use()
        for k in ([1] if depthOnly else [0,1]):
            ActiveTexture(33984+unit+k)
            tex=gen(GenTextures)
            BindTexture(3553,tex)
            TexImage2D(3553,0,33190 if k else 34842,W,H,0,6402 if k else 6408,5126,None)
            for a in (10240,10241):TexParameteri(3553,a,9728 if k else 9729)
            for a in (10242,10243):TexParameteri(3553,a,33071)
            FramebufferTexture2D(36160,36096 if k else 36064,3553,tex,0)
        if depthOnly:DrawBuffer(0);ReadBuffer(0)
        assert CheckFramebufferStatus(36160)==36053
    def use(self):
        BindFramebuffer(36160,self.id)
        Viewport(0,0,self.w,self.h)
    def copy(self,other):
        self.use()
        BindFramebuffer(36008,other.id)
        BlitFramebuffer(0,0,self.w,self.h,0,0,self.w,self.h,16640,9728)
        self.use()
    def pixels(self):
        a=np.empty((self.h,self.w,4),np.uint8)
        ReadPixels(0,0,self.w,self.h,6408,5121,a.ctypes.data)
        return a[::-1,:,:3].copy()
class Mesh:
    def __init__(self,v,idx,instances):
        self.vao=gen(GenVertexArrays)
        BindVertexArray(self.vao)
        self.n=len(instances)
        self.count=np.size(idx)
        for a,start,lens in [(v,0,[3,3,2]),(idx,-1,[]),(instances,3,[4,4,4,4])]:
            target=34962 if lens else 34963
            b=gen(GenBuffers)
            BindBuffer(target,b)
            a=np.ascontiguousarray(a,'f' if lens else 'uint32')
            BufferData(target,a.nbytes,a.ctypes.data,35044)
            for j,size in enumerate(lens):
                loc=start+j
                EnableVertexAttribArray(loc)
                VertexAttribPointer(loc,size,5126,0,4*sum(lens),4*sum(lens[:j]))
                if start: VertexAttribDivisor(loc,1)
    def draw(self):
        BindVertexArray(self.vao)
        DrawElementsInstanced(4,self.count,5125,None,self.n)
