from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from pathlib import Path
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

output_dir = Path.home() / "Downloads"
output_path = output_dir / "poster_36X48inch.pdf"
lorenz_comparison_path = output_dir / "lorenz_comparison.png"
lorenz_rho14_path = output_dir / "lorenz_rho14.png"
pendulum_L1_path = output_dir / "pendulum_L1.png"
pendulum_L25_path = output_dir / "pendulum_L25.png"

# Making the blank poster base, 36X48 inches
custom_size = (48 * inch, 36 * inch)
C = canvas.Canvas(str(output_path), pagesize = custom_size)

# Adding title
C.setFont("Helvetica-Bold", 52)
C.drawString(2*inch, 34*inch, "Portraits of Motion: Phase Portraits of Nonlinear ODE Systems. Authors: Isaac S. Logan G. Tia A. University of Washington, WA.")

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

# Solve two initial conditions
sol_L1 = solve_ivp(lorenz, (0, 50), [1, 1, 1], t_eval=ttlorenz, rtol=1e-9, atol=1e-12)
sol_L2 = solve_ivp(lorenz, (0, 50), [1.00001, 1, 1], t_eval=ttlorenz, rtol=1e-9, atol=1e-12)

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

# Information about the Lorenz system
C.setFont("Helvetica-Bold", 36)
C.drawString(30*inch, 33*inch, "Lorenz System")
C.setFont("Helvetica", 26)
C.drawString(40*inch, 30*inch, "Starting parameters:")
C.drawString(40*inch, 29.5*inch, "rho = 28, sigma = 10, beta = 8/3")
C.drawString(40*inch, 29*inch, "With these parameters, the Lorenz system")
C.drawString(40*inch, 28.5*inch,"exhibits chaotic behavior around two fixed points.")
C.drawString(40*inch, 28*inch, "The system spirals around these points")
C.drawString(40*inch, 27.5*inch, "unpredictably and will never repeat or settle")
C.drawString(40*inch, 27*inch, "into periodic motion.")

C.drawString(40*inch, 20*inch, "Starting parameters:")
C.drawString(40*inch, 19.5*inch, "rho = 14, sigma = 10, beta = 8/3")
C.drawString(40*inch, 19*inch, "With these parameters, the Lorenz system")
C.drawString(40*inch, 18.5*inch,"exhibits stable behavior into one fixed point.")
C.drawString(40*inch, 18*inch, "The system spirals into this point and settles.")
C.drawString(40*inch, 17.5*inch, "For rho=14 that point is around (5.48, 5.48, 13)")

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
C.drawString(10*inch, 33 * inch, "Pendulum System")

C.setFont("Helvetica-Bold", 24)
C.drawString(10 * inch, 30.5 * inch, "Pendulum: L = 1")
C.setFont("Helvetica", 26)
C.drawString(10 * inch, 29.5 * inch, "Starting parameters: L = 1, g = 9.80")
C.drawString(10 * inch, 29 * inch, "With these parameters, the pendulum system")
C.drawString(10 * inch, 28.5 * inch, "exhibits steady, repeating motion around its")
C.drawString(10 * inch, 28 * inch, "center points. Unlike the Lorenz system, the")
C.drawString(10 * inch, 27.5 * inch, "loops never spiral in or turn chaotic, though")
C.drawString(10 * inch, 27 * inch, "long run times can slowly add small errors.")

C.setFont("Helvetica-Bold", 24)
C.drawString(10 * inch, 20.5 * inch, "Pendulum: L = 2.5")
C.setFont("Helvetica", 26)
C.drawString(10 * inch, 19.5 * inch, "Starting parameters: L = 2.5, g = 9.80")
C.drawString(10 * inch, 19 * inch, "With these parameters, the pendulum system")
C.drawString(10 * inch, 18.5 * inch, "still repeats the same loops, but swings slower")
C.drawString(10 * inch, 18 * inch, "and reaches a lower top speed. For L = 2.5,")
C.drawString(10 * inch, 17.5 * inch, "the loops look flatter than at L = 1, and")
C.drawString(10 * inch, 17 * inch, "accuracy depends on keeping small step sizes.")

# AI statement, Author Contribution, References
C.setFont("Helvetica-Bold", 36)
C.drawString(2*inch, 7.5*inch, "AI Statement")
C.setFillColorRGB(0, 0, 0)
C.setFont("Helvetica", 20)
C.drawString(2*inch, 7*inch, "This poster was completed without the use of AI.")
C.drawString(2*inch, 6.65*inch, "Some bugs were fixed with VS Code Copilot assistance.")
C.drawString(2*inch, 6.3*inch, "All analysis was performed by the human authors.")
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