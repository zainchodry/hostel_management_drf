from rest_framework import generics, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import RoomAllocation
from .serializers import RoomAllocationSerializer
from .permissions import IsAdminOrStaffOrReadOnly


class AllocationListCreateView(generics.ListCreateAPIView):
    queryset = (
        RoomAllocation.objects
        .select_related("student", "room", "room__hostel")
    )
    serializer_class = RoomAllocationSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrStaffOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]

    search_fields = ["student__email", "room__room_number"]
    filterset_fields = ["status", "room", "student"]


class AllocationDetailView(generics.RetrieveUpdateAPIView):
    queryset = (
        RoomAllocation.objects
        .select_related("student", "room")
    )
    serializer_class = RoomAllocationSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrStaffOrReadOnly]