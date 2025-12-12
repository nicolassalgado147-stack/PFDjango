from django.views import View
from django.shortcuts import render
from django.core.mail import EmailMessage
from django.template.loader import get_template
import pdfkit
from PyPDF2 import PdfReader, PdfWriter
from io import BytesIO
from .models import Estudiante

class EnviarPDFView(View):
    template_name = 'estudiante/enviar_pdf.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        email_destino = request.POST.get('email')
        password_pdf = request.POST.get('password')

        # 1. Cargar plantilla PDF
        template = get_template('estudiante/estudiante_list_pdf.html')
        estudiantes = Estudiante.objects.all()
        html = template.render({'estudiantes': estudiantes})

        # 2. Convertir HTML a PDF normal
        from django.conf import settings
        pdf_generado = pdfkit.from_string(html, False, configuration=settings.PDFKIT_CONFIG)


        # 3. Encriptar PDF con contraseña
        reader = PdfReader(BytesIO(pdf_generado))
        writer = PdfWriter()

        for page in reader.pages:
            writer.add_page(page)

        writer.encrypt(password_pdf)

        pdf_encriptado = BytesIO()
        writer.write(pdf_encriptado)
        pdf_encriptado.seek(0)

        # 4. Enviar correo
        correo = EmailMessage(
            subject="PDF protegido",
            body="El PDF está protegido con contraseña.",
            from_email=None,
            to=[email_destino],
        )

        correo.attach("estudiantes_protegido.pdf", pdf_encriptado.read(), "application/pdf")
        correo.send()

        return render(request, self.template_name, {
            'mensaje': "PDF enviado correctamente y protegido."
        })
