import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def save(f,n):
    f.tight_layout(); f.savefig(f'figures/{n}.svg'); f.savefig(f'figures/{n}.png',dpi=90); plt.close(f)
# 06: units mu0 J0 R
r=np.linspace(1e-6,3,1500)
B=np.where(r<1,r/2-r**2/3,np.where(r<2,1/(6*r),0.0))
f,a=plt.subplots(figsize=(7,4));a.plot(r,B,'C0',lw=2)
a.plot([2,2],[1/12,0],'C0',lw=2)
pts=[(.5,1/6,'R/2: 1/6'),(.75,3/16,'3R/4: 3/16 (max)'),(1,1/6,'R: 1/6'),(2,1/12,'2R: 1/12 (just inside)')]
for x,y,t in pts: a.plot(x,y,'ro');a.annotate(t,(x,y),xytext=(x+.08,y+.012),fontsize=8)
a.plot([2],[0],'ro',mfc='w');a.set_xlabel('r  (units of R)');a.set_ylabel(r'B  (units of $\mu_0 J_0 R$)')
a.set_xticks([.5,.75,1,2,3]);a.set_xticklabels(['R/2','3R/4','R','2R','3R']);a.set_ylim(0,.23);a.set_xlim(0,3)
a.set_title('B(r): parabola to 3/16 at 3R/4, then 1/r, zero beyond 2R');save(f,'u12-wp-06_key_a')
# 08
z=np.linspace(-2,2,800);b1=lambda z:.5/(1+z**2)**1.5
f,a=plt.subplots(figsize=(7,4));a.plot(z,b1(z-.5)+b1(z+.5),lw=2)
a.plot(z,b1(z-.5),'--',c='gray',lw=1);a.plot(z,b1(z+.5),'--',c='gray',lw=1)
for x in(-.5,.5):a.axvline(x,c='k',ls=':')
a.plot(0,.7155,'ro');a.annotate('peak 0.716 at z=0 (flat top)',(0,.7155),xytext=(.7,.73),fontsize=8)
a.plot(.5,.677,'ro');a.set_ylim(0,.8);a.set_xlabel('z  (units of R)');a.set_ylabel(r'B  (units of $\mu_0 I/R$)')
a.set_title('Net B on axis (solid); single-loop fields (dashed)');save(f,'u12-wp-08_key_a2')
# 09
y=np.linspace(-3,3,601);bx=np.where(abs(y)<1,-y,-np.sign(y))
f,a=plt.subplots(figsize=(7,4));a.plot(y,bx,lw=2);a.axhline(0,c='k',lw=.8)
a.set_xlabel('y  (units of d)');a.set_ylabel(r'$B_x$  (units of $\mu_0 J d$)');a.set_xticks(range(-3,4))
a.set_title(r'$B_x=-\mu_0 J y$ inside, $\mp\mu_0Jd$ outside');save(f,'u12-wp-09_key_c')
# 10
rr=np.array([1.5,2,3,4,6,8]);BB=np.array([81.6,60.9,40.3,31.0,21.1,15.6]);x=100/rr
m,c=np.polyfit(x,BB,1)
f,a=plt.subplots(figsize=(6,4.5));a.plot(x,BB,'ko');xx=np.linspace(0,70,2);a.plot(xx,m*xx+c,'C0')
a.set_xlabel(r'$1/r$  (m$^{-1}$)');a.set_ylabel(r'$B$  ($\mu$T)');a.set_title(f'slope = {m:.3f} uT*m = {m*1e-6:.3e} T m')
save(f,'u12-wp-10_key_c')
