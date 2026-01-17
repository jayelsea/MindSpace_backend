from django.contrib import admin
from .models import Apunte


@admin.register(Apunte)
class ApunteAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'tema', 'prioridad', 'es_favorito', 'usuario', 'activo', 'fecha_creacion']
    list_filter = ['prioridad', 'es_favorito', 'activo', 'fecha_creacion', 'tema__materia']
    search_fields = ['titulo', 'contenido', 'etiquetas']
    readonly_fields = ['usuario', 'fecha_creacion', 'fecha_actualizacion']
    
    fieldsets = (
        ('Información básica', {
            'fields': ('titulo', 'tema', 'contenido')
        }),
        ('Clasificación', {
            'fields': ('etiquetas', 'prioridad', 'es_favorito')
        }),
        ('Archivo', {
            'fields': ('archivo_url',)
        }),
        ('Metadata', {
            'fields': ('usuario', 'activo', 'fecha_creacion', 'fecha_actualizacion'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        """Filtrar por usuario si no es superusuario"""
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(usuario=request.user)
