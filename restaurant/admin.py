from django.contrib import admin
from .models import Menu, Booking


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'inventory']
    search_fields = ['title']
    list_filter = ['price']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['name', 'no_of_guests', 'booking_date', 'user']
    search_fields = ['name', 'user__username']
    list_filter = ['booking_date']
    date_hierarchy = 'booking_date'

