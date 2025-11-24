Little Lemon Restaurant API Endpoints

The following API paths are available for testing:

/api/menu/
/api/bookings/
/api/registration/

Additional endpoints:
/api/menu/{id}/
/api/bookings/{id}/

Authentication:
Most endpoints require authentication using Token Authentication.
Include the token in the request header: Authorization: Token {your_token_here}

Registration:
POST /api/registration/ - Register a new user and receive an authentication token

Menu API:
GET /api/menu/ - List all menu items
GET /api/menu/{id}/ - Get a specific menu item
POST /api/menu/ - Create a new menu item
PUT /api/menu/{id}/ - Update a menu item
DELETE /api/menu/{id}/ - Delete a menu item

Bookings API:
GET /api/bookings/ - List all bookings for the authenticated user
GET /api/bookings/{id}/ - Get a specific booking
POST /api/bookings/ - Create a new booking
PUT /api/bookings/{id}/ - Update a booking
DELETE /api/bookings/{id}/ - Delete a booking

