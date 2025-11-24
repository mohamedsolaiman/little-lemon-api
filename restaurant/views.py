from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User
from .models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer, UserSerializer


class MenuViewSet(viewsets.ModelViewSet):
    """
    ViewSet for viewing and editing menu items.
    Supports GET, POST, PUT, DELETE operations.
    """
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [IsAuthenticated]


class BookingViewSet(viewsets.ModelViewSet):
    """
    ViewSet for viewing and editing bookings.
    Supports GET, POST, PUT, DELETE operations.
    Users can only see and manage their own bookings.
    """
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """
        Filter bookings to show only those belonging to the current user.
        """
        return Booking.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        """
        Automatically assign the booking to the current user.
        """
        serializer.save(user=self.request.user)


@api_view(['POST'])
@permission_classes([AllowAny])
def registration_view(request):
    """
    User registration endpoint.
    Creates a new user and returns an authentication token.
    """
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user': UserSerializer(user).data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

