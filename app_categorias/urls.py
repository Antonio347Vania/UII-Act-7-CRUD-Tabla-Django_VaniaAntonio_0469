from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_categorias, name='listar_categorias'),  # Cambia 'index' por 'listar_categorias'
    path('<int:categoria_id>/', views.ver_categoria, name='ver_categoria'),
    path('agregar/', views.agregar_categoria, name='agregar_categoria'),
    path('editar/<int:categoria_id>/', views.editar_categoria, name='editar_categoria'),
    path('borrar/<int:categoria_id>/', views.borrar_categoria, name='borrar_categoria'),
]