from rest_framework import generics, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Payment
from .serializers import PaymentSerializer
from .permissions import IsAdminStaffOrOwnerReadOnly


class PaymentListCreateView(generics.ListCreateAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminStaffOrOwnerReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]

    search_fields = ["student__email"]
    filterset_fields = ["status", "payment_method"]

    def get_queryset(self):
        user = self.request.user

        qs = Payment.objects.select_related(
            "student",
            "allocation",
            "allocation__room",
        )

        if user.role in ["ADMIN", "STAFF"]:
            return qs
        return qs.filter(student=user)


class PaymentDetailView(generics.RetrieveUpdateAPIView):
    queryset = Payment.objects.select_related(
        "student",
        "allocation",
        "allocation__room",
    )
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminStaffOrOwnerReadOnly]