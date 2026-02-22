from rest_framework import generics, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Room
from .serializers import RoomSerializer
from .permissions import IsAdminOrStaffOrReadOnly


class RoomListCreateView(generics.ListCreateAPIView):
    queryset = Room.objects.select_related("hostel").all()
    serializer_class = RoomSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrStaffOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]

    search_fields = [
        "room_number",
        "hostel__name",
    ]

    filterset_fields = [
        "hostel",
        "room_type",
        "floor",
        "is_active",
    ]


class RoomDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Room.objects.select_related("hostel").all()
    serializer_class = RoomSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrStaffOrReadOnly]