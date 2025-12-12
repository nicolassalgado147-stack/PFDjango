from django.http import HttpResponse
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from estudiante.models import Estudiante  # ajusta tu modelo

def reporte_usuario_pdf(request, id):
    try:
        user = Estudiante.objects.get(id=id)
    except Estudiante.DoesNotExist:
        return HttpResponse("Usuario no encontrado", status=404)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="reporte-{user.id}.pdf"'

    p = canvas.Canvas(response, pagesize=letter)

    p.setFont("Helvetica-Bold", 20)
    p.drawString(200, 750, "Reporte del Usuario")

    p.setFont("Helvetica", 12)
    p.drawString(50, 700, f"Nombre: {user.nombre}")
    p.drawString(50, 680, f"Correo: {user.correo}")
    p.drawString(50, 660, f"ID: {user.id}")

    p.drawString(50, 630, "Información adicional del estudiante...")
    
    p.showPage()
    p.save()

    return response

from django.http import HttpResponse
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from estudiante.models import Estudiante

def dashboard_pdf(request):
    total = Estudiante.objects.count()

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="dashboard.pdf"'

    p = canvas.Canvas(response, pagesize=letter)

    p.setFont("Helvetica-Bold", 22)
    p.drawString(200, 750, "Dashboard del Sistema")

    p.setFont("Helvetica", 14)
    p.drawString(50, 700, f"Total de estudiantes: {total}")

    p.drawString(50, 670, "Más datos estadísticos si quieres...")

    p.showPage()
    p.save()

    return response

from django.http import HttpResponse
from django.core.mail import EmailMessage
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from io import BytesIO
from estudiante.models import Estudiante

def enviar_pdf_email(request, id):
    correo_destino = request.GET.get("email")  # ?email=correo@gmail.com

    if not correo_destino:
        return HttpResponse("Debes enviar un correo en la URL. Ejemplo: /pdf/enviar/1/?email=ejemplo@gmail.com")

    try:
        user = Estudiante.objects.get(id=id)
    except Estudiante.DoesNotExist:
        return HttpResponse("Usuario no encontrado", status=404)

    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)

    p.drawString(50, 750, "Reporte del Usuario")
    p.drawString(50, 700, f"Nombre: {user.nombre}")
    p.drawString(50, 680, f"Correo: {user.correo}")
    p.drawString(50, 660, f"ID: {user.id}")

    p.showPage()
    p.save()

    buffer.seek(0)
    pdf_data = buffer.getvalue()

    email = EmailMessage(
        subject="Reporte en PDF",
        body=f"Hola, este es el informe del estudiante {user.nombre}",
        from_email="TU_CORREO@gmail.com",
        to=[correo_destino],
    )

    email.attach(f"reporte-{user.id}.pdf", pdf_data, "application/pdf")
    email.send()

    return HttpResponse(f"PDF enviado correctamente a {correo_destino}")

from django.http import HttpResponse
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from estudiante.models import Estudiante
from io import BytesIO

def reporte_usuario_por_email(request, correo):
    try:
        user = Estudiante.objects.get(email=correo)
    except Estudiante.DoesNotExist:
        return HttpResponse("Usuario no encontrado", status=404)

    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)

    p.setFont("Helvetica-Bold", 20)
    p.drawString(200, 750, "Reporte del Usuario (Por Email)")

    p.setFont("Helvetica", 12)
    p.drawString(50, 700, f"Nombre: {user.nombre}")
    p.drawString(50, 680, f"Email: {user.email}")
    p.drawString(50, 660, f"ID: {user.id}")

    p.showPage()
    p.save()

    buffer.seek(0)
    pdf = buffer.getvalue()

    return HttpResponse(pdf, content_type="application/pdf")




