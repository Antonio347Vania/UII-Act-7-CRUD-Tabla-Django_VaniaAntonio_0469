from django.shortcuts import render, redirect, get_object_or_404
from .models import Categoria  # Importa el modelo Categoria

# Listar categorías
def listar_categorias(request):
    categorias = Categoria.objects.all().order_by('nombre_categoria') # Se ordenan por nombre
    return render(request, 'listar_categorias.html', {'categorias': categorias})

# Ver detalle de una categoría
def ver_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, categoria_id=categoria_id)
    return render(request, 'ver_categoria.html', {'categoria': categoria})

# Agregar categoría
def agregar_categoria(request):
    if request.method == 'POST':
        nombre_categoria = request.POST['nombre_categoria']
        departamento = request.POST['departamento']
        es_perecedero = request.POST.get('es_perecedero') == 'on' # Los checkboxes devuelven 'on' o nada
        impuesto_aplicable = request.POST['impuesto_aplicable']
        descripcion_categoria = request.POST.get('descripcion_categoria', '') # Usa .get para campos opcionales

        Categoria.objects.create(
            nombre_categoria=nombre_categoria,
            departamento=departamento,
            es_perecedero=es_perecedero,
            impuesto_aplicable=impuesto_aplicable,
            descripcion_categoria=descripcion_categoria
        )
        return redirect('listar_categorias') # Redirige a la lista de categorías
    return render(request, 'agregar_categoria.html')

# Editar categoría
def editar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, categoria_id=categoria_id)
    if request.method == 'POST':
        categoria.nombre_categoria = request.POST['nombre_categoria']
        categoria.departamento = request.POST['departamento']
        categoria.es_perecedero = request.POST.get('es_perecedero') == 'on'
        categoria.impuesto_aplicable = request.POST['impuesto_aplicable']
        categoria.descripcion_categoria = request.POST.get('descripcion_categoria', '')
        categoria.save()
        return redirect('listar_categorias')
    return render(request, 'editar_categoria.html', {'categoria': categoria})

# Borrar categoría
def borrar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, categoria_id=categoria_id)
    if request.method == 'POST':
        categoria.delete()
        return redirect('listar_categorias')
    return render(request, 'borrar_categoria.html', {'categoria': categoria})