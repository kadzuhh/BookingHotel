from rest_framework.permissions import BasePermission
from .models import Hotel


class IsHotelOwner(BasePermission):
    message = 'Создавать и изменять магазины может только владелец магазина'

    def has_permission(self, request, view):
        return request.user.status == 'hotel_owner'


class IsHotelOwnerObject(BasePermission):
    message = 'Изменять и удалять может только владелец данного магазина'

    def has_object_permission(self, request, view, obj):
        if not request.user or not request.user.is_authenticated:
            return False
        hotel = obj if isinstance(obj, Hotel) else obj.hotel
        return hotel.hotel_owner == request.user.id


class IsOwnerOfHotel(BasePermission):
    message = 'Добавлять товар может только владелец соответствующего магазина'

    def has_object_permission(self, request, view, hotel):
        if not request.user or not hasattr(request.user, 'id'):
            return False
        return int(hotel.owner) == int(request.user.id)




class IsSimpleUser(BasePermission):
    message = 'Оставлять отзывы может только пользователь с ролью simple_user'

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and getattr(request.user, 'status', None) == 'simple_user'
        )


class IsReviewOwner(BasePermission):
    message = 'Изменять и удалять отзыв может только его автор'

    def has_object_permission(self, request, view, obj):
        return bool(
            request.user
            and request.user.is_authenticated
            and getattr(request.user, 'status', None) == 'simple_user'
            and obj.user == request.user.id
        )

class IsOwnerOfRoomHotel(BasePermission):
    message = 'Создавать и изменять магазины может только владелец магазина'

    def has_permission(self, request, view):
        return request.user.status == 'hotel_owner'