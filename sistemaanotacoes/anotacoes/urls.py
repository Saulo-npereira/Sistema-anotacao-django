from django.urls import path
from . import views

app_name = 'anotacoes'

urlpatterns = [
    path('', views.criar_anotacao, name='criar_anotacao'),
    path('deletar/<int:id>', views.deletar, name='deletar'),
    path('editar/<int:id>', views.editar, name='editar'),
    path('login/', views.logar, name='login'),
    path('cadastrar/', views.cadastrar, name='cadastrar'),
    path('logout/', views.sair, name='logout'),
    path('configuracoes/', views.config, name='configuracoes'),
    path('alterar_usuario/', views.alterar_usuario, name='alterar_usuario'),
    path('delete_user/', views.delete_user, name='delete_user')
]
