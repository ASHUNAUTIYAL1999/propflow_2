

# Create your models here.
from django.db import models
from apps.sales.models import Booking


class PaymentSchedule(models.Model):
    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name='installments'
    )

    installment_name = models.CharField(max_length=100)
    due_date = models.DateField()
    amount = models.DecimalField(max_digits=15, decimal_places=2)

    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.installment_name} - {self.booking}"


class Payment(models.Model):
    PAYMENT_MODE = (
        ('CASH', 'Cash'),
        ('CHEQUE', 'Cheque'),
        ('ONLINE', 'Online'),
    )

    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name='payments'
    )

    schedule = models.ForeignKey(
        PaymentSchedule,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    amount_paid = models.DecimalField(max_digits=15, decimal_places=2)
    payment_date = models.DateField(auto_now_add=True)
    payment_mode = models.CharField(max_length=20, choices=PAYMENT_MODE)
    reference_number = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Payment {self.amount_paid} - {self.booking}"


class Invoice(models.Model):
    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        related_name='invoice'
    )

    invoice_number = models.CharField(max_length=50, unique=True)
    gst_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    gst_amount = models.DecimalField(max_digits=15, decimal_places=2)
    total_amount = models.DecimalField(max_digits=15, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.invoice_number
