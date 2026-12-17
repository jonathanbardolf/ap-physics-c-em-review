# Drill: Ampère's-law loops

**Skill tags:** ampere-law · **CED:** 12.4 · **Time:** ~20 min · Answers: [answer_keys/ampere_loops_answers.md](answer_keys/ampere_loops_answers.md)

**What this drill trains:** picking an Amperian loop on which $\vec B$ is either along the path with a constant size, or perpendicular to it.
Then find $I_{enc}$ for *that loop*. Integrate $J$ when it is not uniform, and keep the signs: curl the fingers of your right hand along the path, and current along your thumb counts as positive.

Use $\mu_0 = 4\pi\times10^{-7}$ T·m/A. ⊙ = out of the page, ⊗ = into the page. Counterclockwise (CCW) means as seen in the figure.

![Panel A: dashed circular loop traversed counterclockwise, enclosing a 4.0 A wire out of the page and a 6.0 A wire into the page; a 3.0 A wire out of the page lies outside the loop. Panel B: coaxial cable cross-section, solid inner conductor radius a with current out of the page, thin outer shell radius b with current into the page; point Q between a and b and point P outside b, both on the +x axis. Panel C: slab from x = -d to x = d with current density out of the page](figures/ampere_loops_setups.svg)

---

**1.** A long straight wire carries $5.0$ A.
(a) Describe the Amperian loop you would use to find $B$ at $2.0$ cm from the wire, and say why $B$ is tangent to it and the same size all the way round. Find $B$.
(b) Find $\oint\vec B\cdot d\vec\ell$ around a square of side $10$ cm centred on the wire. Then find it around a circle of radius $1.0$ cm whose centre is $5.0$ cm from the wire. In the second case, is $B$ zero on the circle?

**2.** (Panel A) Find $\oint\vec B\cdot d\vec\ell$ around the dashed loop, going in the direction of the arrow. Does the $3.0$ A wire change $\vec B$ at points on the loop? Does it change the integral?

**3.** (a) A long solenoid has $2000$ turns per metre and carries $1.5$ A. Use a rectangular loop with one long side inside the solenoid and one outside to find $B$ inside. What does a rectangle lying entirely inside give, and what does that tell you about $B$ inside?
(b) *(Extension: toroids are not named in the CED's Ampère boundary, but the loop method is identical.)* A toroid has $500$ turns, carries $2.0$ A, and has inner radius $10$ cm and outer radius $15$ cm. Find $B$ just inside the inner and outer edges of the core. Find $B$ in the central hole and outside the toroid.

**4.** A long solid wire of radius $2.0$ mm carries $8.0$ A spread uniformly over its cross-section. Find $B$ at $r = 1.0$ mm, $2.0$ mm and $4.0$ mm. Which two points have the same $B$? Sketch $B(r)$ from $0$ to $4R$.

**5.** (Panel B) The inner conductor carries current $I$ out of the page, spread uniformly. The thin outer shell carries $2I$ into the page.
(a) Find $B$ for $r<a$, $a<r<b$ and $r>b$.
(b) Give the direction of $\vec B$ at $Q$ and at $P$ as $+x$, $-x$, $+y$ or $-y$.
(c) What would the outer shell's current have to be for $B=0$ everywhere outside the cable?

**6.** (Panel C) A very large slab of thickness $2d$ carries a uniform current density $J$ out of the page. It extends without limit in $y$ and in and out of the page.
(a) Explain why $\vec B$ points along $\pm y$ and is zero at $x = 0$. Describe your Amperian loop.
(b) Find $B$ for $|x|<d$ and for $|x|>d$.
(c) Give the direction of $\vec B$ for $x>d$ and for $x<-d$.
(d) Calculate $B$ outside the slab if $J = 2.0\times10^6$ A/m² and $d = 1.0$ mm.

**7.** A long cylindrical wire of radius $R$ carries current along its axis with current density $J(r) = J_0(1 - r/R)$.
(a) Find the current enclosed by a circle of radius $r<R$, and the total current $I$.
(b) Find $B$ inside and outside the wire.
(c) Show that the largest $B$ is *inside* the wire, at $r = 3R/4$. Compare $B_{max}$ with $B(R)$ and sketch $B(r)$.

**8.** A thin wire along the axis carries current $I$ out of the page. A coaxial thick cylindrical shell ($a<r<b$) carries current into the page, with current density magnitude $J(r) = \alpha/r$.
(a) Find $\alpha$, with its units, so that $B = 0$ for $r>b$.
(b) With that $\alpha$, find $B$ in the three regions $r<a$, $a<r<b$, $r>b$.
(c) Sketch $B(r)$. Is $B$ continuous at $r=a$ and $r=b$? Why?
