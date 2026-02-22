from django.db import models
from django.core.exceptions import ValidationError
from hostels.models import Hostel


class Room(models.Model):
    ROOM_TYPE_CHOICES = (
        ("SINGLE", "Single"),
        ("DOUBLE", "Double"),
        ("TRIPLE", "Triple"),
        ("DORM", "Dormitory"),
    )

    hostel = models.ForeignKey(
        Hostel,
        on_delete=models.CASCADE,
        related_name="rooms",
    )
    room_number = models.CharField(max_length=20)
    floor = models.PositiveIntegerField()
    room_type = models.CharField(max_length=10, choices=ROOM_TYPE_CHOICES)
    capacity = models.PositiveIntegerField()
    occupied_beds = models.PositiveIntegerField(default=0)
    price_per_bed = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("hostel", "room_number")
        ordering = ["hostel", "room_number"]

    def clean(self):
        if self.occupied_beds > self.capacity:
            raise ValidationError("Occupied beds cannot exceed capacity")

    @property
    def available_beds(self):
        return self.capacity - self.occupied_beds

    def __str__(self):
        return f"{self.hostel.name} - Room {self.room_number}"