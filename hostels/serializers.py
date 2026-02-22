from rest_framework import serializers
from .models import Hostel


class HostelSerializer(serializers.ModelSerializer):
    warden_email = serializers.EmailField(
        source="warden.email", read_only=True
    )

    class Meta:
        model = Hostel
        fields = [
            "id",
            "name",
            "code",
            "address",
            "gender_allowed",
            "total_floors",
            "warden",
            "warden_email",
            "is_active",
            "created_at",
        ]
        read_only_fields = ["created_at"]