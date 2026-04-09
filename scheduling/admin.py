from django.contrib import admin
from django import forms
from datetime import timedelta

from .models import Booking, Service


# edits time input in services
class ServiceAdminForm(forms.ModelForm):
    duration = forms.IntegerField(min_value=1, help_text="Enter duration in minutes")

    class Meta:
        model = Service
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.pk and self.instance.duration:
            self.fields["duration"].initial = int(self.instance.duration.total_seconds() // 60)

    def clean_duration(self):
        minutes = self.cleaned_data["duration"]
        return timedelta(minutes=minutes)


# attach Service model to admin site
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    form = ServiceAdminForm
    list_display = ("name", "duration", "price")
    search_fields = ("name",)
    ordering = ("name",)


# attach Booking model to admin site
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "customer_name",
        "service",
        "appointment_datetime",
        "status",
        "customer_email",
        "customer_phone",
        "staff_member",
    )
    list_filter = ("status", "service", "appointment_datetime")
    search_fields = (
        "customer_name",
        "customer_email",
        "customer_phone",
        "staff_member",
        "service__name",
    )
    ordering = ("appointment_datetime",)
    date_hierarchy = "appointment_datetime"
    list_select_related = ("service",)
    list_per_page = 25
    empty_value_display = "—"

    fieldsets = (
        (
            "Appointment details",
            {
                "fields": (
                    "service",
                    "appointment_datetime",
                    "status",
                    "staff_member",
                )
            },
        ),
        (
            "Customer details",
            {
                "fields": (
                    "customer_name",
                    "customer_email",
                    "customer_phone",
                )
            },
        ),
    )

