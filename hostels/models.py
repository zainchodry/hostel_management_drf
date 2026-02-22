from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


class Hostel(models.Model):
    GENDER_CHOICES = (
        ("MALE", "Male"),
        ("FEMALE", "Female"),
        ("CO", "Co-Living"),
    )

    name = models.CharField(max_length=150)
    code = models.CharField(max_length=20, unique=True)
    address = models.TextField()
    gender_allowed = models.CharField(
        max_length=10, choices=GENDER_CHOICES
    )
    total_floors = models.PositiveIntegerField(default=1)
    warden = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="managed_hostels",
    )
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.code})"