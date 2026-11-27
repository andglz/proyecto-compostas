from django.contrib import admin
from .models import Consejo

@admin.register(Consejo)
class ConsejoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "fecha_creacion")
    search_fields = ("titulo", "contenido")
