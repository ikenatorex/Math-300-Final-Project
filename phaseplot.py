from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from pathlib import Path
import os

output_path = Path.home() / "Downloads" / "poster_36X48inch.pdf"

custom_size = (36 * inch, 48 * inch)
C = canvas.Canvas(str(output_path), pagesize = custom_size)

C.setFont("Helvetica-Bold", 72)
C.drawString(2*inch, 46*inch, "Portraits of Motion: Phase Portraits of Nonlinear ODE Systems")

C.save()
os.startfile(str(output_path))
