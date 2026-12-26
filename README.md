README.
Render deploy link :https://blog-rest-ho44.onrender.com/api/post
# Django REST Framework Blog API

A RESTful Blog API built using Python, Django REST Framework, and MySQL/SQLite (depending on the configured database).

## Features

- User Registration
- JWT Authentication (Login and Logout)
- Create Blog Posts (Authenticated Users Only)
- Retrieve All Blog Posts
- Retrieve Individual Blog Posts
- Retrieve Posts by Author
- Update and Delete Own Blog Posts
- Search and Filtering
- Pagination
- User Permissions and Authentication

## Technologies Used

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite / MySQL
- Postman
- Git and GitHub

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd rest_api_blog
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```powershell
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## Authentication

This project uses JWT authentication.

Obtain an access token using:

`POST /api/token/`

Pass the token in the Authorization header:

`Authorization: Bearer YOUR_ACCESS_TOKEN`

## API Testing

The API endpoints were tested using Postman.

## Author

Yoganandh M
:::
