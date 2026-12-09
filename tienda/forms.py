from django import forms
from .models import Categoria, Producto, Cliente


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre', 'descripcion']
        labels = {'nombre': 'Nombre de la categoría', 'descripcion': 'Descripción'}
        help_texts = {
            'nombre': 'Ej. Abarrotes, Lácteos, Bebidas.',
            'descripcion': 'Opcional. Explica qué tipo de productos incluye.',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la categoría'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Descripción (opcional)'}),
        }


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'stock', 'categoria', 'activo']
        labels = {
            'nombre': 'Nombre del producto', 'descripcion': 'Descripción', 'precio': 'Precio (MXN)',
            'stock': 'Existencias', 'categoria': 'Categoría', 'activo': 'Producto activo',
        }
        help_texts = {
            'nombre': 'Ej. Frijol negro 1 kg.',
            'descripcion': 'Opcional. Marca, presentación u otros detalles.',
            'precio': 'Precio de venta en pesos, con centavos. Ej. 24.50',
            'stock': 'Piezas disponibles en la tienda.',
            'categoria': 'Elige la sección donde se mostrará.',
            'activo': 'Si lo desmarcas, no aparecerá en la página de inicio.',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'precio': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'categoria': forms.Select(attrs={'class': 'form-control'}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nombre', 'email', 'telefono', 'direccion']
        labels = {
            'nombre': 'Nombre completo', 'email': 'Correo electrónico',
            'telefono': 'Teléfono', 'direccion': 'Dirección',
        }
        help_texts = {
            'nombre': 'Nombre y apellidos del cliente.',
            'email': 'Ej. nombre@correo.com',
            'telefono': 'A 10 dígitos, sin espacios. Ej. 5512345678',
            'direccion': 'Calle, número y colonia.',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'inputmode': 'tel'}),
            'direccion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
