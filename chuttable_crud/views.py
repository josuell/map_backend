from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404
from .models import Chuttable
from .serializers import ChuttableSerializer


class ChuttableViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les opérations CRUD sur Chuttable.
    Endpoints automatiques:
        GET /chuttable-crud/chuttables/ - Liste tous les chuttables
        POST /chuttable-crud/chuttables/ - Crée un nouveau chuttable
        GET /chuttable-crud/chuttables/{id}/ - Récupère un chuttable spécifique
        PUT /chuttable-crud/chuttables/{id}/ - Met à jour un chuttable
        PATCH /chuttable-crud/chuttables/{id}/ - Met à jour partiellement un chuttable
        DELETE /chuttable-crud/chuttables/{id}/ - Supprime un chuttable
    """
    queryset = Chuttable.objects.all()
    serializer_class = ChuttableSerializer

    def retrieve(self, request, *args, **kwargs):
        """
        Always return 200 OK. If ID doesn't exist, return notTreated: true.
        """
        try:
            instance = self.get_object()
            serializer = self.get_serializer(instance)
            # Add notTreated: false to existing data
            data = serializer.data
            data['notTreated'] = False
            return Response(data, status=status.HTTP_200_OK)
        except Http404:
            # Return 200 OK with notTreated flag
            return Response({'notTreated': True}, status=status.HTTP_200_OK)
