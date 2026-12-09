from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from pathlib import Path
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

output_dir = Path(__file__).resolve().parent
output_path = output_dir / "poster_36X48inch.pdf"
lorenz_comparison_path = output_dir / "lorenz_comparison.png"
lorenz_rho14_path = output_dir / "lorenz_rho14.png"
lorenz_difference_path = output_dir / "lorenz_difference.png"
pendulum_L1_path = output_dir / "pendulum_L1.png"
pendulum_L25_path = output_dir / "pendulum_L25.png"
vdp_mu1_path = output_dir / "VDP_mu1.png"
vdp_mu10_path = output_dir / "VDP_mu10.png"

# Making the blank poster base, 36X48 inches
custom_size = (48 * inch, 36 * inch)
C = canvas.Canvas(str(output_path), pagesize = custom_size)

# Adding title
C.setFont("Helvetica-Bold", 52)
C.drawString(2 * inch, 34.9 * inch, "Portraits of Motion: Phase Portraits of Nonlinear ODE Systems")
C.setFont("Helvetica", 24)
C.drawString(2 * inch, 34.2 * inch, "Authors: Isaac S., Logan G., and Tia A. | University of Washington, WA")

# Lorenz ode
sigma = 10
rho = 28
beta = 8/3

# Lorenz system
def lorenz(t, xyz):
    '''Lorenz system written as first order ODES.'''
    x, y, z = xyz
    dxdt = sigma * (y-x)
    dydt = x * (rho - z) - y
    dzdt = x * y - beta * z
    return [dxdt, dydt, dzdt]

ttlorenz = np.linspace(0, 50, 10000)

# Solve on [1, 1, 1]
sol_L1 = solve_ivp(lorenz, (0, 50), [1, 1, 1], t_eval=ttlorenz, rtol=1e-9, atol=1e-12)

# Plot both trajectories
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.plot(sol_L1.y[0], sol_L1.y[1], sol_L1.y[2], color='blue', lw=0.8, label='[1, 1, 1]')
ax.set_title("Lorenz Phase Portrait rho = 28")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.legend()
fig.savefig(lorenz_comparison_path, dpi=300, bbox_inches="tight")
plt.close(fig)
C.drawImage(str(lorenz_comparison_path), 30*inch, 22*inch, width=9*inch, height=9*inch, preserveAspectRatio=True)

# Plot of Lorenz phase portrait with rho = 14
rho = 14
sol_L2 = solve_ivp(lorenz, (0, 50), [5, 5, 10], t_eval=ttlorenz, rtol=1e-9, atol=1e-12)
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.plot(sol_L2.y[0], sol_L2.y[1], sol_L2.y[2], color='green', lw=0.8, label='[5, 5, 10]')
ax.set_title("Lorenz Phase Portrait rho = 14")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.legend()
fig.savefig(lorenz_rho14_path, dpi=300, bbox_inches="tight")
plt.close(fig)
C.drawImage(str(lorenz_rho14_path), 30*inch, 12*inch, width=9*inch, height=9*inch, preserveAspectRatio=True)

# Plot difference between initail condition trajectories for rho = 28
rho = 28
sol_L3 = solve_ivp(lorenz, (0, 50), [1.000001, 1, 1], t_eval=ttlorenz, rtol=1e-9, atol=1e-12)
# Calculate Euclidean distance between trajectories
distance = np.sqrt(
    (sol_L1.y[0] - sol_L3.y[0])**2 +
    (sol_L1.y[1] - sol_L3.y[1])**2 +
    (sol_L1.y[2] - sol_L3.y[2])**2)

fig, ax = plt.subplots(figsize=(10, 8))
ax.semilogy(ttlorenz, distance)
ax.set_title("Lorenz Trajectory Differences")
ax.set_xlabel("Time")
ax.set_ylabel("Euclidean Distance (log scale)")
ax.grid(True)
fig.savefig(lorenz_difference_path, dpi=300, bbox_inches="tight")
plt.close(fig)
C.drawImage(str(lorenz_difference_path), 30*inch, 2*inch, width=9*inch, height=9*inch, preserveAspectRatio=True)

