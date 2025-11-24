# Little Lemon Restaurant API - Setup Instructions

## Prerequisites
- Python 3.8 or higher
- MySQL server installed and running
- pip (Python package manager)

## Installation Steps

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure MySQL Database**
   - Create a MySQL database named `littlelemon`
   - Update database credentials in `little_lemon/settings.py` if needed:
     - USER: 'root' (or your MySQL username)
     - PASSWORD: '' (or your MySQL password)
     - HOST: 'localhost'
     - PORT: '3306'

3. **Run Migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create Superuser (Optional)**
   ```bash
   python manage.py createsuperuser
   ```
   This allows you to access the Django admin panel at `/admin/`

5. **Run the Development Server**
   ```bash
   python manage.py runserver
   ```

6. **Access the Application**
   - API Root: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/
   - API Endpoints: http://127.0.0.1:8000/api/

## Testing

Run the unit tests:
```bash
python manage.py test restaurant
```

## API Testing with Insomnia

1. **Register a User**
   - Method: POST
   - URL: http://127.0.0.1:8000/api/registration/
   - Body (JSON):
     ```json
     {
       "username": "testuser",
       "email": "test@example.com",
       "password": "testpass123"
     }
     ```
   - Response will include a `token` - save this for authentication

2. **Authenticate Requests**
   - Add Header: `Authorization: Token {your_token_here}`

3. **Test Menu Endpoints**
   - GET /api/menu/ - List all menu items
   - POST /api/menu/ - Create a menu item
   - PUT /api/menu/{id}/ - Update a menu item
   - DELETE /api/menu/{id}/ - Delete a menu item

4. **Test Booking Endpoints**
   - GET /api/bookings/ - List your bookings
   - POST /api/bookings/ - Create a booking
   - PUT /api/bookings/{id}/ - Update a booking
   - DELETE /api/bookings/{id}/ - Delete a booking

## Project Structure

```
little_lemon_api/
├── little_lemon/          # Django project settings
├── restaurant/            # Main app
│   ├── models.py         # Menu and Booking models
│   ├── serializers.py    # DRF serializers
│   ├── views.py          # API viewsets
│   ├── urls.py           # URL routing
│   └── tests.py          # Unit tests
├── templates/            # HTML templates
├── manage.py            # Django management script
├── requirements.txt      # Python dependencies
└── Readme.txt           # API endpoint documentation
```

