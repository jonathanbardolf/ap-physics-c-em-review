import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
a1,a2=5430.,1868.
V=lambda X,Y:a1/np.hypot(X+4,Y)-a2/np.hypot(X-4,Y)
X,Y=np.meshgrid(np.linspace(-10,10,800),np.linspace(-5,9,560)); Z=V(X,Y)
fig,ax=plt.subplots(figsize=(8,5.6))
ax.contour(X,Y,Z,levels=[-900,-600,-300,0,300,600,900,1200,1500],colors='0.6',linewidths=1)
pts=dict(A=(-4,7),B=(0,0),D=(5,3))
def grad(x,y,h=1e-4): return np.array([-(V(x+h,y)-V(x-h,y))/2/h,-(V(x,y+h)-V(x,y-h))/2/h])
for n,(x,y) in pts.items():
    g=grad(x,y); g=g/np.hypot(*g)*1.5
    ax.annotate("",xy=(x+g[0],y+g[1]),xytext=(x,y),arrowprops=dict(arrowstyle="-|>",color="C3",lw=2.5))
    ax.plot(x,y,'ko'); ax.text(x+.3,y-.7,n,fontsize=13,weight='bold')
ax.plot(-4,0,'ro',ms=9); ax.plot(4,0,'bo',ms=9); ax.text(-4,.4,"+",ha='center'); ax.text(4,.4,"-",ha='center')
ax.set_aspect('equal'); ax.set_xlabel("x (cm)"); ax.set_ylabel("y (cm)"); ax.set_title("Field directions: perpendicular to the equipotentials, toward lower V (schematic)")
plt.tight_layout(); plt.savefig("u09-wp-05_key_a.svg"); plt.savefig("u09-wp-05_key_a.png",dpi=90)