# Information about the Lorenz system
C.setFont("Helvetica-Bold", 36)
C.drawString(30*inch, 33*inch, "Lorenz System")
C.setFont("Helvetica", 26)
C.drawString(40*inch, 30*inch, "Starting parameters:")
C.drawString(40*inch, 29.5*inch, "rho = 28, sigma = 10, beta = 8/3")
C.drawString(40*inch, 28.5*inch, "With these parameters, the Lorenz system")
C.drawString(40*inch, 28*inch,"exhibits chaotic behavior around two fixed points.")
C.drawString(40*inch, 27*inch, "The system spirals around these points")
C.drawString(40*inch, 26.5*inch, "unpredictably and will never repeat or settle")
C.drawString(40*inch, 26*inch, "into periodic motion.")
C.drawString(40*inch, 25*inch, "Solving Lorenz with a numerical method is")
C.drawString(40*inch, 24.5*inch, "helpful to viualize the chaotic behavior of the")
C.drawString(40*inch, 24*inch, "system but error compounds over time and it is")
C.drawString(40*inch, 23.5*inch, "impossible to accurately predict the")
C.drawString(40*inch, 23*inch, "long term behavior of the system perfectly.")

C.drawString(40*inch, 20*inch, "Starting parameters:")
C.drawString(40*inch, 19.5*inch, "rho = 14, sigma = 10, beta = 8/3")
C.drawString(40*inch, 18.5*inch, "Both systems exhibit spiraling motion")
C.drawString(40*inch, 18*inch,"but the behavior is very different.")
C.drawString(40*inch, 17*inch, "With these parameters, the Lorenz system")
C.drawString(40*inch, 16.5*inch, "exhibits stable behavior into one fixed point.")
C.drawString(40*inch, 15.5*inch, "This system spirals into this point and settles.")
C.drawString(40*inch, 14.5*inch, "For rho=14 that point is around (5.48, 5.48, 13)")

C.setFont("Helvetica-Bold", 26)
C.drawString(40*inch, 11*inch, "Semilog plot of difference in initial")
C.drawString(40*inch, 10.5*inch, "conditions [1,1,1] and [1.000001,1,1]")
C.setFont("Helvetica", 26)
C.drawString(40*inch, 9.5*inch, "Sensitivity to initial conditions is shown here")
C.drawString(40*inch, 9*inch, "by the rapid growth in distance between two")
C.drawString(40*inch, 8.5*inch, "trajectories that start very close together.")
C.drawString(40*inch, 7.5*inch, "That distance never recovers to the original")
C.drawString(40*inch, 7*inch, "10^-6 difference in the initial condition of x.")

# Pendulum system
ttpendulum = np.linspace(0, 10, 1000)

g = 9.80  # Constant for gravity
L = 1  # Length of pendulum



def pendulum(t, z):
  """Pendulum system written as first order ODES."""
  th, o = z
  dthdt = o
  dodt = -(g / L) * np.sin(th)
  return [dthdt, dodt]



initial_conditions_Pend = [
    [np.pi, 0],
    [np.pi / 4, 0],
    [np.pi / 2, 0],
    [3 * np.pi / 4, 0],
    [3 * np.pi / 2, 0],
    [5 * np.pi / 4, 0],
    [5 * np.pi / 2, 0],
    [2 * np.pi, 0],
]


sol_Pend_info = []

for th0, o0 in initial_conditions_Pend:
  sol_Pend = solve_ivp(
      pendulum, (0, 10), [th0, o0], t_eval=ttpendulum, rtol=1e-9, atol=1e-12
  )
  sol_Pend_info.append([sol_Pend.t, sol_Pend.y[0], sol_Pend.y[1]])


fig3, ax = plt.subplots(figsize=(10, 8))
for (th0, o0), (t, th, o) in zip(initial_conditions_Pend, sol_Pend_info):
  (line,) = ax.plot(th, o, lw=1.2, label=f"[{th0:.2f}, {o0}]")
  ax.plot(th[0], o[0], "o", color=line.get_color(), ms=4)

