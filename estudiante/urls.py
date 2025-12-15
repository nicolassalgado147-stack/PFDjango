from django.urls import path
from . import views

app_name = 'estudiante'

urlpatterns = [
    # Esta es la única vista que existe en tu views.py y funciona.
    path('', views.EnviarPDFView.as_view(), name='enviar_pdf'), 
    
    # ESTAS LÍNEAS DAN ERROR. LAS COMENTAMOS TEMPORALMENTE:
    # path('nuevo/', views.EstudianteCreateView.as_view(), name='nuevo'),
    # path('borrar/<int:pk>/', views.EstudianteDeleteView.as_view(), name='borrar'),
]
