from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from pathlib import Path
import os

output_path = Path.home() / "Downloads" / "poster_36X48inch.pdf"

custom_size = (36 * inch, 48 * inch)
C = canvas.Canvas(str(output_path), pagesize = custom_size)

C.setFont("Helvetica-Bold", 72)
C.drawString(2*inch, 46*inch, "Portraits of Motion: Phase Portraits of Nonlinear ODE Systems")

C.rect(2*inch,38*inch,5*inch,6*inch, fill=0)
C.rect(2*inch,30*inch,5*inch,6*inch, fill=0)

C.rect(12*inch,38*inch,5*inch,6*inch, fill=0)
C.rect(12*inch,30*inch,5*inch,6*inch, fill=0)

C.rect(22*inch,38*inch,5*inch,6*inch, fill=0)
C.rect(22*inch,30*inch,5*inch,6*inch, fill=0)

C.save()
os.startfile(str(output_path))
