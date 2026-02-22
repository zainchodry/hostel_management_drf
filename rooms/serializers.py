from rest_framework import serializers
from .models import Room


class RoomSerializer(serializers.ModelSerializer):
    hostel_name = serializers.CharField(
        source="hostel.name",
        read_only=True,
    )
    available_beds = serializers.IntegerField(read_only=True)

    class Meta:
        model = Room
        fields = [
            "id",
            "hostel",
            "hostel_name",
            "room_number",
            "floor",
            "room_type",
            "capacity",
            "occupied_beds",
            "available_beds",
            "price_per_bed",
            "is_active",
            "created_at",
        ]
        read_only_fields = ["created_at"]