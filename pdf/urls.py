from django.urls import path
from . import views

urlpatterns = [
    path('reporte/<int:id>/', views.reporte_usuario_pdf, name='reporte_pdf'),
    path('dashboard/', views.dashboard_pdf, name='dashboard_pdf'),
    path('enviar/<int:id>/', views.enviar_pdf_email, name='enviar_pdf'),
]

