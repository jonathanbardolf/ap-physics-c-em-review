import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
mu0=4e-7*np.pi
def save(f,n): f.tight_layout(); f.savefig(n+".svg"); f.savefig(n+".png",dpi=100); plt.close(f)
# 07 E vs r (units R, dB/dt R/2 -> E0 = R dB/dt /2)
f,a=plt.subplots(figsize=(5,3.4)); r=np.linspace(0.001,3,400); E=np.where(r<1,r,1/r)
a.plot(r,E,lw=2); a.set_xlabel("r (in units of R)"); a.set_ylabel("E (units of R(dB/dt)/2)")
a.set_xticks([0,1,2,3]); a.set_xticklabels(["0","R","2R","3R"]); a.set_yticks([0,1]); a.set_yticklabels(["0","$\\frac{R}{2}\\frac{dB}{dt}$"])
a.axvline(1,ls=":",c="gray"); a.set_ylim(0,1.15); a.set_title("Induced E: linear inside, 1/r outside, continuous peak at r = R")
a.title.set_fontsize(8); save(f,"u13-wp-07_key_b")
# 08 I_L
f,a=plt.subplots(figsize=(5,3.2)); t=np.linspace(0,1,300); a.plot(t,np.cos(2*np.pi*t),lw=2)
a.axhline(0,c="k",lw=.8); a.set_xticks([.25,.5,.75,1]); a.set_xticklabels(["T/4","T/2","3T/4","T"])
a.set_yticks([-1,1]); a.set_yticklabels(["$-\\mathcal{E}/R$","$+\\mathcal{E}/R$"]); a.set_xlabel("t"); a.set_ylabel("$I_L$"); a.plot([0],[1],"ko"); save(f,"u13-wp-08_key_c")
# 09
x=np.linspace(-.5,4.5,1000)
def ov(a_,b_,c,d): return np.clip(np.minimum(b_,d)-np.maximum(a_,c),0,None)
Phi=ov(x-1,x,0,2)-ov(x-1,x,2,3)
f,a=plt.subplots(figsize=(6,3.2)); a.plot(x,Phi,lw=2); a.axhline(0,c="k",lw=.8)
a.set_xticks([0,1,2,3,4]); a.set_xticklabels(["0","s","2s","3s","4s"]); a.set_yticks([-1,1]); a.set_yticklabels(["$-Bs^2$","$+Bs^2$"])
a.set_xlabel("$x_f$"); a.set_ylabel("$\\Phi_B$ (into page +)"); save(f,"u13-wp-09_key_a")
F=np.select([(x>0)&(x<1),(x>2)&(x<3),(x>3)&(x<4)],[1,4,1],0.0)
F=F/ (1.0)  # slope in Bs units; F = (B^2 s^2 v/R)*slope^2 -> 1,0,4,1
f,a=plt.subplots(figsize=(6,3.2)); a.plot(x,F,lw=2,drawstyle="default"); a.set_ylim(-.2,4.6)
a.set_xticks([0,1,2,3,4]); a.set_xticklabels(["0","s","2s","3s","4s"]); a.set_yticks([0,1,4]); a.set_yticklabels(["0","$B^2s^2v/R$","$4B^2s^2v/R$"])
a.set_xlabel("$x_f$"); a.set_ylabel("applied force magnitude"); save(f,"u13-wp-09_key_d")
# 10
d=np.array([25,50,75,100,125,150.]);e=np.array([2.66,5.08,7.85,10.19,13.02,15.31]); s,i=np.polyfit(d,e,1)
f,a=plt.subplots(figsize=(5,3.6)); a.plot(d,e,"ko"); xx=np.array([0,160]); a.plot(xx,s*xx+i,"b-")
a.set_xlim(0,160); a.set_ylim(0,18); a.grid(alpha=.3); a.set_xlabel("dI/dt (A/s)"); a.set_ylabel("|emf| (mV)")
a.set_title(f"best fit slope = {s:.3f} mV per (A/s)",fontsize=9); save(f,"u13-wp-10_key_c")
