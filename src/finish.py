"""Lossless picture join with a stereo AAC mix. Verify timing across all edit points."""
from pathlib import Path
from fractions import Fraction
import av,sys,wave,os
import numpy as np
out=Path(__file__).parent.parent/'out'
def assemble(parts,dst,first=0):
    temp=dst.with_suffix('.partial.mp4')
    count=len(parts)*180
    samplecount=800*count
    with wave.open(str(out/'Little Current.wav')) as w:
        assert w.getframerate()==48000 and w.getnchannels()==2
        w.setpos(800*first)
        samples=np.frombuffer(w.readframes(samplecount),'<i2').reshape(-1,2).T.astype('float32')/32768
    if first:
        envelope=np.sin(np.linspace(0,np.pi/2,12000))**2
        samples[:,:12000]*=envelope
        samples[:,-12000:]*=envelope[::-1]
    with av.open(str(parts[0])) as ref,av.open(str(temp),'w',options={'movflags':'+faststart'}) as container:
        dstv=container.add_stream_from_template(ref.streams.video[0])
        audio=container.add_stream("aac",rate=48000)
        audio.layout='stereo';audio.bit_rate=288000
        container.metadata.update(title='HIGH TIDE | Cinema Final',comment='Little Current | Original procedural score')
        n=offset=0
        for part in parts:
            with av.open(str(part)) as src:
                track=src.streams.video[0]
                assert track.frames in (180,5940) and track.average_rate==60
                if track.frames>180:
                    src.seek(int(Fraction(n+first,60)/track.time_base),stream=track)
                start=n
                for pkt in src.demux(track):
                    if pkt.dts is None:continue
                    assert pkt.pts==pkt.dts
                    assert pkt.pts*pkt.time_base==Fraction(n+first if track.frames>180 else n-start,60)
                    pkt.pts=pkt.dts=n
                    pkt.time_base=Fraction(1,60)
                    pkt.duration=1
                    pkt.stream=dstv
                    container.mux(pkt)
                    n+=1
                    while offset<n*800 and offset<samplecount:
                        buf=samples[:,offset:offset+1024].copy(order='C')
                        af=av.AudioFrame.from_ndarray(buf,format="fltp",layout="stereo")
                        af.sample_rate=48000
                        af.pts=offset;af.time_base=Fraction(1,48000)
                        for ap in audio.encode(af):container.mux(ap)
                        offset+=buf.shape[1]
                    if n-start==180:break
                assert n-start==180
        assert n==count and offset==samplecount
        for ap in audio.encode(None):container.mux(ap)
    with av.open(str(temp)) as film:
        v=film.streams.video[0];a=film.streams.audio[0]
        print(dst.name,v.width,v.height,v.frames,v.average_rate,v.time_base*v.duration,a.time_base*a.duration,flush=True)
        assert v.average_rate==60 and v.frames==count and v.duration*v.time_base==Fraction(count,60)
        assert abs(a.time_base*a.duration-Fraction(count,60))<.022
        j=0
        for packet in film.demux(v):
            if packet.dts is None:continue
            assert packet.pts*packet.time_base==Fraction(j,60)
            j+=1
        assert j==count
    os.replace(temp,dst)
if __name__=='__main__':
    folder=out/('master-'+sys.argv[1]+'-'+sys.argv[2])
    length=int(sys.argv[3]) if len(sys.argv)>3 else 33
    for kind,name in [('view','1080p60'),('part',sys.argv[1]+'x'+str(int(sys.argv[1])*9//16)+'-60')]:
        parts=[folder/f'{kind}-{j:02d}.mp4' for j in range(length)]
        dst=out/(('HIGH-TIDE-CINEMA-FINAL-' if length==33 else 'proof-')+name+'.mp4')
        assemble(parts,dst)
    if length==33:
        assemble([folder/f"view-{j:02d}.mp4" for j in range(4,8)],out/"HIGH-TIDE-CINEMA-FINAL-preview-1080p60.mp4",720)
