

# Register your models here.
from django.contrib import admin
from .models import Project, Unit

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'is_active')
    list_filter = ('is_active',)

@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = ('unit_number', 'project', 'status', 'price')
    list_filter = ('status', 'project')
