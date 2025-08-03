# events/admin.py
from django.contrib import admin
from .models import Event, Booking # Import your models

# Register your models here.
admin.site.register(Event)
admin.site.register(Booking)