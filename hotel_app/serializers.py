from rest_framework import serializers
from .models import Country, City, Hotel, HotelImage, Room, RoomImage

class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name', 'country_image']

class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_image']


class HotelListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name', 'country', 'price', 'created_date']

class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = ['id', 'hotel_image']



class CountryDetailSerializer(serializers.ModelSerializer):
    countries_hotel = HotelListSerializer(many=True, read_only=True)
    class Meta:
        model = Country
        fields = ['id', 'country_name', 'country_image', 'countries_hotel']


class CityDetailSerializer(serializers.ModelSerializer):
    city_hotel = HotelListSerializer(many=True, read_only=True)
    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_image', 'city_hotel']


class RoomListSerializer(serializers.ModelSerializer):
    rooms = HotelListSerializer(many=True, read_only=True)
    class Meta:
        model = Room
        fields = ['id', 'rooms', 'room_number']

class RoomImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImage
        fields = ['id', 'room_image']

class RoomDetailSerializer(serializers.ModelSerializer):
    room_images = RoomImageSerializer(many=True, read_only=True)
    class Meta:
        model = Room
        fields = ['id', 'hotel', 'room_number', 'count_room', 'description', 'room_images']

class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['hotel', 'room_number', 'count_room', 'description']


class HotelDetailSerializer(serializers.ModelSerializer):
    hotel_images = HotelImageSerializer(many=True, read_only=True)
    country = CountryListSerializer(read_only=True)
    city = CityListSerializer(read_only=True)
    rooms = RoomListSerializer(many=True, read_only=True)
    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name', 'country',  'city', 'price',  'hotel_images',
                  'description', 'rooms', 'owner', 'created_date']


class HotelAllSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = ['hotel_name', 'country', 'city', 'price', 'description']