from django.db import models
import uuid

class Files(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    filename = models.CharField(max_length=255, db_index=True)  # Generated unique
    original_filename = models.CharField(max_length=255)  # Original filename from upload
    file_url = models.CharField(max_length=512)  # URL path to access the file
    file_size = models.BigIntegerField()  # Size in bytes
    content_type = models.CharField(max_length=100, null=True, blank=True)  # MIME type
    file_extension = models.CharField(max_length=20)  # File extension
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'files'

    def __str__(self):
        return str(self.id) + " " + self.filename