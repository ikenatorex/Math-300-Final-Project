from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
import os

custom_size = (36 * inch, 48 * inch)
C = canvas.Canvas('poster_36X48inch.pdf', pagesize = custom_size)

C.setFont("Helvetica-Bold", 72)
C.drawString(2*inch, 44*inch, "36 X 48 poster header")

C.save()
os.startfile('poster_36X48inch.pdf')
