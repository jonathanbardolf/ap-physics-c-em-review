# Drill: Lenz's law, motional emf and RL circuits

**Skill tags:** **faraday-lenz**, motional-emf, rl-circuit · **CED:** 13.1, 13.2, 13.3, 13.5 · **Time:** ~30 min · Answers: [answer_keys/lenz_and_motional_emf_answers.md](answer_keys/lenz_and_motional_emf_answers.md)

**What this drill trains:** getting the direction of an induced current in three steps, every time.
(1) Which way does the flux point, and is it growing or shrinking? (2) The induced field opposes that *change*. (3) Use the right-hand rule to get the current that makes that field.
For the size, write $\Phi$ first and then take $\mathcal{E} = -d\Phi/dt$. Steady flux gives no emf, however large the flux is.

Clockwise (CW) and counterclockwise (CCW) mean as seen in the figure. Use $g = 9.8$ m/s².

![Panels (a) to (h). (a) loop in B out of the page, increasing. (b) loop in B into the page, increasing. (c) loop moving right, partly inside a region of constant B into the page whose right edge is a dashed line; B = 0 to the right. (d) loop moving right entirely inside constant B into the page. (e) rectangular loop above a long straight wire carrying current I to the right. (f) horizontal rails joined by R on the left; rod on the right moving right in B into the page. (g) vertical rails joined by R at the top; horizontal rod falling in B into the page. (h) 18 V battery, switch S, R1 = 6.0 ohm, then R2 = 3.0 ohm in parallel with L = 0.30 H](figures/lenz_and_motional_emf_setups.svg)

---

**1.** (Panels a–d) For each loop, state the direction of the flux and whether it is increasing or decreasing. Then give the direction of the induced current (CW, CCW or none).

**2.** (Panel e) Say whether the loop's induced current is CW, CCW or zero when:
(a) $I$ is increasing and the loop is held still;
(b) $I$ is steady and the loop is moved straight up, away from the wire;
(c) $I$ is steady and the loop is moved to the right, parallel to the wire.

**3.** A flat coil of $50$ turns, each of area $0.020$ m², has total resistance $2.0\ \Omega$. A uniform field perpendicular to the coil is $B(t) = 0.40 - 0.10t$ (in T, with $t$ in s). Positive $B$ points out of the page, toward you.
(a) Find the induced emf, the current, and its direction (CW or CCW as you look at the page).
(b) At $t = 4.0$ s the field is zero. What are the emf and current at that instant?
(c) How much charge passes through the coil from $t=0$ to $t=6.0$ s?

**4.** (Panel f) The rails are $0.20$ m apart, $B = 0.50$ T, $R = 1.5\ \Omega$, and the rod moves at a constant $3.0$ m/s. The rails and rod have no resistance.
(a) Let $x$ be the rod's distance from $R$. Write the flux through the circuit and use it to find the emf.
(b) Find the current. Does it flow up or down the page in the rod? Is that CW or CCW around the circuit?
(c) Find the size and direction of the magnetic force on the rod, and the applied force needed to keep $v$ constant.
(d) Show that the power delivered by the applied force equals the power dissipated in $R$.

**5.** The graph shows the flux through a single loop of resistance $2.0\ \Omega$. Take CCW emf as positive (CCW current makes flux out of the page).

![Flux versus time: rises linearly from 0 to 6 mWb between t = 0 and 2 s, stays at 6 mWb until 4 s, falls linearly to -2 mWb at 6 s, then rises linearly to 0 at 8 s](figures/lenz_and_motional_emf_p5_flux.svg)

(a) Sketch the emf against $t$ from $0$ to $8$ s, with values.
(b) At $t = 3$ s the flux is largest. What is the emf then?
(c) At $t = 5.5$ s the flux is zero. What are the emf and current then?
(d) When is the current largest, and what is it?

**6.** (Panel g) The rod has mass $30$ g and length $0.30$ m. $R = 0.40\ \Omega$ and $B = 0.50$ T. The rod is released from rest and slides down the frictionless vertical rails without tipping.
(a) While the rod falls, does the current in it flow left or right? Which way does the magnetic force on it point?
(b) Use Newton's second law to write a differential equation for $v(t)$.
(c) Find the terminal speed and the current at terminal speed.
(d) Find the time constant, and the time to reach $90\%$ of the terminal speed.
(e) At terminal speed, show that the rate at which gravitational potential energy is lost equals $I^2R$.

**7.** A $12$ V battery, a $4.0\ \Omega$ resistor, a $0.20$ H inductor and a switch are in series. The switch is closed at $t=0$.
(a) Use the loop rule to write the differential equation for $I(t)$.
(b) Find $I$, $dI/dt$ and the potential difference across the inductor at $t=0$.
(c) Find $\tau$, the final current, and the time at which $I = 2.0$ A.
(d) Find the energy stored in the inductor after a long time.

**8.** (Panel h) $S$ is closed at $t=0$ with no current anywhere.
(a) Find the current in $R_1$, $R_2$ and $L$, and the potential difference across $L$, just after $S$ is closed.
(b) Find the same currents a long time later.
(c) Find the time constant for the growth of the inductor current. (Hint: what resistance does the inductor see with the battery replaced by a wire?)
(d) After a long time, $S$ is opened. Find the current in $R_2$ just afterwards and compare its direction with before. Find the potential difference across $R_2$, the new time constant, and the total energy dissipated in $R_2$ after the switch opens.
