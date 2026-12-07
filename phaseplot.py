from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from pathlib import Path
import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

output_path = Path.home() / "Downloads" / "poster_36X48inch.pdf"

# Making the blank poster base, 36X48 inches
custom_size = (48 * inch, 36 * inch)
C = canvas.Canvas(str(output_path), pagesize = custom_size)

# Adding title
C.setFont("Helvetica-Bold", 72)
C.drawString(2*inch, 34*inch, "Portraits of Motion: Phase Portraits of Nonlinear ODE Systems")

C.rect(2*inch,26*inch,5*inch,6*inch, fill=0)
C.rect(2*inch,18*inch,5*inch,6*inch, fill=0)

C.rect(16*inch,26*inch,5*inch,6*inch, fill=0)
C.rect(16*inch,18*inch,5*inch,6*inch, fill=0)

C.rect(30*inch,26*inch,5*inch,6*inch, fill=0)
C.rect(30*inch,18*inch,5*inch,6*inch, fill=0)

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
ax.plot(sol_L2.y[0], sol_L2.y[1], sol_L2.y[2], color='red', lw=0.8, label='[1.00001, 1, 1]')
ax.set_title("Lorenz Phase Portrait")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.legend()
fig.savefig("lorenz_comparison.png", dpi=300, bbox_inches="tight")
C.drawImage("lorenz_comparison.png", 30*inch, 26*inch, width=5*inch, height=6*inch, preserveAspectRatio=True)

# Plot of Lorenz phase portrait with rho = 14
rho = 14
sol_L3 = solve_ivp(lorenz, (0, 50), [1, 1, 1], t_eval=ttlorenz, rtol=1e-9, atol=1e-12)
ax = fig.add_subplot(111, projection='3d')
ax.plot(sol_L3.y[0], sol_L3.y[1], sol_L3.y[2], color='green', lw=0.8, label='[1, 1, 1]')
ax.set_title("Lorenz Phase Portrait")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
fig.savefig("lorenz_rho14.png", dpi=300, bbox_inches="tight")
C.drawImage("lorenz_rho14.png", 30*inch, 18*inch, width=5*inch, height=6*inch, preserveAspectRatio=True)

C.save()
os.startfile(str(output_path))
