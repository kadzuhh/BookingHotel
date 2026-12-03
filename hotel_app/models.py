from django.db import models

class Country(models.Model):
    country_image = models.ImageField(upload_to="country_images/")
    country_name = models.CharField(max_length=25, unique=True)

    def __str__(self):
        return self.country_name


class City(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name="countries")
    city_image = models.ImageField(upload_to="city_images/")
    city_name = models.CharField(max_length=25, unique=True)


    def __str__(self):
        return self.city_name



class Hotel(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name="city_hotel")
    hotel_name = models.CharField(max_length=25, unique=True)
    price = models.PositiveBigIntegerField()
    description = models.TextField()
    owner = models.IntegerField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.hotel_name


class HotelImage(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name="hotel")
    hotel_image = models.ImageField(upload_to="hotel_images/")

    def __str__(self):
        return f'{self.hotel}, {self.hotel_image}'


class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name="rooms")
    room_number = models.PositiveSmallIntegerField(unique=True)
    count_room = models.PositiveSmallIntegerField()
    description = models.TextField()

    def __str__(self):
        return f'{self.room_number}, {self.hotel}'

class RoomImage(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="room_images")
    room_image = models.ImageField(upload_to="room_images/")

    def __str__(self):
        return f'{self.room}, {self.room_image}'