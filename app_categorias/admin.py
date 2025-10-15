from django.contrib import admin
from .models import Categoria  # Importa el modelo Categoria en lugar de Estudiante

admin.site.register(Categoria)  # Registra el modelo Categoria en el panel de administración