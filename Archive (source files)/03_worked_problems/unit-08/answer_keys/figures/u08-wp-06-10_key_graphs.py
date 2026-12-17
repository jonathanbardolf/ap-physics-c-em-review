import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os
d=os.path.dirname(os.path.abspath(__file__))
def fin(fig,n):
    fig.savefig(f'{d}/{n}.svg',bbox_inches='tight'); fig.savefig(f'{d}/{n}.png',dpi=90,bbox_inches='tight'); plt.close(fig)
def ax_(w=6.5,h=3.8):
    f,a=plt.subplots(figsize=(w,h)); a.spines[['top','right']].set_visible(False); return f,a
# wp-06 f   (units rho0 R/eps0, R=1)
f,a=ax_(); r=np.linspace(0,3,600)
Enu=np.where(r<1,r/3-r**2/4,1/(12*r**2)); Eu=np.where(r<1,r/12,1/(12*r**2))
a.plot(r,Enu,'C3',lw=2,label='nonuniform  $\\rho_0(1-r/R)$'); a.plot(r,Eu,'C0--',lw=2,label='uniform, same $Q$')
a.plot([2/3],[1/9],'ko'); a.annotate('max $\\rho_0R/(9\\epsilon_0)$ at $r=2R/3$',(2/3,1/9),(1.1,0.105),arrowprops=dict(arrowstyle='->'))
a.set_xticks([0,2/3,1,2,3]); a.set_xticklabels(['0','2R/3','R','2R','3R'])
a.set_yticks([0,1/12,1/9]); a.set_yticklabels(['0','$\\rho_0R/12\\epsilon_0$','$\\rho_0R/9\\epsilon_0$'])
a.axvline(1,color='gray',ls=':'); a.set_xlabel('r'); a.set_ylabel('E (N/C)'); a.legend(loc='center right'); fin(f,'u08-wp-06_key_f')
# wp-07 f   (units C/eps0, a=1)
f,a=ax_(); r=np.linspace(0.001,4,800)
E=np.where(r<1,1,np.where(r<2,1/r,np.where(r<3,(9-r**2)/(5*r),0)))
a.plot(r,E,'C3',lw=2); a.set_xticks([0,1,2,3,4]); a.set_xticklabels(['0','a','b = 2a','c = 3a','4a'])
a.set_yticks([0,.5,1]); a.set_yticklabels(['0','$C/2\\epsilon_0$','$C/\\epsilon_0$'])
for x in (1,2,3): a.axvline(x,color='gray',ls=':')
a.plot([1,2],[1,.5],'ko'); a.set_xlabel('r'); a.set_ylabel('E (N/C)'); fin(f,'u08-wp-07_key_f')
# wp-08 A(iii)
f,a=ax_(); x=np.linspace(-2,2,800); E=np.where(abs(x)<1,x**3,np.sign(x))
a.plot(x,E,'C3',lw=2); a.spines['bottom'].set_position('zero'); a.spines['left'].set_position('zero')
a.set_xticks([-2,-1,1,2]); a.set_xticklabels(['-2d','-d','d','2d']); a.set_yticks([-1,1]); a.set_yticklabels(['$-\\rho_0d/3\\epsilon_0$','$+\\rho_0d/3\\epsilon_0$'])
a.set_xlabel('x',loc='right'); a.set_ylabel('$E_x$',loc='top',rotation=0); fin(f,'u08-wp-08_key_Aiii')
# wp-09 C
f,a=ax_(); x=np.linspace(0,3,800)
def ring(x,x0): return (x-x0)/((x-x0)**2+1)**1.5
E=ring(x,-1)+ring(x,1); a.plot(x,E,'C3',lw=2); a.spines['bottom'].set_position('zero')
a.set_xticks([.5,1,1.5,2,2.5,3]); a.set_xticklabels(['R/2','R','3R/2','2R','5R/2','3R'])
a.annotate('zero crossing ~0.77R',(0.773,0),(1.2,-0.15),arrowprops=dict(arrowstyle='->'))
a.annotate('max ~0.50 kQ/R$^2$ near 1.6R',(1.644,0.4998),(1.9,0.45),arrowprops=dict(arrowstyle='->'))
a.annotate('min ~-0.10 kQ/R$^2$ near 0.44R',(0.441,-0.1047),(0.6,-0.2),arrowprops=dict(arrowstyle='->'))
a.set_ylim(-0.25,0.55); a.set_xlabel('x',loc='right'); a.set_ylabel('$E_x$ (units kQ/R$^2$)'); fin(f,'u08-wp-09_key_C')
# wp-10 C
r=np.array([.03,.04,.05,.06,.08]); m=np.array([.80,.47,.29,.21,.11]); X=1/r**2
sl,ic=np.polyfit(X,m,1)
f,a=ax_(6,4.2); a.plot(X,m,'ko'); xx=np.array([0,1200]); a.plot(xx,sl*xx+ic,'C3',lw=2); a.set_xlim(0,1200); a.set_ylim(0,0.9)
a.set_xlabel('$1/r^2$ (m$^{-2}$)'); a.set_ylabel('$\\Delta m$ (g)'); a.grid(alpha=.3); a.text(600,0.1,'slope = 7.2e-4 g m$^2$',color='C3'); fin(f,'u08-wp-10_key_C')
