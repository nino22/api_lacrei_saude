from django.urls import path
from . import views

urlpatterns = [

    # Profissionais
    path(
        'profissionais/',
        views.cadastrarProfissionaisDeSaude
    ),

    path(
        'profissionais/<int:id>/',
        views.editarProfissionaisDeSaude
    ),

    # Consultas
    path(
        'consultas/',
        views.cadastrarConsultasMedicas
    ),

    path(
        'consultas/<int:id>/',
        views.editarConsultasMedicas
    ),

]