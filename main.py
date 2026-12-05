import os,json,math
def f(t,v):
 t,v=zip(*filter(lambda y:y[1]>-.8,zip(t,map(math.log10,v))))
 if 15>t[-1]-t[0] or 15>len(t):return'insufficient_data',None
 j=y=max(range(len(t)),key=lambda y:abs(sum(v)*y-sum(v[:y])*len(t)))
 s=sorted(v[:y])[y>>1]
 while y and v[y-1]-s>.01:y-=1
 if v[-1]-s<.12 and s+.2<max(map(min,v[1:],v)):return'spike_recovery',t[y]
 if v[-1]-s>.07:return'sustained_rise'if v[-1]-v[j]>.2 else'step_stable',t[y]
 return'no_change',None
for a in os.listdir(os.environ.get("MAKEFUN_INPUT_DIR","/input")):
 t,v=f(*json.load(open(os.environ.get("MAKEFUN_INPUT_DIR","/input")+"/"+a)).values())
 json.dump(dict(label=t,onset_time=v),open(os.environ.get("MAKEFUN_OUTPUT_DIR","/output")+"/"+a[:-2]+'out',"w"))