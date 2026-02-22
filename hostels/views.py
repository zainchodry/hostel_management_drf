from rest_framework import generics, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Hostel
from .serializers import HostelSerializer
from .permissions import IsAdminOrStaffOrReadOnly


class HostelListCreateView(generics.ListCreateAPIView):
    queryset = Hostel.objects.select_related("warden").all()
    serializer_class = HostelSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrStaffOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ["name", "code", "address"]
    filterset_fields = ["gender_allowed", "is_active"]


class HostelDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Hostel.objects.select_related("warden").all()
    serializer_class = HostelSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrStaffOrReadOnly]