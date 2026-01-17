from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404

from .models import Materia
from .serializers import MateriaSerializer, MateriaCreateSerializer


class MateriaViewSet(viewsets.ModelViewSet):
    """
    ViewSet para CRUD completo de Materias
    
    GET /api/materias/ - Listar materias del usuario
    POST /api/materias/ - Crear nueva materia
    GET /api/materias/{id}/ - Obtener una materia
    PUT /api/materias/{id}/ - Actualizar materia completamente
    PATCH /api/materias/{id}/ - Actualizar materia parcialmente
    DELETE /api/materias/{id}/ - Eliminar materia
    """
    
    permission_classes = [IsAuthenticated]
    serializer_class = MateriaSerializer
    
    def get_queryset(self):
        """
        Retorna solo las materias del usuario autenticado.
        Opcionalmente filtra por activo=True si se pasa el parámetro ?activo=true
        """
        queryset = Materia.objects.filter(usuario=self.request.user)
        
        # Filtro opcional por estado activo
        activo = self.request.query_params.get('activo', None)
        if activo is not None:
            if activo.lower() == 'true':
                queryset = queryset.filter(activo=True)
            elif activo.lower() == 'false':
                queryset = queryset.filter(activo=False)
        
        # Filtro opcional por semestre
        semestre = self.request.query_params.get('semestre', None)
        if semestre:
            queryset = queryset.filter(semestre__icontains=semestre)
        
        return queryset
    
    def get_serializer_class(self):
        """Usar serializer diferente para creación"""
        if self.action == 'create':
            return MateriaCreateSerializer
        return MateriaSerializer
    
    def create(self, request, *args, **kwargs):
        """Crear una nueva materia asignándola al usuario autenticado"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Asignar el usuario autenticado
        materia = serializer.save(usuario=request.user)
        
        # Responder con el serializer completo
        response_serializer = MateriaSerializer(materia)
        
        return Response(
            {
                'message': 'Materia creada exitosamente',
                'materia': response_serializer.data
            },
            status=status.HTTP_201_CREATED
        )
    
    def retrieve(self, request, *args, **kwargs):
        """Obtener una materia específica"""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
    def update(self, request, *args, **kwargs):
        """Actualizar una materia completamente (PUT)"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        return Response({
            'message': 'Materia actualizada exitosamente',
            'materia': serializer.data
        })
    
    def partial_update(self, request, *args, **kwargs):
        """Actualizar una materia parcialmente (PATCH)"""
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """Eliminar una materia (soft delete - marca como inactivo)"""
        instance = self.get_object()
        
        # Soft delete - solo marcar como inactivo
        instance.activo = False
        instance.save()
        
        return Response(
            {
                'message': 'Materia eliminada exitosamente',
                'id': instance.id
            },
            status=status.HTTP_200_OK
        )
    
    @action(detail=True, methods=['post'])
    def restaurar(self, request, pk=None):
        """Restaurar una materia eliminada (soft delete)"""
        materia = self.get_object()
        materia.activo = True
        materia.save()
        
        serializer = self.get_serializer(materia)
        return Response({
            'message': 'Materia restaurada exitosamente',
            'materia': serializer.data
        })
    
    @action(detail=True, methods=['delete'])
    def eliminar_permanente(self, request, pk=None):
        """Eliminar permanentemente una materia de la base de datos"""
        materia = self.get_object()
        materia_nombre = materia.nombre
        materia.delete()
        
        return Response(
            {
                'message': f'Materia "{materia_nombre}" eliminada permanentemente'
            },
            status=status.HTTP_200_OK
        )
    
    @action(detail=False, methods=['get'])
    def estadisticas(self, request):
        """Obtener estadísticas de las materias del usuario"""
        materias = self.get_queryset()
        
        total = materias.count()
        activas = materias.filter(activo=True).count()
        inactivas = materias.filter(activo=False).count()
        total_creditos = sum(materia.creditos for materia in materias.filter(activo=True))
        
        # Agrupar por semestre
        semestres = {}
        for materia in materias.filter(activo=True):
            sem = materia.semestre or 'Sin semestre'
            if sem not in semestres:
                semestres[sem] = 0
            semestres[sem] += 1
        
        return Response({
            'total': total,
            'activas': activas,
            'inactivas': inactivas,
            'total_creditos': total_creditos,
            'por_semestre': semestres
        })
