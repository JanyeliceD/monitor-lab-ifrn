from django.urls import path
from . import views

urlpatterns = [
    path("", views.lista_aulas, name="lista_aulas"),
    path("nova/", views.criar_aula, name="criar_aula"),
    path("<int:pk>/", views.detalhe_aula, name="detalhe_aula")
]