from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from django.db.models import Q
from django.conf import settings

from .models import Apunte
from .serializers import ApunteSerializer, ApunteCreateSerializer, ApunteListSerializer
from temas.models import Tema
from utils.ai_service import ai_service


class ApunteViewSet(viewsets.ModelViewSet):
    """
    ViewSet para CRUD completo de Apuntes
    
    GET /api/apuntes/ - Listar apuntes del usuario
    GET /api/apuntes/?tema_id=1 - Listar apuntes de un tema específico
    POST /api/apuntes/ - Crear apunte
    GET /api/apuntes/{id}/ - Ver apunte
    PUT /api/apuntes/{id}/ - Editar apunte completamente
    PATCH /api/apuntes/{id}/ - Editar apunte parcialmente
    DELETE /api/apuntes/{id}/ - Eliminar apunte
    """
    
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """
        Retorna solo los apuntes del usuario autenticado.
        Filtra por tema, materia, prioridad, favoritos, búsqueda, etc.
        """
        queryset = Apunte.objects.filter(usuario=self.request.user)
        
        # Filtro por tema
        tema_id = self.request.query_params.get('tema_id', None)
        if tema_id:
            queryset = queryset.filter(tema_id=tema_id)
        
        # Filtro por materia
        materia_id = self.request.query_params.get('materia_id', None)
        if materia_id:
            queryset = queryset.filter(tema__materia_id=materia_id)
        
        # Filtro por prioridad
        prioridad = self.request.query_params.get('prioridad', None)
        if prioridad:
            queryset = queryset.filter(prioridad=prioridad)
        
        # Filtro por favoritos
        favorito = self.request.query_params.get('favorito', None)
        if favorito is not None:
            if favorito.lower() == 'true':
                queryset = queryset.filter(es_favorito=True)
            elif favorito.lower() == 'false':
                queryset = queryset.filter(es_favorito=False)
        
        # Filtro por activo
        activo = self.request.query_params.get('activo', None)
        if activo is not None:
            if activo.lower() == 'true':
                queryset = queryset.filter(activo=True)
            elif activo.lower() == 'false':
                queryset = queryset.filter(activo=False)
        
        # Búsqueda por texto en título o contenido
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(titulo__icontains=search) | 
                Q(contenido__icontains=search) |
                Q(etiquetas__icontains=search)
            )
        
        # Filtro por etiqueta
        etiqueta = self.request.query_params.get('etiqueta', None)
        if etiqueta:
            queryset = queryset.filter(etiquetas__icontains=etiqueta)
        
        return queryset.select_related('tema', 'tema__materia', 'usuario')
    
    def get_serializer_class(self):
        """Usar serializer diferente según la acción"""
        if self.action == 'create':
            return ApunteCreateSerializer
        elif self.action == 'list':
            return ApunteListSerializer
        return ApunteSerializer
    
    def create(self, request, *args, **kwargs):
        """Crear un nuevo apunte"""
        serializer = self.get_serializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        
        # El usuario se asigna automáticamente en el modelo desde el tema
        apunte = serializer.save()
        
        # Responder con el serializer completo
        response_serializer = ApunteSerializer(apunte)
        
        return Response(
            {
                'message': 'Apunte creado exitosamente',
                'apunte': response_serializer.data
            },
            status=status.HTTP_201_CREATED
        )
    
    def retrieve(self, request, *args, **kwargs):
        """Obtener un apunte específico"""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
    def update(self, request, *args, **kwargs):
        """Actualizar un apunte completamente (PUT)"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial, context={'request': request})
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        return Response({
            'message': 'Apunte actualizado exitosamente',
            'apunte': serializer.data
        })
    
    def partial_update(self, request, *args, **kwargs):
        """Actualizar un apunte parcialmente (PATCH)"""
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """Eliminar un apunte (soft delete)"""
        instance = self.get_object()
        
        # Soft delete
        instance.activo = False
        instance.save()
        
        return Response(
            {
                'message': 'Apunte eliminado exitosamente',
                'id': instance.id
            },
            status=status.HTTP_200_OK
        )
    
    @action(detail=True, methods=['post'])
    def marcar_favorito(self, request, pk=None):
        """Marcar un apunte como favorito"""
        apunte = self.get_object()
        apunte.es_favorito = True
        apunte.save()
        
        serializer = self.get_serializer(apunte)
        return Response({
            'message': 'Apunte marcado como favorito',
            'apunte': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def desmarcar_favorito(self, request, pk=None):
        """Desmarcar un apunte como favorito"""
        apunte = self.get_object()
        apunte.es_favorito = False
        apunte.save()
        
        serializer = self.get_serializer(apunte)
        return Response({
            'message': 'Apunte desmarcado como favorito',
            'apunte': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def restaurar(self, request, pk=None):
        """Restaurar un apunte eliminado (soft delete)"""
        apunte = self.get_object()
        apunte.activo = True
        apunte.save()
        
        serializer = self.get_serializer(apunte)
        return Response({
            'message': 'Apunte restaurado exitosamente',
            'apunte': serializer.data
        })
    
    @action(detail=True, methods=['delete'])
    def eliminar_permanente(self, request, pk=None):
        """Eliminar permanentemente un apunte"""
        apunte = self.get_object()
        apunte_titulo = apunte.titulo
        apunte.delete()
        
        return Response(
            {
                'message': f'Apunte "{apunte_titulo}" eliminado permanentemente'
            },
            status=status.HTTP_200_OK
        )
    
    @action(detail=False, methods=['get'])
    def favoritos(self, request):
        """Obtener solo los apuntes favoritos"""
        apuntes = self.get_queryset().filter(es_favorito=True, activo=True)
        serializer = ApunteListSerializer(apuntes, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def por_prioridad(self, request):
        """Obtener apuntes agrupados por prioridad"""
        resultado = {
            'alta': [],
            'media': [],
            'baja': []
        }
        
        apuntes = self.get_queryset().filter(activo=True)
        
        for prioridad in ['alta', 'media', 'baja']:
            apuntes_prioridad = apuntes.filter(prioridad=prioridad)
            resultado[prioridad] = ApunteListSerializer(apuntes_prioridad, many=True).data
        
        return Response(resultado)
    
    @action(detail=False, methods=['get'])
    def estadisticas(self, request):
        """Obtener estadísticas de los apuntes del usuario"""
        apuntes = self.get_queryset()
        
        total = apuntes.count()
        favoritos = apuntes.filter(es_favorito=True).count()
        por_prioridad = {
            'alta': apuntes.filter(prioridad='alta').count(),
            'media': apuntes.filter(prioridad='media').count(),
            'baja': apuntes.filter(prioridad='baja').count(),
        }
        
        # Contar por tema
        temas = Tema.objects.filter(usuario=request.user, activo=True)
        por_tema = []
        for tema in temas:
            count = apuntes.filter(tema=tema, activo=True).count()
            if count > 0:
                por_tema.append({
                    'tema_id': tema.id,
                    'tema_titulo': tema.titulo,
                    'materia_nombre': tema.materia.nombre,
                    'cantidad': count
                })
        
        return Response({
            'total': total,
            'favoritos': favoritos,
            'por_prioridad': por_prioridad,
            'por_tema': por_tema
        })
    
    @action(detail=True, methods=['post'])
    def resumen(self, request, pk=None):
        """
        Generar resumen automático del contenido del apunte usando IA
        POST /api/apuntes/{id}/resumen/
        """
        # Verificar que la API key esté configurada
        if not settings.DEEPSEEK_API_KEY:
            return Response(
                {'error': 'La funcionalidad de IA no está configurada. Agrega DEEPSEEK_API_KEY al archivo .env'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )

        apunte = self.get_object()

        try:
            # Generar resumen usando el servicio de IA
            resumen = ai_service.generar_resumen(
                titulo=apunte.titulo,
                contenido=apunte.contenido
            )

            return Response({
                'resumen': resumen,
                'apunte_id': apunte.id,
                'apunte_titulo': apunte.titulo
            })

        except Exception as e:
            import traceback
            tb = traceback.format_exc()
            return Response(
                {
                    'error': f'Error al generar resumen: {str(e)}',
                    'traceback': tb
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=True, methods=['post'])
    def fichas(self, request, pk=None):
        """
        Generar fichas de estudio tipo pregunta-respuesta usando IA
        POST /api/apuntes/{id}/fichas/
        """
        # Verificar que la API key esté configurada
        if not settings.DEEPSEEK_API_KEY:
            return Response(
                {'error': 'La funcionalidad de IA no está configurada. Agrega DEEPSEEK_API_KEY al archivo .env'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        
        apunte = self.get_object()
        
        try:
            # Generar fichas usando el servicio de IA
            fichas = ai_service.generar_fichas_estudio(
                titulo=apunte.titulo,
                contenido=apunte.contenido
            )
            
            return Response({
                'fichas': fichas,
                'total_fichas': len(fichas),
                'apunte_id': apunte.id,
                'apunte_titulo': apunte.titulo
            })
        
        except Exception as e:
            return Response(
                {'error': f'Error al generar fichas: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
