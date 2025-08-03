# event_booking/events/models.py
from django.db import models

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=255)
    available_tickets = models.IntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    # Changed from URLField to ImageField
    image = models.ImageField(upload_to='event_images/', blank=True, null=True)

    def __str__(self):
        return self.title

class Booking(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='bookings')
    num_tickets = models.IntegerField()
    total_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    booking_date = models.DateTimeField(auto_now_add=True)
    booker_name = models.CharField(max_length=100, blank=True, null=True)
    booker_email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return f"{self.num_tickets} tickets for {self.event.title} by {self.booker_name or 'N/A'}"

    def save(self, *args, **kwargs):
        if self.event and self.num_tickets is not None:
            self.total_cost = self.event.price * self.num_tickets
        super().save(*args, **kwargs)