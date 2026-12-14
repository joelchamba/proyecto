from django.contrib import admin
from .models import Cultivo
@admin.register(Cultivo)
class CultivoAdmin(admin.ModelAdmin):
 list_display=("nombre","categoria","usuario","fecha_siembra","creado_en")
 list_filter=("categoria","fecha_siembra")
 search_fields=("nombre","usuario__username")
