"""Transcode a 1080p viewing copy while decoding every master frame."""
import av
import json
from fractions import Fraction
from pathlib import Path
import numpy as np
from PIL import Image
import sys
import time
from av.video.reformatter import Interpolation
out=Path(__file__).parent.parent/'out'
def inspect(folder,n):
    proxy=folder/f'view-{n:02d}.mp4'
    report=folder/f'take-{n:02d}.json'
    if report.exists() and proxy.exists() and min(report.stat().st_mtime,proxy.stat().st_mtime)>(folder/f'part-{n:02d}.mp4').stat().st_mtime:return
    stats=[]
    src=folder/f'part-{n:02d}.mp4'
    with av.open(str(src)) as film, av.open(str(proxy.with_suffix('.partial.mp4')),'w') as view:
        vs=film.streams.video[0]
        assert vs.frames==180 and vs.average_rate==60
        vs.thread_type='AUTO'
        v=view.add_stream('h264_nvenc',rate=60)
        v.width=1920;v.height=1080;v.pix_fmt='yuv420p'
        v.codec_context.color_primaries=1
        v.codec_context.color_trc=1
        v.codec_context.colorspace=1
        v.options={'preset':'p6','rc':'vbr','cq':'18','b':'16M','maxrate':'26M','bf':'0','g':'60'}
        for i,pic in enumerate(film.decode(vs)):
            num=n*180+i
            assert pic.pts*pic.time_base==Fraction(i,60)
            small=pic.reformat(width=1920,height=1080,format="yuv420p",interpolation=Interpolation.LANCZOS)
            if num in [127,528,695,983,1044,1124,1360,1770,1860,1968,2280,2448,2574,2754,2910,3000,3180,3473,3753,4104,4272,4542,4788,5166,5535,5876]:
                img=pic.to_image()
                img.save(folder/f'gallery-{num:04d}.jpg',quality=96,subsampling=0)
            gray=small.reformat(width=160,height=90,format="gray").to_ndarray().astype(float)
            assert gray.mean()>9. and gray.std()>3.
            stats.append([num,round(float(gray.mean()),2),round(float(gray.std()),2),None if i==0 else round(float(abs(gray-previous).mean()),3)])
            previous=gray
            small.pts=i
            small.time_base=Fraction(1,60)
            for packet in v.encode(small):view.mux(packet)
        for packet in v.encode():view.mux(packet)
        assert len(stats)==180
    proxy.with_suffix('.partial.mp4').replace(proxy)
    report.write_text(json.dumps(stats))
    print('Validated take',n,'/ max luma change',max(s[3] for s in stats[1:]),flush=True)
if __name__=='__main__':
    folder=out/('master-'+sys.argv[1]+'-'+sys.argv[2])
    for n in ([int(a) for a in sys.argv[3:] if a!="--follow"] or range(33)):
        src=folder/f'part-{n:02d}.mp4'
        if '--follow' in sys.argv:
            end=time.monotonic()+360
            while not src.exists() and time.monotonic()<end:time.sleep(2.)
        inspect(folder,n)
