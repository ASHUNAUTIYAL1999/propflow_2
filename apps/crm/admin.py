
# Register your models here.
from django.contrib import admin
from .models import Lead, LeadFollowUp


class LeadFollowUpInline(admin.TabularInline):
    model = LeadFollowUp
    extra = 1


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'project', 'status', 'assigned_to')
    list_filter = ('status', 'project')
    search_fields = ('name', 'phone', 'email')
    inlines = [LeadFollowUpInline]
