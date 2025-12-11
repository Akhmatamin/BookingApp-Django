from django.conf.urls.static import static
from django.contrib.auth.views import LoginView
from django.urls import path,include
from .views import *
from rest_framework import routers

router = routers.SimpleRouter()
router.register(r'user',UserProfileViewSet, basename='users')
router.register(r'booking',BookingViewSet, basename='bookings')


urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('city/', CityListAPIView.as_view(), name='city-list'),
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city-detail'),
    path('hotels/',HotelListAPIView.as_view(), name='hotel-list'),
    path('hotels/<int:pk>/',HotelDetailAPIView.as_view(),name = 'hotel-detail'),
    path('hotel/create', HotelCreateAPIView.as_view(), name='hotel-create'),
    path('rooms/',RoomListAPIView.as_view(), name='room-list'),
    path('rooms/<int:pk>/',RoomDetailAPIView.as_view(),name = 'room-detail'),
    path('room/create/', RoomCreateAPIView.as_view(), name='room-create'),
    path('hotel/create/<int:pk>/', HotelEditAPIView.as_view(), name='hotel-edit'),
    path('review/', ReviewCreateAPIView.as_view(), name='review-create'),
]