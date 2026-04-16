from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Booking


@receiver(post_save, sender=Booking)
def update_unit_status(sender, instance, created, **kwargs):
    if created and instance.status == 'CONFIRMED':
        unit = instance.unit
        unit.status = 'BOOKED'
        unit.save()
