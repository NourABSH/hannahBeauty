from django.db import models


class Service(models.Model):
    name = models.CharField(max_length=200)     # Haircut, Makeup, etc.
    duration = models.DurationField()           # How long the service takes
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


class Booking(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=200)
    customer_email = models.EmailField(blank=True)
    customer_phone = models.CharField(max_length=20, blank=True)
    appointment_datetime = models.DateTimeField()
    staff_member = models.CharField(max_length=200, blank=True)
    status = models.CharField(
        max_length=20,
        choices=[('pending', 'Pending'), ('approved', 'Approved'), ('rejected', 'Rejected')],
        default='pending',
    )

    def __str__(self):
        return f"{self.customer_name} - {self.service.name} at {self.appointment_datetime}"
