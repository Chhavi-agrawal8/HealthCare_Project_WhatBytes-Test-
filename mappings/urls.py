from django.urls import path
from .views import MappingListCreateAPIView, MappingDetailAPIView

app_name = 'mappings'

urlpatterns = [
    path('', MappingListCreateAPIView.as_view(), name='mapping-list-create'),
    path('<int:pk>/', MappingDetailAPIView.as_view(), name='mapping-detail'),
]
