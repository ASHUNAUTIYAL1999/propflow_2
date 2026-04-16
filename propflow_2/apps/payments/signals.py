from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Payment


@receiver(post_save, sender=Payment)
def mark_installment_paid(sender, instance, created, **kwargs):
    if created and instance.schedule:
        instance.schedule.is_paid = True
        instance.schedule.save()