ax.set_title("Pendulum Phase Portrait (L = 1)")
ax.set_xlabel(r"$\theta$ (rad)")
ax.set_ylabel(r"$\omega$ (rad/s)")
ax.set_ylim(-7, 7)
ax.grid(True, alpha=0.3)
ax.legend()
fig3.savefig(pendulum_L1_path, dpi=300, bbox_inches="tight")
plt.close(fig3)
C.drawImage(
    str(pendulum_L1_path),
    0,
    22 * inch,
    width=9 * inch,
    height=9 * inch,
    preserveAspectRatio=True,
) 
L = 2.5
sol_Pend_info_L25 = []
for th0, o0 in initial_conditions_Pend:
  sol_Pend = solve_ivp(
      pendulum, (0, 10), [th0, o0], t_eval=ttpendulum, rtol=1e-9, atol=1e-12
  )
  sol_Pend_info_L25.append([sol_Pend.t, sol_Pend.y[0], sol_Pend.y[1]])

fig4, ax = plt.subplots(figsize=(10, 8))
for (th0, o0), (t, th, o) in zip(initial_conditions_Pend, sol_Pend_info_L25):
  (line,) = ax.plot(th, o, lw=1.2, label=f"[{th0:.2f}, {o0}]")
  ax.plot(th[0], o[0], "o", color=line.get_color(), ms=4)

ax.set_title("Pendulum Phase Portrait (L = 2.5)")
ax.set_xlabel(r"$\theta$ (rad)")
ax.set_ylabel(r"$\omega$ (rad/s)")
ax.set_ylim(-7, 7)
ax.grid(True, alpha=0.3)
ax.legend()
fig4.savefig(pendulum_L25_path, dpi=300, bbox_inches="tight")
plt.close(fig4)
C.drawImage(
    str(pendulum_L25_path),
    0,
    12 * inch,
    width=9 * inch,
    height=9 * inch,
    preserveAspectRatio=True,
) 

# Information about the Pendulum system
C.setFillColorRGB(0, 0, 0)
C.setFont("Helvetica-Bold", 36)
C.drawString(2*inch, 33 * inch, "Pendulum System")

C.setFont("Helvetica-Bold", 24)
C.drawString(10 * inch, 30.5 * inch, "Pendulum: L = 1")
C.setFont("Helvetica", 26)
C.drawString(10 * inch, 29.5 * inch, "Starting parameters: L = 1, g = 9.80")
C.drawString(10 * inch, 29 * inch, "With these parameters, the pendulum")
C.drawString(10 * inch, 28.5 * inch, "system exhibits steady, repeating motion")
C.drawString(10 * inch, 28 * inch, "around its center points.")
C.drawString(10 * inch, 27.5 * inch, "Unlike the Lorenz system, the loops")
C.drawString(10 * inch, 27 * inch, "never spiral in or turn chaotic, though")
C.drawString(10*inch, 26.5 * inch, "long run times can add small errors.")

C.setFont("Helvetica-Bold", 24)
C.drawString(10 * inch, 20.5 * inch, "Pendulum: L = 2.5")
C.setFont("Helvetica", 26)
C.drawString(10 * inch, 19.5 * inch, "Starting parameters: L = 2.5, g = 9.80")
C.drawString(10 * inch, 19 * inch, "With these parameters, the pendulum")
C.drawString(10 * inch, 18.5 * inch, "system still repeats the same loops,")
C.drawString(10 * inch, 18 * inch, "but swings slower and reaches a")
C.drawString(10*inch, 17.5 * inch, "lower top speed.")
C.drawString(10 * inch, 17 * inch, "For L = 2.5, the loops look flatter ")
C.drawString(10 * inch, 16.5 * inch, "than at L = 1, and accuracy depends")
C.drawString(10*inch, 16 * inch, "on keeping small step sizes.")


