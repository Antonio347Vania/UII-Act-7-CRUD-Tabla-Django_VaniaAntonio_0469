from django.db import models

class Categoria(models.Model):
    categoria_id = models.AutoField(primary_key=True)
    nombre_categoria = models.CharField(max_length=100, unique=True)
    departamento = models.CharField(max_length=100)
    es_perecedero = models.BooleanField(default=False)
    impuesto_aplicable = models.DecimalField(max_digits=5, decimal_places=2)
    descripcion_categoria = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'Categoría: {self.nombre_categoria} ({self.departamento})'