

# Create your models here.
from django.db import models
from django.conf import settings
from apps.crm.models import Lead
from apps.projects.models import Unit

User = settings.AUTH_USER_MODEL


class Booking(models.Model):
    BOOKING_STATUS = (
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
    )

    lead = models.OneToOneField(
        Lead,
        on_delete=models.CASCADE,
        related_name='booking'
    )

    unit = models.OneToOneField(
        Unit,
        on_delete=models.PROTECT,
        related_name='booking'
    )

    booked_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True
    )

    booking_date = models.DateField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=BOOKING_STATUS,
        default='CONFIRMED'
    )

    def __str__(self):
        return f"Booking - {self.lead.name} ({self.unit.unit_number})"
