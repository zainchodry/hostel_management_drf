from rest_framework import generics, permissions
from .models import Complaint
from .serializers import (
    ComplaintCreateSerializer,
    ComplaintSerializer,
    ComplaintUpdateByAdminSerializer,
)
from .permissions import IsStudentOwner, IsAdminUserCustom


class CreateComplaintView(generics.CreateAPIView):
    serializer_class = ComplaintCreateSerializer
    permission_classes = [permissions.IsAuthenticated]


class MyComplaintsView(generics.ListAPIView):
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Complaint.objects.filter(student=self.request.user)


class ComplaintDetailView(generics.RetrieveAPIView):
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.IsAuthenticated, IsStudentOwner]
    queryset = Complaint.objects.all()


class AllComplaintsView(generics.ListAPIView):
    serializer_class = ComplaintSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUserCustom]
    queryset = Complaint.objects.all()


class UpdateComplaintByAdminView(generics.UpdateAPIView):
    serializer_class = ComplaintUpdateByAdminSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUserCustom]
    queryset = Complaint.objects.all()