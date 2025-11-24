from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from rest_framework.authtoken.models import Token
from .models import Menu, Booking
from datetime import datetime, timedelta


class MenuAPITestCase(TestCase):
    """Test cases for Menu API endpoints"""
    
    def setUp(self):
        """Set up test data"""
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        
        self.menu_item = Menu.objects.create(
            title='Test Dish',
            price=19.99,
            inventory=50
        )
    
    def test_get_menu_list(self):
        """Test GET /api/menu/ - List all menu items"""
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['title'], 'Test Dish')
    
    def test_get_menu_detail(self):
        """Test GET /api/menu/{id}/ - Get specific menu item"""
        response = self.client.get(f'/api/menu/{self.menu_item.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Test Dish')
        self.assertEqual(float(response.data['price']), 19.99)
    
    def test_create_menu_item(self):
        """Test POST /api/menu/ - Create new menu item"""
        data = {
            'title': 'New Dish',
            'price': 25.50,
            'inventory': 30
        }
        response = self.client.post('/api/menu/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Menu.objects.count(), 2)
        self.assertEqual(Menu.objects.get(id=response.data['id']).title, 'New Dish')
    
    def test_update_menu_item(self):
        """Test PUT /api/menu/{id}/ - Update menu item"""
        data = {
            'title': 'Updated Dish',
            'price': 29.99,
            'inventory': 40
        }
        response = self.client.put(f'/api/menu/{self.menu_item.id}/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.menu_item.refresh_from_db()
        self.assertEqual(self.menu_item.title, 'Updated Dish')
        self.assertEqual(float(self.menu_item.price), 29.99)
    
    def test_delete_menu_item(self):
        """Test DELETE /api/menu/{id}/ - Delete menu item"""
        response = self.client.delete(f'/api/menu/{self.menu_item.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Menu.objects.count(), 0)
    
    def test_menu_requires_authentication(self):
        """Test that menu endpoints require authentication"""
        self.client.credentials()  # Remove authentication
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class BookingAPITestCase(TestCase):
    """Test cases for Booking API endpoints"""
    
    def setUp(self):
        """Set up test data"""
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        
        self.booking = Booking.objects.create(
            name='John Doe',
            no_of_guests=4,
            booking_date=datetime.now() + timedelta(days=1),
            user=self.user
        )
    
    def test_get_booking_list(self):
        """Test GET /api/bookings/ - List all bookings"""
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['name'], 'John Doe')
    
    def test_get_booking_detail(self):
        """Test GET /api/bookings/{id}/ - Get specific booking"""
        response = self.client.get(f'/api/bookings/{self.booking.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'John Doe')
        self.assertEqual(response.data['no_of_guests'], 4)
    
    def test_create_booking(self):
        """Test POST /api/bookings/ - Create new booking"""
        booking_date = datetime.now() + timedelta(days=2)
        data = {
            'name': 'Jane Smith',
            'no_of_guests': 2,
            'booking_date': booking_date.isoformat()
        }
        response = self.client.post('/api/bookings/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 2)
        new_booking = Booking.objects.get(id=response.data['id'])
        self.assertEqual(new_booking.name, 'Jane Smith')
        self.assertEqual(new_booking.user, self.user)
    
    def test_update_booking(self):
        """Test PUT /api/bookings/{id}/ - Update booking"""
        booking_date = datetime.now() + timedelta(days=3)
        data = {
            'name': 'John Updated',
            'no_of_guests': 6,
            'booking_date': booking_date.isoformat()
        }
        response = self.client.put(f'/api/bookings/{self.booking.id}/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.booking.refresh_from_db()
        self.assertEqual(self.booking.name, 'John Updated')
        self.assertEqual(self.booking.no_of_guests, 6)
    
    def test_delete_booking(self):
        """Test DELETE /api/bookings/{id}/ - Delete booking"""
        response = self.client.delete(f'/api/bookings/{self.booking.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Booking.objects.count(), 0)
    
    def test_user_only_sees_own_bookings(self):
        """Test that users can only see their own bookings"""
        other_user = User.objects.create_user(
            username='otheruser',
            password='testpass123'
        )
        Booking.objects.create(
            name='Other User Booking',
            no_of_guests=2,
            booking_date=datetime.now() + timedelta(days=1),
            user=other_user
        )
        
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)  # Only own booking
        self.assertEqual(response.data['results'][0]['name'], 'John Doe')
    
    def test_booking_requires_authentication(self):
        """Test that booking endpoints require authentication"""
        self.client.credentials()  # Remove authentication
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class RegistrationAPITestCase(TestCase):
    """Test cases for User Registration endpoint"""
    
    def setUp(self):
        """Set up test client"""
        self.client = APIClient()
    
    def test_user_registration(self):
        """Test POST /api/registration/ - Register new user"""
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'newpass123'
        }
        response = self.client.post('/api/registration/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('token', response.data)
        self.assertEqual(response.data['user']['username'], 'newuser')
        
        # Verify user was created
        user = User.objects.get(username='newuser')
        self.assertTrue(user.check_password('newpass123'))
        
        # Verify token was created
        token = Token.objects.get(user=user)
        self.assertEqual(token.key, response.data['token'])
    
    def test_registration_without_password(self):
        """Test registration fails without password"""
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com'
        }
        response = self.client.post('/api/registration/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_registration_duplicate_username(self):
        """Test registration fails with duplicate username"""
        User.objects.create_user(
            username='existinguser',
            password='testpass123'
        )
        
        data = {
            'username': 'existinguser',
            'email': 'existing@example.com',
            'password': 'newpass123'
        }
        response = self.client.post('/api/registration/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

