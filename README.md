# AgroMart

AgroMart is a Django-based agricultural marketplace for browsing farm products, viewing categories, and managing customers through a custom email-based user model.

## Features

- Home page with featured products
- Category-based product listing
- Product images, pricing, and stock status
- Custom user model using email for login
- Customer profile support
- Django admin configuration for users, categories, and products
- Tailwind CSS and HTMX included in the frontend

## Tech Stack

- Python 3
- Django 6
- PostgreSQL
- django-htmx
- Pillow

## Project Structure

- `agromart/` - project settings and URL routing
- `accounts/` - custom user model, profile, forms, and admin setup
- `products/` - product and category models, views, URLs, and admin setup
- `templates/` - shared and app templates
- `static/` - static assets
- `media/` - uploaded files

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/meenphilip/Agro.git
   cd Agro
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install the dependencies:

   ```bash
   pip install Django==6.0.2 django-htmx==1.27.0 Pillow==12.1.1 psycopg2-binary==2.9.11
   ```

4. Create a PostgreSQL database named `agromart_db`, then update the database settings in `agromart/settings.py` if your local username or password is different.

5. Run migrations:

   ```bash
   python manage.py migrate
   ```

6. Create an admin user:

   ```bash
   python manage.py createsuperuser
   ```

7. Start the development server:

   ```bash
   python manage.py runserver
   ```

8. Open the site in your browser:

   ```bash
   http://127.0.0.1:8000/
   ```

## Admin

Use `/admin/` to manage categories, products, and user accounts.
