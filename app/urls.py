from django.urls import path
from .views import files_list, files_detail, classify_file

urlpatterns = [
    path('files/', files_list, name='files-list'),
    path('files/<uuid:pk>/', files_detail, name='files-detail'),
    path('classify/<uuid:id>/', classify_file, name='classify-file'),
]
