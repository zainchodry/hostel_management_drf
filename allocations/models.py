from django.db import models, transaction
from django.conf import settings
from django.core.exceptions import ValidationError
from rooms.models import Room

User = settings.AUTH_USER_MODEL


class RoomAllocation(models.Model):
    STATUS_CHOICES = (
        ("ACTIVE", "Active"),
        ("CHECKED_OUT", "Checked Out"),
    )

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="room_allocations",
    )
    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name="allocations",
    )
    allocated_at = models.DateTimeField(auto_now_add=True)
    checkout_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default="ACTIVE",
    )

    class Meta:
        ordering = ["-allocated_at"]

    def clean(self):
        if self.status == "ACTIVE":
            exists = RoomAllocation.objects.filter(
                student=self.student,
                status="ACTIVE"
            ).exclude(pk=self.pk).exists()

            if exists:
                raise ValidationError(
                    "Student already has an active room allocation."
                )

        if self.status == "ACTIVE" and self.room.available_beds <= 0:
            raise ValidationError("No beds available in this room.")

    def save(self, *args, **kwargs):
        with transaction.atomic():
            is_new = self.pk is None
            previous_status = None

            if not is_new:
                previous_status = (
                    RoomAllocation.objects
                    .filter(pk=self.pk)
                    .values_list("status", flat=True)
                    .first()
                )

            super().save(*args, **kwargs)

            if is_new and self.status == "ACTIVE":
                self.room.occupied_beds += 1
                self.room.save(update_fields=["occupied_beds"])

            if (
                previous_status == "ACTIVE"
                and self.status == "CHECKED_OUT"
            ):
                self.room.occupied_beds -= 1
                self.room.save(update_fields=["occupied_beds"])

    def __str__(self):
        return f"{self.student} -> {self.room}"