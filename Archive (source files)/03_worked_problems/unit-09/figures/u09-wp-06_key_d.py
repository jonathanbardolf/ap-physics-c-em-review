import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
r=np.linspace(0.001,3,600)
V=np.where(r<=1,(5-2*r**3)/24,np.where(r<=2,(2-r)/(8*r),0.))
E=np.where(r<=1,r**2/4,np.where(r<=2,1/(4*r**2),0.))
fig,ax=plt.subplots(1,2,figsize=(9,3.4))
ax[0].plot(r,V,'C0',lw=2); ax[0].set_xlabel('r (units of R)'); ax[0].set_ylabel(r'V  (units of $\rho_0R^2/\varepsilon_0$)')
for rx,vy,t in [(0,5/24,r'$5/24$'),(1,1/8,r'$1/8$'),(2,0,'0')]:
    ax[0].plot(rx,vy,'ko'); ax[0].annotate(t,(rx,vy),textcoords='offset points',xytext=(6,6))
ax[0].axvline(1,ls=':',c='gray');ax[0].axvline(2,ls=':',c='gray');ax[0].set_title('V(r): zero slope at 0, V=0 for r>2R')
ax[1].plot(r,E,'C3',lw=2);ax[1].set_xlabel('r (units of R)');ax[1].set_ylabel(r'E  (units of $\rho_0R/\varepsilon_0$)');ax[1].set_title('E(r): 1/4 at R, drops to 1/16 at 2R, then 0')
ax[1].axvline(1,ls=':',c='gray');ax[1].axvline(2,ls=':',c='gray')
plt.tight_layout();plt.savefig('u09-wp-06_key_d.svg');plt.savefig('u09-wp-06_key_d.png',dpi=90)
