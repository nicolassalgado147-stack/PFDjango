from django.urls import path
from . import views

app_name = 'estudiante'

urlpatterns = [
    path('', views.EstudianteListView.as_view(), name='listar'),
    path('nuevo/', views.EstudianteCreateView.as_view(), name='nuevo'),
    path('borrar/<int:pk>/', views.EstudianteDeleteView.as_view(), name='borrar'),
    path('enviar_pdf/', views.enviar_pdf, name='enviar_pdf'),
]
