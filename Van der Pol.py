# Van der Pol
# PDF code for Van der Pol

C.setFont("Helvetica-Bold", 36)
C.drawString(16*inch, 33*inch, "Van der Pol")
C.setFont("Helvetica", 26)
C.drawString(26*inch, 30*inch, "Starting parameters:")
C.drawString(26*inch, 29.5*inch, "mu = 1")
C.drawString(26*inch, 29*inch, "Van der pol")
C.drawString(26*inch, 28.5*inch,"Long term behavior, an initail loop, then increasing.")
C.drawString(26*inch, 28*inch, "This system doesn't have many dramatic")
C.drawString(26*inch, 27.5*inch, "changes and shows smaller numbers.")

C.drawString(26*inch, 20*inch, "Starting parameters:")
C.drawString(26*inch, 19.5*inch, "mu = 10")
C.drawString(26*inch, 19*inch, "Van der Pol")
C.drawString(26*inch, 18.5*inch,"Long term behavior,an initail increase or decrease.")
C.drawString(26*inch, 18*inch, " before switching to the opposite.")
C.drawString(26*inch, 17.5*inch, "This system has dramatic changes. It seems to be a scalar of mu = 1")

C.drawString(26*inch, 15.5*inch, "A limitation is that there is error.")
C.drawString(26*inch, 15*inch, "Also the system will behave differently for each parameter.")
C.drawString(26*inch, 14.5*inch, "Showing multiple parameters or initail conditions ")
C.drawString(26*inch, 14*inch, "on a plot becomes visually confusing.")


# for mu = 1
def F(t, u):
    x, y = u
    return [y,1*(1-x**2)*y-x]
xs = np.linspace(-25, 25, 500)
Xg, Yg = np.meshgrid(xs, xs)
U, V = F(0, [Xg, Yg])

fig, ax = plt.subplots(figsize=(6.5, 6.5))
ax.streamplot(Xg, Yg, U, V, color="lightgray", density=1.2, linewidth=0.8)

tt = np.linspace(-25, 25, 500)
for x0, y0 in [(0, 0), (0.1, 0), (2, 0), (0, 2), (3, 0), (4, 4)]:
    s = solve_ivp(F, (-25, 25), [x0, y0], t_eval=tt, rtol=1e-8)
    ax.plot(s.y[0], s.y[1], lw=1.8, label=f"start ({x0}, {y0})")
    ax.plot(x0, y0, "o", color="k", ms=4)

ax.set_xlim(-5, 5); ax.set_ylim(-5, 5); ax.set_aspect("equal")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(loc="upper right")
ax.set_title("phase portrait mu = 1")
fig.savefig("VDP_mu1.png", dpi=300, bbox_inches="tight")
C.drawImage("VDP_mu1.png", 16*inch, 18*inch, width=5*inch, height=6*inch, preserveAspectRatio=True)

# for mu = 10
def F(t, u):
    x, y = u
    return [y,10*(1-x**2)*y-x]

xs = np.linspace(-25, 25, 500)
Xg, Yg = np.meshgrid(xs, xs)
U, V = F(0, [Xg, Yg])

fig, ax = plt.subplots(figsize=(6.5, 6.5))
ax.streamplot(Xg, Yg, U, V, color="lightgray", density=1.2, linewidth=0.8)

# tt = np.linspace(-4, 4, 500)
tt = np.linspace(-25, 25, 500)
for x0, y0 in [(0, 0), (0.1, 0), (2, 0), (0, 2), (3, 0), (4, 4)]:
    s = solve_ivp(F, (-25, 25), [x0, y0], t_eval=tt, rtol=1e-8)
    ax.plot(s.y[0], s.y[1], lw=1.8, label=f"start ({x0}, {y0})")
    ax.plot(x0, y0, "o", color="k", ms=4)

ax.set_xlim(-10, 10); ax.set_ylim(-15, 15); ax.set_aspect("equal")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(loc="upper right")
ax.set_title("phase portrait mu = 10")
fig.savefig("VDP_mu10.png", dpi=300, bbox_inches="tight")
C.drawImage("VDP_mu10.png", 16*inch, 26*inch, width=5*inch, height=6*inch, preserveAspectRatio=True)

# Van der Pol phase portraits
# for mu = 1
def F(t, u):
    x, y = u
    return [y,(1-x**2)*y - x]

xs = np.linspace(-25, 25, 500)
Xg, Yg = np.meshgrid(xs, xs)
U, V = F(0, [Xg, Yg])

fig, ax = plt.subplots(figsize=(6.5, 6.5))
ax.streamplot(Xg, Yg, U, V, color="lightgray", density=1.2, linewidth=0.8)

# tt = np.linspace(-4, 4, 500)
tt = np.linspace(-25, 25, 500)
for x0, y0 in [(0, 0), (0.1, 0), (2, 0), (0, 2), (3, 0), (4, 4)]:
    s = solve_ivp(F, (-25, 25), [x0, y0], t_eval=tt, rtol=1e-8)
    ax.plot(s.y[0], s.y[1], lw=1.8, label=f"start ({x0}, {y0})")
    ax.plot(x0, y0, "o", color="k", ms=4)

ax.set_xlim(-5, 5); ax.set_ylim(-5, 5); ax.set_aspect("equal")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(loc="upper right")
ax.set_title("phase portrait mu = 1")
plt.show()


# for mu = 10
def F(t, u):
    x, y = u
    return [y,10*(1-x**2)*y-x]

xs = np.linspace(-25, 25, 500)
Xg, Yg = np.meshgrid(xs, xs)
U, V = F(0, [Xg, Yg])

fig, ax = plt.subplots(figsize=(6.5, 6.5))
ax.streamplot(Xg, Yg, U, V, color="lightgray", density=1.2, linewidth=0.8)

# tt = np.linspace(-4, 4, 500)
tt = np.linspace(-25, 25, 500)
for x0, y0 in [(0, 0), (0.1, 0), (2, 0), (0, 2), (3, 0), (4, 4)]:
    s = solve_ivp(F, (-25, 25), [x0, y0], t_eval=tt, rtol=1e-8)
    ax.plot(s.y[0], s.y[1], lw=1.8, label=f"start ({x0}, {y0})")
    ax.plot(x0, y0, "o", color="k", ms=4)

ax.set_xlim(-10, 10); ax.set_ylim(-15, 15); ax.set_aspect("equal")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.legend(loc="upper right")
ax.set_title("phase portrait mu = 10")
plt.show()
