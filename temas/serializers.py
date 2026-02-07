from rest_framework import serializers
from .models import Tema
from materias.models import Materia


class TemaSerializer(serializers.ModelSerializer):
    """Serializer completo para el modelo Tema"""
    
    materia_nombre = serializers.CharField(source='materia.nombre', read_only=True)
    materia_codigo = serializers.CharField(source='materia.codigo', read_only=True)
    usuario_username = serializers.CharField(source='usuario.username', read_only=True)
    
    class Meta:
        model = Tema
        fields = [
            'id',
            'titulo',
            'descripcion',
            'orden',
            'materia',
            'materia_nombre',
            'materia_codigo',
            'contenido',
            'recursos_url',
            'completado',
            'porcentaje_avance',
            'usuario',
            'usuario_username',
            'fecha_creacion',
            'fecha_actualizacion',
            'fecha_completado',
            'activo'
        ]
        read_only_fields = ['id', 'usuario', 'usuario_username', 'fecha_creacion', 
                           'fecha_actualizacion', 'fecha_completado', 'materia_nombre', 
                           'materia_codigo']
    
    def validate_titulo(self, value):
        """Validar que el título no esté vacío"""
        if not value or value.strip() == '':
            raise serializers.ValidationError("El título del tema es requerido.")
        return value.strip()
    
    def validate_porcentaje_avance(self, value):
        """Validar que el porcentaje esté entre 0 y 100"""
        if value < 0 or value > 100:
            raise serializers.ValidationError("El porcentaje debe estar entre 0 y 100.")
        return value
    
    def validate_materia(self, value):
        """Validar que la materia pertenezca al usuario autenticado"""
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            if value.usuario != request.user:
                raise serializers.ValidationError("No tienes permiso para crear temas en esta materia.")
        return value


class TemaCreateSerializer(serializers.ModelSerializer):
    """Serializer para crear temas (sin campos de solo lectura)"""
    
    class Meta:
        model = Tema
        fields = [
            'titulo',
            'descripcion',
            'orden',
            'materia',
            'contenido',
            'recursos_url',
            'completado',
            'porcentaje_avance',
            'activo'
        ]
    
    def validate_titulo(self, value):
        if not value or value.strip() == '':
            raise serializers.ValidationError("El título del tema es requerido.")
        return value.strip()
    
    def validate_porcentaje_avance(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError("El porcentaje debe estar entre 0 y 100.")
        return value
    
    def validate_materia(self, value):
        """Validar que la materia pertenezca al usuario autenticado"""
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            if value.usuario != request.user:
                raise serializers.ValidationError(
                    f"No tienes permiso para crear temas en esta materia. Usuario de la materia: {value.usuario}, usuario autenticado: {request.user}."
                )
        return value


class TemaListSerializer(serializers.ModelSerializer):
    """Serializer simplificado para listar temas"""
    
    materia_nombre = serializers.CharField(source='materia.nombre', read_only=True)
    
    class Meta:
        model = Tema
        fields = [
            'id',
            'titulo',
            'orden',
            'materia',
            'materia_nombre',
            'completado',
            'porcentaje_avance',
            'fecha_creacion',
            'activo'
        ]
