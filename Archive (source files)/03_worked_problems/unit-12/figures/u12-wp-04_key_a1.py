import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(7,3))
for i in range(15):
    x=i*0.5
    ax.plot(x,1.5,'o',mfc='none',mec='k',ms=9);ax.plot(x,1.5,'k.',ms=3)
    ax.plot(x,-1.5,'o',mfc='none',mec='k',ms=9);ax.plot([x-.08,x+.08],[-1.58,-1.42],'k',lw=1);ax.plot([x-.08,x+.08],[-1.42,-1.58],'k',lw=1)
ax.axhline(0,color='gray',ls='--',lw=.8);ax.plot(3.5,0,'ko');ax.text(3.5,-.35,'C',ha='center')
# loop: ab inside (y=0.6), cd outside (y=2.4), sides cross top windings
x0,x1=2.2,4.8
ax.plot([x0,x1,x1,x0,x0],[.6,.6,2.4,2.4,.6],color='C3',lw=2)
ax.annotate('',xy=(3.5,.6),xytext=(3.2,.6),arrowprops=dict(arrowstyle='->',color='C3',lw=2))
ax.text(3.5,.25,r'$ab$ (inside, length $h$): $\oint=Bh$',color='C3',ha='center',fontsize=8)
ax.text(3.5,2.55,r'$cd$ (outside): $B\approx0$',color='C3',ha='center',fontsize=8)
ax.text(x1+.3,2.4,'encloses $nh$ turns (top row)',color='C3',fontsize=8,va='center')
ax.text(-.6,1.5,'out',ha='right');ax.text(-.6,-1.5,'in',ha='right')
ax.set_xlim(-1.5,8.8);ax.set_ylim(-2.2,3);ax.axis('off')
fig.savefig('u12-wp-04_key_a1.svg',bbox_inches='tight');fig.savefig('u12-wp-04_key_a1.png',dpi=110,bbox_inches='tight')
