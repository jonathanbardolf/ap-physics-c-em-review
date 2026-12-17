import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
r=np.linspace(1e-6,4,4001)  # units of R
V=np.where(r<1,1/3,np.where(r<2,1/r-2/3,np.where(r<3,1/3-1/r,0.0)))   # kQ/R
E=np.where(r<1,0,np.where(r<2,1/r**2,np.where(r<3,-1/r**2,0.0)))      # kQ/R^2
fig,ax=plt.subplots(1,2,figsize=(10,3.8))
def seg(a,f,lo,hi):
    m=(r>lo)&(r<hi); a.plot(r[m],f[m],'C0',lw=2)
for lo,hi in [(0,1),(1,2),(2,3),(3,4)]: seg(ax[0],V,lo,hi)
ax[0].set_ylabel(r"$V$  (units of $kQ/R$)"); ax[0].set_title("V(r): continuous")
for x,y,t in [(1,1/3,r"$kQ/3R$"),(2,-1/6,r"$-kQ/6R$"),(3,0,"0")]:
    ax[0].plot(x,y,'ko'); ax[0].annotate(t,(x,y),textcoords='offset points',xytext=(6,6))
ax[0].plot(1.5,0,'rs'); ax[0].annotate(r"$V=0$ at $1.5R$",(1.5,0),textcoords='offset points',xytext=(-20,12),color='r')
for lo,hi in [(0,1),(1,2),(2,3),(3,4)]: seg(ax[1],E,lo,hi)
ax[1].set_ylabel(r"$E_r$  (units of $kQ/R^2$)"); ax[1].set_title("E_r(r): jumps at each shell")
for x,y,t in [(1,1,r"$kQ/R^2$ (just outside)"),(2,.25,r"$kQ/4R^2$"),(2,-.25,r"$-kQ/4R^2$"),(3,-1/9,r"$-kQ/9R^2$")]:
    ax[1].plot(x,y,'ko',mfc='k' if True else 'w'); ax[1].annotate(t,(x,y),textcoords='offset points',xytext=(6,4),fontsize=8)
for a in ax:
    a.axhline(0,color='k',lw=.6)
    for x in (1,2,3): a.axvline(x,color='gray',ls=':',lw=.8)
    a.set_xlabel("r  (units of R)"); a.set_xticks([0,1,2,3,4]); a.set_xticklabels(["0","R","2R","3R","4R"]); a.grid(alpha=.2)
plt.tight_layout(); plt.savefig("u09-wp-04_key_c.svg"); plt.savefig("u09-wp-04_key_c.png",dpi=90)
