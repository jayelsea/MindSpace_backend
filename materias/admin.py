from django.contrib import admin
from .models import Materia


@admin.register(Materia)
class MateriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'codigo', 'profesor', 'creditos', 'semestre', 'usuario', 'activo', 'fecha_creacion']
    list_filter = ['activo', 'semestre', 'fecha_creacion', 'usuario']
    search_fields = ['nombre', 'codigo', 'profesor', 'usuario__username']
    list_editable = ['activo']
    readonly_fields = ['fecha_creacion', 'fecha_actualizacion']
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('nombre', 'codigo', 'descripcion')
        }),
        ('Detalles Académicos', {
            'fields': ('profesor', 'creditos', 'semestre', 'color')
        }),
        ('Usuario y Estado', {
            'fields': ('usuario', 'activo')
        }),
        ('Auditoría', {
            'fields': ('fecha_creacion', 'fecha_actualizacion'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(usuario=request.user)
