from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MenuViewSet, BookingViewSet, registration_view

router = DefaultRouter()
router.register(r'menu', MenuViewSet, basename='menu')
router.register(r'bookings', BookingViewSet, basename='booking')

urlpatterns = [
    path('', include(router.urls)),
    path('registration/', registration_view, name='registration'),
]

