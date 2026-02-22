from rest_framework import serializers
from .models import RoomAllocation


class RoomAllocationSerializer(serializers.ModelSerializer):
    student_email = serializers.EmailField(
        source="student.email",
        read_only=True,
    )
    room_number = serializers.CharField(
        source="room.room_number",
        read_only=True,
    )

    class Meta:
        model = RoomAllocation
        fields = [
            "id",
            "student",
            "student_email",
            "room",
            "room_number",
            "status",
            "allocated_at",
            "checkout_at",
        ]
        read_only_fields = ["allocated_at"]