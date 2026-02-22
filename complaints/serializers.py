from rest_framework import serializers
from .models import Complaint


class ComplaintCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = [
            "id",
            "hostel",
            "room",
            "title",
            "description",
            "priority",
        ]

    def create(self, validated_data):
        validated_data["student"] = self.context["request"].user
        return super().create(validated_data)


class ComplaintSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = "__all__"
        read_only_fields = (
            "student",
            "status",
            "admin_response",
            "resolved_at",
        )


class ComplaintUpdateByAdminSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = ["status", "admin_response"]

    def update(self, instance, validated_data):
        if validated_data.get("status") == "RESOLVED":
            from django.utils import timezone
            instance.resolved_at = timezone.now()
        return super().update(instance, validated_data)