from django.contrib import admin
from .models import Tema


@admin.register(Tema)
class TemaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'materia', 'orden', 'completado', 'porcentaje_avance', 'usuario', 'activo', 'fecha_creacion']
    list_filter = ['completado', 'activo', 'materia', 'fecha_creacion', 'usuario']
    search_fields = ['titulo', 'descripcion', 'materia__nombre', 'usuario__username']
    list_editable = ['orden', 'completado', 'activo']
    readonly_fields = ['fecha_creacion', 'fecha_actualizacion', 'fecha_completado', 'usuario']
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('titulo', 'descripcion', 'orden')
        }),
        ('Relación', {
            'fields': ('materia', 'usuario')
        }),
        ('Contenido', {
            'fields': ('contenido', 'recursos_url'),
            'classes': ('collapse',)
        }),
        ('Progreso', {
            'fields': ('completado', 'porcentaje_avance', 'fecha_completado')
        }),
        ('Estado', {
            'fields': ('activo',)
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
    
    def save_model(self, request, obj, form, change):
        if not change:  # Si es un nuevo objeto
            if not obj.usuario_id:
                obj.usuario = obj.materia.usuario
        super().save_model(request, obj, form, change)
