from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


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

    @property
    def end_datetime(self):
        return self.appointment_datetime + self.service.duration

    def clean(self):
        super().clean()

        if not self.service_id or not self.appointment_datetime:
            return

        if self.appointment_datetime < timezone.now():
            raise ValidationError({
                "appointment_datetime": "Appointment cannot be in the past."
            })

        proposed_start = self.appointment_datetime
        proposed_end = self.end_datetime

        overlapping_bookings = Booking.objects.filter(
            appointment_datetime__lt=proposed_end,
            status__in=["pending", "approved"],
        ).exclude(pk=self.pk)

        overlapping_bookings = [
            booking for booking in overlapping_bookings
            if booking.end_datetime > proposed_start
        ]

        if any(overlapping_bookings):
            raise ValidationError(
                "This booking overlaps with an existing appointment."
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