# Van der Pol
C.setFont("Helvetica-Bold", 36)
C.drawString(16*inch, 33*inch, "Van der Pol System")
C.setFont("Helvetica", 26)
C.drawString(23*inch, 30*inch, "Starting parameters:")
C.drawString(23*inch, 29.5*inch, "mu = 1")
C.drawString(23*inch, 29*inch, "Van der pol")
C.drawString(23*inch, 28.5*inch,"Long term behavior, an initail loop, then increasing.")
C.drawString(23*inch, 28*inch, "This system doesn't have many dramatic")
C.drawString(23*inch, 27.5*inch, "changes and shows smaller numbers.")

C.drawString(23*inch, 20*inch, "Starting parameters:")
C.drawString(23*inch, 19.5*inch, "mu = 10")
C.drawString(23*inch, 19*inch, "Van der Pol")
C.drawString(23*inch, 18.5*inch,"Long term behavior,an initail increase or decrease.")
C.drawString(23*inch, 18*inch, "before switching to the opposite.")
C.drawString(23*inch, 17.5*inch, "This system has dramatic changes.")
C.drawString(23*inch, 17*inch, "It seems to be a scalar of mu = 1")

C.drawString(23*inch, 15.5*inch, "A limitation is that there is error.")
C.drawString(23*inch, 15*inch, "Also the system will behave differently for each")
C.drawString(23*inch, 14.5*inch, "parameter.")
C.drawString(23*inch, 14*inch, "Showing multiple parameters or initail conditions ")
C.drawString(23*inch, 13.5*inch, "on a plot becomes visually confusing.")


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
fig.savefig(vdp_mu1_path, dpi=300, bbox_inches="tight")
plt.close(fig)
C.drawImage(str(vdp_mu1_path), 16*inch, 14*inch, width=6*inch, height=7*inch, preserveAspectRatio=True)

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
fig.savefig(vdp_mu10_path, dpi=300, bbox_inches="tight")
plt.close(fig)
C.drawImage(str(vdp_mu10_path), 16*inch, 24*inch, width=7*inch, height=8*inch, preserveAspectRatio=True)


# AI statement, Author Contribution, References
C.setFont("Helvetica-Bold", 36)
C.drawString(2*inch, 7.5*inch, "AI Statement")
C.setFillColorRGB(0, 0, 0)
C.setFont("Helvetica", 26)
C.drawString(2*inch, 7*inch, "This poster was completed without the use of AI.")
C.drawString(2*inch, 6.5*inch, "Some bugs were fixed with VS Code Copilot assistance.")
C.drawString(2*inch, 6*inch, "All analysis was performed by the human authors.")
C.setFont("Helvetica-Bold", 36)
C.drawString(2*inch, 5.5*inch, "Author Contributions")
C.setFont("Helvetica", 26)
C.drawString(2*inch, 5*inch, "Isaac S.: All work on Lorenz system, creation of blank poster, title.")
C.drawString(2*inch, 4.5*inch, "Tia A.: All work on Van der Pol system.")
C.drawString(2*inch, 4*inch, "Logan G.: All work on Pendulum system.")
C.setFont("Helvetica-Bold", 36)
C.drawString(2*inch, 3.5*inch, "References")
C.setFont("Helvetica", 26)
C.drawString(2*inch, 3*inch, "Wikipedia. List of nonlinear ordinary differential equations. https://en.wikipedia.org/wiki/List_of_nonlinear_ordinary_differential_equations")
C.drawString(2*inch, 2.5*inch, "Wikipedia. Pendulum (mechanics). https://en.wikipedia.org/wiki/Pendulum_(mechanics)")
C.drawString(2*inch, 2*inch, "Wikipedia. Van der Pol oscillator. https://en.wikipedia.org/wiki/Van_der_Pol_oscillator")
C.drawString(2*inch, 1.5*inch, "Wikipedia. Lorenz system. https://en.wikipedia.org/wiki/Lorenz_system")


C.save()
os.startfile(str(output_path))
