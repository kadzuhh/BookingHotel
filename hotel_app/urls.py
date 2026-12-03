from django.urls import path
from .views import (CountryListView, CountryDetailView, CityListView, CityDetailView,
                    HotelListView, HotelDetailView, HotelCreateView, HotelUpdateView, HotelDeleteView,
                    RoomListView,RoomCreateView, RoomUpdateView, RoomDeleteView, RoomDetailView)

urlpatterns = [
    path('country/', CountryListView.as_view(), name='country_list'),
    path('country/<int:pk>/', CountryDetailView.as_view(), name='country_detail'),

    path('city/', CityListView.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailView.as_view(), name='city_detail'),

    path('hotel/', HotelListView.as_view(), name='hotel_list'),
    path('hotel/create/', HotelCreateView.as_view(), name='hotel_create'),
    path('hotel/<int:pk>/', HotelDetailView.as_view(), name='hotel_detail'),
    path('hotel/<int:pk>/update/', HotelUpdateView.as_view(), name='hotel_update'),
    path('hotel/<int:pk>/delete/', HotelDeleteView.as_view(), name='hotel_delete'),

    path('room/', RoomListView.as_view(), name='room_list'),
    path('room/create/', RoomCreateView.as_view(), name='room_create'),
    path('room/<int:pk>/', RoomDetailView.as_view(), name='room_detail'),
    path('room/<int:pk>/update/', RoomUpdateView.as_view(), name='room_update'),
    path('room/<int:pk>/delete/', RoomDeleteView.as_view(), name='room_delete'),
]
