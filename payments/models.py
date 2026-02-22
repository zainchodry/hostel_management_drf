from django.db import models
from django.conf import settings
from allocations.models import RoomAllocation

User = settings.AUTH_USER_MODEL


class Payment(models.Model):
    PAYMENT_METHODS = (
        ("CASH", "Cash"),
        ("BANK", "Bank Transfer"),
        ("ONLINE", "Online"),
    )

    STATUS_CHOICES = (
        ("PENDING", "Pending"),
        ("PARTIAL", "Partial"),
        ("PAID", "Paid"),
    )

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="payments",
    )
    allocation = models.ForeignKey(
        RoomAllocation,
        on_delete=models.CASCADE,
        related_name="payments",
    )

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    amount_paid = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
    )
    payment_method = models.CharField(
        max_length=10,
        choices=PAYMENT_METHODS,
    )
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="PENDING",
    )

    paid_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-paid_at"]

    # 🔥 smart property
    @property
    def remaining_amount(self):
        return self.total_amount - self.amount_paid

    def save(self, *args, **kwargs):
        # ✅ prevent overpayment
        if self.amount_paid > self.total_amount:
            raise ValueError("Amount paid cannot exceed total amount")

        # ✅ auto status update
        if self.amount_paid == 0:
            self.status = "PENDING"
        elif self.amount_paid < self.total_amount:
            self.status = "PARTIAL"
        else:
            self.status = "PAID"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student} - {self.amount_paid}/{self.total_amount}"