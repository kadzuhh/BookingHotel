# -*- coding: utf-8 -*-
from rest_framework import generics, permissions
from .models import Country, City, Hotel, Room
from .serializers import (CountryListSerializer, CountryDetailSerializer, CityListSerializer, CityDetailSerializer,
                          HotelListSerializer, HotelDetailSerializer, HotelAllSerializer,
                          RoomListSerializer, RoomDetailSerializer, RoomSerializer)
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .filters import HotelFilter, RoomFilter
from .permissions import (
     IsHotelOwner,
     IsOwnerOfHotel,
     IsOwnerOfRoomHotel,
)
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated

class CountryListView(generics.ListAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryListSerializer


class CountryDetailView(generics.RetrieveAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryDetailSerializer


class CityListView(generics.ListAPIView):
    queryset = City.objects.all()
    serializer_class = CityListSerializer


class CityDetailView(generics.RetrieveAPIView):
    queryset = City.objects.all()
    serializer_class = CityDetailSerializer


class HotelListView(generics.ListAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = HotelFilter
    search_fields = ['hotel_name', 'description']
    ordering_fields = ['price', 'created_date', 'hotel_name']
    ordering = ['-created_date']


class HotelCreateView(generics.CreateAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelAllSerializer
    permission_classes = [IsAuthenticated,IsHotelOwner]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user.id)


class HotelDetailView(generics.RetrieveAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelDetailSerializer


class HotelUpdateView(generics.UpdateAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelAllSerializer
    permission_classes = [IsHotelOwner, IsOwnerOfHotel]


class HotelDeleteView(generics.DestroyAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelAllSerializer
    permission_classes = [IsHotelOwner, IsOwnerOfHotel]


class RoomListView(generics.ListAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = RoomFilter
    search_fields = ['description']
    ordering_fields = ['room_number', 'count_room']
    ordering = ['room_number']


class RoomCreateView(generics.CreateAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    permission_classes = [IsHotelOwner]

    def perform_create(self, serializer):
         hotel = serializer.validated_data['hotel']

         if hotel.owner != self.request.user:
             raise PermissionDenied(
                 "Нельзя добавлять комнату в чужой отель."
             )

         serializer.save()


class RoomDetailView(generics.RetrieveAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomDetailSerializer


class RoomUpdateView(generics.UpdateAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    permission_classes = [
        IsHotelOwner,
        IsOwnerOfRoomHotel,
    ]


class RoomDeleteView(generics.DestroyAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    permission_classes = [
        IsHotelOwner,
        IsOwnerOfRoomHotel,
    ]
