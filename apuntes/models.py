from django.db import models
from django.contrib.auth.models import User
from temas.models import Tema


class Apunte(models.Model):
    """Modelo para los apuntes de cada tema"""
    
    titulo = models.CharField(max_length=300, verbose_name="Título del apunte")
    contenido = models.TextField(verbose_name="Contenido del apunte")
    
    # Relación con tema
    tema = models.ForeignKey(
        Tema,
        on_delete=models.CASCADE,
        related_name='apuntes',
        verbose_name="Tema"
    )
    
    # Campos adicionales
    etiquetas = models.CharField(
        max_length=500, 
        blank=True, 
        null=True,
        verbose_name="Etiquetas",
        help_text="Etiquetas separadas por comas (ej: importante, examen, repaso)"
    )
    
    # Prioridad o importancia
    PRIORIDAD_CHOICES = [
        ('baja', 'Baja'),
        ('media', 'Media'),
        ('alta', 'Alta'),
    ]
    prioridad = models.CharField(
        max_length=10,
        choices=PRIORIDAD_CHOICES,
        default='media',
        verbose_name="Prioridad"
    )
    
    # Archivos adjuntos (URL o ruta)
    archivo_url = models.URLField(
        blank=True, 
        null=True, 
        verbose_name="URL del archivo adjunto",
        max_length=500
    )
    
    # Favorito
    es_favorito = models.BooleanField(default=False, verbose_name="Favorito")
    
    # Relación con el usuario (heredado de tema, pero útil para queries)
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='apuntes',
        verbose_name="Usuario"
    )
    
    # Campos de auditoría
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Última actualización")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    
    class Meta:
        verbose_name = "Apunte"
        verbose_name_plural = "Apuntes"
        ordering = ['-es_favorito', '-fecha_actualizacion']
        indexes = [
            models.Index(fields=['tema', 'activo']),
            models.Index(fields=['usuario', 'es_favorito']),
            models.Index(fields=['prioridad']),
            models.Index(fields=['-fecha_actualizacion']),
        ]
    
    def __str__(self):
        return f"{self.tema.titulo} - {self.titulo}"
    
    def save(self, *args, **kwargs):
        # Asignar automáticamente el usuario del tema
        if not self.usuario_id:
            self.usuario = self.tema.usuario
        super().save(*args, **kwargs)
    
    def get_etiquetas_list(self):
        """Retorna las etiquetas como lista"""
        if self.etiquetas:
            return [tag.strip() for tag in self.etiquetas.split(',') if tag.strip()]
        return []
