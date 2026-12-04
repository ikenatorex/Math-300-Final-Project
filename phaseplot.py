from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
import os

custom_size = (36 * inch, 48 * inch)
C = canvas.Canvas('poster_36X48inch.pdf', pagesize = custom_size)

C.setFont("Helvetica-Bold", 72)
C.drawString(2*inch, 46*inch, "Portraits of Motion: Phase Portraits of Nonlinear ODE Systems")

C.save()
os.startfile('poster_36X48inch.pdf')
