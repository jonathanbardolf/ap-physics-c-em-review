import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
# wp-06 E_r in units kq/R^2, r in R
fig,ax=plt.subplots(figsize=(6,3.6))
def seg(r0,r1,f):
    r=np.linspace(r0,r1,100); ax.plot(r,f(r),'C0')
seg(0.15,1,lambda r:1/r**2); seg(1,2,lambda r:-2/r**2); seg(2,3,lambda r:0*r); seg(3,4,lambda r:3/r**2)
ax.set_ylim(-3,4); ax.axhline(0,color='k',lw=.6)
for x in (1,2,3): ax.axvline(x,color='gray',ls=':')
ax.set_xlabel('r (units of R)'); ax.set_ylabel(r'$E_r$ (units of $kq/R^2$)')
ax.set_title('u10-wp-06 key: E_r vs r, Case 2 (S closed)',fontsize=9)
ax.annotate('+1 at R$^-$',(1,1),(0.3,2.3),fontsize=8); ax.annotate('-2 at R$^+$',(1,-2),(1.1,-2.8),fontsize=8)
ax.annotate('-1/2 at 2R',(2,-.5),(1.5,-1.5),fontsize=8); ax.annotate('1/3 at 3R$^+$',(3,.33),(3.2,1.2),fontsize=8)
fig.tight_layout(); fig.savefig('figures/u10-wp-06_key_d.svg'); fig.savefig('figures/u10-wp-06_key_d.png',dpi=110)
# wp-08
fig,ax=plt.subplots(figsize=(5,3.6)); x=np.linspace(1,3,100)
ax.plot(x,1/x,label='Trial 1 (S closed): $U=U_0d_0/x$'); ax.plot(x,x,label='Trial 2 (S open): $U=U_0x/d_0$')
ax.plot([1],[1],'ko'); ax.set_xlim(0,3.3); ax.set_ylim(0,3.3)
ax.set_xticks([1,2,3]); ax.set_xticklabels(['$d_0$','$2d_0$','$3d_0$']); ax.set_yticks([1,2,3]); ax.set_yticklabels(['$U_0$','$2U_0$','$3U_0$'])
ax.set_xlabel('x'); ax.set_ylabel('U'); ax.legend(fontsize=7,loc='upper left')
ax.annotate('$U_0/3$',(3,1/3),(2.5,.6)); ax.annotate('$3U_0$',(3,3),(2.4,3.1))
fig.tight_layout(); fig.savefig('figures/u10-wp-08_key_C.svg'); fig.savefig('figures/u10-wp-08_key_C.png',dpi=110)
# wp-10
d=np.array([1,1.5,2,3,4]); C=np.array([386,265,209,147,119]); xi=1000/d
s,i=np.polyfit(xi,C,1)
fig,ax=plt.subplots(figsize=(5,3.6)); ax.plot(xi,C,'ko'); xx=np.linspace(0,1100,50); ax.plot(xx,s*xx+i,'C0')
ax.set_xlabel(r'$1/d$ (m$^{-1}$)'); ax.set_ylabel('C (pF)'); ax.set_xlim(0,1100); ax.set_ylim(0,430)
ax.annotate(f'slope = {s:.3f} pF$\\cdot$m\nintercept = {i:.0f} pF',(500,60),fontsize=8); ax.grid(alpha=.3)
fig.tight_layout(); fig.savefig('figures/u10-wp-10_key_C.svg'); fig.savefig('figures/u10-wp-10_key_C.png',dpi=110)
