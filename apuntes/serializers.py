from rest_framework import serializers
from .models import Apunte
from temas.models import Tema


class ApunteSerializer(serializers.ModelSerializer):
    """Serializer completo para el modelo Apunte"""
    
    tema_titulo = serializers.CharField(source='tema.titulo', read_only=True)
    materia_nombre = serializers.CharField(source='tema.materia.nombre', read_only=True)
    materia_id = serializers.IntegerField(source='tema.materia.id', read_only=True)
    usuario_username = serializers.CharField(source='usuario.username', read_only=True)
    etiquetas_list = serializers.SerializerMethodField()
    
    class Meta:
        model = Apunte
        fields = [
            'id',
            'titulo',
            'contenido',
            'tema',
            'tema_titulo',
            'materia_id',
            'materia_nombre',
            'etiquetas',
            'etiquetas_list',
            'prioridad',
            'archivo_url',
            'es_favorito',
            'usuario',
            'usuario_username',
            'fecha_creacion',
            'fecha_actualizacion',
            'activo'
        ]
        read_only_fields = ['id', 'usuario', 'usuario_username', 'fecha_creacion', 
                           'fecha_actualizacion', 'tema_titulo', 'materia_nombre',
                           'materia_id', 'etiquetas_list']
    
    def get_etiquetas_list(self, obj):
        """Retorna las etiquetas como lista"""
        return obj.get_etiquetas_list()
    
    def validate_titulo(self, value):
        """Validar que el título no esté vacío"""
        if not value or value.strip() == '':
            raise serializers.ValidationError("El título del apunte es requerido.")
        return value.strip()
    
    def validate_contenido(self, value):
        """Validar que el contenido no esté vacío"""
        if not value or value.strip() == '':
            raise serializers.ValidationError("El contenido del apunte es requerido.")
        return value.strip()
    
    def validate_tema(self, value):
        """Validar que el tema pertenezca al usuario autenticado"""
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            if value.usuario != request.user:
                raise serializers.ValidationError("No tienes permiso para crear apuntes en este tema.")
        return value


class ApunteCreateSerializer(serializers.ModelSerializer):
    """Serializer para crear apuntes"""
    
    class Meta:
        model = Apunte
        fields = [
            'titulo',
            'contenido',
            'tema',
            'etiquetas',
            'prioridad',
            'archivo_url',
            'es_favorito',
            'activo'
        ]
    
    def validate_titulo(self, value):
        if not value or value.strip() == '':
            raise serializers.ValidationError("El título del apunte es requerido.")
        return value.strip()
    
    def validate_contenido(self, value):
        if not value or value.strip() == '':
            raise serializers.ValidationError("El contenido del apunte es requerido.")
        return value.strip()
    
    def validate_tema(self, value):
        """Validar que el tema pertenezca al usuario autenticado"""
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            if value.usuario != request.user:
                raise serializers.ValidationError("No tienes permiso para crear apuntes en este tema.")
        return value


class ApunteListSerializer(serializers.ModelSerializer):
    """Serializer simplificado para listar apuntes"""
    
    tema_titulo = serializers.CharField(source='tema.titulo', read_only=True)
    materia_nombre = serializers.CharField(source='tema.materia.nombre', read_only=True)
    etiquetas_list = serializers.SerializerMethodField()
    
    class Meta:
        model = Apunte
        fields = [
            'id',
            'titulo',
            'contenido',
            'tema',
            'tema_titulo',
            'materia_nombre',
            'etiquetas_list',
            'prioridad',
            'es_favorito',
            'fecha_creacion',
            'fecha_actualizacion',
            'activo'
        ]
    
    def get_etiquetas_list(self, obj):
        return obj.get_etiquetas_list()
