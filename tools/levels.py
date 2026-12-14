import numpy as np,sys,wave,av
from scipy import signal
def measure(a):
    sos=np.array([[1.53512485958697,-2.69169618940638,1.19839281085285,1,-1.69065929318241,.73248077421585],
                  [1,-2,1,1,-1.99004745483398,.99007225036621]])
    peak=20*np.log10(abs(signal.resample_poly(a,4,1,axis=1)).max())
    a=signal.sosfilt(sos,a,axis=1)
    energy=np.sum(a*a,axis=0)
    def val(s,e):
        return round(float(-.691+10*np.log10(energy[round(s*48000):round(e*48000)].mean())),1)
    print('dBTP',round(peak,2),'seconds',len(energy)/48000)
    print('peak 400ms',max((val(i/20,i/20+.4),i/20) for i in range(1972)))
    print('peak 3s',max((val(i/20,i/20+3),i/20) for i in range(1920)))
    for t in (17.08,26.4,51.08,52.25,54.13,63.85,69.5,76.5,83.,91.65):
        print(t,val(t-.345,t-.045),val(t,t+.3),val(t,t+1.))
if __name__=='__main__':
    if len(sys.argv)>1:
        with av.open(sys.argv[1]) as c:
            measure(np.concatenate([f.to_ndarray() for f in c.decode(audio=0)],axis=1))
    else:
        with wave.open("out/Little Current.wav") as w:
            measure(np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).T/32768)
