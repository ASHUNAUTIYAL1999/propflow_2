from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import PaymentSchedule, Payment, Invoice


@admin.register(PaymentSchedule)
class PaymentScheduleAdmin(admin.ModelAdmin):
    list_display = ('booking', 'installment_name', 'amount', 'due_date', 'is_paid')
    list_filter = ('is_paid',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('booking', 'amount_paid', 'payment_mode', 'payment_date')
    list_filter = ('payment_mode',)


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'booking', 'total_amount', 'created_at')
