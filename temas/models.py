from django.db import models
from django.contrib.auth.models import User
from materias.models import Materia


class Tema(models.Model):
    """Modelo para los temas/unidades de cada materia"""
    
    titulo = models.CharField(max_length=300, verbose_name="Título del tema")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")
    orden = models.PositiveIntegerField(default=0, verbose_name="Orden", help_text="Orden de aparición del tema")
    
    # Relación con materia
    materia = models.ForeignKey(
        Materia,
        on_delete=models.CASCADE,
        related_name='temas',
        verbose_name="Materia"
    )
    
    # Campos de contenido
    contenido = models.TextField(blank=True, null=True, verbose_name="Contenido/Notas")
    recursos_url = models.URLField(blank=True, null=True, verbose_name="URL de recursos", max_length=500)
    
    # Estado de avance
    completado = models.BooleanField(default=False, verbose_name="Completado")
    porcentaje_avance = models.PositiveIntegerField(
        default=0, 
        verbose_name="Porcentaje de avance",
        help_text="Porcentaje de 0 a 100"
    )
    
    # Relación con el usuario (heredado de materia, pero útil para queries)
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='temas',
        verbose_name="Usuario"
    )
    
    # Campos de auditoría
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Última actualización")
    fecha_completado = models.DateTimeField(blank=True, null=True, verbose_name="Fecha de completado")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    
    class Meta:
        verbose_name = "Tema"
        verbose_name_plural = "Temas"
        ordering = ['materia', 'orden', 'fecha_creacion']
        indexes = [
            models.Index(fields=['materia', 'activo']),
            models.Index(fields=['usuario', 'completado']),
            models.Index(fields=['orden']),
        ]
        unique_together = [['materia', 'orden']]
    
    def __str__(self):
        return f"{self.materia.nombre} - {self.titulo}"
    
    def save(self, *args, **kwargs):
        # Asignar automáticamente el usuario de la materia
        if not self.usuario_id:
            self.usuario = self.materia.usuario
        
        # Actualizar fecha de completado
        if self.completado and not self.fecha_completado:
            from django.utils import timezone
            self.fecha_completado = timezone.now()
        elif not self.completado:
            self.fecha_completado = None
        
        super().save(*args, **kwargs)
