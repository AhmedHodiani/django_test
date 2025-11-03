from rest_framework import serializers
from .models import Files


class FilesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Files
        fields = [
            'id',
            'filename',
            'original_filename',
            'file_url',
            'file_size',
            'content_type',
            'file_extension',
            'uploaded_at'
        ]
        read_only_fields = ['id', 'uploaded_at']
