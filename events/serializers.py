# event_booking/events/serializers.py
from rest_framework import serializers
from .models import Event, Booking

class EventSerializer(serializers.ModelSerializer):
    # When serializing, ImageField will automatically provide the URL
    # Make sure this matches the field name in your model ('image' not 'image_url')
    class Meta:
        model = Event
        fields = '__all__'

class BookingSerializer(serializers.ModelSerializer):
    event = serializers.PrimaryKeyRelatedField(queryset=Event.objects.all())

    class Meta:
        model = Booking
        fields = ['id', 'event', 'num_tickets', 'booker_name', 'booker_email', 'total_cost', 'booking_date']
        read_only_fields = ['booking_date', 'total_cost']