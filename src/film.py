"""Render independent 3-second takes. Only verified complete takes are reused."""
import sys, time, os, av
from pathlib import Path
from fractions import Fraction
import render as r
from PIL import Image
def frame(i,n):
    offsets=[(0.,0.)] if n==1 else [(-.253,-.212),(.253,.212)] if n==2 else [(-.37,.13),(.13,.37),(.37,-.13),(-.13,-.37)]
    for j,(x,y) in enumerate(offsets):
        t=(i+((j+.5)/len(offsets)-.5)*.39)/60
        result=r.render(max(0.,t),x,y,j+1,j+1==len(offsets))
    return result
def segment(number,width,samples,folder):
    target=folder/f'part-{number:02d}.mp4'
    if target.exists() and '--redo' not in sys.argv:
        with av.open(str(target)) as test:
            if test.streams.video[0].frames==180:return
    start=time.monotonic()
    tmp=target.with_suffix('.partial.mp4')
    with av.open(str(tmp),'w') as movie:
        v=movie.add_stream('h264_nvenc',rate=60)
        v.width=width;v.height=width*9//16
        v.pix_fmt='yuv420p'
        v.options={'preset':'p6','rc':'constqp','qp':'16','bf':'0','g':'60'}
        v.codec_context.color_primaries=1
        v.codec_context.color_trc=1
        v.codec_context.colorspace=1
        for k in range(180):
            i=number*180+k
            a=frame(i,samples)
            if k%30==0:
                Image.fromarray(a).resize((960,540),Image.Resampling.LANCZOS).save(folder/f'f{i:04d}.jpg',quality=95)
                print('frame',i,round(time.monotonic()-start,1),'seconds in take',flush=True)
            pic=av.VideoFrame.from_ndarray(a,format='rgb24').reformat(format='yuv420p',dst_colorspace='ITU709')
            pic.pts=k
            pic.time_base=Fraction(1,60)
            for packet in v.encode(pic):movie.mux(packet)
        for packet in v.encode():movie.mux(packet)
    with av.open(str(tmp)) as test:
        assert test.streams.video[0].frames==180
    os.replace(tmp,target)
    print('take',number,'saved',round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':
    width=int(sys.argv[1]); samples=int(sys.argv[2])
    folder=r.out/f'master-{width}-{samples}'
    folder.mkdir(parents=True,exist_ok=True)
    r.init(width,width*9//16)
    for num in ([int(a) for a in sys.argv[3:] if a!="--redo"] or range(33)):
        segment(num,width,samples,folder)
