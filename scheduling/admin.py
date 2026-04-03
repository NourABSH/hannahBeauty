from django.contrib import admin

from .models import Booking, Service


# attach Service model to admin site
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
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


from django.contrib import admin

# Register your models here.
