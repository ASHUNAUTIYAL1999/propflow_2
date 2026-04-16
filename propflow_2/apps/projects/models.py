from django.db import models

# Create your models here.

class Project(models.Model):
    name = models.CharField(max_length=150)
    location = models.CharField(max_length=150)
    start_date = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Unit(models.Model):
    UNIT_STATUS = (
        ('AVAILABLE', 'Available'),
        ('BOOKED', 'Booked'),
        ('BLOCKED', 'Blocked'),
    )

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='units'
    )
    unit_number = models.CharField(max_length=50)
    area_sqft = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.DecimalField(max_digits=15, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=UNIT_STATUS,
        default='AVAILABLE'
    )

    def __str__(self):
        return f"{self.project.name} - {self.unit_number}"
