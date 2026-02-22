from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    student_email = serializers.EmailField(
        source="student.email",
        read_only=True,
    )
    room_number = serializers.CharField(
        source="allocation.room.room_number",
        read_only=True,
    )
    remaining_amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        read_only=True,
    )

    class Meta:
        model = Payment
        fields = [
            "id",
            "student",
            "student_email",
            "allocation",
            "room_number",
            "total_amount",
            "amount_paid",
            "remaining_amount",
            "payment_method",
            "status",
            "paid_at",
            "notes",
        ]
        read_only_fields = ["status", "paid_at"]