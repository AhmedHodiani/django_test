from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status, viewsets
from .models import Files
from .serializers import FilesSerializer

@api_view(['GET', 'POST'])
def files_list(request):
    """
    List all files or create a new file.
    """
    if request.method == 'GET':
        files = Files.objects.all()
        serializer = FilesSerializer(files, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        # TODO: first todo:
        # this should not be like this.
        
        # the serializer should only accept: {
        #     "file": File
        # }

        # and upload the file to the media storage, then save the row in the model.
        # make sure to configure the media storage and make it publicly accessible.
        # do not use serializer here. do it manually.
        # serializer = FilesSerializer(data=request.data)
        # if serializer.is_valid():
        #     serializer.save()
        #     return Response(serializer.data, status=status.HTTP_201_CREATED)
        # return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        pass


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def files_detail(request, pk):
    """
    Retrieve, update or delete a file.
    """
    file = get_object_or_404(Files, pk=pk)
    
    if request.method == 'GET':
        serializer = FilesSerializer(file)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = FilesSerializer(file, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'PATCH':
        serializer = FilesSerializer(file, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        file.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['POST'])
def classify_file(request, id):
    # TODO: #2 todo:
    # make this accept the uuid of the file row in the database
    # fetch that row
    # implement the classification logic here of docstrange.
    # do not store anything just return it.
    return Response({"message": "classifying..."})