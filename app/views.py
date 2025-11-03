from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import viewsets
from .models import Files
from .serializers import FilesSerializer

# Create your views here.

@api_view(['GET'])
def ping(request):
    return Response({"message": "pong"})


class FilesViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows Files to be viewed or edited.
    Provides: list, create, retrieve, update, partial_update, destroy
    """
    queryset = Files.objects.all()
    serializer_class = FilesSerializer
