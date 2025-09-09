from django.contrib import admin
from .models import *
# Register your models here.
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    #columnas que se mostraran en el admin
    list_display = ('nombre', 'correo', 'telefono')
    #habilitacion de barra de busqueda por nombre y correo
    search_fields = ('nombre ', 'correo')
    