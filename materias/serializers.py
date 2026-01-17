from rest_framework import serializers
from .models import Materia


class MateriaSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Materia"""
    
    usuario_username = serializers.CharField(source='usuario.username', read_only=True)
    
    class Meta:
        model = Materia
        fields = [
            'id',
            'nombre',
            'codigo',
            'descripcion',
            'profesor',
            'creditos',
            'semestre',
            'color',
            'usuario',
            'usuario_username',
            'fecha_creacion',
            'fecha_actualizacion',
            'activo'
        ]
        read_only_fields = ['id', 'usuario', 'usuario_username', 'fecha_creacion', 'fecha_actualizacion']
    
    def validate_nombre(self, value):
        """Validar que el nombre no esté vacío"""
        if not value or value.strip() == '':
            raise serializers.ValidationError("El nombre de la materia es requerido.")
        return value.strip()
    
    def validate_creditos(self, value):
        """Validar que los créditos sean un número positivo"""
        if value < 0:
            raise serializers.ValidationError("Los créditos no pueden ser negativos.")
        if value > 20:
            raise serializers.ValidationError("Los créditos no pueden ser mayores a 20.")
        return value
    
    def validate_color(self, value):
        """Validar formato de color hexadecimal"""
        if value and not value.startswith('#'):
            value = f"#{value}"
        if value and len(value) not in [4, 7]:  # #FFF o #FFFFFF
            raise serializers.ValidationError("Color debe estar en formato hexadecimal (#FFFFFF).")
        return value


class MateriaCreateSerializer(serializers.ModelSerializer):
    """Serializer para crear materias (sin campo usuario en el request)"""
    
    class Meta:
        model = Materia
        fields = [
            'nombre',
            'codigo',
            'descripcion',
            'profesor',
            'creditos',
            'semestre',
            'color',
            'activo'
        ]
    
    def validate_nombre(self, value):
        if not value or value.strip() == '':
            raise serializers.ValidationError("El nombre de la materia es requerido.")
        return value.strip()
    
    def validate_creditos(self, value):
        if value < 0:
            raise serializers.ValidationError("Los créditos no pueden ser negativos.")
        if value > 20:
            raise serializers.ValidationError("Los créditos no pueden ser mayores a 20.")
        return value
    
    def validate_color(self, value):
        if value and not value.startswith('#'):
            value = f"#{value}"
        if value and len(value) not in [4, 7]:
            raise serializers.ValidationError("Color debe estar en formato hexadecimal (#FFFFFF).")
        return value
