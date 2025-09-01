from rest_framework import generics
from .models import Mapping
from .serializers import MappingSerializer

class MappingListCreateAPIView(generics.ListCreateAPIView):
    queryset = Mapping.objects.all()
    serializer_class = MappingSerializer

class MappingDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Mapping.objects.all()
    serializer_class = MappingSerializer
