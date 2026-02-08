from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from django.conf import settings

from .models import Tema
from .serializers import TemaSerializer, TemaCreateSerializer, TemaListSerializer
from materias.models import Materia
from utils.ai_service import ai_service


class TemaViewSet(viewsets.ModelViewSet):
    """
    ViewSet para CRUD completo de Temas
    ...existing code...
    """
    permission_classes = [IsAuthenticated]

    # ...existing methods...

    @action(detail=True, methods=['post'])
    def fichas(self, request, pk=None):
        """
        Generar 5 fichas de estudio relevantes del tema usando IA
        POST /api/temas/{id}/fichas/
        """
        if not settings.DEEPSEEK_API_KEY:
            return Response(
                {'error': 'La funcionalidad de IA no está configurada. Agrega DEEPSEEK_API_KEY al archivo .env'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )

        tema = self.get_object()
        try:
            # Usar título, descripción y contenido del tema
            fichas = ai_service.generar_fichas_estudio(
                titulo=tema.titulo,
                contenido=(tema.descripcion or "") + "\n" + (tema.contenido or "")
            )
            # Limitar a 5 fichas
            fichas = fichas[:5]
            return Response({
                'fichas': fichas,
                'total_fichas': len(fichas),
                'tema_id': tema.id,
                'tema_titulo': tema.titulo
            })
        except Exception as e:
            return Response(
                {'error': f'Error al generar fichas: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from django.conf import settings

from .models import Tema
from .serializers import TemaSerializer, TemaCreateSerializer, TemaListSerializer
from materias.models import Materia
from utils.ai_service import ai_service


class TemaViewSet(viewsets.ModelViewSet):
    """
    ViewSet para CRUD completo de Temas
    
    GET /api/temas/ - Listar temas del usuario
    GET /api/temas/?materia_id=1 - Listar temas de una materia específica
    POST /api/temas/ - Crear tema
    GET /api/temas/{id}/ - Obtener tema
    PUT /api/temas/{id}/ - Actualizar tema completamente
    PATCH /api/temas/{id}/ - Actualizar tema parcialmente
    DELETE /api/temas/{id}/ - Eliminar tema
    """
    
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """
        Retorna solo los temas del usuario autenticado.
        Filtra por materia si se proporciona materia_id en query params.
        """
        queryset = Tema.objects.filter(usuario=self.request.user)
        
        # Filtro por materia
        materia_id = self.request.query_params.get('materia_id', None)
        if materia_id:
            queryset = queryset.filter(materia_id=materia_id)
        
        # Filtro por estado completado
        completado = self.request.query_params.get('completado', None)
        if completado is not None:
            if completado.lower() == 'true':
                queryset = queryset.filter(completado=True)
            elif completado.lower() == 'false':
                queryset = queryset.filter(completado=False)
        
        # Filtro por activo
        activo = self.request.query_params.get('activo', None)
        if activo is not None:
            if activo.lower() == 'true':
                queryset = queryset.filter(activo=True)
            elif activo.lower() == 'false':
                queryset = queryset.filter(activo=False)
        
        return queryset.select_related('materia', 'usuario')
    
    def get_serializer_class(self):
        """Usar serializer diferente según la acción"""
        if self.action == 'create':
            return TemaCreateSerializer
        elif self.action == 'list':
            return TemaListSerializer
        return TemaSerializer
    
    def create(self, request, *args, **kwargs):
        """Crear un nuevo tema"""
        serializer = self.get_serializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        
        # El usuario se asigna automáticamente en el modelo desde la materia
        tema = serializer.save()
        
        # Responder con el serializer completo
        response_serializer = TemaSerializer(tema)
        
        return Response(
            {
                'message': 'Tema creado exitosamente',
                'tema': response_serializer.data
            },
            status=status.HTTP_201_CREATED
        )
    
    def retrieve(self, request, *args, **kwargs):
        """Obtener un tema específico"""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
    def update(self, request, *args, **kwargs):
        """Actualizar un tema completamente (PUT)"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial, context={'request': request})
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        return Response({
            'message': 'Tema actualizado exitosamente',
            'tema': serializer.data
        })
    
    def partial_update(self, request, *args, **kwargs):
        """Actualizar un tema parcialmente (PATCH)"""
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """Eliminar un tema (soft delete)"""
        instance = self.get_object()
        
        # Soft delete
        instance.activo = False
        instance.save()
        
        return Response(
            {
                'message': 'Tema eliminado exitosamente',
                'id': instance.id
            },
            status=status.HTTP_200_OK
        )
    
    @action(detail=True, methods=['post'])
    def marcar_completado(self, request, pk=None):
        """Marcar un tema como completado"""
        tema = self.get_object()
        tema.completado = True
        tema.porcentaje_avance = 100
        tema.save()
        
        serializer = self.get_serializer(tema)
        return Response({
            'message': 'Tema marcado como completado',
            'tema': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def marcar_pendiente(self, request, pk=None):
        """Marcar un tema como pendiente"""
        tema = self.get_object()
        tema.completado = False
        tema.save()
        
        serializer = self.get_serializer(tema)
        return Response({
            'message': 'Tema marcado como pendiente',
            'tema': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def restaurar(self, request, pk=None):
        """Restaurar un tema eliminado (soft delete)"""
        tema = self.get_object()
        tema.activo = True
        tema.save()
        
        serializer = self.get_serializer(tema)
        return Response({
            'message': 'Tema restaurado exitosamente',
            'tema': serializer.data
        })
    
    @action(detail=True, methods=['delete'])
    def eliminar_permanente(self, request, pk=None):
        """Eliminar permanentemente un tema"""
        tema = self.get_object()
        tema_titulo = tema.titulo
        tema.delete()
        
        return Response(
            {
                'message': f'Tema "{tema_titulo}" eliminado permanentemente'
            },
            status=status.HTTP_200_OK
        )
    
    @action(detail=False, methods=['get'])
    def por_materia(self, request):
        """Obtener temas agrupados por materia"""
        materias = Materia.objects.filter(usuario=request.user, activo=True)
        
        resultado = []
        for materia in materias:
            temas = Tema.objects.filter(materia=materia, activo=True)
            resultado.append({
                'materia_id': materia.id,
                'materia_nombre': materia.nombre,
                'materia_codigo': materia.codigo,
                'total_temas': temas.count(),
                'temas_completados': temas.filter(completado=True).count(),
                'temas': TemaListSerializer(temas, many=True).data
            })
        
        return Response(resultado)
    
    @action(detail=False, methods=['get'])
    def estadisticas(self, request):
        """Obtener estadísticas de los temas del usuario"""
        temas = self.get_queryset()
        
        total = temas.count()
        completados = temas.filter(completado=True).count()
        pendientes = temas.filter(completado=False).count()
        
        # Promedio de avance
        if total > 0:
            promedio_avance = sum(t.porcentaje_avance for t in temas) / total
        else:
            promedio_avance = 0
        
        return Response({
            'total': total,
            'completados': completados,
            'pendientes': pendientes,
            'porcentaje_completado': (completados / total * 100) if total > 0 else 0,
            'promedio_avance': round(promedio_avance, 2)
        })
    
    @action(detail=True, methods=['get'], url_path='mapa-mental')
    def mapa_mental(self, request, pk=None):
        """
        Generar mapa mental del tema usando IA
        GET /api/temas/{id}/mapa-mental/
        
        Devuelve una estructura jerárquica basada en el tema y sus apuntes
        """
        # Verificar que la API key esté configurada
        if not settings.DEEPSEEK_API_KEY:
            return Response(
                {'error': 'La funcionalidad de IA no está configurada. Agrega DEEPSEEK_API_KEY al archivo .env'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        
        tema = self.get_object()
        
        try:
            # Obtener apuntes del tema
            from apuntes.models import Apunte
            apuntes = Apunte.objects.filter(tema=tema, activo=True)
            
            # Extraer contenido de los apuntes
            apuntes_contenido = [apunte.contenido for apunte in apuntes]
            
            # Generar mapa mental usando el servicio de IA
            mapa = ai_service.generar_mapa_mental(
                titulo=tema.titulo,
                descripcion=tema.descripcion or tema.contenido or "Sin descripción",
                apuntes_contenido=apuntes_contenido
            )
            
            return Response({
                'tema_id': tema.id,
                'tema_titulo': tema.titulo,
                'materia_nombre': tema.materia.nombre,
                'mapa_mental': mapa,
                'total_apuntes': len(apuntes_contenido)
            })
        
        except Exception as e:
            return Response(
                {'error': f'Error al generar mapa mental: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
