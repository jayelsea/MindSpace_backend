from django.db import models
from django.contrib.auth.models import User


class Materia(models.Model):
    """Modelo para las materias académicas del usuario"""
    
    nombre = models.CharField(max_length=200, verbose_name="Nombre de la materia")
    codigo = models.CharField(max_length=50, blank=True, null=True, verbose_name="Código")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")
    profesor = models.CharField(max_length=200, blank=True, null=True, verbose_name="Profesor")
    creditos = models.PositiveIntegerField(default=0, verbose_name="Créditos")
    semestre = models.CharField(max_length=50, blank=True, null=True, verbose_name="Semestre")
    
    # Color para identificación visual en el frontend
    color = models.CharField(
        max_length=7, 
        default="#3B82F6",
        help_text="Color en formato hexadecimal (ej: #3B82F6)",
        verbose_name="Color"
    )
    
    # Relación con el usuario
    usuario = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='materias',
        verbose_name="Usuario"
    )
    
    # Campos de auditoría
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Última actualización")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    
    class Meta:
        verbose_name = "Materia"
        verbose_name_plural = "Materias"
        ordering = ['-fecha_creacion']
        indexes = [
            models.Index(fields=['usuario', 'activo']),
            models.Index(fields=['codigo']),
        ]
    
    def __str__(self):
        return f"{self.codigo} - {self.nombre}" if self.codigo else self.nombre
