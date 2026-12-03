from django.contrib import admin
from .models import (Country, City, Hotel, HotelImage, Room, RoomImage)

admin.site.register(Country)
admin.site.register(City)
admin.site.register(Hotel)
admin.site.register(HotelImage)
admin.site.register(Room)
admin.site.register(RoomImage)
