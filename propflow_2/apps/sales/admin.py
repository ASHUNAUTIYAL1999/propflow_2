from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('lead', 'unit', 'status', 'booked_by', 'booking_date')
    list_filter = ('status',)
