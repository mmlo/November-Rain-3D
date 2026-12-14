import numpy as np
from scipy.signal import find_peaks,correlate
x=np.fromfile('.analysis/nov.raw','f').reshape(-1,2);sr=12000
mono=x.mean(1);side=x[:,0]-x[:,1]
def fft(x,n,h,maxf):
 w=np.lib.stride_tricks.sliding_window_view(np.pad(x,n//2),n)[::h]
 out=np.empty((len(w),maxf),'f')
 for i in range(0,len(w),200):out[i:i+200]=np.abs(np.fft.rfft(w[i:i+200]*np.hanning(n)))[:,:maxf]*4/n
 return out
s=fft(mono,8192,600,1500);mid=fft(mono,4096,300,1100);sd=fft(side,4096,300,1100)
a=fft(mono,1024,120,512)
flux=np.maximum(np.diff(np.log(1+200*a),axis=0),0).sum(1)
bands=np.stack([np.linalg.norm(a[:,i:j],axis=1) for i,j in [(2,9),(9,26),(26,75),(75,260),(260,511)]],1)
np.savez('.analysis/nov.npz',s=s,mid=mid,sd=sd,flux=flux,bands=bands)
